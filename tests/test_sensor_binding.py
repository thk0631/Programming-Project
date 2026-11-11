"""Pure value contracts; no simulator, DDS, model or live approval execution."""
from dataclasses import FrozenInstanceError, replace
from types import SimpleNamespace
import unittest

from autonomy.m3_raw import (
    FrontSensorConfig, FrontRgbPacket, RadarSpec, RgbSpec, SensorMount,
)
from autonomy.ros2_contract import ScenarioBinding
from autonomy.sensor_binding import (
    BoundSensorPacket, RuntimeSensorBinding, SensorLeaseIdentity,
    bind_front_config, unwrap_sensor_packet,
)
from autonomy.sensor_contract import GnssMeasurement, MeasurementOrigin
from autonomy.types import Source, Stamp


def scope(session='session-a', world=3, ego=112, run='run-a', digest='a' * 64):
    binding = ScenarioBinding(run, session, world, ego, digest)
    return SensorLeaseIdentity(session, world, ego, binding)


def camera(parent='112', sensor='119', reference='session-a-rgb-119'):
    return FrontSensorConfig(reference, sensor, 'sensor.camera.rgb', parent,
        SensorMount((1.5, 0., 2.), (0., 0., 0.)), 0., RgbSpec(1280, 720, 90.))


def rgb_binding(identity=None):
    identity = scope() if identity is None else identity
    return RuntimeSensorBinding(identity, 'rgb', 119, 'sensor.camera.rgb',
                                camera(parent=str(identity.ego_id)))


def rgb_packet(binding):
    config = binding.front_config
    return FrontRgbPacket(config.sensor_id, config.reference,
        Stamp(Source.SENSOR, 1., 20, True), 4., 1280, 720, 90., 'BGRA8',
        image_reference='opaque-record')


class SensorBindingTests(unittest.TestCase):
    def test_scope_retains_original_scenario_and_accepts_equal_values(self):
        original = ScenarioBinding('run-a', 'session-a', 3, 112, 'a' * 64)
        identity = SensorLeaseIdentity('session-a', 3, 112, original)
        identity.check('session-a', 3, 112, replace(original))
        self.assertIs(identity.scenario_binding, original)
        legacy = SensorLeaseIdentity('legacy', 0, 17)
        legacy.check('legacy', 0, 17, None)

    def test_identity_rejects_invalid_exact_types(self):
        for values in ((None, 3, 112), (' ', 3, 112), ('a', True, 112),
                       ('a', 3., 112), ('a', -1, 112), ('a', 3, True),
                       ('a', 3, 0), ('a', 3, 112.)):
            with self.subTest(values=values), self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_LEASE_IDENTITY'):
                SensorLeaseIdentity(*values)

    def test_supplied_scenario_binding_must_match_scope_and_codec_contract(self):
        good = scope().scenario_binding
        for bad in (object(), replace(good, session_id='elsewhere'),
                    replace(good, world_id=4), replace(good, ego_id=113),
                    replace(good, run_id=''), replace(good, core_config_sha256='bad'),
                    replace(good, world_id=3.), replace(good, ego_id=True)):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_SCENARIO_BINDING'):
                SensorLeaseIdentity('session-a', 3, 112, bad)

    def test_check_detects_entire_run_world_config_and_phase_presence(self):
        identity = scope()
        for other in (scope(run='run-b'), scope(session='session-b'), scope(world=4),
                      scope(ego=113), scope(digest='b' * 64),
                      SensorLeaseIdentity('session-a', 3, 112)):
            with self.subTest(other=other), self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_LEASE_SCOPE_CHANGED'):
                identity.check(other.session_id, other.world_id, other.ego_id, other.scenario_binding)

    def test_all_contract_values_are_frozen(self):
        identity = scope()
        runtime = rgb_binding(identity)
        envelope = BoundSensorPacket(runtime, rgb_packet(runtime))
        for value, name, replacement in ((identity, 'ego_id', 113),
                (runtime, 'actor_id', 120), (envelope, 'packet', None)):
            with self.subTest(name=name), self.assertRaises(FrozenInstanceError):
                setattr(value, name, replacement)

    def test_runtime_uses_logical_front_id_and_numeric_localization_id(self):
        identity = scope()
        config = camera(sensor='session-a-signal-rgb')
        runtime = RuntimeSensorBinding(identity, 'rgb', 119, 'sensor.camera.rgb', config)
        self.assertEqual('session-a-signal-rgb', runtime.packet_sensor_id)
        for kind, sensor_type in (('gnss', 'sensor.other.gnss'),
                                 ('imu', 'sensor.other.imu'), ('depth', 'sensor.camera.depth')):
            self.assertEqual('117', RuntimeSensorBinding(identity, kind, 117, sensor_type).packet_sensor_id)

    def test_runtime_rejects_kind_type_id_parent_and_front_config_mismatch(self):
        good = rgb_binding()
        cases = ({'identity': object()}, {'kind': []}, {'kind': 'unknown'},
                 {'actor_id': True}, {'actor_id': 119.}, {'actor_id': 0},
                 {'sensor_type': 'sensor.camera.depth'}, {'front_config': None},
                 {'front_config': camera(parent='other-hero')},
                 {'kind': 'gnss', 'sensor_type': 'sensor.other.gnss'})
        for changes in cases:
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_'):
                replace(good, **changes)

    def test_planning_to_runtime_preserves_ids_and_static_values(self):
        actual = camera()
        planned = camera('session-a-hero', 'session-a-signal-rgb', 'planned-reference')
        bound = bind_front_config(actual, planned, logical_ego_reference='session-a-hero')
        self.assertEqual(replace(planned, parent_ego_reference='112'), bound)
        self.assertEqual('session-a-hero', planned.parent_ego_reference)
        self.assertEqual('session-a-signal-rgb', bound.sensor_id)
        self.assertEqual('planned-reference', bound.reference)
        self.assertEqual(actual, bind_front_config(actual, actual, logical_ego_reference='session-a-hero'))

    def test_planning_rejects_static_and_wrong_logical_parent(self):
        actual = camera()
        planned = camera('session-a-hero')
        radar = FrontSensorConfig('radar', '120', 'sensor.other.radar', 'session-a-hero',
            actual.mounting, 0., RadarSpec(30., 10., 60., 1500))
        for altered in (replace(planned, spec=RgbSpec(640, 480, 90.)),
                        replace(planned, mounting=SensorMount((1.7, 0., 2.), (0., 0., 0.))),
                        replace(planned, requested_sensor_tick_s=.1), radar):
            with self.subTest(altered=altered), self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_STATIC_PLAN_MISMATCH'):
                bind_front_config(actual, altered, logical_ego_reference='session-a-hero')
        for parent in ('other-hero', 'session-a-hero-extra', '0112'):
            with self.subTest(parent=parent), self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_LOGICAL_PARENT_MISMATCH'):
                bind_front_config(actual, replace(planned, parent_ego_reference=parent),
                                  logical_ego_reference='session-a-hero')

    def test_planning_requires_typed_configs_and_logical_reference(self):
        for actual, planned, role in ((None, camera(), 'hero'), (camera(), None, 'hero'),
                                     (camera(), camera(), None), (camera(), camera(), ' ')):
            with self.subTest(role=role), self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_FRONT_CONFIG'):
                bind_front_config(actual, planned, logical_ego_reference=role)

    def test_packet_accepts_only_exact_registered_binding_even_if_values_equal(self):
        registered = rgb_binding()
        packet = rgb_packet(registered)
        self.assertIs(packet, unwrap_sensor_packet(BoundSensorPacket(registered, packet), registered))
        duplicate_registration = replace(registered)
        self.assertEqual(registered, duplicate_registration)
        with self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_PACKET_BINDING'):
            unwrap_sensor_packet(BoundSensorPacket(duplicate_registration, packet), registered)

    def test_reused_numeric_ids_in_other_session_or_world_cannot_supply_packet(self):
        current = rgb_binding()
        for old_identity in (scope(session='previous'), scope(world=999), scope(run='previous')):
            old = rgb_binding(old_identity)
            self.assertEqual(current.actor_id, old.actor_id)
            self.assertEqual(current.packet_sensor_id, old.packet_sensor_id)
            with self.subTest(identity=old_identity), self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_PACKET_BINDING'):
                unwrap_sensor_packet(BoundSensorPacket(old, rgb_packet(old)), current)

    def test_packet_id_and_reference_rejected_without_changing_source_policy(self):
        binding = rgb_binding()
        packet = rgb_packet(binding)
        for bad in (replace(packet, sensor_id='old-sensor'),
                    replace(packet, config_reference='old-config'), object()):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_PACKET_IDENTITY'):
                unwrap_sensor_packet(BoundSensorPacket(binding, bad), binding)
        gt = replace(packet, stamp=replace(packet.stamp, source=Source.GROUND_TRUTH))
        self.assertIs(gt, unwrap_sensor_packet(BoundSensorPacket(binding, gt), binding))
        # raw_packet_error/collectors still reject this source in their own layer.

    def test_localization_and_depth_origin_use_registered_numeric_id(self):
        identity = scope()
        gnss_binding = RuntimeSensorBinding(identity, 'gnss', 117, 'sensor.other.gnss')
        stamp = Stamp(Source.SENSOR, 1., 20, True)
        gnss = GnssMeasurement('117', 0., 0., 0., stamp)
        self.assertIs(gnss, unwrap_sensor_packet(BoundSensorPacket(gnss_binding, gnss), gnss_binding))
        with self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_PACKET_IDENTITY'):
            unwrap_sensor_packet(BoundSensorPacket(gnss_binding, replace(gnss, sensor_id='118')), gnss_binding)
        depth_binding = RuntimeSensorBinding(identity, 'depth', 121, 'sensor.camera.depth')
        depth = SimpleNamespace(origin=MeasurementOrigin('121', stamp))
        self.assertIs(depth, unwrap_sensor_packet(BoundSensorPacket(depth_binding, depth), depth_binding))

    def test_invalid_envelope_and_registration_rejected(self):
        binding = rgb_binding()
        with self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_PACKET_BINDING'):
            BoundSensorPacket(object(), object())
        for envelope, expected in ((object(), binding),
                (BoundSensorPacket(binding, rgb_packet(binding)), object())):
            with self.assertRaisesRegex(ValueError, 'COMMON_SENSOR_PACKET_BINDING'):
                unwrap_sensor_packet(envelope, expected)


if __name__ == '__main__':
    unittest.main()
