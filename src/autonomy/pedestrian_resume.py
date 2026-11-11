"""Selected F01 restart constraint. No actor, transport, Controller or tick access.

The old permanent-stop policy is deliberately a separate selection. Clearance
is an expiring sensor measurement, never an NPC completion flag or an absence.
"""
from dataclasses import dataclass, replace, asdict
from math import isfinite, sqrt, isclose
from .sensor_contract import MeasurementOrigin
from .types import Source
from .scenario_conflict import validate_packet
from .m3_urban_ego import project_static

PROFILE = 'remote_pedestrian_resume20_v1'
SCHEMA = 'autonomy.scenario.pedestrian_resume.v1'
POLICY = 'pedestrian_observed_resume_v1'


@dataclass(frozen=True)
class PersonPathEnvelope:
    index: int
    s_min_m: float | None
    s_max_m: float | None
    lateral_min_m: float | None
    lateral_max_m: float | None
    observed: bool
    reason: str
    bbox_xyxy_px: tuple[float, ...] | None = None


@dataclass(frozen=True)
class PersonMeasurement4s:
    index: int
    confidence: float
    depth_distance_m: float | None


@dataclass(frozen=True)
class WeakPathRegion4s:
    raw_index: int
    confidence: float
    bbox_xyxy_px: tuple[float, ...]
    start_s_m: float | None
    end_s_m: float | None
    status: str


@dataclass(frozen=True)
class LossEvidence4s:
    policy: str
    frame: int
    timestamp_s: float
    detector_fresh: bool
    measurements: tuple[PersonMeasurement4s, ...]
    weak_regions: tuple[WeakPathRegion4s, ...]


@dataclass(frozen=True)
class PedestrianClearance:
    run_id: str
    session_id: str
    world_id: int
    ego_id: int
    route_sha256: str
    depth: MeasurementOrigin
    rgb: MeasurementOrigin
    depth_sha256: str
    rgb_sha256: str
    progress_m: float
    visible_distance_m: float
    person_count: int
    body_lateral_min_m: float | None
    body_lateral_max_m: float | None
    body_observed: bool
    calibrated: bool
    reason: str
    candidates: tuple[PersonPathEnvelope, ...] = ()
    path_half_width_m: float = 0.
    loss_4s: LossEvidence4s | None = None


def validate_clearance(c, binding, packet, clock, route_sha=None):
    if type(c) is not PedestrianClearance:
        raise ValueError('F01_CLEARANCE_REQUIRED')
    if tuple(getattr(c,k) for k in ('run_id','session_id','world_id','ego_id')) != tuple(
            getattr(binding,k) for k in ('run_id','session_id','world_id','ego_id')):
        raise ValueError('F01_CLEARANCE_BINDING')
    if route_sha is not None and c.route_sha256 != route_sha:
        raise ValueError('F01_CLEARANCE_ROUTE')
    for value in (c.route_sha256,c.depth_sha256,c.rgb_sha256):
        if len(value)!=64 or any(k not in '0123456789abcdef' for k in value):raise ValueError('F01_CLEARANCE_HASH')
    for origin in (c.depth,c.rgb):
        s=origin.stamp
        if (not origin.sensor_id or s.source is not Source.SENSOR or not s.valid or
                s.frame!=clock.frame or s.timestamp_s!=clock.timestamp_s):
            raise ValueError('F01_CLEARANCE_CURRENT_SENSOR')
    if c.depth.sensor_id==c.rgb.sensor_id or c.rgb!=packet.evidence[1].origins[0] or c.rgb_sha256!=packet.rgb_sha256:
        raise ValueError('F01_CLEARANCE_RGB_MIX')
    if (not all(isfinite(v) for v in (c.progress_m,c.visible_distance_m)) or
            not 0<=c.visible_distance_m<=40 or type(c.person_count) is not int or not 0<=c.person_count<=32 or
            type(c.body_observed) is not bool or type(c.calibrated) is not bool or not 0<len(c.reason)<=128):
        raise ValueError('F01_CLEARANCE_VALUES')
    bounds=(c.body_lateral_min_m,c.body_lateral_max_m)
    if c.body_observed:
        if c.person_count<1 or any(v is None or not isfinite(v) for v in bounds) or bounds[0]>=bounds[1]:
            raise ValueError('F01_CLEARANCE_BODY')
    elif any(v is not None for v in bounds):raise ValueError('F01_CLEARANCE_UNKNOWN_BODY')
    if (len(c.candidates)!=c.person_count or not 1.5<=c.path_half_width_m<=5. or
            tuple(v.index for v in c.candidates)!=tuple(range(c.person_count))):
        raise ValueError('F01_PATH_CANDIDATE_SET')
    for v in c.candidates:
        values=(v.s_min_m,v.s_max_m,v.lateral_min_m,v.lateral_max_m)
        if type(v) is not PersonPathEnvelope or type(v.observed) is not bool or not 0<len(v.reason)<=128:
            raise ValueError('F01_PATH_CANDIDATE_TYPE')
        b=v.bbox_xyxy_px
        if b is None or len(b)!=4 or not all(isfinite(x) for x in b) or not (0<=b[0]<b[2]<=1280 and 0<=b[1]<b[3]<=720):
            raise ValueError('F01_PATH_IMAGE_ENVELOPE')
        if v.observed:
            if any(x is None or not isfinite(x) for x in values) or v.s_min_m>=v.s_max_m or v.lateral_min_m>=v.lateral_max_m:
                raise ValueError('F01_PATH_CANDIDATE_INTERVAL')
        elif any(x is not None for x in values):raise ValueError('F01_PATH_UNKNOWN_INTERVAL')
    if c.body_observed != (bool(c.candidates) and all(v.observed for v in c.candidates)):
        raise ValueError('F01_PATH_AGGREGATE')
    if c.loss_4s is not None:
        from .pedestrian_last_valid_4s import validate_evidence
        validate_evidence(c,clock)


def reachable_envelope(last, measured_s, now, *, maximum_speed_mps=None, horizon_s=.35):
    """Conditional set propagation, NOT an inferred human speed guarantee.

    The selected F01 config supplies no validated anonymous-candidate motion
    bound. None therefore means an unbounded region, serialized without Inf.
    Tests may supply a bound to check the mathematics; NPC speed/actor count
    and a finite observed velocity are never converted into such a bound.
    """
    if not isfinite(now) or not isfinite(horizon_s) or horizon_s<0:
        raise ValueError('F01_REACHABILITY_CLOCK')
    if last is None or measured_s is None:
        return dict(status='NO_VALID_POSITION',age_s=None,radius_m=None,envelope=None,bound_mps=None)
    if not isfinite(measured_s) or measured_s>now+1e-7:
        raise ValueError('F01_REACHABILITY_TIME_ORDER')
    age=max(0.,now-measured_s)
    if maximum_speed_mps is None:
        return dict(status='UNBOUNDED_NO_VALIDATED_MOTION_BOUND',age_s=age,radius_m=None,envelope=None,bound_mps=None)
    if not isfinite(maximum_speed_mps) or maximum_speed_mps<=0:
        raise ValueError('F01_REACHABILITY_BOUND')
    radius=maximum_speed_mps*(age+horizon_s)
    envelope=replace(last,s_min_m=last.s_min_m-radius,s_max_m=last.s_max_m+radius,
        lateral_min_m=last.lateral_min_m-radius,lateral_max_m=last.lateral_max_m+radius,
        reason='CONDITIONAL_REACHABLE_SET_NOT_CURRENT_MEASUREMENT')
    return dict(status='CONDITIONAL_FINITE_BOUND',age_s=age,radius_m=radius,envelope=envelope,
                bound_mps=maximum_speed_mps,horizon_s=horizon_s)


class PathDeparture:
    """Sensor-coordinate continuity, no identity or scenario actor-count input.

    Every plausible predecessor must be accounted for. Missing candidates are
    retained while waiting, never converted into an empty/clear observation.
    Away or stationary outside is allowed; an inward trend resets confirmation.
    """
    def __init__(self, *, motion_bound_mps=None):
        self.previous=();self.anchor=();self.since=None;self.reason='NO_PATH_EVIDENCE'
        self.unresolved=();self.unresolved_overflow=False
        self.tracks=[];self.next_track=1;self.memory_clock=None;self.missing_blockers=[]
        # No online binding exists for this optional conditional model. The
        # operating state owner deliberately selects None; no NPC-derived bound.
        self.motion_bound_mps=motion_bound_mps;self.horizon_s=.35;self.memory_clear=False

    def observe_memory(self,c,now,progress):
        """Keep last object evidence separate from fresh path-space evidence.

        Preserve last valid evidence through measurement degradation. A lost
        region expands with elapsed time and a separately justified motion bound;
        without that bound it is unbounded. A longitudinal Depth prefix does not
        observe the lateral region and cannot bound an unseen object's movement.
        """
        continuous=self.memory_clock is None or isclose(now-self.memory_clock,.05,abs_tol=1e-7)
        self.memory_clock=now
        frame=getattr(getattr(getattr(c,'depth',None),'stamp',None),'frame',None)
        matches=[]
        for v in c.candidates:
            matches.append([i for i,t in enumerate(self.tracks) if
                (v.observed and t['last'] is not None and
                 abs(self.center(v)[0]-self.center(t['last'])[0])<=2. and
                 abs(self.center(v)[1]-self.center(t['last'])[1])<=1.) or
                (t['last'] is None and self.overlaps(v.bbox_xyxy_px,t['bbox'])) or
                (not v.observed and self.overlaps(v.bbox_xyxy_px,t['bbox']))])
        # A single observation close to multiple prior hypotheses cannot erase
        # a different missing silhouette. Keep ambiguous unmatched branches;
        # their outside-space certificate, not a fabricated identity, must clear.
        matches=[m if len(m)<=1 else [i for i in m if self.overlaps(v.bbox_xyxy_px,self.tracks[i]['bbox'])]
                 for v,m in zip(c.candidates,matches)]
        assigned=set();jobs=[]
        # Preserve each hypothesis. Ambiguous correspondence expands its
        # position envelope over all compatible observations; detection boxes
        # remain separate and no actor identity is selected or invented.
        for i,t in enumerate(self.tracks):
            compatible=[v for v,m in zip(c.candidates,matches) if i in m]
            if not compatible:continue
            if all(v.observed for v in compatible):
                v=replace(compatible[0],s_min_m=min(v.s_min_m for v in compatible),
                    s_max_m=max(v.s_max_m for v in compatible),
                    lateral_min_m=min(v.lateral_min_m for v in compatible),
                    lateral_max_m=max(v.lateral_max_m for v in compatible))
            else:v=next(v for v in compatible if not v.observed)
            assigned.add(i);jobs.append((t,v));t['association_count']=len(compatible)
        for v,m in zip(c.candidates,matches):
            if m:continue
            if len(self.tracks)>=64:self.unresolved_overflow=True;continue
            t=dict(id=self.next_track,first_frame=frame,last_frame=frame,bbox=v.bbox_xyxy_px,
                   last=None,samples=0,anchor=None,nonclosing=False,safe_since=None,unknown=True,
                   trend_mps=None,last_safe_frame=None,last_safe_evidence=None,association_count=0)
            self.next_track+=1;self.tracks.append(t);assigned.add(len(self.tracks)-1);jobs.append((t,v))
        for t,v in jobs:
            old=t['last'];t['last_frame']=frame;t['bbox']=v.bbox_xyxy_px;t['unknown']=not v.observed
            t['last_seen_s']=now
            t['current_measurement_valid']=v.observed;t['current_measurement_reason']=v.reason
            if v.observed:
                away=old is None or abs(self.center(v)[1])+.10>=abs(self.center(old)[1])
                outside=(v.lateral_min_m>=c.path_half_width_m+2. or v.lateral_max_m<=-c.path_half_width_m-2.)
                anchor=t['anchor']
                nonclosing=away and (anchor is None or abs(self.center(v)[1])+.10>=anchor)
                if old is not None and t.get('last_measured_s') is not None:
                    t['trend_mps']=(abs(self.center(v)[1])-abs(self.center(old)[1]))/max(.05,now-t['last_measured_s'])
                if not outside or not nonclosing:
                    t['samples']=0;t['safe_since']=None;t['anchor']=None
                else:
                    t['samples']+=1
                    if anchor is None:t['anchor']=abs(self.center(v)[1])
                    t['last_safe_frame']=frame;t['last_safe_evidence']=asdict(v)
                    t['last_safe_time_s']=now
                t['nonclosing']=outside and nonclosing;t['last']=v;t['last_measured_s']=now
                t['last_valid_frame']=frame
                t['last_valid_sensor_hashes']={k:getattr(c,k,None) for k in ('rgb_sha256','depth_sha256')}
                t['last_valid_quality']='FULL_BOX_DEPTH_ENVELOPE_WITH_EXISTING_RANGE_AND_PROJECTION_MARGINS'
                t['last_valid_gap_m']=max(v.lateral_min_m-c.path_half_width_m,-v.lateral_max_m-c.path_half_width_m,0.)
            else:
                # Current invalidity revokes permission, not the historical
                # measurement, sample count or last measured movement trend.
                t['safe_since']=None
        self.missing_blockers=[]
        for i,t in enumerate(self.tracks):
            t['present']=i in assigned;v=t['last']
            # Existing sensor producer proves the complete swept-body prefix,
            # not merely that the detector returned no boxes. Reserve another
            # 2m beyond the remembered longitudinal uncertainty interval.
            end=v.s_max_m+2. if v is not None else None
            start=max(progress+2.45,v.s_min_m-2.) if v is not None else None
            if start is not None:start=min(start,end)
            coverage=(c.calibrated and getattr(c,'visible_distance_m',0.)>0 and end is not None and
                      end<=progress+2.45+getattr(c,'visible_distance_m',0.))
            outside=v is not None and (v.lateral_min_m>=c.path_half_width_m+2. or v.lateral_max_m<=-c.path_half_width_m-2.)
            uncertain=not t['present'] or t['unknown']
            reach=reachable_envelope(v,t.get('last_measured_s'),now,
                maximum_speed_mps=self.motion_bound_mps,horizon_s=self.horizon_s)
            t['reachability']=reach;rv=reach['envelope']
            separated=rv is not None and (rv.lateral_min_m>=c.path_half_width_m+2. or rv.lateral_max_m<=-c.path_half_width_m-2.)
            # Preserve the measured prefix gate, but never confuse it with
            # observation of the candidate's lateral reachable set.
            t['lateral_reachable_region_observed']=False
            t['reachable_path_separated']=bool(separated)
            eligible=outside and t['nonclosing'] and t['samples']>=2 and (not uncertain or separated)
            if not continuous or not coverage or not eligible:t['safe_since']=None
            elif t['safe_since'] is None:t['safe_since']=now
            proven=t['safe_since'] is not None and now-t['safe_since']>=.5-1e-7
            t['path_region_s_m']=[start,end];t['current_space_frame']=frame if coverage else None
            t['current_space_observed']=bool(coverage);t['last_safety_proven']=bool(proven)
            t['state']=('DEGRADED_WITH_LAST_VALID_POSITION' if t['unknown'] and t['present'] and v is not None else
                        'CURRENT_UNKNOWN' if t['unknown'] and t['present'] else
                        'CURRENT_OBSERVED' if t['present'] else
                        'LOST_REACHABLE_SET_SEPARATED' if proven else
                        'LOST_WITH_LAST_VALID_POSITION' if v is not None else
                        'LOST_UNLOCALIZED' if v is None else
                        'LOST_PATH_RISK_UNRESOLVED')
            t['blocking']=uncertain and not proven
            if t['blocking']:self.missing_blockers.append(t['id'])

    def diagnostics(self):
        def plain(v):
            if isinstance(v,PersonPathEnvelope):return plain(asdict(v))
            if isinstance(v,dict):return {k:plain(x) for k,x in v.items()}
            if isinstance(v,(tuple,list)):return [plain(x) for x in v]
            return v
        tracks=[]
        for t in self.tracks:
            tracks.append(plain(t))
        return dict(reason=self.reason,tracks=tracks,missing_blockers=list(self.missing_blockers),
                    unlocalized_rgb_regions=[list(v) if v is not None else None for v in self.unresolved],
                    overflow=self.unresolved_overflow,identity_claim='NONE',
                    scope='LAST_VALID_MEASUREMENT_PLUS_REACHABLE_SET_NOT_FROZEN_CURRENT_POSITION',
                    motion_bound_basis='UNBOUND' if self.motion_bound_mps is None else 'CONDITIONAL_MODEL_ONLY',
                    shared_observation_groups=[dict(bbox=list(b),hypotheses=[t['id'] for t in self.tracks if t['present'] and t['bbox']==b])
                        for b in dict.fromkeys(t['bbox'] for t in self.tracks if t['present'])
                        if sum(t['present'] and t['bbox']==b for t in self.tracks)>1])

    @staticmethod
    def overlaps(a,b):
        if a is None or b is None:return False
        area=max(0.,min(a[2],b[2])-max(a[0],b[0]))*max(0.,min(a[3],b[3])-max(a[1],b[1]))
        union=(a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-area
        return union>0 and area/union>=.2

    @staticmethod
    def center(v):return ((v.s_min_m+v.s_max_m)/2,(v.lateral_min_m+v.lateral_max_m)/2)

    def retain_visible(self,current):
        visible=tuple(v for v in current if v.observed)
        missing=tuple(p for p in self.previous if not any(
            abs(self.center(v)[0]-self.center(p)[0])<=2. and
            abs(self.center(v)[1]-self.center(p)[1])<=1. for v in visible))
        if len(visible)+len(missing)<=64:self.previous=visible+missing
        else:self.unresolved_overflow=True

    def observe(self,c,now,progress,route_length,*,horizon_s=.35):
        self.horizon_s=horizon_s;self.memory_clear=False
        current=c.candidates
        self.observe_memory(c,now,progress)
        # A conditional finite set may account for a degraded/lost candidate.
        # This does not alter or relabel the original sensor measurements.
        modeled=tuple(t['reachability']['envelope'] for t in self.tracks
            if (not t['present'] or t['unknown']) and t['last_safety_proven'])
        if self.missing_blockers:
            self.retain_visible(current);self.since=None;self.anchor=()
            self.reason='PATH_REACHABLE_REGION_UNPROVEN';return False
        if modeled:
            current=tuple(v for v in current if v.observed)+modeled
            self.memory_clear=bool(current)
        # Preserve unlocalized RGB hypotheses through occlusion/loss. An
        # unrelated newly measured box cannot erase one merely by restoring
        # the old count. Only overlapping fresh image evidence can resolve it.
        missing=tuple(b for b in self.unresolved if not any(self.overlaps(b,v.bbox_xyxy_px) for v in current))
        unresolved=tuple(dict.fromkeys((*missing,*(v.bbox_xyxy_px for v in current if not v.observed))))
        if len(unresolved)>64:self.unresolved_overflow=True
        self.unresolved=unresolved[:64]
        if not c.calibrated or not current or not all(v.observed for v in current):
            self.retain_visible(current)
            self.since=None;self.anchor=();self.reason='PATH_POSITION_UNKNOWN';return False
        if self.unresolved or self.unresolved_overflow:
            self.retain_visible(current)
            self.since=None;self.anchor=();self.reason='PATH_UNLOCALIZED_CANDIDATE_LOST';return False
        # Strictly selected straight route: intervals enclose the full silhouette
        # plus existing range/RGB uncertainty. The swept lateral envelope is
        # at least the unchanged 1.5m Depth corridor and own half-width + .5m.
        safe=all((v.s_max_m<progress-2.46 or v.s_min_m>route_length+2.45 or
                  v.lateral_min_m>=c.path_half_width_m or v.lateral_max_m<=-c.path_half_width_m)
                 for v in current)
        matches=[[i for i,p in enumerate(self.previous)
                  if abs(self.center(v)[0]-self.center(p)[0])<=2. and
                     abs(self.center(v)[1]-self.center(p)[1])<=1.] for v in current]
        covered={i for m in matches for i in m}
        resolved={t['last'] for t in self.tracks if not t['present'] and t['last_safety_proven'] and t['last'] is not None}
        covered.update(i for i,p in enumerate(self.previous) if p in resolved)
        if self.previous and len(covered)!=len(self.previous):
            # Keep observing matched candidates while retaining the missing
            # hypotheses. Freezing the whole set here would lose a continuously
            # visible walking candidate when an unrelated box flickers.
            missing=tuple(v for i,v in enumerate(self.previous) if i not in covered)
            if len(current)+len(missing)<=64:self.previous=tuple(current)+missing
            self.since=None;self.anchor=();self.reason='PATH_CANDIDATE_LOST_OR_ASSOCIATION_UNKNOWN';return False
        if self.missing_blockers:
            self.previous=current;self.since=None;self.anchor=();self.reason='PATH_LOST_REGION_NOT_PROVEN_FREE';return False
        new=bool(self.previous) and any(not m for m in matches)
        inward=any(abs(self.center(v)[1])+ .10 < abs(self.center(self.previous[i])[1])
                   for v,m in zip(current,matches) for i in m)
        self.previous=current
        if not safe or inward or new:
            self.since=None;self.anchor=();self.reason='PATH_INTRUSION' if not safe else 'PATH_INWARD_OR_NEW_CANDIDATE';return False
        if self.since is None:
            self.since=now;anchors=tuple((v,) for v in current)
        else:
            # Carry every plausible origin through adjacent observations. A
            # fresh wide search against the first frame could incorrectly pair
            # two distinct stationary candidates and invent an inward trend.
            anchors=tuple(tuple({p for i in m for p in self.anchor[i]}) for m in matches)
        self.anchor=anchors
        # Full-window trend prevents slowly approaching objects from satisfying
        # a sequence of individually small frame displacements.
        nonclosing=all(m and all(abs(self.center(v)[1])+.10>=abs(self.center(p)[1]) for p in m)
                       for v,m in zip(current,anchors))
        if not nonclosing:
            self.since=None;self.anchor=();self.reason='PATH_INWARD_TREND';return False
        self.reason='ALL_CANDIDATES_OUTSIDE_NONAPPROACHING'
        # The state owner's clear_since applies the existing .5s window.
        return True


class PedestrianObservedResume:
    """One state owner in ScenarioCoreBridge; all other stops remain in base."""
    def __init__(self, prepared, binding):
        self.prepared=prepared;self.binding=binding
        self.state='APPROACH';self.fault=None;self.last=None
        self.risk_seen=False;self.stopped_since=None;self.clear_since=None
        self.released=False;self.cap=0.;self.detail=None;self.sensor_ids=None
        self.departure=PathDeparture()
        selected=prepared.config.get('resume_policy',POLICY)
        if selected != POLICY:
            from .pedestrian_last_valid_4s import POLICY as LAST_VALID_POLICY,LastValid4s
            if selected not in (LAST_VALID_POLICY,'pedestrian_one_shot_yield_v1'):raise ValueError('F01_UNKNOWN_RESUME_POLICY')
            self.departure=LastValid4s()

    def constrain(self, base, ego, packet, clock, clearance):
        p=self.prepared;c=p.config['f01'];now=clock.timestamp_s
        was_released=self.released
        completed=getattr(self,'pedestrian_yield_completed',False)
        try:
            validate_packet(packet,self.binding,clock,config=c)
            validate_clearance(clearance,self.binding,packet,clock,p.binding.route_sha256)
            selected=p.config.get('resume_policy',POLICY)
            if selected!=POLICY and (clearance.loss_4s is None or clearance.loss_4s.policy!=selected):
                raise ValueError('F01_RESUME_POLICY_EVIDENCE_MIX')
            ids=(clearance.depth.sensor_id,clearance.rgb.sensor_id)
            if self.sensor_ids is not None and ids!=self.sensor_ids:raise ValueError('F01_CLEARANCE_SENSOR_CHANGED')
            self.sensor_ids=ids
            if (not ego.stamp.valid or ego.stamp.source not in (Source.SENSOR,Source.DERIVED) or
                    ego.stamp.frame!=clock.frame or ego.stamp.timestamp_s!=now or
                    not isfinite(ego.speed_mps) or ego.speed_mps<0):raise ValueError('F01_RESUME_SENSOR_POSE')
            s=project_static(p.route,ego.position).s
            if not isclose(s,clearance.progress_m,abs_tol=1e-5):raise ValueError('F01_CLEARANCE_POSE_MIX')
            if self.last is not None and (clock.frame!=self.last.frame+1 or not isclose(now-self.last.timestamp_s,.05,abs_tol=1e-7)):
                raise ValueError('F01_RESUME_FRAME_CONTINUITY')
            self.last=clock
            e=packet.evidence[1]
            if any(x.reason=='CONFLICT_CAPACITY_STOP' and (not completed or x.feature!='pedestrian') for x in packet.evidence):self.fault='CAPACITY_STOP'
            if not completed and clearance.reason=='PERSON_CAPACITY_UNKNOWN':self.fault='CAPACITY_STOP'
            if any(not x.stamp.fresh(now,.1,clock.frame) or x.status in ('INVALID','STALE') for x in packet.evidence):self.fault='INVALID_RISK_EVIDENCE'
            independent_risk=completed and any(x.feature!='pedestrian' and x.status=='RISK' for x in packet.evidence)
            risk=any(x.status=='RISK' for x in packet.evidence)
            path_clear=True if completed else self.departure.observe(clearance,now,s,p.route.length,horizon_s=.35+ego.speed_mps/2.)
            if completed and (not clearance.loss_4s.detector_fresh):self.fault='INVALID_RISK_EVIDENCE'
            # A fresh measured candidate intersecting the swept body is a veto
            # even if the older fixed crossing-zone packet has no RISK label.
            path_risk=any(v.observed and v.s_max_m>=s-c['front_m'] and
                          v.s_min_m<=p.route.length+c['front_m'] and
                          v.lateral_min_m<clearance.path_half_width_m and
                          v.lateral_max_m> -clearance.path_half_width_m for v in clearance.candidates)
            risk = (risk or path_risk) and not completed
            if not completed and self.released and clearance.candidates and not clearance.body_observed and not self.departure.memory_clear:
                self.released=False;self.clear_since=None;self.state='HOLD'
            if not completed and self.released and (self.departure.missing_blockers or self.departure.unresolved or self.departure.unresolved_overflow):
                self.released=False;self.clear_since=None;self.state='HOLD'
            if risk:
                self.risk_seen=True;self.released=False;self.state='BRAKE_YIELD';self.clear_since=None
                # A new/current hazard starts a new departure episode. Evidence
                # from the approach cannot prove clearance for this episode.
                # Rebase on ALL currently measured candidates, never on GT or
                # a selected person identity; unknown current candidates still
                # block every clearance observation below.
                self.departure.previous=tuple(v for v in clearance.candidates if v.observed)
                self.departure.anchor=();self.departure.since=None
            if was_released and not self.released:
                self.stopped_since=None
                if hasattr(self.departure,'set_release'):self.departure.set_release(False)
            if not self.released and self.risk_seen:
                if ego.speed_mps<=.2:
                    if self.stopped_since is None:self.stopped_since=now
                    self.state='HOLD'
                else:self.stopped_since=None
                stopped=self.stopped_since is not None and now-self.stopped_since>=1.-1e-7
                needed=max(6.,p.config['crossing_s_m']-s-c['front_m']+3.)
                clear=(stopped and not risk and path_clear and clearance.calibrated and (clearance.body_observed or self.departure.memory_clear) and
                       clearance.visible_distance_m>=needed)
                if clear:
                    self.state='CLEARANCE_CONFIRM'
                    if self.clear_since is None:self.clear_since=now
                    if now-self.clear_since>=.5-1e-7 and not self.fault:
                        self.released=True;self.state='RESUME';self.cap=0.
                else:self.clear_since=None
            # Depth prefix limits all commanded travel, including after release.
            # 0.35s sensor/control/guard budget and 2m reserve, model a=2m/s².
            space=clearance.visible_distance_m if clearance.calibrated else 0.
            space_cap=max(0.,sqrt(.7*.7+4.*max(0.,space-2.))-.7)
            boundary=max(0.,p.config['crossing_s_m']-2.-s-c['front_m']-2.)
            limit=min(20/3.6,space_cap)
            if independent_risk:limit=0.
            if not self.risk_seen:limit=min(limit,sqrt(4.*boundary))
            if self.risk_seen and not self.released:limit=0.
            if self.released:
                self.cap=min(limit,self.cap+.05)  # target recovery at 1m/s²; existing Controller owns actuation
                limit=self.cap
                if s>p.config['crossing_s_m']+3.:self.state='ROUTE_CRUISE'
            if self.fault:limit=0.;self.state='FAULT_HOLD'
            if self.fault:self.released=False
            if hasattr(self.departure,'set_release'):self.departure.set_release(self.released)
            reason=('pedestrian_resume_fault_hold' if self.fault else 'independent_crossing_risk_hold' if independent_risk else 'pedestrian_one_shot_completed_depth_limited' if completed else 'pedestrian_sensor_clear_resume' if self.released
                    else 'pedestrian_yield_hold' if self.risk_seen else 'pedestrian_observed_approach')
            speed=min(base.speed_mps,limit)
            target=replace(base,speed_mps=speed,stop_required=base.stop_required or speed==0.,reasons=(*base.reasons,reason))
            self.detail=dict(state=self.state,reason=reason,fault=self.fault,risk_seen=self.risk_seen,
                held=self.risk_seen and not self.released,released=self.released,cap_mps=limit,
                clearance_since_s=self.clear_since,stopped_since_s=self.stopped_since,progress_m=s,
                base_target=asdict(base),clearance=asdict(clearance),path_departure=self.departure.diagnostics())
            return target
        except (ValueError,TypeError,AttributeError):
            self.fault='INVALID_CONTRACT';self.released=False;self.state='FAULT_HOLD'
            if hasattr(self.departure,'set_release'):self.departure.set_release(False)
            raise


def check_reply(proof,target,request):
    """Stateless reply bound; temporal state has one owner in the remote core."""
    from .ros2_contract import _scenario_value,_scenario_plain
    from .types import MotionTarget
    fields={'state','reason','fault','risk_seen','held','released','cap_mps','clearance_since_s','stopped_since_s','progress_m','base_target','clearance','path_departure'}
    if set(proof)!=fields or proof['clearance']!=_scenario_plain(request.clearance):raise ValueError('F01_RESUME_PROOF')
    if any(type(proof[k]) is not bool for k in ('risk_seen','held','released')):raise ValueError('F01_RESUME_STATE')
    one=proof['path_departure'].get('one_shot')
    completed=False
    if request.clearance.loss_4s is not None and request.clearance.loss_4s.policy=='pedestrian_one_shot_yield_v1' and one is None:
        raise ValueError('F01_ONE_SHOT_PROOF_REQUIRED')
    if one is not None:
        from .pedestrian_one_shot import POLICY as ONE
        if (request.clearance.loss_4s is None or request.clearance.loss_4s.policy!=ONE
                or one.get('policy')!=ONE or type(one.get('pedestrian_yield_completed')) is not bool):
            raise ValueError('F01_ONE_SHOT_PROOF_SCOPE')
        completed=one['pedestrian_yield_completed']
        if completed:
            r=one.get('completion')
            if (not isinstance(r,dict) or r.get('run_id')!=request.binding.run_id
                    or r.get('session_id')!=request.binding.session_id or r.get('ego_id')!=request.binding.ego_id
                    or type(r.get('request_frame')) is not int or r['request_frame']>=request.clock.frame
                    or r.get('readback_frame')!=r['request_frame']+1):raise ValueError('F01_ONE_SHOT_PROOF_RECEIPT')
    cap=proof['cap_mps'];b=_scenario_value(proof['base_target'],MotionTarget,wire=True)
    if (not isfinite(cap) or not 0<=cap<=20/3.6 or
            ((proof['held'] or proof['fault'] is not None or any((e.status=='RISK' or e.reason=='CONFLICT_CAPACITY_STOP') and (not completed or e.feature!='pedestrian') for e in request.pedestrian.evidence)) and cap!=0.) or
            target!=replace(b,speed_mps=min(b.speed_mps,cap),stop_required=b.stop_required or min(b.speed_mps,cap)==0.,
                           reasons=(*b.reasons,proof['reason']))):raise ValueError('F01_RESUME_TARGET')
