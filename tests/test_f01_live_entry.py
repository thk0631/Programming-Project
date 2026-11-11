"""Live-entry production wiring with external World/Actor/ROS API doubles only."""
import json,math,os,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import test_p1ae_sensor_flow as flow
import test_generated_route as maps
from autonomy.scenario_pedestrian_trial import PROFILE,ROLE,load,point,geometry
from autonomy.m3_vehicle_detection import DetectionBatch,RawDetection
from autonomy.adapters import scenario_live3_authority as auth
from autonomy.adapters.scenario_runtime import prepare_xosc

ROOT=Path(__file__).resolve().parents[1]
OLD_APPROVAL=flow.endpoint_fixture.approval
class Backend(flow.Backend):
    person=False
    def detect(self,image,*,phase_wait=None):
        if phase_wait:phase_wait.check()
        rows=(RawDetection((400.,100.,900.,700.),'person',.99,0),) if self.person else ()
        return DetectionBatch('SUCCESS',image.origin,self.metadata,rows,True)

class Actors(list):
    def filter(self,pattern):return [a for a in self if a.type_id.startswith(pattern[:-1])]

class Scene(flow.Scene):
    def __init__(self,moving,bad=None):
        super().__init__(moving,bad)
        p=flow.act.Vehicle(self,114,0.,ROLE);p.type_id='walker.pedestrian.0001'
        self.walker=p;self.actors[p.id]=p;self.walker_lateral=4.
        p.bounding_box=NS(get_world_vertices=lambda t:[NS(x=t.location.x+dx,y=t.location.y+dy,z=z)
            for dx in (-.25,.25) for dy in (-.25,.25) for z in (0.,1.8)])
        self.walk(4.)
    def walk(self,lateral):
        p=point(self.plan,lateral);self.walker.x=p['x'];self.walker.y=p['y'];self.walker_lateral=lateral
    def get_actors(self):return Actors([self.ego,self.lead,self.walker])
    def emit(self):
        radar=next(s for s in self.sensors if s.type_id.endswith('radar'));callback=radar.callback
        def received(v):
            # Prescribed raw return, never copied from NPC Actor position/ID.
            v.append(NS(depth=10.,azimuth=0.,altitude=0.,velocity=0.));callback(v)
        radar.callback=received
        try:super().emit()
        finally:radar.callback=callback

def approval():
    a=OLD_APPROVAL();a.update(auth.scope_for(PROFILE));a.update(requested_speed_kmh=4,criteria=auth.criteria_for(PROFILE))
    return a

def rig(label):
    with patch.object(flow,'ENDPOINT',PROFILE),patch.object(flow,'load_prepared_endpoint',lambda *a,**kw:load(ROOT)),\
            patch.object(flow.endpoint_fixture,'approval',approval),patch.object(flow,'Scene',Scene),patch.object(flow,'Backend',Backend):
        return flow.Rig(label='f01-'+label)

class EntryTests(unittest.TestCase):
    def test_saved_sr_npc_routing_constructor(self):
        # Execute verbatim installed SR parser/atomic constructor bodies. The
        # py_trees base is an external seam; it performs no routing computation.
        import ast,xml.etree.ElementTree as ET
        sr=ROOT/'results/dependencies/scenario_runner-v0.9.16/srunner'
        ns={'AtomicBehavior':type('Base',(),{'__init__':lambda self,*a:None})}
        for file,cls,methods in [
            ('scenariomanager/scenarioatomics/atomic_behaviors.py','ChangeActorWaypoints',{'__init__'}),
            ('tools/openscenario_parser.py','OpenScenarioParser',{'get_route','get_trajectory','convert_maneuver_to_atomic'})]:
            path=sr/file;module=ast.parse(path.read_text(encoding='utf8'))
            node=next(n for n in module.body if isinstance(n,ast.ClassDef) and n.name==cls)
            node.body=[n for n in node.body if isinstance(n,ast.FunctionDef) and n.name in methods]
            exec(compile(ast.Module(body=[node],type_ignores=[]),str(path),'exec'),ns)
        with tempfile.TemporaryDirectory() as d:
            x=prepare_xosc(ROOT,Path(d),'offline-f01-npc',follow_window=True,prepared_endpoint=True,endpoint_live=True,endpoint_profile=PROFILE)
            action=ET.parse(x).find(".//Action[@name='F01NpcRoute']")
            atomic=ns['OpenScenarioParser'].convert_maneuver_to_atomic(action,NS(id=114),[],{},None)
            self.assertEqual(2,len(atomic._waypoints));self.assertEqual([4.,8.],atomic._times)
        # Existing SR pedestrian controller, prescribed external integration only.
        import carla
        class Walker:
            is_alive=True
            def __init__(self):self.p=carla.Location(x=0.,y=4.,z=.5);self.command=carla.WalkerControl()
            def get_control(self):return self.command
            def get_location(self):return self.p
            def get_transform(self):return carla.Transform(self.p,carla.Rotation(yaw=90.))
            def apply_control(self,c):self.command=c
        ns['carla']=NS(Walker=Walker);ns['math']=math
        for file,cls in [('basic_control.py','BasicControl'),('pedestrian_control.py','PedestrianControl')]:
            path=sr/'scenariomanager/actorcontrols'/file;module=ast.parse(path.read_text(encoding='utf8'))
            node=next(n for n in module.body if isinstance(n,ast.ClassDef) and n.name==cls)
            exec(compile(ast.Module(body=[node],type_ignores=[]),str(path),'exec'),ns)
        w=Walker();control=ns['PedestrianControl'](w)
        control.update_waypoints([carla.Transform(carla.Location(x=0.,y=y,z=.5)) for y in (0.,4.)],times=atomic._times)
        control.update_target_speed(1.);positions=[4.];directions=[];distance=0.
        while distance<6.:
            control.run_step();directions.append(w.command.direction.y)
            w.p+=w.command.direction*w.command.speed*.05;distance+=.05;positions.append(w.p.y)
        control.update_target_speed(0.);control.run_step()
        self.assertEqual(0.,w.command.speed);self.assertLess(min(positions),1.5)
        self.assertGreaterEqual(min(positions),-.5);self.assertLessEqual(max(positions),4.5)
        self.assertTrue(any(d<0 for d in directions) and any(d>0 for d in directions))

    def test_final_assessor_requires_f01_and_external_cleanup(self):
        from autonomy.adapters.scenario_runtime import finalize_result
        runtime,supervisor=flow.endpoint_fixture.fixtures.RuntimeTests.finalization_evidence(self)
        counts={f'request-{i}':1 for i in range(1,71)}
        trial=dict(status='PASS',complete=True,pre_risk_motion=True,new_risk={'pre_motion':True},
            physical_speed_decrease=True,observation_loss_after_risk=True,one_second_stop=True,errors=[])
        runtime.update(scope=auth.ENDPOINT_SCOPE,ros2_in_control_path=True,world_restored=True,
            weather_precheck={'status':'PASS'},live3_termination={'status':'PEDESTRIAN_STOP_HELD','brake_confirmed':True},
            diagnostic_requests=70,diagnostic_confirmations=70,actor_preparation={'ready':True},
            diagnostic_cleanup={'sensors':{'errors':[]}},pedestrian_trial=trial,
            endpoint={'status':'NOT_APPLICABLE_F01_TERMINATION','route_binding':{'profile':PROFILE},
                'pre_drive_brake_confirmed':True,'collision_cleanup':True},
            live3_cleanup={'consumed':counts,'ack_count':210,'errors':[],'context':{'status':'PASS'},
                'core':{'worker':{'status':'PASS'},'io':{'status':'PASS'}},
                'remote_core':{'status':'PASS','step_counts':counts,'stop_lf':True,'errors':[]}})
        self.assertEqual('PASS',finalize_result(runtime,supervisor)['status'])
        for key,value in [('pre_risk_motion',False),('new_risk',None),('physical_speed_decrease',False),
                ('observation_loss_after_risk',False),('one_second_stop',False),('errors',['NOT_F01_RISK_STOP'])]:
            self.assertEqual('NOT_PASSED',finalize_result({**runtime,'pedestrian_trial':{**trial,key:value}},supervisor)['status'])
        for key,value in [('pedestrian_trial',{}),('actual_driving','NOT_EXERCISED'),('world_restored',False),
                ('all_new_actor_cleanup',{}),('diagnostic_confirmations',69),('errors',['GT_VETO']),
                ('live3_termination',{'status':'ABORT','brake_confirmed':True})]:
            self.assertEqual('NOT_PASSED',finalize_result({**runtime,key:value},supervisor)['status'])
        self.assertEqual('NOT_PASSED',finalize_result(runtime,{**supervisor,'server_exit_code':1})['status'])

    def test_initial_risk_and_supervisor_stop_are_not_success(self):
        for kind in ('initial_risk','wrong_npc','speed_cap','near_npc'):
            with self.subTest(kind=kind):
                r=rig(kind)
                try:
                    if kind=='initial_risk':
                        r.backend.person=True
                        for _ in range(24):r.step()
                        self.assertTrue(r.boundary.pedestrian_held)
                        self.assertFalse(r.boundary.trial.summary()['complete'])
                        self.assertIn('NO_MOVING_PRE_RISK_APPROACH',r.boundary.trial.errors)
                        self.assertFalse(r.boundary.normal_stop_candidate())
                    else:
                        if kind=='wrong_npc':r.raw.walker.attributes['role_name']='not-registered'
                        elif kind=='near_npc':r.raw.walker.x=r.raw.ego.x+1.;r.raw.walker.y=r.raw.ego.y
                        else:r.raw.position(.08)
                        before=r.boundary.normal_requests;r.raw.emit();r.loop.step()
                        self.assertIsNotNone(r.loop.termination.request)
                        self.assertEqual(before,r.boundary.normal_requests)
                        self.assertFalse(r.boundary.trial.summary()['complete'])
                finally:r.close()

    def test_sensor_wire_timeout_and_readback_failures(self):
        for kind in ('world','stale','missing','readback'):
            with self.subTest(kind=kind):
                r=rig('failure-'+kind)
                try:
                    before=r.boundary.normal_confirmations
                    if kind in ('world','stale'):
                        send=r.peer.io.send
                        def corrupt(wire):
                            v=json.loads(wire)
                            if kind=='world':v['payload']['binding']['world_id']+=1
                            else:
                                for e in v['payload']['pedestrian']['evidence']:e['stamp']['frame']-=5
                            return send(json.dumps(v))
                        r.peer.io.send=corrupt
                    if kind=='missing':r.core.io.send=lambda *a:None
                    r.raw.emit();r.loop.step()
                    if kind=='readback':
                        r.world.tick()
                        with patch.object(r.raw.ego,'get_control',return_value=flow.common.API.VehicleControl(throttle=.8,brake=0.,steer=0.)):
                            r.loop.step()
                    self.assertIsNotNone(r.loop.termination.request)
                    self.assertEqual(before,r.boundary.normal_confirmations)
                    self.assertFalse(r.boundary.trial.summary()['complete'])
                    n=len(r.core.service.endpoint.step_counts);r.loop.step();self.assertEqual(n,len(r.core.service.endpoint.step_counts))
                finally:r.close()

    def test_official_live_entry_complete(self):
        r=rig('complete')
        try:
            self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            for _ in range(45):
                r.step(r.raw.progress+.03)
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            self.assertGreater(r.raw.progress,1.)
            self.assertAlmostEqual(4/3.6,r.plan.config['requested_speed_mps'])
            self.assertAlmostEqual(5/3.6,r.plan.config['speed_limit_mps'])
            self.assertAlmostEqual(4/3.6,max(c['target']['speed_mps'] for c in r.controller_calls))
            self.assertFalse(r.boundary.normal_stop_candidate())
            r.backend.person=True;r.raw.walk(1.)
            for _ in range(2):c=r.step(r.raw.progress+.03)
            self.assertTrue(r.boundary.pedestrian_held);self.assertEqual((0.,1.),(c.throttle,c.brake))
            for delta in (.015,.005,0.):r.step(r.raw.progress+delta)
            r.backend.person=False;r.raw.walk(3.)
            for _ in range(25):
                if r.boundary.normal_stop_candidate():break
                c=r.step();self.assertEqual((0.,1.),(c.throttle,c.brake))
            self.assertTrue(r.boundary.trial.summary()['complete'],r.boundary.trial.summary())
            n=r.boundary.normal_requests
            self.assertEqual(n,len(r.controller_calls));self.assertEqual(n,r.boundary.normal_confirmations)
            self.assertEqual([1]*n,list(r.core.service.endpoint.step_counts.values()))
            self.assertEqual(r.core.service.endpoint.step_counts,r.peer.service.tracker.consumed)
            self.assertEqual(3*n,len(r.phase.link.records))
            terminal=r.terminal();self.assertEqual('PEDESTRIAN_STOP_HELD',terminal['status']);self.assertTrue(terminal['brake_confirmed'])
            result=dict(requests=n,controller=n,apply=n,readback=n,ack=3*n,trial=r.boundary.trial.summary(),terminal=terminal,actual='NOT_RUN')
        finally:r.close()
        self.assertTrue(all(not s.is_alive for s in r.raw.sensors));self.assertEqual(1,r.worker_stops)
        out=Path(os.environ['ROUTE_BINDING_EVIDENCE']);out.mkdir(parents=True,exist_ok=True)
        (out/'f01-live-entry-complete.json').write_text(json.dumps(result,indent=2),encoding='utf8')

    def test_exact_profile_and_saved_map_xosc(self):
        p=load(ROOT);self.assertTrue(geometry(p)['geometric_budget_pass'])
        auth.validate(approval())
        for change in ({'requested_speed_kmh':5},{'speed_limit_kmh':6},{'execution_authorized':False},{'max_automatic_retries':1}):
            with self.assertRaises(ValueError):auth.validate({**approval(),**change})
        router=maps.router();rows=[]
        from autonomy.adapters.scenario_pedestrian_trial import verify_map
        verify_map(NS(id=17,get_map=lambda:router.map),router.api,p)
        for lateral in (4.,3.,1.,0.):
            pos=point(p,lateral);wp=router.map.get_waypoint(router.api.Location(x=pos['x'],y=pos['y'],z=0.),project_to_road=False,lane_type=router.api.LaneType.Any)
            rows.append(dict(lateral=lateral,waypoint=None if wp is None else dict(road=wp.road_id,lane=wp.lane_id,type=str(wp.lane_type),junction=wp.is_junction)))
            self.assertIsNotNone(wp);self.assertFalse(wp.is_junction)
        with tempfile.TemporaryDirectory() as d:
            x=prepare_xosc(ROOT,Path(d),'offline-f01-xosc',follow_window=True,prepared_endpoint=True,endpoint_live=True,endpoint_profile=PROFILE)
            from lxml import etree
            schema=etree.XMLSchema(etree.parse(str(ROOT/'results/dependencies/scenario_runner-v0.9.16/srunner/openscenario/OpenSCENARIO.xsd')))
            schema.assertValid(etree.parse(str(x)))
            tree=etree.parse(str(x));self.assertEqual(1,len(tree.findall('.//Pedestrian')))
            self.assertEqual([],tree.findall(".//Actors/EntityRef[@entityRef='hero']"))
            out=Path(os.environ['ROUTE_BINDING_EVIDENCE']);out.mkdir(parents=True,exist_ok=True)
            (out/'f01-low-speed.xosc').write_bytes(Path(x).read_bytes())
        (out/'geometry.json').write_text(json.dumps(dict(budget=geometry(p),map_rows=rows,actual='NOT_RUN'),indent=2))
