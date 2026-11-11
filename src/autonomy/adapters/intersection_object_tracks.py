"""R85 sensor-supported whole-body bounds on an explicit forward-only NPC route.

No current actor pose, velocity or ID enters this producer. RGB/Radar supports
an interval, not an object centre. A static maximum vehicle diameter encloses
unseen body parts. Forward-only motion is a scene restriction, not an inferred
velocity. Ambiguous associations or lost identity do not create clearance.
"""
from dataclasses import dataclass
from math import dist, isfinite
import hashlib,json
from ..crossing_yield import CrossingObservation,CrossingTrack
from ..intersection_driving import RouteBodyBound
from ..scenario_continuity import iou
from ..types import Source
from .scenario_intersection_scene import project

@dataclass(frozen=True)
class BodyPrior:
    diameter_m:float
    speed_limit_mps:float
    position_error_m:float
    evidence_sha256:str
    def validate(self):
        if (not all(isfinite(x) for x in (self.diameter_m,self.speed_limit_mps,self.position_error_m)) or
            not 1<self.diameter_m<=12 or not 0<self.speed_limit_mps<=10/3.6 or
            not .1<=self.position_error_m<=1 or len(self.evidence_sha256)!=64 or
            any(c not in '0123456789abcdef' for c in self.evidence_sha256)):
            raise ValueError('BODY_PRIOR_REQUIRED')


def route_contract(route,zone,maximum_speed):
    if len(route)<2:raise ValueError('NPC_ROUTE_REQUIRED')
    # Bound the conflict rectangle on the static route, including corner
    # projections. No dynamic actor position enters this calculation.
    corners=[project((x,-y),route)['s_m'] for x in (zone.x_min,zone.x_max) for y in (zone.y_min,zone.y_max)]
    digest=hashlib.sha256(json.dumps(route,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
    return digest,maximum_speed,min(corners),max(corners)

class BoundedObjectProducer:
    def __init__(self,zone,prior,route,*,width=1280,height=720):
        prior.validate();self.zone=zone;self.prior=prior;self.route=route
        self.contract=route_contract(route,zone,prior.speed_limit_mps)
        self.width=width;self.height=height;self.binding=None;self.previous=None
        self.last=None;self.serial=0;self.details={};self.bounds=()
    def observe(self,packet):
        binding=(packet.run_id,packet.session_id,packet.world_id,packet.ego_id,packet.config_sha256)
        if self.binding is not None and binding!=self.binding:raise ValueError('BODY_BINDING')
        self.binding=binding;evidence=next(e for e in packet.evidence if e.feature=='crossing');s=evidence.stamp
        if s.source is not Source.SENSOR or not s.valid:raise ValueError('BODY_SOURCE')
        if self.last and (s.frame<=self.last.frame or s.timestamp_s<=self.last.timestamp_s):raise ValueError('BODY_ORDER')
        self.last=s;candidates=[];rejected=[]
        for o in evidence.objects:
            b=o.bbox_xyxy_px;points=o.world_surface_points_m
            if b[0]<=1 or b[1]<=1 or b[2]>=self.width-1 or b[3]>=self.height-1:
                rejected.append((o.measurement_id,'CLIPPED_BBOX'));continue
            projections=[];kept=[]
            for p in points:
                if not all(isfinite(v) for v in p):raise ValueError('BODY_NONFINITE')
                q=project((p[0],-p[1]),self.route)
                if q['distance_m']<=q['segment']['lane_width_m']/2+self.prior.position_error_m:
                    projections.append(q['s_m']);kept.append(p)
            if len(kept)<3:
                rejected.append((o.measurement_id,'INSUFFICIENT_ROUTE_SUPPORT'));continue
            if max(projections)-min(projections)>self.prior.diameter_m:
                rejected.append((o.measurement_id,'MULTIPLE_SURFACES_ON_ROUTE'));continue
            # Any one supported surface plus D contains the entire vehicle.
            # Union all surface bounds; never shrink the body to visible points.
            lower=min(projections)-self.prior.diameter_m-self.prior.position_error_m
            upper=max(projections)+self.prior.diameter_m+self.prior.position_error_m
            center=tuple(sum(p[k] for p in kept)/len(kept) for k in (0,1))
            candidates.append(dict(measurement_id=o.measurement_id,bbox=b,center=center,stamp=s,
                rear_min=lower,front_max=upper,point_count=len(kept)))
        current=candidates[0] if len(candidates)==1 else None
        # Duplicate unsupported boxes may cover the same image object, but an
        # independent unsupported vehicle remains an ambiguity, not empty space.
        ambiguous=bool(current and any(iou(o.bbox_xyxy_px,current['bbox'])<.15 for o in evidence.objects))
        if ambiguous:current=None
        tracks=();self.bounds=();continuous=False
        if current:
            old=self.previous;dt=s.timestamp_s-old['stamp'].timestamp_s if old else 0.
            continuous=bool(old and s.frame-old['stamp'].frame in (1,2) and
                abs(dt-(s.frame-old['stamp'].frame)*.05)<1e-7 and iou(current['bbox'],old['bbox'])>=.2 and
                current['rear_min']<=old['front_max']+self.prior.speed_limit_mps*dt and
                current['front_max']>=old['rear_min'])
            if continuous:
                current['track_id']=old['track_id'];current['measurements']=old['measurements']+1
            else:
                self.serial+=1;current['track_id']='rgb-radar-body-'+str(self.serial);current['measurements']=1
            if current['measurements']>=3:
                radius=self.prior.diameter_m
                tracks=(CrossingTrack(current['track_id'],*current['center'],radius,radius,0.,0.,
                    self.prior.position_error_m,s,'SURFACE_WITH_FORWARD_ROUTE_BOUND'),)
                h,v,entry,exit=self.contract
                self.bounds=(RouteBodyBound(current['track_id'],h,current['rear_min'],current['front_max'],v,entry,exit),)
            self.previous=current
        else:self.previous=None
        self.details=dict(frame=s.frame,new_measurement=True,continuous=continuous,rejected=rejected,
            candidate_count=len(candidates),ambiguous=ambiguous,track_count=len(tracks),
            body_prior_sha256=self.prior.evidence_sha256,body_bound_m=self.prior.diameter_m,
            bound_kind='SURFACE_UNION_EXPANDED_BY_STATIC_MAX_BODY_DIAMETER',
            velocity_kind='UNKNOWN_FORWARD_ONLY_SCENE_PRIOR_SPEED_INTERVAL',
            npc_route_sha256=self.contract[0],global_clearance=False,
            uncertainty_reason=('AMBIGUOUS_ASSOCIATION' if ambiguous else
                'CONTINUITY_NOT_ESTABLISHED' if current and not tracks else
                'ROUTE_ASSOCIATION_UNRESOLVED' if evidence.objects and not tracks else
                'NO_BOUNDED_OBJECT' if not tracks else 'BOUNDED_OBJECT'),
            physical_occlusion='NOT_MEASURED',
            uncertainty_scope='CROSSING_ROUTE_NOT_LOCAL_DEPTH_PATH')
        return CrossingObservation(self.zone.identity,self.zone.coordinates,tuple(o.sensor_id for o in evidence.origins[:2]),
            s,tracks,False,bool(evidence.objects and not tracks),None,0.)
