"""P1C environment owner and readback evidence; RGB alone drives core colors."""
import json,math
from dataclasses import asdict
from ..scenario_signal_trial import (load,geometry,signal_plan,NATURAL_ENVIRONMENT,
    NATURAL_APPROACH_S,NATURAL_GREEN_WAIT_S,NATURAL_STOP_RESERVE_S,natural_controller_ids,natural_red_window,
    PRE_EGO_GATE,TOTAL_SIMULATION_S,natural_cycle_budget)
from .scenario_endpoint_runtime import EndpointActuation

def verify_map(world,api,prepared,root):
    import hashlib
    from .m3_urban_route import validate_urban_route
    doc=geometry(root,prepared);roadmap=world.get_map()
    if roadmap.name.split('/')[-1]!='Town02' or hashlib.sha256(roadmap.to_opendrive().encode()).hexdigest()!=doc['xodr_sha256']:
        raise ValueError('P1C_CURRENT_MAP_HASH')
    proof=validate_urban_route(roadmap,doc)
    monitor=prepared.stationary_actor
    wp=roadmap.get_waypoint_xodr(5,1,monitor['s'])
    if wp is None or wp.is_junction or math.dist((wp.transform.location.x,-wp.transform.location.y),
            (monitor['x_m'],monitor['y_m']))>.05:raise ValueError('P1C_MONITOR_MAP')
    actors=[a for a in world.get_actors().filter('traffic.traffic_light*') if str(a.get_opendrive_id())=='467']
    if len(actors)!=1:raise ValueError('P1C_SIGNAL_CURRENT_ID')
    a=actors[0]
    record=dict(xodr_id='467',actor_id=a.id,group_ids=[x.id for x in a.get_group_traffic_lights()],
        stop_waypoints=[dict(road=w.road_id,lane=w.lane_id,s=w.s,xyz=[w.transform.location.x,-w.transform.location.y,w.transform.location.z]) for w in a.get_stop_waypoints()],
        lamp_boxes=[[[v.x,-v.y,v.z] for v in box.get_world_vertices(api.Transform())] for box in a.get_light_boxes()])
    from pathlib import Path
    ref=json.loads((Path(root)/'config/m3_urban_signal_reference.json').read_bytes())['signals'][0]
    if record['stop_waypoints']!=ref['stop_waypoints'] or record['lamp_boxes']!=ref['lamp_boxes']:
        raise ValueError('P1C_CURRENT_STATIC_SIGNAL_MISMATCH')
    return dict(world_id=world.id,map=roadmap.name,route=proof,signal=record,role='STATIC_BINDING_NOT_COLOR')

class SignalEnvironment:
    """Group state owner; setters and cached-snapshot verification are separate.

    CARLA 0.9.16 TrafficLight.freeze calls FreezeAllTrafficLights. Group-only
    authority must never call it. Until group-local holding is available this
    owner accepts only an already frozen group, without changing frozen flags.
    No method advances or waits for the World.
    """
    def __init__(self,world,api,proof,record):
        self.world,self.api,self.proof,self.record=world,api,proof,record
        self.saved=[];self.closed=False;self.green=False;self.restore_result=None
        self.red_ready=False;self.pending=None;self.changed=False;self.sequence=0
        self.restore_requested=False;self.restore_errors=[]
        self.unavailable=None

    def _record(self,event,**row):
        self.sequence+=1
        self.record(dict(event=event,sequence=self.sequence,world_id=self.proof['world_id'],
            group_ids=self.proof['signal']['group_ids'],**row))

    def _snapshot(self):
        if self.unavailable:raise RuntimeError(self.unavailable)
        if self.world.id!=self.proof['world_id']:raise ValueError('P1C_ENV_WORLD_CHANGED')
        snap=self.world.get_snapshot()
        if snap.id!=self.proof['world_id']:raise ValueError('P1C_SNAPSHOT_WORLD_CHANGED')
        if not math.isfinite(snap.timestamp.elapsed_seconds):raise ValueError('P1C_SNAPSHOT_TIME_INVALID')
        return snap

    def _sample(self):
        """Bracket cached getters with snapshots; never label mixed frames fresh."""
        if self.unavailable:raise RuntimeError(self.unavailable)
        values=[];actors=[];states={}
        ids=self.proof['signal']['group_ids']
        if not ids or len(set(ids))!=len(ids) or self.proof['signal']['actor_id'] not in ids:
            raise ValueError('P1C_SIGNAL_GROUP')
        for actor_id in ids:
            a=self.world.get_actor(actor_id)
            if a is None or a.id!=actor_id or a.type_id!='traffic.traffic_light':
                raise ValueError('P1C_SIGNAL_ACTOR:'+str(actor_id))
            if sorted(x.id for x in a.get_group_traffic_lights())!=sorted(ids):
                raise ValueError('P1C_SIGNAL_GROUP:'+str(actor_id))
            actors.append(a)
        snap=self._snapshot()
        for a in actors:
            if snap.find(a.id) is None:raise ValueError('P1C_SIGNAL_ACTOR:'+str(a.id))
            states[a.id]=a.get_state()
            value=dict(id=a.id,state=str(states[a.id]),frozen=a.is_frozen(),
                red=a.get_red_time(),yellow=a.get_yellow_time(),green=a.get_green_time())
            values.append(value)
        after=self._snapshot()
        sample=dict(snapshot_frame=snap.frame,simulation_timestamp=snap.timestamp.elapsed_seconds,
            end_frame=after.frame,coherent=snap.frame==after.frame,values=values)
        self._record('SIGNAL_ENV_OBSERVATION',**sample)
        if not sample['coherent']:raise ValueError('P1C_MIXED_SNAPSHOT')
        if any(type(v['frozen']) is not bool or any(not math.isfinite(v[k]) or v[k]<0
                for k in ('red','yellow','green')) for v in values):raise ValueError('P1C_SIGNAL_VALUE_INVALID')
        self._observed_states=states
        return sample

    def _set(self,actor,field,value,*,restore=False):
        if self.unavailable:raise RuntimeError(self.unavailable)
        prefix='SIGNAL_ENV_RESTORE_SET' if restore else 'SIGNAL_ENV_SET'
        detail=dict(actor_id=actor.id,field=field,expected=str(value) if field=='state' else value)
        self._record(prefix+'_REQUEST',**detail)
        try:
            getattr(actor,'set_state' if field=='state' else 'set_'+field+'_time')(value)
        except Exception as exc:
            text=type(exc).__name__+':'+str(exc)
            if isinstance(exc,(TimeoutError,ConnectionError)) or any(s in text.lower() for s in ('time-out','timed out','connection refused')):
                self.unavailable='SIGNAL_NATIVE_CALL_NOT_VERIFIED:'+text
            self._record(prefix+'_ERROR',error=text,native_progress_unknown=bool(self.unavailable),**detail)
            raise
        self._record(prefix+'_RETURNED',**detail)

    def _request(self,kind,expected):
        # Use the frame after the setter returns, conservatively requiring a
        # later snapshot. A successful RPC return alone is never readback PASS.
        snap=self._snapshot()
        self.pending=dict(kind=kind,frame=snap.frame,expected=expected)
        self._record('SIGNAL_ENV_'+kind+'_REQUEST_RETURNED',snapshot_frame=snap.frame,
            simulation_timestamp=snap.timestamp.elapsed_seconds,expected=expected)

    def _confirm(self,kind):
        if not self.pending or self.pending['kind']!=kind:raise ValueError('P1C_SIGNAL_PENDING_OWNER')
        sample=self._sample();pending=self.pending
        fresh=sample['snapshot_frame']>pending['frame']
        mismatches=[]
        for expected,observed in zip(pending['expected'],sample['values']):
            for field in ('id','state','frozen','red','yellow','green'):
                if expected[field]!=observed[field]:
                    mismatches.append(dict(actor_id=expected['id'],field=field,
                        expected=expected[field],observed=observed[field]))
        self._record('SIGNAL_ENV_'+kind+'_READBACK',request_frame=pending['frame'],
            fresh=fresh,mismatches=mismatches,**sample)
        if not fresh:return False  # stale values are neither application success nor mismatch proof
        if mismatches:raise ValueError('P1C_'+kind+'_APPLY_READBACK')
        self.pending=None
        return True

    def arm(self):
        if self.saved:raise ValueError('P1C_ENV_ALREADY_ARMED')
        sample=self._sample()
        self.saved=sample['values'];self.initial_states=dict(self._observed_states)
        self._record('SIGNAL_ENV_BEFORE',**sample)
        if any(not v['frozen'] for v in self.saved):
            self._record('SIGNAL_ENV_SCOPE_BLOCKED',reason='CARLA_0916_FREEZE_IS_GLOBAL',mutation_count=0)
            raise ValueError('P1C_GROUP_FREEZE_NOT_SUPPORTED')
        for v in self.saved:
            self.changed=True  # includes an uncertain setter return; cleanup cannot claim no mutation
            self._set(self.world.get_actor(v['id']),'state',self.api.TrafficLightState.Red)
        self._request('RED',[dict(v,state=str(self.api.TrafficLightState.Red)) for v in self.saved])

    def confirm_red(self):
        self.red_ready=self._confirm('RED')
        self.require_red_ready()

    def require_red_ready(self):
        if self.closed or not self.red_ready:raise ValueError('P1C_RED_NOT_VERIFIED')

    def release(self,clock):
        self.require_red_ready();self._snapshot()
        if self.green or self.pending:raise ValueError('P1C_SIGNAL_RELEASE_OWNER')
        a=self.world.get_actor(self.proof['signal']['actor_id'])
        self._set(a,'state',self.api.TrafficLightState.Green)
        self._request('GREEN',[dict(v,state=str(self.api.TrafficLightState.Green if v['id']==a.id
            else self.api.TrafficLightState.Red)) for v in self.saved])

    def confirm_green(self,clock):
        if self.pending and self.pending['kind']=='GREEN':
            self.green=self._confirm('GREEN')
            if not self.green:raise ValueError('P1C_GREEN_NOT_VERIFIED')
            self._record('SIGNAL_ENV_GREEN_CONFIRMED',clock=asdict(clock),color_input='RGB_STILL_REQUIRED')

    def close(self):
        if self.closed:return self.restore_result
        self.closed=True;self.pending=None
        self.restore_result=dict(status='RESTORE_NOT_VERIFIED',errors=self.restore_errors,restored_ids=[])
        if not self.changed:
            self.restore_result.update(status='NOT_REQUIRED',reason='NO_MUTATION_BY_THIS_OWNER')
            self._record('SIGNAL_ENV_RESTORE',**self.restore_result)
            return self.restore_result
        try:
            self._sample()  # validate World/actors/group before any restore writes
            for v in self.saved:
                a=self.world.get_actor(v['id'])
                for field in ('red','yellow','green','state'):
                    value=self.initial_states[v['id']] if field=='state' else v[field]
                    self._set(a,field,value,restore=True)
                # frozen was never written; verify it, do not call global freeze.
            self._request('RESTORE',self.saved);self.restore_requested=True
        except Exception as exc:
            self.restore_errors.append(type(exc).__name__+':'+str(exc))
            self._record('SIGNAL_ENV_RESTORE',**self.restore_result)
        return self.restore_result

    def confirm_restore(self):
        if not self.closed:raise ValueError('P1C_RESTORE_NOT_REQUESTED')
        if self.restore_requested:
            self.restore_requested=False  # one final readback, never a retry loop
            try:
                if not self._confirm('RESTORE'):raise ValueError('RESTORE_SNAPSHOT_NOT_ADVANCED')
                self.restore_result.update(status='PASS',restored_ids=[v['id'] for v in self.saved])
            except Exception as exc:
                self.restore_errors.append(type(exc).__name__+':'+str(exc))
            self._record('SIGNAL_ENV_RESTORED',**self.restore_result)
        return self.restore_result

class SignalTrialActuation(EndpointActuation):
    def __init__(self,*args,signal_environment=None,**kwargs):
        self.signal_environment=signal_environment;self.signal_rows=[];self.red_start=None
        self.red_stopped=False;self.green_frames=set();self.signal_restarted=False;self.signal_pending=None
        self.sensor_flow_brake_confirmed=False
        super().__init__(*args,**kwargs)
        from ..scenario_signal_trial import supervision
        self.signal_supervision_plan=supervision(self.phase_contract.guard.phase_live_authority.root,self.prepared_route,self.signal_plan)

    def _body_geometry(self,plan,actor,state,road_map,clock,role):
        from .scenario_turn_geometry import body_geometry
        seen=getattr(self,'_body_geometry_recorded',set())
        def record(row):
            if row['status']!='PASS' or actor.id not in seen:
                self._record(row);seen.add(actor.id)
        self._body_geometry_recorded=seen
        return body_geometry(plan,actor,state,road_map,self.api,
            context=dict(actor_id=actor.id,actor_role=role,clock=asdict(clock)),record=record)

    def step(self,proposal,estimate,selection,clock,detail,**kwargs):
        self.signal_environment.require_red_ready()
        if kwargs.get('ready',False) and not self.sensor_flow_brake_confirmed:
            if proposal is None or proposal.throttle!=0. or proposal.brake!=1.:
                raise ValueError('P1C_FIRST_REMOTE_BRAKE_REQUIRED')
        if isinstance(self.signal_environment,NaturalSignalEnvironment) and kwargs.get('ready',False):
            self.signal_environment.before_normal(clock,self.signal_input,self.red_stopped)
        if self.signal_environment.pending:
            # release() was requested during this frame's previous-command
            # confirmation. Keep braking for the existing next SR tick; never
            # permit positive actuation while GREEN readback is still pending.
            if (self.signal_environment.pending['kind']!='GREEN' or proposal is None
                    or proposal.throttle!=0 or proposal.brake<=0):
                raise ValueError('P1C_SIGNAL_APPLY_NOT_VERIFIED')
        result=super().step(proposal,estimate,selection,clock,detail,**kwargs)
        if result['normal_sensor_control']:
            sample=self.signal_input.measurement;proof=detail['route_signal']
            self.signal_pending=dict(clock=asdict(clock),request_id=self.phase_contract.request_id,
                effective=proof['effective'],green_count=proof['green_count'],retired=proof['retired'],
                measurement_frame=sample.origin.stamp.frame if sample else None,measurement=asdict(sample) if sample else None,
                target=detail['target'],command=asdict(proposal),gt_speed=self.endpoint_truth.speed_mps,
                sensor_speed=estimate.ego.speed_mps,front_s=self.signal_plan.front(self.endpoint_truth).s)
        return result

    def confirm_previous(self,clock):
        pending=self.signal_pending;confirmed=super().confirm_previous(clock)
        # This callback runs on the next existing SR frame, before a new command.
        # Environment GREEN is only a readiness check; core still requires RGB GREEN2.
        self.signal_environment.confirm_green(clock)
        if confirmed and pending is not None and confirmed['reason'].startswith('NORMAL_SENSOR_'):
            self.signal_pending=None;g=self.signal_plan.geometry[0];x=pending
            x.update(readback=confirmed,phase_complete=self.phase_contract.stage=='COMPLETE')
            if not x['phase_complete'] or not confirmed['matched']:raise ValueError('P1C_UNCONFIRMED_READBACK')
            if not getattr(self,'sensor_flow_brake_confirmed',False):
                if x['command']['throttle']!=0. or x['command']['brake']!=1.:
                    raise ValueError('P1C_FIRST_REMOTE_BRAKE_REQUIRED')
                self.sensor_flow_brake_confirmed=True
                self._record(dict(event='P1C_SENSOR_REMOTE_BRAKE_CONFIRMED',
                    request_clock=x['clock'],readback=confirmed,phase_complete=True))
            state=x['effective']['state'];state=getattr(state,'value',state)
            if not self.red_stopped:
                stop=(state=='red' and x['front_s']<g.stop_s and max(x['gt_speed'],x['sensor_speed'])<=.2
                    and x['target']['speed_mps']<=.2 and x['command']['throttle']==0 and x['command']['brake']>0)
                self.red_start=(x['clock']['timestamp_s'] if self.red_start is None else self.red_start) if stop else None
                if self.red_start is not None and x['clock']['timestamp_s']-self.red_start>=1.-1e-7:
                    self.red_stopped=True;self.signal_environment.release(clock)
            elif state=='green' and x['green_count']>=2 and x['measurement_frame'] is not None:
                self.green_frames.add(x['measurement_frame'])
                if x['command']['throttle']>0 and min(x['gt_speed'],x['sensor_speed'])>.2:self.signal_restarted=True
            self.signal_rows.append(x);self._record(dict(event='P1C_SIGNAL_READBACK',**x))
        return confirmed

    def normal_stop_candidate(self):
        return bool(self.red_stopped and self.signal_restarted and self.green_frames and super().normal_stop_candidate())


class NaturalSignalEnvironment(SignalEnvironment):
    """Opt-in read-only test scheduler; never supplies signal color to the core.

    Natural phase admission is evaluated at setup and again before the first
    normal actuation. No waiting loop or World advancement belongs to this owner.
    """
    def __init__(self,world,api,proof,record,prepared):
        super().__init__(world,api,proof,record)
        if prepared.binding.profile!='remote_route_signal_live10_v1' or prepared.config['signal_environment']!=NATURAL_ENVIRONMENT:
            raise ValueError('P1C_NATURAL_OPT_IN_REQUIRED')
        self.prepared=prepared;self.actors=[];self.start=None;self.red_hold_confirmed=False
        self.initial_sample=None;self.last_sample=None;self.window=None
        self.phase_previous=None;self.acquired_sample=None;self.environment_changed=False

    def _set(self,*args,**kwargs):
        raise RuntimeError('P1C_NATURAL_MUTATION_FORBIDDEN')

    def _natural_sample(self):
        snap=self._snapshot();values=[]
        for a in self.actors:
            if snap.find(a.id) is None:raise ValueError('P1C_SIGNAL_ACTOR:'+str(a.id))
            values.append(dict(id=a.id,state=str(a.get_state()),frozen=a.is_frozen(),
                red=a.get_red_time(),yellow=a.get_yellow_time(),green=a.get_green_time(),elapsed=a.get_elapsed_time()))
        after=self._snapshot()
        sample=dict(snapshot_frame=snap.frame,simulation_timestamp=snap.timestamp.elapsed_seconds,
            end_frame=after.frame,values=values)
        self._record('SIGNAL_NATURAL_OBSERVATION',**sample)
        if snap.frame!=after.frame:raise ValueError('P1C_MIXED_SNAPSHOT')
        if self.last_sample and (snap.frame<self.last_sample['snapshot_frame']
                or snap.timestamp.elapsed_seconds<self.last_sample['simulation_timestamp']):
            raise ValueError('P1C_NATURAL_TIME_REVERSED')
        if self.saved:
            for old,new in zip(self.saved,values):
                if any(new[k]!=old[k] for k in ('id','frozen','red','yellow','green')):
                    self.environment_changed=True
                    raise ValueError('P1C_NATURAL_ENVIRONMENT_CHANGED')
        if any(v['state'] not in ('Red','Yellow','Green') or not math.isfinite(v['elapsed']) or v['elapsed']<0 for v in values):
            raise ValueError('P1C_NATURAL_PHASE_NOT_VERIFIED')
        self.last_sample=sample
        if self.phase_previous is not None and sample['simulation_timestamp']-self.initial_sample['simulation_timestamp']>TOTAL_SIMULATION_S:
            raise ValueError('P1C_TOTAL_SIMULATION_LIMIT')
        return sample

    def _at_clock(self,clock):
        sample=self._natural_sample()
        if sample['snapshot_frame']!=clock.frame or abs(sample['simulation_timestamp']-clock.timestamp_s)>1e-6:
            raise ValueError('P1C_NATURAL_CLOCK_MISMATCH')
        return sample,next(v for v in sample['values'] if v['id']==self.proof['signal']['actor_id'])

    def _initialize_natural(self):
        if self.initial_sample is not None:raise ValueError('P1C_ENV_ALREADY_ARMED')
        # Reuse prior identity/group/coherent snapshot validation before caching
        # handles. Subsequent per-frame reads are cached getters, not group RPCs.
        super()._sample()
        self.actors=[self.world.get_actor(i) for i in self.proof['signal']['group_ids']]
        self.actor_signal_ids={a.id:a.get_opendrive_id() for a in self.actors}
        self.controller_ids=natural_controller_ids(self.world.get_map().to_opendrive(),list(self.actor_signal_ids.values()))
        sample=self._natural_sample();self.initial_sample=sample;self.saved=sample['values']
        return sample

    def _select_red(self,sample):
        self.window=natural_red_window(sample['values'],self.proof['signal']['actor_id'])
        self.acquired_sample=sample
        t=sample['simulation_timestamp']
        self.earliest_green=t+self.window['red_remaining_lower_s']
        self.latest_green=t+self.window['green_wait_upper_s']
        self._record('SIGNAL_NATURAL_ARMED',mode=NATURAL_ENVIRONMENT,controller_ids=self.controller_ids,
            mutation_count=0,window=self.window,**sample)

    def arm(self):
        self._select_red(self._initialize_natural())

    def begin_phase_acquisition(self):
        if self.prepared.config.get('pre_ego_signal_gate')!=PRE_EGO_GATE:
            raise ValueError('P1C_PRE_EGO_OPT_IN_REQUIRED')
        sample=self._initialize_natural()
        self.phase_budget=natural_cycle_budget(sample['values'])
        self.phase_successors={};self.phase_order=[]
        self._validate_phase_sample(sample)
        self._record('PRE_EGO_NATURAL_PHASE_BEGIN',budget=self.phase_budget,
            controller_ids=self.controller_ids,normal_window_s=60.,normal_requests=1201,
            total_simulation_s=TOTAL_SIMULATION_S,mutation_count=0)
        return self._phase_candidate(sample)

    def _validate_phase_sample(self,sample):
        settings=self.world.get_settings()
        if settings.synchronous_mode is not True or settings.fixed_delta_seconds!=.05:
            raise ValueError('P1C_PRE_EGO_SYNC_SETTINGS')
        # The map/controller binding is fixed by the verified same World. Check
        # group membership and lamp identity every frame; do not infer pole order.
        for a in self.actors:
            if (a.get_opendrive_id()!=self.actor_signal_ids[a.id] or
                    sorted(x.id for x in a.get_group_traffic_lights())!=sorted(self.actor_signal_ids)):
                self.environment_changed=True
                raise ValueError('P1C_PRE_EGO_GROUP_CHANGED')
        values=sample['values'];natural_cycle_budget(values)
        active=[v for v in values if v['state']!='Red' or v['elapsed']>0.]
        previous=self.phase_previous
        if not active and previous is not None:
            old=next(v for v in previous['values'] if v['id']==self.phase_active_id)
            if old['state']=='Yellow':active=[v for v in values if v['id']==old['id']]
        if len(active)!=1:raise ValueError('P1C_PRE_EGO_ACTIVE_CONTROLLER_UNKNOWN')
        current=active[0]
        if current['elapsed']>current[current['state'].lower()]+.0001:
            raise ValueError('P1C_PRE_EGO_PHASE_ELAPSED')
        if previous is not None:
            delta=sample['simulation_timestamp']-previous['simulation_timestamp']
            if sample['snapshot_frame']!=previous['snapshot_frame']+1 or abs(delta-.05)>1e-6:
                raise ValueError('P1C_PRE_EGO_FRESH_FRAME_REQUIRED')
            old=next(v for v in previous['values'] if v['id']==self.phase_active_id)
            same=old['id']==current['id'] and old['state']==current['state']
            if same:
                if abs(current['elapsed']-old['elapsed']-delta)>.0001:
                    raise ValueError('P1C_PRE_EGO_PHASE_NOT_ADVANCING')
            else:
                if old['elapsed']+delta<old[old['state'].lower()]-.0001 or abs(current['elapsed'])>.0001:
                    self.environment_changed=True
                    raise ValueError('P1C_PRE_EGO_UNEXPECTED_TRANSITION')
                if old['id']==current['id']:
                    if {'Green':'Yellow','Yellow':'Red'}.get(old['state'])!=current['state']:
                        self.environment_changed=True
                        raise ValueError('P1C_PRE_EGO_STAGE_ORDER')
                else:
                    if old['state']!='Red' or current['state']!='Green':
                        self.environment_changed=True
                        raise ValueError('P1C_PRE_EGO_CONTROLLER_ORDER')
                    prior=self.phase_successors.setdefault(old['id'],current['id'])
                    if prior!=current['id'] or len(set(self.phase_successors.values()))!=len(self.phase_successors):
                        self.environment_changed=True
                        raise ValueError('P1C_PRE_EGO_CONTROLLER_ORDER')
                    self.phase_order.append(current['id'])
        elapsed=sample['simulation_timestamp']-self.initial_sample['simulation_timestamp']
        if elapsed>self.phase_budget['max_simulation_s']+1e-6:raise ValueError('P1C_PRE_EGO_PHASE_TIMEOUT')
        self.phase_previous=sample;self.phase_active_id=current['id']
        self._record('PRE_EGO_PHASE_FRAME',active_actor=current['id'],controller_order_observed=self.phase_order,
                     elapsed_s=elapsed,**sample)

    def _phase_candidate(self,sample):
        target=next(v for v in sample['values'] if v['id']==self.proof['signal']['actor_id'])
        # Leave the following SR frame inside the same RED stage.
        if target['state']=='Red' and 0.<target['elapsed']<target['red']-.05:
            self._select_red(sample);return True
        return False

    def phase_advanced(self,returned_frame):
        sample=self._natural_sample()
        if sample['snapshot_frame']!=returned_frame:raise ValueError('P1C_PRE_EGO_TICK_RETURN_FRAME')
        self._validate_phase_sample(sample)
        return self._phase_candidate(sample)

    def confirm_red(self):
        if self.acquired_sample is None:raise ValueError('P1C_RED_NOT_VERIFIED')
        sample=self._natural_sample();target=self.proof['signal']['actor_id']
        if self.phase_previous is not None:self._validate_phase_sample(sample)
        initial=next(v for v in self.acquired_sample['values'] if v['id']==target)
        observed=next(v for v in sample['values'] if v['id']==target)
        delta=sample['simulation_timestamp']-self.acquired_sample['simulation_timestamp']
        # The sole SR setup tick must also prove that this RED stage advances.
        if (sample['snapshot_frame']<=self.acquired_sample['snapshot_frame'] or delta<=0
                or observed['state']!='Red' or abs(observed['elapsed']-initial['elapsed']-delta)>1e-4
                or observed['elapsed']>=observed['red']):raise ValueError('P1C_RED_NOT_VERIFIED')
        natural_red_window(sample['values'],target)
        self.red_ready=True
        self._record('SIGNAL_NATURAL_RED_CONFIRMED',color_input='NOT_SENT_TO_CONTROLLER',**sample)

    def before_normal(self,clock,signal_input,red_stopped):
        self.require_red_ready()
        sample,target=self._at_clock(clock)
        if self.start is None:
            from ..scenario_signal import validate_input
            from ..types import Signal
            validate_input(signal_input,clock)
            m=signal_input.measurement
            if (m is None or m.identity!='467' or not m.coverage_valid or m.observation.state is not Signal.RED
                    or target['state']!='Red' or clock.timestamp_s+NATURAL_APPROACH_S+NATURAL_STOP_RESERVE_S>self.earliest_green
                    or self.latest_green-clock.timestamp_s>NATURAL_GREEN_WAIT_S):
                raise ValueError('P1C_NATURAL_START_NOT_VERIFIED')
            distance=m.observation.stop_line_distance_m
            minimum_arrival=max(0.,distance)/self.prepared.config['requested_speed_mps']
            if distance<=0 or minimum_arrival+self.prepared.config['red_stop_hold_s']>NATURAL_APPROACH_S:
                raise ValueError('P1C_NATURAL_APPROACH_BUDGET_INSUFFICIENT')
            self.start=clock.timestamp_s
            self._record('SIGNAL_NATURAL_NORMAL_ADMITTED',clock=asdict(clock),
                rgb_frame=m.origin.stamp.frame,red_until_at_least=self.earliest_green,
                sensor_front_to_stop_m=distance,kinematic_minimum_arrival_s=minimum_arrival,
                arrival_time_actual='NOT_YET_MEASURED; bounded deadline is not a prediction',
                approach_deadline=self.start+NATURAL_APPROACH_S,green_deadline=self.start+NATURAL_GREEN_WAIT_S)
        if not red_stopped and (target['state']!='Red' or clock.timestamp_s>self.start+NATURAL_APPROACH_S):
            raise ValueError('P1C_NATURAL_RED_STOP_WINDOW_EXPIRED')
        if not self.green and clock.timestamp_s>self.start+NATURAL_GREEN_WAIT_S:
            raise ValueError('P1C_NATURAL_GREEN_WAIT_EXPIRED')

    def release(self,clock):
        self.require_red_ready()
        if self.start is None or self.red_hold_confirmed or clock.timestamp_s>self.start+NATURAL_APPROACH_S:
            raise ValueError('P1C_NATURAL_RED_STOP_WINDOW_EXPIRED')
        self.red_hold_confirmed=True
        self._record('SIGNAL_NATURAL_RED_STOP_CONFIRMED',clock=asdict(clock),mutation_count=0,
            next='NATURAL_GREEN_OBSERVATION_NOT_SET_STATE')

    def confirm_green(self,clock):
        if not self.red_hold_confirmed or self.green:return
        _,target=self._at_clock(clock)
        if clock.timestamp_s>self.start+NATURAL_GREEN_WAIT_S:raise ValueError('P1C_NATURAL_GREEN_WAIT_EXPIRED')
        if target['state']=='Green':
            if clock.timestamp_s<self.earliest_green:raise ValueError('P1C_NATURAL_EARLY_GREEN')
            self.green=True
            self._record('SIGNAL_NATURAL_GREEN_OBSERVED',clock=asdict(clock),color_input='RGB_GREEN2_STILL_REQUIRED')

    def close(self):
        if self.closed:return self.restore_result
        self.closed=True
        self.restore_result=dict(status='NOT_NEEDED',mode=NATURAL_ENVIRONMENT,mutation_count=0,
            changed=False,errors=[],restored_ids=[],reason='READ_ONLY_NATURAL_CYCLE_NO_REWIND',
            initial=self.initial_sample,last_observed=self.last_sample)
        if self.changed or self.environment_changed:
            self.restore_result.update(status='NOT_VERIFIED',changed=True,errors=['OBSERVED_ENVIRONMENT_CHANGE_NOT_RESTORED'])
        self._record('SIGNAL_ENV_RESTORED',**self.restore_result)
        return self.restore_result

    def confirm_restore(self):
        if not self.closed:raise ValueError('P1C_RESTORE_NOT_REQUESTED')
        return self.restore_result
