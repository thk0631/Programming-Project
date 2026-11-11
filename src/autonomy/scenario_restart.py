"""R84 offline restart constraint. Not a live profile or actuation authority.

Evidence below is a required producer interface, not an assertion that today's
RGB detections/sparse Radar returns measure free space. Existing v4 stays sealed.
"""
from dataclasses import dataclass, replace
from .types import Source, Stamp, Signal, finite
from .m3_signal import SignalEstimate


@dataclass(frozen=True)
class CorridorEvidence:
    zone_id: str
    stamp: Stamp
    rgb_origin: object
    radar_origin: object
    coverage_complete: bool
    occluded: bool
    risk_resolved: bool
    free_space: bool
    producer_reference: str
    expiry_s: float


def current_surface_capability(packet):
    """Audit the real conflict producer without manufacturing clearance."""
    return dict(status='UNKNOWN', restart_allowed=False,
                reason='SURFACE_RETURNS_DO_NOT_PROVE_CORRIDOR_FREE_SPACE',
                frames=tuple(e.stamp.frame for e in packet.evidence),
                coverage=tuple(e.coverage for e in packet.evidence),
                occlusion=tuple(e.occlusion for e in packet.evidence),
                producer_required='POSITIVE_CORRIDOR_COVERAGE_AND_OCCLUSION_EVIDENCE')


class RestartConstraint:
    """Offline-only one-shot release; tighten a fresh independent Behavior target.

No reset of Abort, no controller instance, no tick, no actuator. Caller retains
all existing ego provenance and safety checks. Once moving, lost conditions
permanently stop this instance. Three distinct consecutive sensor frames needed.
"""
    def __init__(self, zone_id, producer_reference):
        if not zone_id or not producer_reference:
            raise ValueError('EXPLICIT_CORRIDOR_AND_PRODUCER_REQUIRED')
        self.zone_id, self.producer = zone_id, producer_reference
        self.risk_seen = self.stopped = self.started = False
        self.terminal = None
        self.last_frame = self.last_time = self.start_progress = None
        self.clear_frames = []
        self.details = {}

    def constrain(self, base, *, clock, sensor_speed_mps, sensor_progress_m,
                  boundary_room_m, risk, corridor, signal, aborted=False):
        def stop(reason):
            self.clear_frames = []
            if self.started:
                self.terminal = self.terminal or reason
            self.details = dict(reason=reason, restart_allowed=False,
                                clear_frames=(), actual_authority=False)
            return replace(base, speed_mps=0., stop_required=True,
                           reasons=(*base.reasons, reason))
        if self.terminal:
            return stop(self.terminal)
        if (not clock.valid() or any(not finite(x) for x in
                (sensor_speed_mps, sensor_progress_m, boundary_room_m)) or
                sensor_speed_mps < 0 or sensor_speed_mps > 3/3.6):
            self.terminal='RESTART_INPUT_INVALID'
            return stop(self.terminal)
        if self.last_frame is not None and (clock.frame <= self.last_frame or
                clock.timestamp_s <= self.last_time or clock.timestamp_s-self.last_time > .1+1e-9):
            self.terminal='RESTART_CLOCK_INVALID'
            return stop(self.terminal)
        self.last_frame, self.last_time = clock.frame, clock.timestamp_s
        if aborted:
            self.terminal='ABORT_LATCHED'
            return stop(self.terminal)
        if risk == 'RISK':
            self.risk_seen = True
            return stop('CONFLICT_RISK_STOP')
        if risk not in ('UNKNOWN','RESOLVED'):
            return stop('RESTART_OBSERVATION_INVALID')
        if not self.risk_seen:
            return stop('PRIOR_RISK_REQUIRED')
        if sensor_speed_mps <= .2:
            self.stopped = True
        if not self.stopped:
            return stop('PRIOR_STOP_REQUIRED')
        def fresh(s, source):
            return (type(s) is Stamp and s.source is source and
                    s.frame == clock.frame and
                    s.fresh(clock.timestamp_s, .1+1e-9, clock.frame))
        e=corridor
        from .sensor_contract import MeasurementOrigin
        if (type(e) is not CorridorEvidence or e.zone_id != self.zone_id or
                e.producer_reference != self.producer or not fresh(e.stamp,Source.DERIVED) or
                not finite(e.expiry_s) or not clock.timestamp_s <= e.expiry_s <= e.stamp.timestamp_s+.1+1e-9 or
                any(type(o) is not MeasurementOrigin or not o.sensor_id or
                    not fresh(o.stamp,Source.SENSOR) or o.stamp.timestamp_s != e.stamp.timestamp_s
                    for o in (e.rgb_origin,e.radar_origin)) or
                e.rgb_origin.sensor_id == e.radar_origin.sensor_id or
                e.coverage_complete is not True or e.occluded is not False or
                e.risk_resolved is not True or e.free_space is not True or risk != 'RESOLVED'):
            return stop('CORRIDOR_UNKNOWN')
        if (type(signal) is not SignalEstimate or
                signal.observation.relevant is not True or signal.observation.state is not Signal.GREEN or
                not fresh(signal.observation.stamp,Source.DERIVED) or
                signal.evidence.coverage_valid is not True or not signal.evidence.origins or
                any(o.sensor_id != e.rgb_origin.sensor_id or o.stamp != e.rgb_origin.stamp
                    for o in signal.evidence.origins)):
            return stop('GREEN_NOT_SENSOR_VERIFIED')
        if (not fresh(base.stamp,Source.DERIVED) or base.stop_required or
                not finite(base.speed_mps) or base.speed_mps <= 0 or boundary_room_m <= 6.3):
            return stop('EXISTING_CONSTRAINT_OR_BOUNDARY_STOP')
        if self.clear_frames and self.clear_frames[-1] != clock.frame-1:
            self.clear_frames=[]
        self.clear_frames=(self.clear_frames+[clock.frame])[-3:]
        if not self.started and len(self.clear_frames)<3:
            self.details=dict(reason='THREE_NEW_FRAMES_REQUIRED',restart_allowed=False,
                              clear_frames=tuple(self.clear_frames),actual_authority=False)
            return replace(base,speed_mps=0.,stop_required=True,reasons=(*base.reasons,'THREE_NEW_FRAMES_REQUIRED'))
        if not self.started:
            self.started=True;self.start_progress=sensor_progress_m
        if sensor_progress_m < self.start_progress or sensor_progress_m-self.start_progress >= .5:
            self.terminal='LIMITED_RESTART_DISTANCE_STOP'
            return stop(self.terminal)
        self.details=dict(reason='LIMITED_SENSOR_RELEASE',restart_allowed=True,
                          clear_frames=tuple(self.clear_frames),actual_authority=False)
        return replace(base,speed_mps=min(base.speed_mps,.3),
                       reasons=(*base.reasons,'LIMITED_SENSOR_RELEASE'))
