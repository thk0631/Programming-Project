"""Actual P1C factories, synthetic external sensors/World/transport only.

No CARLA Client, ROS participant, model, authority receipt or physical dynamics.
The two process inputs cross JSON and are independently assembled from disk.
"""
from dataclasses import asdict, replace
import hashlib, importlib.util, json, math, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

import test_scenario_actuation as act
import test_scenario_hook as sensor_fixture
import test_scenario_signal_live_entry as signal_fixture
import test_scenario_runtime as sr_fixture
from test_scenario_backend import SteadyDouble
from test_scenario_dds import Bus, manual_start
from test_m2_localization import measurements
from autonomy.scenario_signal_trial import PROFILE, load, signal_plan
from autonomy.adapters import scenario_live3_authority as auth
from autonomy.adapters.scenario_live3_process import assemble_live_child
from autonomy.adapters.scenario_runtime import PacedWorld, runner_type
from autonomy.adapters.scenario_worker import OwnedScenarioWorker, WorkerHandle
from autonomy.adapters.scenario_session import ScenarioSession
from autonomy.adapters.scenario_sensors import BorrowedSensorLease
from autonomy.sensor_contract import SimulationClock
from autonomy.ros2_contract import ScenarioBinding
from autonomy.types import EgoState, Stamp, Source, Signal
from autonomy.m3_vehicle_detection import DetectionBatch

ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=[]

class Backend(sensor_fixture.Backend):
    def detect(self,image,*,phase_wait=None):
        if phase_wait:phase_wait.check()
        return DetectionBatch('SUCCESS',image.origin,self.metadata,(),True)

class Scene(act.World):
    evidence_source='EXTERNAL_CARLA_API_DOUBLE'
    def __init__(self,ego_id=112,base=117):
        super().__init__();self.frame=20;self.ego.id=ego_id;self.lead.id=ego_id+1;self.base=base
        self.plan=load(ROOT);self.bad=None;self.color=None;self.synthetic_speed=0.;self.previous_progress=0.
        self.sw=signal_fixture.cycling_fixture(active=10,state='Red',elapsed=.1)
        _,self.env,self.signal_rows=signal_fixture.natural_fixture()
        self.actors=self.sw.actors;self.env.world=self
        self.env.proof['world_id']=self.id
        for a,p in ((self.ego,self.plan.start),(self.lead,self.plan.stationary_actor)):
            a.x=p['x_m'];a.y=-p['y_m'];a.z=.0
            def pose(a=a,p=p):
                t=act.transform(a.x,a.y);t.location=sr_fixture.Vector(x=a.x,y=a.y,z=a.z)
                t.rotation.yaw=-math.degrees(p['yaw_rad']);t.get_forward_vector=lambda:NS(x=math.cos(p['yaw_rad']),y=-math.sin(p['yaw_rad']),z=0.)
                return t
            a.get_transform=pose
            def vertices(pose,a=a):
                yaw=math.radians(pose.rotation.yaw)
                return [NS(x=pose.location.x+x*math.cos(yaw)-y*math.sin(yaw),y=pose.location.y+x*math.sin(yaw)+y*math.cos(yaw),z=z)
                        for x in (-2.45248,2.439901828765869) for y in (-.91836,.91836) for z in (0.,1.49)]
            a.bounding_box=NS(get_world_vertices=vertices,get_local_vertices=lambda:[NS(x=x,y=y,z=z)
                for x in (-2.45248,2.439901828765869) for y in (-.91836,.91836) for z in (0.,1.49)])
    def get_actor(self,i):return {self.ego.id:self.ego,self.lead.id:self.lead,**self.actors,**{s.id:s for s in self.sensors}}.get(i)
    def get_snapshot(self):return NS(id=self.id,frame=self.frame,timestamp=NS(elapsed_seconds=self.frame*.05),find=self.get_actor)
    def get_map(self):
        geo=sensor_fixture.World().get_map().to_opendrive()
        controllers=''.join(f'<controller id="c{i}"><control signalId="{sid}" /></controller>' for i,sid in ((8,'465'),(9,'466'),(10,'467')))
        return NS(name='Town02',to_opendrive=lambda:geo.replace('</OpenDRIVE>',controllers+'</OpenDRIVE>'),
            get_waypoint=lambda loc,**kw:NS(road_id=5,lane_id=1,junction_id=-1,is_junction=False,lane_width=4.,s=1.,
                lane_type='Driving',transform=act.transform(loc.x,-self.plan.start['y_m'])))
    def get_spectator(self):return NS(set_transform=lambda _:None)
    def get_blueprint_library(self):return NS(find=sensor_fixture.Blueprint)
    def spawn_actor(self,bp,mount,attach_to):
        s=sensor_fixture.Sensor(self.base+len(self.sensors),bp,attach_to);s.get_world=lambda:self
        s.is_listening=False
        def listen(callback):s.callback=callback;s.is_listening=True
        def stop():s.is_listening=False
        s.listen=listen;s.stop=stop
        if self.bad=='parent' and bp.name.endswith('radar'):s.parent=self.lead
        if self.bad=='duplicate' and bp.name.endswith('radar'):s.id=self.sensors[-1].id
        if self.bad=='spec' and bp.name.endswith('rgb'):s.attributes['fov']='80'
        s.mount=mount;s.get_transform=lambda:mount
        self.sensors.append(s);return s
    def owner_advance(self):
        self.sw.sr_owner=True
        try:self.sw.tick()
        finally:self.sw.sr_owner=False
        self.frame=self.sw.frame
        return self.frame
    def tick(self,**kw):return self.owner_advance()
    def emit(self,plan):
        clock=SimulationClock(self.frame*.05,self.frame);p=self.plan.route.at(self.previous_progress)
        yaw=math.remainder(self.plan.start['yaw_rad'],2*math.pi)
        g,i=measurements(clock.frame,clock.timestamp_s,p,yaw)
        ego=EgoState(p,self.synthetic_speed,yaw,Stamp(Source.DERIVED,clock.timestamp_s,clock.frame,True))
        roi=plan.roi(plan.geometry[0],ego)
        color=self.color or {'Red':Signal.RED,'Yellow':Signal.YELLOW,'Green':Signal.GREEN}[self.actors[10].data['state']]
        pixel={Signal.RED:b'\0\0\xff\xff',Signal.GREEN:b'\0\xff\0\xff',Signal.YELLOW:b'\0\xff\xff\xff',Signal.UNKNOWN:b'\0\0\0\xff'}[color]
        payload=bytearray(1280*720*4)
        if roi:
            line=pixel*(roi[2]-roi[0])
            for y in range(roi[1],roi[3]):payload[(y*1280+roi[0])*4:(y*1280+roi[2])*4]=line
        class Radar(list):pass
        radar=Radar();radar.frame=clock.frame;radar.timestamp=clock.timestamp_s
        for s in self.sensors:
            if not s.is_alive or not hasattr(s,'callback'):continue
            if s.type_id.endswith('collision'):continue
            if s.type_id.endswith('gnss'):value=NS(frame=clock.frame,timestamp=clock.timestamp_s,latitude=g.latitude_deg,longitude=g.longitude_deg,altitude=g.altitude_m)
            elif s.type_id.endswith('imu'):value=NS(frame=clock.frame,timestamp=clock.timestamp_s,compass=i.compass_rad,accelerometer=NS(x=0.,y=0.,z=9.81),gyroscope=NS(x=0.,y=0.,z=0.))
            elif s.type_id.endswith('rgb'):value=NS(frame=clock.frame,timestamp=clock.timestamp_s,width=1280,height=720,fov=90.,raw_data=bytes(payload))
            else:value=radar
            s.callback(value)
    def position(self,progress):
        self.synthetic_speed=abs(progress-self.previous_progress)/.05;self.previous_progress=progress
        p=self.plan.route.at(progress);self.ego.x=p.x_m;self.ego.y=-p.y_m;self.ego.speed=self.synthetic_speed

API=NS(**{**vars(sr_fixture.API),**dict(VehicleControl=act.API.VehicleControl,LaneType=NS(Driving='Driving'))})

class Rig:
    def __init__(self,ego_id=112,base=117,session='offline-p1c-flow',bad=None,constructor=None):
        self.tmp=tempfile.TemporaryDirectory();self.out=Path(self.tmp.name);self.clock=SteadyDouble();self.clock.value=0.
        self.raw=Scene(ego_id,base);self.raw.bad=bad;self.plan=self.raw.plan;self.signals=signal_plan(ROOT,session)
        self.approval=signal_fixture.approval();self.approval.update(run_id=session,session_id=session,
            source_manifest={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in auth.source_paths(ROOT)})
        self.bus=Bus();self.closed=False;self.worker_stops=0;self.stops=[];self.worker_exit=None
        self.world=PacedWorld(self.raw,self.out);self.world.tick=lambda **kw:self.owner_tick()
        # Existing environment admission; only the external SR owner advances.
        found=self.raw.env.begin_phase_acquisition()
        while not found:found=self.raw.env.phase_advanced(self.raw.owner_advance())
        self.raw.owner_advance();self.raw.env.confirm_red()
        self.binding=ScenarioBinding(session,session,self.world.id,ego_id,self.plan.binding.config_sha256)
        lease=auth.Lease(580.,600.,self.clock)
        def authority(role,world=None):
            # Same production child manifest's serialized approval/binding fields.
            wire=json.dumps(dict(approval=self.approval,binding=asdict(self.binding)))
            obj=json.loads(wire)
            return auth.LiveAuthority(auth._SEAL,ROOT,obj['approval'],'3'*64,lease,role,ScenarioBinding(**obj['binding']),world)
        self.core=assemble_live_child(ROOT,authority('core'),_test_api=self.bus.api())
        def stop():self.worker_stops+=1;self.core.close();self.worker_exit=0
        def spawn(s,w,t):self.core.service.start();return WorkerHandle(s,w,t,lambda:True,lambda:self.worker_exit,stop,lambda _:self.worker_exit)
        worker=OwnedScenarioWorker(session,session+'-core',spawn,close_timeout_s=.2)
        self.peer=assemble_live_child(ROOT,authority('peer',self.world),worker=worker,_test_api=self.bus.api())
        for c in (self.core,self.peer):manual_start(c.guard);manual_start(c.io)
        self.phase=self.peer.phase;self.world.bind_diagnostic_phase(self.phase,PROFILE)
        self.phase.configure_startup(PROFILE)
        def pump(_):
            self.peer.io.pump_once();self.core.io.pump_once();self.core.service.process_once()
            self.core.io.pump_once();self.peer.io.pump_once();self.clock.advance(.00001)
        self.peer.io.wait=pump
        # Invoke the official runner factory, without replacing its sensor/session/actuator.
        scene=self.raw
        class Base:
            def _prepare_ego_vehicles(self,vs):self.ego_vehicles=[scene.ego]
        provider=NS(request_new_actors=lambda:[],get_world=lambda:self.world)
        self.registry={}
        cls=runner_type(Base,provider,NS(blackboard=NS(Blackboard=lambda:NS(ActorsWithController=self.registry))),API)
        runner=cls.__new__(cls);self.runner=runner
        runner.root=ROOT;runner.output=self.out;runner.approval=self.approval;runner.world=self.world
        runner.backend=Backend();runner.brake_only=False;runner.phase_diagnostic=True;runner.endpoint_prepared=self.plan
        runner.signal_plan=self.signals;runner.signal_environment=self.raw.env;runner.moving_lead_plan=None;runner.weather_gate=None
        runner.lifecycle=NS(record=lambda *a,**kw:None,call=lambda _,fn:fn());runner.manager=NS(stop_scenario=lambda:self.stops.append(True))
        opts=dict(backend='offline_remote',offline_backend_factory=lambda *a:self.peer.service,time_contract='sr_step_bound_v1',phase_contract=self.phase,phase_brake_profile=PROFILE)
        runner.phase_runtime=NS(bind=lambda *a,**kw:None,profile=PROFILE,child=self.peer,initial_ticks=NS(phase=None),session_options=lambda:opts,
            create_session=lambda *a,**kw:ScenarioSession(*a,**kw))
        context=patch('autonomy.adapters.scenario_runtime.BorrowedSensorLease',constructor) if constructor else __import__('contextlib').nullcontext()
        with context:
            runner._prepare_ego_vehicles([]);self.session=runner.project_session;self.loop=self.session.claim(scene.ego)
            self.registry[scene.ego.id]=NS(control_instance=NS(loop=self.loop))
            self.boundary=self.loop.boundary
            for _ in range(45):
                self.step()
                if self.loop.termination.request or self.boundary.normal_requests:break
    def owner_tick(self):
        # Real PacedWorld.tick contract; only native simulation advancement is doubled.
        return PacedWorld.tick(self.world)
    def step(self,progress=None):
        if progress is not None:self.raw.position(progress)
        else:self.raw.position(self.raw.previous_progress)
        if self.loop.lease:self.raw.emit(self.signals)
        command=self.loop.step()
        if self.loop.termination.result:
            raise AssertionError('TERMINATED_BEFORE_OWNER_TICK: '+repr(self.loop.termination.result))
        self.world.tick()
        if not self.loop.termination.result:self.boundary.confirm_previous(SimulationClock(self.raw.frame*.05,self.raw.frame))
        return command
    def close(self):
        if self.closed:return
        self.closed=True
        self.cleanup=self.loop.close();self.peer.close();self.core.close();self.world.close();self.raw.env.close()
        if __import__('os').environ.get('P1C_FLOW_EVIDENCE'):
            import shutil
            dest=Path(__import__('os').environ['P1C_FLOW_EVIDENCE'])/self.binding.session_id
            shutil.copytree(self.out,dest)
            (dest/'harness-result.json').write_text(json.dumps(dict(request=self.loop.termination.request,
                result=self.loop.termination.result,normal=self.boundary.normal_requests,
                cleanup=self.cleanup,signal_rows=self.boundary.signal_rows),default=str,indent=2),encoding='utf8')
        self.tmp.cleanup()

class FlowTests(unittest.TestCase):
    def test_01_original_failure_same_factory(self):
        path=ROOT/'results/analysis/2026-11-08-p1c-sensor-flow-fix/before/src/autonomy/adapters/scenario_sensors.py'
        spec=importlib.util.spec_from_file_location('autonomy.adapters._p1c_prior_sensors',path)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        r=Rig(session='offline-original-failure',constructor=module.BorrowedSensorLease)
        try:
            self.assertIn('Two distinct front sensors',r.loop.termination.request['reason'])
            self.assertEqual(0,r.boundary.normal_requests)
        finally:r.close()
    def test_02_complete_actual_profile_flow(self):
        r=Rig()
        try:
            self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            self.assertTrue(r.boundary.sensor_flow_brake_confirmed)
            self.assertEqual(1,r.boundary.normal_requests)
            self.assertEqual(0,r.raw.ego.commands[-1].throttle)
            # Continuous synthetic GNSS motion, actual provider estimates its speed.
            while r.raw.previous_progress<23.:
                r.step(min(23.,r.raw.previous_progress+.09))
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            for _ in range(23):r.step()
            self.assertTrue(r.boundary.red_stopped);self.assertFalse(r.boundary.normal_stop_candidate())
            while r.raw.actors[10].data['state']!='Green':
                c=r.step();self.assertEqual(0,c.throttle)
            r.raw.color=Signal.UNKNOWN;c=r.step();self.assertEqual(0,c.throttle)
            r.raw.color=Signal.GREEN;c=r.step();self.assertEqual(0,c.throttle)
            c=r.step();self.assertGreater(c.throttle,0.)
            while r.raw.previous_progress<r.plan.route.length-.2:
                r.step(min(r.plan.route.length-.2,r.raw.previous_progress+.05))
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            for _ in range(23):
                if r.boundary.normal_stop_candidate():break
                r.step()
            self.assertTrue(r.boundary.normal_stop_candidate())
            n=r.boundary.normal_requests
            r.loop.step();self.assertIsNone(r.loop.termination.result)
            r.world.tick();r.loop.step()
            self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.loop.termination.result['status'])
            self.assertTrue(r.loop.termination.result['brake_confirmed'])
            self.assertEqual(n,r.boundary.normal_confirmations)
            self.assertEqual([1]*n,list(r.core.service.endpoint.step_counts.values()))
            self.assertEqual(r.core.service.endpoint.step_counts,r.peer.service.tracker.consumed)
            acks=sum(x['event']=='consume_ack' for x in r.peer.io.phase.events)
            self.assertEqual(n*3,acks)
            self.assertIsNot(r.peer.service.signal_plan,r.core.service.endpoint.core.signal_owner.plan)
            self.assertEqual(r.signals.sha256,r.core.service.endpoint.core.signal_owner.plan.sha256)
            EVIDENCE.append(dict(kind='SYNTHETIC_FULL_P1C_PATH_NOT_ACTUAL',normal_requests=n,acks=acks,
                red_stopped=r.boundary.red_stopped,restarted=r.boundary.signal_restarted,endpoint=r.loop.termination.result,
                sensor_binding=r.loop.lease.signal_runtime_binding,manifest=r.loop.lease.sensor_manifest,
                signal_rows=r.boundary.signal_rows,normal_simulation_s=r.raw.frame*.05-r.loop.normal_start.timestamp_s))
        finally:r.close()
        self.assertTrue(all(not s.is_alive for s in r.raw.sensors));self.assertEqual(1,r.worker_stops)
        self.assertEqual('NOT_NEEDED',r.raw.env.confirm_restore()['status'])

    def test_03_distinct_runtime_ids_preserve_static_plan_and_callback_binding(self):
        for ego,base,session in ((212,217,'offline-binding-a'),(512,717,'offline-binding-b')):
            with self.subTest(session=session):
                r=Rig(ego,base,session)
                try:
                    self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                    lease=r.loop.lease;rgb,radar=lease.front.camera,lease.front.radar
                    self.assertEqual(str(ego),rgb.parent_ego_reference)
                    self.assertEqual(str(ego),radar.parent_ego_reference)
                    self.assertNotEqual(rgb.sensor_id,radar.sensor_id)
                    self.assertEqual(session+'-hero',r.signals.camera.parent_ego_reference)
                    self.assertEqual(r.signals.sha256,lease.signal_input.plan_sha256)
                    self.assertEqual(rgb.sensor_id,lease.signal_input.measurement.origin.sensor_id)
                    self.assertEqual(rgb.reference,lease.callbacks['rgb']['last']['config_reference'])
                    self.assertEqual(1,r.boundary.normal_requests)
                    self.assertTrue(r.boundary.sensor_flow_brake_confirmed)
                    self.assertEqual(1201,lease.front.association.record_capacity)
                finally:r.close()
                self.assertTrue(all(not s.is_alive for s in r.raw.sensors))

    def test_04_wrong_physical_parent_duplicate_and_spec_rejected_with_cleanup(self):
        for bad,reason in (('parent','SENSOR_PARENT_MISMATCH'),('duplicate','COMMON_SENSOR_IDENTITY_OR_DUPLICATE'),
                           ('spec','ACTUAL_SENSOR_ATTRIBUTE_MISMATCH')):
            with self.subTest(bad=bad):
                r=Rig(session='offline-reject-'+bad,bad=bad)
                try:
                    self.assertIn(reason,r.loop.termination.request['reason'])
                    self.assertEqual(0,r.boundary.normal_requests)
                finally:r.close()
                self.assertTrue(all(not s.is_alive for s in r.raw.sensors))

    def test_05_wrong_mount_plan_rejected_before_normal(self):
        from autonomy.adapters.scenario_sensors import front_specs
        def wrong(corners):
            out=front_specs(corners);out['rgb']=((1.7,0.,2.),out['rgb'][1]);return out
        with patch('autonomy.adapters.scenario_sensors.front_specs',wrong):
            r=Rig(session='offline-reject-mount')
        try:
            self.assertIn('P1C_CAMERA_BODY_STATIC_BINDING',r.loop.termination.request['reason'])
            self.assertEqual(0,r.boundary.normal_requests)
        finally:r.close()

    def test_06_previous_session_or_world_rejected(self):
        r=Rig(session='offline-scope-read')
        try:
            original=r.phase.binding
            for changes in ({'session_id':'old-session'},{'world_id':999}):
                r.phase.binding=replace(original,**changes)
                with self.assertRaisesRegex(RuntimeError,'COMMON_SENSOR_'):
                    r.loop.lease.read(SimulationClock(r.raw.frame*.05,r.raw.frame))
            r.phase.binding=original
        finally:r.close()

    def test_07_wrong_packet_source_aborts_and_never_resumes(self):
        r=Rig(session='offline-source-fault')
        try:
            r.raw.emit(r.signals);lease=r.loop.lease
            rows=[lease.front_queue.get_nowait() for _ in range(2)]
            for kind,p in rows:
                if kind=='rgb':p=replace(p,packet=replace(p.packet,stamp=replace(p.packet.stamp,source=Source.GROUND_TRUTH)))
                lease.front_queue.put_nowait((kind,p))
            before=len(r.core.service.endpoint.step_counts)
            r.loop.step()
            self.assertIsNotNone(r.loop.termination.request)
            self.assertTrue(r.phase.guard.fault.is_set())
            self.assertEqual(before,len(r.core.service.endpoint.step_counts))
            for _ in range(2):self.assertEqual(0,r.loop.step().throttle)
            self.assertEqual(before,len(r.core.service.endpoint.step_counts))
        finally:r.close()

    def test_08_positive_before_first_remote_readback_is_blocked(self):
        r=Rig(session='offline-pre-readback')
        try:
            r.boundary.sensor_flow_brake_confirmed=False;n=len(r.raw.ego.commands)
            with self.assertRaisesRegex(ValueError,'P1C_FIRST_REMOTE_BRAKE_REQUIRED'):
                r.boundary.step(NS(throttle=.1,brake=0.),None,None,SimulationClock(r.raw.frame*.05,r.raw.frame),{},ready=True)
            self.assertEqual(n,len(r.raw.ego.commands))
        finally:r.close()

if __name__=='__main__':unittest.main()
