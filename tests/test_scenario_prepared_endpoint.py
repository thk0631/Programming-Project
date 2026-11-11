"""P1A production codec/core/session/actuator; explicit external doubles only.

Positions and times are synthetic, not CARLA dynamics or fresh sensor evidence.
No approval receipt, native process, network participant or model is created.
"""
from dataclasses import asdict,replace
import json
import math
from pathlib import Path
import tempfile
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch

from autonomy.scenario_endpoint import PROFILE,CONFIG,load_prepared_endpoint,require_offline
from autonomy.adapters.scenario_bridge import load_prepared_endpoint_bridge,load_stationary_lead_bridge
from autonomy.adapters.scenario_endpoint_runtime import create_prepared_endpoint_session,prepared_endpoint_sensors
from autonomy.adapters.scenario_runtime import PacedWorld,prepare_xosc,validate_approval
from autonomy.adapters.scenario_phase import PhaseGuard,PhaseContract,RemotePhase,OfflinePhaseLink
from autonomy.adapters.scenario_dds import ScenarioDdsCore,ScenarioDdsPeer
from autonomy.adapters.scenario_ros2_node import create_scenario_io
from autonomy.adapters.scenario_worker import OwnedScenarioWorker,WorkerHandle
from autonomy.ros2_contract import (ScenarioBinding,ScenarioEndpointRequest,encode_scenario_request,
    decode_scenario_request,scenario_reply_from_core,encode_scenario_reply)
from autonomy.sensor_contract import EgoEstimate,SimulationClock
from autonomy.types import Source,Point
import test_scenario_bridge as bridge_fixture
from test_scenario_backend import SteadyDouble
from test_scenario_dds import Bus,manual_start
from test_scenario_actuation import World,API,transform

ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=[]


class Rig:
    def __init__(self):
        self.tmp=tempfile.TemporaryDirectory();self.out=Path(self.tmp.name)
        self.plan=load_prepared_endpoint(ROOT,profile=PROFILE)
        self.binding=ScenarioBinding('offline-p1a','offline-p1a',17,3,self.plan.binding.config_sha256)
        self.clock=SteadyDouble();self.clock.value=0.
        self.pg=PhaseGuard(self.clock,offline_only=True);self.cg=PhaseGuard(self.clock,offline_only=True)
        self.cg.bind_session_deadline(40.)
        self.remote=RemotePhase(self.binding,self.cg)
        self.phase=PhaseContract(self.binding,self.pg,OfflinePhaseLink(self.remote),offline_only=True)
        self.raw=World();self.raw.evidence_source='TEST_DOUBLE_NOT_CARLA';self.raw.frame=19
        self.ticks=0;self.progress=0.;self.sensor_speed=0.;self.sensor_offset=0.
        self.closed=False;self.stops=[];self.worker_stops=0
        for actor,point in ((self.raw.ego,self.plan.start),(self.raw.lead,self.plan.stationary_actor)):
            actor.x=point['x_m'];actor.y=-point['y_m']
            def pose(a=actor,p=point):
                t=transform(a.x,a.y);t.rotation.yaw=-math.degrees(p['yaw_rad'])
                t.get_forward_vector=lambda:NS(x=math.cos(p['yaw_rad']),y=-math.sin(p['yaw_rad']),z=0.)
                return t
            actor.get_transform=pose
        self.raw.get_actor=lambda i:{3:self.raw.ego,4:self.raw.lead}.get(i)
        oldmap=self.raw.get_map
        def roadmap():
            m=oldmap();m.name='Town02'
            m.get_waypoint=lambda vertex,**kw:NS(is_junction=False,road_id=12,lane_id=-1,lane_width=4.,
                transform=transform(vertex.x,-self.plan.start['y_m']))
            return m
        self.raw.get_map=roadmap
        spawn=self.raw.spawn_actor
        def typed(*a,**kw):
            s=spawn(*a,**kw);s.type_id='sensor.other.collision';return s
        self.raw.spawn_actor=typed
        def tick(*,seconds=None):
            self.ticks+=1;self.clock.advance(.001);self.raw.frame+=1;return self.raw.frame
        self.raw.tick=tick
        pacer=NS(request=lambda fn:(fn(),{'test_double':True}))
        self.world=PacedWorld(self.raw,self.out,pacer,phase_contract=self.phase)
        self.bus=Bus();api=self.bus.api()
        self.pio=create_scenario_io(self.binding,'peer',self.pg,_test_api=api)
        self.cio=create_scenario_io(self.binding,'core',self.cg,_test_api=api)
        self.core=ScenarioDdsCore(self.binding,load_prepared_endpoint_bridge(ROOT,profile=PROFILE),self.cio,time_contract='sr_step_bound_v1')
        for obj in (self.pg,self.cg,self.pio,self.cio):manual_start(obj)
        self.process=NS(exit=None)
        def stop():self.worker_stops+=1;self.core.close()
        def wait(t):self.process.exit=0;return 0
        def spawn_worker(session,worker,token):
            self.core.start();return WorkerHandle(session,worker,token,lambda:True,lambda:self.process.exit,stop,wait)
        worker=OwnedScenarioWorker(self.binding.session_id,'offline-core',spawn_worker,close_timeout_s=.2)
        self.peer=ScenarioDdsPeer(self.binding,self.pio,worker,time_contract='sr_step_bound_v1')
        def pump(seconds):
            self.pio.pump_once();self.cio.pump_once()
            self.core.process_once();self.clock.advance(.001)
            self.cio.pump_once();self.pio.pump_once()
        self.pio.wait=pump
        rig=self
        class Lease:
            start_clock=rig.now()
            endpoint_binding=rig.plan.binding
            closed=False
            def read(_,clock,*,phase_wait=None):
                if clock.frame==20:return EgoEstimate('INITIALIZING',None),None,{}
                e,_,c=bridge_fixture.ScenarioBridgeTests().inputs(clock.frame,rig.sensor_speed,80.)
                point=rig.plan.route.at(rig.progress)
                e=replace(e,ego=replace(e.ego,position=Point(point.x_m,point.y_m+rig.sensor_offset),yaw_rad=rig.plan.start['yaw_rad']))
                return e,None,dict(live_inference=dict(status='SUCCESS',frame=clock.frame,timestamp_s=clock.timestamp_s),
                    evidence='SYNTHETIC_SENSOR_DOUBLE_NOT_ACTUAL')
            def close(_):_.closed=True;return {'errors':[]}
        self.lease=Lease()
        def sensors(*args):return self.lease
        sensors.endpoint_binding=self.plan.binding
        self.session=create_prepared_endpoint_session(profile=PROFILE,root=ROOT,session_id=self.binding.session_id,
            world=self.world,current_world=lambda:self.world,ego=self.raw.ego,stationary_actor=self.raw.lead,
            output=self.out/'session',sensor_factory=sensors,peer=self.peer,phase=self.phase,carla_api=API,
            exclusive_writer_check=lambda:True,stop_scenario=lambda:self.stops.append(True))
        try:self.loop=self.session.claim(self.raw.ego)
        except BaseException:
            self.world.close();self.tmp.cleanup()
            raise
        self.boundary=self.loop.boundary
        for _ in range(3):self.loop.step();self.world.tick()
        if self.loop.termination.request:raise AssertionError(self.loop.termination.request)

    def now(self):
        s=self.raw.get_snapshot();return SimulationClock(s.timestamp.elapsed_seconds,s.frame)

    def position(self,progress,speed=0.,gt_speed=None):
        self.progress=progress;self.sensor_speed=speed
        p=self.plan.route.at(progress);self.raw.ego.x=p.x_m;self.raw.ego.y=-p.y_m
        self.raw.ego.speed=speed if gt_speed is None else gt_speed

    def cycle(self):
        command=self.loop.step()
        self.world.tick()
        self.boundary.confirm_previous(self.now())
        return command

    def approach_endpoint(self):
        # Position injection is an explicit test fixture, not physical movement.
        for progress in (0.,10.,20.,30.,self.plan.route.length-.2):
            self.position(progress);self.cycle()

    def close(self):
        if self.closed:return
        self.closed=True
        self.cleanup=self.loop.close();self.world.close();self.tmp.cleanup()


class BindingTests(unittest.TestCase):
    def test_sensor_factory_binds_existing_lease_without_early_creation(self):
        with patch('autonomy.adapters.scenario_sensors.BorrowedSensorLease') as lease:
            factory=prepared_endpoint_sensors(profile=PROFILE,root=ROOT,session_id='offline-p1a',
                carla_api=API,backend=object())
            lease.assert_not_called()
            self.assertEqual(load_prepared_endpoint(ROOT,profile=PROFILE).binding,factory.endpoint_binding)
            world,ego,folder=object(),object(),object()
            self.assertIs(lease.return_value,factory(world,ego,folder))
            self.assertEqual((world,ego,folder),lease.call_args.args)
            self.assertEqual(factory.endpoint_binding,lease.call_args.kwargs['prepared_route'].binding)

    def test_explicit_profile_pins_source_slice_geometry_no_controller_on_peer(self):
        p=load_prepared_endpoint(ROOT,profile=PROFILE)
        self.assertAlmostEqual(40.,p.route.length,delta=.1)
        self.assertEqual((12,-1),(p.start['road_id'],p.end['lane_id']))
        self.assertGreater(math.dist((p.end['x_m'],p.end['y_m']),(p.stationary_actor['x_m'],p.stationary_actor['y_m'])),30.)
        self.assertFalse(p.config['default_enabled']);self.assertFalse(p.config['actual_enabled'])
        with self.assertRaises(ValueError):load_prepared_endpoint(ROOT,profile='remote_follow_limited_v1')

    def test_config_route_hash_map_coordinates_scope_tamper(self):
        original=json.loads((ROOT/CONFIG).read_bytes())
        for change in ({'route_sha256':'0'*64},{'map':'Town03'},{'coordinate_system':'carla'},
                       {'dt_s':.1},{'last_point':40},{'profile':'legacy'},{'actual_enabled':True}):
            with self.subTest(change=change),tempfile.TemporaryDirectory() as folder:
                root=Path(folder);(root/'config/scenarios').mkdir(parents=True)
                (root/'config/m1_route.json').write_bytes((ROOT/'config/m1_route.json').read_bytes())
                (root/CONFIG).write_text(json.dumps(dict(original,**change)),encoding='utf-8')
                with self.assertRaises(ValueError):load_prepared_endpoint(root,profile=PROFILE)

    def test_offline_xosc_uses_prepared_poses_without_changing_original(self):
        import hashlib,xml.etree.ElementTree as ET
        source=ROOT/'config/scenarios/m4_town02_stationary_lead.xosc';h=hashlib.sha256(source.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as f:
            path=prepare_xosc(ROOT,f,'offline-p1a',follow_window=True,prepared_endpoint=True)
            tree=ET.parse(path);p=load_prepared_endpoint(ROOT,profile=PROFILE)
            node=tree.find(".//Private[@entityRef='lead']//WorldPosition")
            self.assertEqual(p.stationary_actor['x_m'],float(node.get('x')))
            self.assertEqual([],tree.findall('.//SimulationTimeCondition[@value="18"]'))
        self.assertEqual(h,hashlib.sha256(source.read_bytes()).hexdigest())
        with self.assertRaises(ValueError):validate_approval(dict(phase_brake_profile=PROFILE))


class ConnectedEndpointTests(unittest.TestCase):
    def setUp(self):self.r=Rig()
    def tearDown(self):self.r.close()

    def test_twenty_request_single_core_proposal_apply_readback_and_acks(self):
        r=self.r
        command=r.loop.step()
        self.assertGreater(command.throttle,0.)
        self.assertAlmostEqual(20/3.6,r.core.endpoint.core.follow.controller.previous_target)
        self.assertEqual((1,0),(r.boundary.normal_requests,r.boundary.normal_confirmations))
        self.assertFalse(r.boundary.normal_stop_candidate())
        r.world.tick();r.boundary.confirm_previous(r.now())
        self.assertEqual((1,1,3),(r.boundary.normal_requests,r.boundary.normal_confirmations,len(r.phase.link.records)))
        self.assertEqual(r.peer.tracker.consumed,r.core.endpoint.step_counts)
        self.assertEqual([1],list(r.core.endpoint.step_counts.values()))

    def test_endpoint_hold_both_origins_then_normal_terminal_and_cleanup(self):
        r=self.r;r.approach_endpoint()
        self.assertEqual(1,r.boundary.endpoint_completion.hold.samples)
        for _ in range(19):
            self.assertFalse(r.boundary.normal_stop_candidate());r.cycle()
        self.assertFalse(r.boundary.normal_stop_candidate())
        r.cycle();self.assertTrue(r.boundary.normal_stop_candidate())
        self.assertEqual(21,r.boundary.endpoint_completion.hold.samples)
        self.assertAlmostEqual(1.,r.boundary.endpoint_completion.last['hold']['duration_s'])
        self.assertGreater(r.boundary.endpoint_gt['gap']['longitudinal_gt_gap_m'],4.5)
        count=r.boundary.normal_requests;ticks=r.ticks
        r.loop.step();self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.loop.termination.request['reason'])
        self.assertIsNone(r.loop.termination.result)
        r.world.tick();r.loop.step()
        self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.loop.termination.result['status'])
        self.assertTrue(r.loop.termination.result['brake_confirmed']);self.assertFalse(r.pg.fault.is_set())
        self.assertEqual('TERMINAL',r.phase.brake['kind']);self.assertIsNone(r.phase.brake['abort_s'])
        self.assertEqual(ticks+1,r.ticks);self.assertEqual(count,r.boundary.normal_requests)
        self.assertEqual([1]*count,list(r.core.endpoint.step_counts.values()))
        self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
        self.assertEqual(3*count,len(r.phase.link.records));self.assertEqual([True],r.stops)
        evidence=dict(kind='SYNTHETIC_CONNECTED_ENDPOINT_NOT_ACTUAL',termination=r.loop.termination.result,
            normal_requests=count,normal_confirmations=r.boundary.normal_confirmations,
            steps=dict(r.core.endpoint.step_counts),consumes=dict(r.peer.tracker.consumed),
            endpoint_rows=r.boundary.endpoint_rows,phase_events=list(r.phase.events))
        r.close();self.assertTrue(r.lease.closed);self.assertEqual(1,r.worker_stops)
        external=dict(owned_sensors_clean=True,worker_clean=True,scenario_actors_clean=True,world_restored=True,
                      runner_exit_ok=True,server_exit_ok=True,ports_released=True)
        # Explicit external cleanup attestations below are doubles, never actual restoration.
        finish=r.boundary.finish(**external)
        self.assertEqual('ENDPOINT_OFFLINE_PASS',finish['status'])
        self.assertEqual('NOT_PASSED',r.boundary.finish(**dict(external,world_restored=False))['status'])
        evidence.update(cleanup=r.cleanup,finish=finish);EVIDENCE.append(evidence)

    def test_endpoint_cap_precedes_free_twenty_request(self):
        r=self.r
        e,_,_=r.lease.read(r.now())
        with self.assertRaisesRegex(ValueError,'ENDPOINT_SENSOR_ROUTE_CORRIDOR'):
            r.plan.proof(replace(e.ego,position=r.plan.route.at(30.)),0)
        # Route.project deliberately searches near its prior segment. A 30m
        # teleport is outside that contract; advance the synthetic hint locally.
        for progress in (0.,10.,20.,30.):
            r.position(progress,speed=4. if progress else 0.);r.cycle()
        target=r.boundary.endpoint_pending
        # Confirmation credited the sample, so pending is already consumed.
        self.assertIsNone(target)
        self.assertIsNone(r.loop.termination.request, str(r.loop.termination.request))
        value=r.core.endpoint.core.follow.controller.previous_target
        self.assertGreater(value,0.);self.assertLess(value,20/3.6)
        r.position(r.plan.route.length-.2);command=r.cycle()
        self.assertEqual((0.,1.),(command.throttle,command.brake))
        self.assertTrue(r.boundary.endpoint_completion.last['normal_endpoint_stop'])

    def test_legacy_sensor_read_with_constructor_default_driving_scope(self):
        # The old R84 fixture uses __new__, omitting the R85 constructor's
        # driving=False. Supply that exact default, not a relaxed read guard.
        from autonomy.adapters.scenario_sensors import BorrowedSensorLease
        import test_scenario_local_restart as legacy
        case=legacy.MeasuredGroundTests('test_production_sensor_read_rejected_calibration_calls_existing_abort')
        case.setUp()
        with patch.object(BorrowedSensorLease,'driving',False,create=True):
            case.test_production_sensor_read_rejected_calibration_calls_existing_abort()

    def test_deferred_cleanup_failure_vetoes_endpoint(self):
        r=self.r;r.approach_endpoint()
        for _ in range(20):r.cycle()
        r.loop.step();r.world.tick();r.loop.step()
        with patch.object(r.phase,'close_deferred',return_value=[{'errors':['DEFERRED_NOT_CLOSED']}]):
            result=r.loop.close()
        self.assertEqual('NOT_PASSED',result['follow_termination']['status'])

    def test_either_speed_and_sensor_gt_position_mismatch_never_complete(self):
        r=self.r;r.approach_endpoint()
        for _ in range(22):r.position(r.plan.route.length-.2,0.,gt_speed=.21);r.cycle()
        self.assertFalse(r.boundary.normal_stop_candidate())
        r.sensor_offset=.4
        for _ in range(22):r.position(r.plan.route.length-.4);r.cycle()
        self.assertFalse(r.boundary.endpoint_completion.last['position_ok'])

    def test_forced_final_brake_is_not_endpoint_success(self):
        r=self.r;r.cycle();r.loop._begin_stop('TIME_WINDOW_EXPIRED',r.now());r.world.tick();r.loop.step()
        self.assertTrue(r.loop.termination.result['brake_confirmed'])
        self.assertEqual('NOT_PASSED',r.loop.termination.result['status'])

    def test_endpoint_command_api_return_does_not_credit_hold(self):
        r=self.r;r.approach_endpoint();n=r.boundary.endpoint_completion.hold.samples
        r.loop.step()
        self.assertEqual(n,r.boundary.endpoint_completion.hold.samples)
        self.assertFalse(r.boundary.normal_stop_candidate())

    def test_readback_mismatch_no_success_and_owner_brake(self):
        r=self.r;r.loop.step();r.world.tick()
        with patch.object(r.raw.ego,'get_control',return_value=API.VehicleControl(throttle=.7,brake=0.,steer=0.)):
            r.loop.step()
        self.assertFalse(r.boundary.normal_stop_candidate());self.assertTrue(r.pg.fault.is_set())
        self.assertEqual(0,r.boundary.normal_confirmations)

    def test_late_reply_no_consume_or_normal_apply(self):
        r=self.r;step=r.core.endpoint.core.follow.controller.step
        def late(*a,**k):r.clock.advance(.201);return step(*a,**k)
        with patch.object(r.core.endpoint.core.follow.controller,'step',side_effect=late):r.loop.step()
        self.assertEqual({},r.peer.tracker.consumed);self.assertEqual(0,r.boundary.normal_requests)
        self.assertTrue(r.pg.fault.is_set());self.assertAlmostEqual(.2,r.phase.brake['deadline']-r.phase.brake['abort_s'])

    def test_stale_or_missing_sensor_clock_blocks_without_step(self):
        r=self.r;read=r.lease.read
        def bad(clock,**kw):
            e,s,d=read(clock,**kw);return replace(e,ego=replace(e.ego,stamp=replace(e.ego.stamp,frame=clock.frame-1))),s,d
        with patch.object(r.lease,'read',side_effect=bad):r.loop.step()
        self.assertEqual({},r.core.endpoint.step_counts);self.assertEqual(0,r.boundary.normal_requests)

    def test_duplicate_and_gap_frame_never_credit_endpoint(self):
        r=self.r;r.cycle();count=r.boundary.normal_requests
        r.raw.frame+=1;r.loop.step()
        self.assertEqual(count,r.boundary.normal_requests);self.assertTrue(r.pg.fault.is_set())
        self.assertFalse(r.boundary.normal_stop_candidate())

    def test_duplicate_same_frame_stops_without_second_core_step(self):
        r=self.r;r.loop.step();r.loop.step()
        self.assertEqual(1,sum(r.core.endpoint.step_counts.values()))
        self.assertEqual(1,r.boundary.normal_requests)
        self.assertTrue(r.pg.fault.is_set());self.assertFalse(r.boundary.normal_stop_candidate())

    def test_missing_clock_or_illegal_lead_is_rejected_by_endpoint_codec(self):
        r=self.r;e,_,_=r.lease.read(r.now());c=r.now()
        for clock in (None,SimulationClock(float('nan'),c.frame)):
            with self.assertRaises((ValueError,TypeError)):
                encode_scenario_request(ScenarioEndpointRequest(r.binding,'bad',clock,e,None,r.plan.binding))
        _,lead,_=bridge_fixture.ScenarioBridgeTests().inputs(c.frame)
        with self.assertRaises(ValueError):
            encode_scenario_request(ScenarioEndpointRequest(r.binding,'bad',c,e,lead,r.plan.binding))

    def test_post_codec_progress_forgery_is_rejected_before_actuation(self):
        r=self.r
        def corrupt(topic,wire):
            env=json.loads(wire)
            if env.get('kind')=='reply' and env['payload']['detail']['state']=='RUNNING':
                p=env['payload']['detail']['prepared_route'];p['progress_m']+=1.;p['remaining_m']-=1.
                wire=json.dumps(env)
            return [wire]
        r.bus.filter=corrupt;r.loop.step()
        self.assertEqual(1,sum(r.core.endpoint.step_counts.values()))
        self.assertEqual(0,r.boundary.normal_requests);self.assertTrue(r.pg.fault.is_set())

    def test_late_native_return_preserves_p0_then_one_owner_brake(self):
        r=self.r;r.loop.step();n=r.ticks;native=r.raw.tick
        def late(**kw):r.clock.value=r.pg.deadline+.001;return native(**kw)
        with patch.object(r.raw,'tick',side_effect=late):r.world.tick()
        self.assertEqual('CYCLE_DEADLINE',r.pg.reason)
        self.assertEqual('ABORT_RETURNED',r.phase.stage);self.assertEqual(0,r.boundary.normal_confirmations)
        r.loop.step();r.world.tick();r.loop.step()
        self.assertEqual(n+2,r.ticks);self.assertEqual('NOT_PASSED',r.loop.termination.result['status'])
        self.assertTrue(r.loop.termination.result['brake_confirmed'])
        self.assertEqual(1,sum(r.peer.tracker.consumed.values()))
        r.loop.step();self.assertEqual(n+2,r.ticks)

    def test_unexpected_traffic_signal_veto_even_in_endpoint_scope(self):
        r=self.r;r.raw.ego.is_at_traffic_light=lambda:True;r.loop.step()
        self.assertEqual(0,r.boundary.normal_requests);self.assertTrue(r.pg.fault.is_set())
        self.assertIn('UNEXPECTED_TRAFFIC_OR_SIGNAL',r.boundary.abort_reason)

    def test_cleanup_error_vetoes_terminal_candidate_without_repeated_stop(self):
        r=self.r;r.approach_endpoint()
        for _ in range(20):r.cycle()
        r.loop.step();r.world.tick();r.loop.step()
        with patch.object(r.lease,'close',return_value={'errors':['SENSOR_CLOSE_FAILED']}):
            result=r.loop.close()
        self.assertEqual('NOT_PASSED',result['follow_termination']['status'])
        self.assertEqual([True],r.stops)

    def test_wrong_route_binding_rejected_before_controller(self):
        r=self.r;request=r.peer.observe
        def wrong(e,s,c,**kw):return request(e,s,c,endpoint=replace(r.plan.binding,route_id='wrong'))
        with patch.object(r.peer,'observe',side_effect=wrong):r.loop.step()
        self.assertEqual({},r.core.endpoint.step_counts);self.assertEqual({},r.peer.tracker.consumed)

    def test_stationary_actor_loss_or_unexpected_signal_remains_veto(self):
        r=self.r;r.raw.lead.is_alive=False;r.loop.step()
        self.assertEqual(0,r.boundary.normal_requests);self.assertFalse(r.boundary.normal_stop_candidate())

    def test_foreign_actual_world_and_legacy_approval_cannot_enable_profile(self):
        r=self.r
        with patch.object(r.raw,'evidence_source','CARLA_ACTUAL'):
            with self.assertRaises(ValueError):require_offline(r.world,r.phase)
        with patch.object(r.raw,'get_map',return_value=NS(name='Town03')):
            with self.assertRaises(ValueError):r.plan.verify(r.world,r.binding)


if __name__=='__main__':unittest.main()
