"""Single eight-second Shadow window; unchanged M2 sensor control candidates.

No detector/GT output can become a cruise input. GT may only supervise/confirm
the intentional stop, which is explicitly NOT route completion.
"""
from dataclasses import asdict
import time
import traceback

from .controller import Controller
from .m2_readiness import SensorControlDryRun, ReadinessGate, brake_candidate
from .m3_follow import SensorFollowControl
from .m2_closed_loop import sensor_progress, gt_sample
from .route import Route
from .types import Point
from .validation_semantics import StopDuration
from .m3_single_lead import json_line


def drive_shadow(adapter,config,output,assessment,frozen_path,weights,*,sleep=time.sleep):
    result = dict(status='FAIL',errors=[],collisions=[],gt_fallback_count=0,stale_reuse_count=0,
        termination='intentional observation-window termination; NOT route completion',sample_count=0)
    output.mkdir(parents=True,exist_ok=False)
    route = Route([Point(p['x_m'],p['y_m'],p['z_m']) for p in config['route']])
    rows=[]; stage='prepare'; stop=StopDuration(); sensor_stop=StopDuration()
    window=None; ended=False; gt_hint=0
    follow_mode=getattr(adapter,"follow_control",False)
    follow=None; gate=None
    try:
        env=adapter.prepare(config,0,True); result['environment']=env
        if env['map']!='Town02' or not env['collision_listening']:
            raise RuntimeError('Wrong environment or collision sensor')
        if getattr(adapter,'sensor_lead_shadow',False):
            adapter.configure_sensor_lead(route)
        stage='model_load_and_warmup'
        adapter.load_and_warm(weights)
        start=adapter.clock()
        if follow_mode:
            gate=ReadinessGate(frozen_path,start)
            follow=SensorFollowControl(route,Controller(env['wheelbase_m'],env['max_steer_rad']))
            control=follow
        else:
            control=SensorControlDryRun(adapter.provider,route,Controller(env['wheelbase_m'],env['max_steer_rad']),
                                       assessment,frozen_path,start)
        wall=time.monotonic(); previous=start.frame
        with (output/'control-cycles.jsonl').open('x') as controls, (output/'evaluation.jsonl').open('x') as evaluations:
            for step in range(600):
                stage='control'
                if time.monotonic()-wall>180:raise TimeoutError('Shadow wall deadline')
                clock,g,i,raw=adapter.advance_sensors()
                if follow_mode:
                    decision=gate.accept(adapter.provider.update(None if raw['collector_violation'] else g,None if raw['collector_violation'] else i,clock),clock)
                else:
                    cycle=control.step(None if raw['collector_violation'] else g,None if raw['collector_violation'] else i,clock)
                    decision=cycle.decision
                if getattr(adapter,'sensor_lead_shadow',False):
                    adapter.consume_sensor_lead(decision.ego,clock)
                if decision.state=='READY' and window is None:
                    window=adapter.start_observation(clock)
                    result['shadow_start']=asdict(clock)
                    result['overlay_frames']=window.overlay_frames
                    result['initialization_s']=clock.timestamp_s-start.timestamp_s
                    print('SHADOW_START '+json_line(result['shadow_start']).strip(),flush=True)
                if window and window.ended(clock) and not ended:
                    # Stop admission BEFORE command. Never wait for inference here.
                    adapter.stop_observation(); ended=True
                    result['shadow_end']=asdict(clock)
                    result['observation_duration_s']=clock.timestamp_s-window.start.timestamp_s
                    print('SHADOW_END '+json_line(result['shadow_end']).strip(),flush=True)
                behavior_record=None
                if follow_mode:
                    command=brake_candidate(clock)
                    if not ended and decision.state=='READY':
                        command,behavior_record=follow.step(decision.ego,adapter.latest_sensor_lead,clock)
                        if follow.abort_reason:
                            result.update(status='ABORTED',abort_reason=follow.abort_reason)
                            adapter.stop_observation(); ended=True
                    if decision.state=='ABORT':
                        result.update(status='ABORTED',abort_reason=decision.reason)
                        adapter.stop_observation(); ended=True
                else:
                    command=brake_candidate(clock) if ended else (cycle.cruise_command or cycle.protective_command)
                adapter.apply_control(command)
                progress=sensor_progress(decision.ego,route,control.hint) if decision.ego else None
                row=dict(step=step,clock=asdict(clock),raw=raw,readiness=asdict(decision),
                    control=dict(input_origin='SENSOR' if decision.ego else None,command=asdict(command),
                                 input_ego=asdict(decision.ego) if decision.ego else None,applied=True),
                    progress=progress,phase='STOPPING' if ended else 'OBSERVATION' if window else 'INITIALIZING')
                if follow_mode:row['follow']=behavior_record
                controls.write(json_line(row));controls.flush()  # Persist BEFORE GT.
                truth,margin,traffic=adapter.evaluation_snapshot()
                if truth.stamp.frame!=clock.frame:raise RuntimeError('GT/control frame mismatch')
                sample=gt_sample(truth,route,margin,clock.timestamp_s-start.timestamp_s,previous,0 if ended else behavior_record['target']['speed_mps'] if behavior_record else 20/3.6,gt_hint)
                gt_hint=sample['segment'];previous=clock.frame
                row['gt']=asdict(truth);row['evaluation']=sample;row['traffic']=traffic
                if follow_mode:
                    gt=adapter.gt_frames[clock.frame]
                    row['lead_evaluation']={k:gt[k] for k in ('longitudinal_gt_gap_m','ego_gt_speed_mps','lead_gt_speed_mps','gt_longitudinal_relative_speed_mps')}
                rows.append(row)
                evaluations.write(json_line(row));evaluations.flush()
                result['collisions']=adapter.events()
                if getattr(adapter,'gap_shadow',False) and adapter.gap_safety_violation():
                    result.update(status='ABORTED',abort_reason='GAP_SHADOW_SAFETY_SUPERVISOR')
                    adapter.emergency_brake();break
                if decision.state=='ABORT' and not follow_mode:
                    result.update(status='ABORTED',abort_reason=decision.reason);break
                if (result['collisions'] or margin<0 or abs(sample['cross_track_m'])>1 or sample['progress_m']<-.5
                    or sample['progress_m']>route.length+1 or traffic['other_vehicles'] or traffic['walkers'] or traffic['relevant_signal']):
                    result.update(status='ABORTED',abort_reason='SUPERVISOR_INTERVENTION',supervisor=sample,traffic=traffic)
                    adapter.emergency_brake();break
                if adapter.scheduler.summary()['failure'] or adapter.scheduler.summary()['failed_frames_total']:
                    raise RuntimeError('Detector worker failure; no model/device fallback')
                if ended:
                    stop.update(clock.timestamp_s,clock.frame,truth.speed_mps<=.2)
                    sensor_stop.update(clock.timestamp_s,clock.frame,decision.ego is not None and decision.ego.speed_mps<=.2)
                    if stop.passed() and sensor_stop.passed():
                        if result['status']!='ABORTED':result.update(status='COMPLETED_WINDOW',intentional_stop=True)
                        break
                if window and (clock.frame-window.start.frame) in (1,80,159):
                    adapter.gpu_sample('observation_'+str(clock.frame-window.start.frame))
                if step%40==0:print(f"cycle={step} state={decision.state} phase={row['phase']}",flush=True)
                sleep(max(0.,(step+1)*.05-(time.monotonic()-wall)))
            else:raise TimeoutError('Shadow simulation deadline')
    except (Exception,KeyboardInterrupt) as exc:
        result['errors'].append(dict(stage=stage,type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()))
    finally:
        try:adapter.emergency_brake()
        except Exception as exc:result['errors'].append(dict(stage='brake',message=str(exc)))
        try:adapter.stop_observation()
        except Exception as exc:result['errors'].append(dict(stage='stop_observation',message=str(exc)))
        result.update(sample_count=len(rows),gt_stop=stop.summary(),sensor_stop=sensor_stop.summary())
        if rows:result['final_gt_speed_mps']=rows[-1]['gt']['speed_mps']
    return result,rows
