"""Combined production flow; only external sensors, detector, World and Bus are doubles."""
import json,os,unittest
from pathlib import Path
from dataclasses import replace,asdict
from types import SimpleNamespace as NS
from unittest.mock import patch
import test_p1d_sensor_flow as flow
import test_generated_route as route
import test_f01_official_flow as f01
from autonomy.scenario_turns import digest
from autonomy.m3_vehicle_detection import DetectionBatch,RawDetection
from autonomy.types import Signal
from autonomy.controller import Controller

class Backend(flow.common.Backend):
    person=False
    def detect(self,image,*,phase_wait=None):
        if phase_wait:phase_wait.check()
        rows=(RawDetection((600.,300.,680.,719.),'car',.99,2),)
        if self.person:rows+=(RawDetection((700.,300.,800.,600.),'person',.95,0),)
        return DetectionBatch('SUCCESS',image.origin,self.metadata,rows,True)

class Scene(flow.Scene):
    gap=8.;relative_speed=0.
    def emit(self):
        radar=next(s for s in self.sensors if s.type_id.endswith('radar'));original=radar.callback
        def receive(value):
            # Independent prescribed sensor returns. No sensed actor IDs/locations.
            value.extend(NS(depth=self.gap-.1+n*.001,azimuth=0.,altitude=0.,velocity=self.relative_speed) for n in range(8))
            value.append(NS(depth=20.,azimuth=.15,altitude=0.,velocity=0.))
            original(value)
        radar.callback=receive
        try:super().emit()
        finally:radar.callback=original

def rig(name,**kwargs):
    d=route.canonical_stage('STRAIGHT');s=route.spec(d,name)
    p=route.restore(json.dumps(s)).route.at(22.)
    c=dict(profile='pedestrian_stop_hold_v1',lead_policy='moving_lead_hold_v1',
        zone=dict(identity='f01-p1e-zone',coordinates='project_world_xy_m',x_min=p.x_m-4,x_max=p.x_m+4,y_min=p.y_m-4,y_max=p.y_m+4),
        front_m=2.44,half_width_m=1.,max_age_s=.1)
    c['sha256']=digest(c);s['vehicle_config']['f01']=c
    with patch.object(flow,'Scene',Scene),patch.object(flow.common,'Backend',Backend):
        return f01.RIG('STRAIGHT',name,plan_wire=json.dumps(s),plan_loader=route.restore,**kwargs)

class CombinedTests(unittest.TestCase):
    def setUp(self):
        # Preserve exceptions hidden by the production latched-abort reply.
        from autonomy.m3_follow import SensorFollowControl
        import traceback
        step=SensorFollowControl.step
        def observed(owner,*a,**kw):
            try:return step(owner,*a,**kw)
            except Exception:
                traceback.print_exc();raise
        p=patch.object(SensorFollowControl,'step',observed);p.start();self.addCleanup(p.stop)

    def test_follow_restart_then_person_hold_and_termination(self):
        calls=[];original=Controller.step
        def traced(owner,ego,target,dt):
            calls.append(dict(owner=id(owner),frame=ego.stamp.frame,target=asdict(target)))
            return original(owner,ego,target,dt)
        with patch.object(Controller,'step',traced):
            r=rig('offline-combined-complete')
            try:
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                r.cycle(color=Signal.GREEN);c=r.cycle(color=Signal.GREEN)
                self.assertGreater(c.throttle,0.)
                for s in (.025,.05,.075,.1):r.cycle(s,Signal.GREEN)
                self.assertIn('lead_gap_limit',calls[-1]['target']['reasons'])
                r.raw.gap=4.;r.raw.relative_speed=-.4
                for _ in range(2):r.cycle(r.raw.progress+.025)
                slowed=calls[-1]['target']['speed_mps']
                self.assertLess(slowed,1.)
                r.raw.gap=2.95;r.raw.relative_speed=0.
                for _ in range(4):c=r.cycle()
                core=r.core.endpoint.core
                self.assertTrue(core.moving_lead_hold.holding)
                self.assertFalse(core.pedestrian_owner.held)
                self.assertEqual((0.,1.),(c.throttle,c.brake))
                # Leader newly moves; departure permission is only from sensor evidence.
                r.raw.gap=4.5;r.raw.relative_speed=1.5
                for _ in range(2):c=r.cycle()
                self.assertFalse(core.moving_lead_hold.holding)
                self.assertEqual(1,core.moving_lead_hold.departures)
                self.assertGreater(c.throttle,0.)
                # Both raw classes occur in the same RGB with separate Radar support.
                r.loop.lease.front.backend.person=True
                for _ in range(2):c=r.cycle(r.raw.progress+.025)
                self.assertGreater(core.follow.world.ego.speed_mps,.2)
                self.assertTrue(core.pedestrian_owner.held)
                self.assertEqual(0.,calls[-1]['target']['speed_mps'])
                self.assertEqual((0.,1.),(c.throttle,c.brake))
                r.loop.lease.front.backend.person=False
                for i in range(25):
                    if r.boundary.normal_stop_candidate():break
                    r.raw.gap=2.95 if i<4 else 8.
                    r.raw.relative_speed=0. if i<4 else 2.
                    c=r.cycle(color=Signal.RED if i<4 else Signal.GREEN)
                    self.assertEqual((0.,1.),(c.throttle,c.brake))
                    if i==3:self.assertTrue(core.moving_lead_hold.holding)
                self.assertTrue(r.boundary.pedestrian_complete)
                self.assertEqual('UNKNOWN',core.pedestrian_owner.detail['observation_status'])
                self.assertFalse(core.moving_lead_hold.holding)
                self.assertEqual(2,core.moving_lead_hold.departures)
                n=r.boundary.normal_requests
                self.assertEqual(n,r.boundary.normal_confirmations)
                self.assertEqual(n,len(calls));self.assertEqual(1,len({x['owner'] for x in calls}))
                self.assertEqual([1]*n,list(r.core.endpoint.step_counts.values()))
                self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
                self.assertEqual(3*n,len(r.phase.link.records))
                r.loop.step();r.world.tick();r.loop.step()
                self.assertEqual('PEDESTRIAN_STOP_HELD',r.loop.termination.result['status'])
                self.assertTrue(r.loop.termination.result['brake_confirmed'])
                result=dict(requests=n,controller_steps=len(calls),controller_instances=1,normal_applies=n,readbacks=n,acks=3*n,
                    moving_lead_departures=core.moving_lead_hold.departures,pedestrian_held=core.pedestrian_owner.held,
                    target_trace=calls,terminal=r.loop.termination.result,actual='NOT_RUN')
            finally:r.close()
        self.assertTrue(all(not s.is_alive for s in r.raw.sensors));self.assertEqual(1,r.worker_stops)
        self.assertEqual([],r.cleanup['sensors']['errors']);self.assertTrue(r.raw.ego.is_alive and r.raw.lead.is_alive)
        out=Path(os.environ['ROUTE_BINDING_EVIDENCE']);out.mkdir(parents=True,exist_ok=True)
        (out/'combined-complete.json').write_text(json.dumps(result,indent=2),encoding='utf8')

    def reuse(self,method):
        with patch.object(flow,'Rig',lambda direction,session,**kw:rig('combined-'+session,**kw)):
            getattr(flow.FlowTests(),method)()

    def test_sensor_identity_source_stale_duplicate(self):
        self.reuse('test_owner_and_packet_failures_latch_before_core')

    def test_readback_mismatch_no_ack_or_restart(self):
        self.reuse('test_readback_missing_or_mismatch_never_credits_ack_or_resumes')

    def test_missing_late_dds(self):
        with patch.object(f01,'rig',rig):f01.OfficialTests().test_missing_or_late_dds_response()

    def test_mixed_observation_and_duplicate_request(self):
        from autonomy.ros2_contract import encode_scenario_request,decode_scenario_request,scenario_schema
        from autonomy.scenario_pedestrian import LEAD_SCHEMA
        r=rig('offline-combined-mixed')
        try:
            captured=[];submit=r.peer.tracker.submit
            def capture(request):captured.append(request);return submit(request)
            r.peer.tracker.submit=capture
            for _ in range(4):r.cycle(color=Signal.GREEN)
            current=captured[-1];old=next(x for x in captured if x.selection.observation.stamp.frame!=current.selection.observation.stamp.frame)
            self.assertEqual(LEAD_SCHEMA,scenario_schema(current))
            with self.assertRaisesRegex(ValueError,'F01_LEAD_OBSERVATION_MIX'):
                encode_scenario_request(replace(current,selection=old.selection))
            wire=json.loads(encode_scenario_request(current));wire['schema']='autonomy.scenario.pedestrian_stop.v1'
            with self.assertRaises(ValueError):decode_scenario_request(json.dumps(wire),r.binding)
            n=len(r.core.endpoint.step_counts)
            with self.assertRaises(Exception):r.core.endpoint.handle(encode_scenario_request(current))
            self.assertEqual(n,len(r.core.endpoint.step_counts))
        finally:r.close()

    def test_single_owner_and_straight_scope(self):
        from autonomy.adapters.scenario_backend import ScenarioCoreEndpoint
        from autonomy.scenario_pedestrian import config
        r=rig('offline-combined-owners')
        try:
            core=r.core.endpoint.core
            identities=(core.moving_lead_hold,core.pedestrian_owner,core.follow.controller)
            for _ in range(3):r.cycle(color=Signal.GREEN)
            self.assertEqual(identities,(core.moving_lead_hold,core.pedestrian_owner,core.follow.controller))
            with self.assertRaisesRegex(ValueError,'SINGLE_FRESH_SCENARIO_CORE_REQUIRED'):
                ScenarioCoreEndpoint(r.binding,core,guard=r.cg)
            # Reusing P1E never authorizes its radial metric on a curved route.
            p=route.restore(json.dumps(route.spec(route.canonical_stage('LEFT'),'offline-curved-scope'))).prepared
            c=dict(r.plan.prepared.config['f01'])
            with self.assertRaisesRegex(ValueError,'F01_LEAD_STRAIGHT_ROUTE_ONLY'):
                config(replace(p,config={**p.config,'f01':c}))
        finally:r.close()

    def test_wire_mix_and_unsafe_lead_reply_fail_brake(self):
        for kind in ('mixed_request','lead_cap_reply'):
            with self.subTest(kind=kind):
                r=rig('offline-combined-wire-'+kind)
                try:
                    history=[];send=r.pio.send
                    def capture(wire):history.append(json.loads(wire));return send(wire)
                    r.pio.send=capture
                    for _ in range(3):r.cycle(color=Signal.GREEN)
                    before=r.boundary.normal_requests;steps=len(r.core.endpoint.step_counts)
                    if kind=='mixed_request':
                        def corrupt(wire):
                            value=json.loads(wire);value['payload']['selection']=history[0]['payload']['selection']
                            return send(json.dumps(value))
                        r.pio.send=corrupt
                    else:
                        reply_send=r.cio.send
                        def corrupt(wire):
                            value=json.loads(wire);d=value['payload']['detail']
                            d['target']['speed_mps']=4.;d['target']['stop_required']=False
                            d['pedestrian_stop']['base_target']['speed_mps']=4.
                            d['pedestrian_stop']['base_target']['stop_required']=False
                            return reply_send(json.dumps(value))
                        r.cio.send=corrupt
                    r.raw.emit();r.loop.step()
                    self.assertIsNotNone(r.loop.termination.request)
                    self.assertEqual(before,r.boundary.normal_requests)
                    self.assertEqual(before,len(r.peer.tracker.consumed))
                    if kind=='mixed_request':self.assertEqual(steps,len(r.core.endpoint.step_counts))
                    else:self.assertEqual(steps+1,len(r.core.endpoint.step_counts))
                    after=len(r.core.endpoint.step_counts)
                    r.world.tick();r.loop.step()
                    self.assertTrue(r.loop.termination.result['brake_confirmed'])
                    self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
                    r.loop.step();self.assertEqual(after,len(r.core.endpoint.step_counts))
                finally:r.close()
