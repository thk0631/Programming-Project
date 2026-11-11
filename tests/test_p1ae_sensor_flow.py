"""P1A10/P1E current official factory-to-terminal flow, external doubles only.

The World, prescribed positions, raw sensor measurements, detector and in-memory
transport are synthetic. Production factory, collector, codec, remote core,
Controller, actuation and terminal owners run unchanged. Not physics or DDS PASS.
No approval file, actual Run, Client/RPC, participant or process is created.
"""
from dataclasses import asdict, replace
import hashlib, json, math, os, shutil, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

import test_p1c_sensor_flow as common
import test_scenario_actuation as act
import test_scenario_hook as sensors
import test_scenario_endpoint_live_entry as endpoint_fixture
import test_scenario_moving_lead_live_entry as moving_fixture
import test_scenario_runtime as sr
from test_m2_localization import measurements
from test_scenario_backend import SteadyDouble
from test_scenario_dds import Bus, manual_start
from autonomy.adapters import scenario_live3_authority as auth
from autonomy.adapters.scenario_live3_process import assemble_live_child
from autonomy.adapters.scenario_runtime import PacedWorld, runner_type
from autonomy.adapters.scenario_session import ScenarioSession
from autonomy.adapters.scenario_worker import OwnedScenarioWorker, WorkerHandle
from autonomy.scenario_endpoint import PROFILE as ENDPOINT, load_prepared_endpoint
from autonomy.scenario_moving_lead import PROFILE as MOVING, load_moving_lead
from autonomy.ros2_contract import ScenarioBinding
from autonomy.sensor_contract import SimulationClock
from autonomy.types import Source
from autonomy.m3_vehicle_detection import DetectionBatch, RawDetection

ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=[]
FRONT=2.439901828765869
REAR=2.45248

class Backend(sensors.Backend):
    def __init__(self,moving):self.moving=moving;self.kind='car';self.calls=0
    def detect(self,image,*,phase_wait=None):
        if phase_wait:phase_wait.check()
        self.calls+=1
        detections=() if not self.moving or self.kind=='missing' else (RawDetection((0,0,1280,720),self.kind,.99,2 if self.kind=='car' else 28),)
        return DetectionBatch('SUCCESS',image.origin,self.metadata,detections,True)

class Scene(act.World):
    evidence_source='EXTERNAL_CARLA_API_DOUBLE'
    spawn_actor=common.Scene.spawn_actor
    get_actor=common.Scene.get_actor
    get_snapshot=common.Scene.get_snapshot
    get_blueprint_library=common.Scene.get_blueprint_library
    get_spectator=common.Scene.get_spectator
    def __init__(self,moving,bad=None):
        super().__init__();self.frame=20;self.ego.id=112;self.lead.id=113;self.base=117
        self.bad=bad;self.actors={};self.progress=0.;self.synthetic_speed=0.;self.lead_progress=0.
        self.moving=moving
        self.plan=load_moving_lead(ROOT,live=True) if moving else load_prepared_endpoint(ROOT,profile=ENDPOINT,live=True)
        self.route=self.plan.route
        self.heading=math.atan2(self.route.points[1].y_m-self.route.points[0].y_m,self.route.points[1].x_m-self.route.points[0].x_m)
        if moving:
            start=self.plan.layout['actors']['lead'];p=self.route.points[0]
            self.lead_progress=math.hypot(start['carla_x_m']-p.x_m,-start['carla_y_m']-p.y_m)
        else:
            p=self.plan.stationary_actor;q=self.route.points[0]
            self.lead_progress=math.hypot(p['x_m']-q.x_m,p['y_m']-q.y_m)
        for actor in (self.ego,self.lead):
            actor.z=0.
            def pose(actor=actor):
                t=act.transform(actor.x,actor.y);t.location=sr.Vector(x=actor.x,y=actor.y,z=0.)
                t.rotation.yaw=-math.degrees(self.heading)
                t.get_forward_vector=lambda:NS(x=math.cos(self.heading),y=-math.sin(self.heading),z=0.)
                return t
            actor.get_transform=pose
            def vertices(pose):
                yaw=math.radians(pose.rotation.yaw)
                return [NS(x=pose.location.x+x*math.cos(yaw)-y*math.sin(yaw),y=pose.location.y+x*math.sin(yaw)+y*math.cos(yaw),z=z)
                        for x in (-REAR,FRONT) for y in (-.91836,.91836) for z in (0.,1.49)]
            actor.bounding_box=NS(get_world_vertices=vertices,get_local_vertices=lambda:[NS(x=x,y=y,z=z)
                for x in (-REAR,FRONT) for y in (-.91836,.91836) for z in (0.,1.49)])
        self.position(0.,self.lead_progress)
        self.ego.speed=self.lead.speed=0.;self.synthetic_speed=0.
    def get_map(self):
        return NS(name='Town02',to_opendrive=lambda:sensors.World().get_map().to_opendrive(),
            get_waypoint=lambda loc,**kw:NS(road_id=12,lane_id=-1,junction_id=-1,is_junction=False,lane_width=3.5,
                lane_type='Driving',transform=act.transform(loc.x,loc.y)))
    def position(self,progress,lead_progress=None):
        if lead_progress is None:lead_progress=self.lead_progress
        self.synthetic_speed=abs(progress-self.progress)/.05
        self.ego.speed=self.synthetic_speed;self.lead.speed=abs(lead_progress-self.lead_progress)/.05
        self.progress=progress;self.lead_progress=lead_progress
        # Prescribed external motion is intentionally NOT a vehicle dynamics model.
        origin=self.route.points[0]
        for actor,d in ((self.ego,progress),(self.lead,lead_progress)):
            actor.x=origin.x_m+d*math.cos(self.heading);actor.y=-(origin.y_m+d*math.sin(self.heading))
    def tick(self,**kw):self.frame+=1;return self.frame
    def emit(self):
        clock=SimulationClock(self.frame*.05,self.frame)
        p=self.route.at(self.progress);g,i=measurements(clock.frame,clock.timestamp_s,p,self.heading)
        class Radar(list):pass
        # Convert independently prescribed bumper geometry to synthetic RAW range.
        # Lead selection is never injected; the production projection/association runs.
        gap=self.lead_progress-self.progress-FRONT-REAR
        radar=Radar([NS(depth=max(.01,gap-.05+n*.001),azimuth=0.,altitude=0.,velocity=self.lead.speed-self.ego.speed)
                     for n in range(8)] if self.moving else [])
        radar.frame=clock.frame;radar.timestamp=clock.timestamp_s
        for sensor in self.sensors:
            if not sensor.is_alive or not hasattr(sensor,'callback') or sensor.type_id.endswith('collision'):continue
            if sensor.type_id.endswith('gnss'):value=NS(frame=clock.frame,timestamp=clock.timestamp_s,latitude=g.latitude_deg,longitude=g.longitude_deg,altitude=g.altitude_m)
            elif sensor.type_id.endswith('imu'):value=NS(frame=clock.frame,timestamp=clock.timestamp_s,compass=i.compass_rad,accelerometer=NS(x=0.,y=0.,z=9.81),gyroscope=NS(x=0.,y=0.,z=0.))
            elif sensor.type_id.endswith('rgb'):value=NS(frame=clock.frame,timestamp=clock.timestamp_s,width=1280,height=720,fov=90.,raw_data=bytes(1280*720*4))
            else:value=radar
            sensor.callback(value)

class Rig:
    def __init__(self,*,moving=False,label='flow',bad=None):
        self.tmp=tempfile.TemporaryDirectory();self.out=Path(self.tmp.name)
        self.clock=SteadyDouble();self.clock.value=0.;self.raw=Scene(moving,bad);self.plan=self.raw.plan
        self.profile=MOVING if moving else ENDPOINT;self.moving=moving;session='offline-p1ae-'+label
        self.backend=Backend(moving);self.bus=Bus();self.closed=False;self.stops=[];self.worker_stops=0;self.worker_exit=None
        self.approval=(moving_fixture if moving else endpoint_fixture).approval()
        self.approval.update(run_id=session,session_id=session,source_manifest={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in auth.source_paths(ROOT)})
        self.world=PacedWorld(self.raw,self.out)
        digest=self.plan.sha256 if moving else self.plan.binding.config_sha256
        self.binding=ScenarioBinding(session,session,self.world.id,self.raw.ego.id,digest)
        lease=auth.Lease(580.,600.,self.clock)
        def authority(role,world=None):
            obj=json.loads(json.dumps(dict(approval=self.approval,binding=asdict(self.binding))))
            return auth.LiveAuthority(auth._SEAL,ROOT,obj['approval'],'3'*64,lease,role,ScenarioBinding(**obj['binding']),world)
        self.core=assemble_live_child(ROOT,authority('core'),_test_api=self.bus.api())
        self.controller_calls=[]
        controller=self.core.service.endpoint.core.follow.controller;original_step=controller.step
        def traced_step(ego,target,dt):
            self.controller_calls.append(dict(frame=ego.stamp.frame,target=asdict(target)))
            return original_step(ego,target,dt)
        controller.step=traced_step
        def stop():self.worker_stops+=1;self.core.close();self.worker_exit=0
        def spawn(s,w,t):self.core.service.start();return WorkerHandle(s,w,t,lambda:True,lambda:self.worker_exit,stop,lambda _:self.worker_exit)
        worker=OwnedScenarioWorker(session,session+'-core',spawn,close_timeout_s=.2)
        self.peer=assemble_live_child(ROOT,authority('peer',self.world),worker=worker,_test_api=self.bus.api())
        for child in (self.core,self.peer):manual_start(child.guard);manual_start(child.io)
        self.phase=self.peer.phase;self.world.bind_diagnostic_phase(self.phase,self.profile);self.phase.configure_startup(self.profile)
        def pump(_):
            self.peer.io.pump_once();self.core.io.pump_once();self.core.service.process_once()
            self.core.io.pump_once();self.peer.io.pump_once();self.clock.advance(.00001)
        self.peer.io.wait=pump
        scene=self.raw
        class Base:
            def _prepare_ego_vehicles(self,vs):self.ego_vehicles=[scene.ego]
        self.parameters={};self.releases=[]
        def update(values):self.parameters.update(values);self.releases.append(dict(values))
        provider=NS(request_new_actors=lambda:[],get_world=lambda:self.world,
            get_actors=lambda:[(a.id,a) for a in scene.get_actors()],
            update_osc_global_params=update,get_osc_global_param_value=lambda key:self.parameters.get(key,0))
        self.registry={}
        cls=runner_type(Base,provider,NS(blackboard=NS(Blackboard=lambda:NS(ActorsWithController=self.registry))),common.API)
        runner=cls.__new__(cls);self.runner=runner
        runner.root=ROOT;runner.output=self.out;runner.approval=self.approval;runner.world=self.world;runner.backend=self.backend
        runner.brake_only=False;runner.phase_diagnostic=True;runner.endpoint_prepared=None if moving else self.plan
        runner.signal_plan=None;runner.signal_environment=None;runner.moving_lead_plan=self.plan if moving else None;runner.weather_gate=None
        runner.lifecycle=NS(record=lambda *a,**kw:None,call=lambda _,fn:fn());runner.manager=NS(stop_scenario=lambda:self.stops.append(True))
        opts=dict(backend='offline_remote',offline_backend_factory=lambda *a:self.peer.service,time_contract='sr_step_bound_v1',phase_contract=self.phase,phase_brake_profile=self.profile)
        runner.phase_runtime=NS(bind=lambda *a,**kw:None,profile=self.profile,child=self.peer,initial_ticks=NS(phase=None),session_options=lambda:opts,create_session=lambda *a,**kw:ScenarioSession(*a,**kw))
        runner._prepare_ego_vehicles([]);self.session=runner.project_session;self.loop=self.session.claim(scene.ego)
        self.registry[scene.ego.id]=NS(control_instance=NS(loop=self.loop));self.boundary=self.loop.boundary
        for _ in range(45):
            self.step()
            if self.loop.termination.request or self.boundary.normal_requests:break
    def step(self,progress=None,lead_progress=None):
        self.raw.position(self.raw.progress if progress is None else progress,lead_progress)
        if self.loop.lease:self.raw.emit()
        # Official SR ParameterRef is an external parser seam, not movement logic.
        with patch.dict('sys.modules',{'srunner.tools.openscenario_parser':NS(ParameterRef=lambda value:int(value))}):command=self.loop.step()
        if self.loop.termination.result:raise AssertionError('EARLY_TERMINATION: '+repr(self.loop.termination.result))
        self.world.tick()
        self.boundary.confirm_previous(SimulationClock(self.raw.frame*.05,self.raw.frame))
        return command
    def terminal(self):
        self.loop.step();assert self.loop.termination.result is None
        self.world.tick();self.loop.step()
        return self.loop.termination.result
    def close(self):
        if self.closed:return
        self.closed=True;self.cleanup=self.loop.close();self.peer.close();self.core.close();self.world.close()
        if os.environ.get('P1AE_FLOW_EVIDENCE'):
            dest=Path(os.environ['P1AE_FLOW_EVIDENCE'])/self.binding.session_id
            shutil.copytree(self.out,dest)
            (dest/'synthetic-transport.json').write_text(json.dumps(dict(scope='IN_MEMORY_ROS_API_DOUBLE_NOT_ACTUAL_DDS',
                messages=self.bus.sent,controller_calls=self.controller_calls,peer_phase=self.peer.io.phase.events,
                core_phase=self.core.io.phase.events),default=str,indent=2),encoding='utf8')
            (dest/'harness-result.json').write_text(json.dumps(dict(scope='SYNTHETIC_EXTERNAL_INPUTS_NOT_ACTUAL',
                request=self.loop.termination.request,result=self.loop.termination.result,normal=self.boundary.normal_requests,
                cleanup=self.cleanup,worker_stops=self.worker_stops,worker_exit=self.worker_exit,
                sensors_destroyed=all(not s.is_alive for s in self.raw.sensors),borrowed_actors_alive=self.raw.ego.is_alive and self.raw.lead.is_alive,
                movement_parameter_releases=self.releases),default=str,indent=2),encoding='utf8')
        self.tmp.cleanup()

class FlowTests(unittest.TestCase):
    def assert_running(self,r):self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
    def assert_counts(self,r):
        n=r.boundary.normal_requests;acks=sum(e['event']=='consume_ack' for e in r.peer.io.phase.events)
        self.assertEqual(n,r.boundary.normal_confirmations)
        self.assertEqual([1]*n,list(r.core.service.endpoint.step_counts.values()))
        self.assertEqual(n,len(r.controller_calls))
        self.assertEqual(n,len({v['frame'] for v in r.controller_calls}))
        self.assertEqual(r.core.service.endpoint.step_counts,r.peer.service.tracker.consumed)
        self.assertEqual(n*3,acks)
        self.assertTrue(r.loop.termination.result['brake_confirmed'])
        self.assertEqual(0,r.raw.ego.commands[-1].throttle);self.assertEqual(1,r.raw.ego.commands[-1].brake)
        EVIDENCE.append(dict(profile=r.profile,scope='SYNTHETIC_FACTORY_CALLBACK_CODEC_CORE_APPLY_READBACK_ACK_TERMINAL',
            requests=n,controller_steps=n,consumes=n,normal_applies=n,readbacks=n,acks=acks,terminal=r.loop.termination.result,
            sensor_manifest=r.loop.lease.sensor_manifest,requested_speed_mps=r.plan.config['requested_speed_mps'],
            progress_m=r.raw.progress,normal_simulation_s=r.raw.frame*.05-r.loop.normal_start.timestamp_s,
            movement_parameter_releases=r.releases,actual='NOT_RUN'))
    def assert_clean(self,r):
        self.assertTrue(all(not s.is_alive for s in r.raw.sensors));self.assertTrue(r.raw.ego.is_alive and r.raw.lead.is_alive)
        self.assertEqual(1,r.worker_stops);self.assertEqual(0,r.worker_exit)
    def test_01_official_factories_reach_first_remote_request(self):
        for moving in (False,True):
            with self.subTest(moving=moving):
                r=Rig(moving=moving,label='first-'+str(moving))
                try:
                    self.assert_running(r);self.assertEqual(1,r.boundary.normal_requests)
                    self.assertEqual(10/3.6,r.plan.config['requested_speed_mps'])
                    self.assertEqual(4,len(r.loop.lease.sensor_manifest))
                finally:r.close()
                self.assert_clean(r)
    def test_02_p1a10_endpoint_full_flow(self):
        r=Rig(label='endpoint-complete')
        try:
            self.assert_running(r)
            while r.raw.progress<r.plan.route.length-.2:
                r.step(min(r.plan.route.length-.2,r.raw.progress+.1));self.assert_running(r)
            for _ in range(23):
                if r.boundary.normal_stop_candidate():break
                r.step();self.assert_running(r)
            self.assertTrue(r.boundary.normal_stop_candidate())
            self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.terminal()['status']);self.assert_counts(r)
        finally:r.close()
        self.assert_clean(r)
    def test_03_p1e_moving_slow_stop_fresh_restart_full_flow(self):
        r=Rig(moving=True,label='moving-complete')
        try:
            self.assert_running(r)
            for _ in range(40):r.step(r.raw.progress+.075,r.raw.lead_progress+.1);self.assert_running(r)
            while r.raw.lead_progress-r.raw.progress-FRONT-REAR>2.95+1e-8:
                gap=r.raw.lead_progress-r.raw.progress-FRONT-REAR
                delta=min(.075,gap-2.95)
                r.step(r.raw.progress+.025+delta,r.raw.lead_progress+.025);self.assert_running(r)
            for _ in range(25):r.step();self.assert_running(r)
            self.assertTrue(r.boundary.trial.stopped,r.boundary.trial.summary())
            self.assertTrue(r.core.service.endpoint.core.moving_lead_hold.holding)
            # Leader departs first. Do not prescribe an Ego speed above the
            # still-small requested target and mislabel braking a failure.
            for _ in range(20):r.step(r.raw.progress,r.raw.lead_progress+.075);self.assert_running(r)
            self.assertTrue(r.boundary.trial.departure,r.boundary.trial.summary())
            for _ in range(45):
                if r.boundary.normal_stop_candidate():break
                r.step(r.raw.progress+.05,r.raw.lead_progress+.075);self.assert_running(r)
            self.assertTrue(r.boundary.normal_stop_candidate(),r.boundary.trial.summary())
            self.assertEqual('MOVING_LEAD_COMPLETE',r.terminal()['status']);self.assert_counts(r)
            self.assertEqual([{'projectMovingLeadActive':1}],r.releases)
        finally:r.close()
        self.assert_clean(r)

    def assert_fault_no_resume(self,r,n):
        self.assertIsNotNone(r.loop.termination.request)
        self.assertTrue(r.phase.guard.fault.is_set())
        self.assertEqual(n,len(r.controller_calls))
        for _ in range(2):self.assertEqual(0.,r.loop.step().throttle)
        self.assertEqual(n,len(r.controller_calls))
        self.assertFalse(r.boundary.normal_stop_candidate())

    def test_04_wrong_ego_parent_rejected_before_first_normal_both_profiles(self):
        for moving in (False,True):
            with self.subTest(moving=moving):
                r=Rig(moving=moving,label='bad-parent-'+str(moving),bad='parent')
                try:
                    self.assertIn('SENSOR_PARENT_MISMATCH',r.loop.termination.request['reason'])
                    self.assertEqual(0,r.boundary.normal_requests);self.assertEqual([],r.controller_calls)
                finally:r.close()
                self.assertTrue(all(not s.is_alive for s in r.raw.sensors))

    def test_05_p1e_stale_invalid_source_duplicate_and_scope_latch_before_core(self):
        for kind in ('stale','source','duplicate','world','session'):
            with self.subTest(kind=kind):
                r=Rig(moving=True,label='packet-'+kind)
                try:
                    self.assert_running(r);r.raw.emit();lease=r.loop.lease
                    if kind=='world':next(s for s in lease.owned if s.type_id.endswith('radar')).get_world=lambda:NS(id=999)
                    elif kind=='session':lease.session_id+='-wrong'
                    else:
                        rows=[lease.front_queue.get_nowait() for _ in range(2)]
                        for k,p in rows:
                            if k=='rgb' and kind in ('stale','source'):
                                stamp=replace(p.packet.stamp,**({'source':Source.GROUND_TRUTH} if kind=='source' else
                                    {'frame':p.packet.stamp.frame-1,'timestamp_s':p.packet.stamp.timestamp_s-.05}))
                                p=replace(p,packet=replace(p.packet,stamp=stamp))
                            lease.front_queue.put_nowait((k,p))
                            if k=='rgb' and kind=='duplicate':lease.front_queue.put_nowait((k,p))
                    n=len(r.controller_calls);r.loop.step();self.assert_fault_no_resume(r,n)
                finally:r.close()
                self.assert_clean(r)

    def test_06_p1e_missing_or_wrong_class_does_not_become_clear_or_restart(self):
        for kind in ('missing','suitcase'):
            with self.subTest(kind=kind):
                r=Rig(moving=True,label='detection-'+kind)
                try:
                    self.assert_running(r);r.backend.kind=kind
                    # Existing stride2 can reuse only its original still-valid observation.
                    for _ in range(2):
                        r.raw.position(r.raw.progress);r.raw.emit();n=len(r.controller_calls)
                        command=r.loop.step()
                        if r.loop.termination.request:break
                        r.world.tick();r.boundary.confirm_previous(SimulationClock(r.raw.frame*.05,r.raw.frame))
                    self.assertEqual(0.,command.throttle)
                    self.assertIn('READINESS_LOST_AFTER_START',r.loop.termination.request['reason'])
                    self.assertFalse(r.loop.lease.front.latest.observation.exists)
                    self.assert_fault_no_resume(r,n)
                finally:r.close()
                self.assert_clean(r)

    def test_07_p1e_reused_sensor_ids_from_previous_session_packet_rejected(self):
        old=Rig(moving=True,label='old-session')
        try:
            old.raw.emit();rows=[old.loop.lease.front_queue.get_nowait() for _ in range(2)]
            old_rgb=next(p for k,p in rows if k=='rgb')
        finally:old.close()
        r=Rig(moving=True,label='new-session')
        try:
            self.assertEqual(old_rgb.binding.actor_id,r.loop.lease.sensor_bindings['rgb'].actor_id)
            r.raw.emit();rows=[r.loop.lease.front_queue.get_nowait() for _ in range(2)]
            for k,p in rows:r.loop.lease.front_queue.put_nowait((k,old_rgb if k=='rgb' else p))
            n=len(r.controller_calls);r.loop.step();self.assert_fault_no_resume(r,n)
        finally:r.close()
        self.assert_clean(r)

    def test_08_readback_failure_withholds_end_ack_and_never_resumes(self):
        for moving in (False,True):
            with self.subTest(moving=moving):
                r=Rig(moving=moving,label='readback-'+str(moving))
                try:
                    self.assert_running(r);r.raw.emit();r.loop.step();r.world.tick()
                    n=len(r.controller_calls);acks=sum(e['event']=='consume_ack' for e in r.peer.io.phase.events)
                    confirmed=r.boundary.normal_confirmations
                    with patch.object(r.raw.ego,'get_control',side_effect=RuntimeError('EXTERNAL_READBACK_UNAVAILABLE')):r.loop.step()
                    self.assertEqual(acks,sum(e['event']=='consume_ack' for e in r.peer.io.phase.events))
                    self.assertEqual(confirmed,r.boundary.normal_confirmations)
                    self.assertTrue(r.boundary.readback_errors);self.assert_fault_no_resume(r,n)
                finally:r.close()
                self.assert_clean(r)

    def test_09_sensor_fault_owner_tick_brake_confirmation_then_owned_cleanup(self):
        for moving in (False,True):
            with self.subTest(moving=moving):
                r=Rig(moving=moving,label='abort-confirm-'+str(moving))
                try:
                    self.assert_running(r);r.raw.emit();lease=r.loop.lease
                    next(s for s in lease.owned if s.type_id.endswith('radar')).parent=r.raw.lead
                    n=len(r.controller_calls);r.loop.step()
                    self.assertIsNotNone(r.loop.termination.request);self.assertTrue(r.phase.guard.fault.is_set())
                    self.assertEqual(n,len(r.controller_calls))
                    # The existing SR owner gets exactly one recovery tick,
                    # before another loop call asks for terminal readback.
                    before=r.raw.frame;r.world.tick();r.loop.step()
                    self.assertEqual(before+1,r.raw.frame)
                    self.assertTrue(r.loop.termination.result['brake_confirmed'])
                    self.assertNotIn(r.loop.termination.result['status'],('ENDPOINT_STOP_CANDIDATE','MOVING_LEAD_COMPLETE'))
                    self.assertEqual(n,len(r.controller_calls))
                    self.assertEqual(0.,r.raw.ego.commands[-1].throttle);self.assertEqual(1.,r.raw.ego.commands[-1].brake)
                    for _ in range(2):self.assertEqual(0.,r.loop.step().throttle)
                    self.assertEqual(n,len(r.controller_calls))
                finally:r.close()
                self.assert_clean(r)

if __name__=='__main__':unittest.main()
