"""Opt-in endpoint adapter: borrowed SR actors, existing sole actuator/tick owner.

Actual activation requires sealed low-speed authority. A stationary SR actor beyond the endpoint
remains a collision/identity/minimum-gap veto, never an endpoint success input.
"""
from dataclasses import asdict
import math

from ..scenario_endpoint import PROFILE,PROFILE_20,RESUME_PROFILE,load_prepared_endpoint,require_offline,require_scope,check_reply
from ..m3_urban_completion import EndpointCompletion
from ..m3_urban_ego import project_static
from .scenario_actuation import ScenarioActuation,ActuationCriteria
from .scenario_termination import FollowTermination


class EndpointActuation(ScenarioActuation):
    def __init__(self,world,ego,stationary_actor,prepared,output,signal_plan=None,turn_plan=None,**kwargs):
        phase=kwargs.get('phase_contract')
        require_scope(world,phase,prepared);prepared.verify(world,phase.binding)
        self.prepared_route=prepared
        self.resume20=prepared.binding.profile==RESUME_PROFILE
        self.permanent_pedestrian=bool(prepared.config.get('f01')) and not self.resume20
        self.clearance_input=None
        self.turn_plan=turn_plan
        if bool(prepared.config.get('turn_profile'))!=(turn_plan is not None):raise ValueError('TURN_APPLY_OPT_IN_REQUIRED')
        if turn_plan is not None:
            from ..scenario_integrated import selected,require_world
            if selected(prepared):require_world(world,phase,turn_plan)
            else:require_offline(world,phase)
            if turn_plan.prepared is not prepared or turn_plan.signal_plan is not signal_plan:
                raise ValueError('TURN_ACTUATION_BINDING')
            turn_plan.verify_integrity()
        self.signal_plan=signal_plan;self.signal_input=None
        if signal_plan is not None:
            from ..scenario_signal_trial import require_plan
            require_plan(world,phase,prepared,signal_plan)
        self.endpoint_completion=EndpointCompletion(prepared.route,.5,len(signal_plan.geometry) if signal_plan is not None else 0)
        self.endpoint_pending=None;self.endpoint_rows=[];self.endpoint_terminal=None
        self.pre_drive_brake_confirmed=False;self.endpoint_motion=[]
        self.pedestrian_input=None;self.pedestrian_held=False;self.pedestrian_since=None;self.pedestrian_complete=False
        self.pedestrian_risk_seen=False
        super().__init__(world,ego,stationary_actor,prepared.route,output,
            phase_brake_profile=prepared.binding.profile,**kwargs)

    def _check_initial_gap(self,clock,gap,stage):
        e,n=self._same_frame_actors(clock)
        for actor,expected in (((e,self.prepared_route.start),) if self.resume20 else ((e,self.prepared_route.start),(n,self.prepared_route.stationary_actor))):
            t=actor.get_transform();p=t.location
            angle=math.atan2(math.sin(math.radians(t.rotation.yaw)+expected['yaw_rad']),
                             math.cos(math.radians(t.rotation.yaw)+expected['yaw_rad']))
            if math.hypot(p.x-expected['x_m'],-p.y-expected['y_m'])>.5 or abs(angle)>.05:
                raise RuntimeError('ENDPOINT_INITIAL_ACTOR_PLACEMENT')
        if not self.resume20 and self._minimum_gap(gap)<self.criteria.minimum_safe_gap_m:
            raise RuntimeError('ENDPOINT_INITIAL_ACTOR_GAP')
        row=dict(event='ENDPOINT_INITIAL_ACTOR_PLACEMENT',phase=stage,clock=asdict(clock),
                 passed=True,gt_gap_m=gap.get('longitudinal_gt_gap_m'),endpoint_success_input=False)
        self.initial_gap_records.append(row);self._record(row)

    def _collect(self,clock):
        truth,gt=super()._collect(clock)
        if self.turn_plan is not None and not self.single_ego:self._minimum_gap(gt['gap'])
        self.endpoint_truth,self.endpoint_gt=truth,gt
        return truth,gt

    def _minimum_gap(self,gap):
        if self.turn_plan is None:return super()._minimum_gap(gap)
        # The SR-owned monitor is beyond the curved endpoint, not a lead
        # on Ego's instantaneous axis. Retain that axis measurement, but
        # supervise planar body separation at the SAME 2m bound, including ARM.
        from .scenario_intersection_scene import footprint_gap
        bodies=[list({tuple(v[:2]) for v in gap[k]})
            for k in ('ego_world_corners','lead_world_corners')]
        if any(len(b)<3 or any(not math.isfinite(v) for xy in b for v in xy) for b in bodies):
            raise ValueError('TURN_MONITOR_BODY_GEOMETRY')
        gap['monitor_footprint_gap_m']=footprint_gap(*bodies)
        gap['monitor_gap_semantics']='planar body distance; GT supervisor only'
        return gap['monitor_footprint_gap_m']

    def _endpoint_valid(self,proposal,estimate,selection,clock,detail):
        from ..ros2_contract import ScenarioEndpointRequest,scenario_reply_from_core
        request=ScenarioEndpointRequest(self.phase_contract.binding,self.phase_contract.request_id,
            clock,estimate,selection,self.prepared_route.binding)
        if self.signal_plan is not None:
            from ..ros2_contract import ScenarioSignalRequest
            if self.signal_input is None or self.signal_input.plan_sha256!=self.signal_plan.sha256:
                raise ValueError('SIGNAL_APPLY_BINDING')
            request=ScenarioSignalRequest(request.binding,request.request_id,clock,estimate,selection,request.endpoint,self.signal_input)
        if self.turn_plan is not None:
            from ..ros2_contract import ScenarioTurnRequest
            request=ScenarioTurnRequest(request.binding,request.request_id,clock,estimate,selection,
                request.endpoint,self.signal_input,self.turn_plan.binding)
        core_detail={k:v for k,v in detail.items() if k not in ('sensors','ego_estimate')}
        if self.prepared_route.config.get('f01'):
            from ..ros2_contract import ScenarioPedestrianRequest,ScenarioPedestrianLeadRequest
            from ..scenario_pedestrian import check_geometry,with_lead
            from ..scenario_integrated import selected
            if selected(self.prepared_route):
                from ..ros2_contract import ScenarioIntegratedRequest
                request=ScenarioIntegratedRequest(request.binding,request.request_id,clock,estimate,selection,request.endpoint,self.pedestrian_input,self.clearance_input,self.signal_input,self.turn_plan.binding)
            elif self.resume20:
                from ..ros2_contract import ScenarioPedestrianResumeRequest
                request=ScenarioPedestrianResumeRequest(request.binding,request.request_id,clock,estimate,selection,request.endpoint,self.pedestrian_input,self.clearance_input)
            elif self.prepared_route.binding.profile=='remote_pedestrian_stop_live5_v1':
                from ..ros2_contract import ScenarioPedestrianEndpointRequest
                request=ScenarioPedestrianEndpointRequest(request.binding,request.request_id,clock,estimate,selection,request.endpoint,self.pedestrian_input)
            else:
                cls=ScenarioPedestrianLeadRequest if with_lead(self.prepared_route) else ScenarioPedestrianRequest
                request=cls(request.binding,request.request_id,clock,estimate,selection,
                    request.endpoint,self.signal_input,self.turn_plan.binding,self.pedestrian_input)
            proof=core_detail['pedestrian_stop']
            if not self.resume20:
                check_geometry(self.prepared_route,proof,estimate.ego,self.pedestrian_input)
                if self.pedestrian_held and not proof['held']:raise ValueError('F01_RELEASE_FORBIDDEN')
            self.pedestrian_held=proof['held']
        scenario_reply_from_core(request,proposal,core_detail)
        check_reply(core_detail['prepared_route'],self.phase_contract.binding,self.prepared_route,estimate.ego)
        if self.turn_plan is not None:self.turn_plan.check_reply(core_detail,proposal,estimate.ego,clock)
        if self.prepared_route.config['actual_enabled']:
            if not self.pre_drive_brake_confirmed:raise ValueError('ENDPOINT_PRE_DRIVE_BRAKE_NOT_CONFIRMED')
            if self.prepared_route.binding.profile not in (PROFILE_20,RESUME_PROFILE) and (not getattr(self,'debug_observe',None) and estimate.ego.speed_mps>10/3.6 or detail['target']['speed_mps']>10/3.6):
                raise ValueError('ENDPOINT_SENSOR_OR_TARGET_SPEED_LIMIT_10_KMH')
            if detail['target']['speed_mps']>self.prepared_route.config['requested_speed_mps']:
                raise ValueError('ENDPOINT_TARGET_EXCEEDS_PROFILE')
        return True

    def _supervise(self,gt,*,settling=False):
        reasons=super()._supervise(gt,settling=settling)
        if self.prepared_route.config['actual_enabled'] and self.prepared_route.binding.profile not in (PROFILE_20,RESUME_PROFILE) and gt['gap']['ego_gt_speed_mps']>10/3.6:
            reasons.append('ENDPOINT_GT_SPEED_LIMIT_10_KMH')
        return reasons

    def actual_motion_confirmed(self):
        rows=self.endpoint_motion
        return bool(rows and max(r['progress_m'] for r in rows)-min(r['progress_m'] for r in rows)>=1.
            and max(r['speed_mps'] for r in rows)>.2)

    def step(self,proposal,estimate,selection,clock,detail,*,ready=False,conflicts=None):
        if conflicts is not None:raise ValueError('ENDPOINT_CONFLICT_SCOPE')
        result=super().step(proposal,estimate,selection,clock,detail,ready=ready)
        if result['normal_sensor_control']:
            proof=detail['prepared_route']
            self.endpoint_pending=dict(ego=estimate.ego,truth=self.endpoint_truth,clock=clock,
                pedestrian_held=self.pedestrian_held,
                pedestrian_risk=self.pedestrian_input is not None and self.pedestrian_input.evidence[1].status=='RISK',
                margin=self.endpoint_gt['sample']['lane_margin_m'],
                row=dict(remaining_m=proof['remaining_m'],retired_signals=detail['route_signal']['retired'] if self.signal_plan is not None else 0,abort=self.abort_reason,
                    mode='ENDPOINT' if 'endpoint_limit' in detail['target']['reasons'] else 'APPROACH',
                    binding=['endpoint'] if 'endpoint_limit' in detail['target']['reasons'] else [],
                    target=detail['target'],command=asdict(proposal),attempted=True,
                    returned=result['application']['api_returned'],cycle_completed=False),
                request_id=self.phase_contract.request_id,route_binding=proof['binding'])
            if self.prepared_route.config.get('f01') and selection is not None and self.signal_plan is not None:
                # Evidence only: preserve independent causes, not another policy owner.
                # Reasons can name non-binding caps; final target is recorded separately.
                signal=detail['route_signal'];pedestrian=detail['pedestrian_stop']
                sample=self.signal_input.measurement
                self.endpoint_pending['constraint_evidence']=dict(
                    signal=dict(measurement=asdict(sample) if sample else None,
                        effective=signal['effective'],green_count=signal['green_count'],
                        hold=signal['hold'],active_identity=signal['active_identity']),
                    lead=dict(observation=asdict(selection.observation),origins=[asdict(o) for o in selection.evidence.origins],
                        hold='moving_lead_wait_fresh_departure' in detail['target']['reasons']),
                    pedestrian=dict(pedestrian),
                    final_target=dict(detail['target']))
        return result

    def confirm_previous(self,clock):
        pending=self.endpoint_pending
        confirmed=super().confirm_previous(clock)  # includes unchanged END/ACK before credit
        if confirmed and pending is not None:
            self.endpoint_pending=None
            if (confirmed['request_clock']!=asdict(pending['clock']) or
                    not confirmed['reason'].startswith('NORMAL_SENSOR_') or
                    self.phase_contract.stage!='COMPLETE' or self.phase_contract.guard.fault.is_set()):
                raise RuntimeError('ENDPOINT_READBACK_NOT_NORMAL_COMPLETE')
            pending['row']['cycle_completed']=True
            if self.prepared_route.config.get('f01'):
                self.pedestrian_risk_seen |= pending['pedestrian_risk']
                stopped=(pending['pedestrian_held'] and pending['ego'].speed_mps<=.2 and pending['truth'].speed_mps<=.2
                         and pending['row']['target']['stop_required'] and pending['row']['command']['brake']==1.)
                if not stopped:self.pedestrian_since=None
                elif self.pedestrian_since is None:self.pedestrian_since=pending['clock'].timestamp_s
                self.pedestrian_complete=bool(stopped and self.pedestrian_risk_seen and pending['clock'].timestamp_s-self.pedestrian_since>=1.-1e-9)
            result=self.endpoint_completion.observe(pending['ego'],pending['truth'],pending['clock'],
                pending['row'],pending['margin'],startup=False,diagnostic=bool(getattr(self,'debug_observe',None)))
            record=dict(event='ENDPOINT_OBSERVED_AFTER_READBACK',clock=asdict(pending['clock']),
                readback_clock=asdict(clock),request_id=pending['request_id'],route_binding=pending['route_binding'],
                **result)
            if 'constraint_evidence' in pending:
                record['constraint_evidence']=pending['constraint_evidence']
            if self.prepared_route.binding.profile in (PROFILE_20,RESUME_PROFILE):
                record.update(target_speed_mps=pending['row']['target']['speed_mps'],
                    speed_caution=max(result['gt_speed_mps'],result['sensor_speed_mps'])*3.6>=25.)
            self.endpoint_rows.append(record);self._record(record)
            self.endpoint_motion.append(dict(progress_m=self.route.length-result['gt_remaining_m'],
                speed_mps=result['gt_speed_mps']))
        if confirmed and confirmed['reason'].startswith('PREPARATION'):
            self.pre_drive_brake_confirmed=True
        return confirmed

    def normal_stop_candidate(self):
        last=self.endpoint_completion.last
        return bool((self.pedestrian_complete if self.permanent_pedestrian else last and last['complete']) and not self.abort_reason and not self.readback_errors
            and not self.supervisor_interventions and not self.collisions and not self.application_errors
            and self.pending_control is None and self.endpoint_pending is None
            and self.normal_requests==self.normal_confirmations and self.normal_requests>0
            and self.phase_contract.stage=='COMPLETE' and not self.phase_contract.guard.fault.is_set()
            and (not self.prepared_route.config['actual_enabled'] or self.actual_motion_confirmed()))

    def emergency_stop(self,reason,clock=None):
        # A brake replacement cannot confirm the discarded normal proposal.
        self.endpoint_pending=None
        return super().emergency_stop(reason,clock)

    def check_terminal_safety(self,clock,*,normal_stop):
        reason=super().check_terminal_safety(clock,normal_stop=False)  # keep all actor/traffic/collision vetoes
        if reason:return reason
        if normal_stop:
            if self.permanent_pedestrian:
                return None if self.pedestrian_complete and self.endpoint_truth.speed_mps<=.2 else 'F01_STOP_NOT_HELD'
            truth=self.endpoint_truth;p=project_static(self.route,truth.position);end=self.route.points[-1]
            if (not self.endpoint_completion.last or not self.endpoint_completion.last['complete'] or
                    truth.speed_mps>.2 or abs(self.route.length-p.s)>.5 or
                    math.hypot(truth.position.x_m-end.x_m,truth.position.y_m-end.y_m)>.5):
                return 'ENDPOINT_TERMINAL_STOP_NOT_HELD'
        return None

    def finish(self,**external_cleanup):
        required=('owned_sensors_clean','worker_clean','scenario_actors_clean','world_restored','runner_exit_ok','server_exit_ok','ports_released')
        checks={k:external_cleanup.get(k) is True for k in required}
        checks.update(endpoint_terminal_confirmed=bool(self.endpoint_terminal and self.endpoint_terminal['status']==('PEDESTRIAN_STOP_HELD' if self.permanent_pedestrian else 'ENDPOINT_STOP_CANDIDATE')),
            normal_readbacks=self.normal_requests>0 and self.normal_requests==self.normal_confirmations,
            no_errors=not any((self.abort_reason,self.readback_errors,self.supervisor_interventions,self.collisions,self.application_errors,self.cleanup_errors)),
            collision_sensors_clean=self.closed and not self.cleanup_errors)
        return dict(status=('F01_OFFLINE_PASS' if self.permanent_pedestrian else 'ENDPOINT_OFFLINE_PASS') if all(checks.values()) else 'NOT_PASSED',checks=checks,
                    endpoint=self.endpoint_completion.last,actual='NOT_RUN',follow='NOT_RUN')


class EndpointTermination(FollowTermination):
    def __init__(self,stop_scenario,record,phase,boundary,window_s):
        super().__init__(stop_scenario,record)
        self.phase,self.boundary,self.window_s=phase,boundary,window_s

    def decision(self,clock,*,normal_stop=False):
        if getattr(self.boundary(),'debug_observe',None):
            if not clock.valid() or self.last_clock and clock.frame<self.last_clock.frame:raise RuntimeError('INVALID_OBSERVATION_CLOCK')
            self.last_clock=clock
            return self.boundary().debug_observe.decision(clock,normal_stop=normal_stop)
        # Shared clock/window validation; no final-gap predicate is used.
        reason=super().decision(clock,normal_stop=normal_stop)
        return ('PEDESTRIAN_STOP_HELD' if self.boundary().permanent_pedestrian else 'ENDPOINT_STOP_CANDIDATE') if reason=='NORMAL_STOP_CANDIDATE' else reason

    def complete(self,*,brake_confirmed,error=None):
        if getattr(self.boundary(),'debug_observe',None):
            return self.boundary().debug_observe.complete(self,brake_confirmed,error)
        if self.result is not None:
            if error:self.result.update(status='NOT_PASSED',error=error)
            return self.result
        if self.request is None:raise RuntimeError('NO_ENDPOINT_STOP_REQUEST')
        b=self.boundary()
        ok=(self.request['reason']==('PEDESTRIAN_STOP_HELD' if b.permanent_pedestrian else 'ENDPOINT_STOP_CANDIDATE') and brake_confirmed and not error
            and self.phase.terminal and not self.phase.guard.fault.is_set()
            and (b.pedestrian_complete if b.permanent_pedestrian else b.endpoint_completion.last and b.endpoint_completion.last['complete']))
        self.result={**self.request,'status':('PEDESTRIAN_STOP_HELD' if b.permanent_pedestrian else 'ENDPOINT_STOP_CANDIDATE') if ok else 'NOT_PASSED',
            'brake_confirmed':brake_confirmed,'error':error,'endpoint':b.endpoint_completion.last,
            'termination_mode':'pedestrian_stop_hold' if b.permanent_pedestrian else 'prepared_route_endpoint',
            **({'pedestrian_stop':dict(complete=b.pedestrian_complete,stop_start_s=b.pedestrian_since)} if b.permanent_pedestrian else {}),
            'actual':('EXERCISED' if b.prepared_route.config['actual_enabled'] else 'NOT_RUN'),'follow':'NOT_RUN'}
        b.endpoint_terminal=self.result
        try:self.record(dict(event='ENDPOINT_TERMINATED',**self.result))
        finally:self.stop_scenario()
        return self.result


def configure_xosc(tree,root,*,live=False,profile=PROFILE,observation=False):
    """Only the explicit run copy changes: SR still spawns both real actors."""
    p=load_prepared_endpoint(root,profile=profile,live=live)
    if profile==RESUME_PROFILE:
        from .scenario_pedestrian_resume import configure_xosc as resume_xosc
        return resume_xosc(tree,p,observation=observation)
    for name,point in (('hero',p.start),('lead',p.stationary_actor)):
        nodes=tree.findall(f".//Private[@entityRef='{name}']/PrivateAction/TeleportAction/Position/WorldPosition")
        if len(nodes)!=1:raise ValueError('ENDPOINT_XOSC_ACTOR_PLACEMENT')
        for k,v in dict(x=point['x_m'],y=-point['y_m'],z=.5,h=-point['yaw_rad']).items():nodes[0].set(k,str(v))
    if any(float(n.get('value'))!=0. for n in tree.findall('.//AbsoluteTargetSpeed')):
        raise ValueError('ENDPOINT_STATIONARY_ACTOR_REQUIRED')
    if profile=='remote_pedestrian_stop_live5_v1':
        from .scenario_pedestrian_trial import configure_xosc
        configure_xosc(tree,p,observation=observation)


def prepared_endpoint_sensors(*,profile,root,session_id,carla_api,backend,signal_plan=None,turn_plan=None):
    """Bind the existing sensor adapter; creation remains with ScenarioSession."""
    from .scenario_sensors import BorrowedSensorLease
    p=turn_plan.prepared if turn_plan is not None else load_prepared_endpoint(root,profile=profile)
    if turn_plan is not None and (profile!=turn_plan.profile or signal_plan is not turn_plan.signal_plan):
        raise ValueError('TURN_SENSOR_FACTORY_BINDING')
    if turn_plan is not None:turn_plan.verify_integrity()
    def sensors(world,ego,folder):
        if turn_plan is not None:turn_plan.verify_integrity()
        return BorrowedSensorLease(world,ego,folder,carla_api=carla_api,
            project_root=root,session_id=session_id,backend=backend,prepared_route=p,
            **({'signal_plan':signal_plan} if signal_plan is not None else {}))
    sensors.endpoint_binding=p.binding
    if signal_plan is not None:sensors.signal_plan=signal_plan
    return sensors


def create_prepared_endpoint_session(*,profile,root,session_id,world,current_world,ego,stationary_actor,
        output,sensor_factory,peer,phase,carla_api,exclusive_writer_check,stop_scenario,signal_plan=None,turn_plan=None):
    """Single opt-in SR registration seam; no spawn, Client, worker, or tick here."""
    from .scenario_session import ScenarioSession
    from .scenario_dds import ScenarioDdsPeer
    p=turn_plan.prepared if turn_plan is not None else load_prepared_endpoint(root,profile=profile)
    require_offline(world,phase);p.verify(world,phase.binding)
    if turn_plan is not None and (profile!=turn_plan.profile or peer.turn_plan is not turn_plan
            or signal_plan is not turn_plan.signal_plan):raise ValueError('TURN_RUNTIME_BINDING')
    if signal_plan is not None and (signal_plan.route.points!=p.route.points or
            getattr(sensor_factory,'signal_plan',None) is not signal_plan or peer.signal_plan is not signal_plan):
        raise ValueError('SIGNAL_RUNTIME_BINDING')
    if (type(peer) is not ScenarioDdsPeer or peer.binding!=phase.binding or peer.phase_contract is not phase
            or session_id!=phase.binding.session_id or ego.id!=phase.binding.ego_id
            or getattr(sensor_factory,'endpoint_binding',None)!=p.binding):
        raise ValueError('ENDPOINT_RUNTIME_BINDING')
    # Gap criteria exist only for the retained stationary-actor supervisor.
    # They are never consumed by endpoint completion/terminal success.
    criteria=ActuationCriteria(1.,2.5,4.5,2.,True,2.,1000.)
    def boundary(w,a,folder,validate):
        result=EndpointActuation(w,a,stationary_actor,p,folder/'endpoint',carla_api=carla_api,
            session_id=session_id,validate_session=lambda actor:validate(),exclusive_writer_check=exclusive_writer_check,signal_plan=signal_plan,turn_plan=turn_plan,
            criteria=criteria,enabled=True,phase_contract=phase)
        try:result.arm(session_id)
        except BaseException:
            result.close()
            raise
        return result
    return ScenarioSession(session_id,world,current_world,root,output,sensor_factory,
        expected_ego_id=ego.id,live_boundary_factory=boundary,actuation_approved=True,
        requested_speed_mps=20/3.6,follow_complete=stop_scenario,backend='offline_remote',
        offline_backend_factory=lambda *a:peer,time_contract='sr_step_bound_v1',phase_contract=phase,
        phase_brake_profile=PROFILE,prepared_route=p,signal_plan=signal_plan,turn_plan=turn_plan)
