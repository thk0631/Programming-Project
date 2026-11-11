"""Selected operating path; external sensor renderer/plant/World/Bus are synthetic."""
import json,math,os,unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import numpy as np
import carla
import test_p1ae_sensor_flow as flow
import test_f01_live_entry as entry
import test_f01_observation as obs
from autonomy.scenario_pedestrian_resume import load,geometry
from autonomy.pedestrian_resume import PROFILE
from autonomy.adapters.scenario_observation import POLICY
from autonomy.adapters.restart_depth import rotation
from autonomy.m3_vehicle_detection import DetectionBatch,RawDetection
from autonomy.sensor_contract import SimulationClock
from test_m2_localization import measurements

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/analysis/2026-11-10-f01-resume20'

class Scene(flow.act.World):
    evidence_source='EXTERNAL_CARLA_API_DOUBLE'
    get_settings=flow.act.World.get_settings
    get_blueprint_library=flow.common.Scene.get_blueprint_library
    def __init__(self,moving=False,bad=None):
        self.frame=20;self.base=117;self.bad=bad;self.sensors=[];self.actors={}
        self.plan=load(ROOT);self.route=self.plan.route;self.heading=self.plan.start['yaw_rad']
        self.progress=0.;self.synthetic_speed=0.;self.lead_progress=0.;self.views=[];self.sensor_lateral=-3.5
        self.person_visible=True;self.depth_invalid=False;self.person_confidence=.99;self.clipped=False
        self.ego=flow.act.Vehicle(self,112,0.,'hero');self.walker=flow.act.Vehicle(self,114,0.,entry.ROLE)
        self.walker.type_id='walker.pedestrian.0001';self.walker_z=.93
        self.actors={112:self.ego,114:self.walker}
        self.ego.get_transform=lambda:carla.Transform(carla.Location(x=self.ego.x,y=self.ego.y,z=0.),carla.Rotation(yaw=-math.degrees(self.heading)))
        self.ego.get_velocity=lambda:carla.Vector3D(x=self.ego.speed*math.cos(self.heading),y=-self.ego.speed*math.sin(self.heading))
        self.ego.bounding_box=NS(get_world_vertices=lambda t:[t.transform(carla.Location(x=x,y=y,z=z)) for x in (-2.45248,2.439901828765869) for y in (-.91836,.91836) for z in (0.,1.49)],
            get_local_vertices=lambda:[carla.Location(x=x,y=y,z=z) for x in (-2.45248,2.439901828765869) for y in (-.91836,.91836) for z in (0.,1.49)])
        self.walker.get_transform=lambda:carla.Transform(carla.Location(x=self.walker.x,y=self.walker.y,z=self.walker_z),carla.Rotation(yaw=90.))
        self.walker.get_velocity=lambda:carla.Vector3D()
        self.walker.bounding_box=NS(get_world_vertices=lambda t:[t.transform(carla.Location(x=x,y=y,z=z)) for x in (-.25,.25) for y in (-.25,.25) for z in (-.93,.93)])
        self.walk(-3.5);self.position(0.)
        c=self.plan.config;self.R=rotation(*c['depth_rotation']);self.mount=np.array(c['depth_xyz'])
        v,u=np.indices((c['depth_height'],c['depth_width']));f=c['depth_width']/2/math.tan(math.radians(c['depth_fov']/2))
        self.rays=np.stack((np.ones_like(u),(u-c['depth_width']/2)/f,-(v-c['depth_height']/2)/f),axis=-1)@self.R.T
        self.rays.setflags(write=False)

    def position(self,p,lead_progress=None):
        self.synthetic_speed=abs(p-self.progress)/.05;self.progress=p;self.ego.speed=self.synthetic_speed
        start=self.route.points[0];self.ego.x=start.x_m+p*math.cos(self.heading);self.ego.y=-(start.y_m+p*math.sin(self.heading))
    def walk(self,lateral):
        p=entry.point(self.plan,lateral);self.walker.x=p['x'];self.walker.y=p['y'];self.walker_lateral=lateral
    def get_actors(self):return entry.Actors(list(self.actors.values()))
    def get_actor(self,i):return self.actors.get(i) or next((s for s in self.sensors if s.id==i),None)
    def get_snapshot(self):return NS(frame=self.frame,timestamp=NS(elapsed_seconds=self.frame*.05),find=self.get_actor)
    def get_spectator(self):return NS(set_transform=lambda v:self.views.append(v))
    def get_map(self):
        def wp(loc,**kwargs):
            start=self.route.points[0];s=(loc.x-start.x_m)*math.cos(self.heading)+(-loc.y-start.y_m)*math.sin(self.heading)
            center=self.route.at(s);lateral=-(loc.x-center.x_m)*math.sin(self.heading)+(-loc.y-center.y_m)*math.cos(self.heading)
            lane=-3 if lateral< -2.3 else 3 if lateral>6.3 else -1 if lateral<2 else 1
            return NS(road_id=12,lane_id=lane,is_junction=False,lane_width=4.,transform=carla.Transform(carla.Location(x=center.x_m,y=-center.y_m),carla.Rotation(yaw=-math.degrees(self.heading))))
        return NS(name='Town02',to_opendrive=lambda:flow.sensors.World().get_map().to_opendrive(),get_waypoint=wp)
    def spawn_actor(self,bp,mount,attach_to):
        s=flow.common.Scene.spawn_actor(self,bp,mount,attach_to)
        def pose():
            t=attach_to.get_transform();pos=t.transform(carla.Location(x=mount.location.x,y=mount.location.y,z=mount.location.z))
            return carla.Transform(pos,carla.Rotation(pitch=mount.rotation.pitch,yaw=t.rotation.yaw+mount.rotation.yaw,roll=mount.rotation.roll))
        s.get_transform=pose;return s
    def tick(self,**kw):self.frame+=1;return self.frame

    def render(self):
        # Independent synthetic sensor geometry. No operating producer reads actors.
        x=44.-self.progress;y=-self.sensor_lateral;lo=np.array([x-.25,y-.25,0.]);hi=np.array([x+.25,y+.25,1.8])
        with np.errstate(divide='ignore',invalid='ignore'):
            ground=-self.mount[2]/self.rays[:,:,2]
            a=(lo-self.mount)/self.rays;b=(hi-self.mount)/self.rays
            near=np.minimum(a,b).max(axis=2);far=np.maximum(a,b).min(axis=2)
        ground=np.where(ground>0,ground,1000.)
        hit=(near>0)&(far>=near)&self.person_visible
        depth=np.minimum(ground,np.where(hit,near,1000.))
        if self.depth_invalid:depth[:]=1000.
        value=np.rint(np.clip(depth,0,1000)/1000*16777215).astype(np.uint32)
        data=np.stack(((value>>16)&255,(value>>8)&255,value&255,np.full_like(value,255)),axis=-1).astype(np.uint8).tobytes()
        corners=np.array([[a,b,z] for a in (x-.25,x+.25) for b in (y-.25,y+.25) for z in (0.,1.8)])-np.array([1.5,0.,2.0])
        self.box=None
        if self.person_visible and (corners[:,0]>.1).all():
            u=640+640*corners[:,1]/corners[:,0];v=360-640*corners[:,2]/corners[:,0]
            box=(float(u.min()),float(v.min()),float(u.max()),float(v.max()))
            if 0<box[0]<box[2]<1280 and 0<box[1]<box[3]<720:self.box=box
        return data

    def emit(self):
        clock=SimulationClock(self.frame*.05,self.frame);p=self.route.at(self.progress)
        g,i=measurements(clock.frame,clock.timestamp_s,p,self.heading);payload=self.render()
        class Radar(list):pass
        radar=Radar();radar.frame=clock.frame;radar.timestamp=clock.timestamp_s
        x=44.-self.progress-2.54;y=-self.sensor_lateral
        if self.person_visible and x>0 and abs(math.atan2(y,x))<math.radians(15):
            radar.append(NS(depth=math.hypot(x,y),azimuth=math.atan2(y,x),altitude=0.,velocity=-self.synthetic_speed))
        for s in self.sensors:
            if not s.is_alive or not hasattr(s,'callback') or s.type_id.endswith('collision'):continue
            if s.type_id.endswith('gnss'):v=NS(frame=self.frame,timestamp=clock.timestamp_s,latitude=g.latitude_deg,longitude=g.longitude_deg,altitude=g.altitude_m)
            elif s.type_id.endswith('imu'):v=NS(frame=self.frame,timestamp=clock.timestamp_s,compass=i.compass_rad,accelerometer=NS(x=0.,y=0.,z=9.81),gyroscope=NS(x=0.,y=0.,z=0.))
            elif s.type_id.endswith('rgb'):v=NS(frame=self.frame,timestamp=clock.timestamp_s,width=1280,height=720,fov=90.,raw_data=bytes(1280*720*4))
            elif s.type_id.endswith('depth'):v=NS(frame=self.frame,timestamp=clock.timestamp_s,width=self.plan.config['depth_width'],height=self.plan.config['depth_height'],fov=self.plan.config['depth_fov'],raw_data=payload,transform=s.get_transform())
            else:v=radar
            s.callback(v)

class Backend(entry.Backend):
    scene=None
    def detect(self,image,*,phase_wait=None):
        if phase_wait:phase_wait.check()
        box=self.scene.box
        if box and self.scene.clipped:box=(0.,box[1],box[2],box[3])
        return DetectionBatch('SUCCESS',image.origin,self.metadata,(RawDetection(box,'person',self.scene.person_confidence,0),) if box else (),True)

def approval():
    a=entry.OLD_APPROVAL();a.update(entry.auth.scope_for(PROFILE));a.update(requested_speed_kmh=20,criteria=entry.auth.criteria_for(PROFILE),observation_policy=dict(POLICY));return a

def rig(label):
    class LinkedScene(Scene):
        def __init__(self,*a,**k):super().__init__(*a,**k);Backend.scene=self
    with patch.object(flow,'ENDPOINT',PROFILE),patch.object(flow,'load_prepared_endpoint',lambda *a,**kw:load(ROOT)),\
            patch.object(flow.endpoint_fixture,'approval',approval),patch.object(flow,'Scene',LinkedScene),patch.object(flow,'Backend',Backend),patch.object(flow.common,'API',carla):
        return flow.Rig(label='resume20-'+label)

class ResumeTests(unittest.TestCase):
    def test_selected_final_assessor_never_promotes_to_formal_pass(self):
        from autonomy.adapters.scenario_live3_authority import finalize_live3
        # Reuse saved result structure solely as an evaluator fixture. No old
        # approval, run, receipt, process or evaluator output is overwritten.
        old='m4sr-live3-4e95b6f8bbf14540a2753572652e1789'
        runtime=json.loads((ROOT/'results/m4'/old/'result.json').read_text(encoding='utf-8-sig'))
        supervisor=json.loads((ROOT/'results/m4'/(old+'-checks')/'supervisor-result.json').read_text(encoding='utf-8-sig'))
        runtime['run_id']='offline-resume20-evaluator-fixture'
        runtime['endpoint']['route_binding']['profile']=PROFILE
        runtime['pedestrian_trial']=json.loads((OUT/'complete-flow.json').read_text(encoding='utf8'))['trial']
        result=finalize_live3(runtime,supervisor)
        self.assertFalse(result['formal_pass']);self.assertFalse(result['m4_complete'])
        self.assertEqual('F01_RESUME_FUNCTIONAL_OBSERVED',result['f01_functional_evidence']['status'])
        runtime['pedestrian_trial']['complete']=False;runtime['pedestrian_trial']['status']='F01_RESUME_NOT_VERIFIED'
        result=finalize_live3(runtime,supervisor)
        self.assertFalse(result['f01_functional_evidence']['complete'])
        self.assertFalse(result['formal_pass'])

    def test_duplicate_delayed_response_and_wrong_state_owner(self):
        reports=[]
        for kind in ('duplicate','delay','owner'):
            r=rig(kind)
            try:
                wait=r.peer.io.wait
                def advance(seconds):r.clock.advance(.005);return wait(seconds)
                r.peer.io.wait=advance
                before=len(r.controller_calls)
                if kind=='duplicate':
                    prior=next(w for topic,w in reversed(r.bus.sent) if topic.endswith('/request'))
                    send=r.peer.io.send;r.peer.io.send=lambda wire:send(prior)
                elif kind=='delay':
                    send=r.core.io.send
                    def late(wire):r.clock.advance(.21);return send(wire)
                    r.core.io.send=late
                else:r.core.service.endpoint.core.pedestrian_owner=NS()
                r.raw.emit();r.loop.step()
                self.assertIsNotNone(r.loop.termination.request)
                r.world.tick();r.loop.step()
                self.assertTrue(r.boundary.debug_observe.hold)
                self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
                self.assertLessEqual(len(r.controller_calls)-before,1 if kind=='delay' else 0)
                reports.append(dict(case=kind,controller_delta=len(r.controller_calls)-before,fault=r.loop.termination.request,terminal=obs.stop(r)))
            finally:r.close()
        (OUT/'duplicate-delay-owner.json').write_text(json.dumps(reports,indent=2,default=str),encoding='utf8')

    def test_new_profile_control_faults_keep_braked_observation(self):
        def fault_rig(label):
            r=rig('selected-'+label);wait=r.peer.io.wait
            def advance(seconds):r.clock.advance(.005);return wait(seconds)
            r.peer.io.wait=advance
            return r
        with patch.object(obs,'rig',fault_rig):
            obs.ObservationTests('test_control_faults_brake_once_then_observe_without_normal_restart').test_control_faults_brake_once_then_observe_without_normal_restart()

    def test_loss_ambiguity_occlusion_clearance_and_reentry(self):
        from dataclasses import replace
        from autonomy.ros2_contract import decode_scenario_request
        r=rig('clearance-errors');rows=[]
        try:
            v=0.
            for _ in range(130):
                applied=r.raw.ego.commands[-1];v=max(0.,v+(3*applied.throttle-5*applied.brake-.1*v)*.05)
                r.step(r.raw.progress+v*.05)
                if r.raw.progress>=20.:break
            r.raw.sensor_lateral=0.;r.raw.walk(0.)
            for _ in range(55):
                applied=r.raw.ego.commands[-1];v=max(0.,v+(3*applied.throttle-5*applied.brake-.1*v)*.05)
                r.step(r.raw.progress+v*.05)
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            owner=r.core.service.endpoint.core.pedestrian_owner
            self.assertTrue(owner.risk_seen);self.assertFalse(owner.released)
            r.raw.sensor_lateral=r.plan.config['lateral_end_m']-.1;r.raw.walk(r.raw.sensor_lateral)
            for name,field,value,reset in [('loss','person_visible',False,True),('ambiguous','person_confidence',.2,.99),
                    ('occlusion','clipped',True,False),('invalid-depth','depth_invalid',True,False)]:
                setattr(r.raw,field,value)
                for _ in range(5):
                    c=r.step();self.assertFalse(owner.released);self.assertEqual((0.,1.),(c.throttle,c.brake))
                rows.append(dict(case=name,reason=r.loop.lease.clearance_input.reason,proof=owner.detail))
                setattr(r.raw,field,reset)
            for _ in range(15):r.step()
            self.assertTrue(owner.released,owner.detail)
            # Other stop causes remain in the base and cannot be erased by
            # pedestrian clearance. Exercise the operating constraint directly.
            req=next(decode_scenario_request(w,r.binding) for topic,w in reversed(r.bus.sent) if topic.endswith('/request'))
            from autonomy.ros2_contract import _scenario_value
            from autonomy.types import MotionTarget
            base=_scenario_value(json.loads(json.dumps(owner.detail['base_target'])),MotionTarget,wire=True)
            saved=owner.last;owner.last=None
            target=owner.constrain(replace(base,speed_mps=0.,stop_required=True,reasons=('other_stop',)),req.estimate.ego,req.pedestrian,req.clock,req.clearance)
            self.assertEqual(0.,target.speed_mps);self.assertIn('other_stop',target.reasons);owner.last=saved
            r.raw.sensor_lateral=0.
            for _ in range(2):c=r.step()
            self.assertFalse(owner.released);self.assertEqual((0.,1.),(c.throttle,c.brake))
            rows.append(dict(case='sensor-reentry',proof=owner.detail))
            self.assertTrue(obs.stop(r)['brake_confirmed'])
        finally:r.close()
        (OUT/'clearance-errors.json').write_text(json.dumps(dict(cases=rows,cleanup=r.cleanup),indent=2,default=str),encoding='utf8')
        self.assertEqual([],r.cleanup['core']['errors'])

    def test_strict_clearance_lineage_and_fault_cleanup(self):
        from dataclasses import replace
        from autonomy.ros2_contract import decode_scenario_request,encode_scenario_request
        from autonomy.types import Source
        r=rig('lineage');report={}
        try:
            self.assertIsNone(r.loop.termination.request)
            request=next(decode_scenario_request(w,r.binding) for topic,w in reversed(r.bus.sent) if topic.endswith('/request'))
            c=request.clearance
            bad=[replace(c,world_id=c.world_id+1),replace(c,ego_id=c.ego_id+1),replace(c,session_id='other'),
                 replace(c,depth=replace(c.depth,stamp=replace(c.depth.stamp,source=Source.DERIVED))),
                 replace(c,depth=replace(c.depth,stamp=replace(c.depth.stamp,frame=c.depth.stamp.frame-1))),
                 replace(c,rgb_sha256='1'*64),replace(c,route_sha256='2'*64)]
            for value in bad:
                with self.assertRaises(ValueError):encode_scenario_request(replace(request,clearance=value))
            # A mixed/stale clearance produced at the source must brake before
            # any next core step, then use the same owned remote close path.
            producer=r.loop.lease.clearance_producer;old=producer.observe
            producer.observe=lambda *a,**k:replace(old(*a,**k),session_id='another-request')
            before=len(r.controller_calls);r.raw.emit();r.loop.step()
            self.assertIsNotNone(r.loop.termination.request)
            r.world.tick();r.loop.step()
            self.assertEqual(before,len(r.controller_calls))
            self.assertEqual(1,r.worker_stops);self.assertTrue(r.core.service.closed)
            self.assertEqual('CONFIRMED',r.phase.confirmation()['status'])
            self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
            report=dict(rejected_cases=len(bad),fault=r.loop.termination.request,terminal=obs.stop(r))
        finally:r.close()
        report['cleanup']=r.cleanup
        (OUT/'lineage-fault.json').write_text(json.dumps(report,indent=2,default=str),encoding='utf8')
        self.assertEqual([],r.cleanup['core']['errors'])

    def test_new_profile_capacity_stop_and_loss_never_release(self):
        from test_f01_recovery import supported_inputs,source
        r=rig('capacity');report={}
        try:
            boxes,points=supported_inputs(r,33);restore=source(r,boxes,points)
            for _ in range(2):c=r.step()
            self.assertEqual((0.,1.),(c.throttle,c.brake))
            self.assertEqual('CAPACITY_STOP',r.core.service.endpoint.core.pedestrian_owner.fault)
            restore();r.raw.person_visible=False
            for _ in range(5):self.assertEqual(0.,r.step().throttle)
            self.assertFalse(r.core.service.endpoint.core.pedestrian_owner.released)
            report=dict(normal=r.boundary.normal_requests,controller=len(r.controller_calls),
                normalization=r.loop.lease.front.conflict_observer.last_evidence['pedestrian'].normalization,terminal=obs.stop(r))
        finally:r.close()
        report['cleanup']=r.cleanup
        (OUT/'capacity-fault.json').write_text(json.dumps(report,indent=2,default=str),encoding='utf8')
        self.assertEqual([],r.cleanup['core']['errors'])

    def test_command_driven_cross_stop_clear_resume_destination(self):
        from test_f01_recovery import NpcPath
        r=rig('complete');history=[];v=0.;result={}
        try:
            self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            npc=NpcPath(r,PROFILE,1.2)
            for i in range(1190):
                applied=r.raw.ego.commands[-1]
                v=max(0.,v+(3.*applied.throttle-5.*applied.brake-.1*v)*.05)
                npc.step()
                # External scene renderer and NPC physics share this scene;
                # operating perception receives only the resulting raw pixels/rays.
                r.raw.sensor_lateral=npc.lateral()
                c=r.step(r.raw.progress+v*.05)
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                proof=r.boundary.debug_observe.confirmed_control
                clearance=r.loop.lease.clearance_input
                owner=r.core.service.endpoint.core.pedestrian_owner
                self.assertAlmostEqual(r.raw.progress,clearance.progress_m,places=4)
                self.assertAlmostEqual(r.raw.progress,owner.detail['progress_m'],places=4)
                history.append(dict(frame=r.raw.frame,progress=r.raw.progress,speed=v,lateral=npc.lateral(),
                    throttle=c.throttle,brake=c.brake,control=proof,clearance=__import__('dataclasses').asdict(clearance)))
                if i%100==0:print('cycle',i,'s',round(r.raw.progress,2),'v',round(v,2),'npc',round(npc.lateral(),2),
                    'space',clearance.visible_distance_m,'body',clearance.body_lateral_min_m,'reason',proof['reason'],flush=True)
                if r.boundary.trial.summary()['complete']:break
            self.assertTrue(npc.started);self.assertTrue(npc.stopped)
            self.assertTrue(r.boundary.trial.summary()['complete'],r.boundary.trial.summary())
            self.assertGreater(max(h['speed'] for h in history),4.5)
            self.assertGreater(r.raw.progress,79.5)
            self.assertEqual('ROUTE_CRUISE',owner.state)
            n=r.boundary.normal_requests
            self.assertEqual(n,len(r.controller_calls));self.assertEqual(n,r.boundary.normal_confirmations)
            self.assertEqual([1]*n,list(r.core.service.endpoint.step_counts.values()))
            self.assertEqual(r.core.service.endpoint.step_counts,r.peer.service.tracker.consumed)
            self.assertEqual(n*3,len(r.phase.link.records));self.assertGreater(len(r.raw.views),5)
            result=dict(normal=n,controller=n,apply=n,readback=n,ack=3*n,npc_distance=npc.distance,
                trial=r.boundary.trial.summary(),terminal=obs.stop(r),scope='SYNTHETIC_EXTERNAL_PHYSICS_SENSOR_RENDERER_AND_BUS')
        finally:
            r.close();result.update(history=history,cleanup=r.cleanup)
            (OUT/'complete-flow.json').write_text(json.dumps(result,indent=2,default=str),encoding='utf8')
        self.assertEqual([],r.cleanup['core']['errors']);self.assertEqual(1,r.worker_stops)

    def test_official_first_request(self):
        r=rig('first')
        try:
            self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            self.assertEqual(1,len(r.raw.get_actors().filter('vehicle.*')))
            self.assertEqual(1,len(r.raw.get_actors().filter('walker.*')))
            self.assertIsNone(r.boundary.lead)
            for _ in range(5):r.step()
            self.assertGreater(r.loop.lease.clearance_input.visible_distance_m,20.,r.loop.lease.clearance_producer.detail)
            self.assertGreater(r.raw.ego.commands[-1].throttle,0.)
            self.assertEqual(r.boundary.normal_requests,len(r.controller_calls))
            self.assertEqual(3*r.boundary.normal_requests,len(r.phase.link.records))
            self.assertTrue(obs.stop(r)['brake_confirmed'])
        finally:r.close()
        self.assertEqual([],r.cleanup['core']['errors'])

    def test_scene_schema_and_static_geometry(self):
        import tempfile
        from lxml import etree
        from autonomy.adapters.scenario_runtime import prepare_xosc
        with tempfile.TemporaryDirectory() as d:
            x=prepare_xosc(ROOT,Path(d),'offline-resume20',follow_window=True,prepared_endpoint=True,endpoint_live=True,endpoint_profile=PROFILE,observation=True)
            tree=etree.parse(str(x));schema=etree.XMLSchema(etree.parse(str(ROOT/'results/dependencies/scenario_runner-v0.9.16/srunner/openscenario/OpenSCENARIO.xsd')));schema.assertValid(tree)
            self.assertEqual(1,len(tree.findall('.//Entities/ScenarioObject/Vehicle')))
            self.assertEqual(1,len(tree.findall('.//Entities/ScenarioObject/Pedestrian')))
            self.assertFalse(tree.findall(".//*[@entityRef='lead']"))
            self.assertEqual(2,len(tree.findall('.//Trajectory/Shape/Polyline/Vertex')))
        g=geometry(load(ROOT));self.assertTrue(g['geometry_pass']);self.assertAlmostEqual(80.,g['length_m'],places=4)
        (OUT/'geometry.json').write_text(json.dumps(g,indent=2),encoding='utf-8')

    def test_stored_carla_map_crossing_and_occupancy_gate(self):
        from autonomy.adapters.scenario_pedestrian_resume import verify_map
        m=carla.Map('Town02',(ROOT/'results/m2/m2b-20260916-map-01/Town02.xodr').read_text(encoding='utf8'))
        actors=entry.Actors([])
        world=NS(id=117,get_map=lambda:m,get_actors=lambda:actors)
        proof=verify_map(world,carla,load(ROOT))
        self.assertEqual([-3,-1,-1,1,1,3,3],[r['lane'] for r in proof['crossing']])
        actors.append(NS(type_id='vehicle.external',id=999))
        with self.assertRaisesRegex(ValueError,'EXTERNAL_TRAFFIC_OCCUPIED'):verify_map(world,carla,load(ROOT))
        (OUT/'stored-map-proof.json').write_text(json.dumps(proof,indent=2,default=str),encoding='utf8')
