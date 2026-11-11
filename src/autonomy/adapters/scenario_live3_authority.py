"""Live CARLA authority, separate from every TestWorld/DDS test capability.

No launch or ROS import. File claims are exclusive and process ownership is
checked by the entry/child. This is execution discipline, not an OS security sandbox.
"""
from dataclasses import dataclass
import hashlib,json,math,re,time
from pathlib import Path

PROFILE='phase_brake_only_live3_v1'
FUNCTIONAL_PROFILE='phase_brake_only_live3_functional_v1'
FUNCTIONAL_V2_PROFILE='phase_brake_only_live3_functional_v2'
REMOTE_FOLLOW_PROFILE='remote_follow_limited_v1'
REMOTE_FOLLOW_SCOPE='REMOTE_FOLLOW_LIMITED'
from ..scenario_conflict import PROFILE as CONFLICT_PROFILE, SCOPE as CONFLICT_SCOPE
FUNCTIONAL_PROFILES=(FUNCTIONAL_PROFILE,FUNCTIONAL_V2_PROFILE)
from ..scenario_continuity import PROFILE as MOVING_PROFILE,SCOPE as MOVING_SCOPE
from ..scenario_intersection import PROFILE as INTERSECTION_PROFILE,SCOPE as INTERSECTION_SCOPE
from ..scenario_approach import PROFILE as APPROACH_PROFILE,SCOPE as APPROACH_SCOPE,REQUESTED_KMH
from ..scenario_local_restart import PROFILE as RESTART_PROFILE,SCOPE as RESTART_SCOPE
from ..scenario_driving import PROFILE as DRIVING_PROFILE,SCOPE as DRIVING_SCOPE
from ..scenario_endpoint import PROFILE as ENDPOINT_PROFILE,PROFILE_20 as ENDPOINT_PROFILE_20,PROFILES as ENDPOINT_PROFILES,SCOPE as ENDPOINT_SCOPE,LIVE_CYCLES
from ..scenario_moving_lead import PROFILE as LEAD_PROFILE,SCOPE as LEAD_SCOPE,LIVE_CYCLES as LEAD_CYCLES
STARTUP_PROFILES=(*FUNCTIONAL_PROFILES,REMOTE_FOLLOW_PROFILE,CONFLICT_PROFILE,MOVING_PROFILE,INTERSECTION_PROFILE,APPROACH_PROFILE,RESTART_PROFILE,DRIVING_PROFILE,*ENDPOINT_PROFILES,LEAD_PROFILE)
LIVE_PROFILES=(PROFILE,*STARTUP_PROFILES)
LIFETIME={'runtime_wall_s':600,'cleanup_reserve_s':20,'core_close_s':5,'startup_s':8}
SCOPE={'scope':'PHASE_BRAKE_ONLY','phase_brake_profile':PROFILE,'initial_map_profile':'M4Town02',
    'max_server_starts':1,'max_driving_attempts':0,'max_positive_throttle_applications':0,
    'normal_driving_authorized':False,'saved_rgb_warmup_iterations':0,'same_world_required':True,
    'weather_gate_required':True,'max_map_loads':0,'max_map_reloads':0,'max_automatic_retries':0,
    'tick_owner':'SCENARIO_RUNNER','normal_cycles':3,'ros_participants':2}
CRITERIA={'approved':True,'initial_gap_min_m':9.5,'initial_gap_max_m':10.5,
    'approach_m':1.,'minimum_safe_gap_m':2.,'final_gap_min_m':2.5,'final_gap_max_m':4.5}
_SEAL=object()

def scope_for(profile,integration=None):
    scope={**SCOPE,'phase_brake_profile':profile}
    if profile==REMOTE_FOLLOW_PROFILE:
        # 18 s / .05 s, including the first admitted frame. No retry or fallback.
        scope.update(scope=REMOTE_FOLLOW_SCOPE,max_driving_attempts=1,
            max_positive_throttle_applications=361,normal_driving_authorized=True,normal_cycles=361)
    if profile==CONFLICT_PROFILE:scope.update(scope=CONFLICT_SCOPE,normal_cycles=20)
    if profile==MOVING_PROFILE:scope.update(scope=MOVING_SCOPE,normal_cycles=40)
    if profile==INTERSECTION_PROFILE:scope.update(scope=INTERSECTION_SCOPE,normal_cycles=600)
    if profile==APPROACH_PROFILE:scope.update(scope=APPROACH_SCOPE,normal_cycles=600,max_driving_attempts=1,
        max_positive_throttle_applications=600,normal_driving_authorized=True)
    if profile==RESTART_PROFILE:scope.update(scope=RESTART_SCOPE,normal_cycles=1600,max_driving_attempts=1,
        max_positive_throttle_applications=1600,normal_driving_authorized=True)
    if profile==DRIVING_PROFILE:scope.update(scope=DRIVING_SCOPE,normal_cycles=1600,max_driving_attempts=1,
        max_positive_throttle_applications=1600,normal_driving_authorized=True)
    if profile in ENDPOINT_PROFILES:scope.update(scope=ENDPOINT_SCOPE,normal_cycles=LIVE_CYCLES,max_driving_attempts=1,
        max_positive_throttle_applications=LIVE_CYCLES,normal_driving_authorized=True)
    if profile==LEAD_PROFILE:scope.update(scope=LEAD_SCOPE,normal_cycles=LEAD_CYCLES,max_driving_attempts=1,
        max_positive_throttle_applications=LEAD_CYCLES,normal_driving_authorized=True)
    if profile=='remote_route_signal_live10_v1':
        from ..scenario_signal_trial import PRE_EGO_GATE,PRE_EGO_TICKS,PRE_EGO_S,TOTAL_SIMULATION_S
        scope.update(pre_ego_signal_gate=PRE_EGO_GATE,pre_ego_max_ticks=PRE_EGO_TICKS,
                     pre_ego_simulation_s=PRE_EGO_S,total_simulation_s=TOTAL_SIMULATION_S)
    if profile=='remote_pedestrian_stop_live5_v1':scope['speed_limit_kmh']=5
    if profile=='remote_pedestrian_resume20_v1':
        scope.update(traffic_vehicles=1,traffic_walkers=1,monitor_required=False,pedestrian_restart='SENSOR_CONFIRMED',
            spectator_policy='EGO_FOLLOW_5HZ',speed_caution_kmh=25,depth_sensor_required=True)
    if integration is not None:
        from ..scenario_integrated import approval_selected
        approval_selected(dict(integration=integration,phase_brake_profile=profile))
        scope.update(integration=integration,normal_cycles=3601,max_positive_throttle_applications=3601,traffic_vehicles=2)
    return scope

def criteria_for(profile):
    # Endpoint success does not use gap. Retained real stationary actor is a safety veto only.
    if profile=='remote_pedestrian_resume20_v1':return dict(approved=True,approach_m=1.,minimum_safe_gap_m=2.,initial_gap_min_m=None,initial_gap_max_m=None,final_gap_min_m=None,final_gap_max_m=None)
    return {**CRITERIA,'initial_gap_min_m':2.,'initial_gap_max_m':1000.} if profile in ENDPOINT_PROFILES else dict(CRITERIA)

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def read(path):return json.loads(Path(path).read_text(encoding='utf-8-sig'))
def write_new(path,value):
    # Publish only complete JSON, and never replace a prior single-use claim.
    import os
    path=Path(path);pending=path.with_name(path.name+'.pending')
    if path.exists():raise FileExistsError(path)
    # Persistent exclusive claim also prevents a second writer after rename.
    # No hardlink privilege or filesystem hardlink support is required.
    with path.with_name(path.name+'.write-once').open('xb'):pass
    with pending.open('x',encoding='utf8') as f:
        json.dump(value,f,indent=2,allow_nan=False);f.flush();os.fsync(f.fileno())
    if path.exists():raise FileExistsError(path)
    os.replace(pending,path)  # same directory; only the exclusive claimant publishes

def source_paths(root):
    root=Path(root)
    return sorted({p.relative_to(root).as_posix() for pattern in
        ('src/autonomy/**/*.py','scripts/*.py','scripts/*.ps1','scripts/*.bash','config/**/*.json','config/**/*.xosc')
        for p in root.glob(pattern) if p.is_file()})

def verify_sources(root,manifest):
    if type(manifest) is not dict or set(manifest)!=set(source_paths(root)):
        raise ValueError('LIVE3_SOURCE_SET_MISMATCH')
    for name,digest in manifest.items():
        if sha(Path(root)/name)!=digest:raise ValueError('LIVE3_SOURCE_CHANGED:'+name)

def validate(approval,root=None):
    mode=approval.get('normal_cycle_deadline_mode','strict')
    if mode not in ('strict','diagnostic_only'):raise ValueError('F01_DEBUG_CYCLE_MODE_SCOPE')
    if mode=='diagnostic_only':
        from .scenario_observation import selected
        if approval.get('phase_brake_profile')!='remote_pedestrian_resume20_v1' or not selected(approval):
            raise ValueError('F01_DEBUG_CYCLE_MODE_SCOPE')
    from .scenario_observation import selected
    selected(approval)
    if approval.get('phase_brake_profile') not in LIVE_PROFILES:raise ValueError('LIVE3_EXACT_SCOPE_REQUIRED')
    scope=scope_for(approval['phase_brake_profile'],approval.get('integration'))
    if any(type(approval.get(k)) is not type(v) or approval.get(k)!=v for k,v in scope.items()):
        raise ValueError('LIVE3_EXACT_SCOPE_REQUIRED')
    token=approval.get('approval_id','').removeprefix('m4-live3-')
    if (not re.fullmatch('[0-9a-f]{32}',token) or approval.get('approval_id')!='m4-live3-'+token or
            approval.get('run_id')!='m4sr-live3-'+token or approval.get('session_id')!=approval.get('run_id')):
        raise ValueError('LIVE3_FRESH_RUN_SESSION_REQUIRED')
    if (approval.get('execution_authorized') is not True or
            not re.fullmatch('[0-9a-f]{64}',approval.get('instruction_sha256','')) or
            approval.get('live3_lifetime')!=LIFETIME or approval.get('requested_speed_kmh')!=(4 if approval['phase_brake_profile']=='remote_pedestrian_stop_live5_v1' else 20 if approval['phase_brake_profile'] in (DRIVING_PROFILE,ENDPOINT_PROFILE_20,'remote_pedestrian_resume20_v1') else REQUESTED_KMH if approval['phase_brake_profile'] in (APPROACH_PROFILE,RESTART_PROFILE) else 10) or
            approval.get('criteria')!=criteria_for(approval['phase_brake_profile'])):
        raise ValueError('LIVE3_EXPLICIT_AUTHORITY_OR_LIFETIME_REQUIRED')
    if root is not None:verify_sources(root,approval.get('source_manifest'))
    return approval


@dataclass(frozen=True)
class Lease:
    """Receiver anchor precedes owner's remaining-budget measurement.

    anchor + remaining <= actual owner expiry, independent of clock offsets;
    both outbound and return transit reduce usable local time. Never renew.
    """
    normal_until:float
    cleanup_until:float
    clock:object

    @classmethod
    def accept(cls,anchor,response,nonce,run_id,approval_sha,clock):
        if (response.get('nonce')!=nonce or response.get('run_id')!=run_id or
                response.get('approval_sha256')!=approval_sha):raise ValueError('LIVE3_LEASE_BINDING')
        normal=response.get('normal_remaining_s');cleanup=response.get('cleanup_remaining_s')
        if (any(type(v) not in (int,float) or not math.isfinite(v) for v in (anchor,normal,cleanup)) or
                not 0<normal<=580 or not normal<cleanup<=600 or cleanup-normal>20.000001 or anchor>clock()):
            raise ValueError('LIVE3_LEASE_BUDGET')
        lease=cls(anchor+normal,anchor+cleanup,clock);lease.check();return lease

    def check(self,cleanup=False):
        now=self.clock()
        if not math.isfinite(now) or now>(self.cleanup_until if cleanup else self.normal_until):
            raise RuntimeError('LIVE3_OWNER_DEADLINE')
        return now

    def offer(self,nonce,run_id,approval_sha):
        now=self.check()
        return dict(nonce=nonce,run_id=run_id,approval_sha256=approval_sha,
            normal_remaining_s=self.normal_until-now,cleanup_remaining_s=self.cleanup_until-now)


class SessionSourceCheckpoint:
    """Full byte verification outside active cycles; no hot-reload permission.

    check() verifies the bound authority/manifest in memory, NOT disk bytes.
    audit() detects persistent disk changes after actuation has stopped. It
    cannot detect transient changes restored between checkpoints. This is an
    explicit execution-freeze policy, not equivalent to per-request hashing.
    """
    def __init__(self,authority,*,clock=time.monotonic):
        require(authority)
        self.authority=authority;self.binding=authority.binding;self.role=authority.role
        self.clock=clock;self.events=[];self.closed=False
        self.manifest=tuple(sorted(authority.approval['source_manifest'].items()))
        self._verify('BEFORE_READY')

    def _verify(self,stage):
        event=dict(stage=stage,start_s=self.clock(),status='STARTED')
        self.events.append(event)
        try:
            verify_sources(self.authority.root,dict(self.manifest))
            event['status']='PASS'
        except BaseException as exc:
            event.update(status='FAIL',error=str(exc));raise
        finally:event['end_s']=self.clock()

    def check(self):
        if self.closed:raise ValueError('SOURCE_CHECKPOINT_CLOSED')
        require(self.authority,self.binding,self.role)
        if tuple(sorted(self.authority.approval['source_manifest'].items()))!=self.manifest:
            raise ValueError('SOURCE_MANIFEST_CHANGED_IN_SESSION')

    def audit(self):
        if self.closed:return
        self.closed=True
        self._verify('AFTER_RESOURCE_CLOSE')


class LiveAuthority:
    def __init__(self,seal,root,approval,approval_sha,lease,role,binding,world=None):
        if seal is not _SEAL:raise ValueError('LIVE3_SEALED_AUTHORITY_REQUIRED')
        self._seal=seal;self.root=Path(root);self.approval=approval;self.approval_sha=approval_sha
        self.lease,self.role,self.binding,self._world=lease,role,binding,world
        self.closed=False

    def check(self,binding=None,role=None):
        if (self._seal is not _SEAL or self.closed or role not in (None,self.role) or
                binding is not None and binding!=self.binding):raise ValueError('LIVE3_AUTHORITY_BINDING')
        self.lease.check();return True

    def sources(self):self.check();verify_sources(self.root,self.approval['source_manifest'])

    def world(self,world):
        self.check(role='peer')
        if (world is not self._world or world.id!=self.binding.world_id or
                getattr(world,'evidence_source',None)=='TEST_DOUBLE_NOT_CARLA'):
            raise ValueError('LIVE3_ACTUAL_WORLD_REQUIRED')
        ego=world.get_actor(self.binding.ego_id)
        if ego is None or ego.get_world().id!=world.id:raise ValueError('LIVE3_EGO_WORLD_CHANGED')

def require(authority,binding=None,role=None):
    if type(authority) is not LiveAuthority:raise ValueError('LIVE3_SEALED_AUTHORITY_REQUIRED')
    return authority.check(binding,role)

def require_guard(guard,binding=None,role=None):
    live=getattr(guard,'phase_live_authority',None)
    if live is not None:
        if guard.phase_test_authority is not None:raise ValueError('MIXED_PHASE_AUTHORITY')
        return require(live,binding,role)
    from .scenario_phase_test_authority import require as require_test
    return require_test(getattr(guard,'phase_test_authority',None),binding,role)

class RuntimeOwner:
    def __init__(self,seal,root,approval,approval_sha,lease,folder):
        if seal is not _SEAL:raise ValueError('LIVE3_OWNER_SEAL')
        self.root,self.approval,self.approval_sha=Path(root),approval,approval_sha
        self.lease,self.folder=lease,Path(folder);self.bound=False;self.authority=None

    def bind(self,binding,world):
        if self.bound:raise ValueError('LIVE3_OWNER_ALREADY_BOUND')
        self.bound=True;self.lease.check();verify_sources(self.root,self.approval['source_manifest'])
        if (binding.run_id!=self.approval['run_id'] or binding.session_id!=self.approval['session_id']):
            raise ValueError('LIVE3_OWNER_SESSION')
        self.authority=LiveAuthority(_SEAL,self.root,self.approval,self.approval_sha,self.lease,'peer',binding,world)
        self.authority.world(world);return self.authority

def claim_runtime(root,approval,approval_path,checks,*,clock=time.monotonic,wait=time.sleep):
    """After existing preparation receipt check, before CARLA/ROS imports."""
    import os,sys,uuid
    validate(approval,root)
    if sys.platform!='linux' or os.environ.get('WSL_DISTRO_NAME')!='Ubuntu-22.04':
        raise ValueError('LIVE3_UBUNTU_ENTRY_REQUIRED')
    checks=Path(checks);digest=sha(approval_path)
    used=read(Path(root)/'results/m4/live3-authorities'/(approval['approval_id']+'.used.json'))
    if used.get('run_id')!=approval['run_id'] or used.get('approval_sha256')!=digest:
        raise ValueError('LIVE3_CONSUMED_APPROVAL_REQUIRED')
    nonce=uuid.uuid4().hex;anchor=clock()
    write_new(checks/'live3-lease-request.json',dict(nonce=nonce,run_id=approval['run_id'],approval_sha256=digest))
    end=anchor+LIFETIME['startup_s']
    while not (checks/'live3-lease-response.json').is_file():
        if clock()>end:raise RuntimeError('LIVE3_OWNER_LEASE_TIMEOUT')
        wait(.05)
    lease=Lease.accept(anchor,read(checks/'live3-lease-response.json'),nonce,approval['run_id'],digest,clock)
    write_new(checks/'live3-runtime-claim.json',dict(run_id=approval['run_id'],pid=os.getpid(),
        approval_sha256=digest,normal_until=lease.normal_until,cleanup_until=lease.cleanup_until))
    return RuntimeOwner(_SEAL,root,approval,digest,lease,checks)

def claim_core(root,manifest,lease,folder,parent_pid):
    import os
    from ..ros2_contract import ScenarioBinding
    approval=manifest['approval'];validate(approval,root)
    checks=Path(root)/'results/m4'/(approval['run_id']+'-checks')
    used=read(Path(root)/'results/m4/live3-authorities'/(approval['approval_id']+'.used.json'))
    parent=read(checks/'live3-runtime-claim.json')
    if (used.get('approval_sha256')!=manifest['approval_sha256'] or used.get('run_id')!=approval['run_id'] or
            parent.get('pid')!=parent_pid or parent.get('approval_sha256')!=manifest['approval_sha256'] or
            read(checks/'approval.json')!=approval):raise ValueError('LIVE3_CORE_CONSUMED_PARENT_PROOF')
    if manifest['parent_pid']!=parent_pid or os.getppid()!=parent_pid:raise ValueError('LIVE3_CORE_PARENT')
    binding=ScenarioBinding(**manifest['binding'])
    if binding.run_id!=approval['run_id'] or binding.session_id!=approval['session_id']:
        raise ValueError('LIVE3_CORE_BINDING')
    write_new(Path(folder)/'core-claim.json',dict(binding=manifest['binding'],pid=os.getpid(),parent_pid=parent_pid))
    return LiveAuthority(_SEAL,root,approval,manifest['approval_sha256'],lease,'core',binding)


def finalize_live3(runtime,supervisor):
    """Vehicle diagnostic verdict only; external Windows/WSL restoration stays separate."""
    c=runtime.get('live3_cleanup') or {};remote=c.get('remote_core') or {}
    terminal=runtime.get('live3_termination') or {};after=supervisor.get('after') or {}
    sensor_worker=runtime.get('worker_cleanup') or {};core=c.get('core') or {}
    counts={'request-1':1,'request-2':1,'request-3':1}
    driving=runtime.get('scope')==DRIVING_SCOPE
    lead=runtime.get('scope')==LEAD_SCOPE
    endpoint=runtime.get('scope')==ENDPOINT_SCOPE
    selected_profile=(runtime.get('endpoint',{}).get('route_binding') or {}).get('profile')
    resume=selected_profile=='remote_pedestrian_resume20_v1'
    pedestrian=endpoint and selected_profile in ('remote_pedestrian_stop_live5_v1','remote_pedestrian_resume20_v1')
    restart=runtime.get('scope')==RESTART_SCOPE
    approach=runtime.get('scope')==APPROACH_SCOPE or restart
    intersection=runtime.get('scope') in (INTERSECTION_SCOPE,APPROACH_SCOPE,RESTART_SCOPE)
    moving=runtime.get('scope') in (MOVING_SCOPE,INTERSECTION_SCOPE,APPROACH_SCOPE,RESTART_SCOPE)
    conflict=runtime.get('scope') in (CONFLICT_SCOPE,MOVING_SCOPE,INTERSECTION_SCOPE,APPROACH_SCOPE,RESTART_SCOPE)
    if endpoint:
        n=runtime.get('diagnostic_requests',0)
        counts={f'request-{i}':1 for i in range(1,n+1)} if type(n) is int and 21<=n<=LIVE_CYCLES else {}
    elif lead:
        n=runtime.get('diagnostic_requests',0)
        counts={f'request-{i}':1 for i in range(1,n+1)} if type(n) is int and 1<=n<=LEAD_CYCLES else {}
    elif conflict or driving:
        n=runtime.get('diagnostic_requests',0)
        counts={f'request-{i}':1 for i in range(1,n+1)} if type(n) is int and 3<=n<=(1600 if restart or driving else 600 if intersection else 40 if moving else 20) else {}
    checks=dict(runtime_complete=runtime.get('status')=='RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP' and runtime.get('errors')==[],
        diagnostic_only=runtime.get('actual_driving')=='NOT_RUN' and runtime.get('ros2_in_control_path') is True,
        terminal=terminal.get('status')==('PEDESTRIAN_STOP_HELD' if pedestrian else 'MOVING_LEAD_COMPLETE' if lead else 'ENDPOINT_STOP_CANDIDATE' if endpoint else 'DRIVING_COMPLETE' if driving else 'CONFLICT_STOP_COMPLETE' if conflict else 'DIAGNOSTIC_COMPLETE') and terminal.get('brake_confirmed') is True,
        cycles=bool(counts) and runtime.get('diagnostic_requests')==runtime.get('diagnostic_confirmations')==len(counts),
        step_consume_ack=remote.get('step_counts')==c.get('consumed')==counts and c.get('ack_count')==3*len(counts),
        core_closed=remote.get('status')=='PASS' and remote.get('stop_lf') is True and remote.get('errors')==[] and
            core.get('worker',{}).get('status')=='PASS' and core.get('io',{}).get('status')=='PASS' and
            c.get('context',{}).get('status')=='PASS' and c.get('errors')==[],
        detector_closed=sensor_worker.get('exit_code')==0 and sensor_worker.get('alive') is False and
            sensor_worker.get('forced_kill') is False and not sensor_worker.get('failure') and sensor_worker.get('errors')==[],
        world_restored=runtime.get('world_restored') is True,
        actors_removed=runtime.get('all_new_actor_cleanup',{}).get('status')=='PASS' and
            runtime.get('all_new_actor_cleanup',{}).get('remaining_new_actors')==[],
        weather=runtime.get('weather_precheck',{}).get('status')=='PASS',
        runner_closed=supervisor.get('runner_exit_code')==0 and supervisor.get('owned_wsl_exited') is True and
            supervisor.get('runtime_status')==runtime.get('status'),
        server_closed=supervisor.get('server_exit_code')==0 and supervisor.get('supervisor_exit_code')==0 and
            supervisor.get('server_identity_matched') is True and supervisor.get('forced_termination') is False,
        supervisor=supervisor.get('errors')==[],resources=after.get('processes')==[] and after.get('ports')==[])
    if endpoint:
        del checks['diagnostic_only']
        proof=runtime.get('endpoint') or {}
        checks.update(approved_motion_scope=runtime.get('actual_driving')=='EXERCISED' and runtime.get('ros2_in_control_path') is True,
            endpoint_complete=proof.get('status')=='PASS' and (proof.get('last') or {}).get('complete') is True,
            pre_drive_brake=proof.get('pre_drive_brake_confirmed') is True,
            collision_cleanup=proof.get('collision_cleanup') is True,
            actor_preparation=(runtime.get('actor_preparation') or {}).get('ready') is True,
            project_sensors_clean=(runtime.get('diagnostic_cleanup') or {}).get('sensors',{}).get('errors')==[])
        if pedestrian and not resume:
            del checks['endpoint_complete']
            trial=runtime.get('pedestrian_trial') or {}
            checks['f01_risk_stop_hold_loss']=(trial.get('status')=='PASS' and trial.get('complete') is True
                and all(trial.get(k) is True for k in ('pre_risk_motion','physical_speed_decrease','observation_loss_after_risk','one_second_stop'))
                and (trial.get('new_risk') or {}).get('pre_motion') is True and trial.get('errors')==[])
        if resume:
            trial=runtime.get('pedestrian_trial') or {}
            checks['f01_sensor_stop_resume_destination']=(trial.get('status')=='F01_RESUME_FUNCTIONAL_OBSERVED' and trial.get('complete') is True
                and all(trial.get(k) is True for k in ('pre_risk_motion','physical_speed_decrease','one_second_stop','physical_restart','walker_far_side','destination_hold'))
                and (trial.get('new_risk') or {}).get('pre_motion') is True and trial.get('errors')==[])
        if (proof.get('route_binding') or {}).get('profile')=='remote_route_signal_live10_v1':
            checks['red_stop_green2_restart']=(runtime.get('route_signal_trial') or {}).get('sequence_complete') is True
            from ..scenario_signal_trial import natural_restore_not_needed
            environment=runtime.get('signal_environment_restore') or {}
            checks['signal_environment_restored']=(environment.get('status')=='PASS' or natural_restore_not_needed(environment))
        if (proof.get('route_binding') or {}).get('profile')==ENDPOINT_PROFILE_20:
            checks['target_20_cruise_hold']=(proof.get('speed_evidence') or {}).get('cruise_hold_pass') is True
    if lead:
        del checks['diagnostic_only']
        proof=runtime.get('moving_lead') or {}
        checks.update(approved_motion_scope=runtime.get('actual_driving')=='EXERCISED' and runtime.get('ros2_in_control_path') is True,
            moving_lead_sequence=proof.get('status')=='PASS' and proof.get('complete') is True,
            pre_drive_brake=proof.get('pre_drive_brake_confirmed') is True,collision_cleanup=proof.get('collision_cleanup') is True,
            actor_preparation=(runtime.get('actor_preparation') or {}).get('ready') is True,
            project_sensors_clean=(runtime.get('diagnostic_cleanup') or {}).get('sensors',{}).get('errors')==[])
    if driving:
        del checks['diagnostic_only']
        checks['approved_motion_scope']=runtime.get('actual_driving')=='EXERCISED' and runtime.get('ros2_in_control_path') is True
        checks['full_driving_sequence']=(runtime.get('driving') or {}).get('status')=='PASS'
        checks['project_sensors_clean']=(runtime.get('diagnostic_cleanup') or {}).get('sensors',{}).get('errors')==[]
    if conflict:
        if approach:
            del checks['diagnostic_only']
            checks['approved_motion_scope']=runtime.get('actual_driving')=='EXERCISED' and runtime.get('ros2_in_control_path') is True
        rows=list(terminal.get('confirmed_constraints',{}).values())
        risk=[r for r in rows if r.get('status')=='RISK' and r.get('new_measurement') is True and r.get('reused') is False]
        checks['three_new_risk_frames']=len({r['measurement_frame'] for r in risk})>=3
        checks['risk_reduced_positive_base']=any(r.get('base_target',{}).get('speed_mps',0)>0 for r in risk)
        checks['all_remote_targets_stop']=len(rows)==len(counts) and all(
            r.get('constrained_target',{}).get('stop_required') is True and
            r.get('constrained_target',{}).get('speed_mps')==0 for r in rows)
        if approach:
            del checks['all_remote_targets_stop']
            checks['ego_moving_risk_stop']=runtime.get('ego_approach',{}).get('status')=='PASS'
            if restart:checks['limited_restart']=runtime.get('local_restart',{}).get('status')=='PASS'
            checks['all_risk_targets_stop']=bool(risk) and all(r.get('reason')=='CONFLICT_RISK_STOP' and
                r.get('constrained_target',{}).get('speed_mps')==0 and r.get('constrained_target',{}).get('stop_required') is True for r in risk)
        if moving:
            from ..scenario_continuity import verified_risk_links
            checks['tentative_links']=len(verified_risk_links(rows))>=2
            checks['actual_target_motion']=runtime.get('crossing_motion',{}).get('status')=='PASS'
        checks['project_sensors_clean']=(runtime.get('diagnostic_cleanup') or {}).get('sensors',{}).get('errors')==[]
    from .scenario_observation import selected
    if pedestrian and 'debug_observation' in runtime:
        observation=runtime['debug_observation']
        selected(dict(phase_brake_profile=selected_profile,observation_policy=observation['policy']))
        cleanup_keys=('detector_closed','core_closed','world_restored','actors_removed','runner_closed','server_closed','supervisor','resources','collision_cleanup','project_sensors_clean')
        cleanup={k:checks[k] for k in cleanup_keys}
        ended=terminal.get('reason') in ('DEBUG_OBSERVATION_COMPLETE','DEBUG_USER_STOP') and terminal.get('brake_confirmed') is True
        return dict(run_id=runtime['run_id'],status=('DEBUG_COMPLETED_WITH_VIOLATIONS' if observation.get('violations') or observation.get('control_fault') else 'DEBUG_OBSERVATION_COMPLETED') if ended and all(cleanup.values()) else 'DEBUG_INCOMPLETE',
            formal_pass=False,m4_complete=False,observation=observation,cleanup_checks=cleanup,
            f01_functional_evidence=runtime.get('pedestrian_trial'),normal_request_checks={k:checks[k] for k in ('cycles','step_consume_ack')},
            terminal=terminal,scope='F01_CARLA_DIAGNOSTIC_OBSERVATION_ONLY_NOT_FORMAL_TEST',ros2_in_control_path=True,
            windows_restore='SEPARATE_READBACK_REQUIRED',wsl_restore='SEPARATE_FINAL_STATE_REQUIRED')
    return dict(run_id=runtime['run_id'],status='PASS' if all(v is True for v in checks.values()) else 'NOT_PASSED',
        checks=checks,scope=('F01_LOW_SPEED_PEDESTRIAN_STOP_HOLD; no restart or M4 completion' if pedestrian else 'P1E_LOW_SPEED_MOVING_LEAD; NOT 20kmh, signal integration or general Abort validation' if lead else ('P1A_TARGET_20_ENDPOINT; NOT other features or general Abort validation' if (runtime.get('endpoint',{}).get('route_binding') or {}).get('profile')==ENDPOINT_PROFILE_20 else 'P1C_LOW_SPEED_RGB_SIGNAL_ENDPOINT; NOT turns or general Abort validation' if (runtime.get('endpoint',{}).get('route_binding') or {}).get('profile')=='remote_route_signal_live10_v1' else 'P1A_LOW_SPEED_ENDPOINT; NOT 20kmh, other features or general Abort validation') if endpoint else 'R85_ISOLATED_INTERSECTION_DRIVING; not general traffic or 35kmh validation' if driving else 'BOUNDED_EGO_APPROACH_RISK_STOP; no restart, clearance or M4 completion' if approach else 'MOVING_CROSSING_STOP; tentative surface links only, no clearance or M4 completion' if moving else 'CONFLICT_STOP_DIAGNOSTIC; NOT clearance, moving avoidance or M4 completion' if conflict
                            else 'LIVE3_BRAKE_ONLY; NOT FOLLOW or M4 completion'),ros2_in_control_path=True,
        windows_restore='SEPARATE_READBACK_REQUIRED',wsl_restore='SEPARATE_FINAL_STATE_REQUIRED')
