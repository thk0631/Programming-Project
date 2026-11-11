"""Saved Map is real; external sensors/World/Bus are prescribed doubles.

CanonicalStageTests explicitly use a provided corridor, NOT an A* result.
PlannerAcceptanceTests separately require the installed real GlobalRoutePlanner.
"""
from dataclasses import asdict,replace
import copy
import json
import math
from pathlib import Path
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch

from autonomy.adapters.generated_route import SavedMapRouter,TOWN02_SHA256,POLICY,load_selected_map_route
from autonomy.scenario_turns import digest,MAP_PROFILE,MAP_SCHEMA,SCHEMA,PreparedMapRoute
from autonomy.scenario_signal import PreparedSignalPlan,PROFILE as SIGNAL
from autonomy.route import Route
from autonomy.types import Point,Signal
from autonomy.m3_raw import FrontSensorConfig,SensorMount,RgbSpec
from autonomy.m3_signal import ColorPolicy
from autonomy.m3_urban_ego import project_static
import test_p1d_sensor_flow as flow
import test_scenario_signal as signals

ROOT=Path(__file__).resolve().parents[1]
XODR=ROOT/'results/analysis/2026-10-12-m4-system-integration/resume-82/package/_references/Town02.xodr'
EVIDENCE=[]
CASES={
    'LEFT':((5,1,63.),(8,1,5.),[(5,1,-1),(224,1,188),(8,1,-1)]),
    'STRAIGHT':((12,-1,10.),(12,-1,40.),[(12,-1,-1)]),
}

def router():return SavedMapRouter(XODR,expected_sha256=TOWN02_SHA256)

def canonical_stage(name):
    r=router();start,goal,corridor=CASES[name]
    a,ap=r._endpoint(r.address(*start));b,bp=r._endpoint(r.address(*goal))
    d=r._sample(a,b,ap,bp,corridor)
    d['origin']='EXPLICIT_CORRIDOR_CANONICAL_STAGE_ONLY'
    d['generation_sha256']=digest(d)
    r.verify(d)
    return d

def spec(d,session):
    route=Route([Point(p['x_m'],p['y_m'],p['z_m']) for p in d['route']])
    last=d['route'][-1]
    monitor={**last,'x_m':last['x_m']+30*math.cos(last['yaw_rad']),'y_m':last['y_m']+30*math.sin(last['yaw_rad'])}
    old=signals.make_plan()
    camera=replace(old.camera,sensor_id=session+'-rgb',reference=session+'-camera',
        parent_ego_reference=session+'-hero',spec=RgbSpec(1280,720,90.))
    bindings=[]
    for ident,stop_s,activate in [('fixture-A',4.4,0.),('fixture-B',route.length-8.,route.length-18.)]:
        stop=route.at(stop_s);row=d['route'][project_static(route,stop).segment];lamp=route.at(stop_s+6.)
        bindings.append(dict(identity=ident,activate_s=activate,stop_s=stop_s,target=dict(
            road=row['road_id'],lane=row['lane_id'],stop_world=[stop.x_m,-stop.y_m,stop.z_m],
            lamp_world_points=[[lamp.x_m+dx,-lamp.y_m+dy,z] for dx in (-.3,.3) for dy in (-.3,.3) for z in (2.8,4.)])))
    return dict(document=d,monitor=monitor,camera=asdict(camera),policy=asdict(old.policy),signals=bindings,front_m=2.44,
        signal_coverage='SYNTHETIC_OFFLINE_BOUND',
        vehicle_config=json.loads((ROOT/'config/scenarios/remote_prepared_endpoint_v1.json').read_bytes()))

def restore(wire):
    return load_selected_map_route(XODR,json.loads(wire))

class CanonicalStageTests(unittest.TestCase):
    def test_canonical_inputs_geometry_repeat_and_goal_change(self):
        a=canonical_stage('LEFT');self.assertEqual(a,canonical_stage('LEFT'))
        p=restore(json.dumps(spec(a,'offline-map-repeat')))
        self.assertEqual(MAP_PROFILE,p.profile);self.assertGreater(p.yaw_change,.2)
        r=router();first,ap=r._endpoint(r.address(5,1,63));last,bp=r._endpoint(r.address(8,1,8))
        b=r._sample(first,last,ap,bp,CASES['LEFT'][2])
        self.assertNotEqual(a['route'][-1],b['route'][-1]);self.assertNotEqual(a['length_m'],b['length_m'])
        self.assertEqual('UNBOUND_NOT_SIGNAL_FREE',a['signal_coverage'])
        self.assertLessEqual(a['inputs']['goal']['projection_error_m'],.15)

    def test_negative_inputs_map_direction_junction_lane_change_and_disconnection(self):
        r=router();start=r.address(12,-1,10);goal=r.address(12,-1,40)
        with self.assertRaisesRegex(ValueError,'MAP_HASH'):SavedMapRouter(XODR,expected_sha256='0'*64)
        for value,reason in (({**start,'x_m':1e8},'OFF_ROAD'),({**start,'z_m':5.},'PROJECTION'),
                             ({**start,'yaw_rad':start['yaw_rad']+math.pi},'WRONG_DIRECTION'),
                             ({**start,'x_m':float('nan')},'FINITE_POSE'),
                             (r.address(224,1,5.),'AMBIGUOUS_JUNCTION')):
            with self.subTest(reason=reason),self.assertRaisesRegex(ValueError,reason):r._endpoint(value)
        with self.assertRaisesRegex(ValueError,'LANE_CHANGE'):r.generate(start,goal,allow_lane_changes=True)
        with self.assertRaisesRegex(ValueError,'UNSUPPORTED_MANEUVER'):
            r.trace_corridor([(NS(),NS(name='CHANGELANELEFT'))])
        a,ap=r._endpoint(goal);b,bp=r._endpoint(start)
        with self.assertRaisesRegex(ValueError,'BEHIND'):r._sample(a,b,ap,bp,[(12,-1,-1)])
        a,ap=r._endpoint(r.address(5,1,63));b,bp=r._endpoint(r.address(8,1,5))
        with self.assertRaisesRegex(ValueError,'NO_UNIQUE_FORWARD'):r._sample(a,b,ap,bp,[(5,1,-1),(8,1,-1)])

    def test_content_changes_unbound_signal_and_finite_window_rejected(self):
        d=canonical_stage('LEFT');r=router();s=spec(d,'offline-map-mutation')
        for key in ('length_m','xodr_sha256'):
            bad=copy.deepcopy(d);bad[key]=0
            with self.assertRaises(ValueError):r.verify(bad)
        bad=copy.deepcopy(d);bad['route'][20]['x_m']+=1;bad.pop('generation_sha256');bad['generation_sha256']=digest(bad)
        with self.assertRaises(ValueError):r.verify(bad)
        with self.assertRaisesRegex(ValueError,'SIGNAL_BINDING'):
            r.prepare(d,stationary_actor=s['monitor'],vehicle_config=s['vehicle_config'],signal_plan=None,signal_coverage='UNBOUND')
        for window in (float('inf'),121.,0.):
            q=copy.deepcopy(s);q['vehicle_config']['window_s']=window
            with self.assertRaisesRegex(ValueError,'FINITE_WINDOW'):restore(json.dumps(q))
        # Conservative travel lower bound must reject an impossible budget.
        import autonomy.m3_urban as urban
        real=urban.curvature_profile
        with patch.object(urban,'curvature_profile',lambda *a,**k:[.01]*len(a[0].points)):
            with self.assertRaisesRegex(ValueError,'CANNOT_FIT'):restore(json.dumps(s))
        p=restore(json.dumps(s));p.document['inputs']['goal']['requested']['x_m']+=1
        with self.assertRaisesRegex(ValueError,'CONTENT_CHANGED'):p.verify_integrity()

    def test_distinct_straight_factory_core_and_schema_binding(self):
        from autonomy.ros2_contract import decode_scenario_request,encode_scenario_request
        wire=json.dumps(spec(canonical_stage('STRAIGHT'),'offline-map-straight'))
        r=flow.Rig('STRAIGHT','offline-map-straight',plan_wire=wire,plan_loader=restore)
        try:
            self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            self.assertEqual(1,r.boundary.normal_requests)
            self.assertIsNot(r.plan,r.core_plan);self.assertEqual(r.plan.binding,r.core_plan.binding)
            self.assertAlmostEqual(0.,r.plan.yaw_change,places=6)
            captured=[];submit=r.peer.tracker.submit
            def capture(request):captured.append(request);return submit(request)
            r.peer.tracker.submit=capture
            r.cycle()
            request=captured[-1]
            encoded=encode_scenario_request(request);value=json.loads(encoded)
            self.assertEqual(MAP_SCHEMA,value['schema'])
            value['schema']=SCHEMA
            with self.assertRaisesRegex(ValueError,'PROFILE_SCHEMA'):decode_scenario_request(json.dumps(value),r.binding)
            value=json.loads(encoded);value['payload']['turns']['plan_sha256']='0'*64
            bad=decode_scenario_request(json.dumps(value),r.binding)
            core=flow.create_prepared_turn_bridge(restore(wire));core.start()
            try:
                with patch.object(core.follow.controller,'step',side_effect=AssertionError('must not step')):
                    command,detail=core.observe(bad.estimate,None,bad.clock,endpoint=bad.endpoint,signals=bad.signals,turns=bad.turns)
                self.assertEqual('ABORTED',detail['state']);self.assertEqual('MALFORMED_SENSOR_INPUT',detail['reason'])
            finally:core.close()
            EVIDENCE.append(dict(case='STRAIGHT_CANONICAL_STAGE',normal_requests=r.boundary.normal_requests,route_length_m=r.plan.route.length,
                independent_plan=True,schema=MAP_SCHEMA,generator_executed=False))
        finally:r.close()

    def test_canonical_left_complete_official_flow(self):
        # Reuse the exact P1D complete production flow. Only plan input differs.
        real=flow.Rig;wire=json.dumps(spec(canonical_stage('LEFT'),'offline-map-complete-left'))
        def selected(direction,session,**kw):
            return real(direction,'offline-map-complete-left',**kw,plan_wire=wire,plan_loader=restore)
        with patch.object(flow,'Rig',selected):flow.FlowTests().complete('LEFT')
        EVIDENCE.append(dict(case='LEFT_CANONICAL_STAGE_COMPLETE',generator_executed=False,
            production_flow=flow.EVIDENCE[-1]))

class PlannerAcceptanceTests(unittest.TestCase):
    def test_real_global_planner_straight_left_right_reproducible(self):
        # Required acceptance: never skip or replace the graph search with a fake.
        r=router()
        pairs=[('STRAIGHT',(12,-1,10),(12,-1,40)),('LEFT',(5,1,63),(8,1,5))]
        right=json.loads((ROOT/'config/scenarios/p1d_right_town02_candidate.json').read_bytes())
        a,b=right['route'][0],right['route'][-1]
        pairs.append(('RIGHT',(a['road_id'],a['lane_id'],a['s']),(b['road_id'],b['lane_id'],b['s'])))
        for name,a,b in pairs:
            start,goal=r.address(*a),r.address(*b)
            d=r.generate(start,goal);r.verify(d);self.assertEqual(d,r.generate(start,goal))
            EVIDENCE.append(dict(case=name,generator_executed=True,document=d))
