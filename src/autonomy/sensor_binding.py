"""Immutable sensor provenance values shared by the ScenarioRunner adapters.

The adapter verifies live Actor ownership before constructing these values.
No Actor, simulator access, transport, clock or global registration lives here.
The envelope is an in-process lease boundary; it does not alter DDS schemas.
"""
from dataclasses import dataclass, replace

from .m3_raw import FrontSensorConfig
from .ros2_contract import ScenarioBinding, _scenario_binding


def _text(value):
    return type(value) is str and bool(value.strip())


@dataclass(frozen=True)
class SensorLeaseIdentity:
    session_id: str
    world_id: int
    ego_id: int
    scenario_binding: ScenarioBinding | None = None

    def __post_init__(self):
        if (not _text(self.session_id) or type(self.world_id) is not int
                or self.world_id < 0 or type(self.ego_id) is not int or self.ego_id <= 0):
            raise ValueError('COMMON_SENSOR_LEASE_IDENTITY')
        binding = self.scenario_binding
        if binding is not None:
            if type(binding) is not ScenarioBinding:
                raise ValueError('COMMON_SENSOR_SCENARIO_BINDING')
            try:
                _scenario_binding(binding)
            except (TypeError, ValueError) as exc:
                raise ValueError('COMMON_SENSOR_SCENARIO_BINDING') from exc
            if (binding.session_id, binding.world_id, binding.ego_id) != (
                    self.session_id, self.world_id, self.ego_id):
                raise ValueError('COMMON_SENSOR_SCENARIO_BINDING')

    def check(self, session_id, world_id, ego_id, scenario_binding=None):
        """Compare all original scope values, including run/config when present."""
        candidate = SensorLeaseIdentity(session_id, world_id, ego_id, scenario_binding)
        if candidate != self:
            raise ValueError('COMMON_SENSOR_LEASE_SCOPE_CHANGED')


@dataclass(frozen=True)
class RuntimeSensorBinding:
    identity: SensorLeaseIdentity
    kind: str
    actor_id: int
    sensor_type: str
    front_config: FrontSensorConfig | None = None

    def __post_init__(self):
        expected = {
            'gnss': 'sensor.other.gnss', 'imu': 'sensor.other.imu',
            'rgb': 'sensor.camera.rgb', 'radar': 'sensor.other.radar',
            'depth': 'sensor.camera.depth',
        }
        if (type(self.identity) is not SensorLeaseIdentity
                or type(self.kind) is not str or self.kind not in expected
                or type(self.actor_id) is not int or self.actor_id <= 0
                or type(self.sensor_type) is not str
                or self.sensor_type != expected[self.kind]):
            raise ValueError('COMMON_SENSOR_RUNTIME_BINDING')
        config = self.front_config
        if self.kind in ('rgb', 'radar'):
            if (type(config) is not FrontSensorConfig
                    or config.sensor_type != self.sensor_type
                    or config.parent_ego_reference != str(self.identity.ego_id)):
                raise ValueError('COMMON_SENSOR_FRONT_BINDING')
        elif config is not None:
            raise ValueError('COMMON_SENSOR_FRONT_BINDING')

    @property
    def packet_sensor_id(self):
        return self.front_config.sensor_id if self.front_config is not None else str(self.actor_id)


def bind_front_config(actual, planned, *, logical_ego_reference):
    """Preserve logical IDs/static plan; bind only the verified physical parent.

    ``actual`` must come from an adapter-verified sensor. Logical role equality
    is exact; numeric coercion, suffix matching and plan rehashing are absent.
    """
    if (type(actual) is not FrontSensorConfig or type(planned) is not FrontSensorConfig
            or not _text(logical_ego_reference)):
        raise ValueError('COMMON_SENSOR_FRONT_CONFIG')
    if (actual.sensor_type, actual.mounting, actual.spec, actual.requested_sensor_tick_s) != (
            planned.sensor_type, planned.mounting, planned.spec, planned.requested_sensor_tick_s):
        raise ValueError('COMMON_SENSOR_STATIC_PLAN_MISMATCH')
    if planned.parent_ego_reference not in (logical_ego_reference, actual.parent_ego_reference):
        raise ValueError('COMMON_SENSOR_LOGICAL_PARENT_MISMATCH')
    return replace(planned, parent_ego_reference=actual.parent_ego_reference)


@dataclass(frozen=True)
class BoundSensorPacket:
    binding: RuntimeSensorBinding
    packet: object

    def __post_init__(self):
        if type(self.binding) is not RuntimeSensorBinding:
            raise ValueError('COMMON_SENSOR_PACKET_BINDING')


def unwrap_sensor_packet(envelope, expected_binding):
    """Accept only this lease's exact registered binding, then check source IDs.

    Equal values from a different registration are insufficient: numeric IDs
    can recur in later Worlds or sessions. Existing packet/collector validators
    remain responsible for packet type, source, stamp, spec and freshness.
    """
    if (type(envelope) is not BoundSensorPacket
            or type(expected_binding) is not RuntimeSensorBinding
            or envelope.binding is not expected_binding
            or envelope.binding != expected_binding):
        raise ValueError('COMMON_SENSOR_PACKET_BINDING')
    packet = envelope.packet
    config = expected_binding.front_config
    if config is not None:
        if (getattr(packet, 'sensor_id', None) != config.sensor_id
                or getattr(packet, 'config_reference', None) != config.reference):
            raise ValueError('COMMON_SENSOR_PACKET_IDENTITY')
    else:
        origin = getattr(packet, 'origin', packet)
        if getattr(origin, 'sensor_id', None) != expected_binding.packet_sensor_id:
            raise ValueError('COMMON_SENSOR_PACKET_IDENTITY')
    return packet
