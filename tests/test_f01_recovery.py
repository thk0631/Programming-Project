"""Saved failed input + operational F01 path. External dynamics/ROS bus are doubles."""
import json,math,os,unittest,copy
from pathlib import Path
from dataclasses import asdict,replace
from types import SimpleNamespace as NS
from unittest.mock import patch
import test_f01_observation as obs
from autonomy.adapters.conflict_observations import normalize_surface_rows
from autonomy.adapters.scenario_live3_process import StopInput
from autonomy.m3_vehicle_detection import RawDetection,DetectionBatch
from autonomy.m3_raw import RadarDetection
from autonomy.m3_radar_camera import polar_to_local,radar_to_camera,project_camera

ROOT=obs.entry.ROOT
FAILED=ROOT/'results/m4/m4sr-live3-29c992c79f63409db8841aee9bcfebfa'
OUT=ROOT/'results/analysis/2026-11-10-f01-recovery'

def saved_front():
    return json.loads((FAILED/'sensors/front-observations.jsonl').read_text(encoding='utf-8-sig').splitlines()[-1])

def evidence(name,value):
    OUT.mkdir(exist_ok=True)
    (OUT/(name+'.json')).write_text(json.dumps(value,indent=2,default=str),encoding='utf-8')

def source(r,boxes,points):
    old_detect=r.backend.detect
    def detect(image,*,phase_wait=None):
        if phase_wait:phase_wait.check()
        return DetectionBatch('SUCCESS',image.origin,r.backend.metadata,tuple(boxes),True)
    r.backend.detect=detect
    sensor=next(s for s in r.raw.sensors if s.type_id.endswith('radar'));original=sensor.callback
    def callback(v):
        v.clear();v.extend(NS(depth=p.depth_m,azimuth=p.azimuth_rad,altitude=p.altitude_rad,velocity=p.velocity_mps) for p in points)
        original(v)
    sensor.callback=callback
    def restore():
        sensor.callback=original;r.backend.detect=old_detect
    return restore

def supported_inputs(r,n,*,duplicates=False):
    f=r.loop.lease.front;points=[];boxes=[]
    for i in range(n):
        p=RadarDetection(10.,-.24+.48*(i+.5)/n,0.,0.);points.append(p)
        x,y=project_camera(radar_to_camera(polar_to_local(p),f.radar.mounting,f.camera.mounting),f.camera.spec)
        b=RawDetection((x-.2,y-.2,x+.2,y+.2),'person',.9,1);boxes.append(b)
        if duplicates:boxes.append(b)
    return boxes,points


class NpcPath:
    """Installed SR parser/conditions/PedestrianControl, external Actor physics."""
    def __init__(self,r,profile=None,speed=1.):
        import ast,operator,carla,tempfile,xml.etree.ElementTree as ET
        self.r=r;self.distance=0.;self.started=False;self.stopped=False;self.speed=speed
        sr=ROOT/'results/dependencies/scenario_runner-v0.9.16/srunner'
        ns=dict(math=math,operator=operator,re=__import__('re'),
            AtomicBehavior=type('Base',(),{'__init__':lambda self,*a:None}),
            AtomicCondition=type('Condition',(),{'__init__':lambda self,*a:None}),
            py_trees=NS(common=NS(Status=NS(RUNNING='RUNNING',SUCCESS='SUCCESS'))),
            CarlaDataProvider=NS(get_osc_global_param_value=lambda key:r.parameters.get(key,0)))
        for file,cls,methods in [
            ('scenariomanager/scenarioatomics/atomic_behaviors.py','ChangeActorWaypoints',{'__init__'}),
            ('tools/openscenario_parser.py','OpenScenarioParser',{'get_route','get_trajectory','convert_maneuver_to_atomic','convert_position_to_transform'}),
            ('tools/openscenario_parser.py','ParameterRef',None),
            ('scenariomanager/scenarioatomics/atomic_trigger_conditions.py','CheckParameter',None)]:
            path=sr/file;node=next(n for n in ast.parse(path.read_text()).body if isinstance(n,ast.ClassDef) and n.name==cls)
            if methods:node.body=[n for n in node.body if isinstance(n,ast.FunctionDef) and n.name in methods]
            exec(compile(ast.Module(body=[node],type_ignores=[]),str(path),'exec'),ns)
        with tempfile.TemporaryDirectory() as d:
            x=obs.entry.prepare_xosc(ROOT,Path(d),'offline-f01-recovery-npc',follow_window=True,prepared_endpoint=True,endpoint_live=True,endpoint_profile=profile or obs.entry.PROFILE,observation=True)
            tree=ET.parse(x);a=tree.find(".//Action[@name='F01NpcRoute']")
            atomic=ns['OpenScenarioParser'].convert_maneuver_to_atomic(a,NS(id=114),[],{},None)
            self.conditions={}
            for name in ('projectF01Start','projectF01End'):
                cond=tree.find(".//ParameterCondition[@parameterRef='%s']"%name)
                self.conditions[name]=ns['CheckParameter'](name,ns['ParameterRef'](cond.get('value')),operator.eq)
        class Walker:
            is_alive=True
            def __init__(self):
                t=r.raw.walker.get_transform();self.p=carla.Location(t.location.x,t.location.y,.5);self.command=carla.WalkerControl()
            def get_control(self):return self.command
            def get_location(self):return self.p
            def get_transform(self):return carla.Transform(self.p,carla.Rotation(yaw=90.))
            def apply_control(self,c):self.command=c
        ns['carla']=NS(Walker=Walker,Transform=carla.Transform,Location=carla.Location,Rotation=carla.Rotation)
        ns['OpenScenarioParser'].use_carla_coordinate_system=True
        for file,cls in [('basic_control.py','BasicControl'),('pedestrian_control.py','PedestrianControl')]:
            path=sr/'scenariomanager/actorcontrols'/file
            node=next(n for n in ast.parse(path.read_text()).body if isinstance(n,ast.ClassDef) and n.name==cls)
            exec(compile(ast.Module(body=[node],type_ignores=[]),str(path),'exec'),ns)
        self.w=Walker();self.control=ns['PedestrianControl'](self.w)
        # Consume exactly the trajectory returned by the installed parser.
        self.waypoints=[ns['OpenScenarioParser'].convert_position_to_transform(p) for p,option in atomic._waypoints]
        assert all(option=='shortest' for p,option in atomic._waypoints)
        self.times=atomic._times
    def lateral(self):
        c=self.r.plan.route.at(self.r.plan.config['crossing_s_m']);h=self.r.raw.heading
        dx,dy=self.w.p.x-c.x_m,-self.w.p.y-c.y_m
        return -dx*math.sin(h)+dy*math.cos(h)
    def step(self):
        if not self.started and self.conditions['projectF01Start'].update()=='SUCCESS':
            self.control.update_waypoints(self.waypoints,times=self.times);self.control.update_target_speed(self.speed);self.started=True
        if self.conditions['projectF01End'].update()=='SUCCESS':self.control.update_target_speed(0.);self.stopped=True
        if self.started:
            self.control.run_step();c=self.w.command;self.w.p+=c.direction*c.speed*.05;self.distance+=c.speed*.05
            self.r.raw.walker.x=self.w.p.x;self.r.raw.walker.y=self.w.p.y

class RecoveryTests(unittest.TestCase):
    def test_saved_33_and_first_15_actual_commands(self):
        f=saved_front();pe=f['producer']['conflict_observations']['pedestrian'];rows,n=normalize_surface_rows(pe['objects'])
        self.assertEqual((33,3,3),(n['raw_count'],n['supported_unique_count'],n['output_count']))
        self.assertEqual([1,2,8],[r['raw_detection_index'] for r in rows])
        self.assertEqual({j for o in pe['objects'] for j in o['radar_indices']},{j for o in rows for j in o['radar_indices']})
        commands=[json.loads(x) for x in (FAILED/'sensors/commands.jsonl').read_text(encoding='utf-8-sig').splitlines()]
        applications=[json.loads(x) for x in (FAILED/'sensors/actuation-evaluation.jsonl').read_text(encoding='utf-8-sig').splitlines()]
        linked=[]
        for r in commands:
            if not r.get('application',{}).get('normal_sensor_control'):continue
            d=r['detail'];a=r['application'];frame=r['clock']['frame']
            confirms=[x for x in applications if x.get('event')=='CONTROL_CONFIRMED' and x.get('request_clock',{}).get('frame')==frame]
            self.assertEqual(1,len(confirms));self.assertTrue(confirms[0]['matched'])
            endpoint=next(x for x in applications if x.get('event')=='ENDPOINT_OBSERVED_AFTER_READBACK' and x['clock']['frame']==frame)
            self.assertGreater(r['command']['throttle'],0.);self.assertEqual(0.,r['command']['brake'])
            self.assertEqual(r['command'],a['final_command']);self.assertTrue(a['application']['api_returned'])
            self.assertEqual(4/3.6,d['target']['speed_mps']);self.assertFalse(d['pedestrian_stop']['held'])
            self.assertEqual(frame+1,endpoint['readback_clock']['frame'])
            linked.append(dict(frame=frame,simulation_time=r['clock']['timestamp_s'],base=d['pedestrian_stop']['base_target'],
                final=d['target'],proposal=r['command'],api=a['application']['api_requested'],
                readback=confirms[0],readback_frame=endpoint['readback_clock']['frame'],sensor_speed=d['ego_estimate']['ego']['speed_mps'],
                gt_speed=endpoint['gt_speed_mps'],progress_m=d['prepared_route']['progress_m'],f01=d['pedestrian_stop']))
        self.assertEqual(15,len(linked));self.assertGreater(linked[-1]['gt_speed'],.5)
        evidence('saved-failure-analysis',dict(normalization=n,retained_indices=[r['raw_detection_index'] for r in rows],
            input_backend=f['producer']['detection']['backend'],commands=linked,physical_launch_delay='Cause not measured; positive throttle and later movement verified; no target gate blocked acceleration'))

    def test_supported_32_33_100_and_duplicates_through_remote_core(self):
        results=[]
        for n,duplicate in ((32,False),(33,False),(100,False),(32,True),(33,True)):
            r=obs.rig('recovery-bound-'+str(n)+str(duplicate))
            try:
                boxes,points=supported_inputs(r,n,duplicates=duplicate);restore=source(r,boxes,points)
                for _ in range(2):c=r.step()
                e=r.loop.lease.front.conflict_observer.last_evidence['pedestrian']
                self.assertIsNone(r.loop.termination.request)
                self.assertEqual(n,e.normalization['supported_unique_count'])
                self.assertEqual(n if n<=32 else 0,len(e.objects))
                self.assertEqual('RISK' if n<=32 else 'UNKNOWN',e.status)
                if n>32:self.assertEqual('CONFLICT_CAPACITY_STOP',e.reason)
                self.assertEqual((0.,1.),(c.throttle,c.brake));self.assertTrue(r.boundary.pedestrian_held)
                restore();r.backend.person=False
                for _ in range(4):self.assertEqual(0.,r.step().throttle)
                self.assertEqual(r.boundary.normal_requests,len(r.controller_calls))
                self.assertEqual(r.boundary.normal_requests*3,len(r.phase.link.records))
                results.append(dict(n=n,duplicate=duplicate,normalization=e.normalization,normal=r.boundary.normal_requests,ack=len(r.phase.link.records)))
                self.assertTrue(obs.stop(r)['brake_confirmed'])
            finally:r.close()
            self.assertEqual([],r.cleanup['core']['errors']);self.assertEqual(1,r.worker_stops)
        evidence('capacity-remote',results)

    def test_saved_detector_raw_callback_and_command_driven_motion_risk_hold(self):
        r=obs.rig('recovery-motion');history=[]
        try:
            raw=saved_front();boxes=[RawDetection(tuple(d['bbox_xyxy_px']),d['raw_label'],d['confidence'],d['raw_class_id']) for d in raw['producer']['detection']['raw_detections']]
            points=[RadarDetection(**p) for p in raw['radar_raw']['detections']]
            restore=source(r,boxes,points)
            v=0.;start=r.raw.frame;trigger=None
            # External longitudinal plant uses ONLY the actually applied command.
            # First .65s stationary launch delay reproduces the actual trace;
            # no direct throttle injection or prescribed forward trajectory.
            for i in range(95):
                applied=r.raw.ego.commands[-1]
                v=0. if i<13 else max(0.,v+(2.*applied.throttle-5.*applied.brake-.2*v)*.05)
                c=r.step(r.raw.progress+v*.05)
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                history.append(dict(frame=r.raw.frame,progress=r.raw.progress,speed=v,command=dict(throttle=c.throttle,brake=c.brake)))
                if r.parameters.get('projectF01Start')==1:trigger=i;break
            self.assertIsNotNone(trigger);self.assertGreaterEqual(r.raw.progress,1.)
            self.assertFalse(r.boundary.pedestrian_held)
            e=r.loop.lease.front.conflict_observer.last_evidence['pedestrian']
            self.assertEqual(33,e.normalization['raw_count'])
            restore()
            npc=NpcPath(r)
            # The official SR condition/trajectory/controller now moves the NPC.
            # Synthetic RGB/Radar risk begins at a prescribed sensor sample,
            # independent of Actor IDs/positions.
            for _ in range(65):
                applied=r.raw.ego.commands[-1];v=max(0.,v+(2.*applied.throttle-5.*applied.brake-.2*v)*.05)
                npc.step();r.step(r.raw.progress+v*.05)
            self.assertLess(npc.lateral(),1.5);self.assertGreater(npc.distance,3.)
            restore_risk=source(r,[RawDetection((400.,100.,900.,700.),'person',.99,1)],[RadarDetection(6.,0.,0.,0.)])
            for _ in range(2):
                applied=r.raw.ego.commands[-1];v=max(0.,v+(2.*applied.throttle-5.*applied.brake-.2*v)*.05)
                npc.step();c=r.step(r.raw.progress+v*.05)
            self.assertTrue(r.boundary.pedestrian_held);self.assertEqual((0.,1.),(c.throttle,c.brake))
            for _ in range(30):
                applied=r.raw.ego.commands[-1];v=max(0.,v+(2.*applied.throttle-5.*applied.brake-.2*v)*.05)
                npc.step();r.step(r.raw.progress+v*.05)
            restore_risk();r.backend.person=False
            for _ in range(36):
                npc.step();self.assertEqual((0.,1.),(lambda c:(c.throttle,c.brake))(r.step()))
            self.assertTrue(npc.started);self.assertTrue(npc.stopped)
            self.assertGreater(npc.distance,5.9)
            self.assertTrue(r.boundary.trial.summary()['complete'],r.boundary.trial.summary())
            n=r.boundary.normal_requests
            self.assertEqual(n,len(r.controller_calls));self.assertEqual(n,r.boundary.normal_confirmations)
            self.assertEqual([1]*n,list(r.core.service.endpoint.step_counts.values()))
            self.assertEqual(r.core.service.endpoint.step_counts,r.peer.service.tracker.consumed)
            self.assertEqual(n*3,len(r.phase.link.records))
            self.assertNotIn('F01_NPC_ROAD_RELATIVE_GEOMETRY',r.boundary.debug_observe.violation_counts)
            self.assertGreater(r.boundary.debug_observe.diagnostics['F01_NPC_ROAD_RELATIVE_GEOMETRY']['count'],1)
            result=dict(normal=n,controller=n,apply=n,readback=n,ack=n*3,trigger_cycle=trigger,history=history,
                npc=dict(distance=npc.distance,started=npc.started,stopped=npc.stopped),trial=r.boundary.trial.summary(),terminal=obs.stop(r),scope='SAVED_DETECTOR_PLUS_SYNTHETIC_SENSOR_RISK_AND_COMMAND_DRIVEN_EXTERNAL_PLANT_NOT_CARLA_PHYSICS')
        finally:r.close()
        self.assertEqual([],r.cleanup['core']['errors']);self.assertEqual(1,r.worker_stops)
        result['cleanup']=r.cleanup;evidence('motion-integrated',result)

    def test_fault_closes_core_after_brake_before_observation_window(self):
        r=obs.rig('recovery-fault')
        try:
            boxes,points=supported_inputs(r,33);source(r,boxes,points)
            # Reproduce the old producer/codec mismatch AFTER remote BEGIN ACK.
            r.loop.lease.front.conflict_observer.bounded_wire=False
            r.raw.emit();r.loop.step()
            self.assertIn('CONFLICT_OBJECT_BOUND',r.loop.termination.request['reason'])
            self.assertEqual('REQUEST',r.core.guard.phase_owner.stage)
            self.assertEqual('CYCLE',r.core.guard.deadline_kind)
            self.assertEqual(0,r.worker_stops)
            r.world.tick();r.loop.step()
            self.assertEqual(1,r.worker_stops);self.assertTrue(r.peer.service.closed);self.assertTrue(r.core.service.closed)
            self.assertEqual('CONFIRMED',r.phase.confirmation()['status'])
            self.assertEqual([],r.boundary.debug_observe.remote_cleanup['errors'])
            self.assertNotEqual('CYCLE_DEADLINE',r.core.guard.reason)
            self.assertEqual('SESSION_CLOSED',r.core.guard.reason)
            self.assertLess(r.clock.value,r.core.guard.deadline)
            n=len(r.controller_calls)
            for _ in range(6):r.world.tick();r.loop.step()
            self.assertEqual(n,len(r.controller_calls));self.assertIsNone(r.loop.termination.result)
            observe=r.boundary.debug_observe
            while r.loop.termination.result is None:
                r.world.tick();r.loop.step()
                self.assertLessEqual(r.raw.frame*.05-observe.start.timestamp_s,60.1)
            self.assertEqual('DEBUG_OBSERVATION_COMPLETE',r.loop.termination.result['reason'])
            self.assertTrue(r.loop.termination.result['brake_confirmed'])
            self.assertEqual(n,len(r.controller_calls))
            self.assertGreater(observe.observation_ticks,1100)
        finally:r.close()
        self.assertEqual(1,r.worker_stops);evidence('error-cleanup',r.cleanup)

    def test_official_spectator_geometry_covers_ego_and_crossing(self):
        def spectator(world):return NS(set_transform=lambda view:setattr(world,'recorded_view',view))
        with patch.object(obs.Scene,'get_spectator',spectator):r=obs.rig('recovery-view')
        try:
            view=r.raw.recorded_view;p=view.location;rot=view.rotation
            self.assertEqual((-30.,180.),(rot.pitch,rot.yaw))
            pitch,yaw=map(math.radians,(rot.pitch,rot.yaw))
            f=(math.cos(pitch)*math.cos(yaw),math.cos(pitch)*math.sin(yaw),math.sin(pitch))
            right=(-math.sin(yaw),math.cos(yaw),0.)
            up=(-math.sin(pitch)*math.cos(yaw),-math.sin(pitch)*math.sin(yaw),math.cos(pitch))
            rows=[]
            for role,xyz in [('ego_start',(r.raw.ego.x,r.raw.ego.y,.5)),
                             *[('npc_'+str(l),tuple(obs.entry.point(r.plan,l)[k] for k in ('x','y','z'))) for l in (4.,1.,0.)]]:
                v=tuple(a-b for a,b in zip(xyz,(p.x,p.y,p.z)))
                depth=sum(a*b for a,b in zip(v,f));h=math.degrees(math.atan2(sum(a*b for a,b in zip(v,right)),depth));vertical=math.degrees(math.atan2(sum(a*b for a,b in zip(v,up)),depth))
                self.assertGreater(depth,0.);self.assertLess(abs(h),45.);self.assertLess(abs(vertical),29.)
                rows.append(dict(role=role,depth=depth,horizontal_angle=h,vertical_angle=vertical))
            evidence('spectator',dict(transform=dict(position=[p.x,p.y,p.z],pitch=rot.pitch,yaw=rot.yaw),objects=rows,
                scope='OPERATING_RUNNER_SETS_VIEW; geometric nominal 90deg 16:9 frustum; actual window/occlusion NOT_VERIFIED'))
            obs.stop(r)
        finally:r.close()

    def test_stop_input_native_pipe_exit_and_error_exit(self):
        import subprocess,sys
        # Native local Python processes only; no CARLA/WSL/ROS2 launch.
        program="""import os,sys
from autonomy.adapters.scenario_live3_process import StopInput
r,w=os.pipe()
try:
    if sys.argv[1]=='normal':
        os.write(w,b'STOP\\n')
        stop=StopInput(r,ready=lambda fd:True)
        assert stop.poll() and stop.confirmed
    else:
        stop=StopInput(r,ready=lambda fd:False)
        assert not stop.poll()
        # Error exit with an open, unread stdin-style pipe must not leave a
        # buffered-reader daemon that aborts Python during finalization.
        raise RuntimeError('EXPECTED_CONTROL_FAILURE')
finally:
    os.close(w);os.close(r)
"""
        results=[]
        for case,code in (('normal',0),('error',1)):
            result=subprocess.run([sys.executable,'-X','utf8','-B','-c',program,case],capture_output=True,text=True,timeout=10)
            self.assertEqual(code,result.returncode,result.stderr)
            self.assertNotIn('_enter_buffered_busy',result.stderr)
            results.append(dict(case=case,exit_code=result.returncode,stderr=result.stderr))
        evidence('native-stop-input',results)

    def test_stop_input_no_daemon_or_buffered_stdin_lock(self):
        chunks=iter([b'ST',b'OP\n']);s=StopInput(0,ready=lambda _:True,read=lambda *a:next(chunks))
        self.assertFalse(s.poll());self.assertTrue(s.poll());self.assertTrue(s.confirmed)
        self.assertTrue(s.poll())
        for bad in (b'',b'STOP\r\n',b'BAD',b'STOP\nX'):
            with self.assertRaisesRegex(RuntimeError,'STOP_LF_NOT_CONFIRMED'):
                StopInput(0,ready=lambda _:True,read=lambda *a:bad).poll()
        self.assertFalse(StopInput(0,ready=lambda _:False).poll())

if __name__=='__main__':unittest.main()
