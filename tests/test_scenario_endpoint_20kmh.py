"""20kmh opt-in only. External API doubles, no native CARLA/ROS/processes."""
import copy,json,math,tempfile,unittest
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import test_scenario_prepared_endpoint as old
import test_scenario_endpoint_live_entry as low
from autonomy.scenario_endpoint import PROFILE,PROFILE_20,load_prepared_endpoint,speed_evidence,verify_map
from autonomy.adapters import scenario_live3_authority as auth
from autonomy.adapters.scenario_endpoint_runtime import EndpointActuation
from autonomy.adapters.scenario_actuation import ActuationCriteria
from autonomy.adapters.scenario_session import ScenarioSession
from autonomy.adapters.scenario_bridge import load_prepared_endpoint_bridge
from autonomy.adapters.scenario_runtime import prepare_xosc,validate_approval
from autonomy.adapters.scenario_ros2_node import load_scenario_dds_core,create_scenario_io
from autonomy.adapters.scenario_phase import PhaseGuard,RemotePhase
from autonomy.ros2_contract import ScenarioBinding
from test_scenario_backend import SteadyDouble
from test_scenario_dds import Bus
ROOT=Path(__file__).resolve().parents[1]

def approval():
    a=low.approval();a.update(auth.scope_for(PROFILE_20),requested_speed_kmh=20,criteria=auth.criteria_for(PROFILE_20))
    return a

def session(**kw):
    p=load_prepared_endpoint(kw['root'],profile=PROFILE_20,live=True)
    w=kw['world'];phase=kw['phase'];a=approval();a['session_id']=a['run_id']=kw['session_id']
    w._world.evidence_source='EXTERNAL_CARLA_API_DOUBLE'
    authority=auth.LiveAuthority(auth._SEAL,ROOT,a,'3'*64,auth.Lease(580.,600.,phase.guard.monotonic),'peer',phase.binding,w)
    phase.guard.phase_live_authority=authority;phase.guard.offline_only=False;phase.guard.profile=PROFILE_20
    def boundary(w,e,folder,validate):
        b=EndpointActuation(w,e,kw['stationary_actor'],p,folder/'endpoint',carla_api=kw['carla_api'],
            session_id=kw['session_id'],validate_session=lambda actor:validate(),exclusive_writer_check=kw['exclusive_writer_check'],
            criteria=ActuationCriteria(**a['criteria']),enabled=True,phase_contract=phase)
        b.arm(kw['session_id']);return b
    return ScenarioSession(kw['session_id'],w,kw['current_world'],ROOT,kw['output'],kw['sensor_factory'],
        expected_ego_id=kw['ego'].id,live_boundary_factory=boundary,actuation_approved=True,requested_speed_mps=20/3.6,
        follow_complete=kw['stop_scenario'],backend='offline_remote',offline_backend_factory=lambda *a:kw['peer'],
        time_contract='sr_step_bound_v1',phase_contract=phase,phase_brake_profile=PROFILE_20,prepared_route=p)

class ProfileTests(unittest.TestCase):
    def test_official_sr_session_sensor_actuator_factory_20(self):
        a=approval()
        with patch.object(low,'PROFILE',PROFILE_20),patch.object(low,'approval',return_value=a):
            low.EntryTests().test_official_sr_factory_selects_endpoint_actuator_sensor_and_session()

    def test_separate_route_config_and_exact_speed_authority(self):
        p=load_prepared_endpoint(ROOT,profile=PROFILE_20,live=True);l=load_prepared_endpoint(ROOT,profile=PROFILE,live=True)
        self.assertAlmostEqual(60,p.route.length,places=3);self.assertAlmostEqual(40,l.route.length,places=3)
        self.assertEqual(l.start,p.start);self.assertEqual(l.stationary_actor,p.stationary_actor)
        self.assertEqual(20/3.6,p.config['requested_speed_mps']);self.assertEqual(10/3.6,l.config['requested_speed_mps'])
        a=approval();auth.validate(a);validate_approval(a)
        for change in ({'requested_speed_kmh':10},{'normal_cycles':1202},{'execution_authorized':False},
                       {'phase_brake_profile':PROFILE},{'max_automatic_retries':1}):
            with self.subTest(change=change),self.assertRaises(ValueError):auth.validate({**a,**change})
        with self.assertRaises(ValueError):auth.validate({**low.approval(),'requested_speed_kmh':20})

    def test_official_xosc_copy_and_map_checks(self):
        p=load_prepared_endpoint(ROOT,profile=PROFILE_20,live=True)
        with tempfile.TemporaryDirectory() as d:
            x=prepare_xosc(ROOT,Path(d),'offline-20',follow_window=True,prepared_endpoint=True,endpoint_live=True,endpoint_profile=PROFILE_20)
            import xml.etree.ElementTree as ET
            tree=ET.parse(x)
            for role,point in (('hero',p.start),('lead',p.stationary_actor)):
                self.assertEqual(point['x_m'],float(tree.find(f".//Private[@entityRef='{role}']//WorldPosition").get('x')))
            self.assertTrue(all(float(n.get('value'))==0 for n in tree.findall('.//AbsoluteTargetSpeed')))
        def wp(loc,**kw):return NS(road_id=12,lane_id=-1,is_junction=False,transform=NS(location=loc,rotation=NS(yaw=-math.degrees(p.start['yaw_rad']))))
        m=NS(name='Town02',get_waypoint=wp);w=NS(id=2,get_map=lambda:m);api=NS(Location=lambda **kw:NS(**kw))
        self.assertEqual(32,len(verify_map(w,api,p)['points']))
        m.get_waypoint=lambda loc,**kw:replace_wp(wp(loc),is_junction=True)
        with self.assertRaises(ValueError):verify_map(w,api,p)

    def test_sealed_actual_core_loader_binds_new_profile_hash(self):
        a=approval();p=load_prepared_endpoint(ROOT,profile=PROFILE_20,live=True);clock=SteadyDouble()
        b=ScenarioBinding(a['run_id'],a['session_id'],17,3,p.binding.config_sha256)
        authority=auth.LiveAuthority(auth._SEAL,ROOT,a,'3'*64,auth.Lease(580.,600.,clock),'core',b)
        guard=PhaseGuard(clock,live_authority=authority);io=create_scenario_io(b,'core',guard,_test_api=Bus().api())
        RemotePhase(b,guard)
        core=load_scenario_dds_core(ROOT,b,io,requested_speed_mps=20/3.6)
        self.assertEqual(PROFILE_20,core.endpoint.core.prepared_route.binding.profile)
        self.assertEqual({},core.endpoint.step_counts)
        for binding,speed in ((b,10/3.6),(replace(b,core_config_sha256='f'*64),20/3.6)):
            with self.assertRaisesRegex(ValueError,'ENDPOINT_LIVE_CORE_BINDING'):load_scenario_dds_core(ROOT,binding,io,requested_speed_mps=speed)
        io.close()

    def test_actual_runtime_binding_20_with_owned_external_ports(self):
        from autonomy.adapters.scenario_live3_runtime import ActualLive3Runtime
        from autonomy.adapters.scenario_live3_process import assemble_live_child
        from autonomy.adapters.scenario_runtime import PacedWorld
        from test_scenario_live3_execution import ContextDouble
        clock=SteadyDouble();clock.value=0.;a=approval()
        a['source_manifest']={n:'4'*64 for n in ('config/m1_route.json','config/scenarios/m4_town02_stationary_lead.json')}
        with tempfile.TemporaryDirectory() as d,patch.object(auth,'verify_sources'):
            raw=old.World();raw.evidence_source='EXTERNAL_CARLA_API_DOUBLE';raw.get_actor=lambda i:raw.ego if i==raw.ego.id else raw.lead
            world=PacedWorld(raw,Path(d));owner=auth.RuntimeOwner(auth._SEAL,ROOT,a,'3'*64,auth.Lease(580.,600.,clock),Path(d))
            runtime=ActualLive3Runtime(owner,Path(d),context_factory=ContextDouble,process_factory=lambda *a:NS(folder=Path(d)),
                assembler=lambda root,authority,**kw:assemble_live_child(root,authority,_test_api=Bus().api(),**kw))
            child=runtime.bind(a['run_id'],world,raw.ego,requested_speed_mps=20/3.6)
            self.assertEqual(load_prepared_endpoint(ROOT,profile=PROFILE_20,live=True).binding.config_sha256,runtime.binding.core_config_sha256)
            self.assertEqual(.2,child.guard.cycle_budget_s);runtime.close();world.close()

def replace_wp(w,**kwargs):
    for k,v in kwargs.items():setattr(w,k,v)
    return w

class RemoteChainTests(unittest.TestCase):
    def setUp(self):
        with patch.object(old,'PROFILE',PROFILE_20),patch.object(old,'load_prepared_endpoint',side_effect=lambda root,profile:load_prepared_endpoint(root,profile=profile,live=True)),\
             patch.object(old,'load_prepared_endpoint_bridge',side_effect=lambda root,profile:load_prepared_endpoint_bridge(root,profile=profile,live=True)),\
             patch.object(old,'create_prepared_endpoint_session',side_effect=session):self.r=old.Rig()
    def tearDown(self):self.r.close()

    def test_full_remote_start_cruise_endpoint_apply_readback_and_ack(self):
        r=self.r;r.position(0,0);self.assertGreater(r.cycle().throttle,0)
        for i in range(61):r.position(5+i*(20/3.6)*.05,20/3.6);r.cycle()
        self.assertTrue(speed_evidence(r.boundary.endpoint_rows)['cruise_hold_pass'])
        for progress in (30.,40.,50.,52.):r.position(progress,3.);r.cycle()
        self.assertLess(r.core.endpoint.core.follow.controller.previous_target,20/3.6)
        r.position(r.plan.route.length-.2)
        for _ in range(21):r.cycle()
        self.assertTrue(r.boundary.normal_stop_candidate())
        self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
        self.assertTrue(all(n==1 for n in r.peer.tracker.consumed.values()))
        self.assertEqual(r.boundary.normal_requests,r.boundary.normal_confirmations)
        self.assertEqual(3*r.boundary.normal_requests,len(r.phase.link.records))
        r.loop.step();r.world.tick();r.loop.step();self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.loop.termination.result['status'])

    def test_22_not_failure_25_caution_not_abort(self):
        r=self.r;r.position(0.,0.);r.cycle()
        for speed in (22.5,25.,26.):
            r.position(2.,speed/3.6);r.cycle();self.assertFalse(r.pg.fault.is_set())
        evidence=speed_evidence(r.boundary.endpoint_rows)
        self.assertEqual(2,evidence['speed_caution_count']);self.assertFalse(r.boundary.abort_reason)
        self.assertTrue(all(c.throttle==0 for c in r.raw.ego.commands[-3:]))

    def test_late_response_keeps_point_two_abort_no_consume(self):
        r=self.r;step=r.core.endpoint.core.follow.controller.step
        def late(*a,**k):r.clock.advance(.201);return step(*a,**k)
        with patch.object(r.core.endpoint.core.follow.controller,'step',side_effect=late):r.loop.step()
        self.assertEqual({},r.peer.tracker.consumed);self.assertEqual(0,r.boundary.normal_requests)
        self.assertTrue(r.pg.fault.is_set());self.assertAlmostEqual(.2,r.phase.brake['deadline']-r.phase.brake['abort_s'])

    def test_stale_sensor_no_step_and_missing_brake_no_apply(self):
        r=self.r;read=r.lease.read
        def stale(clock,**kw):
            e,s,d=read(clock,**kw);return replace(e,ego=replace(e.ego,stamp=replace(e.ego.stamp,frame=clock.frame-1))),s,d
        with patch.object(r.lease,'read',side_effect=stale):r.loop.step()
        self.assertEqual({},r.core.endpoint.step_counts);self.assertEqual(0,r.boundary.normal_requests)

    def test_measurement_gap_does_not_create_hold(self):
        r=self.r;r.position(0.,0.);r.cycle();r.position(5.,20/3.6)
        for _ in range(61):r.cycle()
        rows=copy.deepcopy(r.boundary.endpoint_rows)
        self.assertTrue(speed_evidence(rows)['cruise_hold_pass'])
        rows[30]['clock']['frame']+=2
        self.assertFalse(speed_evidence(rows)['cruise_hold_pass'])

if __name__=='__main__':unittest.main()
