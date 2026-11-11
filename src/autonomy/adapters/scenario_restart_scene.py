"""R84 independent veto/evaluation and bounded natural-green wait.

GT can veto motion and evaluate completion; cannot create local permission.
"""
from . import scenario_approach_scene as approach
from .scenario_termination import ConflictStopTermination
from ..scenario_approach import sensor_room
from ..scenario_local_restart import local_clear,validate_local

def add_park_action(tree):
    import copy,xml.etree.ElementTree as ET
    ET.SubElement(tree.find('ParameterDeclarations'),'ParameterDeclaration',
        name='projectCrossingPark',parameterType='integer',value='0')
    maneuver=tree.find('.//Story/Act/ManeuverGroup/Maneuver')
    event=copy.deepcopy(maneuver.find('Event'));event.set('name','R84ParkAfterRearExit')
    event.find('Action').set('name','R84ParkTarget')
    event.find('.//AbsoluteTargetSpeed').set('value','0')
    event.find('.//ParameterCondition').set('parameterRef','projectCrossingPark')
    event.find('.//Condition').set('name','R84RearExitObserved')
    # Existing 10000-second SR action keeps Story alive until project termination.
    maneuver.append(event)
    tree.find('FileHeader').set('description','CARLA:R84LocalDepthRestart_NaturalGreen')

def park_after_exit(boundary,provider,journal):
    if getattr(boundary,'npc_park_requested',False) or not boundary.crossing_rows:return
    row=boundary.crossing_rows[-1]
    if row['stage']!='EXIT':return
    provider.update_osc_global_params({'projectCrossingPark':1})
    if provider.get_osc_global_param_value('projectCrossingPark')!=1:raise RuntimeError('NPC_PARK_SIGNAL_NOT_SET')
    boundary.npc_park_requested=True
    journal.record('R84_SR_NPC_PARK_REQUEST','OBSERVED',frame=row['frame'],simulation_time_s=row['timestamp_s'],
        owner='ScenarioRunner official SpeedAction',actual_stop='SEPARATE_SPEED_READBACK')

def check_proposal(boundary,proposal,estimate,detail,gt):
    c=boundary.crossing_config;p=boundary.local_permission
    proof=detail['conflict_constraint'];r=proof['restart'];room=sensor_room(estimate.ego,c)
    if any(r.get(k)!=v for k,v in room.items()):raise RuntimeError('LOCAL_SENSOR_ROOM_MISMATCH')
    state=r['state'];prior=getattr(boundary,'restart_state','ACQUIRE')
    allowed={'ACQUIRE':{'ACQUIRE','APPROACH','YIELD_HOLD','FINAL_HOLD'},
             'APPROACH':{'APPROACH','YIELD_HOLD','FINAL_HOLD'},
             'YIELD_HOLD':{'YIELD_HOLD','WAIT_LOCAL_CLEAR_AND_GREEN','FINAL_HOLD'},
             'WAIT_LOCAL_CLEAR_AND_GREEN':{'WAIT_LOCAL_CLEAR_AND_GREEN','YIELD_HOLD','RESTART_LIMITED','FINAL_HOLD'},
             'RESTART_LIMITED':{'RESTART_LIMITED','FINAL_HOLD'},'FINAL_HOLD':{'FINAL_HOLD'}}
    if state not in allowed[prior]:raise RuntimeError('LOCAL_STATE_TRANSITION')
    if state in ('APPROACH','RESTART_LIMITED'):
        if (not p.calibration_verified or proof['status']=='RISK' or not room['geometry_valid'] or
            room['available_m']<=6.3 or gt['crossing_motion']['ego_no_go_remaining_m']<=6.3):raise RuntimeError('LOCAL_BOUNDARY_VETO')
    if state=='RESTART_LIMITED':
        if (not local_clear(p) or p.signal_color!='GREEN' or
            gt['crossing_motion']['ego_signal']['state']!='Green'):raise RuntimeError('LOCAL_GREEN_SPACE_VETO')
        if prior!='RESTART_LIMITED':
            if getattr(boundary,'restart_released',False):raise RuntimeError('SECOND_RESTART_FORBIDDEN')
            boundary.restart_released=True;boundary.restart_gt_start=gt['sample']['progress_m']
        if gt['sample']['progress_m']-boundary.restart_gt_start>=2.:raise RuntimeError('LOCAL_MAXIMUM_DISTANCE')
    elif state!='APPROACH' and (proposal.throttle,proposal.brake,proposal.steer)!=(0.,1.,0.):
        raise RuntimeError('LOCAL_HOLD_PROPOSAL_REQUIRED')
    boundary.restart_state=state

def summary(rows,c):
    from .scenario_intersection_scene import summary as base
    # Freeze NPC traversal duration at first complete exit, still validate every
    # later safety sample. Waiting for Ego's natural green is not NPC motion.
    return base(rows,c,safety_check=approach.safety_errors,freeze_at_exit=True)

def evaluate(rows,confirmed_frames):
    r=[v for v in rows if v['frame'] in confirmed_frames];risk=next((v for v in r if v['fresh_risk'] and v['reason']=='CONFLICT_RISK_STOP' and v['gt_speed_mps']>.2 and v['sensor_speed_mps']>.2),None)
    release=next((v for v in r if (v.get('restart') or {}).get('state')=='RESTART_LIMITED'),None)
    final=[v for v in r if (v.get('restart') or {}).get('state')=='FINAL_HOLD']
    stationary=[]
    for v in final:
        if max(v['gt_speed_mps'],v['sensor_speed_mps'])<=.05 and v['throttle']==0 and v['brake']==1:stationary.append(v)
        else:stationary=[]
    distance=(r[-1]['gt_progress_m']-release['gt_progress_m']) if release and r else 0.
    held=stationary[-1]['timestamp_s']-stationary[0]['timestamp_s'] if stationary else 0.
    ok=bool(risk and release and release['frame']>risk['frame'] and .5<=distance<=2 and held>=1.-1e-7 and
            any(v['throttle']>0 and (v.get('restart') or {}).get('state')=='RESTART_LIMITED' for v in r))
    return dict(status='PASS' if ok else 'NOT_PASSED',first_moving_risk=risk,release=release,restart_distance_m=distance,
        stop_hold_s=held,positive_normal_commands=sum(v['throttle']>0 for v in r),confirmed_samples=len(r),
        max_speed_mps=max((v['gt_speed_mps'] for v in r),default=0.),global_clearance=False)

class RestartTermination(ConflictStopTermination):
    def __init__(self,stop_scenario,record,phase,*,motion_evaluation,boundary):
        super().__init__(stop_scenario,record,phase,require_continuity=True,motion_evaluation=motion_evaluation,intersection=True)
        self.max_requests=1600;self.boundary=boundary;self.restart_result=None

    def decision(self,clock,*,normal_stop=False):
        if not clock.valid():raise RuntimeError('INVALID_TERMINATION_CLOCK')
        completed={e['epoch'] for e in self.phase.events if e['event']=='CYCLE_COMPLETE'}
        self.confirmed={k:v for k,v in self.proposals.items() if k in completed}
        self.motion_result=self.motion_evaluation()
        b=self.boundary();self.restart_result=evaluate(b.approach_rows,b.approach_confirmed_frames)
        fresh={v['measurement_frame'] for v in self.confirmed.values() if v['status']=='RISK' and v['new_measurement'] and not v['reused']}
        if (self.motion_result.get('status')=='PASS' and self.restart_result['status']=='PASS' and len(fresh)>=3):
            return 'CONFLICT_STOP_COMPLETE'
        if self.start:
            elapsed=clock.timestamp_s-self.start.timestamp_s
            if elapsed>=40 and not self.motion_result.get('complete_traversal'):return 'NPC_MOTION_WINDOW_EXPIRED'
            if elapsed>=80:return 'LOCAL_RESTART_CONTROL_WINDOW_EXPIRED'
        if len(completed)>=1600:return 'LOCAL_RESTART_REQUEST_LIMIT'
        return None

    def complete(self,*,brake_confirmed,error=None):
        result=super().complete(brake_confirmed=brake_confirmed,error=error)
        result.update(local_restart=self.restart_result,meaning='Observed local upstream restart only; global UNKNOWN remains UNKNOWN')
        return result
