"""P1C selected actual entry with external World/ROS doubles only."""
import json,math,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace as NS
from dataclasses import replace,asdict
from unittest.mock import patch
import test_scenario_endpoint_live_entry as entry
import test_scenario_signal as signal_fixture
import test_scenario_runtime as fixture
from autonomy.scenario_signal_trial import PROFILE,load,signal_plan,geometry,require_plan
from autonomy.scenario_endpoint import load_prepared_endpoint
from autonomy.adapters import scenario_live3_authority as auth
from autonomy.adapters.scenario_signal_trial import SignalEnvironment,NaturalSignalEnvironment,SignalTrialActuation,verify_map
from autonomy.adapters.scenario_runtime import prepare_xosc,runner_type,validate_approval
from autonomy.sensor_contract import SimulationClock
from autonomy.types import Signal,Point
ROOT=Path(__file__).resolve().parents[1]
entry_approval=entry.approval
def approval():
    a=entry_approval();a.update(auth.scope_for(PROFILE),criteria=auth.criteria_for(PROFILE));return a

class Tests(unittest.TestCase):
    def test_exact_selection_speed_budget_and_source_binding(self):
        a=approval();auth.validate(a);validate_approval(a)
        for changes in ({'requested_speed_kmh':20},{'execution_authorized':False},{'normal_cycles':1202},{'max_automatic_retries':1}):
            with self.assertRaises(ValueError):auth.validate({**a,**changes})
        with self.assertRaises(ValueError):load_prepared_endpoint(ROOT,profile=PROFILE)
        p=load_prepared_endpoint(ROOT,profile=PROFILE,live=True);q=load(ROOT)
        self.assertEqual(p.binding,q.binding);self.assertAlmostEqual(29,p.route.length,places=3)
        self.assertGreater(signal_plan(ROOT,'s').geometry[0].stop_s,26.)
        self.assertLess(signal_plan(ROOT,'s').geometry[0].stop_s,28.)
        self.assertNotEqual(signal_plan(ROOT,'s').sha256,signal_plan(ROOT,'other-session').sha256)
        self.assertFalse(json.loads((ROOT/'config/scenarios/remote_route_signal_v1.json').read_bytes())['actual_enabled'])

    def test_actual_core_factory_rgb_red_green2_and_one_step(self):
        from autonomy.adapters.scenario_ros2_node import create_scenario_io,load_scenario_dds_core
        from autonomy.adapters.scenario_phase import PhaseGuard,RemotePhase
        from autonomy.ros2_contract import ScenarioBinding,ScenarioSignalRequest,encode_scenario_request,decode_scenario_request
        from test_scenario_backend import SteadyDouble
        from test_scenario_dds import Bus
        from autonomy.adapters.scenario_backend import ScenarioCoreEndpoint
        a=approval();p=load(ROOT);plan=signal_plan(ROOT,a['run_id']);clock=SteadyDouble();clock.value=0.
        b=ScenarioBinding(a['run_id'],a['session_id'],17,3,p.binding.config_sha256)
        authority=auth.LiveAuthority(auth._SEAL,ROOT,a,'3'*64,auth.Lease(580.,600.,clock),'core',b)
        guard=PhaseGuard(clock,live_authority=authority);io=create_scenario_io(b,'core',guard,_test_api=Bus().api());RemotePhase(b,guard)
        service=load_scenario_dds_core(ROOT,b,io,requested_speed_mps=10/3.6)
        self.assertEqual(plan.sha256,service.endpoint.core.signal_owner.plan.sha256)
        service.close()
        from autonomy.adapters.scenario_bridge import load_prepared_endpoint_bridge
        core=load_prepared_endpoint_bridge(ROOT,profile=PROFILE,live=True,signal_plan=plan)
        ep=ScenarioCoreEndpoint(b,core);ep.start();core.follow.hint=46;calls=[]
        step=core.follow.controller.step
        core.follow.controller.step=lambda *args,**kw:(calls.append(1),step(*args,**kw))[1]
        outputs=[]
        try:
            for frame,color in enumerate((Signal.RED,Signal.GREEN,Signal.GREEN),100):
                est,_,c=signal_fixture.inputs(plan,frame,progress=23.,speed=0.)
                est=replace(est,ego=replace(est.ego,yaw_rad=math.remainder(p.start['yaw_rad'],2*math.pi)))
                m=signal_fixture.measurement(plan,est,c,color)
                req=ScenarioSignalRequest(b,'request-'+str(frame-99),c,est,None,p.binding,signal_fixture.signal_input(plan,m))
                req=decode_scenario_request(encode_scenario_request(req),b)
                # Existing endpoint performs codec/admission/core step; no rclpy init.
                from autonomy.ros2_contract import decode_scenario_reply
                reply=decode_scenario_reply(ep.handle(encode_scenario_request(req)),req);self.assertTrue(reply.valid,reply.detail);outputs.append(reply)
            self.assertEqual(3,len(calls));self.assertEqual([1,1,1],list(ep.step_counts.values()))
            self.assertEqual((0.,1.),(outputs[0].command.throttle,outputs[0].command.brake))
            self.assertEqual(0.,outputs[1].command.throttle);self.assertGreater(outputs[2].command.throttle,0.)
            self.assertEqual(2,core.signal_owner.manager.green_count)
        finally:ep.close()

    def test_actual_runtime_peer_construction_sealed_no_real_resources(self):
        p=load(ROOT)
        with patch.object(entry,'approval',approval),patch.object(entry,'load_prepared_endpoint',return_value=p):
            entry.EntryTests.test_actual_runtime_binding_with_external_context_and_process(self)

    def test_official_runner_sensor_apply_and_session_plan(self):
        p=load(ROOT);a=approval();s=signal_plan(ROOT,a['run_id']);captured={}
        world=NS(get_actors=lambda:NS(filter=lambda _: [NS(attributes={'role_name':'lead'})]),get_spectator=lambda:NS(set_transform=lambda _:None))
        actor=NS(id=3,get_transform=lambda:fixture.API.Transform(fixture.Vector(x=0.,y=0.,z=0.),NS()))
        class Base:
            def _prepare_ego_vehicles(self,vs):self.ego_vehicles=[actor]
        cls=runner_type(Base,NS(request_new_actors=lambda:[],get_world=lambda:world),NS(blackboard=NS(Blackboard=lambda:NS(ActorsWithController={}))),fixture.API)
        runner=cls.__new__(cls);phase=object()
        with tempfile.TemporaryDirectory() as d:
            runner.root=ROOT;runner.output=Path(d);runner.approval=a;runner.world=world;runner.backend=object()
            runner.brake_only=False;runner.phase_diagnostic=True;runner.endpoint_prepared=p;runner.moving_lead_plan=None
            runner.signal_plan=s;runner.signal_environment=NS(require_red_ready=lambda:None);runner.weather_gate=None;runner.manager=NS(stop_scenario=lambda:None)
            runner.lifecycle=NS(record=lambda *a,**kw:None,call=lambda name,fn:fn())
            def session(*args,**kw):captured.update(args=args,kw=kw);return NS()
            runner.phase_runtime=NS(bind=lambda *a,**kw:None,profile=PROFILE,child=NS(phase=phase),initial_ticks=NS(phase=None),session_options=lambda:{},create_session=session)
            runner._prepare_ego_vehicles([]);self.assertIs(s,captured['kw']['signal_plan'])
            with patch('autonomy.adapters.scenario_runtime.BorrowedSensorLease') as sensor:
                captured['args'][5](world,actor,Path(d));self.assertIs(s,sensor.call_args.kwargs['signal_plan'])
            with patch('autonomy.adapters.scenario_signal_trial.SignalTrialActuation') as actuator:
                captured['kw']['live_boundary_factory'](world,actor,Path(d),lambda:None)
                self.assertIs(s,actuator.call_args.kwargs['signal_plan']);self.assertIs(p,actuator.call_args.args[3])

    def test_official_xosc_only_selected_copy_and_schema(self):
        import xml.etree.ElementTree as ET
        from lxml import etree
        with tempfile.TemporaryDirectory() as d:
            path=prepare_xosc(ROOT,Path(d),'offline-p1c',follow_window=True,prepared_endpoint=True,endpoint_live=True,endpoint_profile=PROFILE)
            t=ET.parse(path);p=load(ROOT)
            n=t.find(".//Private[@entityRef='hero']//WorldPosition")
            self.assertEqual(p.start['x_m'],float(n.get('x')))
            self.assertEqual([],t.findall('.//SimulationTimeCondition[@value="18"]'))
            self.assertTrue(all(float(n.get('value'))==0 for n in t.findall('.//AbsoluteTargetSpeed')))
            schema=ROOT/'results/dependencies/scenario_runner-v0.9.16/srunner/openscenario/OpenSCENARIO.xsd'
            etree.XMLSchema(etree.parse(str(schema))).assertValid(etree.parse(str(path)))

    def test_environment_owned_snapshot_restore_and_no_ticks(self):
        world,env,rows=signal_environment_fixture()
        initial=[dict(a.data) for a in world.actors.values()]
        env.arm();self.assertFalse(env.red_ready);self.assertEqual(0,world.ticks)
        with self.assertRaisesRegex(ValueError,'P1C_RED_NOT_VERIFIED'):env.confirm_red()
        stale=rows[-1];self.assertFalse(stale['fresh']);self.assertTrue(stale['mismatches'])
        world.advance_from_owner();env.confirm_red();self.assertTrue(env.red_ready)
        env.release(SimulationClock(1.05,21));self.assertFalse(env.green)
        world.advance_from_owner();env.confirm_green(SimulationClock(1.1,22));self.assertTrue(env.green)
        self.assertEqual('RESTORE_NOT_VERIFIED',env.close()['status'])
        calls=len(world.writes);self.assertIs(env.close(),env.restore_result)
        # Only the external owner advances the double; the environment has no tick API.
        world.advance_from_owner();self.assertEqual('PASS',env.confirm_restore()['status'])
        self.assertEqual(initial,[a.data for a in world.actors.values()])
        self.assertEqual(calls,len(world.writes));self.assertEqual(3,world.ticks)
        self.assertEqual([8,9,10],env.restore_result['restored_ids'])

    def test_missing_red_sequence_never_counts_endpoint_complete(self):
        b=SignalTrialActuation.__new__(SignalTrialActuation)
        b.red_stopped=False;b.signal_restarted=True;b.green_frames={12}
        with patch('autonomy.adapters.scenario_endpoint_runtime.EndpointActuation.normal_stop_candidate',return_value=True):
            self.assertFalse(b.normal_stop_candidate());b.red_stopped=True;self.assertTrue(b.normal_stop_candidate())
            b.green_frames=set();self.assertFalse(b.normal_stop_candidate())

    def test_red_hold_release_and_green_restart_credit_require_readback(self):
        b=SignalTrialActuation.__new__(SignalTrialActuation)
        b.signal_plan=signal_plan(ROOT,'fixture');b.signal_rows=[];b.red_start=None
        b.red_stopped=False;b.green_frames=set();b.signal_restarted=False
        releases=[];b.signal_environment=NS(release=releases.append,confirm_green=lambda _:None)
        b.phase_contract=NS(stage='COMPLETE');b._record=lambda _:None
        def row(t,state='red',green=0,speed=0.,throttle=0.,frame=100):
            return dict(clock=dict(timestamp_s=t,frame=frame),effective=dict(state=state),
                front_s=25.,gt_speed=speed,sensor_speed=speed,target=dict(speed_mps=speed),
                command=dict(throttle=throttle,brake=1. if throttle==0 else 0.),green_count=green,measurement_frame=frame)
        confirmation=dict(reason='NORMAL_SENSOR_ENDPOINT',matched=True)
        with patch('autonomy.adapters.scenario_endpoint_runtime.EndpointActuation.confirm_previous',return_value=confirmation):
            for t in (0.,.5,1.):
                b.signal_pending=row(t);b.confirm_previous(SimulationClock(t+.05,100+int(t*20)))
            self.assertEqual(1,len(releases));self.assertTrue(b.red_stopped)
            b.signal_pending=row(1.05,'green',1,.3,.2,121);b.confirm_previous(SimulationClock(1.1,122))
            self.assertFalse(b.signal_restarted)
            b.signal_pending=row(1.1,'green',2,.3,.2,122);b.confirm_previous(SimulationClock(1.15,123))
            self.assertTrue(b.signal_restarted);self.assertEqual({122},b.green_frames)
            b.phase_contract.stage='ABORTED';b.signal_pending=row(1.2,'green',3,.3,.2,124)
            with self.assertRaisesRegex(ValueError,'P1C_UNCONFIRMED_READBACK'):b.confirm_previous(SimulationClock(1.25,125))

    def test_fresh_map_and_lamp_identity_mismatch_fail_before_environment_apply(self):
        p=load(ROOT);ref=json.loads((ROOT/'config/m3_urban_signal_reference.json').read_bytes())['signals'][0]
        x=ROOT/'results/analysis/2026-10-12-m4-system-integration/resume-82/package/_references/Town02.xodr'
        lamp=NS(id=99,get_opendrive_id=lambda:'467',get_group_traffic_lights=lambda:[lamp])
        lamp.get_stop_waypoints=lambda:[NS(road_id=w['road'],lane_id=w['lane'],s=w['s'],transform=NS(location=NS(x=w['xyz'][0],y=-w['xyz'][1],z=w['xyz'][2]))) for w in ref['stop_waypoints']]
        lamp.get_light_boxes=lambda:[NS(get_world_vertices=lambda _:[NS(x=v[0],y=-v[1],z=v[2]) for v in ref['lamp_boxes'][0]])]
        n=p.stationary_actor;waypoint=NS(is_junction=False,transform=NS(location=NS(x=n['x_m'],y=-n['y_m'])))
        m=NS(name='Town02',to_opendrive=lambda:x.read_text(),get_waypoint_xodr=lambda *a:waypoint)
        w=NS(id=17,get_map=lambda:m,get_actors=lambda:NS(filter=lambda _:[lamp]))
        with patch('autonomy.adapters.m3_urban_route.validate_urban_route',return_value={'seam':'MAP_VALIDATION_TESTED_WITH_SAVED_MAP'}):
            self.assertEqual(99,verify_map(w,NS(Transform=lambda:None),p,ROOT)['signal']['actor_id'])
            lamp.get_stop_waypoints=lambda:[]
            with self.assertRaisesRegex(ValueError,'P1C_CURRENT_STATIC_SIGNAL_MISMATCH'):verify_map(w,NS(Transform=lambda:None),p,ROOT)
            m.name='Town01'
            with self.assertRaisesRegex(ValueError,'P1C_CURRENT_MAP_HASH'):verify_map(w,NS(),p,ROOT)

    def test_late_stale_duplicate_unknown_use_existing_strict_contract(self):
        # Directly impacted compatibility boundary; no legacy suite repetition.
        signal_fixture.ConnectedTests.test_bad_lane_aborts_before_step_and_blocks_automatic_resume(self)
        signal_fixture.ConnectedTests.test_no_readback_is_not_apply_completion(self)

    def test_selected_signal_plan_rejects_false_green_and_wrong_binding(self):
        from autonomy.scenario_signal import RemoteRouteSignals
        p=signal_plan(ROOT,'new-session');owner=RemoteRouteSignals(p)
        e,_,c=signal_fixture.inputs(p,100,progress=23.)
        green=signal_fixture.measurement(p,e,c,Signal.GREEN)
        self.assertTrue(owner.observe(e.ego,green,c)[1])
        e2,_,c2=signal_fixture.inputs(p,101,progress=23.)
        self.assertTrue(owner.observe(e2.ego,green,c2)[1]);self.assertEqual(1,owner.manager.green_count)
        for state in (Signal.UNKNOWN,Signal.YELLOW):
            sample=signal_fixture.measurement(p,e2,c2,state)
            effective,_=RemoteRouteSignals(p).observe(e2.ego,sample,c2)
            self.assertNotEqual(Signal.GREEN,effective.state)
        self.assertTrue(RemoteRouteSignals(p).observe(e2.ego,None,c2)[1])
        for change in ({'identity':'461'},{'lane_id':-1},{'camera_sha256':'0'*64},{'plan_sha256':signal_plan(ROOT,'other').sha256}):
            with self.subTest(change=change),self.assertRaises(ValueError):
                RemoteRouteSignals(p).observe(e.ego,replace(green,**change),c)
        with self.assertRaises(ValueError):RemoteRouteSignals(p).observe(e.ego,green,SimulationClock(c.timestamp_s+.3,c.frame+6))

class CachedSignalWorld:
    """CARLA-like getters keep old snapshot values until an external SR tick."""
    id=17
    def __init__(self):
        self.frame=20;self.ticks=0;self.writes=[];self.queued=[];self.sr_owner=False
        world=self
        class Lamp:
            type_id='traffic.traffic_light'
            def __init__(self,i):
                self.id=i;self.data=dict(state='Yellow' if i==10 else 'Red',frozen=True,
                    red=float(i),yellow=3.,green=10.)
            def get_group_traffic_lights(self):return list(world.actors.values())
            def get_state(self):return self.data['state']
            def is_frozen(self):return self.data['frozen']
            def get_red_time(self):return self.data['red']
            def get_yellow_time(self):return self.data['yellow']
            def get_green_time(self):return self.data['green']
            def put(self,key,value):world.writes.append((self.id,key,value));world.queued.append((self,key,value))
            def set_state(self,v):self.put('state',v)
            def set_red_time(self,v):self.put('red',v)
            def set_yellow_time(self,v):self.put('yellow',v)
            def set_green_time(self,v):self.put('green',v)
            def freeze(self,v):raise AssertionError('global freeze forbidden')
        self.actors={i:Lamp(i) for i in (8,9,10)}
        self.settings=NS(synchronous_mode=True,fixed_delta_seconds=.05)
    def get_actor(self,i):return self.actors.get(i)
    def get_snapshot(self):
        return NS(id=self.id,frame=self.frame,timestamp=NS(elapsed_seconds=self.frame*.05),find=self.get_actor)
    def get_map(self):return NS(name='Town02')
    def get_settings(self):return self.settings
    def apply_settings(self,s):self.settings=s
    def tick(self):
        if not self.sr_owner:raise AssertionError('not the official SR tick owner')
        self.ticks+=1;self.frame+=1
        for a,k,v in self.queued:a.data[k]=v
        self.queued=[]
        return self.frame
    def advance_from_owner(self):
        self.sr_owner=True
        try:return self.tick()
        finally:self.sr_owner=False

def signal_environment_fixture():
    w=CachedSignalWorld();rows=[]
    env=SignalEnvironment(w,NS(TrafficLightState=NS(Red='Red',Green='Green')),
        dict(world_id=17,signal=dict(group_ids=[8,9,10],actor_id=10)),rows.append)
    return w,env,rows

class ReadbackTests(unittest.TestCase):
    def test_green_pending_keeps_existing_brake_cycle_not_extra_tick_or_positive_apply(self):
        w,env,rows=signal_environment_fixture();env.arm();w.advance_from_owner();env.confirm_red()
        env.release(SimulationClock(1.05,21))
        b=SignalTrialActuation.__new__(SignalTrialActuation);b.signal_environment=env
        with patch('autonomy.adapters.scenario_endpoint_runtime.EndpointActuation.step',return_value={'normal_sensor_control':False}) as step:
            b.step(NS(throttle=0.,brake=1.),None,None,SimulationClock(1.05,21),None)
            self.assertEqual(1,step.call_count);self.assertEqual(1,w.ticks)
            with self.assertRaisesRegex(ValueError,'P1C_SIGNAL_APPLY_NOT_VERIFIED'):
                b.step(NS(throttle=.1,brake=0.),None,None,SimulationClock(1.05,21),None)
            self.assertEqual(1,step.call_count)
            with self.assertRaisesRegex(ValueError,'P1C_GREEN_NOT_VERIFIED'):env.confirm_green(SimulationClock(1.05,21))
            w.advance_from_owner();env.confirm_green(SimulationClock(1.1,22))
            self.assertTrue(env.green)

    def test_group_only_authority_never_calls_global_freeze(self):
        w,env,rows=signal_environment_fixture()
        for a in w.actors.values():a.data['frozen']=False
        with self.assertRaisesRegex(ValueError,'P1C_GROUP_FREEZE_NOT_SUPPORTED'):env.arm()
        self.assertEqual([],w.writes);self.assertEqual(0,w.ticks)
        with self.assertRaisesRegex(ValueError,'P1C_RED_NOT_VERIFIED'):env.require_red_ready()
        self.assertEqual('NOT_REQUIRED',env.close()['status'])
        self.assertTrue(any(r['event']=='SIGNAL_ENV_SCOPE_BLOCKED' for r in rows))

    def test_red_fresh_mismatch_and_identity_fail_closed(self):
        for field,value in (('state','Green'),('frozen',False),('red',100.)):
            with self.subTest(field=field):
                w,env,rows=signal_environment_fixture();env.arm();w.advance_from_owner()
                w.actors[9].data[field]=value
                with self.assertRaisesRegex(ValueError,'P1C_RED_APPLY_READBACK'):env.confirm_red()
                failure=rows[-1];self.assertTrue(failure['fresh'])
                self.assertIn(dict(actor_id=9,field=field,expected=env.saved[1][field] if field!='state' else 'Red',observed=value),failure['mismatches'])
                self.assertFalse(env.red_ready)
        for mutation in ('world','group','actor','time'):
            with self.subTest(mutation=mutation):
                w,env,rows=signal_environment_fixture();env.arm();w.advance_from_owner()
                if mutation=='world':w.id=18
                elif mutation=='group':w.actors[8].get_group_traffic_lights=lambda:[]
                elif mutation=='actor':w.actors.pop(9)
                else:w.frame=float('nan')
                with self.assertRaises(ValueError):env.confirm_red()
                self.assertFalse(env.red_ready)

    def test_restore_stale_one_actor_mismatch_and_exception_not_pass(self):
        for mode in ('stale','state','frozen','green','exception'):
            with self.subTest(mode=mode):
                w,env,rows=signal_environment_fixture();env.arm();w.advance_from_owner();env.confirm_red()
                if mode=='exception':w.actors[9].set_red_time=lambda _:(_ for _ in ()).throw(TimeoutError('setter pending unknown'))
                env.close();writes=len(w.writes)
                if mode not in ('stale','exception'):
                    w.advance_from_owner();w.actors[9].data[mode]='Green' if mode=='state' else False if mode=='frozen' else 101.
                result=env.confirm_restore();self.assertEqual('RESTORE_NOT_VERIFIED',result['status'])
                self.assertTrue(result['errors']);self.assertEqual([],result['restored_ids'])
                self.assertIs(result,env.close());self.assertIs(result,env.confirm_restore());self.assertEqual(writes,len(w.writes))
                if mode not in ('stale','exception'):
                    evidence=next(r for r in rows if r['event']=='SIGNAL_ENV_RESTORE_READBACK')
                    self.assertEqual(9,evidence['mismatches'][0]['actor_id']);self.assertEqual(mode,evidence['mismatches'][0]['field'])

    def test_uncertain_native_setter_has_no_followup_signal_calls(self):
        w,env,rows=signal_environment_fixture()
        w.actors[9].set_state=lambda _:(_ for _ in ()).throw(TimeoutError('setter progress unknown'))
        with self.assertRaises(TimeoutError):env.arm()
        writes=len(w.writes);self.assertTrue(env.unavailable)
        # A failed native call must not trigger further queries/writes here.
        w.get_actor=lambda _:(_ for _ in ()).throw(AssertionError('unexpected native query'))
        self.assertEqual('RESTORE_NOT_VERIFIED',env.close()['status'])
        self.assertIs(env.confirm_restore(),env.restore_result);self.assertEqual(writes,len(w.writes))
        error=next(r for r in rows if r['event']=='SIGNAL_ENV_SET_ERROR')
        self.assertEqual(9,error['actor_id']);self.assertEqual('state',error['field'])
        self.assertTrue(error['native_progress_unknown'])

    def test_actual_finally_orders_request_world_restore_and_signal_readback(self):
        import ast,inspect
        import autonomy.adapters.scenario_runtime as runtime
        tree=ast.parse(inspect.getsource(runtime.execute))
        owner=next(n for n in ast.walk(tree) if isinstance(n,ast.If) and isinstance(n.test,ast.Name) and n.test.id=='runner')
        def assigns(n,name):
            return isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in n.targets)
        start=next(i for i,n in enumerate(owner.body) if assigns(n,'signal_environment'))
        end=next(i for i,n in enumerate(owner.body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Subscript)
            and isinstance(t.slice,ast.Constant) and t.slice.value=='remaining_actors' for t in n.targets))
        code=compile(ast.Module(body=owner.body[start:end],type_ignores=[]),'actual execute finally boundary','exec')
        for mode in ('fresh','stale','server_unavailable','cleanup_timeout','natural'):
            with self.subTest(mode=mode):
                w,env,rows=(natural_fixture() if mode=='natural' else signal_environment_fixture())
                env.arm();w.advance_from_owner();env.confirm_red()
                events=[];result={'errors':[]};writes={}
                runner=NS(signal_environment=env,client=object(),initial_world_id=17,cleanup_progress=None,
                    cleanup_errors=['native timed out'] if mode=='cleanup_timeout' else [],
                    lifecycle=NS(call=lambda name,fn:(events.append(name),fn())[1]))
                if mode=='cleanup_timeout':w.get_actor=lambda _:(_ for _ in ()).throw(AssertionError('query after cleanup timeout'))
                def restore(*args,**kw):
                    events.append('EXISTING_WORLD_RESTORE')
                    if mode=='fresh':w.advance_from_owner()
                    if mode in ('server_unavailable','cleanup_timeout'):
                        w.get_actor=lambda _:(_ for _ in ()).throw(AssertionError('query after server unavailable'))
                        return dict(status='RESTORE_NOT_VERIFIED_SERVER_UNAVAILABLE',error='server unavailable')
                    return dict(status='RESTORE_VERIFIED')
                ns=dict(runner=runner,result=result,restore_world=restore,before={'map':'Town02'},old_values=object(),
                    write=lambda name,value:writes.update({name:value}),initial_actor_identity=None,approval=approval(),
                    __name__=runtime.__name__,__package__=runtime.__package__)
                exec(code,ns)
                self.assertEqual(['P1C_SIGNAL_RESTORE_REQUEST','EXISTING_WORLD_RESTORE','P1C_SIGNAL_RESTORE_READBACK'],events)
                status=result['signal_environment_restore']['status']
                self.assertEqual('NOT_NEEDED' if mode=='natural' else 'PASS' if mode=='fresh' else 'RESTORE_NOT_VERIFIED',status)
                self.assertEqual([] if mode in ('fresh','natural') else ['P1C_SIGNAL_RESTORE_FAILED'],result['errors'])
                self.assertEqual(status,writes['signal-environment-restored.json']['status'])

    def test_no_signal_validation_means_no_ego_or_control(self):
        spawned=[]
        class Base:
            def _prepare_ego_vehicles(self,vehicles):spawned.append(1)
        cls=runner_type(Base,NS(),NS(),NS())
        runner=cls.__new__(cls);runner.approval=approval()
        _,env,_=signal_environment_fixture();runner.signal_environment=env
        with self.assertRaisesRegex(ValueError,'P1C_RED_NOT_VERIFIED'):runner._prepare_ego_vehicles([])
        self.assertEqual([],spawned)
        boundary=SignalTrialActuation.__new__(SignalTrialActuation);boundary.signal_environment=env
        with patch('autonomy.adapters.scenario_endpoint_runtime.EndpointActuation.step') as step:
            with self.assertRaisesRegex(ValueError,'P1C_RED_NOT_VERIFIED'):boundary.step(None,None,None,None,None)
            step.assert_not_called()

    def test_runtime_arm_before_existing_official_sr_tick_and_confirm_before_spawn(self):
        w,_,_=natural_fixture()
        runner=run_natural_initialization(w)
        self.assertEqual(2,w.ticks)  # existing setup + mandatory next-frame proof
        self.assertTrue(runner.signal_environment.red_ready)
        self.assertEqual(1,runner.phase_runtime.initial_ticks.count)
        self.assertEqual([],runner.ego_vehicles)


def natural_fixture():
    w,old,rows=signal_environment_fixture()
    ids={8:'465',9:'466',10:'467'}
    for i,a in w.actors.items():
        a.data.update(state='Red',frozen=False,red=2.,yellow=3.,green=10.,elapsed=.1 if i==10 else 0.)
        a.get_elapsed_time=lambda a=a:a.data['elapsed']
        a.get_opendrive_id=lambda i=i:ids[i]
        def forbidden(*args):raise AssertionError('natural mode may not mutate ANY signal')
        a.set_state=a.freeze=a.set_red_time=a.set_yellow_time=a.set_green_time=forbidden
    xodr='<OpenDRIVE>'+''.join(f'<controller id="c{i}"><control signalId="{s}" /></controller>' for i,s in ids.items())+'</OpenDRIVE>'
    w.get_map=lambda:NS(name='Town02',to_opendrive=lambda:xodr)
    tick=w.tick
    def owner_tick():
        frame=tick();w.actors[10].data['elapsed']+=.05;return frame
    w.tick=owner_tick
    env=NaturalSignalEnvironment(w,old.api,old.proof,rows.append,load(ROOT))
    return w,env,rows

def natural_input(frame,color=Signal.RED):
    plan=signal_plan(ROOT,'fixture');e,_,clock=signal_fixture.inputs(plan,frame)
    e=replace(e,ego=replace(e.ego,yaw_rad=math.remainder(load(ROOT).start['yaw_rad'],2*math.pi)))
    return signal_fixture.signal_input(plan,signal_fixture.measurement(plan,e,clock,color)),clock

class NaturalTests(unittest.TestCase):
    def test_saved_map_controller_binding_and_natural_window(self):
        from autonomy.scenario_signal_trial import natural_controller_ids,natural_red_window
        xml=(ROOT/'results/analysis/2026-10-12-m4-system-integration/resume-82/package/_references/Town02.xodr').read_text()
        self.assertEqual({'465':'491','466':'489','467':'490'},natural_controller_ids(xml,['465','466','467']))
        w,env,_=natural_fixture();env.arm();window=env.window
        self.assertAlmostEqual(31.9,window['red_remaining_lower_s']);self.assertAlmostEqual(32.25,window['green_wait_upper_s'])
        for change in ('frozen','elapsed','green','other_active','target_green'):
            values=[dict(v) for v in env.saved]
            if change=='other_active':values[0]['elapsed']=.1
            elif change=='target_green':values[-1]['state']='Green'
            else:values[-1][change]=True if change=='frozen' else float('nan') if change=='elapsed' else 0.
            with self.subTest(change=change),self.assertRaises(ValueError):natural_red_window(values,10)
        with self.assertRaises(ValueError):natural_controller_ids('<OpenDRIVE/>',['465','467'])

    def test_read_only_red_to_natural_green_and_not_needed(self):
        w,env,rows=natural_fixture();env.arm();w.advance_from_owner();env.confirm_red()
        signal,clock=natural_input(21);env.before_normal(clock,signal,False)
        w.frame=42;env.release(SimulationClock(2.1,42))
        # Natural engine evolution in the double, never an environment setter.
        w.frame=660;w.actors[10].data.update(state='Green',elapsed=.1)
        env.confirm_green(SimulationClock(33.,660));self.assertTrue(env.green)
        self.assertEqual([],w.writes);self.assertEqual(1,w.ticks)
        closed=env.close();self.assertEqual('NOT_NEEDED',closed['status']);self.assertEqual(0,closed['mutation_count'])
        self.assertIs(closed,env.confirm_restore());self.assertIs(closed,env.close())
        self.assertEqual('Red',closed['initial']['values'][-1]['state'])
        self.assertEqual('Green',closed['last_observed']['values'][-1]['state'])
        self.assertFalse(any('SET_' in r['event'] for r in rows))

    def test_start_requires_fresh_red_and_enough_unexpired_budget(self):
        for mode in ('green_rgb','unknown_rgb','stale_rgb','late','wrong_frame','changed_times'):
            with self.subTest(mode=mode):
                w,env,_=natural_fixture();env.arm();w.advance_from_owner();env.confirm_red()
                signal,clock=natural_input(21,Signal.GREEN if mode=='green_rgb' else Signal.UNKNOWN if mode=='unknown_rgb' else Signal.RED)
                if mode in ('late','stale_rgb'):
                    w.frame=300 if mode=='late' else 30;clock=SimulationClock(w.frame*.05,w.frame)
                    if mode=='late':signal,_=natural_input(w.frame)
                if mode=='wrong_frame':w.frame+=1
                if mode=='changed_times':w.actors[8].data['green']=11.
                with self.assertRaises(ValueError):env.before_normal(clock,signal,False)
                self.assertIsNone(env.start);self.assertEqual([],w.writes)

    def test_natural_expiry_early_green_and_readback_failure(self):
        for mode in ('no_new_frame','red_not_advancing','early_green','stop_timeout','green_timeout'):
            with self.subTest(mode=mode):
                w,env,_=natural_fixture();env.arm()
                if mode=='no_new_frame':
                    with self.assertRaisesRegex(ValueError,'P1C_RED_NOT_VERIFIED'):env.confirm_red()
                    continue
                w.advance_from_owner()
                if mode=='red_not_advancing':
                    w.actors[10].data['elapsed']=.1
                    with self.assertRaisesRegex(ValueError,'P1C_RED_NOT_VERIFIED'):env.confirm_red()
                    continue
                env.confirm_red();signal,clock=natural_input(21);env.before_normal(clock,signal,False)
                if mode=='stop_timeout':
                    w.frame=440
                    with self.assertRaisesRegex(ValueError,'RED_STOP_WINDOW_EXPIRED'):env.before_normal(SimulationClock(22.,440),signal,False)
                else:
                    env.release(clock);w.frame=40 if mode=='early_green' else 740
                    w.actors[10].data.update(state='Green',elapsed=.1)
                    with self.assertRaisesRegex(ValueError,'EARLY_GREEN' if mode=='early_green' else 'GREEN_WAIT_EXPIRED'):
                        env.confirm_green(SimulationClock(w.frame*.05,w.frame))

    def test_gate_runs_before_actual_actuator_and_does_not_credit_green_without_rgb(self):
        w,env,_=natural_fixture();env.arm();w.advance_from_owner();env.confirm_red()
        b=SignalTrialActuation.__new__(SignalTrialActuation);b.signal_environment=env;b.red_stopped=False
        b.sensor_flow_brake_confirmed=True  # This isolated case tests the following natural-start gate.
        b.signal_input,clock=natural_input(21,Signal.GREEN)
        with patch('autonomy.adapters.scenario_endpoint_runtime.EndpointActuation.step') as apply:
            with self.assertRaisesRegex(ValueError,'START_NOT_VERIFIED'):b.step(NS(throttle=.2,brake=0.),None,None,clock,{},ready=True)
            apply.assert_not_called()
        # The existing RGB core integration test below remains the release authority.
        b.red_stopped=True;b.green_frames=set();b.signal_restarted=False;env.green=True
        with patch('autonomy.adapters.scenario_endpoint_runtime.EndpointActuation.normal_stop_candidate',return_value=True):
            self.assertFalse(b.normal_stop_candidate())

    def test_final_assessor_accepts_only_attested_no_mutation(self):
        w,env,_=natural_fixture();receipt=env.close()
        runtime=dict(run_id='offline-assessor-only',scope=auth.ENDPOINT_SCOPE,
            endpoint=dict(route_binding=dict(profile=PROFILE)),signal_environment_restore=receipt)
        self.assertTrue(auth.finalize_live3(runtime,{})['checks']['signal_environment_restored'])
        self.assertEqual('NOT_NEEDED',runtime['signal_environment_restore']['status'])
        for key,value in (('mode','OLD'),('changed',True),('mutation_count',1),('errors',['MISMATCH']),('restored_ids',[8])):
            with self.subTest(key=key):
                runtime['signal_environment_restore']={**receipt,key:value}
                self.assertFalse(auth.finalize_live3(runtime,{})['checks']['signal_environment_restored'])

if __name__=='__main__':unittest.main()


def cycling_fixture(active=8,state='Green',elapsed=1.):
    """Official G/Y/R, strict > and float32 elapsed; controller order is unsorted."""
    import struct
    w,env,rows=natural_fixture();order=(8,10,9);cursor=[order.index(active)]
    for a in w.actors.values():a.data.update(state='Red',elapsed=0.)
    w.actors[active].data.update(state=state,elapsed=elapsed)
    def tick():
        frame=CachedSignalWorld.tick(w)
        a=w.actors[order[cursor[0]]];d=a.data
        d['elapsed']=struct.unpack('f',struct.pack('f',d['elapsed']+.05))[0]
        if d['elapsed']>d[d['state'].lower()]:
            d['elapsed']=0.
            if d['state']=='Red':
                cursor[0]=(cursor[0]+1)%len(order)
                w.actors[order[cursor[0]]].data.update(state='Green',elapsed=0.)
            else:d['state']={'Green':'Yellow','Yellow':'Red'}[d['state']]
        if getattr(w,'fault',None):w.fault(w)
        return frame
    w.tick=tick
    return w


def run_natural_initialization(w):
    import ast
    from contextlib import ExitStack
    import autonomy.adapters.scenario_runtime as runtime
    from autonomy.adapters.scenario_phase_runtime import InitializationTicks
    source=ROOT/'results/dependencies/scenario_runner-v0.9.16/scenario_runner.py'
    method=next(n for n in ast.walk(ast.parse(source.read_text(encoding='utf8')))
        if isinstance(n,ast.FunctionDef) and n.name=='_load_and_wait_for_world')
    provider=NS(set_client=lambda c:None,set_world=lambda v:None,is_sync_mode=lambda:True,get_map=w.get_map)
    namespace=dict(CarlaDataProvider=provider)
    exec(compile(ast.Module(body=[method],type_ignores=[]),str(source),'exec'),namespace)
    base=type('OfficialBase',(),{'_load_and_wait_for_world':namespace[method.name]})
    cls=runner_type(base,provider,NS(),NS(__file__='offline-only'),weather_behavior_type=object)
    r=cls.__new__(cls);w.runner=r;r.client=NS(get_world=lambda:w)
    r.approval=approval();r.root=ROOT;r.initial_world_id=17
    r.phase_diagnostic=True;r.brake_only=False;r.weather_gate=object();r.ego_vehicles=[]
    r.phase_runtime=NS(initial_ticks=InitializationTicks(),used=False,child=None,
        owner=NS(lease=NS(check=lambda:None)))
    r._args=NS(reloadWorld=False,waitForEgo=False,sync=True,frameRate=20.)
    r._shutdown_requested=False
    r.lifecycle=NS(record=lambda *a,**k:None,call=lambda label,fn:fn())
    proof=dict(world_id=17,signal=dict(group_ids=[8,9,10],actor_id=10))
    with tempfile.TemporaryDirectory() as d,ExitStack() as stack:
        r.output=Path(d)
        stack.enter_context(patch.object(runtime,'record_session_phase'))
        stack.enter_context(patch.object(runtime,'record_world_boundary'))
        stack.enter_context(patch.object(runtime,'PacedWorld',side_effect=lambda *a,**k:NS(bind_weather_owner=lambda *a:None)))
        stack.enter_context(patch('autonomy.adapters.scenario_signal_trial.verify_map',return_value=proof))
        w.sr_owner=True
        try:r._load_and_wait_for_world('Town02')
        finally:
            w.sr_owner=False
            log=Path(d)/'signal-environment.jsonl'
            w.evidence=log.read_text() if log.exists() else ''
            # Assertions below run after the temporary folder is gone. Keep
            # their additional observations in memory, not a deleted log path.
            w.post_rows=[]
            if r.signal_environment is not None:r.signal_environment.record=w.post_rows.append
    return r


class PhaseAcquisitionTests(unittest.TestCase):
    def test_arbitrary_phase_acquired_same_sr_no_control_and_readonly(self):
        for actor,state,elapsed in ((8,'Green',1.),(9,'Yellow',2.8),(10,'Red',1.96)):
            with self.subTest(actor=actor,state=state):
                w=cycling_fixture(actor,state,elapsed);r=run_natural_initialization(w)
                self.assertTrue(r.signal_environment.red_ready)
                self.assertLessEqual(w.ticks,912)  # one official setup, <=911 scoped
                self.assertEqual(1,r.phase_runtime.initial_ticks.count)
                self.assertIsNone(r.phase_runtime.child);self.assertFalse(r.phase_runtime.used)
                self.assertEqual([],r.ego_vehicles);self.assertEqual([],w.writes)
                self.assertEqual('NOT_NEEDED',r.signal_environment.close()['status'])
                self.assertIn('PRE_EGO_PHASE_FRAME',w.evidence)

    def test_stale_world_clock_identity_frozen_missing_fail_before_spawn(self):
        def stale(w):w.frame-=1
        def world(w):w.id=18
        def frozen(w):w.actors[8].data['frozen']=True
        def timing(w):w.actors[8].data['green']=11.
        def identity(w):w.actors[8].get_opendrive_id=lambda:'999'
        def missing(w):w.get_snapshot=lambda:None
        def reverse(w):w.frame-=2
        def wrong_state(w):w.actors[8].data['state']='Yellow'
        for mutation in (stale,world,frozen,timing,identity,missing,reverse,wrong_state):
            with self.subTest(mutation=mutation.__name__):
                w=cycling_fixture()
                w.fault=lambda w:mutation(w) if w.ticks==2 else None
                with self.assertRaises((ValueError,RuntimeError,AttributeError)):run_natural_initialization(w)
                r=w.runner
                self.assertFalse(r.signal_environment.red_ready);self.assertEqual([],r.ego_vehicles)
                self.assertIsNone(r.phase_runtime.child);self.assertEqual([],w.writes)
                if mutation in (frozen,timing,identity,wrong_state):self.assertNotEqual('NOT_NEEDED',r.signal_environment.close()['status'])

    def test_one_cycle_timeout_and_native_failure_never_retry(self):
        w=cycling_fixture()
        with patch.object(NaturalSignalEnvironment,'_phase_candidate',return_value=False):
            with self.assertRaisesRegex(RuntimeError,'PRE_EGO_TICK_BUDGET'):run_natural_initialization(w)
        self.assertEqual(912,w.ticks);self.assertFalse(w.runner.signal_environment.red_ready)
        self.assertEqual([],w.runner.ego_vehicles)
        w=cycling_fixture()
        def uncertain(w):
            if w.ticks==2:raise TimeoutError('native progress unknown')
        w.fault=uncertain
        with self.assertRaises(TimeoutError):run_natural_initialization(w)
        ledger=w.runner.phase_runtime.initial_ticks
        with self.assertRaisesRegex(RuntimeError,'INITIAL_TICK_OWNER_OR_INFLIGHT'):ledger.call('WORLD_TICK',lambda:self.fail('second native call'))
        self.assertEqual(2,w.ticks)

    def test_scoped_budget_owner_wall_expiry_and_existing_eight_limit(self):
        from autonomy.adapters.scenario_phase_runtime import InitializationTicks
        from autonomy.scenario_signal_trial import PRE_EGO_TICKS
        for profile in ('remote_prepared_endpoint_v1','remote_straight_moving_lead_v1'):
            ledger=InitializationTicks()
            with self.assertRaises(RuntimeError):
                with ledger.natural_signal_scope(profile,PRE_EGO_TICKS,lambda:None):pass
            for _ in range(8):ledger.call('WORLD_TICK',lambda:None)
            with self.assertRaisesRegex(RuntimeError,'INITIAL_TICK_BUDGET'):ledger.call('WORLD_TICK',lambda:None)
        ledger=InitializationTicks();calls=[]
        with ledger.natural_signal_scope(PROFILE,PRE_EGO_TICKS,lambda:None):
            with self.assertRaisesRegex(RuntimeError,'PRE_EGO_TICK_BUDGET'):ledger.call('BATCH_TICK_CUE',lambda:calls.append(1))
        with self.assertRaises(RuntimeError):
            with ledger.natural_signal_scope(PROFILE,PRE_EGO_TICKS,lambda:None):pass
        ledger=InitializationTicks()
        def expired():raise RuntimeError('LIVE3_SESSION_EXPIRED')
        with self.assertRaisesRegex(RuntimeError,'LIVE3_SESSION_EXPIRED'):
            with ledger.natural_signal_scope(PROFILE,PRE_EGO_TICKS,expired):ledger.call('WORLD_TICK',lambda:calls.append(1))
        self.assertEqual([],calls)

    def test_red_remaining_boundary_and_total_simulation_limit(self):
        for margin,allowed in ((.001,True),(0.,True),(-.001,False)):
            w,env,_=natural_fixture();env.arm();w.advance_from_owner();env.confirm_red()
            inp,clock=natural_input(21)
            env.earliest_green=clock.timestamp_s+20.3+margin
            if allowed:env.before_normal(clock,inp,False)
            else:
                with self.assertRaisesRegex(ValueError,'P1C_NATURAL_START_NOT_VERIFIED'):env.before_normal(clock,inp,False)
        w=cycling_fixture();r=run_natural_initialization(w)
        w.frame=r.signal_environment.initial_sample['snapshot_frame']+2401
        with self.assertRaisesRegex(ValueError,'P1C_TOTAL_SIMULATION_LIMIT'):r.signal_environment._natural_sample()

    def test_new_authority_budgets_required_without_affecting_other_profiles(self):
        a=approval();auth.validate(a)
        for k in ('pre_ego_signal_gate','pre_ego_max_ticks','pre_ego_simulation_s','total_simulation_s'):
            b=dict(a);b.pop(k)
            with self.assertRaises(ValueError):auth.validate(b)
        for profile in ('remote_prepared_endpoint_v1','remote_straight_moving_lead_v1'):
            self.assertNotIn('pre_ego_signal_gate',auth.scope_for(profile))
        self.assertEqual(1201,a['normal_cycles']);self.assertEqual(600,a['live3_lifetime']['runtime_wall_s'])
