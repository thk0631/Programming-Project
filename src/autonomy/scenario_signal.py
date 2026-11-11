"""P1C opt-in RGB route-signal contract. No CARLA, DDS or second Controller.

Static geometry is a route association, never evidence of a signal's color.
The existing M3 reader and RouteSignals own color/GREEN2 semantics. P1C is
offline-selectable only; no actual launcher/authority is granted here.
"""
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from math import cos, sin, isclose
from pathlib import Path

from .behavior import decide
from .m3_follow import follow_stamp_fresh
from .m3_signal import ColorPolicy, SignalRegion, observe_signal, projected_roi
from .m3_signal_shadow import camera_points
from .m3_urban import RouteSignals, SignalBoundary
from .m3_urban_ego import project_static
from .m3_raw import FrontSensorConfig, RgbSpec
from .sensor_contract import MeasurementOrigin
from .types import Behavior, EgoState, Point, Signal, Source, Stamp, TrafficSignalObservation, finite

PROFILE = 'remote_route_signal_v1'
SCHEMA = 'autonomy.scenario.route_signal.v1'


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
        allow_nan=False).encode()).hexdigest()


@dataclass(frozen=True)
class SignalGeometry:
    identity: str
    road_id: int
    lane_id: int
    activate_s: float
    stop_s: float
    # CARLA static coordinates, converted using SENSOR ego pose by M3.
    lamp_world_points: tuple[tuple[float, ...], ...]
    stop_world: tuple[float, ...]


@dataclass(frozen=True)
class RouteSignalMeasurement:
    plan_sha256: str
    identity: str
    road_id: int
    lane_id: int
    roi: tuple[int, ...] | None
    camera_sha256: str
    origin: MeasurementOrigin
    pose: EgoState
    observation: TrafficSignalObservation
    coverage_valid: bool
    reason: str


@dataclass(frozen=True)
class SignalInput:
    profile: str
    plan_sha256: str
    measurement: RouteSignalMeasurement | None


def validate_input(value, clock):
    if (type(value) is not SignalInput or value.profile != PROFILE
            or len(value.plan_sha256) != 64 or any(c not in '0123456789abcdef' for c in value.plan_sha256)
            or value.measurement is not None and value.measurement.plan_sha256 != value.plan_sha256):
        raise ValueError('SIGNAL_FEATURE_BINDING')
    validate_measurement(value.measurement, clock)


class PreparedSignalPlan:
    """Explicit static route/ROI binding shared by peer and core at construction.

    Use the existing M3 bind_geometry result (including its road/lane and
    stop projection checks), plus prepared route points. Historical actor IDs
    are deliberately not used. Actual map readback remains a future prerequisite.
    """
    def __init__(self, *, profile, route, route_points, bindings, camera, policy, front_m, initial_remote_hold=False):
        if (profile != PROFILE or type(camera) is not FrontSensorConfig
                or type(camera.spec) is not RgbSpec or camera.mounting.rotation_deg != (0., 0., 0.)
                or type(policy) is not ColorPolicy or not finite(front_m) or front_m <= 0
                or len(route_points) != len(route.points) or type(initial_remote_hold) is not bool):
            raise ValueError('SIGNAL_EXPLICIT_PLAN_REQUIRED')
        self.route, self.camera, self.policy, self.front_m = route, camera, policy, front_m
        self.initial_remote_hold=initial_remote_hold
        self.lanes = tuple((p['road_id'], p['lane_id']) for p in route_points)
        if any(type(v) is not int for lane in self.lanes for v in lane):
            raise ValueError('SIGNAL_ROUTE_LANES')
        if tuple(Point(p['x_m'], p['y_m'], p['z_m']) for p in route_points) != route.points:
            raise ValueError('SIGNAL_ROUTE_POINTS')
        self.geometry = tuple(SignalGeometry(str(b['identity']), b['target']['road'], b['target']['lane'],
            b['activate_s'], b['stop_s'], tuple(tuple(p) for p in b['target']['lamp_world_points']),
            tuple(b['target']['stop_world'])) for b in bindings)
        RouteSignals(self.boundaries())  # Existing activation/order/identity validation.
        for g in self.geometry:
            if (len(g.stop_world) != 3 or len(g.lamp_world_points) < 2
                    or any(len(p) != 3 or not all(map(finite, p)) for p in g.lamp_world_points)
                    or not all(map(finite, g.stop_world)) or not 0 <= g.activate_s < g.stop_s < route.length):
                raise ValueError('SIGNAL_STATIC_GEOMETRY')
            p = project_static(route, Point(g.stop_world[0], -g.stop_world[1], g.stop_world[2]))
            if (p.distance > .15 or not isclose(p.s, g.stop_s, abs_tol=.15)
                    or self.lanes[p.segment] != (g.road_id, g.lane_id)):
                raise ValueError('SIGNAL_STOP_LANE_BINDING')
        self.camera_sha256 = digest(asdict(camera))
        self.sha256 = digest(self._content_payload())

    def _content_payload(self):
        payload=dict(profile=PROFILE, route=[asdict(p) for p in self.route.points], lanes=self.lanes,
            geometry=[asdict(g) for g in self.geometry], camera=asdict(self.camera), front_m=self.front_m,
            policy=asdict(self.policy))
        # Preserve historical plans byte-for-byte unless explicitly selected.
        if self.initial_remote_hold:payload['initial_remote_hold']=True
        return payload

    def verify_integrity(self):
        """Check selected content against its original digests without resealing it."""
        try:
            valid=(type(self.camera) is FrontSensorConfig and type(self.policy) is ColorPolicy
                and type(self.initial_remote_hold) is bool
                and self.camera_sha256==digest(asdict(self.camera))
                and self.sha256==digest(self._content_payload()))
        except (AttributeError, TypeError, ValueError, OverflowError) as exc:
            raise ValueError('SIGNAL_PLAN_CONTENT_CHANGED') from exc
        if not valid:
            raise ValueError('SIGNAL_PLAN_CONTENT_CHANGED')

    def boundaries(self):
        return [SignalBoundary(g.identity, g.activate_s, g.stop_s) for g in self.geometry]

    def front(self, ego):
        p = Point(ego.position.x_m + self.front_m*cos(ego.yaw_rad),
                  ego.position.y_m + self.front_m*sin(ego.yaw_rad), ego.position.z_m)
        return project_static(self.route, p)

    def roi(self, geometry, ego):
        return projected_roi(camera_points(geometry.lamp_world_points, ego,
            self.camera.mounting.translation_m), self.camera.spec)


def prepare_m3_signal_plan(root, document, current_static_bindings, camera, front_m, *, profile):
    """Reuse M3's verified static association; caller supplies records, no RPC.

    Supplying saved records is an offline geometry check only. Actual setup must
    acquire new static records and bind the session camera, under a new approval.
    """
    from .m3_urban_ego import bind_geometry, route_from
    root = Path(root)
    c = json.loads((root/'config/scenarios/remote_route_signal_v1.json').read_bytes())
    if (profile != PROFILE or c['profile'] != profile or c['schema'] != SCHEMA
            or c['default_enabled'] is not False or c['actual_enabled'] is not False
            or c['green_distinct_frames'] != 2 or c['source_age_s'] != .25
            or c['color_policy'] != 'config/m3_signal_hsv_temporary.json'):
        raise ValueError('SIGNAL_PROFILE_CONFIG')
    h = json.loads((root/c['color_policy']).read_bytes())
    policy = ColorPolicy(tuple((Signal(k.lower()), *v) for k,v in h['hue_bands'].items()),
        h['min_saturation'],h['min_value'],h['minimum_pixels'],h['minimum_fraction'])
    reference = json.loads((root/'config/m3_urban_signal_reference.json').read_bytes())['signals']
    return PreparedSignalPlan(profile=profile,route=route_from(document),route_points=document['route'],
        bindings=bind_geometry(document,reference,current_static_bindings),camera=camera,policy=policy,front_m=front_m)


def validate_measurement(value, clock):
    """Transport/source integrity. Invalid coverage remains UNKNOWN, never GREEN.

    Stale/future/GT data is a contract fault, not a recoverable green sample.
    Missing/out-of-view/ambiguous CURRENT observations can only produce hold.
    """
    if value is None:
        return
    if type(value) is not RouteSignalMeasurement:
        raise ValueError('SIGNAL_MEASUREMENT_TYPE')
    o, p, s = value.observation, value.pose, value.origin.stamp
    if (any(len(h) != 64 or any(c not in '0123456789abcdef' for c in h)
            for h in (value.plan_sha256, value.camera_sha256))
            or not value.identity or not value.origin.sensor_id or not value.reason
            or type(value.road_id) is not int or type(value.lane_id) is not int
            or s.source is not Source.SENSOR or not follow_stamp_fresh(s, clock)
            or p.stamp.source not in (Source.SENSOR, Source.DERIVED) or not follow_stamp_fresh(p.stamp, clock)
            or not p.position.valid() or not finite(p.speed_mps) or p.speed_mps < 0 or not finite(p.yaw_rad)
            or (s.frame, s.timestamp_s) != (p.stamp.frame, p.stamp.timestamp_s)
            or (s.frame, s.timestamp_s) != (o.stamp.frame, o.stamp.timestamp_s)
            or o.stamp.source is not Source.DERIVED or o.relevant is not True
            or not isinstance(o.state, Signal) or not finite(o.stop_line_distance_m)
            or type(value.coverage_valid) is not bool
            or (not value.coverage_valid or not o.stamp.valid) and o.state is not Signal.UNKNOWN):
        raise ValueError('SIGNAL_SOURCE_TIME_CONTRACT')
    if value.roi is not None and (len(value.roi) != 4 or any(type(v) is not int for v in value.roi)):
        raise ValueError('SIGNAL_ROI_TYPE')


class RouteSignalProducer:
    """Called from the existing sensor lease after the same RGB/pose collection."""
    def __init__(self, plan):
        if type(plan) is not PreparedSignalPlan:
            raise ValueError('SIGNAL_PLAN_REQUIRED')
        self.plan = plan

    def observe(self, rgb, estimate, clock):
        if estimate.status != 'READY' or estimate.ego is None:
            return None
        ego = estimate.ego
        if (rgb.stamp.frame, rgb.stamp.timestamp_s) != (ego.stamp.frame, ego.stamp.timestamp_s):
            raise ValueError('SIGNAL_RGB_POSE_MISMATCH')
        front = self.plan.front(ego)
        # Choose at stop boundary too; the core exclusively owns retirement.
        g = next((g for g in self.plan.geometry if g.activate_s <= front.s <= g.stop_s+.5), None)
        if g is None:
            return None
        roi = self.plan.roi(g, ego)
        result = observe_signal(rgb, self.plan.camera,
            SignalRegion(True, True, roi, g.stop_s-front.s, rgb.stamp.frame, rgb.stamp.timestamp_s),
            clock, self.plan.policy, max_age_s=.25)
        sample = RouteSignalMeasurement(self.plan.sha256, g.identity, g.road_id, g.lane_id, roi,
            self.plan.camera_sha256, result.evidence.origins[0], ego, result.observation,
            result.evidence.coverage_valid, result.reason)
        validate_measurement(sample, clock)
        return sample


class RemoteRouteSignals:
    """One session's GREEN2 state. No Controller and no actuation methods."""
    def __init__(self, plan):
        if type(plan) is not PreparedSignalPlan:
            raise ValueError('SIGNAL_PLAN_REQUIRED')
        self.plan = plan
        self.manager = RouteSignals(plan.boundaries())
        self.detail = None
        self.initial_hold_pending=plan.initial_remote_hold

    def observe(self, ego, sample, clock):
        validate_measurement(sample, clock)
        front = self.plan.front(ego)
        index = self.manager.index
        g = self.plan.geometry[index] if index < len(self.plan.geometry) else None
        active = g is not None and front.s >= g.activate_s
        obs = None
        if active and sample is not None:
            if (sample.plan_sha256 != self.plan.sha256 or sample.camera_sha256 != self.plan.camera_sha256
                    or sample.origin.sensor_id != self.plan.camera.sensor_id
                    or sample.identity != g.identity or (sample.road_id, sample.lane_id) != (g.road_id, g.lane_id)
                    or sample.pose.stamp.frame == clock.frame and sample.pose != ego
                    or self.plan.lanes[front.segment] != (g.road_id, g.lane_id)
                    or sample.roi != self.plan.roi(g, sample.pose)
                    or not isclose(sample.observation.stop_line_distance_m,
                        g.stop_s-self.plan.front(sample.pose).s, abs_tol=1e-6)):
                raise ValueError('SIGNAL_ACTIVE_BINDING_MISMATCH')
            obs = sample.observation
            # Duplicate content must not contradict a previously observed RGB frame.
            if getattr(self, 'last_origin', None) == sample.origin and getattr(self, 'last_sample', None) != sample:
                raise ValueError('SIGNAL_SAME_FRAME_CONTENT_CHANGED')
            self.last_origin, self.last_sample = sample.origin, sample
        effective = self.manager.observe(front.s, sample.identity if sample else None, obs, clock)
        if active and front.s > g.stop_s and self.manager.index == index:
            raise ValueError('SIGNAL_BOUNDARY_CROSSED_WITHOUT_PERMISSION')
        if self.initial_hold_pending:
            # P1C's first remote result proves the real sensor->core->brake path.
            # The RGB measurement stays intact; only effective permission is held.
            effective=TrafficSignalObservation(True,Signal.UNKNOWN,effective.stop_line_distance_m,
                Stamp(Source.DERIVED,clock.timestamp_s,clock.frame,False))
            self.initial_hold_pending=False
        hold = effective.relevant and (not effective.stamp.valid or effective.state is Signal.UNKNOWN)
        self.detail = dict(profile=PROFILE, plan_sha256=self.plan.sha256,
            active_identity=g.identity if active else None, front_s=front.s,
            effective=asdict(effective), green_count=self.manager.green_count,
            retired=self.manager.index, hold=hold,
            measurement_frame=sample.origin.stamp.frame if sample else None)
        return effective, hold

    def target(self, world, behavior, sample, clock):
        signal, hold = self.observe(world.ego, sample, clock)
        sensed = replace(world, signal=signal)
        if hold:
            # Valid normal signal wait, not a fault reset. Evaluate other constraints
            # first, then impose a stricter zero cap; NEVER relabel UNKNOWN as GREEN.
            base = decide(replace(world, signal=TrafficSignalObservation(False, Signal.UNKNOWN, None,
                Stamp(Source.DERIVED, clock.timestamp_s, clock.frame, True))), behavior)
            target = replace(base, speed_mps=0., stop_required=True,
                behavior=base.behavior if base.behavior is Behavior.EMERGENCY_STOP else Behavior.STOP_SIGNAL,
                reasons=base.reasons+('signal_unverified_hold',))
        else:
            target = decide(sensed, behavior)
        return sensed, target


def check_signal_reply(proof, target, signals, clock):
    """Strict version-specific proof. Peer also checks its own GREEN2 state."""
    validate_input(signals, clock)
    fields = {'profile','plan_sha256','active_identity','front_s','effective',
              'green_count','retired','hold','measurement_frame'}
    if (type(proof) is not dict or set(proof) != fields or proof['profile'] != PROFILE
            or proof['plan_sha256'] != signals.plan_sha256 or not finite(proof['front_s'])
            or type(proof['green_count']) is not int or proof['green_count'] < 0
            or type(proof['retired']) is not int or proof['retired'] < 0 or type(proof['hold']) is not bool
            or proof['measurement_frame'] != (signals.measurement.origin.stamp.frame if signals.measurement else None)):
        raise ValueError('SIGNAL_REPLY_PROOF')
    from .ros2_contract import _scenario_value
    effective = _scenario_value(proof['effective'], TrafficSignalObservation, wire=True)
    if proof['hold'] != (effective.relevant and (not effective.stamp.valid or effective.state is Signal.UNKNOWN)):
        raise ValueError('SIGNAL_REPLY_HOLD')
    if proof['hold'] and (target.speed_mps != 0 or not target.stop_required or 'signal_unverified_hold' not in target.reasons):
        raise ValueError('SIGNAL_HOLD_ACCELERATION')
    if effective.relevant and effective.state is Signal.GREEN and proof['green_count'] < 2:
        raise ValueError('SIGNAL_GREEN2_REQUIRED')
    if effective.relevant and effective.state in (Signal.RED, Signal.YELLOW):
        from math import sqrt
        from .behavior import BehaviorConfig
        b = BehaviorConfig()
        cap = sqrt(2*b.deceleration_mps2*max(0., effective.stop_line_distance_m-b.signal_buffer_m))
        if target.speed_mps > cap or 'signal_stop_limit' not in target.reasons:
            raise ValueError('SIGNAL_STOP_CAP_VIOLATION')
