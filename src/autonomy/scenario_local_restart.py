"""R84 v5: measured local permission, never global conflict clearance.

Only a normal yield hold can release once. Transport/core faults still close
the owning bridge. No CARLA or image dependency crosses this contract.
"""
from dataclasses import dataclass, asdict, replace
from .sensor_contract import MeasurementOrigin
from .types import Stamp, Source
from .scenario_conflict import ConflictStopConstraint
from .scenario_approach import sensor_room
import hashlib, json, math
from pathlib import Path

PROFILE='intersection_local_depth_restart_v1'
SCOPE='INTERSECTION_LOCAL_DEPTH_RESTART'
SCHEMA='autonomy.scenario.local_restart.v5'
CONFIG='config/scenarios/m4_local_depth_restart.json'

def load(root):
    from .scenario_approach import load as approach_load
    c=approach_load(root)
    r=json.loads((Path(root)/CONFIG).read_bytes())
    if r != {'profile':PROFILE,'max_requests':1600,'control_window_s':80.,
             'restart_target_mps':.3,'restart_distance_m':.5,'ego_speed_limit_mps':3/3.6,
             'depth_xyz':[2.35,0.,3.2],'depth_rotation':[-65.,0.,0.],
             'depth_width':640,'depth_height':480,'depth_fov':120.}:
        raise ValueError('RESTART_FIXED_CONTRACT')
    c.update(r);return c

@dataclass(frozen=True)
class LocalPermission:
    stamp: Stamp
    depth_origin: MeasurementOrigin
    rgb_origin: MeasurementOrigin
    radar_origin: MeasurementOrigin
    depth_sha256: str
    rgb_sha256: str
    calibration_sha256: str
    zone_id: str
    # 20 by 30 ground cells, each 0.1m square. One character per cell.
    floor_cells: str
    volume_cells: str
    calibration_verified: bool
    signal_color: str
    signal_reference: str
    floor_error_max_m: float
    obstacle_pixels: int
    valid_until_s: float

def validate_local(p,clock,estimate=None):
    if type(p) is not LocalPermission:raise ValueError('LOCAL_PERMISSION_TYPE')
    for origin in (p.depth_origin,p.rgb_origin,p.radar_origin):
        if (type(origin) is not MeasurementOrigin or not origin.sensor_id or
            origin.stamp.source is not Source.SENSOR or origin.stamp.frame!=clock.frame or
            origin.stamp.timestamp_s!=clock.timestamp_s or not origin.stamp.valid):
            raise ValueError('LOCAL_ORIGIN_FRAME')
    if (p.stamp.source is not Source.DERIVED or p.stamp.frame!=clock.frame or
        p.stamp.timestamp_s!=clock.timestamp_s or not p.stamp.valid or
        not math.isclose(p.valid_until_s,clock.timestamp_s+.1,abs_tol=1e-9) or
        p.zone_id!='ego-front-x2.45:4.45-y-1.5:1.5' or
        len(p.floor_cells)!=600 or len(p.volume_cells)!=600 or
        set(p.floor_cells+p.volume_cells)-set('10') or
        type(p.calibration_verified) is not bool or p.signal_color not in ('RED','YELLOW','GREEN','UNKNOWN') or
        p.signal_reference!='opendrive:466/road:8/lane:-1' or
        not math.isfinite(p.floor_error_max_m) or p.floor_error_max_m<0 or
        type(p.obstacle_pixels) is not int or p.obstacle_pixels<0):
        raise ValueError('LOCAL_PERMISSION_CONTRACT')
    for h in (p.depth_sha256,p.rgb_sha256,p.calibration_sha256):
        if len(h)!=64 or any(c not in '0123456789abcdef' for c in h):raise ValueError('LOCAL_EVIDENCE_HASH')
    return p

def local_clear(p):
    return (p.calibration_verified and p.floor_cells=='1'*600 and p.volume_cells=='1'*600
            and p.floor_error_max_m<=.05 and p.obstacle_pixels==0)

class LocalRestartConstraint(ConflictStopConstraint):
    def __init__(self,config):
        super().__init__(config)
        self.state='ACQUIRE';self.hard_stop=None;self.risk_seen=False
        self.release_count=0;self.clear_frames=[];self.start_progress=None
        self.last_local_frame=None;self.stationary_since=None;self.sensor_binding=None

    def bind_local(self,packet,clock,estimate,local):
        validate_local(local,clock,estimate)
        binding=(local.depth_origin.sensor_id,local.rgb_origin.sensor_id,local.radar_origin.sensor_id,local.calibration_sha256)
        if self.sensor_binding is not None and binding!=self.sensor_binding:raise ValueError('LOCAL_CALIBRATION_OR_SENSOR_CHANGED')
        self.sensor_binding=binding
        if tuple(o.sensor_id for o in packet.evidence[0].origins[:2])!=binding[1:3]:raise ValueError('LOCAL_FRONT_SENSOR_BINDING')
        old=super().bind(packet,clock);c=self.config['approach'];room=sensor_room(estimate.ego,c)
        risk=any(e.status=='RISK' for e in packet.evidence)
        valid=all(e.status in ('RISK','UNKNOWN') for e in packet.evidence) and clock.timestamp_s-packet.evidence[0].stamp.timestamp_s<=.1+1e-9
        if self.last_local_frame is not None and clock.frame!=self.last_local_frame+1:raise ValueError('LOCAL_SEQUENCE')
        self.last_local_frame=clock.frame
        if not valid or not room['geometry_valid'] or room['available_m']<=c['braking_budget_m']:
            self.hard_stop=self.hard_stop or 'INPUT_OR_BOUNDARY_STOP'
        stopped=estimate.ego.speed_mps<=.05
        self.stationary_since=(self.stationary_since if self.stationary_since is not None else clock.timestamp_s) if stopped else None
        if self.hard_stop:self.state='FINAL_HOLD'
        elif not local.calibration_verified:
            self.clear_frames=[]
            self.state='FINAL_HOLD' if self.release_count else 'ACQUIRE'
        elif risk:
            self.risk_seen=True;self.clear_frames=[]
            self.state='FINAL_HOLD' if self.release_count else 'YIELD_HOLD'
        elif self.state=='ACQUIRE':
            if local.calibration_verified and stopped:self.state='APPROACH'
        elif self.state in ('YIELD_HOLD','WAIT_LOCAL_CLEAR_AND_GREEN'):
            self.state='WAIT_LOCAL_CLEAR_AND_GREEN'
            eligible=(local_clear(local) and local.signal_color=='GREEN' and stopped and
                      self.stationary_since is not None and clock.timestamp_s-self.stationary_since>=1.-1e-7)
            self.clear_frames=(self.clear_frames+[clock.frame])[-3:] if eligible else []
            if len(self.clear_frames)==3 and self.clear_frames==list(range(clock.frame-2,clock.frame+1)):
                self.state='RESTART_LIMITED';self.release_count=1;self.start_progress=room['sensor_progress_m']
        elif self.state=='RESTART_LIMITED':
            if (not local_clear(local) or local.signal_color!='GREEN' or
                room['sensor_progress_m']-self.start_progress>=c['restart_distance_m']):self.state='FINAL_HOLD'
        speed=(c['approach_target_mps'] if self.state=='APPROACH' else c['restart_target_mps'] if self.state=='RESTART_LIMITED' else 0.)
        reason='CONFLICT_RISK_STOP' if risk else 'R84_'+self.state
        def constrain(base):
            old(base)
            target=replace(base,speed_mps=min(base.speed_mps,speed),stop_required=base.stop_required or speed==0.,reasons=(*base.reasons,reason))
            self.details.update(constrained_target=asdict(target),reason=reason,
                restart=dict(profile=PROFILE,state=self.state,hard_stop=self.hard_stop,
                    risk_seen=self.risk_seen,release_count=self.release_count,
                    clear_frames=list(self.clear_frames),start_progress_m=self.start_progress,
                    global_clearance=False,local_permission_sha256=hashlib.sha256(json.dumps(asdict(local),sort_keys=True,default=lambda v:v.value).encode()).hexdigest(),**room))
            return target
        constrain.local_restart_owner=self
        return constrain

def allow_target(constraint,target):
    owner=getattr(constraint,'local_restart_owner',None)
    return type(owner) is LocalRestartConstraint and owner.details['constrained_target']==asdict(target)

def check_reply(c,target,base,request):
    p=validate_local(request.local,request.clock,request.estimate);r=c['restart']
    if (r['profile']!=PROFILE or r['global_clearance'] is not False or r['release_count'] not in (0,1) or
        r['local_permission_sha256']!=hashlib.sha256(json.dumps(asdict(p),sort_keys=True,default=lambda v:v.value).encode()).hexdigest()):
        raise ValueError('LOCAL_REPLY_PROOF')
    moving=r['state'] in ('APPROACH','RESTART_LIMITED')
    if c['status']=='RISK' and moving:raise ValueError('CURRENT_RISK_PRIORITY')
    if moving:
        cap=.6 if r['state']=='APPROACH' else .3
        if (r['hard_stop'] is not None or not r['geometry_valid'] or r['available_m']<=6.3 or
            not p.calibration_verified or target.speed_mps!=min(base.speed_mps,cap) or target.stop_required!=base.stop_required):
            raise ValueError('LOCAL_MOTION_NOT_AUTHORIZED')
        if r['state']=='RESTART_LIMITED' and (not local_clear(p) or p.signal_color!='GREEN' or
            r['release_count']!=1 or not r['risk_seen'] or len(r['clear_frames'])!=3 or
            r['sensor_progress_m']-r['start_progress_m']>=.5):raise ValueError('LOCAL_RELEASE_NOT_AUTHORIZED')
    elif target.speed_mps!=0 or not target.stop_required:raise ValueError('LOCAL_HOLD_REQUIRED')
