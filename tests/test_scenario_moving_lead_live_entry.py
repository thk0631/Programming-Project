"""P1E live entry only; all external CARLA/ROS/process ports remain doubles."""
import copy,json,math,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace as NS
from dataclasses import replace
from unittest.mock import patch
import test_scenario_endpoint_live_entry as entry
import test_scenario_runtime as fixtures
from autonomy.scenario_moving_lead import PROFILE,SCOPE,load_moving_lead,require_authority
from autonomy.adapters import scenario_live3_authority as auth
from autonomy.adapters.scenario_moving_lead_runtime import MovingLeadEvidence,MovingLeadTermination,verify_live_map
from autonomy.adapters.scenario_runtime import prepare_xosc,runner_type,validate_approval,finalize_result
from autonomy.sensor_contract import SimulationClock
ROOT=Path(__file__).resolve().parents[1]

def approval():
    a=entry_original();a.update(auth.scope_for(PROFILE));a['criteria']=auth.criteria_for(PROFILE);return a
entry_original=entry.approval

class MovingEntryTests(unittest.TestCase):
    def test_authority_profile_speed_budget_draft_blocked(self):
        a=approval();auth.validate(a);validate_approval(a)
        for change in ({'execution_authorized':False},{'requested_speed_kmh':20},{'normal_cycles':602},
                {'scope':'REMOTE_FOLLOW_LIMITED'},{'session_id':'old'},{'max_automatic_retries':1}):
            with self.subTest(change=change),self.assertRaises(ValueError):auth.validate({**a,**change})
        plan=load_moving_lead(ROOT,live=True)
        from autonomy.ros2_contract import ScenarioBinding
        b=ScenarioBinding(a['run_id'],a['session_id'],17,3,plan.sha256)
        with self.assertRaises(ValueError):require_authority(plan,NS(offline_only=True),b,'core')
        self.assertFalse(load_moving_lead(ROOT).config['actual_enabled'])
        self.assertEqual(20/3.6,load_moving_lead(ROOT).config['requested_speed_mps'])
        self.assertEqual((361,1201),(auth.scope_for(auth.REMOTE_FOLLOW_PROFILE)['normal_cycles'],auth.scope_for(auth.ENDPOINT_PROFILE)['normal_cycles']))

    def test_real_runtime_peer_and_core_factory_seams(self):
        plan=load_moving_lead(ROOT,live=True)
        proxy=NS(binding=NS(config_sha256=plan.sha256))
        with patch.object(entry,'approval',approval),patch.object(entry,'load_prepared_endpoint',return_value=proxy):
            entry.EntryTests.test_actual_runtime_binding_with_external_context_and_process(self)
        from autonomy.adapters.scenario_phase import PhaseGuard,RemotePhase
        from autonomy.adapters.scenario_ros2_node import create_scenario_io,load_scenario_dds_core
        from autonomy.ros2_contract import ScenarioBinding
        from test_scenario_backend import SteadyDouble
        from test_scenario_dds import Bus
        clock=SteadyDouble();clock.value=0.;a=approval()
        b=ScenarioBinding(a['run_id'],a['session_id'],17,3,plan.sha256)
        authority=auth.LiveAuthority(auth._SEAL,ROOT,a,'3'*64,auth.Lease(580.,600.,clock),'core',b)
        guard=PhaseGuard(clock,live_authority=authority);io=create_scenario_io(b,'core',guard,_test_api=Bus().api())
        RemotePhase(b,guard)
        core=load_scenario_dds_core(ROOT,b,io,requested_speed_mps=10/3.6)
        self.assertEqual(plan.sha256,core.endpoint.core.moving_lead_plan.sha256)
        with self.assertRaises(ValueError):load_scenario_dds_core(ROOT,b,io,requested_speed_mps=20/3.6)
        with self.assertRaises(ValueError):load_scenario_dds_core(ROOT,replace(b,core_config_sha256='f'*64),io,requested_speed_mps=10/3.6)
        core.close()

    def test_official_runner_sensor_boundary_and_sr_start_parameter(self):
        plan=load_moving_lead(ROOT,live=True);a=approval();values={}
        world=NS(get_actors=lambda:NS(filter=lambda pattern:[NS(attributes={'role_name':'lead'})]),
            get_spectator=lambda:NS(set_transform=lambda value:None))
        actor=NS(id=3,get_transform=lambda:fixtures.API.Transform(fixtures.Vector(x=0.,y=0.,z=0.),NS()))
        class Base:
            def _prepare_ego_vehicles(self,vehicles):self.ego_vehicles=[actor]
        provider=NS(request_new_actors=lambda:[],get_world=lambda:world,
            update_osc_global_params=values.update,get_osc_global_param_value=values.get)
        cls=runner_type(Base,provider,NS(blackboard=NS(Blackboard=lambda:NS(ActorsWithController={}))),fixtures.API)
        runner=cls.__new__(cls);captured={};phase=object()
        with tempfile.TemporaryDirectory() as d:
            runner.root=ROOT;runner.output=Path(d);runner.approval=a;runner.world=world
            runner.brake_only=False;runner.phase_diagnostic=True;runner.endpoint_prepared=None;runner.moving_lead_plan=plan
            runner.backend=object();runner.weather_gate=None;runner.manager=NS(stop_scenario=lambda:None)
            runner.lifecycle=NS(record=lambda *a,**kw:None,call=lambda name,fn:fn())
            def session(*args,**kw):captured.update(args=args,kw=kw);return NS()
            runner.phase_runtime=NS(bind=lambda *a,**kw:None,profile=PROFILE,child=NS(phase=phase),
                initial_ticks=NS(phase=None),session_options=lambda:{},create_session=session)
            runner._prepare_ego_vehicles([])
            self.assertIs(plan,captured['kw']['moving_lead_plan'])
            with patch('autonomy.adapters.scenario_runtime.BorrowedSensorLease') as sensor:
                captured['args'][5](world,actor,Path(d));self.assertIs(plan,sensor.call_args.kwargs['moving_lead_plan'])
            with patch('autonomy.adapters.scenario_moving_lead_runtime.MovingLeadActuation') as boundary:
                captured['kw']['live_boundary_factory'](world,actor,Path(d),lambda:None)
                self.assertIs(plan,boundary.call_args.args[3]);self.assertIs(phase,boundary.call_args.kwargs['phase_contract'])
            import sys
            with patch.dict(sys.modules,{'srunner.tools.openscenario_parser':NS(ParameterRef=lambda value:int(value))}):
                self.assertTrue(captured['kw']['moving_start'](SimulationClock(1.,20)))
            self.assertEqual({'projectMovingLeadActive':1},values)

    def test_official_xosc_copy_schema_and_stages(self):
        import xml.etree.ElementTree as ET
        from lxml import etree
        with tempfile.TemporaryDirectory() as d:
            path=prepare_xosc(ROOT,Path(d),'offline-p1e-live-entry',follow_window=True,moving_lead_live=True)
            tree=ET.parse(path)
            self.assertEqual(['lead'],[x.get('entityRef') for x in tree.findall('.//ManeuverGroup/Actors/EntityRef')])
            self.assertEqual(['0.0','4.0','7.0','12.0'],[x.get('delay') for x in tree.findall('.//Event/StartTrigger/ConditionGroup/Condition')])
            self.assertEqual(['2.0','0.5','0.0','1.5'],[x.get('value') for x in tree.findall('.//Event//AbsoluteTargetSpeed')])
            self.assertEqual([],tree.findall('.//SimulationTimeCondition[@value="18"]'))
            schema=ROOT/'results/dependencies/scenario_runner-v0.9.16/srunner/openscenario/OpenSCENARIO.xsd'
            self.assertTrue(schema.is_file(),str(schema))
            etree.XMLSchema(etree.parse(str(schema))).assertValid(etree.parse(str(path)))

    def test_live_map_lane_heading_and_junction(self):
        plan=load_moving_lead(ROOT,live=True)
        angle=math.atan2(plan.route.points[1].y_m-plan.route.points[0].y_m,plan.route.points[1].x_m-plan.route.points[0].x_m)
        def wp(loc,**kw):return NS(road_id=12,lane_id=-1,is_junction=False,transform=NS(location=loc,rotation=NS(yaw=-math.degrees(angle))))
        m=NS(name='Town02',get_waypoint=wp);world=NS(id=17,get_map=lambda:m);api=NS(Location=lambda **kw:NS(**kw))
        self.assertEqual(len(plan.route.points),len(verify_live_map(world,api,plan)['points']))
        m.get_waypoint=lambda loc,**kw:replace_waypoint(wp(loc),lane_id=1)
        with self.assertRaises(ValueError):verify_live_map(world,api,plan)

    def test_confirmed_sequence_not_time_or_stationary_success(self):
        e=MovingLeadEvidence()
        def row(frame,t,**kw):
            r=dict(frame=frame,readback_frame=frame+1,matched=True,source='SENSOR_ONLY',fresh=True,time=t,
                lead_speed=2.,sensor_lead_speed=2.,ego_speed=1.,sensor_speed=1.,target=2.,gap=5.,progress=0.,throttle=.1)
            r.update(kw);e.observe(r)
        row(1,0);row(2,.05,lead_speed=.5,sensor_lead_speed=.5,target=.5)
        for f,t in ((3,.1),(4,1.1)):
            row(f,t,lead_speed=0.,sensor_lead_speed=0.,ego_speed=0.,sensor_speed=0.,target=0.,throttle=0.,gap=3.)
        self.assertTrue(e.stopped);self.assertFalse(e.complete)
        row(5,1.15,fresh=False,progress=1.);self.assertFalse(e.complete)
        row(6,1.2,progress=1.);self.assertTrue(e.complete)
        with self.assertRaises(ValueError):row(6,1.25)

    def test_terminal_and_timeout_keep_abort_latched(self):
        evidence=NS(complete=True,summary=lambda:dict(complete=True));b=NS(trial=evidence)
        import threading
        phase=NS(terminal=True,guard=NS(fault=threading.Event()));stops=[]
        t=MovingLeadTermination(lambda:stops.append(1),lambda row:None,phase,lambda:b,30.)
        t.activate(SimulationClock(1.,20))
        self.assertIsNone(t.decision(SimulationClock(2.,40),normal_stop=False))
        self.assertEqual('TIME_WINDOW_EXPIRED',t.decision(SimulationClock(31.,620),normal_stop=False))
        t.begin_stop('MOVING_LEAD_COMPLETE',SimulationClock(3.,60));phase.guard.fault.set()
        self.assertEqual('NOT_PASSED',t.complete(brake_confirmed=True)['status']);self.assertEqual([1],stops)

    def test_finalizer_requires_sequence_and_cleanup(self):
        runtime,supervisor=fixtures.RuntimeTests.finalization_evidence(self)
        counts={f'request-{i}':1 for i in range(1,5)}
        cleanup=dict(remote_core=dict(status='PASS',stop_lf=True,errors=[],step_counts=counts),consumed=counts,ack_count=12,
            core=dict(worker=dict(status='PASS'),io=dict(status='PASS')),context=dict(status='PASS'),errors=[])
        runtime.update(scope=SCOPE,status='RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP',errors=[],actual_driving='EXERCISED',ros2_in_control_path=True,
            live3_termination=dict(status='MOVING_LEAD_COMPLETE',brake_confirmed=True),live3_cleanup=cleanup,
            diagnostic_requests=4,diagnostic_confirmations=4,weather_precheck=dict(status='PASS'),world_restored=True,
            worker_cleanup=dict(exit_code=0,alive=False,forced_kill=False,failure=None,errors=[]),
            actor_preparation=dict(ready=True),diagnostic_cleanup=dict(sensors=dict(errors=[])),
            moving_lead=dict(status='PASS',complete=True,pre_drive_brake_confirmed=True,collision_cleanup=True))
        self.assertEqual('PASS',finalize_result(runtime,supervisor)['status'])
        for change in ({'moving_lead':{}},{'diagnostic_confirmations':3},{'world_restored':False},{'live3_cleanup':{}},{'errors':['late']}):
            self.assertEqual('NOT_PASSED',finalize_result({**runtime,**change},supervisor)['status'])

def replace_waypoint(value,**kw):
    for k,v in kw.items():setattr(value,k,v)
    return value

class LiveMovingRig:
    """Existing P1E bus/kinematic fixture, sealed production authorization seams."""
    def __init__(self):
        import test_scenario_moving_lead as fixture
        from autonomy.adapters.scenario_dds import ScenarioDdsPeer,ScenarioDdsCore
        from autonomy.adapters.scenario_moving_lead_runtime import create_moving_lead_session
        self.plan=load_moving_lead(ROOT,live=True)
        peer_init=ScenarioDdsPeer.__init__;core_init=ScenarioDdsCore.__init__
        def install(io,binding,role):
            g=io.guard;a=approval();a.update(run_id=binding.run_id,session_id=binding.session_id)
            g.phase_live_authority=auth.LiveAuthority(auth._SEAL,ROOT,a,'3'*64,auth.Lease(580.,600.,g.monotonic),role,binding)
            g.offline_only=False;g.profile=PROFILE
        def peer(obj,b,io,*args,**kw):install(io,b,'peer');peer_init(obj,b,io,*args,**kw)
        def core(obj,b,bridge,io,*args,**kw):install(io,b,'core');core_init(obj,b,bridge,io,*args,**kw)
        def session(**kw):
            world=kw['world'];world._world.evidence_source='EXTERNAL_CARLA_API_DOUBLE'
            kw['phase'].guard.phase_live_authority._world=world
            return create_moving_lead_session(**kw)
        with patch.object(fixture,'load_moving_lead',return_value=self.plan),\
             patch.object(ScenarioDdsPeer,'__init__',peer),patch.object(ScenarioDdsCore,'__init__',core),\
             patch.object(fixture,'create_moving_lead_session',session):
            self.rig=fixture.MovingRig()
        self.r=self.rig.r
    def close(self):self.rig.close()

class LiveSequenceTests(unittest.TestCase):
    def test_live_authorized_sequence_single_step_consume_readback_terminal(self):
        rig=LiveMovingRig();r=rig.r
        try:
            rig.rig.cycle(10.,2.,0.)
            r.position(2.,1.);rig.rig.cycle(8.,1.,1.)
            r.position(3.,2.);rig.rig.cycle(4.,-1.5,2.)
            r.position(3.5,0.)
            for _ in range(22):rig.rig.cycle(3.,0.,0.)
            self.assertTrue(r.boundary.trial.stopped);self.assertIsNone(r.loop.termination.request)
            rig.rig.cycle(3.2,0.,0.)
            self.assertFalse(r.boundary.trial.departure)
            rig.rig.cycle(5.,1.5,0.)
            r.position(4.6,.5);rig.rig.cycle(5.,1.,.5)
            self.assertTrue(r.boundary.normal_stop_candidate(),r.boundary.trial.summary())
            self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
            n=r.boundary.normal_requests;self.assertEqual(n,r.boundary.normal_confirmations)
            r.loop.step();r.world.tick();r.loop.step()
            self.assertEqual('MOVING_LEAD_COMPLETE',r.loop.termination.result['status'])
            self.assertFalse(r.phase.guard.fault.is_set());self.assertIsNone(r.boundary.abort_reason)
            self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
            self.assertEqual(1,len(rig.rig.releases));self.assertEqual(1,len(r.stops))
        finally:rig.close()

    def test_live_late_reply_and_601_apply_budget_fail_closed(self):
        for kind in ('late','budget'):
            rig=LiveMovingRig();r=rig.r
            try:
                if kind=='late':
                    step=r.core.endpoint.core.follow.controller.step
                    def late(*a,**k):r.clock.advance(.201);return step(*a,**k)
                    r.core.endpoint.core.follow.controller.step=late
                else:r.phase.epoch=601
                r.loop.step()
                self.assertTrue(r.phase.guard.fault.is_set(),kind)
                self.assertEqual(0,r.boundary.normal_requests)
                self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
                self.assertEqual(.2,r.phase.guard.cycle_budget_s)
            finally:rig.close()
