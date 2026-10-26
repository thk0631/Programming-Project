"""Single OSC session binding. Optional approved, sole actuation boundary."""
from dataclasses import asdict
import json
from pathlib import Path

from .scenario_bridge import load_stationary_lead_bridge
from ..m2_readiness import ReadinessGate, brake_candidate
from ..m3_follow import lead_input_error
from ..sensor_contract import SimulationClock
from .scenario_termination import FollowTermination


_sessions = {}


class ScenarioSession:
    """Explicit owner registration before OSC constructs its custom controller.

    current_world is the ScenarioRunner provider's accessor, not a new Client.
    The sensor factory returns a lease with read(clock), close(), and start_clock.
    It must never create an ego, tick, or apply vehicle commands.
    """
    def __init__(self, session_id, world, current_world, project_root, output,
                 sensor_factory, *, role='hero', expected_ego_id=None,
                 live_boundary_factory=None, actuation_approved=False,
                 requested_speed_mps=None, lead_ready_timeout_s=2., brake_only=False,
                 diagnostic_complete=None, follow_complete=None, weather_gate=None,
                 backend='direct', offline_backend_factory=None):
        if backend not in ('direct', 'offline_remote'):
            raise ValueError('UNREGISTERED_SCENARIO_BACKEND')
        if ((backend == 'direct' and offline_backend_factory is not None) or
                (backend == 'offline_remote' and not callable(offline_backend_factory))):
            raise ValueError('EXPLICIT_SINGLE_BACKEND_REQUIRED')
        self.backend, self.offline_backend_factory = backend, offline_backend_factory
        if type(brake_only) is not bool or (brake_only and not callable(diagnostic_complete)):
            raise ValueError('BRAKE_ONLY_REQUIRES_COMPLETION_CALLBACK')
        self.brake_only,self.diagnostic_complete=brake_only,diagnostic_complete
        # Generic offline session doubles may omit this; the real integrated
        # runner requires and binds it before creating any project session.
        self.weather_gate=weather_gate
        if weather_gate is not None and (weather_gate.world_id!=world.id or weather_gate.run_id!=session_id):
            raise ValueError('WEATHER_NOT_VERIFIED:SESSION_WORLD_BINDING_MISMATCH')
        if not session_id or session_id in _sessions or not callable(sensor_factory):
            raise ValueError('Unique explicit scenario session required')
        if world.get_map().name.split('/')[-1] != 'Town02':
            raise ValueError('Unexpected scenario map')
        settings=world.get_settings()
        if not settings.synchronous_mode or abs(settings.fixed_delta_seconds-.05)>1e-7:
            raise ValueError('ScenarioRunner must own synchronous .05s ticks')
        self.session_id,self.world,self.world_id=session_id,world,world.id
        self.current_world,self.root=current_world,Path(project_root)
        self.output=Path(output);self.output.mkdir(parents=True,exist_ok=False)
        self.factory,self.role,self.actor_id=sensor_factory,role,expected_ego_id
        if live_boundary_factory is not None and actuation_approved is not True:
            raise ValueError('Explicit approved live boundary required')
        self.live_boundary_factory=live_boundary_factory
        if live_boundary_factory is not None and not brake_only and not callable(follow_complete):
            raise ValueError('NORMAL_ACTUATION_REQUIRES_SR_STOP_CALLBACK')
        self.follow_complete=follow_complete
        self.actuation_approved=actuation_approved is True and live_boundary_factory is not None
        self.requested_speed_mps=requested_speed_mps
        if lead_ready_timeout_s != 2.:raise ValueError('Fixed lead preparation window required')
        self.lead_ready_timeout_s=lead_ready_timeout_s
        self.loop=None
        self.claimed=False;self.closed=False
        _sessions[session_id]=self

    def validate(self, actor):
        live=self.current_world()
        if self.closed or live is None or live.id!=self.world_id or actor.get_world().id!=self.world_id:
            raise RuntimeError('WORLD_OR_SESSION_CHANGED')
        if not actor.is_alive or actor.attributes.get('role_name')!=self.role:
            raise RuntimeError('BORROWED_EGO_INVALID')
        if actor.type_id!='vehicle.lincoln.mkz_2020' or (self.actor_id is not None and actor.id!=self.actor_id):
            raise RuntimeError('BORROWED_EGO_IDENTITY_CHANGED')
        current=live.get_actor(actor.id)
        if current is None or not current.is_alive or current.attributes.get('role_name')!=self.role:
            raise RuntimeError('BORROWED_EGO_MISSING')
        settings=live.get_settings()
        if not settings.synchronous_mode or abs(settings.fixed_delta_seconds-.05)>1e-7:
            raise RuntimeError('TICK_OWNERSHIP_CHANGED')

    def claim(self, actor):
        self.validate(actor)
        if self.claimed:raise RuntimeError('DUPLICATE_EGO_CONTROLLER')
        self.actor_id=actor.id;self.claimed=True
        try:
            self.loop=ProposalLoop(self,actor)
            return self.loop
        except BaseException:
            self.closed=True;_sessions.pop(self.session_id,None)
            raise

    def close(self):
        self.closed=True;_sessions.pop(self.session_id,None)


def claim_session(session_id, actor, *, actuation_enabled=False):
    if session_id not in _sessions:
        raise RuntimeError('UNREGISTERED_SCENARIO_SESSION: no implicit Client or attach')
    session=_sessions[session_id]
    if actuation_enabled is not session.actuation_approved:
        raise RuntimeError('SESSION_ACTUATION_APPROVAL_MISMATCH')
    return session.claim(actor)


class ProposalLoop:
    def __init__(self, session, actor):
        self.session,self.actor=session,actor
        if session.backend == 'direct':
            self.bridge=load_stationary_lead_bridge(session.root,requested_speed_mps=session.requested_speed_mps)
        else:
            from .scenario_backend import OfflineScenarioBackend
            from .scenario_dds import ScenarioDdsPeer
            self.bridge=session.offline_backend_factory(session,actor.id)
            if (type(self.bridge) not in (OfflineScenarioBackend, ScenarioDdsPeer) or
                    self.bridge.offline_only is not True or
                    self.bridge.binding.session_id != session.session_id or
                    self.bridge.binding.world_id != session.world_id or
                    self.bridge.binding.ego_id != actor.id or self.bridge.state != 'CREATED'):
                raise ValueError('OFFLINE_BACKEND_SESSION_BINDING_MISMATCH')
        self.stream=(session.output/'commands.jsonl').open('x',encoding='utf8')
        self.lease=None;self.boundary=None;self.closed=False;self.last_clock=None;self.last_command=None
        self.normal_start=None
        self.termination=(FollowTermination(session.follow_complete,self._termination_record)
            if session.live_boundary_factory and not session.brake_only else None)
        self.sensor_diagnostic=None
        try:
            if session.live_boundary_factory:
                self.boundary=session.live_boundary_factory(session.world,actor,session.output,
                    lambda:session.validate(actor))
            self.actor_preparation=getattr(self.boundary,'preparation',None)
            if self.actor_preparation is None:self._start_sensors()
        except BaseException:
            if session.backend == 'offline_remote':self.bridge.close('INITIALIZATION_EXCEPTION')
            self.stream.close()
            if self.lease:self.lease.close()
            if self.boundary:
                try:self.boundary.emergency_stop('INITIALIZATION_EXCEPTION')
                finally:self.boundary.close()
            raise

    def _start_sensors(self):
        if self.session.weather_gate:
            self.session.weather_gate.check('BEFORE_SENSOR_PREPARATION')
        self.lease=self.session.factory(self.session.world,self.actor,self.session.output)
        self.gate=ReadinessGate(self.session.root/'config/m2_entry_gates_v1.json',self.lease.start_clock)

    def _termination_record(self,row):
        self.stream.write(json.dumps(row,allow_nan=False)+'\n');self.stream.flush()

    def _begin_stop(self,reason,clock):
        if self.session.backend == 'offline_remote':self.bridge.abort(reason)
        # A boundary exception has already issued its priority brake. Keep that
        # request for next-frame verification rather than issue a duplicate.
        try:self.termination.begin_stop(reason,clock)
        finally:
            pending=self.boundary.pending_control
            if not (pending and pending['clock']==asdict(clock)
                    and pending['command']['throttle']==0. and pending['command']['brake']==1.
                    and self.boundary.abort_reason):
                prefix='FINALIZATION:' if reason=='NORMAL_STOP_CANDIDATE' else ''
                self.boundary.emergency_stop(prefix+reason,clock)
        return brake_candidate(clock)

    def _finish_stop(self,clock):
        try:
            confirmed=self.boundary.confirm_previous(clock)
            ok=bool(confirmed and confirmed['request_clock']==self.termination.request['clock']
                and confirmed['actual']['throttle']==0. and confirmed['actual']['brake']==1.)
            error=None if ok else 'TERMINAL_BRAKE_NOT_CONFIRMED'
            if ok:error=self.boundary.check_terminal_safety(clock,
                normal_stop=self.termination.request['reason']=='NORMAL_STOP_CANDIDATE')
            result=self.termination.complete(brake_confirmed=ok,
                error=error)
        except Exception as exc:
            result=self.termination.complete(brake_confirmed=False,error=str(exc))
        (self.session.output/'follow-termination.json').write_text(json.dumps(result,indent=2),encoding='utf8')
        return brake_candidate(clock)

    def record(self, clock, command, detail, *, estimate=None, selection=None, ready=False):
        self.last_command=command
        application=None
        if self.boundary:
            if self.session.weather_gate and (ready or (command and command.throttle>0)):
                self.session.weather_gate.check('BEFORE_FOLLOW_ACTIVE' if self.normal_start is None else 'BEFORE_NORMAL_COMMAND')
            application=self.boundary.step(command,estimate,selection,clock,detail,ready=ready)
        row={'session_id':self.session.session_id,'ego_id':self.actor.id,
             'clock':asdict(clock),'command':asdict(command) if command else None,
             'detail':detail,'application':application,
             'applied':bool(application and application.get('applied') is True),
             'evaluation':'INDEPENDENT_LOG' if self.boundary else 'NOT_RUN'}
        self.stream.write(json.dumps(row,allow_nan=False)+'\n');self.stream.flush()
        if application and application.get('abort_reason'):
            raise RuntimeError('SUPERVISOR:'+application['abort_reason'])
        return command

    def step(self):
        if self.closed:raise RuntimeError('CLOSED_SCENARIO_LOOP')
        clock=self.last_clock or (self.lease.start_clock if self.lease else None)
        try:
            self.session.validate(self.actor)
            snapshot=self.session.current_world().get_snapshot()
            clock=SimulationClock(snapshot.timestamp.elapsed_seconds,snapshot.frame)
            if snapshot.find(self.actor.id) is None:raise RuntimeError('EGO_ABSENT_FROM_SNAPSHOT')
            if self.termination:
                if self.termination.request is not None:return self._finish_stop(clock)
                pending=self.boundary.pending_control
                if pending and pending['clock']!=asdict(clock):self.boundary.confirm_previous(clock)
                reason=self.termination.decision(clock,normal_stop=self.boundary.normal_stop_candidate())
                if reason:return self._begin_stop(reason,clock)
            if self.session.weather_gate and (self.session.weather_gate.applied or self.lease is not None):
                self.session.weather_gate.check('BEFORE_SENSOR_READINESS')
            if self.actor_preparation is not None and self.lease is None:
                if self.last_clock and clock.frame!=self.last_clock.frame+1:
                    raise RuntimeError('DUPLICATE_OR_MISSING_TICK')
                self.last_clock=clock
                command=self.record(clock,brake_candidate(clock),{'state':'PHYSICS_SETTLING'})
                # No wait/tick here. Return to SR's tree so its sole tick owner runs.
                if self.actor_preparation.ready:self._start_sensors()
                return command
            if self.last_clock is None and clock==self.lease.start_clock:
                self.last_clock=clock
                return self.record(clock,brake_candidate(clock),{'state':'WAITING_FOR_FIRST_TICK'})
            if self.last_clock and clock.frame!=self.last_clock.frame+1:
                raise RuntimeError('DUPLICATE_OR_MISSING_TICK')
            self.last_clock=clock
            estimate,selection,sensor_detail=self.lease.read(clock)
            decision=self.gate.accept(estimate,clock)
            if decision.state=='ABORT':raise RuntimeError(decision.reason)
            if decision.state!='READY':
                return self.record(clock,brake_candidate(clock),{'state':decision.state,'sensors':sensor_detail})
            if self.session.brake_only:
                # Original readiness/provenance gate above is mandatory. No core
                # start/observe, and no need to pretend a detected lead is CLEAR.
                live=sensor_detail.get('live_inference',{})
                complete=(live.get('status')=='SUCCESS' and live.get('frame')==clock.frame
                          and live.get('timestamp_s')==clock.timestamp_s)
                command=self.record(clock,brake_candidate(clock),
                    {'state':'BRAKE_ONLY_SENSOR_READY' if complete else 'BRAKE_ONLY_WAITING_FOR_LIVE_INFERENCE',
                     'sensors':sensor_detail,'ego_estimate':asdict(estimate)},estimate=estimate)
                if complete:
                    self.sensor_diagnostic={'status':'PASS','clock':asdict(clock),
                        'ego_estimate':asdict(estimate),'sensors':sensor_detail,
                        'normal_follow':'NOT_RUN'}
                    (self.session.output/'sensor-readiness.json').write_text(
                        json.dumps(self.sensor_diagnostic,indent=2),encoding='utf8')
                    self.session.diagnostic_complete()  # SR stop flag, never tick.
                elif clock.timestamp_s-self.lease.start_clock.timestamp_s>self.session.lead_ready_timeout_s:
                    raise RuntimeError('BRAKE_ONLY_LIVE_INFERENCE_TIMEOUT')
                return command
            if self.boundary and self.bridge.state=='CREATED' and selection is not None:
                input_error=lead_input_error(selection,clock)
                if input_error:raise RuntimeError(input_error)
            # A stopped-lead trial may not accelerate on valid absence. Wait only
            # before the first core step, with full brake and the original ego
            # readiness gate intact. Once started, existing loss handling applies.
            if self.boundary and self.bridge.state=='CREATED' and (
                    selection is None or not selection.observation.exists):
                if clock.timestamp_s-self.lease.start_clock.timestamp_s > self.session.lead_ready_timeout_s:
                    raise RuntimeError('LEAD_PREPARATION_TIMEOUT')
                return self.record(clock,brake_candidate(clock),
                    {'state':'WAITING_FOR_FIRST_LEAD','sensors':sensor_detail},estimate=estimate)
            if self.bridge.state=='CREATED':self.bridge.start()
            command,detail=self.bridge.observe(estimate,selection,clock)
            detail.update(sensors=sensor_detail,ego_estimate=asdict(estimate))
            if self.session.backend == 'direct':
                ready=(detail.get('observation_status')=='VALID_LEAD'
                       and self.bridge.follow.world is not None and not self.bridge.follow.abort_reason)
            else:
                ready=(self.bridge.ready and detail.get('state')=='RUNNING'
                       and detail.get('observation_status')=='VALID_LEAD')
            self.record(clock,command,detail,estimate=estimate,selection=selection,ready=ready)
            if ready and self.normal_start is None:
                self.normal_start=clock
                if self.termination:self.termination.activate(clock)
            if detail['state']=='ABORTED':raise RuntimeError(detail['reason'])
            return command
        except BaseException as exc:
            reason=type(exc).__name__+':'+str(exc)
            if self.termination and isinstance(exc,Exception) and clock is not None:
                # Latch now, then confirm braking on the next SR-owned tick.
                # If the session itself is lost, confirmation fails and cannot PASS.
                if self.termination.request is None:return self._begin_stop('SAFETY_ABORT:'+reason,clock)
                self.termination.complete(brake_confirmed=False,error=reason)
                return brake_candidate(clock)
            # A failed worker/read can precede command generation. Replace the last
            # applied throttle at the same sole boundary; never wait for another tick.
            try:
                if self.boundary:self.boundary.emergency_stop(reason,clock)
                else:self.record(clock,brake_candidate(clock),{'state':'ABORTED','reason':reason})
            finally:self.close('ABORTED:'+reason)
            raise

    def close(self, reason='SCENARIO_ENDED'):
        if self.closed:return self.cleanup
        self.closed=True
        boundary_cleanup=None
        if self.boundary:
            confirmed_end=(self.termination and self.termination.result and
                           self.termination.result['brake_confirmed'])
            try:
                if not confirmed_end:self.boundary.emergency_stop('FINALIZATION:'+reason,self.last_clock)
            except Exception:pass  # Boundary records failed attempts; cleanup still required.
            try:boundary_cleanup=self.boundary.close()
            except Exception as exc:boundary_cleanup={'errors':[str(exc)]}
        remote_cleanup=None
        if self.session.backend == 'offline_remote':
            # Stop accepting replies and close only the owned worker. Failure
            # here must not skip sensor/SR/world cleanup owned by other layers.
            try:remote_cleanup=self.bridge.close(reason)
            except Exception as exc:remote_cleanup={'errors':[str(exc)]}
        try:
            cleanup=self.lease.close() if self.lease else {'errors':[],'status':'NOT_CREATED_BEFORE_PHYSICS_READY'}
        except Exception as exc:cleanup={'errors':[str(exc)]}
        self.cleanup={'reason':reason,'sensors':cleanup,
                      'core':remote_cleanup if self.session.backend == 'offline_remote' else self.bridge.close(reason),
                      'follow_termination':self.termination.result if self.termination else None,
                      'boundary':boundary_cleanup,
                      'scenario_actors_destroyed_by_project':False,
                      'world_restored':'EXTERNAL_CONFIRMATION_REQUIRED',
                      'server_exit':'EXTERNAL_CONFIRMATION_REQUIRED','performance':'NOT_RUN'}
        try:
            (self.session.output/'cleanup.json').write_text(json.dumps(self.cleanup,indent=2),encoding='utf8')
        finally:
            self.stream.close();self.session.close()
        return self.cleanup
