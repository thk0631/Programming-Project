"""R83 opt-in upstream approach. No clearance, actor state or restart authority."""
from dataclasses import asdict,replace
import copy,hashlib,json,math
from pathlib import Path
from .scenario_conflict import ConflictStopConstraint

PROFILE='intersection_ego_approach_yield_v1'
SCOPE='INTERSECTION_EGO_APPROACH_YIELD'
SCHEMA='autonomy.scenario.approach.v4'
CONFIG='config/scenarios/m4_intersection_approach.json'
ROUTE='config/scenarios/m4_approach_ego_route.json'
REQUESTED_KMH=2.16

def load(root):
 c=json.loads((Path(root)/CONFIG).read_bytes())
 if (c['profile']!=PROFILE or c['map']!='Town02' or c['junction_id']!=188 or
     c['max_requests']!=600 or c['max_motion_s']!=40 or c['ego_speed_limit_mps']!=5/3.6 or
     c['approach_target_mps']!=.6 or c['maximum_speed_mps']!=10/3.6 or
     c['route_file']!=ROUTE or c['approach_policy']!='BOUNDED_UPSTREAM_UNKNOWN_NOT_CLEAR' or
     c['braking_budget_m']!=6.3 or c['front_offset_m']!=2.45 or c['sensor_geometry_margin_m']!=.25):
  raise ValueError('APPROACH_FIXED_CONTRACT')
 if hashlib.sha256((Path(root)/ROUTE).read_bytes()).hexdigest()!=c['route_sha256']:
  raise ValueError('APPROACH_ROUTE_HASH')
 reference=c['ego_design_boundary_source']
 if (reference.get('kind')!='ONE_METRE_UPSTREAM_OF_SAVED_ACTUAL_STOP_WAYPOINT_AND_JUNCTION' or
     (reference['stop_road_id'],reference['stop_lane_id'])!=(8,-1) or reference['margin_m']!=1. or
     not all(math.isfinite(c[k]) for k in ('ego_no_go_s_m','ego_junction_entry_s_m')) or
     abs(c['ego_no_go_s_m']-(min(reference['stop_progress_m'],c['ego_junction_entry_s_m'])-reference['margin_m']))>1e-6):
  raise ValueError('APPROACH_STOP_REFERENCE_CONTRACT')
 return c

def layout(root,base):
 c=load(root);out=copy.deepcopy(base)
 out.update(actors=c['actors'],route_file=ROUTE,route_sha256=c['route_sha256']);return out

def sensor_room(ego,c):
 # Straight upstream road8, project coordinates y = -CARLA y. Only Ego sensors.
 a=c['ego_route'][0];yaw=a['yaw_rad'];dx=ego.position.x_m-a['x'];dy=-ego.position.y_m-a['y']
 progress=dx*math.cos(yaw)+dy*math.sin(yaw)
 lateral=abs(-dx*math.sin(yaw)+dy*math.cos(yaw))
 heading=abs(math.atan2(math.sin(-ego.yaw_rad-yaw),math.cos(-ego.yaw_rad-yaw)))
 room=c['ego_no_go_s_m']-progress-c['front_offset_m']-c['sensor_geometry_margin_m']
 valid=(all(math.isfinite(v) for v in (room,lateral,heading,ego.speed_mps)) and
        0<=progress<c['ego_junction_entry_s_m'] and lateral<=.5 and heading<=.15 and
        0<=ego.speed_mps<=c['ego_speed_limit_mps'])
 return dict(sensor_progress_m=progress,sensor_lateral_m=lateral,sensor_heading_error_rad=heading,
             available_m=room,required_m=c['braking_budget_m'],geometry_valid=valid)

class ApproachConstraint(ConflictStopConstraint):
 def __init__(self,config):
  super().__init__(config);self.stop_latch=None
 def bind_approach(self,packet,clock,estimate):
  old=super().bind(packet,clock);c=self.config['approach'];room=sensor_room(estimate.ego,c)
  fresh=clock.timestamp_s-packet.evidence[0].stamp.timestamp_s<=.1+1e-9
  status_ok=all(e.status in ('RISK','UNKNOWN') for e in packet.evidence)
  risk=fresh and any(e.status=='RISK' for e in packet.evidence)
  reason=('CONFLICT_RISK_STOP' if risk else 'APPROACH_INPUT_STOP' if not fresh or not status_ok else
          'STOP_LINE_BOUNDARY' if not room['geometry_valid'] or room['available_m']<=room['required_m'] else None)
  if self.stop_latch is None and reason:self.stop_latch=reason
  if self.stop_latch is not None:reason=reason or 'APPROACH_STOP_LATCHED'
  else:reason='BOUNDED_UPSTREAM_APPROACH_UNKNOWN_NOT_CLEAR'
  def constrain(base):
   old(base) # Preserve independently checked sensor provenance and continuity.
   speed=min(base.speed_mps,c['approach_target_mps']) if self.stop_latch is None else 0.
   target=replace(base,speed_mps=speed,stop_required=base.stop_required or self.stop_latch is not None,
                  reasons=(*base.reasons,reason))
   self.details.update(constrained_target=asdict(target),reason=reason,
       approach=dict(profile=PROFILE,policy=c['approach_policy'],clearance=False,restart_allowed=False,
          stop_latch=self.stop_latch,sensor_speed_mps=estimate.ego.speed_mps,**room))
   return target
  constrain.approach_owner=self
  return constrain

def check_reply(c,target,base,request):
 """v4 only. v1/v2/v3 retain their exact stop-only/lead contracts."""
 a=c['approach'];allowed={'CONFLICT_RISK_STOP','APPROACH_INPUT_STOP','STOP_LINE_BOUNDARY','APPROACH_STOP_LATCHED','BOUNDED_UPSTREAM_APPROACH_UNKNOWN_NOT_CLEAR'}
 if (set(a)!={'profile','policy','clearance','restart_allowed','stop_latch','sensor_speed_mps','sensor_progress_m','sensor_lateral_m','sensor_heading_error_rad','available_m','required_m','geometry_valid'} or
     a['profile']!=PROFILE or a['policy']!='BOUNDED_UPSTREAM_UNKNOWN_NOT_CLEAR' or a['clearance'] is not False or a['restart_allowed'] is not False or
     a['sensor_speed_mps']!=request.estimate.ego.speed_mps or c['reason'] not in allowed or
     a['required_m']!=6.3 or type(a['geometry_valid']) is not bool):raise ValueError('APPROACH_REPLY_PROOF')
 if c['reason']=='BOUNDED_UPSTREAM_APPROACH_UNKNOWN_NOT_CLEAR':
  if (c['status']!='UNKNOWN' or a['stop_latch'] is not None or not a['geometry_valid'] or
      a['available_m']<=a['required_m'] or request.estimate.ego.speed_mps>5/3.6 or
      request.clock.timestamp_s-request.conflicts.evidence[0].stamp.timestamp_s>.1+1e-9 or
      not all(e.status=='UNKNOWN' for e in request.conflicts.evidence) or
      target.speed_mps!=min(base.speed_mps,.6) or target.stop_required!=base.stop_required):
   raise ValueError('APPROACH_NOT_AUTHORIZED')
 elif (a['stop_latch'] not in allowed-{'BOUNDED_UPSTREAM_APPROACH_UNKNOWN_NOT_CLEAR','APPROACH_STOP_LATCHED'} or
       not target.stop_required or target.speed_mps!=0):raise ValueError('APPROACH_STOP_REQUIRED')
 if c['status']=='RISK' and c['reason']!='CONFLICT_RISK_STOP':raise ValueError('RISK_MUST_STOP')

def allow_target(constraint,target):
 # Callable returned by the one new scoped constraint, not arbitrary bypass flag.
 owner=getattr(constraint,'approach_owner',None)
 return type(owner) is ApproachConstraint and owner.details['constrained_target']==asdict(target)
