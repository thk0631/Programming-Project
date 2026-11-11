"""P1D: saved map geometry + synthetic sensor/Bus/World, never actual driving."""
from dataclasses import asdict, replace
import copy
import json
import math
from pathlib import Path
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch

from autonomy.scenario_turns import PreparedTurnPlan, load_turn_plan, SCHEMA
from autonomy.scenario_endpoint import PROFILE as ENDPOINT
from autonomy.scenario_signal import PreparedSignalPlan, PROFILE as SIGNAL, SignalInput, RouteSignalProducer
from autonomy.adapters.scenario_bridge import create_prepared_turn_bridge
from autonomy.adapters.scenario_endpoint_runtime import create_prepared_endpoint_session, prepared_endpoint_sensors
from autonomy.m3_urban_ego import project_static
from autonomy.types import Point, Signal, Source
from autonomy.m3_raw import FrontRgbPacket
from autonomy.ros2_contract import ScenarioTurnRequest, encode_scenario_request, decode_scenario_request
import test_scenario_prepared_endpoint as old
import test_scenario_signal as sig

ROOT=Path(__file__).resolve().parents[1]


def make_plan(direction='LEFT', signals=False):
    profile='remote_prepared_'+direction.lower()+'_v1'
    file='config/m3_urban_town02_candidate.json' if direction=='LEFT' else 'config/scenarios/p1d_right_town02_candidate.json'
    d=json.loads((ROOT/file).read_bytes());last=d['route'][-1]
    # Fixture monitor only, NOT a claimed current map spawn or a live proposal.
    monitor={**last,'x_m':last['x_m']+30*math.cos(last['yaw_rad']),'y_m':last['y_m']+30*math.sin(last['yaw_rad'])}
    p=load_turn_plan(ROOT,profile=profile,stationary_actor=monitor)
    if not signals:return p
    oldsignal=sig.make_plan();bindings=[]
    for ident,stop_s,activate in [('fixture-A',4.4,0.),('fixture-B',p.route.length-8.,p.route.length-18.)]:
        stop=p.route.at(stop_s);q=project_static(p.route,stop);row=d['route'][q.segment];lamp=p.route.at(stop_s+6.)
        bindings.append(dict(identity=ident,activate_s=activate,stop_s=stop_s,target=dict(
            road=row['road_id'],lane=row['lane_id'],stop_world=[stop.x_m,-stop.y_m,stop.z_m],
            lamp_world_points=[[lamp.x_m+dx,-lamp.y_m+dy,z] for dx in (-.3,.3) for dy in (-.3,.3) for z in (2.8,4.)])))
    signal=PreparedSignalPlan(profile=SIGNAL,route=p.route,route_points=d['route'],bindings=bindings,
        camera=oldsignal.camera,policy=oldsignal.policy,front_m=2.45)
    return load_turn_plan(ROOT,profile=profile,stationary_actor=monitor,signal_plan=signal)


def sample(plan,e,c,color):
    camera=plan.camera;data=bytearray(camera.spec.width*camera.spec.height*4)
    front=plan.front(e.ego).s
    active=next((g for g in plan.geometry if g.activate_s<=front<=g.stop_s+.5),None)
    roi=plan.roi(active,e.ego) if active else None
    pixel={Signal.RED:bytes((0,0,255,255)),Signal.GREEN:bytes((0,255,0,255)),Signal.UNKNOWN:bytes(4)}[color]
    if roi:
        for y in range(roi[1],roi[3]):
            for x in range(roi[0],roi[2]):data[4*(y*camera.spec.width+x):4*(y*camera.spec.width+x)+4]=pixel
    rgb=FrontRgbPacket(camera.sensor_id,camera.reference,replace(e.ego.stamp,source=Source.SENSOR),0.,
        camera.spec.width,camera.spec.height,camera.spec.horizontal_fov_deg,'BGRA8',bytes(data))
    return RouteSignalProducer(plan).observe(rgb,e,c)


class TurnRig:
    def __init__(self,direction='LEFT',signals=False):
        self.plan=make_plan(direction,signals);self.color=Signal.RED;self.bad_pose=False;self.bad_lane=False
        self.current_progress=0.
        real_peer=old.ScenarioDdsPeer
        def session(**kw):
            raw=kw['world']._world
            def yaw(actor):
                if actor is raw.lead:return self.plan.prepared.stationary_actor['yaw_rad']
                p=project_static(self.plan.route,Point(actor.x,-actor.y))
                return self.plan.document['route'][p.segment]['yaw_rad']
            for actor in (raw.ego,raw.lead):
                def pose(a=actor):
                    t=old.transform(a.x,a.y);angle=yaw(a);t.rotation.yaw=-math.degrees(angle)
                    t.get_forward_vector=lambda:NS(x=math.cos(angle),y=-math.sin(angle),z=0.)
                    return t
                actor.get_transform=pose
                def vertices(t):
                    a=math.radians(t.rotation.yaw);c,s=math.cos(a),math.sin(a)
                    return [NS(x=t.location.x+c*x-s*y,y=t.location.y+s*x+c*y,z=z)
                        for x in (-2.,2.) for y in (-.8,.8) for z in (0.,1.)]
                actor.bounding_box.get_world_vertices=vertices
            def waypoint(v,**opts):
                p=project_static(self.plan.route,Point(v.x,-v.y));row=self.plan.document['route'][p.segment]
                return NS(road_id=999 if self.bad_lane else row['road_id'],lane_id=row['lane_id'],junction_id=row['junction_id'],
                    is_junction=row['is_junction'],lane_width=row['lane_width_m'])
            raw.get_map=lambda:NS(name='Town02',get_waypoint=waypoint)
            factory=kw['sensor_factory'];lease=factory(None,None,None);read=lease.read
            if self.plan.signal_plan is not None:
                factory.signal_plan=lease.signal_plan=self.plan.signal_plan;lease.signal_input=None
            def measured(clock,**opts):
                e,l,d=read(clock,**opts)
                if e.status=='READY':
                    p=project_static(self.plan.route,e.ego.position)
                    e=replace(e,ego=replace(e.ego,yaw_rad=math.remainder(self.plan.document['route'][p.segment]['yaw_rad'],2*math.pi)))
                    if self.bad_pose:e=replace(e,ego=replace(e.ego,stamp=replace(e.ego.stamp,frame=clock.frame-1)))
                    if self.plan.signal_plan is not None:
                        lease.signal_input=SignalInput(SIGNAL,self.plan.signal_plan.sha256,sample(self.plan.signal_plan,e,clock,self.color))
                return e,l,d
            lease.read=measured
            kw['profile']=self.plan.profile
            return create_prepared_endpoint_session(**kw,turn_plan=self.plan,signal_plan=self.plan.signal_plan)
        with patch.object(old,'load_prepared_endpoint',lambda *a,**k:self.plan.prepared),\
             patch.object(old,'load_prepared_endpoint_bridge',lambda *a,**k:create_prepared_turn_bridge(self.plan)),\
             patch.object(old,'ScenarioDdsPeer',lambda *a,**k:real_peer(*a,**k,turn_plan=self.plan,signal_plan=self.plan.signal_plan)),\
             patch.object(old,'create_prepared_endpoint_session',session):
            self.r=old.Rig.__new__(old.Rig)
            try:old.Rig.__init__(self.r)
            except BaseException:
                if hasattr(self.r,'loop'):self.r.close()
                elif hasattr(self.r,'world'):
                    self.r.world.close();self.r.tmp.cleanup()
                raise
        self.targets=[]
        controller=self.r.core.endpoint.core.follow.controller;step=controller.step
        def traced(ego,target,dt):
            self.targets.append(target)
            return step(ego,target,dt)
        controller.step=traced

    def position(self,s,speed=0.,gt_speed=None):
        self.r.position(s,speed,gt_speed)
        # Injection may jump many simulated metres. Seed only the GT test hint;
        # normal pose/projection/steering are still production functions.
        self.r.boundary._gt_hint=project_static(self.plan.route,self.plan.route.at(s)).segment

    def close(self):self.r.close()


class TurnsTests(unittest.TestCase):
    def test_both_saved_routes_through_remote_curve_steer_endpoint_readback(self):
        for direction in ('LEFT','RIGHT'):
            with self.subTest(direction=direction):
                rig=TurnRig(direction);r=rig.r
                try:
                    rig.position(0.);self.assertGreater(r.cycle().throttle,0.)
                    junction=[i for i,p in enumerate(rig.plan.document['route']) if p['is_junction']]
                    s=rig.plan.route.cumulative[junction[len(junction)//2]]
                    rig.position(s,2.);command=r.cycle()
                    self.assertGreater(command.steer*(1 if direction=='LEFT' else -1),0.)
                    detail=r.core.endpoint.core.follow.world
                    self.assertEqual(Source.DERIVED,detail.ego.stamp.source)
                    self.assertIn('curvature_limit',rig.targets[-1].reasons)
                    self.assertLess(rig.plan.proof(detail.ego,r.now().__class__(detail.ego.stamp.timestamp_s,detail.ego.stamp.frame))['curve_cap_mps'],20/3.6)
                    self.assertEqual(2,r.boundary.normal_confirmations)
                    rig.position(rig.plan.route.length-.2)
                    for _ in range(21):r.cycle()
                    self.assertTrue(r.boundary.normal_stop_candidate(),r.boundary.endpoint_completion.last)
                    n=r.boundary.normal_requests
                    self.assertEqual(n,r.boundary.normal_confirmations)
                    self.assertEqual(n*3,len(r.phase.link.records))
                    self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
                    self.assertTrue(all(x==1 for x in r.core.endpoint.step_counts.values()))
                    self.assertEqual(n,len(rig.targets))
                    self.assertFalse(r.pg.fault.is_set(),r.pg.reason)
                    r.loop.step();self.assertIsNone(r.loop.termination.result)
                    r.world.tick();r.loop.step()
                    self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.loop.termination.result['status'])
                    self.assertTrue(r.loop.termination.result['brake_confirmed'])
                    self.assertEqual(n,r.boundary.normal_requests)
                    print(json.dumps(dict(scope='OFFLINE_DOUBLE_NOT_ACTUAL',direction=direction,
                        requests=n,steps=sum(r.core.endpoint.step_counts.values()),consumes=sum(r.peer.tracker.consumed.values()),
                        readbacks=r.boundary.normal_confirmations,acks=len(r.phase.link.records),
                        endpoint=r.boundary.endpoint_completion.last,termination=r.loop.termination.result['status'])))
                finally:rig.close()
                self.assertTrue(r.lease.closed);self.assertEqual(1,r.worker_stops)

    def test_turns_rgb_green_does_not_remove_curve_or_endpoint_limit(self):
        for direction in ('LEFT','RIGHT'):
            with self.subTest(direction=direction):
                rig=TurnRig(direction,signals=True);r=rig.r;sp=rig.plan.signal_plan
                try:
                    rig.position(0.);red=r.cycle();self.assertEqual((0.,1.),(red.throttle,red.brake))
                    self.assertFalse(r.boundary.normal_stop_candidate())
                    rig.color=Signal.GREEN
                    self.assertEqual(1.,r.cycle().brake)
                    self.assertGreater(r.cycle().throttle,0.)
                    for g in sp.geometry:
                        if g is sp.geometry[1]:
                            j=[i for i,p in enumerate(rig.plan.document['route']) if p['is_junction']]
                            rig.position(rig.plan.route.cumulative[j[len(j)//2]],2.)
                            r.cycle();self.assertIn('curvature_limit',rig.targets[-1].reasons)
                        rig.position(g.stop_s-sp.front_m-.1)
                        if g is sp.geometry[1]:
                            rig.color=Signal.RED;r.cycle()
                            self.assertEqual(0.,rig.targets[-1].speed_mps)
                            self.assertFalse(r.boundary.normal_stop_candidate())
                            rig.color=Signal.GREEN
                        r.cycle();r.cycle()
                        rig.position(g.stop_s-sp.front_m+.1);r.cycle()
                    self.assertEqual(2,r.core.endpoint.core.signal_owner.manager.index)
                    rig.position(rig.plan.route.length-.2)
                    for _ in range(21):r.cycle()
                    self.assertTrue(r.boundary.normal_stop_candidate(),r.boundary.endpoint_completion.last)
                finally:rig.close()

    def test_route_direction_discontinuity_lane_and_pose_rejected(self):
        p=make_plan();d=p.document
        for mutate in (lambda x:x.update(turn='RIGHT'),lambda x:x['route'][5].update(x_m=999.),
                       lambda x:x['route'][5].update(lane_id=0),lambda x:x['route'][5].update(junction_id=99)):
            bad=copy.deepcopy(d);mutate(bad)
            with self.assertRaises(ValueError):PreparedTurnPlan(profile=p.profile,document=bad,
                stationary_actor=p.prepared.stationary_actor,vehicle_config=p.prepared.config)
        rig=TurnRig()
        try:
            rig.bad_pose=True;rig.r.loop.step()
            self.assertTrue(rig.r.pg.fault.is_set());self.assertEqual({},rig.r.core.endpoint.step_counts)
            self.assertEqual(0,rig.r.boundary.normal_requests)
        finally:rig.close()

    def test_wrong_binding_schema_and_reply_steer_cannot_be_consumed(self):
        rig=TurnRig();r=rig.r
        try:
            rig.position(0.)
            e,l,d=r.lease.read(r.now())
            req=ScenarioTurnRequest(r.binding,'test-request',r.now(),e,None,rig.plan.prepared.binding,None,rig.plan.binding)
            wire=encode_scenario_request(req);self.assertEqual(SCHEMA,json.loads(wire)['schema'])
            self.assertEqual(req,decode_scenario_request(wire,r.binding))
            for changed in (replace(req.turns,coordinates='CARLA'),replace(req.turns,route_sha256='0'*64)):
                with self.assertRaises(ValueError):encode_scenario_request(replace(req,turns=changed))
            bad=json.loads(wire);bad['schema']='autonomy.scenario.prepared_endpoint.v1'
            with self.assertRaises(ValueError):decode_scenario_request(json.dumps(bad),r.binding)
            r.cycle()
            j=next(i for i,p in enumerate(rig.plan.document['route']) if p['is_junction'])
            rig.position(rig.plan.route.cumulative[j+8],2.)
            controller=r.core.endpoint.core.follow.controller;step=controller.step
            controller.step=lambda *a,**k:replace(step(*a,**k),steer=-1.)
            before=len(r.peer.tracker.consumed);r.loop.step()
            self.assertTrue(r.pg.fault.is_set());self.assertEqual(before,len(r.peer.tracker.consumed))
            self.assertEqual(1,r.boundary.normal_requests)
        finally:rig.close()

    def test_body_lane_unknown_and_corridor_veto(self):
        for kind in ('lane','margin','heading'):
            with self.subTest(kind=kind):
                rig=TurnRig();r=rig.r
                try:
                    rig.position(0.);r.cycle()
                    if kind=='lane':rig.bad_lane=True
                    elif kind=='margin':r.raw.ego.y+=3.
                    else:
                        read=r.lease.read
                        def wrong(c,**kw):
                            e,l,d=read(c,**kw);return replace(e,ego=replace(e.ego,yaw_rad=e.ego.yaw_rad+1.)),l,d
                        r.lease.read=wrong
                    r.loop.step();self.assertTrue(r.pg.fault.is_set())
                    self.assertEqual(1,r.boundary.normal_requests)
                finally:rig.close()

    def test_signal_unknown_and_missing_readback_never_endpoint_success(self):
        rig=TurnRig(signals=True);r=rig.r
        try:
            rig.position(0.);rig.color=Signal.UNKNOWN
            self.assertEqual(1.,r.cycle().brake);self.assertFalse(r.boundary.normal_stop_candidate())
            rig.color=Signal.GREEN;r.cycle();r.loop.step()
            self.assertIsNotNone(r.boundary.endpoint_pending)
            self.assertFalse(r.boundary.normal_stop_candidate())
            self.assertEqual(2,r.boundary.normal_confirmations)
        finally:rig.close()

    def test_sensor_factory_uses_exact_turn_route_and_no_actual_enable(self):
        p=make_plan()
        with patch('autonomy.adapters.scenario_sensors.BorrowedSensorLease') as lease:
            factory=prepared_endpoint_sensors(profile=p.profile,root=ROOT,session_id='offline-only',carla_api=old.API,
                backend=object(),turn_plan=p)
            lease.assert_not_called();factory(object(),object(),Path('.'))
            self.assertIs(p.prepared,lease.call_args.kwargs['prepared_route'])
        self.assertFalse(p.prepared.config['actual_enabled'])
        from autonomy.adapters.scenario_live3_authority import LIVE_PROFILES
        self.assertNotIn(p.profile,LIVE_PROFILES)
        from autonomy.adapters.scenario_bridge import ScenarioCoreBridge
        with self.assertRaisesRegex(ValueError,'TURN_CORE_OPT_IN'):
            ScenarioCoreBridge(p.route,wheelbase_m=2.8,max_steer_rad=1.2,
                requested_speed_mps=20/3.6,prepared_route=p.prepared)

    def test_foreign_turn_identity_before_core_step_and_curved_lead_rejected(self):
        rig=TurnRig();r=rig.r
        try:
            e,_,_=r.lease.read(r.now())
            bad=replace(rig.plan.binding,profile='remote_prepared_right_v1')
            req=ScenarioTurnRequest(r.binding,'foreign-turn',r.now(),e,None,rig.plan.prepared.binding,None,bad)
            with self.assertRaisesRegex(ValueError,'TURN_CORE_PLAN_MISMATCH'):
                r.core.endpoint.handle(encode_scenario_request(req))
            self.assertEqual({},r.core.endpoint.step_counts)
            selection=old.bridge_fixture.ScenarioBridgeTests().inputs(r.now().frame,1.,8.)[1]
            with self.assertRaises(ValueError):encode_scenario_request(replace(req,selection=selection,turns=rig.plan.binding))
            from autonomy.m3_urban import straight_lead_guard
            self.assertEqual('CURVED_LEAD_METRICS_NOT_VALIDATED',straight_lead_guard(selection.observation,rig.plan.yaw_change))
        finally:rig.close()

    def test_expected_rgb_signal_identity_supervised_independently_of_gt_color(self):
        rig=TurnRig(signals=True);r=rig.r
        try:
            r.raw.ego.is_at_traffic_light=lambda:True
            r.raw.ego.get_traffic_light=lambda:NS(get_opendrive_id=lambda:'fixture-A')
            rig.position(0.);r.cycle();self.assertEqual(1,r.boundary.normal_confirmations)
            r.raw.ego.get_traffic_light=lambda:NS(get_opendrive_id=lambda:'unbound-light')
            r.loop.step();self.assertTrue(r.pg.fault.is_set());self.assertEqual(1,r.boundary.normal_requests)
        finally:rig.close()


if __name__=='__main__':unittest.main()
