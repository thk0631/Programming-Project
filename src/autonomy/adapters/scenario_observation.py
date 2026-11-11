"""Explicit local CARLA observation policy; no controller, transport or tick owner."""
from dataclasses import asdict
import json,math

POLICY=dict(version='diagnostic_observe_v1',window_s=60.,preparation_s=5.,
            violations='RECORD_CONTINUE',user_stop='debug-stop.json')

def selected(approval):
    if 'observation_policy' not in approval:
        if approval.get('phase_brake_profile')=='remote_pedestrian_resume20_v1':raise ValueError('F01_RESUME_REQUIRES_DEBUG_OPT_IN')
        return False
    value=approval['observation_policy']
    from ..scenario_integrated import approval_selected,WINDOW_S
    expected={**POLICY,'window_s':WINDOW_S} if approval_selected(approval) else POLICY
    if (approval.get('phase_brake_profile') not in ('remote_pedestrian_stop_live5_v1','remote_pedestrian_resume20_v1') or
            type(value) is not dict or value!=expected or
            any(type(value[k]) is not type(v) for k,v in POLICY.items())):
        raise ValueError('EXACT_F01_OBSERVATION_POLICY_REQUIRED')
    return True

def from_phase(phase):
    authority=getattr(getattr(phase,'guard',None),'phase_live_authority',None)
    return bool(authority and selected(authority.approval))

def safe(value):
    if isinstance(value,float) and not math.isfinite(value):return repr(value)
    if isinstance(value,dict):return {k:safe(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [safe(v) for v in value]
    return value

class Observation:
    def __init__(self,boundary):
        self.boundary=boundary;self.start=None;self.hold=False;self.ending=False
        from ..scenario_integrated import selected
        self.window_s=boundary.prepared_route.config['window_s'] if selected(boundary.prepared_route) else POLICY['window_s']
        self.violation_counts={};self.first={};self.last=None;self.control_fault=None
        self.observation_ticks=0;self.last_publish=None
        self.walker_last=None;self.walker_distance=0.;self.npc_started=False;self.npc_stopped=False
        self.parameter_writer=None;self.publish_error=None
        self.remote_cleanup=None;self.diagnostics={};self.confirmed_control=None
        self.completion_trigger=None

    def diagnostic(self,code,clock,values):
        """One initial value, latest value and state transitions; not a violation."""
        row=self.diagnostics.get(code)
        if row is None:
            self.diagnostics[code]=dict(count=1,first=dict(clock=asdict(clock),values=safe(values)),
                last=dict(clock=asdict(clock),values=safe(values)),transitions=0)
        else:
            if row['last']['values'].get('state')!=values.get('state'):row['transitions']+=1
            row['count']+=1;row['last']=dict(clock=asdict(clock),values=safe(values))

    def violation(self,code,clock,values):
        self.violation_counts[code]=self.violation_counts.get(code,0)+1
        row=dict(code=code,clock=asdict(clock),values=safe(values),handling='RECORD_CONTINUE')
        if code not in self.first:self.first[code]=row
        self.last=row

    def decision(self,clock,*,normal_stop=False):
        if self.start is None:self.start=clock
        stop=self.boundary.output.parent/POLICY['user_stop']
        if stop.exists():
            data=json.loads(stop.read_text(encoding='utf-8-sig'))
            if data!={'run_id':self.boundary.session_id,'action':'STOP'}:raise ValueError('DEBUG_STOP_BINDING')
            self.ending=True;return 'DEBUG_USER_STOP'
        # Credit only the owner's fully confirmed endpoint predicate. The
        # stop-only pedestrian experiment still observes its full window.
        # Reuse the established terminal reason so final brake, END/ACK and
        # owned worker cleanup take the normal finalization path.
        if (normal_stop and
                self.boundary.prepared_route.binding.profile=='remote_pedestrian_resume20_v1' and
                self.boundary.normal_stop_candidate()):
            self.completion_trigger='DESTINATION_STOP_CONFIRMED'
            self.ending=True
            return 'DEBUG_OBSERVATION_COMPLETE'
        if clock.timestamp_s-self.start.timestamp_s>=self.window_s-1e-7:
            self.ending=True;return 'DEBUG_OBSERVATION_COMPLETE'
        return None

    def npc_progress(self,gt):
        """Only SR NPC event parameters; GT is never sent as perception."""
        b=self.boundary
        if not b.preparation.ready:return
        p=gt['sample']['progress_m']
        resume=b.prepared_route.binding.profile=='remote_pedestrian_resume20_v1'
        c=b.prepared_route.config;speed=gt['sample']['speed_mps'];distance=c['crossing_s_m']-p
        trigger=(c['trigger_distance_m'][0]<=distance<=c['trigger_distance_m'][1] and c['trigger_speed_mps'][0]<=speed<=c['trigger_speed_mps'][1] and c['trigger_ttc_s'][0]<=distance/max(speed,.01)<=c['trigger_ttc_s'][1]) if resume else p>=1.
        if self.parameter_writer and not self.npc_started and trigger:
            self.parameter_writer('projectF01Start',1);self.npc_started=True
        xy=self.boundary.geometry_latest['bodies']['walker']['position_m'][:2]
        if self.npc_started:
            if self.walker_last is not None:self.walker_distance+=math.dist(xy,self.walker_last)
            self.walker_last=xy
            ended=gt['f01_walker']['lateral_m']>=c['lateral_end_m']-.15 if resume else self.walker_distance>=6.
            if self.parameter_writer and not self.npc_stopped and ended:
                self.parameter_writer('projectF01End',1);self.npc_stopped=True

    def summary(self,clock=None):
        b=self.boundary
        return safe(dict(policy={**POLICY,'window_s':self.window_s},run_id=b.session_id,
            state='ENDING' if self.ending else 'BRAKED_OBSERVATION' if self.hold else 'NORMAL_CONTROL' if b.started else 'PREPARATION',
            clock=asdict(clock) if clock else None,
            remaining_sim_s=max(0.,self.window_s-(clock.timestamp_s-self.start.timestamp_s)) if clock and self.start else self.window_s,
            normal_requests=b.normal_requests,normal_readbacks=b.normal_confirmations,
            observation_ticks=self.observation_ticks,control_fault=self.control_fault,
            remote_cleanup=self.remote_cleanup,diagnostics=self.diagnostics,
            npc=dict(started=self.npc_started,stopped=self.npc_stopped,distance_m=self.walker_distance),
            confirmed_control=self.confirmed_control,last_application=b.last_application,
            completion_trigger=self.completion_trigger,
            violations=self.violation_counts,first_violations=self.first,last_violation=self.last,
            geometry=b.geometry_latest,preparation=b.preparation.summary(),publish_error=self.publish_error,
            f01=b.trial.summary(),formal_pass=False))

    def publish(self,clock,force=False):
        # Called by the sole SR owner between completed cycles, before PREPARE.
        if not force and self.last_publish is not None and clock.timestamp_s-self.last_publish<1.:return
        self.last_publish=clock.timestamp_s
        target=self.boundary.output.parent/'debug-status.json';pending=target.with_suffix('.pending')
        try:
            pending.write_text(json.dumps(self.summary(clock),allow_nan=False),encoding='utf-8')
            pending.replace(target)
        except OSError as exc:self.publish_error=str(exc)  # diagnostic file failure is not a control fault

    def complete(self,termination,brake_confirmed,error):
        if termination.result is not None:
            if error:termination.result.update(status='DEBUG_CLEANUP_OR_CONTROL_FAILED',error=error)
            return termination.result
        request=termination.request
        if not self.ending:
            self.hold=True
            if self.control_fault is None:self.control_fault=dict(request=request,brake_confirmed=brake_confirmed,error=error)
            return dict(status='DEBUG_CONTROL_SUSPENDED',request=request,brake_confirmed=brake_confirmed,error=error)
        status='DEBUG_COMPLETED_WITH_VIOLATIONS' if self.violation_counts or self.control_fault or not brake_confirmed or error else 'DEBUG_OBSERVATION_COMPLETED'
        termination.result=dict(**request,status=status,brake_confirmed=brake_confirmed,error=error,
            observation=self.summary(termination.last_clock),formal_pass=False)
        self.boundary.endpoint_terminal=termination.result
        self.publish(termination.last_clock,force=True)
        try:termination.record(dict(event='DEBUG_OBSERVATION_ENDED',**termination.result))
        finally:termination.stop_scenario()
        return termination.result
