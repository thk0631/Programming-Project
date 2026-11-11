"""R83 independent physical veto and evaluation. Never manufactures sensor risk."""
import math
from ..scenario_approach import load,sensor_room
from . import scenario_intersection_scene as base

def configure_xosc(tree,root):
 base.configure_xosc(tree,root);c=load(root)
 pose=tree.find(".//Init/Actions/Private[@entityRef='hero']//WorldPosition")
 for key,field in (('x','carla_x_m'),('y','carla_y_m'),('h','carla_yaw_rad'),('z','carla_spawn_z_m')):
  pose.set(key,str(c['actors']['hero'][field]))
 tree.find('FileHeader').set('description','CARLA:M4Town02BoundedEgoApproach_YIELD_NO_RESTART')

def verify_stop_boundary(world,c,record=None):
 light=world.get_traffic_light_from_opendrive_id(c['ego_signal_opendrive_id'])
 evidence=dict(status='NOT_VERIFIED',source='ACTUAL_TRAFFIC_LIGHT_STOP_WAYPOINT_API',
     signal_opendrive_id=c['ego_signal_opendrive_id'],design_no_go_s_m=c['ego_no_go_s_m'],
     returned_waypoints=[],selected_road_lane=[8,-1],stop_waypoint_progress_m=[])
 try:
  if light is None:raise RuntimeError('APPROACH_STOP_LINE_NOT_VERIFIED')
  evidence['signal_id']=light.id
  for w in light.get_stop_waypoints():
   p=w.transform.location;projection=base.project((p.x,p.y),c['ego_route'])
   row=dict(road_id=w.road_id,lane_id=w.lane_id,s=w.s,x_m=p.x,y_m=p.y,z_m=p.z,
            projected_progress_m=projection['s_m'],projection_distance_m=projection['distance_m'])
   evidence['returned_waypoints'].append(row)
   if w.road_id==8 and w.lane_id==-1:evidence['stop_waypoint_progress_m'].append(projection['s_m'])
  positions=evidence['stop_waypoint_progress_m']
  reference=c.get('ego_design_boundary_source',{})
  evidence['comparisons']=[dict(lhs_design_no_go_m=c['ego_no_go_s_m'],rhs_stop_progress_m=s,
       operator='<',passes=c['ego_no_go_s_m']<s,upstream_margin_m=s-c['ego_no_go_s_m']) for s in positions]
  if not positions or any(not math.isfinite(s) or c['ego_no_go_s_m']>=s for s in positions):
   evidence['failure_detail']='NO_ROAD8_LANE_MINUS1_WAYPOINT' if not positions else 'DESIGN_NOT_STRICTLY_UPSTREAM_OR_NONFINITE'
   raise RuntimeError('APPROACH_DESIGN_BOUNDARY_NOT_UPSTREAM_OF_ACTUAL_SIGNAL_STOP')
  if reference.get('kind')=='ONE_METRE_UPSTREAM_OF_SAVED_ACTUAL_STOP_WAYPOINT_AND_JUNCTION':
   selected=[w for w in evidence['returned_waypoints'] if (w['road_id'],w['lane_id'])==(8,-1)]
   evidence['opendrive_id']=light.get_opendrive_id()
   t=light.get_transform();evidence['signal_location_xyz']=[t.location.x,t.location.y,t.location.z]
   evidence['saved_stop_reference']=reference
   evidence['stop_reference_agreement']=[dict(delta_s_m=w['s']-reference['stop_s'],
       xy_error_m=math.hypot(w['x_m']-reference['stop_x_m'],w['y_m']-reference['stop_y_m'])) for w in selected]
   evidence['junction_comparison']=dict(lhs_design_no_go_m=c['ego_no_go_s_m'],rhs_junction_entry_m=c['ego_junction_entry_s_m'],margin_m=c['ego_junction_entry_s_m']-c['ego_no_go_s_m'])
   if (str(evidence['opendrive_id'])!=c['ego_signal_opendrive_id'] or
       any(abs(v['delta_s_m'])>.1 or v['xy_error_m']>.1 for v in evidence['stop_reference_agreement']) or
       any(s-c['ego_no_go_s_m']<reference['margin_m']-.1-1e-6 for s in positions) or
       c['ego_junction_entry_s_m']-c['ego_no_go_s_m']<reference['margin_m']):
    raise RuntimeError('APPROACH_ACTUAL_STOP_REFERENCE_MISMATCH')
  evidence['status']='PASS'
 except Exception as exc:
  evidence.update(status='FAIL',error=type(exc).__name__+':'+str(exc))
  if record is not None:record(evidence)
  raise
 if record is not None:record(evidence)
 return evidence

def record(clock,world,ego,target,ego_state,target_state,c):
 r=base.record(clock,world,ego,target,ego_state,target_state,c)
 light=world.get_traffic_light_from_opendrive_id(c['ego_signal_opendrive_id'])
 if light is None:raise RuntimeError('APPROACH_EGO_SIGNAL_NOT_VERIFIED')
 r['ego_signal']=dict(actor_id=light.id,opendrive_id=c['ego_signal_opendrive_id'],state=str(light.get_state()).split('.')[-1])
 r['ego_no_go_remaining_m']=c['ego_no_go_s_m']-r['ego']['front_s_m']
 r['ego_junction_entry_s_m']=c['ego_junction_entry_s_m'];r['ego_no_go_s_m']=c['ego_no_go_s_m']
 if 'stop_progress_m' in c['ego_design_boundary_source']:
  r['ego_saved_stop_reference_remaining_m']=c['ego_design_boundary_source']['stop_progress_m']-r['ego']['front_s_m']
  r['stop_reference_scope']='SAVED_ACTUAL_REFERENCE_CURRENT_READBACK_VERIFIED_WITHIN_0_1M_BEFORE_ACTORS'
 return r

def safety_errors(r,c):
 reasons=[]
 if not all(math.isfinite(v) for v in (r['footprint_gap_m'],r['target_speed_mps'],r['ego_speed_mps'],r['timestamp_s'],r['ego_no_go_remaining_m'])):
  reasons.append('APPROACH_NONFINITE_SAFETY')
 if not r['ego']['valid'] or not r['npc']['valid']:reasons.append('INTERSECTION_BODY_CORRIDOR')
 if r['ego']['route_lane']!=[8,-1] or r['ego']['junction_id']!=-1:reasons.append('EGO_JUNCTION_ENTRY_FORBIDDEN')
 if r['ego_no_go_remaining_m']<=0:reasons.append('EGO_NO_GO_BOUNDARY')
 if r['ego_signal']['state'] not in ('Red','Yellow','Green'):reasons.append('EGO_SIGNAL_NOT_VERIFIED')
 if r['target_speed_mps']>c['maximum_speed_mps'] or r['ego_speed_mps']>c['ego_speed_limit_mps']:reasons.append('APPROACH_SPEED_BOUND')
 if r['footprint_gap_m']<c['minimum_footprint_gap_m']:reasons.append('INTERSECTION_FOOTPRINT_MINIMUM_GAP')
 if r['stage']=='APPROACH' and r['target_speed_mps']>.2 and r['signal']['state']!='Green':reasons.append('INTERSECTION_SIGNAL_CHANGED_BEFORE_ENTRY')
 return reasons

def summary(rows,c):return base.summary(rows,c,safety_check=safety_errors)

def check_proposal(boundary,proposal,estimate,detail,gt):
 c=boundary.crossing_config;r=gt['crossing_motion'];proof=detail['conflict_constraint'];a=proof.get('approach',{})
 computed=sensor_room(estimate.ego,c)
 if any(a.get(k)!=v for k,v in computed.items()):raise RuntimeError('APPROACH_SENSOR_PROOF_MISMATCH')
 if proof['reason']=='BOUNDED_UPSTREAM_APPROACH_UNKNOWN_NOT_CLEAR':
  if (getattr(boundary,'approach_stop_latch',None) is not None or a.get('stop_latch') is not None or
      not computed['geometry_valid'] or computed['available_m']<=c['braking_budget_m'] or
      r['ego_no_go_remaining_m']<=c['braking_budget_m'] or
      detail['target']['speed_mps']>c['approach_target_mps'] or proof['status']!='UNKNOWN'):
   raise RuntimeError('APPROACH_SAFETY_VETO')
 else:
  if (proposal.throttle,proposal.brake,proposal.steer)!=(0.,1.,0.) or detail['target']['speed_mps']!=0:
   raise RuntimeError('APPROACH_STOP_PROPOSAL_REQUIRED')
  boundary.approach_stop_latch=boundary.approach_stop_latch or proof['reason']

def evaluate(rows,confirmed_frames):
 r=[v for v in rows if v['frame'] in confirmed_frames]
 moved=max((v['gt_progress_m']-r[0]['gt_progress_m'] for v in r),default=0.) if r else 0.
 first=next((v for v in r if v['fresh_risk'] and v['sensor_speed_mps']>.2 and v['gt_speed_mps']>.2
             and v['reason']=='CONFLICT_RISK_STOP' and v['stop_latch']=='CONFLICT_RISK_STOP'
             and any(p['frame']<v['frame'] and p['throttle']>0 for p in r)),None)
 hold=[]
 if first:
  for v in r:
   if v['frame']<first['frame']:continue
   if max(v['sensor_speed_mps'],v['gt_speed_mps'])<=.2 and v['brake']==1 and v['throttle']==0:hold.append(v)
   else:hold=[]
 duration=hold[-1]['timestamp_s']-hold[0]['timestamp_s'] if hold else 0.
 positives=sum(v['throttle']>0 for v in r)
 restarted=bool(first and any(v['throttle']>0 for v in r if v['frame']>=first['frame']))
 return dict(status='PASS' if moved>=1 and positives and first and duration>=1-1e-7 and not restarted else 'NOT_PASSED',
  displacement_m=moved,positive_normal_commands=positives,max_speed_mps=max((v['gt_speed_mps'] for v in r),default=0.),
  first_moving_risk=first,stop_hold_s=duration,restarted=restarted,confirmed_samples=len(r))
