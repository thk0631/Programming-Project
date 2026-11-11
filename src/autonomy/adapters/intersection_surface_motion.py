"""Sensor-only surface motion estimate; positive hazard support, never clearance.

RGB boxes/Radar surface patches may move on the same physical vehicle. This
cannot supply a bounded full-vehicle track or prove its rear has left a junction.
The output is intentionally not a CrossingTrack accepted by the driving core.
"""
from math import dist
from ..scenario_continuity import iou
from ..types import Source, finite


def patch(points):
    if len(points)<3:return None
    pending=set(range(len(points)));groups=[]
    while pending:
        i=min(pending);pending.remove(i);group=[i];front=[i]
        while front:
            i=front.pop();near={j for j in pending if dist(points[i][:2],points[j][:2])<=.75}
            pending-=near;group+=sorted(near);front+=sorted(near)
        if len(group)>=3:groups.append(group)
    if len(groups)!=1:return None
    g=groups[0]
    if any(dist(points[i][:2],points[j][:2])>1.5 for i in g for j in g):return None
    center=tuple(sum(points[i][k] for i in g)/len(g) for k in (0,1))
    return center,max(dist(center,points[i][:2]) for i in g)


class SurfaceMotionProducer:
    def __init__(self):self.previous=None;self.binding=None

    def observe(self, packet):
        binding=(packet.run_id,packet.session_id,packet.world_id,packet.ego_id,packet.config_sha256)
        if self.binding is not None and self.binding!=binding:raise ValueError('MOTION_BINDING')
        self.binding=binding;s=packet.evidence[0].stamp
        if not s.valid or s.source is not Source.SENSOR:raise ValueError('MOTION_SOURCE')
        rows=[]
        for e in packet.evidence:
            if e.stamp!=s:raise ValueError('MOTION_FRAME')
            for o in e.objects:
                if any(not finite(v) for point in o.world_surface_points_m for v in point):raise ValueError('MOTION_FINITE')
                p=patch(o.world_surface_points_m)
                if p is not None:rows.append((e.feature,o,p))
        prior=[];dt=None
        if self.previous is not None:
            then,prior=self.previous;dt=s.timestamp_s-then.timestamp_s
            if dt<=0 or s.frame<=then.frame:raise ValueError('MOTION_ORDER')
            if s.frame-then.frame not in (1,2) or abs(dt-(s.frame-then.frame)*.05)>1e-7:prior=[]
        matches=[[i for i,(f,po,pp) in enumerate(prior) if f==feature and
            iou(o.bbox_xyxy_px,po.bbox_xyxy_px)>=.2 and dist(p[0],pp[0])<=.75]
            for feature,o,p in rows]
        result=[]
        for (feature,o,p),indices in zip(rows,matches):
            unique=len(indices)==1 and sum(indices[0] in m for m in matches)==1
            item=dict(measurement_id=o.measurement_id,feature=feature,frame=s.frame,timestamp_s=s.timestamp_s,
                surface_xy_m=p[0],radius_m=p[1],source='derived',
                velocity_kind='SURFACE_DIFFERENCE_NOT_OBJECT_VELOCITY',
                object_identity_verified=False,exit_confirmed=False,clearance_authority=False,
                previous_measurement_id=None,velocity_mps=None,velocity_uncertainty_mps=None)
            if unique:
                _,old,op=prior[indices[0]]
                item.update(previous_measurement_id=old.measurement_id,
                    velocity_mps=tuple((p[0][k]-op[0][k])/dt for k in (0,1)),
                    velocity_uncertainty_mps=(p[1]+op[1])/dt,
                    uncertainty_meaning='Observed patch radius only; unbounded identity/surface-switch error remains')
            result.append(item)
        self.previous=(s,rows)
        return result
