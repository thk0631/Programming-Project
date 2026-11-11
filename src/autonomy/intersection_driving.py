"""R85 opt-in route/arrival-time constraint. No actuation or simulator imports.

Unknown space/identity is not clearance. Braking parameters are explicit inputs,
not a claim that the MKZ has been measured at 35 km/h. Not in the live DDS profile.
"""
from dataclasses import dataclass, replace, asdict
from math import inf, sqrt, isclose

from .crossing_yield import ConflictZone, CrossingObservation, CrossingTrack, occupancy_interval
from .sensor_contract import MeasurementOrigin
from .types import Source, Signal, TrafficSignalObservation, finite


@dataclass(frozen=True)
class BrakingEnvelope:
    deceleration_mps2: float
    sensing_delay_s: float
    command_delay_s: float
    position_margin_m: float
    speed_error_mps: float
    supported_speed_mps: float
    evidence_reference: str

    def __post_init__(self):
        values=(self.deceleration_mps2,self.sensing_delay_s,self.command_delay_s,
                self.position_margin_m,self.speed_error_mps,self.supported_speed_mps)
        if (not all(finite(v) and v>=0 for v in values) or self.deceleration_mps2<=0 or
                self.command_delay_s<.2 or self.sensing_delay_s<.1 or
                not 0<self.supported_speed_mps<=35/3.6 or not self.evidence_reference):
            raise ValueError('BRAKING_ENVELOPE')

    @property
    def delay_s(self):return self.sensing_delay_s+self.command_delay_s

    def stopping_distance(self, speed):
        if not finite(speed) or speed<0:raise ValueError('SPEED')
        v=speed+self.speed_error_mps
        return self.position_margin_m+v*self.delay_s+v*v/(2*self.deceleration_mps2)

    def admissible_speed(self, observed_room):
        if not finite(observed_room) or observed_room<0:raise ValueError('ROOM')
        a=self.deceleration_mps2;t=self.delay_s
        value=sqrt((a*t)**2+2*a*max(0.,observed_room-self.position_margin_m))-a*t-self.speed_error_mps
        return max(0.,min(self.supported_speed_mps,value))


@dataclass(frozen=True)
class ObservedPath:
    """Distance ahead of front bumper, continuous from it; finite-resolution proof."""
    origin: MeasurementOrigin
    route_sha256: str
    depth_sha256: str
    sensor_progress_m: float
    clear_distance_m: float
    requested_distance_m: float
    calibration_verified: bool
    scope: str = 'SAMPLED_SWEPT_ROUTE_NOT_GLOBAL_CLEARANCE'


@dataclass(frozen=True)
class RouteBodyBound:
    """Sensor-supported body interval on the configured one-way NPC route.

    The route, maximum size and forward-only action are explicit scene priors.
    They do not give the actor's current location or speed. No velocity estimate
    of a changing visible surface is used to certify that the vehicle has left.
    """
    track_id: str
    route_sha256: str
    rear_min_m: float
    front_max_m: float
    maximum_speed_mps: float
    conflict_entry_m: float
    conflict_exit_m: float


@dataclass(frozen=True)
class DrivingObservation:
    path: ObservedPath
    signal: TrafficSignalObservation
    signal_origin: MeasurementOrigin
    crossing: CrossingObservation
    route_bounds: tuple[RouteBodyBound, ...] = ()


def validate_observation(observation, clock):
    """Transport validation, independent of a mutable policy or simulator."""
    if type(observation) is not DrivingObservation:raise ValueError('DRIVING_OBSERVATION')
    p=observation.path;c=observation.crossing
    if type(p) is not ObservedPath or type(c) is not CrossingObservation:raise ValueError('DRIVING_TYPES')
    zone=ConflictZone(c.zone_id,c.coordinates,0.,1.,0.,1.)
    checker=IntersectionDrivingConstraint(zone=zone,route_sha256=p.route_sha256,
        envelope=BrakingEnvelope(1.,.1,.2,1.,.1,35/3.6,'VALIDATION_ONLY'),
        cruise_mps=20/3.6,conflict_entry_m=1.,conflict_exit_m=2.)
    checker._validate(observation,clock)
    return observation


def allow_target(constraint,target):
    owner=getattr(constraint,'driving_owner',None)
    return type(owner) is IntersectionDrivingConstraint and owner.details.get('constrained_target')==asdict(target)


def arrival_window(entry_gap, exit_gap, speed, speed_error, position_error, horizon):
    """Constant-speed uncertainty interval, NOT a prediction of ego acceleration."""
    if not all(finite(v) for v in (entry_gap,exit_gap,speed,speed_error,position_error,horizon)):
        raise ValueError('ARRIVAL_FINITE')
    if exit_gap<entry_gap or min(speed,speed_error,position_error)<0 or horizon<=0:
        raise ValueError('ARRIVAL_RANGE')
    if exit_gap+position_error<0:return None
    high=speed+speed_error;low=max(0.,speed-speed_error)
    # A stopped ego must still yield to a crossing actor before restarting.
    if high==0:return (0.,horizon)
    earliest=max(0.,entry_gap-position_error)/high
    latest=max(0.,exit_gap+position_error)/low if low else inf
    return None if earliest>horizon else (earliest,min(horizon,latest))


def conflict_windows(zone, crossing, ego_window, horizon, route_bounds=()):
    """Requires externally bounded full-object tracks, not radial/surface velocity."""
    rows=[]
    bounds={b.track_id:b for b in route_bounds}
    for track in crossing.tracks:
        if track.sensor_track_id in bounds:
            b=bounds[track.sensor_track_id]
            earliest=max(0.,b.conflict_entry_m-b.front_max_m)/b.maximum_speed_mps
            interval=None if b.rear_min_m>b.conflict_exit_m or earliest>horizon else (earliest,horizon)
        else:interval=occupancy_interval(track,zone,horizon)
        overlap=(interval is not None and ego_window is not None and
                 max(interval[0],ego_window[0])<=min(interval[1],ego_window[1]))
        rows.append(dict(track_id=track.sensor_track_id,npc_window_s=list(interval) if interval is not None else None,
                         ego_window_s=list(ego_window) if ego_window is not None else None,collision_possible=overlap))
    return rows


class IntersectionDrivingConstraint:
    """Normal yield can release; faults cannot. Leaves the existing Controller owner.

    The same-frame sensor contracts must be met before this hook is used. The
    policy needs full-object tracks/observed exit and path coverage; tentative
    R84 surface links cannot be substituted. A short depth view limits speed.
    """
    def __init__(self, *, zone, route_sha256, envelope, cruise_mps,
                 conflict_entry_m, conflict_exit_m, front_m=2.45, rear_m=2.45,
                 horizon_s=8., clear_hold_s=1., controlled_single_crossing=False,
                 near_path_required_m=2., stop_line_m=None, curve_intervals=(), npc_route_contract=None):
        if (type(zone) is not ConflictZone or not zone.valid() or
                zone.coordinates!='project_world_xy_m' or
                type(envelope) is not BrakingEnvelope or
                not all(finite(v) for v in (cruise_mps,conflict_entry_m,conflict_exit_m,front_m,rear_m,horizon_s,clear_hold_s)) or
                not 0<cruise_mps<=envelope.supported_speed_mps or
                conflict_exit_m<=conflict_entry_m or min(front_m,rear_m,horizon_s,clear_hold_s)<=0):
            raise ValueError('DRIVING_CONFIG')
        self.zone=zone;self.route_hash=route_sha256;self.envelope=envelope
        self.cruise=cruise_mps;self.entry=conflict_entry_m;self.exit=conflict_exit_m
        self.front=front_m;self.rear=rear_m;self.horizon=horizon_s;self.hold=clear_hold_s
        self.last_frame=None;self.last_time=None;self.fault=None
        self.state='APPROACH';self.must_exit=set();self.clear_since=None;self.details={}
        if type(controlled_single_crossing) is not bool or not finite(near_path_required_m) or near_path_required_m<=0:
            raise ValueError('DRIVING_SCOPE_CONFIG')
        self.controlled_single_crossing=controlled_single_crossing
        self.near_path_required=near_path_required_m
        self.stop_line=conflict_entry_m if stop_line_m is None else stop_line_m
        if not finite(self.stop_line):raise ValueError('SIGNAL_STOP_LINE')
        self.signal_entered=False;self.curve_intervals=tuple(curve_intervals)
        self.npc_route_contract=npc_route_contract
        self.clear_frames=[]
        if any(len(v)!=3 or not all(finite(x) for x in v) or v[1]<=v[0] or v[2]<=0 for v in self.curve_intervals):
            raise ValueError('CURVE_SPEED_INTERVAL')

    def _validate(self, observation, clock):
        if type(observation) is not DrivingObservation:raise ValueError('DRIVING_OBSERVATION')
        p=observation.path;s=observation.signal;c=observation.crossing
        if (type(p) is not ObservedPath or type(s) is not TrafficSignalObservation or
                type(c) is not CrossingObservation or p.route_sha256!=self.route_hash or
                p.scope!='SAMPLED_SWEPT_ROUTE_NOT_GLOBAL_CLEARANCE' or
                not all(finite(v) for v in (p.sensor_progress_m,p.clear_distance_m,p.requested_distance_m)) or
                not 0<=p.clear_distance_m<=p.requested_distance_m or
                type(p.calibration_verified) is not bool):raise ValueError('PATH_BINDING')
        for digest in (p.route_sha256,p.depth_sha256):
            if len(digest)!=64 or any(v not in '0123456789abcdef' for v in digest):raise ValueError('PATH_HASH')
        origins=(p.origin,observation.signal_origin)
        if any(type(o) is not MeasurementOrigin or not o.sensor_id or o.stamp.source is not Source.SENSOR for o in origins):
            raise ValueError('SENSOR_ORIGIN')
        stamps=[o.stamp for o in origins]+[s.stamp]
        if (any(x.source not in (Source.SENSOR,Source.DERIVED) or not x.valid or
                x.frame!=clock.frame or x.timestamp_s!=clock.timestamp_s for x in stamps) or
                c.zone_id!=self.zone.identity or c.coordinates!=self.zone.coordinates or
                not c.sensor_ids or c.stamp.source is not Source.SENSOR or
                len(set(t.sensor_track_id for t in c.tracks))!=len(c.tracks)):
            raise ValueError('INPUT_LINEAGE')
        if (c.stamp.source is not Source.SENSOR or not c.stamp.fresh(clock.timestamp_s,.1+1e-9,clock.frame) or
            any(t.stamp!=c.stamp for t in c.tracks)):
            raise ValueError('TRACK_MEASUREMENT_LINEAGE')
        if (any(type(t) is not CrossingTrack or not t.sensor_track_id or
                t.velocity_kind not in ('CARTESIAN_TRACK_ESTIMATE','SURFACE_WITH_FORWARD_ROUTE_BOUND') or
                not all(finite(v) for v in (t.x_m,t.y_m,t.half_x_m,t.half_y_m,t.vx_mps,t.vy_mps,t.uncertainty_m)) or
                min(t.half_x_m,t.half_y_m)<=0 or t.uncertainty_m<0 for t in c.tracks) or type(c.coverage_complete) is not bool or
                type(c.occluded) is not bool or not finite(c.assessed_horizon_s) or c.assessed_horizon_s<0):
            raise ValueError('TRACK_OR_COVERAGE')
        bounds=observation.route_bounds
        if type(bounds) is not tuple or len(bounds)!=len({b.track_id for b in bounds}):
            raise ValueError('ROUTE_BODY_BINDING')
        for b in bounds:
            if (type(b) is not RouteBodyBound or b.track_id not in {t.sensor_track_id for t in c.tracks} or
                len(b.route_sha256)!=64 or any(x not in '0123456789abcdef' for x in b.route_sha256) or
                not all(finite(x) for x in (b.rear_min_m,b.front_max_m,b.maximum_speed_mps,b.conflict_entry_m,b.conflict_exit_m)) or
                b.front_max_m<=b.rear_min_m or not 0<b.maximum_speed_mps<=10/3.6 or
                b.conflict_exit_m<=b.conflict_entry_m):raise ValueError('ROUTE_BODY_BOUND')
            if self.npc_route_contract is not None and (b.route_sha256,b.maximum_speed_mps,b.conflict_entry_m,b.conflict_exit_m)!=self.npc_route_contract:
                raise ValueError('NPC_ROUTE_CONTRACT_CHANGED')
        if any(t.velocity_kind=='SURFACE_WITH_FORWARD_ROUTE_BOUND' and t.sensor_track_id not in {b.track_id for b in bounds} for t in c.tracks):
            raise ValueError('SURFACE_IS_NOT_CARTESIAN_TRACK')
        if self.controlled_single_crossing and self.npc_route_contract is not None and len(bounds)!=len(c.tracks):
            raise ValueError('BOUNDED_SCENE_TRACK_REQUIRED')
        if not s.relevant or s.state not in (Signal.RED,Signal.YELLOW,Signal.GREEN,Signal.UNKNOWN):
            raise ValueError('SIGNAL_REQUIRED')
        if not finite(s.stop_line_distance_m):raise ValueError('SIGNAL_DISTANCE')

    def bind(self, observation, clock, estimate):
        if self.last_frame is not None and (clock.frame!=self.last_frame+1 or
                not isclose(clock.timestamp_s-self.last_time,.05,abs_tol=1e-7,rel_tol=0)):
            self.fault=self.fault or 'NON_CONSECUTIVE_DRIVING_INPUT'
        self.last_frame=clock.frame;self.last_time=clock.timestamp_s
        try:self._validate(observation,clock)
        except (ValueError,TypeError,AttributeError):
            self.fault=self.fault or 'INVALID_DRIVING_OBSERVATION'
        reasons=[];windows=[];cap=0.
        if not self.fault:
            p=observation.path;c=observation.crossing;s=observation.signal;e=self.envelope
            speed=estimate.ego.speed_mps
            if not finite(speed) or speed<0: self.fault='INVALID_SPEED'
            else:
                if speed>e.supported_speed_mps:self.fault='SPEED_ENVELOPE_EXCEEDED'
                ego_window=arrival_window(self.entry-p.sensor_progress_m-self.front,
                    self.exit-p.sensor_progress_m+self.rear,speed,e.speed_error_mps,e.position_margin_m,self.horizon)
                # A permitted acceleration can arrive earlier than constant speed.
                # Expand the interval down to the cruise-cap travel time, never
                # exclude a collision because the ego is currently slower.
                earliest=max(0.,self.entry-p.sensor_progress_m-self.front-e.position_margin_m)/max(self.cruise,speed+e.speed_error_mps)
                if earliest<=self.horizon:
                    ego_window=(min(earliest,ego_window[0]),ego_window[1]) if ego_window else (earliest,self.horizon)
                windows=conflict_windows(self.zone,c,ego_window,self.horizon,observation.route_bounds)
                risky={r['track_id'] for r in windows if r['collision_possible']}
                present={t.sensor_track_id:t for t in c.tracks}
                self.must_exit.update(risky)
                # A risky identity must be seen again outside its entire swept zone.
                bounded={b.track_id:b for b in observation.route_bounds}
                missing_exit={i for i in self.must_exit if i not in present or
                    (bounded[i].rear_min_m<=bounded[i].conflict_exit_m if i in bounded else
                     occupancy_interval(present[i],self.zone,self.horizon) is not None)}
                unknown=(not c.coverage_complete or c.occluded or not c.free_space_evidence or
                         c.assessed_horizon_s<self.horizon or not p.calibration_verified)
                upstream_room=max(0.,self.stop_line-p.sensor_progress_m-self.front-1.)
                bounded_approach=(self.controlled_single_crossing and self.state=='APPROACH' and
                    not self.must_exit and upstream_room>e.stopping_distance(speed))
                if self.controlled_single_crossing:
                    # Isolated, prevalidated one-NPC scene only. A currently
                    # measured full-body bound is mandatory; empty detections
                    # never grant permission and global coverage stays false.
                    retired=(self.state in ('RESUME','POST_INTERSECTION') and not self.must_exit)
                    # Unresolved crossing coverage is not local path occupancy.
                    # Only initial upstream motion may use independent depth proof;
                    # it never clears a risky identity or grants junction entry.
                    local_approach=bounded_approach and not c.tracks
                    unknown=(c.coverage_complete or c.free_space_evidence is not None or (c.occluded and not local_approach) or
                        (len(c.tracks)!=1 and not ((retired or bounded_approach) and len(c.tracks)==0)) or
                        not p.calibration_verified or p.clear_distance_m<self.near_path_required)
                if risky:reasons.append('SENSOR_COLLISION_WINDOW');self.state='YIELD'
                if missing_exit:reasons.append('RISK_EXIT_NOT_OBSERVED')
                if unknown:reasons.append('SPACE_OR_CONFLICT_COVERAGE_UNKNOWN')
                if not self.signal_entered and s.state is not Signal.GREEN:reasons.append('RGB_SIGNAL_NOT_GREEN')
                if reasons:self.clear_since=None;self.clear_frames=[]
                elif self.state=='YIELD':
                    self.clear_since=c.stamp.timestamp_s if self.clear_since is None else self.clear_since
                    if c.stamp.frame not in self.clear_frames:self.clear_frames.append(c.stamp.frame)
                    if c.stamp.timestamp_s-self.clear_since<self.hold or (self.controlled_single_crossing and len(self.clear_frames)<3):reasons.append('CLEAR_HOLD')
                    else:self.state='RESUME';self.must_exit.clear()
                cap=min(self.cruise,e.admissible_speed(p.clear_distance_m))
                if self.controlled_single_crossing:
                    cap=min(self.cruise,e.admissible_speed(p.clear_distance_m))
                    if bounded_approach and (not c.tracks or s.state is not Signal.GREEN):
                        cap=min(cap,e.admissible_speed(upstream_room))
                    # Long-range RGB/Radar conflict evidence and near-field
                    # depth are different responsibilities. No invented 60m
                    # depth clearance or 4.5m sensor detection range.
                    for begin,end,limit in self.curve_intervals:
                        if p.sensor_progress_m+self.front<end:
                            room=max(0.,begin-p.sensor_progress_m-self.front)
                            cap=min(cap,sqrt(limit**2+2*e.deceleration_mps2*max(0.,room-speed*e.delay_s)))
                elif e.stopping_distance(speed)>p.clear_distance_m:reasons.append('OBSERVED_PATH_TOO_SHORT')
                # Red/yellow use front-bumper stopline minus 1 m. No artificial 8 m stop.
                if not self.signal_entered and s.state in (Signal.RED,Signal.YELLOW):
                    cap=min(cap,e.admissible_speed(max(0.,s.stop_line_distance_m-1.)))
                if reasons or self.fault:cap=0.
                if (not self.signal_entered and p.sensor_progress_m+self.front>=self.stop_line):
                    if reasons or s.state is not Signal.GREEN:
                        self.fault=self.fault or 'SIGNAL_ENTRY_NOT_VERIFIED';cap=0.
                    else:self.signal_entered=True
                if not reasons and p.sensor_progress_m-self.rear>self.exit:self.state='POST_INTERSECTION'
        if self.fault:cap=0.;reasons.append(self.fault)
        if cap==0 and not reasons:reasons.append('NO_OBSERVED_MOTION_ROOM')
        self.details=dict(state=self.state,fault=self.fault,reasons=list(reasons),
            collision_windows=windows,unresolved_risk_tracks=sorted(self.must_exit),cap_mps=cap,
            actual_calibration_claim=False,global_clearance=False)
        def constrain(base):
            target=replace(base,speed_mps=min(base.speed_mps,cap),
                stop_required=base.stop_required or cap==0.,reasons=(*base.reasons,*reasons))
            self.details.update(base_target=asdict(base),constrained_target=asdict(target))
            return target
        constrain.driving_owner=self
        return constrain
