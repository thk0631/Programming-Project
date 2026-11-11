"""Saved real evidence + real GRP; synthetic physical/transport boundaries only."""
from dataclasses import asdict,replace
import copy
import hashlib
import json
import math
import os
from pathlib import Path
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch

import test_generated_route as old
import test_generated_route_final as grp
import test_p1d_sensor_flow as flow
from test_scenario_turns import sample
from autonomy.adapters.generated_route_binding import SavedRouteBinder,COVERAGE
from autonomy.adapters.generated_route import load_selected_map_route
from autonomy.scenario_signal import PreparedSignalPlan,RouteSignalProducer,RemoteRouteSignals,PROFILE as SIGNAL
from autonomy.m3_raw import FrontSensorConfig,SensorMount,RgbSpec,FrontRgbPacket
from autonomy.m3_signal import ColorPolicy
from autonomy.m3_urban_ego import route_from,project_static
from autonomy.sensor_contract import SimulationClock
from autonomy.types import EgoState,Point,Stamp,Source,Signal

EVIDENCE=[]
ROOT=old.ROOT;XODR=old.XODR

def emit(name,value):
    EVIDENCE.append(dict(case=name,**value));directory=os.environ.get('ROUTE_BINDING_EVIDENCE')
    if directory:
        p=Path(directory);p.mkdir(exist_ok=True,parents=True)
        (p/(name+'.json')).write_text(json.dumps(value,ensure_ascii=False,indent=2,default=str),encoding='utf8')

def generated(kind):
    r=old.router()
    a,b={'LEFT':((5,1,63.),(8,1,18.)),'STRAIGHT':((5,1,40.),(5,1,11.))}[kind]
    return r.generate(r.address(*a),r.address(*b))

def binder():return SavedRouteBinder(ROOT,XODR)

def restore(wire):return load_selected_map_route(XODR,json.loads(wire))

def signal_plan(selection):
    d=copy.deepcopy(selection);c=d['camera'];m=c.pop('mounting');sp=c.pop('spec')
    camera=FrontSensorConfig(**c,mounting=SensorMount(tuple(m['translation_m']),tuple(m['rotation_deg'])),spec=RgbSpec(**sp))
    p=d['policy'];p['bands']=tuple((Signal(c),lo,hi) for c,lo,hi in p['bands'])
    return PreparedSignalPlan(profile=SIGNAL,route=route_from(d['document']),route_points=d['document']['route'],
        camera=camera,policy=ColorPolicy(**p),front_m=d['front_m'],bindings=d['signals'])

class SavedMapScene(flow.Scene):
    """External synthetic actors use historical dimensions; body map is real."""
    def __init__(self,*args,**kw):
        super().__init__(*args,**kw);self.saved=binder()
        for actor in (self.ego,self.lead):
            corners=[NS(x=x,y=y,z=z) for x,y,z in self.saved.corners]
            def vertices(t,corners=corners):
                a=math.radians(t.rotation.yaw);c,s=math.cos(a),math.sin(a)
                return [NS(x=t.location.x+c*v.x-s*v.y,y=t.location.y+s*v.x+c*v.y,z=v.z) for v in corners]
            actor.bounding_box=NS(get_world_vertices=vertices,get_local_vertices=lambda corners=corners:corners)

    def get_map(self):
        basic=super().get_map()
        def waypoint(v,**kw):
            api=self.saved.router.api
            return self.saved.router.map.get_waypoint(api.Location(x=v.x,y=v.y,z=v.z),project_to_road=True,lane_type=api.LaneType.Driving)
        return NS(name='Town02',to_opendrive=basic.to_opendrive,get_waypoint=waypoint)

class BindingTests(unittest.TestCase):
    def test_real_generated_evidence_selection_and_unsupported_route(self):
        b=binder()
        for kind in ('LEFT','STRAIGHT'):
            d=generated(kind);selection=b.select(d,'offline-saved-'+kind.lower())
            p=restore(json.dumps(selection));q=restore(json.dumps(selection))
            self.assertIsNot(p,q);self.assertEqual(p.binding,q.binding)
            self.assertEqual(['467'],[g.identity for g in p.signal_plan.geometry])
            self.assertEqual(COVERAGE,selection['signal_coverage'])
            self.assertFalse(p.prepared.config['actual_enabled'])
            self.assertGreaterEqual(selection['evidence_binding']['body']['worst_gap_with_two_half_metre_placement_errors'],2.)
            self.assertNotEqual('135',p.signal_plan.camera.parent_ego_reference)
            emit('selection-'+kind,selection)
        for kind,code in (('RIGHT','UNBOUND_SIGNAL:465'),('LEFT','MONITOR_NO_SAME_LANE_ROOM')):
            report=b.analyze(grp.generated(kind),'offline-unbound-'+kind)
            self.assertIn(code,report['evidence_binding']['issues'])
            with self.assertRaisesRegex(ValueError,'ROUTE_BINDING_UNBOUND'):b.select(grp.generated(kind),'offline-unbound-'+kind)
            emit('unbound-'+kind,report['evidence_binding'])

    def test_selection_changes_never_rebind_to_defaults(self):
        s=binder().select(generated('LEFT'),'offline-selection')
        cases=[]
        for k,v in [('front_m',1.),('session_id','other'),('signal_coverage','UNBOUND'),
                    ('signal_coverage','SYNTHETIC_OFFLINE_BOUND')]:
            d=copy.deepcopy(s);d[k]=v;cases.append(d)
        for target,key,value in [('camera','sensor_id','other-rgb'),('camera','parent_ego_reference','other-hero'),
                                 ('monitor','x_m',99.)]:
            d=copy.deepcopy(s);d[target][key]=value;cases.append(d)
        for key,value in [('identity','461'),('stop_s',1.)]:
            d=copy.deepcopy(s);d['signals'][0][key]=value;cases.append(d)
        d=copy.deepcopy(s);d['signals'][0]['target']['lane']=-1;cases.append(d)
        d=copy.deepcopy(s);d['document']=generated('STRAIGHT');cases.append(d)
        d=copy.deepcopy(s);d['document']['xodr_sha256']='0'*64;cases.append(d)
        for i,d in enumerate(cases):
            with self.subTest(i=i),self.assertRaises(ValueError):restore(json.dumps(d))
        p=restore(json.dumps(s));p.prepared.config['saved_route_binding']['session_id']='changed'
        with self.assertRaisesRegex(ValueError,'CONTENT_CHANGED'):p.verify_integrity()

    def test_evidence_and_direct_constructor_require_matching_proof(self):
        from autonomy.scenario_turns import PreparedMapRoute
        b=binder();d=generated('LEFT');s=b.select(d,'offline-proof')
        b.sources['registration']['observed'][0]['stop_waypoints'][0]['s']+=1
        with self.assertRaisesRegex(ValueError,'EVIDENCE_CONTENT_CHANGED'):b.select(d,'offline-proof')
        p=restore(json.dumps(s))
        for key,value in [('status','UNBOUND'),('map_sha256','0'*64),('generation_sha256','0'*64)]:
            config=copy.deepcopy(s['vehicle_config']);config['saved_route_binding'][key]=value
            with self.subTest(key=key),self.assertRaisesRegex(ValueError,'SAVED_EVIDENCE_REQUIRED'):
                PreparedMapRoute(document=d,stationary_actor=s['monitor'],vehicle_config=config,
                    signal_plan=p.signal_plan,signal_coverage=COVERAGE)

    def test_two_historical_signals_have_independent_fresh_green_and_visibility(self):
        selection=binder().analyze(grp.generated('LEFT'),'offline-two-signals')
        self.assertIn('MONITOR_NO_SAME_LANE_ROOM',selection['evidence_binding']['issues'])
        plan=signal_plan(selection);owner=RemoteRouteSignals(plan);frame=0;events=[]
        self.assertEqual(['467','461'],[g.identity for g in plan.geometry])
        def inputs(s,color,yaw_offset=0.):
            nonlocal frame
            frame+=1;clock=SimulationClock(frame*.05,frame);point=plan.route.at(s)
            i=project_static(plan.route,point).segment
            ego=EgoState(point,0.,selection['document']['route'][i]['yaw_rad']+yaw_offset,
                         Stamp(Source.DERIVED,clock.timestamp_s,clock.frame,True))
            return ego,sample(plan,NS(status='READY',ego=ego),clock,color),clock
        for index,g in enumerate(plan.geometry):
            s=g.stop_s-plan.front_m-2.
            for color in (Signal.RED,Signal.UNKNOWN):
                ego,m,c=inputs(s,color);effective,hold=owner.observe(ego,m,c)
                self.assertEqual(color,effective.state);self.assertEqual(color is Signal.UNKNOWN,hold)
            # Projection behind the camera remains UNKNOWN, never signal-free.
            ego,m,c=inputs(s,Signal.GREEN,math.pi)
            self.assertIsNone(m.roi);self.assertFalse(m.coverage_valid)
            self.assertEqual(Signal.UNKNOWN,m.observation.state)
            ego,m,c=inputs(s,Signal.GREEN)
            for changed in (replace(m,identity='461' if index==0 else '467'),
                            replace(m,lane_id=-1),replace(m,camera_sha256='0'*64)):
                with self.assertRaisesRegex(ValueError,'BINDING_MISMATCH'):owner.observe(ego,changed,c)
            effective,hold=owner.observe(ego,m,c);self.assertTrue(hold);self.assertEqual(1,owner.manager.green_count)
            self.assertTrue(owner.observe(ego,m,c)[1]);self.assertEqual(1,owner.manager.green_count)
            with self.assertRaisesRegex(ValueError,'SOURCE_TIME_CONTRACT'):
                owner.observe(ego,m,SimulationClock(c.timestamp_s+1.,c.frame+20))
            ego,m,c=inputs(s,Signal.GREEN);effective,hold=owner.observe(ego,m,c)
            self.assertFalse(hold);self.assertEqual(Signal.GREEN,effective.state)
            self.assertEqual(2,owner.manager.green_count)
            ego,m,c=inputs(g.stop_s-plan.front_m+.1,Signal.GREEN);owner.observe(ego,m,c)
            self.assertEqual(index+1,owner.manager.index);self.assertEqual(0,owner.manager.green_count)
            events.append(dict(identity=g.identity,fresh_green_required=2,retired=owner.manager.index,
                duplicate_did_not_release=True,wrong_identity_lane_camera_and_stale_rejected=True,black_and_out_of_view_unknown=True))
        emit('two-signal-state',dict(events=events,scope='OPERATING_RGB_PRODUCER_AND_REMOTE_STATE_SYNTHETIC_PIXELS_NO_MONITOR_EXECUTION'))

    def test_monitor_real_map_corners_and_two_metre_veto(self):
        name='offline-saved-monitor';s=binder().select(generated('LEFT'),name)
        with patch.object(flow,'Scene',SavedMapScene):r=flow.Rig('LEFT',name,plan_wire=json.dumps(s),plan_loader=restore)
        evidence=[]
        try:
            self.assertIsNone(r.loop.termination.request)
            self.assertEqual(2.,r.boundary.criteria.minimum_safe_gap_m)
            span=max(p[0] for p in r.raw.saved.corners)-min(p[0] for p in r.raw.saved.corners)
            for gap in (1.9,2.1):
                e=r.raw.ego;l=r.raw.lead;l.yaw=e.yaw
                l.x=e.x+(span+gap)*math.cos(e.yaw);l.y=e.y-(span+gap)*math.sin(e.yaw)
                _,gt=r.boundary._collect(r.now())
                measured=gt['gap']['monitor_footprint_gap_m']
                self.assertAlmostEqual(gap,measured,places=5)
                veto='APPROVED_GT_MINIMUM_GAP_GUARD' in r.boundary._supervise(gt)
                self.assertEqual(gap<2.,veto);evidence.append(dict(requested_gap=gap,measured_gap=measured,veto=veto))
            r.raw.ego.y+=4.
            with self.assertRaisesRegex(ValueError,'TURN_BODY_LANE_NOT_APPROVED|BODY_OUTSIDE'):
                r.boundary._collect(r.now())
        finally:r.close()
        emit('monitor-veto',dict(cases=evidence,body='HISTORICAL_EIGHT_CORNERS_REAL_SAVED_MAP',minimum_m=2.))

    def _with_saved_rig(self,method):
        real=flow.Rig;d=generated('LEFT');b=binder()
        def selected(direction,session,**kw):
            name='saved-'+session
            return real('LEFT',name,**kw,plan_wire=json.dumps(b.select(d,name)),plan_loader=restore)
        with patch.object(flow,'Scene',SavedMapScene),patch.object(flow,'Rig',selected):
            getattr(flow.FlowTests(),method)()

    def test_old_world_session_packets_rejected_in_bound_factory(self):
        self._with_saved_rig('test_reused_numeric_ids_old_packet_rejected')

    def test_owner_source_stale_duplicate_rejected_in_bound_factory(self):
        self._with_saved_rig('test_owner_and_packet_failures_latch_before_core')

    def test_bound_readback_failures_withhold_ack_and_never_resume(self):
        self._with_saved_rig('test_readback_missing_or_mismatch_never_credits_ack_or_resumes')

    def test_recorded_rgb_replayed_by_operating_reader(self):
        b=binder();r=b.router;d=r.generate(r.address(5,1,65.),r.address(8,1,3.))
        selection=b.analyze(d,'offline-rgb-replay');plan=signal_plan(selection)
        p=ROOT/'results/m3/m3urban-20261010-endpoint-pi-release-01'
        inventory=[json.loads(v) for v in (p/'samples/inventory.jsonl').read_text().splitlines()]
        wanted={v['frame'] for v in inventory}
        poses={v['frame']:v for line in (p/'signal-ticks.jsonl').read_text().splitlines() if (v:=json.loads(line))['frame'] in wanted}
        previous={v['frame']:v for line in (p/'signal-frames.jsonl').read_text().splitlines() if (v:=json.loads(line))['frame'] in wanted}
        evidence=[]
        for item in inventory:
            raw=(p/'samples'/item['file']).read_bytes();self.assertEqual(item['sha256'],hashlib.sha256(raw).hexdigest())
            value=poses[item['frame']]['ego'];s=value['stamp']
            ego=EgoState(Point(**value['position']),value['speed_mps'],value['yaw_rad'],Stamp(Source(s['source']),s['timestamp_s'],s['frame'],s['valid']))
            clock=SimulationClock(item['timestamp_s'],item['frame'])
            packet=FrontRgbPacket(plan.camera.sensor_id,plan.camera.reference,Stamp(Source.SENSOR,clock.timestamp_s,clock.frame,True),
                0.,1280,720,90.,'BGRA8',raw)
            sample=RouteSignalProducer(plan).observe(packet,NS(status='READY',ego=ego),clock)
            if sample:
                historical=previous[clock.frame]
                self.assertEqual(historical['signal_id'],sample.identity)
                self.assertEqual(historical['observation']['state'],sample.observation.state.value)
                self.assertEqual(historical['roi'],list(sample.roi) if sample.roi else None)
            evidence.append(dict(frame=clock.frame,raw_sha256=item['sha256'],timestamp=clock.timestamp_s,
                measurement=asdict(sample) if sample else None,scope='HISTORICAL_RAW_RGB_HSV_REPROCESS_NOT_NEW_INFERENCE_OR_GROUND_TRUTH_ACCURACY'))
        self.assertGreaterEqual(sum(x['measurement'] is not None for x in evidence),1)
        emit('recorded-rgb',dict(samples=evidence,run_id=b.sources['result']['run_id']))

    def test_bound_generated_left_official_flow(self):
        name='offline-saved-bound-left';selection=binder().select(generated('LEFT'),name)
        with patch.object(flow,'Scene',SavedMapScene):r=flow.Rig('LEFT',name,plan_wire=json.dumps(selection),plan_loader=restore)
        try:
            self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            self.assertEqual(r.plan.binding,r.core_plan.binding);self.assertIsNot(r.plan,r.core_plan)
            g=r.plan.signal_plan.geometry[0];stop=g.stop_s-r.plan.signal_plan.front_m-2.
            controller=r.core.endpoint.core.follow.controller;step=controller.step;calls=[]
            def trace(*a,**kw):calls.append(asdict(a[1]));return step(*a,**kw)
            controller.step=trace
            def cycle(s=None,color=None):
                c=r.cycle(s,color);self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request));return c
            while r.raw.progress<stop:cycle(min(stop,r.raw.progress+.25),Signal.RED)
            red_times=[]
            for _ in range(21):
                red_times.append(r.now().timestamp_s)
                c=cycle(color=Signal.RED);self.assertEqual((0.,1.),(c.throttle,c.brake))
            self.assertAlmostEqual(1.,red_times[-1]-red_times[0])
            c=cycle(color=Signal.UNKNOWN);self.assertEqual(0.,c.throttle)
            c=cycle(color=Signal.GREEN);self.assertEqual(0.,c.throttle)
            c=cycle(color=Signal.GREEN);self.assertGreater(c.throttle,0.)
            while r.raw.progress<r.plan.route.length-.2:cycle(min(r.plan.route.length-.2,r.raw.progress+.25),Signal.GREEN)
            for _ in range(24):
                if r.boundary.normal_stop_candidate():break
                cycle()
            self.assertTrue(r.boundary.normal_stop_candidate(),r.boundary.endpoint_completion.last)
            n=r.boundary.normal_requests
            self.assertEqual(n,r.boundary.normal_confirmations);self.assertEqual(n*3,len(r.phase.link.records))
            self.assertEqual([1]*n,list(r.core.endpoint.step_counts.values()))
            self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
            self.assertTrue(any('curvature_limit' in v['reasons'] for v in calls))
            self.assertEqual(n-1,len(calls));self.assertAlmostEqual(1.,r.boundary.endpoint_completion.last['hold']['duration_s'])
            self.assertAlmostEqual(.2,r.boundary.endpoint_completion.last['gt_remaining_m'],places=5)
            r.loop.step();r.world.tick();r.loop.step()
            self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.loop.termination.result['status'])
            self.assertTrue(r.loop.termination.result['brake_confirmed'])
            result=dict(normal_requests=n,steps=n,consumes=n,applies=n,readbacks=n,acks=len(r.phase.link.records),
                endpoint=r.boundary.endpoint_completion.last,signals=[g.identity],binding=asdict(r.plan.binding),
                static_sources='SAVED_MAP_HISTORICAL_OBSERVATIONS',physical_inputs='SYNTHETIC_NOT_PHYSICAL_CLOSED_LOOP',
                callbacks=r.loop.lease.callbacks,actual='NOT_RUN',red_hold=dict(samples=21,duration_s=red_times[-1]-red_times[0]),
                unknown_and_green1_hold=True,fresh_green2_restarted=True)
        finally:r.close()
        self.assertEqual([],r.cleanup['sensors']['errors']);self.assertEqual(1,r.worker_stops)
        self.assertTrue(all(not s.is_alive for s in r.raw.sensors));self.assertTrue(r.raw.ego.is_alive and r.raw.lead.is_alive)
        result['cleanup']='OWN_SENSORS_ONLY_BORROWED_ACTORS_PRESERVED';emit('bound-left-e2e',result)
