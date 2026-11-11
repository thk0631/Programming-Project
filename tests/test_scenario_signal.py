"""P1C real production functions, synthetic RGB/Bus/World; actual NOT_RUN."""
from dataclasses import asdict, replace
import hashlib
import json
from pathlib import Path
import unittest
from unittest.mock import patch
from types import SimpleNamespace as NS

from autonomy.scenario_signal import (PROFILE, SCHEMA, PreparedSignalPlan,
    RouteSignalProducer, RemoteRouteSignals, SignalInput)
from autonomy.scenario_endpoint import PROFILE as ENDPOINT, load_prepared_endpoint
from autonomy.m3_raw import FrontSensorConfig, SensorMount, RgbSpec, FrontRgbPacket, FrontRadarPacket
from autonomy.m3_signal import ColorPolicy
from autonomy.types import Signal, Source, Stamp, Point
from autonomy.sensor_contract import SimulationClock
from autonomy.ros2_contract import (ScenarioSignalRequest, ScenarioRequest, ScenarioEndpointRequest,
    encode_scenario_request, decode_scenario_request, decode_scenario_reply, ScenarioBinding)
from autonomy.adapters.scenario_bridge import ScenarioCoreBridge
from autonomy.adapters.scenario_backend import ScenarioCoreEndpoint
import test_scenario_prepared_endpoint as old
import test_ros2_scenario_contract as codec_fixture

ROOT=Path(__file__).resolve().parents[1]


def make_plan(*,stop_s=4.4,identity='synthetic-light',activate=0.):
    p=load_prepared_endpoint(ROOT,profile=ENDPOINT)
    doc=json.loads((ROOT/'config/m1_route.json').read_bytes())['route'][:21]
    camera=FrontSensorConfig('offline-rgb','camera','sensor.camera.rgb','3',
        SensorMount((1.5,0.,2.),(0.,0.,0.)),0.,RgbSpec(128,72,90.))
    h=json.loads((ROOT/'config/m3_signal_hsv_temporary.json').read_bytes())
    policy=ColorPolicy(tuple((Signal(k.lower()),*v) for k,v in h['hue_bands'].items()),
        h['min_saturation'],h['min_value'],h['minimum_pixels'],h['minimum_fraction'])
    stop=p.route.at(stop_s);lamp=p.route.at(stop_s+6.)
    binding=dict(identity=identity,activate_s=activate,stop_s=stop_s,target=dict(road=12,lane=-1,
        stop_world=[stop.x_m,-stop.y_m,0.],lamp_world_points=[
            [lamp.x_m+dx,-lamp.y_m+dy,z] for dx in (-.2,.2) for dy in (-.3,.3) for z in (2.8,4.)]))
    return PreparedSignalPlan(profile=PROFILE,route=p.route,route_points=doc,bindings=[binding],
        camera=camera,policy=policy,front_m=2.45)


def inputs(plan,frame=100,progress=0.,speed=0.,gap=80.):
    req=codec_fixture.request(frame,speed)
    e,l,c=req.estimate,req.selection,req.clock
    l=replace(l,observation=replace(l.observation,gap_m=gap))
    e=replace(e,ego=replace(e.ego,position=plan.route.at(progress),yaw_rad=load_prepared_endpoint(ROOT,profile=ENDPOINT).start['yaw_rad']))
    return e,l,c


def measurement(plan,estimate,clock,state=Signal.RED):
    rgb=plan.camera;ego=estimate.ego;roi=plan.roi(plan.geometry[0],ego)
    data=bytearray(rgb.spec.width*rgb.spec.height*4)
    pixel={Signal.RED:bytes((0,0,255,255)),Signal.GREEN:bytes((0,255,0,255)),
        Signal.YELLOW:bytes((0,255,255,255)),Signal.UNKNOWN:bytes((0,0,0,255))}[state]
    if roi:
        for y in range(roi[1],roi[3]):
            for x in range(roi[0],roi[2]):data[4*(y*rgb.spec.width+x):4*(y*rgb.spec.width+x)+4]=pixel
    packet=FrontRgbPacket(rgb.sensor_id,rgb.reference,replace(ego.stamp,source=Source.SENSOR),0.,
        rgb.spec.width,rgb.spec.height,rgb.spec.horizontal_fov_deg,'BGRA8',bytes(data))
    return RouteSignalProducer(plan).observe(packet,estimate,clock)


def signal_input(plan,sample):return SignalInput(PROFILE,plan.sha256,sample)


class SignalRig:
    def __init__(self):
        self.plan=make_plan();self.color=Signal.RED;self.override=None
        real_bridge=old.load_prepared_endpoint_bridge;real_peer=old.ScenarioDdsPeer
        real_session=old.create_prepared_endpoint_session
        def session(**kw):
            factory=kw['sensor_factory'];factory.signal_plan=self.plan
            lease=factory(None,None,None);lease.signal_plan=self.plan;lease.signal_input=None
            original_read=lease.read
            def read(clock,**opts):
                e,l,d=original_read(clock,**opts)
                if e.status=='READY':
                    sample=measurement(self.plan,e,clock,self.color)
                    if self.override is not None:sample=self.override(sample)
                    lease.signal_input=signal_input(self.plan,sample)
                return e,l,d
            lease.read=read
            return real_session(**kw,signal_plan=self.plan)
        with patch.object(old,'load_prepared_endpoint_bridge',lambda *a,**kw:real_bridge(*a,**kw,signal_plan=self.plan)),\
             patch.object(old,'ScenarioDdsPeer',lambda *a,**kw:real_peer(*a,**kw,signal_plan=self.plan)),\
             patch.object(old,'create_prepared_endpoint_session',session):
            self.r=old.Rig()

    def close(self):self.r.close()


class ConnectedTests(unittest.TestCase):
    def test_rgb_red_green2_to_single_core_apply_readback_ack_and_not_endpoint(self):
        rig=SignalRig();r=rig.r
        try:
            calls=[];original=r.core.endpoint.core.follow.controller.step
            def counted(*a,**kw):calls.append(1);return original(*a,**kw)
            r.core.endpoint.core.follow.controller.step=counted
            r.position(0.)
            red=r.cycle();self.assertEqual((0.,1.),(red.throttle,red.brake))
            self.assertFalse(r.boundary.normal_stop_candidate())
            rig.color=Signal.GREEN
            first=r.cycle();self.assertEqual((0.,1.),(first.throttle,first.brake))
            second=r.cycle();self.assertGreater(second.throttle,0.)
            self.assertEqual((3,3,9),(r.boundary.normal_requests,r.boundary.normal_confirmations,len(r.phase.link.records)))
            self.assertEqual(3,len(calls))
            self.assertEqual([1]*3,list(r.core.endpoint.step_counts.values()))
            self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
            self.assertEqual(Signal.GREEN,r.core.endpoint.core.follow.world.signal.state)
            self.assertEqual(2,r.core.endpoint.core.signal_owner.manager.green_count)
            self.assertIsNone(r.pg.reason);self.assertFalse(r.pg.fault.is_set())
            with self.assertRaises(RuntimeError):r.peer.tracker.consume()
        finally:rig.close()
        self.assertTrue(r.lease.closed);self.assertEqual(1,r.worker_stops)

    def test_bad_lane_aborts_before_step_and_blocks_automatic_resume(self):
        rig=SignalRig();r=rig.r
        try:
            rig.override=lambda sample:replace(sample,lane_id=1)
            r.position(0.);command=r.loop.step()
            self.assertEqual((0.,1.),(command.throttle,command.brake))
            self.assertTrue(r.pg.fault.is_set());self.assertEqual({},r.core.endpoint.step_counts)
            self.assertEqual(0,r.boundary.normal_requests)
            before=len(r.peer.tracker.consumed);rig.override=None;rig.color=Signal.GREEN
            r.loop.step();self.assertEqual(before,len(r.peer.tracker.consumed))
        finally:rig.close()

    def test_no_readback_is_not_apply_completion(self):
        rig=SignalRig();r=rig.r
        try:
            r.position(0.);r.loop.step()
            self.assertEqual((1,0),(r.boundary.normal_requests,r.boundary.normal_confirmations))
            self.assertFalse(r.boundary.normal_stop_candidate());self.assertEqual(2,len(r.phase.link.records))
        finally:rig.close()


class ContractTests(unittest.TestCase):
    def test_selected_plan_integrity_rejects_content_changes_without_rehashing(self):
        from autonomy.scenario_signal_trial import signal_plan
        from autonomy.route import Route
        for factory in (make_plan, lambda:signal_plan(ROOT,'offline-integrity-plan')):
            original=factory();hashes=(original.sha256,original.camera_sha256)
            original.verify_integrity()
            # Historical False omits the optional key; True includes exactly True.
            payload=dict(profile=PROFILE,route=[asdict(p) for p in original.route.points],
                lanes=original.lanes,geometry=[asdict(g) for g in original.geometry],
                camera=asdict(original.camera),front_m=original.front_m,policy=asdict(original.policy))
            if original.initial_remote_hold:payload['initial_remote_hold']=True
            expected=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
            self.assertEqual(expected,original.sha256)
            changes=(
                ('geometry',lambda p:(replace(p.geometry[0],stop_s=p.geometry[0].stop_s+.1),)+p.geometry[1:]),
                ('camera',lambda p:replace(p.camera,reference=p.camera.reference+'-changed')),
                ('policy',lambda p:replace(p.policy,min_pixels=p.policy.min_pixels+1)),
                ('front_m',lambda p:p.front_m+.1),
                ('initial_remote_hold',lambda p:not p.initial_remote_hold),
                ('initial_remote_hold',lambda p:int(p.initial_remote_hold)),
                ('lanes',lambda p:((p.lanes[0][0]+1,p.lanes[0][1]),)+p.lanes[1:]),
                ('route',lambda p:Route((replace(p.route.points[0],x_m=p.route.points[0].x_m+.01),)+p.route.points[1:])),
            )
            for field,change in changes:
                plan=factory();setattr(plan,field,change(plan))
                with self.subTest(hold=original.initial_remote_hold,field=field):
                    with self.assertRaisesRegex(ValueError,'SIGNAL_PLAN_CONTENT_CHANGED'):
                        plan.verify_integrity()
                    self.assertEqual(hashes,(plan.sha256,plan.camera_sha256))
            self.assertEqual(hashes,(original.sha256,original.camera_sha256))

    def test_retirement_endpoint_cap_and_red_crossing_rejection(self):
        p=make_plan();prepared=replace(load_prepared_endpoint(ROOT,profile=ENDPOINT),route=p.route)
        b=ScenarioBinding('offline-signal','offline-signal',17,3,prepared.binding.config_sha256)
        core=ScenarioCoreBridge(p.route,wheelbase_m=2.8,max_steer_rad=.7,prepared_route=prepared,
            requested_speed_mps=20/3.6,signal_plan=p)
        ep=ScenarioCoreEndpoint(b,core);ep.start()
        try:
            # Synthetic sensor positions, not dynamics; no tick is added.
            for frame,progress in enumerate((0.,0.,2.05,10.,20.,30.,39.8),100):
                e,_,c=inputs(p,frame,progress)
                s=measurement(p,e,c,Signal.GREEN)
                req=ScenarioSignalRequest(b,str(frame),c,e,None,prepared.binding,signal_input(p,s))
                reply=decode_scenario_reply(ep.handle(encode_scenario_request(req)),req)
            self.assertEqual(1,core.signal_owner.manager.index)
            self.assertEqual(0.,reply.detail['target']['speed_mps'])
            self.assertIn('endpoint_limit',reply.detail['target']['reasons'])
            self.assertEqual((0.,1.),(reply.command.throttle,reply.command.brake))
        finally:ep.close()
        e,_,c=inputs(p,progress=2.05)
        with self.assertRaises(ValueError):RemoteRouteSignals(p).observe(e.ego,measurement(p,e,c,Signal.RED),c)

    def test_existing_m3_static_geometry_loads_without_rpc_or_historical_actor_ownership(self):
        from autonomy.scenario_signal import prepare_m3_signal_plan
        doc=json.loads((ROOT/'config/m3_urban_town02_candidate.json').read_bytes())
        refs=json.loads((ROOT/'config/m3_urban_signal_reference.json').read_bytes())['signals']
        # Static reference comparison only; no claim that this is current map readback.
        records=[dict(r,actor_id=100+i,group_ids=[100+i]) for i,r in enumerate(refs)]
        p=prepare_m3_signal_plan(ROOT,doc,records,make_plan().camera,2.45,profile=PROFILE)
        self.assertEqual(['467','461'],[g.identity for g in p.geometry])
        self.assertEqual([(5,1),(8,1)],[(g.road_id,g.lane_id) for g in p.geometry])
        with self.assertRaises(ValueError):prepare_m3_signal_plan(ROOT,doc,records,p.camera,2.45,profile=ENDPOINT)

    def test_production_sensor_read_invokes_rgb_producer(self):
        from autonomy.adapters.scenario_sensors import BorrowedSensorLease
        import tempfile,io,queue
        p=make_plan();e,_,c=inputs(p)
        camera=p.camera;roi=p.roi(p.geometry[0],e.ego)
        payload=bytearray(camera.spec.width*camera.spec.height*4)
        for y in range(roi[1],roi[3]):
            for x in range(roi[0],roi[2]):payload[4*(y*camera.spec.width+x):4*(y*camera.spec.width+x)+4]=bytes((0,0,255,255))
        rgb=FrontRgbPacket(camera.sensor_id,camera.reference,replace(e.ego.stamp,source=Source.SENSOR),0.,
            camera.spec.width,camera.spec.height,90.,'BGRA8',bytes(payload))
        lease=BorrowedSensorLease.__new__(BorrowedSensorLease)
        lease.closed=False;lease.owned=[];lease.callback_error=None;lease.front_queue=queue.Queue()
        from autonomy.sensor_binding import SensorLeaseIdentity,RuntimeSensorBinding,BoundSensorPacket
        from autonomy.m3_raw import RadarSpec
        # This focused read test omits Actor construction; the full P1C flow
        # separately verifies the public constructor and physical ownership.
        lease.session_id='offline-producer';lease.world=NS(id=1)
        lease.ego=NS(id=3,is_alive=True,get_world=lambda:lease.world)
        lease.sensor_identity=SensorLeaseIdentity(lease.session_id,1,3)
        radar_config=FrontSensorConfig('radar-ref','radar','sensor.other.radar','3',
            camera.mounting,0.,RadarSpec(30.,10.,60.,1500))
        lease.sensor_bindings={kind:RuntimeSensorBinding(lease.sensor_identity,kind,sid,cfg.sensor_type,cfg)
            for kind,sid,cfg in [('rgb',10,camera),('radar',11,radar_config)]}
        lease._bound_sensors=[]
        lease.front_queue.put(('rgb',BoundSensorPacket(lease.sensor_bindings['rgb'],rgb)))
        lease.front_queue.put(('radar',BoundSensorPacket(lease.sensor_bindings['radar'],FrontRadarPacket('radar','radar-ref',rgb.stamp,0.,()))))
        lease.tap=NS(collect=lambda *a,**kw:(None,None,{'collector_violation':False}))
        lease.provider=NS(update=lambda *a:e);lease.start_clock=SimulationClock(c.timestamp_s-.05,c.frame-1)
        lease.front=NS(update=lambda *a,**kw:(None,{'detection':{'status':'SUCCESS'}}))
        lease.callbacks={};lease.depth_enabled=False;lease.driving=False;lease.endpoint_binding=object()
        lease.signal_plan=p;lease.signal_producer=RouteSignalProducer(p);lease.stream=io.StringIO()
        with tempfile.TemporaryDirectory() as f:
            lease.folder=Path(f);(lease.folder/'rgb').mkdir()
            got,_,_=lease.read(c)
            self.assertEqual(e,got);self.assertEqual(Signal.RED,lease.signal_input.measurement.observation.state)
            row=json.loads(lease.stream.getvalue());self.assertEqual(c.frame,row['route_signal']['measurement']['origin']['stamp']['frame'])

    def test_duplicate_green_unknown_missing_and_new_green2(self):
        p=make_plan();owner=RemoteRouteSignals(p)
        e,_,c=inputs(p);red=measurement(p,e,c)
        self.assertEqual(Signal.RED,owner.observe(e.ego,red,c)[0].state)
        e,_,c=inputs(p,101);green=measurement(p,e,c,Signal.GREEN)
        self.assertTrue(owner.observe(e.ego,green,c)[1])
        e2,_,c2=inputs(p,102)
        self.assertTrue(owner.observe(e2.ego,green,c2)[1]);self.assertEqual(1,owner.manager.green_count)
        unknown=measurement(p,e2,c2,Signal.UNKNOWN)
        self.assertTrue(owner.observe(e2.ego,unknown,c2)[1]);self.assertEqual(0,owner.manager.green_count)
        e,_,c=inputs(p,103);self.assertTrue(owner.observe(e.ego,None,c)[1])
        for frame,hold in [(104,True),(105,False)]:
            e,_,c=inputs(p,frame);self.assertEqual(hold,owner.observe(e.ego,measurement(p,e,c,Signal.GREEN),c)[1])

    def test_stale_gt_wrong_identity_roi_plan_and_lane_rejected(self):
        p=make_plan();e,_,c=inputs(p);s=measurement(p,e,c,Signal.GREEN)
        for change in ({'identity':'other'},{'lane_id':1},{'road_id':8},{'roi':(0,0,2,2)},
                       {'camera_sha256':'0'*64},{'plan_sha256':'0'*64},
                       {'origin':replace(s.origin,stamp=replace(s.origin.stamp,source=Source.GROUND_TRUTH))}):
            with self.subTest(change=change),self.assertRaises(ValueError):
                RemoteRouteSignals(p).observe(e.ego,replace(s,**change),c)
        with self.assertRaises(ValueError):RemoteRouteSignals(p).observe(e.ego,s,SimulationClock(c.timestamp_s+.3,c.frame+6))

    def test_yellow_invalid_coverage_no_acceleration_and_no_active_road(self):
        from autonomy.behavior import BehaviorConfig
        from autonomy.types import WorldState,RouteProgress,TrafficSignalObservation
        p=make_plan();e,l,c=inputs(p)
        w=WorldState(e.ego,l.observation,TrafficSignalObservation(False,Signal.UNKNOWN,None,e.ego.stamp),
            RouteProgress(p.route.at(8),.1,False,e.ego.stamp),e.ego.stamp)
        for state in (Signal.YELLOW,Signal.UNKNOWN):
            owner=RemoteRouteSignals(p);_,target=owner.target(w,BehaviorConfig(),measurement(p,e,c,state),c)
            self.assertEqual(0.,target.speed_mps)
        s=measurement(p,e,c,Signal.UNKNOWN);s=replace(s,coverage_valid=False,observation=replace(s.observation,stamp=replace(s.observation.stamp,valid=False)))
        self.assertTrue(RemoteRouteSignals(p).observe(e.ego,s,c)[1])
        p2=make_plan(stop_s=25.,activate=10.);e,_,c=inputs(p2,progress=0.)
        self.assertFalse(RemoteRouteSignals(p2).observe(e.ego,None,c)[0].relevant)

    def test_version_strict_opt_in_endpoint_and_lead_minimum(self):
        p=make_plan();prepared=replace(load_prepared_endpoint(ROOT,profile=ENDPOINT),route=p.route)
        b=ScenarioBinding('offline-signal','offline-signal',17,3,prepared.binding.config_sha256)
        core=ScenarioCoreBridge(p.route,wheelbase_m=2.8,max_steer_rad=.7,signal_plan=p,requested_speed_mps=20/3.6)
        ep=ScenarioCoreEndpoint(b,core);ep.start()
        for frame in (100,101):
            e,l,c=inputs(p,frame,gap=3.)
            req=ScenarioSignalRequest(b,str(frame),c,e,l,None,signal_input(p,measurement(p,e,c,Signal.GREEN)))
            wire=encode_scenario_request(req);self.assertEqual(SCHEMA,json.loads(wire)['schema'])
            self.assertEqual(req,decode_scenario_request(wire,b))
            reply=decode_scenario_reply(ep.handle(wire),req)
            self.assertEqual(0.,reply.detail['target']['speed_mps']);self.assertEqual(1.,reply.command.brake)
            self.assertIn('lead_gap_limit',reply.detail['target']['reasons'])
        ep.close()
        e,l,c=inputs(p);req=ScenarioSignalRequest(b,'x',c,e,None,prepared.binding,signal_input(p,measurement(p,e,c)))
        wire=json.loads(encode_scenario_request(req));wire['schema']='autonomy.scenario.prepared_endpoint.v1'
        with self.assertRaises(ValueError):decode_scenario_request(json.dumps(wire),b)
        legacy=ScenarioCoreBridge(p.route,wheelbase_m=2.8,max_steer_rad=.7,prepared_route=prepared,requested_speed_mps=20/3.6)
        ep=ScenarioCoreEndpoint(b,legacy);ep.start()
        with self.assertRaises(ValueError):ep.handle(encode_scenario_request(req))
        self.assertEqual({},ep.step_counts);ep.close()


if __name__=='__main__':unittest.main()
