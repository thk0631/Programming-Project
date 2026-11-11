"""Real stored Map/GRP search; explicit synthetic physical/IO boundaries for E2E."""
from collections import Counter
import copy
import hashlib
import inspect
import json
import math
import os
from pathlib import Path
import unittest
from unittest.mock import patch

import test_generated_route as old
import test_p1d_sensor_flow as flow
from autonomy.scenario_turns import digest,MAP_SCHEMA

EVIDENCE=[]


def emit(name,document):
    EVIDENCE.append(dict(case=name,**document))
    folder=os.environ.get('GRP_FINAL_EVIDENCE')
    if folder:
        p=Path(folder);p.mkdir(parents=True,exist_ok=True)
        (p/(name+'.json')).write_text(json.dumps(document,ensure_ascii=False,indent=2),encoding='utf8')


def generated(name):
    r=old.router()
    if name=='RIGHT':
        d=json.loads((old.ROOT/'config/scenarios/p1d_right_town02_candidate.json').read_bytes())
        a,b=d['route'][0],d['route'][-1]
        start,goal=[a[k] for k in ('road_id','lane_id','s')],[b[k] for k in ('road_id','lane_id','s')]
    else:start,goal=old.CASES[name][:2]
    d=r.generate(r.address(*start),r.address(*goal));r.verify(d)
    return d


class RealGeneratedTests(unittest.TestCase):
    def test_graph_and_raw_trace_are_real_lane_follow_search(self):
        import networkx as nx
        from agents.navigation.global_route_planner import GlobalRoutePlanner as GRP
        init,trace=GRP.__init__,GRP.trace_route
        captures=[];planners=[]
        def initialize(p,*a,**kw):
            init(p,*a,**kw);planners.append(p)
            counts=Counter(d['type'].name for _,_,d in p._graph.edges(data=True))
            self.assertEqual(0,counts['CHANGELANELEFT']+counts['CHANGELANERIGHT'])
            captures.append(dict(nodes=p._graph.number_of_nodes(),edges=p._graph.number_of_edges(),
                edge_types=dict(counts),strong_components=len(list(nx.strongly_connected_components(p._graph)))))
        def traced(p,*a,**kw):
            rows=trace(p,*a,**kw)
            captures[-1]['raw_trace']=[dict(road=w.road_id,lane=w.lane_id,section=w.section_id,s=w.s,
                junction=w.junction_id,option=o.name,carla_xyz=[w.transform.location.x,w.transform.location.y,w.transform.location.z],
                carla_yaw=w.transform.rotation.yaw) for w,o in rows]
            return rows
        with patch.object(GRP,'__init__',initialize),patch.object(GRP,'trace_route',traced):
            for name in ('STRAIGHT','LEFT','RIGHT'):
                d=generated(name)
                self.assertEqual('UNBOUND_NOT_SIGNAL_FREE',d['signal_coverage'])
                self.assertEqual(hashlib.sha256(Path(inspect.getfile(GRP)).read_bytes()).hexdigest(),d['planner']['source_sha256'])
                emit('real-'+name,dict(document=d,graph=captures[-1],actual='NOT_RUN',map_geometry='REAL_SAVED_XODR',planner='REAL_GRP_TRACE_ROUTE'))
        # Inspect genuine graph reachability among all external-road topology points.
        p=planners[0];r=old.router();candidates={}
        for a,b in p._wmap.get_topology():
            for w in (a,b):
                if w.is_junction:continue
                try:
                    value=r.address(w.road_id,w.lane_id,w.s)
                    canonical,_=r._endpoint(value)
                    edge=p._localize(canonical.transform.location)
                    if edge is not None:candidates.setdefault(edge[0],value)
                except ValueError:pass
        no_path=[(a,b) for a in candidates for b in candidates if not nx.has_path(p._graph,a,b)]
        proof=dict(nodes_with_supported_endpoints=len(candidates),checked_pairs=len(candidates)**2,
            unreachable_pairs=len(no_path),graph_mutated=False)
        if no_path:
            a,b=no_path[0]
            with self.assertRaisesRegex(ValueError,'AUTO_ROUTE_NO_PATH'):
                r.generate(candidates[a],candidates[b])
            proof.update(unreachable_start=candidates[a],unreachable_goal=candidates[b],rejection='AUTO_ROUTE_NO_PATH')
        else:
            proof['scope']='All inspected valid endpoint graph nodes connected; no artificial disconnection reported as Town02 evidence'
        emit('real-graph-reachability',proof)

    def test_generated_source_provenance_tamper_rejected(self):
        r=old.router();d=generated('LEFT')
        d['planner']['source_sha256']='0'*64
        d.pop('generation_sha256');d['generation_sha256']=digest(d)
        with self.assertRaisesRegex(ValueError,'GENERATOR_SOURCE'):r.verify(d)

    def test_disconnected_graph_fault_uses_real_search_and_fails_closed(self):
        # Town02 is connected. This is a labelled graph fault, never evidence
        # that these coordinates are unreachable on the unmodified saved map.
        from agents.navigation.global_route_planner import GlobalRoutePlanner as GRP
        init=GRP.__init__;observed=[]
        def disconnect(p,*args,**kwargs):
            init(p,*args,**kwargs)
            before=p._graph.number_of_edges()
            p._graph.remove_edges_from(list(p._graph.edges))
            observed.append(dict(edges_before=before,edges_after=p._graph.number_of_edges()))
        r=old.router()
        with patch.object(GRP,'__init__',disconnect),patch.object(r,'_sample',side_effect=AssertionError('must not normalize failed search')):
            with self.assertRaisesRegex(ValueError,'^AUTO_ROUTE_NO_PATH$'):
                r.generate(r.address(5,1,63),r.address(8,1,5))
        self.assertEqual(1,len(observed));self.assertGreater(observed[0]['edges_before'],0)
        emit('disconnected-graph-fault',dict(injection='REMOVE_GRAPH_EDGES_AFTER_REAL_BUILD',
            map_modified=False,natural_town02_unreachable=False,actual_search=True,
            exception='NetworkXNoPath -> AUTO_ROUTE_NO_PATH',graph=observed[0]))

    def test_generated_goal_change_and_actual_generate_negative_boundaries(self):
        r=old.router();a=generated('LEFT')
        b=r.generate(r.address(5,1,63),r.address(8,1,8));r.verify(b)
        self.assertNotEqual(a['route'][-1],b['route'][-1]);self.assertNotEqual(a['generation_sha256'],b['generation_sha256'])
        self.assertEqual(b,r.generate(r.address(5,1,63),r.address(8,1,8)))
        emit('goal-change',dict(original=a['inputs'],changed=b['inputs'],original_length=a['length_m'],changed_length=b['length_m']))
        for start,goal,reason in (
            (r.address(12,-1,40),r.address(12,-1,10),'BEHIND|REPEATED'),
            ({**r.address(12,-1,10),'x_m':1e8},r.address(12,-1,40),'OFF_ROAD'),
            (r.address(12,-1,10),{**r.address(12,-1,40),'yaw_rad':0.},'WRONG_DIRECTION')):
            with self.subTest(reason=reason),self.assertRaisesRegex(ValueError,reason):r.generate(start,goal)
        for key in ('map','xodr_sha256'):
            d=copy.deepcopy(a);d[key]='invalid';d.pop('generation_sha256');d['generation_sha256']=digest(d)
            with self.subTest(key=key),self.assertRaises(ValueError):r.verify(d)
        for key,value in (('x_m',123.),('section_id',99),('advance_m',.9)):
            d=copy.deepcopy(a);d['route'][20][key]=value;d.pop('generation_sha256');d['generation_sha256']=digest(d)
            with self.subTest(key=key),self.assertRaises(ValueError):r.verify(d)

    def test_real_generated_left_complete_official_flow(self):
        d=generated('LEFT');wire=json.dumps(old.spec(d,'offline-grp-complete-left'))
        real=flow.Rig
        def selected(direction,session,**kw):
            return real(direction,'offline-grp-complete-left',**kw,plan_wire=wire,plan_loader=old.restore)
        with patch.object(flow,'Rig',selected):flow.FlowTests().complete('LEFT')
        result=flow.EVIDENCE[-1]
        emit('real-generated-left-e2e',dict(generation_sha256=d['generation_sha256'],generator_executed=True,
            geometry='REAL_GRP_AND_STORED_MAP',signals_monitor_world_sensors_bus_pose='SYNTHETIC_EXTERNALS',
            production_flow=result,physical_closed_loop=False,actual='NOT_RUN'))

    def test_second_generated_destination_factory_core_and_body_veto(self):
        from autonomy.ros2_contract import encode_scenario_request
        docs=[generated('STRAIGHT')]
        rtr=old.router();docs.append(rtr.generate(rtr.address(12,-1,10),rtr.address(12,-1,45)))
        bindings=[]
        for i,d in enumerate(docs):
            name='offline-grp-distinct-'+str(i)
            r=flow.Rig('STRAIGHT',name,plan_wire=json.dumps(old.spec(d,name)),plan_loader=old.restore)
            try:
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                self.assertEqual({'gnss','imu','rgb','radar'},set(r.loop.lease.sensor_bindings))
                self.assertIsNot(r.plan,r.core_plan);self.assertEqual(r.plan.binding,r.core_plan.binding)
                bindings.append(r.plan.binding)
                packets=[];submit=r.peer.tracker.submit
                def capture(request):packets.append(request);return submit(request)
                r.peer.tracker.submit=capture;r.cycle()
                self.assertEqual(MAP_SCHEMA,json.loads(encode_scenario_request(packets[-1]))['schema'])
                self.assertEqual(2,r.boundary.normal_requests);self.assertEqual(2,r.boundary.normal_confirmations)
                self.assertEqual([1,1],list(r.core.endpoint.step_counts.values()))
                self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
                self.assertEqual(6,len(r.phase.link.records))
                for gap in (1.9,2.1):
                    e=r.raw.ego;l=r.raw.lead;l.yaw=e.yaw
                    l.x=e.x+(4.89+gap)*math.cos(e.yaw);l.y=e.y-(4.89+gap)*math.sin(e.yaw)
                    _,gt=r.boundary._collect(r.now())
                    self.assertAlmostEqual(gap,gt['gap']['monitor_footprint_gap_m'])
                    self.assertEqual(gap<2.,'APPROVED_GT_MINIMUM_GAP_GUARD' in r.boundary._supervise(gt))
                r.raw.bad_lane=True
                with self.assertRaisesRegex(ValueError,'TURN_BODY_LANE_NOT_APPROVED'):r.boundary._collect(r.now())
                emit(name,dict(destination=d['inputs']['goal'],generation_sha256=d['generation_sha256'],
                    plan_hash=r.plan.binding.plan_sha256,normal_requests=2,steps=2,consumes=2,applies=2,readbacks=2,acks=6,
                    body_veto='PRODUCTION_FUNCTION_SYNTHETIC_WORLD',monitor_two_metre_veto=True))
            finally:r.close()
        self.assertNotEqual(bindings[0],bindings[1])

    def test_generated_signal_binding_curvature_window_and_integrity(self):
        d=generated('LEFT');s=old.spec(d,'offline-grp-budget')
        p=old.restore(json.dumps(s))
        self.assertTrue(all(math.isfinite(c) and c>0 for c in p.caps))
        self.assertTrue(any(c<20/3.6 for c in p.caps))
        for window in (float('inf'),121.,0.):
            bad=copy.deepcopy(s);bad['vehicle_config']['window_s']=window
            with self.assertRaisesRegex(ValueError,'FINITE_WINDOW'):old.restore(json.dumps(bad))
        bad=copy.deepcopy(s);bad['signal_coverage']='UNBOUND_NOT_SIGNAL_FREE'
        with self.assertRaisesRegex(ValueError,'SIGNAL_BINDING'):old.restore(json.dumps(bad))
        import autonomy.m3_urban as urban
        with patch.object(urban,'curvature_profile',lambda *a,**kw:[.01]*len(a[0].points)):
            with self.assertRaisesRegex(ValueError,'CANNOT_FIT'):old.restore(json.dumps(s))
        p.caps=tuple(99. for _ in p.caps)
        with self.assertRaisesRegex(ValueError,'CONTENT_CHANGED'):p.verify_integrity()
