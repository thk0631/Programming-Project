"""Opt-in P1E seam; SR owns both actors, movement actions and the sole tick."""
from ..scenario_moving_lead import PROFILE,MovingLeadHold
from ..scenario_endpoint import require_offline
from .scenario_actuation import ScenarioActuation,ActuationCriteria
import math


class MovingLeadActuation(ScenarioActuation):
    def __init__(self,world,ego,lead,plan,output,**kwargs):
        from ..scenario_moving_lead import require_scope
        require_scope(world,kwargs['phase_contract'],plan)
        self.moving_lead_plan=plan
        self.signal_plan=plan.signal_plan;self.signal_input=None
        self.hold_verifier=MovingLeadHold()
        self.trial=MovingLeadEvidence();self.moving_pending=None
        self.pre_drive_brake_confirmed=False
        super().__init__(world,ego,lead,plan.route,output,phase_brake_profile=PROFILE,**kwargs)

    def _sensor_lead_valid(self,estimate,selection,clock,detail):
        from ..ros2_contract import ScenarioRequest,ScenarioSignalRequest,scenario_reply_from_core
        request=ScenarioRequest(self.phase_contract.binding,self.phase_contract.request_id,clock,estimate,selection)
        if self.signal_plan is not None:
            if self.signal_input is None or self.signal_input.plan_sha256!=self.signal_plan.sha256:
                raise ValueError('MOVING_LEAD_SIGNAL_APPLY_BINDING')
            request=ScenarioSignalRequest(request.binding,request.request_id,clock,estimate,selection,None,self.signal_input)
        clean={k:v for k,v in detail.items() if k not in ('sensors','ego_estimate')}
        # Same strict codec at final apply; peer already verified the signal state.
        scenario_reply_from_core(request,self.current_proposal,clean)
        self.hold_verifier.bind(estimate,selection,clock)
        if self.moving_lead_plan.config['actual_enabled']:
            if not self.pre_drive_brake_confirmed:raise ValueError('MOVING_LEAD_PRE_DRIVE_BRAKE_UNCONFIRMED')
            if max(estimate.ego.speed_mps,detail['target']['speed_mps'])>10/3.6:
                raise ValueError('MOVING_LEAD_SENSOR_OR_TARGET_SPEED_LIMIT')
        if self.hold_verifier.holding and (detail['target']['speed_mps']!=0 or self.current_proposal.throttle!=0):
            raise ValueError('MOVING_LEAD_UNCONFIRMED_DEPARTURE')
        return True

    def step(self,proposal,estimate,selection,clock,detail,**kwargs):
        self.current_proposal=proposal
        result=super().step(proposal,estimate,selection,clock,detail,**kwargs)
        if result['normal_sensor_control']:
            obs=selection.observation;gt=self.moving_gt
            self.moving_pending=dict(frame=clock.frame,time=clock.timestamp_s,
                request_id=self.phase_contract.request_id,source=detail['controller_input_origin'],
                fresh=obs.stamp.frame==clock.frame and obs.stamp.timestamp_s==clock.timestamp_s,
                measurement_frame=obs.stamp.frame,sensor_speed=estimate.ego.speed_mps,
                sensor_lead_speed=estimate.ego.speed_mps+obs.relative_speed_mps,
                ego_speed=gt['gap']['ego_gt_speed_mps'],lead_speed=gt['gap']['lead_gt_speed_mps'],
                progress=gt['sample']['progress_m'],gap=gt['gap']['longitudinal_gt_gap_m'],
                target=detail['target']['speed_mps'],throttle=proposal.throttle,brake=proposal.brake)
        return result

    def confirm_previous(self,clock):
        confirmed=super().confirm_previous(clock)
        pending=self.moving_pending
        if pending and confirmed and confirmed['request_clock']['frame']==pending['frame']:
            self.trial.observe({**pending,'readback_frame':clock.frame,'matched':confirmed['matched']})
            self.moving_pending=None
        if confirmed and confirmed['reason'].startswith('PREPARATION'):
            self.pre_drive_brake_confirmed=True
        return confirmed

    def _supervise(self,gt,*,settling=False):
        reasons=super()._supervise(gt,settling=settling)
        if self.moving_lead_plan.config['actual_enabled'] and gt['gap']['ego_gt_speed_mps']>10/3.6:
            reasons.append('MOVING_LEAD_EGO_GT_SPEED_LIMIT')
        if gt['gap']['lead_gt_speed_mps']>self.moving_lead_plan.config['lead_max_speed_mps']:
            reasons.append('MOVING_LEAD_GT_SPEED_LIMIT')
        from ..m3_urban_ego import project_static
        from ..types import Point
        points=gt['gap']['lead_world_corners']
        heading=math.atan2(self.route.points[1].y_m-self.route.points[0].y_m,
                          self.route.points[1].x_m-self.route.points[0].x_m)
        angle=-math.radians(gt['gap']['lead_transform']['rotation_deg'][1])-heading
        if (not points or not math.isfinite(angle) or abs(math.atan2(math.sin(angle),math.cos(angle)))>.05 or
                any(not all(math.isfinite(v) for v in p) or
                    project_static(self.route,Point(p[0],-p[1],p[2])).distance>2. for p in points)):
            reasons.append('MOVING_LEAD_GT_STRAIGHT_CORRIDOR')
        return reasons

    def _collect(self,clock):
        truth,gt=super()._collect(clock)
        self.moving_gt=gt
        gt['speed_caution']=gt['gap']['ego_gt_speed_mps']*3.6>=25.
        gt['speed_caution_is_automatic_abort']=False
        return truth,gt

    def normal_stop_candidate(self):
        return bool(self.moving_lead_plan.config['actual_enabled'] and self.trial.complete
            and not any((self.abort_reason,self.readback_errors,self.supervisor_interventions,self.collisions,self.application_errors))
            and self.pending_control is None and self.moving_pending is None
            and self.normal_requests==self.normal_confirmations and self.phase_contract.stage=='COMPLETE'
            and not self.phase_contract.guard.fault.is_set())


def moving_lead_sensors(*,plan,root,session_id,carla_api,backend):
    from .scenario_sensors import BorrowedSensorLease
    def sensors(world,ego,folder):
        return BorrowedSensorLease(world,ego,folder,carla_api=carla_api,project_root=root,
            session_id=session_id,backend=backend,moving_lead_plan=plan,signal_plan=plan.signal_plan)
    sensors.moving_lead_sha256=plan.sha256
    sensors.signal_plan=plan.signal_plan
    return sensors


def create_moving_lead_session(*,plan,root,session_id,world,current_world,ego,lead,
        output,sensor_factory,peer,phase,carla_api,exclusive_writer_check,stop_scenario,release_movement):
    from .scenario_session import ScenarioSession
    from .scenario_dds import ScenarioDdsPeer
    from ..scenario_moving_lead import require_scope
    require_scope(world,phase,plan);plan.verify_binding(phase.binding)
    if (type(peer) is not ScenarioDdsPeer or peer.binding!=phase.binding or peer.phase_contract is not phase
            or peer.moving_lead_plan is not plan or peer.signal_plan is not plan.signal_plan
            or session_id!=phase.binding.session_id or ego.id!=phase.binding.ego_id
            or getattr(sensor_factory,'moving_lead_sha256',None)!=plan.sha256
            or getattr(sensor_factory,'signal_plan',None) is not plan.signal_plan):
        raise ValueError('MOVING_LEAD_RUNTIME_BINDING')
    def boundary(w,a,folder,validate):
        result=MovingLeadActuation(w,a,lead,plan,folder/'moving-lead',carla_api=carla_api,
            session_id=session_id,validate_session=lambda actor:validate(),exclusive_writer_check=exclusive_writer_check,
            enabled=True,phase_contract=phase,criteria=ActuationCriteria(1.,2.5,4.5,2.,True,9.5,10.5))
        try:result.arm(session_id)
        except BaseException:
            result.close();raise
        return result
    return ScenarioSession(session_id,world,current_world,root,output,sensor_factory,
        expected_ego_id=ego.id,live_boundary_factory=boundary,actuation_approved=True,
        requested_speed_mps=plan.config['requested_speed_mps'],follow_complete=stop_scenario,
        backend='offline_remote',offline_backend_factory=lambda *a:peer,time_contract='sr_step_bound_v1',
        phase_contract=phase,phase_brake_profile=PROFILE,moving_lead_plan=plan,signal_plan=plan.signal_plan,
        moving_start=release_movement)


def configure_moving_lead_xosc(tree,plan):
    """Only an offline run-copy: official SR speed actions, one held start latch.

    Caller first uses existing prepare_xosc(follow_window=True). The SR-owned
    parameter writer supplied as release_movement opens the latch only once
    FOLLOW_ACTIVE is admitted. No project callback drives the lead actor.
    """
    import copy
    import xml.etree.ElementTree as ET
    parameter='projectMovingLeadActive'
    if (tree.findall(f".//ParameterDeclaration[@name='{parameter}']") or
            tree.findall('.//ParameterAction') or
            tree.findall('.//SimulationTimeCondition[@value="18"]') or
            [n.get('entityRef') for n in tree.findall('.//ManeuverGroup/Actors/EntityRef')]!=['lead']):
        raise ValueError('MOVING_LEAD_XOSC_OWNER_OR_TERMINATION')
    private=tree.find(".//Init/Actions/Private[@entityRef='lead']")
    if private.find('.//AbsoluteTargetSpeed').get('value')!='0':raise ValueError('MOVING_LEAD_INITIAL_STOP_REQUIRED')
    maneuver=tree.find('.//Story/Act/ManeuverGroup/Maneuver')
    events=maneuver.findall('Event')
    if len(events)!=1:raise ValueError('MOVING_LEAD_XOSC_EVENT_SCOPE')
    template=events[0];maneuver.remove(template)
    ET.SubElement(tree.find('ParameterDeclarations'),'ParameterDeclaration',name=parameter,parameterType='integer',value='0')
    for index,stage in enumerate(plan.config['stages']):
        event=copy.deepcopy(template);event.set('name',f'MovingLeadStage{index}')
        event.find('Action').set('name',f'MovingLeadSpeed{index}')
        speed=event.find('.//SpeedAction')
        # Retain SR controller ownership until next overwrite or owner cleanup.
        speed.find('SpeedActionDynamics').set('value','10000')
        speed.find('SpeedActionTarget/AbsoluteTargetSpeed').set('value',str(stage['speed_mps']))
        condition=event.find('.//Condition');condition.set('name',f'MovingLeadAfterActive{index}')
        condition.set('delay',str(stage['after_follow_active_s']))
        trigger=condition.find('ByValueCondition');trigger.clear()
        ET.SubElement(trigger,'ParameterCondition',parameterRef=parameter,value='1',rule='equalTo')
        maneuver.append(event)

class MovingLeadEvidence:
    """Readback-confirmed trial evaluation only. GT never enters core decisions."""
    def __init__(self):
        self.rows=[];self.moving=False;self.slowed=False;self.stopped=False;self.complete=False
        self.stop_start=None;self.stop_progress=None;self.departure=False;self.peak_target=0.

    def observe(self,row):
        if not row['matched'] or row['readback_frame']!=row['frame']+1 or (self.rows and row['frame']<=self.rows[-1]['frame']):
            raise ValueError('MOVING_LEAD_EVALUATION_READBACK')
        self.rows.append(row)
        if row['source']!='SENSOR_ONLY':raise ValueError('MOVING_LEAD_EVALUATION_SOURCE')
        if row['fresh'] and row['lead_speed']>1. and row['sensor_lead_speed']>.2 and row['ego_speed']>.2:
            self.moving=True;self.peak_target=max(self.peak_target,row['target'])
        if self.moving and row['fresh'] and .2<row['lead_speed']<1. and row['target']<self.peak_target:
            self.slowed=True
        stopped=(self.slowed and max(row['ego_speed'],row['sensor_speed'],row['lead_speed'])<=.2
            and row['target']<=.2 and 2.5<=row['gap']<=4.5)
        if not self.stopped:
            if stopped:
                if self.stop_start is None:self.stop_start=row['time']
                if row['time']-self.stop_start>=1.-1e-7:
                    self.stopped=True;self.stop_progress=row['progress']
            else:self.stop_start=None
        elif row['fresh'] and row['lead_speed']>.2 and row['sensor_lead_speed']>.2 and row['target']>0 and row['throttle']>0:
            self.departure=True
        if self.departure and row['progress']-self.stop_progress>=1. and min(row['ego_speed'],row['sensor_speed'])>.2:
            self.complete=True

    def summary(self):
        return dict(moving=self.moving,slowed=self.slowed,stopped_1s=self.stopped,
            fresh_departure=self.departure,reapproach_1m=self.complete,complete=self.complete,
            confirmed_samples=len(self.rows),stop_start=self.stop_start,stop_progress=self.stop_progress,
            peak_ego_kmh=max((r['ego_speed']*3.6 for r in self.rows),default=0.),
            scope='READBACK_AND_SENSOR_WITH_INDEPENDENT_GT_EVALUATION')


from .scenario_termination import FollowTermination
class MovingLeadTermination(FollowTermination):
    def __init__(self,stop_scenario,record,phase,boundary,window_s):
        super().__init__(stop_scenario,record)
        self.phase,self.boundary,self.window_s=phase,boundary,window_s

    def decision(self,clock,*,normal_stop=False):
        reason=super().decision(clock,normal_stop=normal_stop)
        return 'MOVING_LEAD_COMPLETE' if reason=='NORMAL_STOP_CANDIDATE' else reason

    def complete(self,*,brake_confirmed,error=None):
        if self.result is not None:
            if error:self.result.update(status='NOT_PASSED',error=error)
            return self.result
        if self.request is None:raise RuntimeError('NO_MOVING_LEAD_STOP_REQUEST')
        proof=self.boundary().trial.summary()
        ok=(self.request['reason']=='MOVING_LEAD_COMPLETE' and proof['complete'] and brake_confirmed
            and not error and self.phase.terminal and not self.phase.guard.fault.is_set())
        self.result={**self.request,'status':'MOVING_LEAD_COMPLETE' if ok else 'NOT_PASSED',
            'brake_confirmed':brake_confirmed,'error':error,'moving_lead':proof}
        try:self.record(dict(event='MOVING_LEAD_TERMINATED',**self.result))
        finally:self.stop_scenario()
        return self.result


def verify_live_map(world,api,plan):
    """Geometry-only approval gate before spawning; never sensor evidence."""
    roadmap=world.get_map();rows=[]
    if roadmap.name.split('/')[-1]!='Town02':raise ValueError('MOVING_LEAD_MAP_MISMATCH')
    heading=math.atan2(plan.route.points[1].y_m-plan.route.points[0].y_m,
        plan.route.points[1].x_m-plan.route.points[0].x_m)
    for point in plan.route.points:
        wp=roadmap.get_waypoint(api.Location(x=point.x_m,y=-point.y_m,z=point.z_m),project_to_road=False)
        if wp is None:raise ValueError('MOVING_LEAD_MAP_POINT_MISSING')
        error=math.hypot(wp.transform.location.x-point.x_m,-wp.transform.location.y-point.y_m)
        yaw=-math.radians(wp.transform.rotation.yaw)
        angle=abs(math.atan2(math.sin(yaw-heading),math.cos(yaw-heading)))
        row=dict(road=wp.road_id,lane=wp.lane_id,junction=wp.is_junction,error_m=error,angle_rad=angle)
        rows.append(row)
        if (wp.road_id,wp.lane_id)!=(12,-1) or wp.is_junction or error>.5 or angle>.05:
            raise ValueError('MOVING_LEAD_ACTUAL_MAP_MISMATCH:'+str(row))
    return dict(world_id=world.id,map=roadmap.name,plan_sha256=plan.sha256,points=rows)
