"""Shared sensor ownership contracts, with synthetic external APIs only.

No CARLA client, ROS participant, model, native process or actual Run is used.
The P1C cases retain its production constructors, collectors and remote core.
"""
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace as NS
import os
import tempfile
import unittest
from unittest.mock import patch

import test_scenario_hook as legacy
import test_p1c_sensor_flow as flow
from autonomy.adapters.scenario_sensors import BorrowedSensorLease
from autonomy.sensor_contract import SimulationClock


class SharedWorld(legacy.World):
    """Faults affect only the external actor returned by spawn_actor."""

    def __init__(self, fault=None):
        super().__init__()
        self.fault = fault

    def spawn_actor(self, bp, mount, attach_to):
        sensor = super().spawn_actor(bp, mount, attach_to)
        sensor.get_world = lambda: self
        if bp.name == 'sensor.other.radar':
            if self.fault == 'duplicate':
                sensor.id = self.sensors[-2].id
            elif self.fault == 'dead':
                sensor.is_alive = False
            elif self.fault == 'world':
                sensor.get_world = lambda: NS(id=self.id + 1)
            elif self.fault == 'type':
                sensor.type_id = 'sensor.camera.depth'
            elif self.fault == 'listen':
                def fail(_):
                    raise RuntimeError('EXTERNAL_LISTEN_FAILURE')
                sensor.listen = fail
        return sensor


class SensorBindingIntegrationTests(unittest.TestCase):
    def make_lease(self, world, session='offline-standard-shared'):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        lease = BorrowedSensorLease(
            world, world.ego, Path(tmp.name), carla_api=legacy.API,
            project_root=legacy.ROOT, session_id=session, backend=legacy.Backend())
        self.addCleanup(lease.close)
        return lease

    def make_rig(self, world_id, session):
        # Scene is the external CARLA-shaped double; the production factory,
        # session, sensor lease, validators and controller remain untouched.
        scene_type = type('ScopedScene', (flow.Scene,), {'id': world_id})
        with patch.object(flow, 'Scene', scene_type):
            rig = flow.Rig(ego_id=112, base=117, session=session)
        close = rig.close

        def scoped_close():
            evidence = os.environ.get('P1C_FLOW_EVIDENCE')
            if evidence:
                with patch.dict(os.environ, {
                        'P1C_FLOW_EVIDENCE': str(Path(evidence) / ('world-' + str(world_id)))}):
                    close()
            else:
                close()

        rig.close = scoped_close
        self.addCleanup(rig.close)
        self.assertIsNone(rig.loop.termination.request)
        return rig

    @staticmethod
    def ack_count(rig):
        return sum(row['event'] == 'consume_ack' for row in rig.peer.io.phase.events)

    def assert_fault_without_new_core_step(self, rig, before):
        self.assertIsNotNone(rig.loop.termination.request)
        self.assertTrue(rig.phase.guard.fault.is_set())
        self.assertEqual(before, len(rig.core.service.endpoint.step_counts))
        for _ in range(2):
            self.assertEqual(0., rig.loop.step().throttle)
        self.assertEqual(before, len(rig.core.service.endpoint.step_counts))

    def test_shared_constructor_rejects_duplicate_dead_foreign_world_and_type(self):
        for fault in ('duplicate', 'dead', 'world', 'type'):
            with self.subTest(fault=fault):
                world = SharedWorld(fault)
                lease = None
                try:
                    with self.assertRaises((ValueError, RuntimeError)):
                        lease = self.make_lease(world, 'offline-standard-' + fault)
                finally:
                    if lease is not None:
                        lease.close()
                self.assertTrue(world.ego.is_alive)
                self.assertTrue(all(not sensor.is_alive for sensor in world.sensors))

    def test_shared_parent_world_change_rejected_before_localization(self):
        world = SharedWorld()
        lease = self.make_lease(world)
        world.emit()
        before = sum(row['count'] for row in lease.callbacks.values())
        radar = world.sensors[-1]
        radar.parent = NS(id=world.ego.id, get_world=lambda: NS(id=world.id + 1))
        with self.assertRaises((ValueError, RuntimeError)):
            lease.read(SimulationClock(world.frame * .05, world.frame))
        self.assertEqual(before, sum(row['count'] for row in lease.callbacks.values()))

    def test_distinct_world_sessions_may_reuse_numeric_actor_and_sensor_ids(self):
        identities = []
        for world_id, suffix in ((81, 'a'), (91, 'b')):
            rig = self.make_rig(world_id, 'offline-standard-reuse-' + suffix)
            lease = rig.loop.lease
            identities.append(lease.sensor_identity)
            self.assertEqual(112, lease.sensor_identity.ego_id)
            self.assertEqual(world_id, lease.sensor_identity.world_id)
            self.assertEqual(str(112), lease.front.camera.parent_ego_reference)
            self.assertEqual(str(112), lease.front.radar.parent_ego_reference)
            self.assertEqual(rig.signals.sha256, lease.signal_input.plan_sha256)
            self.assertEqual(lease.sensor_bindings['rgb'].actor_id,
                             next(s.id for s in rig.raw.sensors if s.type_id == 'sensor.camera.rgb'))
            self.assertEqual(1, rig.boundary.normal_requests)
            self.assertEqual(1, rig.boundary.normal_confirmations)
            rig.close()
            self.assertTrue(rig.raw.ego.is_alive)
            self.assertTrue(rig.raw.lead.is_alive)
            self.assertTrue(all(not s.is_alive for s in rig.raw.sensors))
        self.assertNotEqual(identities[0], identities[1])

    def test_previous_world_or_session_packet_rejected_with_reused_numeric_ids(self):
        for mismatch in ('world', 'session'):
            with self.subTest(mismatch=mismatch):
                session = 'offline-standard-old-packet-' + mismatch
                old = self.make_rig(81, session)
                old.raw.emit(old.signals)
                source_rows = [old.loop.lease.front_queue.get_nowait() for _ in range(2)]
                old_rgb = next(packet for kind, packet in source_rows if kind == 'rgb')
                old_frame = old.raw.frame
                old.close()

                current = self.make_rig(91 if mismatch == 'world' else 81,
                                        session if mismatch == 'world' else session + '-current')
                self.assertEqual(old_frame, current.raw.frame)
                current.raw.emit(current.signals)
                lease = current.loop.lease
                target_rows = [lease.front_queue.get_nowait() for _ in range(2)]
                for kind, packet in target_rows:
                    lease.front_queue.put_nowait((kind, old_rgb if kind == 'rgb' else packet))
                before = len(current.core.service.endpoint.step_counts)
                current.loop.step()
                self.assert_fault_without_new_core_step(current, before)

    def test_previous_localization_callback_binding_rejected_before_acceptance(self):
        old = self.make_rig(81, 'offline-standard-old-localization')
        old_binding = old.loop.lease.sensor_bindings['gnss']
        old.close()
        current = self.make_rig(91, 'offline-standard-current-localization')
        lease = current.loop.lease
        point = current.plan.route.at(current.raw.previous_progress)
        g, _ = flow.measurements(current.raw.frame, current.raw.frame * .05,
                                 point, current.plan.start['yaw_rad'])
        data = NS(frame=current.raw.frame, timestamp=current.raw.frame * .05,
                  latitude=g.latitude_deg, longitude=g.longitude_deg, altitude=g.altitude_m)
        before = lease.callbacks['gnss']['count']
        rejected = False
        try:
            lease._bound_callback(old_binding, data)
        except (ValueError, RuntimeError):
            rejected = True
        self.assertTrue(rejected or lease.callback_error is not None)
        self.assertEqual(before, lease.callbacks['gnss']['count'])

    def test_callback_after_owned_lease_close_is_discarded(self):
        rig = self.make_rig(81, 'offline-standard-closed-callback')
        lease = rig.loop.lease
        binding = lease.sensor_bindings['gnss']
        rig.close()
        before = lease.callbacks['gnss']['count']
        error = lease.callback_error
        # A late external callback may arrive after stop/destroy. It must not
        # reopen the provider or turn an already closed owner into a new fault.
        lease._bound_callback(binding, NS(frame=999, timestamp=49.95))
        self.assertEqual(before, lease.callbacks['gnss']['count'])
        self.assertEqual(error, lease.callback_error)

    def test_runtime_sensor_identity_changes_fault_before_next_core_step(self):
        for change in ('id', 'type', 'world', 'parent-world'):
            with self.subTest(change=change):
                rig = self.make_rig(81, 'offline-standard-mutated-' + change)
                sensor = next(s for s in rig.raw.sensors if s.type_id == 'sensor.other.radar')
                if change == 'id':
                    sensor.id += 1000
                elif change == 'type':
                    sensor.type_id = 'sensor.camera.depth'
                elif change == 'world':
                    sensor.get_world = lambda: NS(id=91)
                else:
                    sensor.parent = NS(id=rig.raw.ego.id, get_world=lambda: NS(id=91))
                before = len(rig.core.service.endpoint.step_counts)
                rig.loop.step()
                self.assert_fault_without_new_core_step(rig, before)

    def test_partial_listen_failure_cleans_owned_sensors_only(self):
        world = SharedWorld('listen')
        with self.assertRaisesRegex(RuntimeError, 'EXTERNAL_LISTEN_FAILURE'):
            self.make_lease(world, 'offline-standard-partial-listen')
        self.assertEqual(4, len(world.sensors))
        self.assertTrue(all(not sensor.is_alive for sensor in world.sensors))
        self.assertTrue(world.ego.is_alive)

    def test_full_phase_run_and_config_binding_change_rejected(self):
        for field, value in (('run_id', 'offline-standard-foreign-run'),
                             ('core_config_sha256', 'b' * 64)):
            with self.subTest(field=field):
                rig = self.make_rig(81, 'offline-standard-phase-' + field)
                original = rig.phase.binding
                rig.phase.binding = replace(original, **{field: value})
                try:
                    with self.assertRaises((ValueError, RuntimeError)):
                        rig.loop.lease.read(SimulationClock(rig.raw.frame * .05, rig.raw.frame))
                finally:
                    rig.phase.binding = original

    def check_readback_fault(self, missing):
        rig = self.make_rig(81, 'offline-standard-readback-' + ('missing' if missing else 'mismatch'))
        rig.raw.emit(rig.signals)
        rig.loop.step()
        self.assertIsNone(rig.loop.termination.request)
        self.assertEqual(rig.boundary.normal_confirmations + 1, rig.boundary.normal_requests)
        before_steps = len(rig.core.service.endpoint.step_counts)
        before_confirmations = rig.boundary.normal_confirmations
        before_acks = self.ack_count(rig)
        rig.world.tick()
        if missing:
            replacement = patch.object(rig.raw.ego, 'get_control',
                                       side_effect=RuntimeError('EXTERNAL_READBACK_UNAVAILABLE'))
        else:
            replacement = patch.object(rig.raw.ego, 'get_control',
                                       return_value=flow.API.VehicleControl(throttle=.7, brake=0., steer=0.))
        with replacement:
            rig.loop.step()
        self.assertEqual(before_confirmations, rig.boundary.normal_confirmations)
        self.assertEqual(before_acks, self.ack_count(rig))
        self.assertFalse(rig.boundary.normal_stop_candidate())
        self.assertTrue(rig.boundary.readback_errors)
        self.assert_fault_without_new_core_step(rig, before_steps)

    def test_p1c_readback_mismatch_cannot_credit_end_ack_or_resume(self):
        self.check_readback_fault(False)

    def test_p1c_missing_readback_cannot_credit_end_ack_or_resume(self):
        self.check_readback_fault(True)


if __name__ == '__main__':
    unittest.main()
