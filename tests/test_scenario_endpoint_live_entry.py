"""P1A live opt-in wiring; external APIs only. No process, CARLA or DDS participant."""
import ast,copy,json,math,tempfile,unittest
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import test_scenario_prepared_endpoint as old
import test_scenario_runtime as fixtures
from autonomy.scenario_endpoint import (PROFILE,SCOPE,LIVE_CONFIG,load_prepared_endpoint,
    require_scope,verify_map,preparation_config)
from autonomy.adapters import scenario_live3_authority as auth
from autonomy.adapters.scenario_endpoint_runtime import EndpointActuation
from autonomy.adapters.scenario_actuation import ActuationCriteria
from autonomy.adapters.scenario_session import ScenarioSession
from autonomy.adapters.scenario_bridge import load_prepared_endpoint_bridge
from autonomy.adapters.scenario_ros2_node import load_scenario_dds_core
from autonomy.adapters.scenario_runtime import prepare_xosc,validate_approval,finalize_result,runner_type
from autonomy.ros2_contract import ScenarioBinding

ROOT=Path(__file__).resolve().parents[1]


def approval():
    # Synthetic fixture only: never published or consumed as an execution authority.
    a={**fixtures.approved(),**auth.scope_for(PROFILE),
       'approval_id':'m4-live3-'+'1'*32,'run_id':'m4sr-live3-'+'1'*32,
       'session_id':'m4sr-live3-'+'1'*32,'requested_speed_kmh':10,
       'criteria':auth.criteria_for(PROFILE),'live3_lifetime':dict(auth.LIFETIME),
       'instruction_sha256':'2'*64,'source_manifest':{},'offline_fixture':True}
    return a


def live_session(**kw):
    # Reuse the existing external ROS bus/World fixture, with the real P1A authority seam.
    p=load_prepared_endpoint(kw['root'],profile=PROFILE,live=True)
    world=kw['world'];phase=kw['phase'];a=approval()
    a['session_id']=a['run_id']=kw['session_id']
    world._world.evidence_source='EXTERNAL_CARLA_API_DOUBLE'
    authority=auth.LiveAuthority(auth._SEAL,ROOT,a,'3'*64,
        auth.Lease(580.,600.,phase.guard.monotonic),'peer',phase.binding,world)
    phase.guard.phase_live_authority=authority;phase.guard.offline_only=False
    phase.guard.profile=PROFILE
    def boundary(w,e,folder,validate):
        b=EndpointActuation(w,e,kw['stationary_actor'],p,folder/'endpoint',
            carla_api=kw['carla_api'],session_id=kw['session_id'],validate_session=lambda actor:validate(),
            exclusive_writer_check=kw['exclusive_writer_check'],criteria=ActuationCriteria(**a['criteria']),
            enabled=True,phase_contract=phase)
        b.arm(kw['session_id']);return b
    return ScenarioSession(kw['session_id'],world,kw['current_world'],ROOT,kw['output'],kw['sensor_factory'],
        expected_ego_id=kw['ego'].id,live_boundary_factory=boundary,actuation_approved=True,
        requested_speed_mps=10/3.6,follow_complete=kw['stop_scenario'],backend='offline_remote',
        offline_backend_factory=lambda *a:kw['peer'],time_contract='sr_step_bound_v1',phase_contract=phase,
        phase_brake_profile=PROFILE,prepared_route=p)


class EntryTests(unittest.TestCase):
    def test_actual_runtime_binding_with_external_context_and_process(self):
        from autonomy.adapters.scenario_live3_runtime import ActualLive3Runtime
        from autonomy.adapters.scenario_live3_process import assemble_live_child
        from autonomy.adapters.scenario_runtime import PacedWorld
        from test_scenario_backend import SteadyDouble
        from test_scenario_dds import Bus
        from test_scenario_live3_execution import ContextDouble
        clock=SteadyDouble();clock.value=0.;a=approval()
        # Source I/O is a separate official entry test. These ports cannot start OS/ROS resources.
        a['source_manifest']={n:'4'*64 for n in ('config/m1_route.json','config/scenarios/m4_town02_stationary_lead.json')}
        with tempfile.TemporaryDirectory() as d,patch.object(auth,'verify_sources'):
            raw=old.World();raw.evidence_source='EXTERNAL_CARLA_API_DOUBLE'
            raw.get_actor=lambda i:raw.ego if i==raw.ego.id else raw.lead
            world=PacedWorld(raw,Path(d))
            owner=auth.RuntimeOwner(auth._SEAL,ROOT,a,'3'*64,auth.Lease(580.,600.,clock),Path(d))
            runtime=ActualLive3Runtime(owner,Path(d),context_factory=ContextDouble,
                process_factory=lambda *args:NS(folder=Path(d)),
                assembler=lambda root,authority,**kw:assemble_live_child(root,authority,_test_api=Bus().api(),**kw))
            child=runtime.bind(a['run_id'],world,raw.ego,requested_speed_mps=10/3.6)
            p=load_prepared_endpoint(ROOT,profile=PROFILE,live=True)
            self.assertEqual(p.binding.config_sha256,runtime.binding.core_config_sha256)
            self.assertIs(child.phase,world.phase_contract);self.assertEqual(.2,child.guard.cycle_budget_s)
            with self.assertRaisesRegex(RuntimeError,'ALREADY_BOUND'):
                runtime.bind(a['run_id'],world,raw.ego,requested_speed_mps=10/3.6)
            runtime.close();world.close()

    def test_exact_authority_and_old_scopes(self):
        a=approval();auth.validate(a);validate_approval(a)
        for change in ({'requested_speed_kmh':20},{'execution_authorized':False},
            {'scope':'REMOTE_FOLLOW_LIMITED'},{'normal_cycles':1202},{'criteria':auth.CRITERIA},
            {'session_id':'old-run'},{'max_automatic_retries':1}):
            with self.subTest(change=change),self.assertRaises(ValueError):auth.validate({**a,**change})
        self.assertEqual(361,auth.scope_for(auth.REMOTE_FOLLOW_PROFILE)['normal_cycles'])
        self.assertEqual(auth.CRITERIA,auth.criteria_for(auth.REMOTE_FOLLOW_PROFILE))
        self.assertEqual(3,auth.scope_for(auth.PROFILE)['normal_cycles'])

    def test_low_config_and_run_copy_only(self):
        p=load_prepared_endpoint(ROOT,profile=PROFILE,live=True)
        previous=load_prepared_endpoint(ROOT,profile=PROFILE)
        self.assertEqual(10/3.6,p.config['requested_speed_mps']);self.assertFalse(p.config['default_enabled'])
        self.assertEqual(previous.route.points,p.route.points);self.assertNotEqual(previous.binding,p.binding)
        self.assertEqual(20/3.6,previous.config['requested_speed_mps']);self.assertFalse(previous.config['actual_enabled'])
        with tempfile.TemporaryDirectory() as d:
            x=prepare_xosc(ROOT,Path(d),'offline-endpoint-entry',follow_window=True,prepared_endpoint=True,endpoint_live=True)
            import xml.etree.ElementTree as ET
            tree=ET.parse(x)
            for role,point in (('hero',p.start),('lead',p.stationary_actor)):
                n=tree.find(f".//Private[@entityRef='{role}']//WorldPosition")
                self.assertEqual(point['x_m'],float(n.get('x')))
            self.assertTrue(all(float(n.get('value'))==0 for n in tree.findall('.//AbsoluteTargetSpeed')))
        cfg=preparation_config(p,json.loads((ROOT/'config/scenarios/m4_town02_stationary_lead.json').read_text()))
        self.assertEqual(-p.stationary_actor['y_m'],cfg['actors']['lead']['carla_y_m'])

    def test_map_lane_yaw_junction_binding(self):
        p=load_prepared_endpoint(ROOT,profile=PROFILE,live=True)
        def waypoint(loc,**kw):return NS(road_id=12,lane_id=-1,is_junction=False,
            transform=NS(location=loc,rotation=NS(yaw=-math.degrees(p.start['yaw_rad']))))
        m=NS(name='/Game/Carla/Maps/Town02',get_waypoint=waypoint);w=NS(id=2,get_map=lambda:m)
        api=NS(Location=lambda **kw:NS(**kw))
        self.assertEqual(22,len(verify_map(w,api,p)['points']))
        for values in ({'lane_id':1},{'is_junction':True},{'road_id':8}):
            def bad(loc,**kw):
                v=waypoint(loc,**kw)
                for k,x in values.items():setattr(v,k,x)
                return v
            m.get_waypoint=bad
            with self.assertRaisesRegex(ValueError,'MAP_ROUTE'):verify_map(w,api,p)

    def test_actual_core_loader_pins_10kmh_hash_and_authority(self):
        from autonomy.adapters.scenario_phase import PhaseGuard,RemotePhase
        from test_scenario_backend import SteadyDouble
        from autonomy.adapters.scenario_ros2_node import create_scenario_io
        from test_scenario_dds import Bus
        clock=SteadyDouble();a=approval();p=load_prepared_endpoint(ROOT,profile=PROFILE,live=True)
        b=ScenarioBinding(a['run_id'],a['session_id'],17,3,p.binding.config_sha256)
        authority=auth.LiveAuthority(auth._SEAL,ROOT,a,'3'*64,auth.Lease(580.,600.,clock),'core',b)
        g=PhaseGuard(clock,live_authority=authority)
        io=create_scenario_io(b,'core',g,_test_api=Bus().api())
        remote=RemotePhase(b,g)
        core=load_scenario_dds_core(ROOT,b,io,requested_speed_mps=10/3.6)
        self.assertEqual(p.binding,core.endpoint.core.prepared_route.binding)
        self.assertEqual({},core.endpoint.step_counts)
        for binding,speed in ((replace(b,core_config_sha256='f'*64),10/3.6),(b,20/3.6)):
            with self.assertRaisesRegex(ValueError,'ENDPOINT_LIVE_CORE_BINDING'):
                load_scenario_dds_core(ROOT,binding,io,requested_speed_mps=speed)

    def test_no_authority_cannot_open_live_route(self):
        p=load_prepared_endpoint(ROOT,profile=PROFILE,live=True)
        phase=NS(guard=NS(phase_live_authority=None,offline_only=False,phase_test_authority=object()))
        with self.assertRaises(ValueError):require_scope(NS(id=1),phase,p)

    def test_official_sr_factory_selects_endpoint_actuator_sensor_and_session(self):
        p=load_prepared_endpoint(ROOT,profile=PROFILE,live=True);a=approval();calls=[]
        world=NS(get_actors=lambda:NS(filter=lambda pattern:[NS(attributes={'role_name':'lead'})]),
            get_spectator=lambda:NS(set_transform=lambda value:calls.append('view')))
        actor=NS(id=3,get_transform=lambda:fixtures.API.Transform(fixtures.Vector(x=0.,y=0.,z=0.),NS()))
        class Base:
            def _prepare_ego_vehicles(self,vehicles):self.ego_vehicles=[actor]
        provider=NS(request_new_actors=lambda:[],get_world=lambda:world)
        trees=NS(blackboard=NS(Blackboard=lambda:NS(ActorsWithController={})))
        cls=runner_type(Base,provider,trees,fixtures.API)
        runner=cls.__new__(cls)
        with tempfile.TemporaryDirectory() as d:
            runner.root=ROOT;runner.output=Path(d);runner.approval=a;runner.world=world
            runner.brake_only=False;runner.phase_diagnostic=True;runner.endpoint_prepared=p
            runner.backend=object();runner.weather_gate=None;runner.manager=NS(stop_scenario=lambda:None)
            runner.lifecycle=NS(record=lambda *a,**kw:None,call=lambda name,fn:fn())
            captured={}
            def session(*args,**kw):captured.update(args=args,kw=kw);return NS()
            phase=object()
            runner.phase_runtime=NS(bind=lambda *a,**kw:calls.append('bind'),profile=PROFILE,
                child=NS(phase=phase),initial_ticks=NS(phase=None),session_options=lambda:{},create_session=session)
            runner._prepare_ego_vehicles([])
            self.assertIs(p,captured['kw']['prepared_route'])
            with patch('autonomy.adapters.scenario_runtime.BorrowedSensorLease') as sensor:
                captured['args'][5](world,actor,Path(d))
                self.assertIs(p,sensor.call_args.kwargs['prepared_route'])
            with patch('autonomy.adapters.scenario_endpoint_runtime.EndpointActuation') as boundary:
                value=captured['kw']['live_boundary_factory'](world,actor,Path(d),lambda:None)
                self.assertIs(value,boundary.return_value)
                self.assertIs(p,boundary.call_args.args[3])
                self.assertIs(phase,boundary.call_args.kwargs['phase_contract'])
                self.assertNotIn('phase_brake_profile',boundary.call_args.kwargs)
                self.assertEqual(p.stationary_actor['x_m'],boundary.call_args.kwargs['preparation'].actors['lead']['carla_x_m'])
                boundary.return_value.arm.assert_called_once_with(a['run_id'])


class LiveBoundaryTests(unittest.TestCase):
    def setUp(self):
        with patch.object(old,'load_prepared_endpoint',side_effect=lambda root,profile:load_prepared_endpoint(root,profile=profile,live=True)),\
             patch.object(old,'load_prepared_endpoint_bridge',side_effect=lambda root,profile:load_prepared_endpoint_bridge(root,profile=profile,live=True)),\
             patch.object(old,'create_prepared_endpoint_session',side_effect=live_session):
            self.r=old.Rig()

    def tearDown(self):self.r.close()

    def test_single_remote_controller_normal_endpoint_and_stop_readback(self):
        r=self.r;self.assertTrue(r.boundary.pre_drive_brake_confirmed)
        r.position(0.,.1);first=r.cycle();self.assertGreater(first.throttle,0)
        r.position(2.,1.);r.cycle()
        for progress in (10.,20.,30.):r.position(progress,1.);r.cycle()
        r.position(r.plan.route.length-.2)
        for _ in range(21):r.cycle()
        self.assertTrue(r.boundary.normal_stop_candidate())
        self.assertEqual(r.boundary.normal_requests,r.boundary.normal_confirmations)
        self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
        self.assertTrue(all(n==1 for n in r.peer.tracker.consumed.values()))
        self.assertEqual(3*r.boundary.normal_requests,len(r.phase.link.records))
        r.loop.step();r.world.tick();r.loop.step()
        self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.loop.termination.result['status'])
        self.assertTrue(r.loop.termination.result['brake_confirmed'])

    def test_finalization_requires_actual_motion_hold_and_external_cleanup(self):
        runtime,supervisor=fixtures.RuntimeTests.finalization_evidence(self)
        counts={f'request-{i}':1 for i in range(1,22)}
        runtime.update(scope=SCOPE,ros2_in_control_path=True,world_restored=True,weather_precheck={'status':'PASS'},
            live3_termination={'status':'ENDPOINT_STOP_CANDIDATE','brake_confirmed':True},diagnostic_requests=21,diagnostic_confirmations=21,
            actor_preparation={'ready':True},diagnostic_cleanup={'sensors':{'errors':[]}},
            endpoint={'status':'PASS','last':{'complete':True},'pre_drive_brake_confirmed':True,'collision_cleanup':True},
            live3_cleanup={'consumed':counts,'ack_count':63,'errors':[],'context':{'status':'PASS'},
                'core':{'worker':{'status':'PASS'},'io':{'status':'PASS'}},
                'remote_core':{'status':'PASS','step_counts':counts,'stop_lf':True,'errors':[]}})
        self.assertEqual('PASS',finalize_result(runtime,supervisor)['status'])
        for key,value in [('endpoint',{}),('actual_driving','NOT_EXERCISED'),('world_restored',False),
                ('diagnostic_confirmations',20),('live3_cleanup',{}),('errors',['CYCLE_DEADLINE'])]:
            self.assertEqual('NOT_PASSED',finalize_result({**runtime,key:value},supervisor)['status'])
        self.assertEqual('NOT_PASSED',finalize_result(runtime,{**supervisor,'server_exit_code':1})['status'])

    def test_missing_bootstrap_readback_blocks_positive_apply(self):
        r=self.r;r.boundary.pre_drive_brake_confirmed=False;r.boundary.pending_control=None;r.boundary.confirmed_control=None
        r.loop.step();self.assertEqual(0,r.boundary.normal_requests)
        self.assertTrue(r.pg.fault.is_set());self.assertIn('PREPARE_EVIDENCE_OR_REENTRY',r.boundary.abort_reason)

    def test_gt_speed_limit_preserves_brake_and_no_normal_apply(self):
        r=self.r;r.position(0.,1.,gt_speed=10/3.6+.001);r.loop.step()
        self.assertEqual(0,r.boundary.normal_requests);self.assertTrue(r.pg.fault.is_set())
        self.assertEqual((0,1),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))

    def test_late_reply_never_consumed(self):
        r=self.r;step=r.core.endpoint.core.follow.controller.step
        def late(*a,**k):r.clock.advance(.201);return step(*a,**k)
        with patch.object(r.core.endpoint.core.follow.controller,'step',side_effect=late):r.loop.step()
        self.assertEqual({},r.peer.tracker.consumed);self.assertEqual(0,r.boundary.normal_requests)
        self.assertTrue(r.pg.fault.is_set());self.assertAlmostEqual(.2,r.phase.brake['deadline']-r.phase.brake['abort_s'])

    def test_either_speed_or_unconfirmed_apply_is_not_success(self):
        r=self.r;r.position(0.,.1);r.cycle()
        for progress in (10.,20.,30.):r.position(progress,1.);r.cycle()
        r.position(r.plan.route.length-.2,.21)
        for _ in range(21):r.cycle()
        self.assertFalse(r.boundary.normal_stop_candidate())
        r.position(r.plan.route.length-.2,0.,gt_speed=.21)
        for _ in range(21):r.cycle()
        self.assertFalse(r.boundary.normal_stop_candidate())
        r.position(r.plan.route.length-.2);count=len(r.boundary.endpoint_rows);r.loop.step()
        self.assertEqual(count,len(r.boundary.endpoint_rows))

    def test_wrong_binding_or_sensor_clock_denied(self):
        r=self.r;read=r.lease.read
        def stale(clock,**kw):
            e,s,d=read(clock,**kw);return replace(e,ego=replace(e.ego,stamp=replace(e.ego.stamp,frame=clock.frame-1))),s,d
        with patch.object(r.lease,'read',side_effect=stale):r.loop.step()
        self.assertEqual({},r.core.endpoint.step_counts);self.assertEqual(0,r.boundary.normal_requests)
        with self.assertRaises(ValueError):require_scope(NS(id=17),r.phase,r.plan)

    def test_endpoint_permission_never_overrides_proposal_or_budget(self):
        r=self.r;r.phase.epoch=1201;r.loop.step()
        self.assertTrue(r.pg.fault.is_set());self.assertEqual(0,r.boundary.normal_requests)


if __name__=='__main__':unittest.main()
