"""F01 production factories and remote flow; synthetic external boundaries."""
import json,math,unittest,os
from pathlib import Path
from types import SimpleNamespace as NS
from dataclasses import asdict,replace
from unittest.mock import patch
import test_p1d_sensor_flow as flow
import test_generated_route as route
from autonomy.scenario_turns import digest
from autonomy.m3_vehicle_detection import DetectionBatch,RawDetection
from autonomy.types import Signal
from autonomy.controller import Controller
RIG=flow.Rig

class Backend(flow.common.Backend):
    label=None
    def detect(self,image,*,phase_wait=None):
        if phase_wait:phase_wait.check()
        rows=() if self.label is None else (RawDetection((0.,0.,1280.,720.),self.label,.9,1),)
        if self.label=='ambiguous':rows=(RawDetection((0.,0.,1280.,720.),'person',.9,1),RawDetection((0.,0.,1280.,720.),'suitcase',.9,2))
        return DetectionBatch('SUCCESS',image.origin,self.metadata,rows,True)

class Scene(flow.Scene):
    def emit(self):
        radar=next(s for s in self.sensors if s.type_id.endswith('radar'))
        original=radar.callback
        def receive(value):
            value.append(NS(depth=10.,azimuth=0.,altitude=0.,velocity=0.))
            original(value)
        radar.callback=receive
        try:super().emit()
        finally:radar.callback=original

def rig(name,**kwargs):
    d=route.canonical_stage('STRAIGHT');s=route.spec(d,name)
    p=route.restore(json.dumps(s)).route.at(12.)
    c=dict(profile='pedestrian_stop_hold_v1',zone=dict(identity='f01-zone',coordinates='project_world_xy_m',
        x_min=p.x_m-4,x_max=p.x_m+4,y_min=p.y_m-4,y_max=p.y_m+4),front_m=2.44,half_width_m=1.,max_age_s=.1)
    c['sha256']=digest(c);s['vehicle_config']['f01']=c
    with patch.object(flow,'Scene',Scene),patch.object(flow.common,'Backend',Backend):
        return RIG('STRAIGHT',name,plan_wire=json.dumps(s),plan_loader=route.restore,**kwargs)

class OfficialTests(unittest.TestCase):
    def test_complete(self):
        calls=[];original=Controller.step
        def traced(owner,*a,**kw):calls.append(id(owner));return original(owner,*a,**kw)
        spy=patch.object(Controller,'step',traced);spy.start();self.addCleanup(spy.stop)
        r=rig('offline-f01-complete')
        try:
            self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            self.assertEqual({'gnss','imu','rgb','radar'},set(r.loop.lease.sensor_bindings))
            c=r.cycle(color=Signal.GREEN);c=r.cycle(color=Signal.GREEN)
            self.assertGreater(c.throttle,0.)
            r.cycle(.1,Signal.GREEN)
            r.loop.lease.front.backend.label='person'
            r.cycle(.2,Signal.GREEN);c=r.cycle(.3,Signal.GREEN)
            self.assertEqual((0.,1.),(c.throttle,c.brake))
            self.assertTrue(r.core.endpoint.core.pedestrian_owner.held)
            r.loop.lease.front.backend.label=None
            for i in range(24):
                if r.boundary.normal_stop_candidate():break
                r.loop.lease.front.backend.label='ambiguous' if i<4 else None
                c=r.cycle(color=Signal.RED if i<4 else Signal.GREEN);self.assertEqual((0.,1.),(c.throttle,c.brake))
            self.assertTrue(r.boundary.pedestrian_complete)
            n=r.boundary.normal_requests
            self.assertEqual(n,r.boundary.normal_confirmations)
            self.assertEqual([1]*n,list(r.core.endpoint.step_counts.values()))
            self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
            self.assertEqual(3*n,len(r.phase.link.records))
            self.assertEqual(n,len(calls));self.assertEqual(1,len(set(calls)))
            r.loop.step();r.world.tick();r.loop.step()
            self.assertEqual('PEDESTRIAN_STOP_HELD',r.loop.termination.result['status'])
            result=dict(normal=n,controller_calls=len(calls),controller_instances=len(set(calls)),acks=3*n,terminal=r.loop.termination.result,callbacks=r.loop.lease.callbacks,
                stop_hold_seconds=r.now().timestamp_s-r.boundary.pedestrian_since,actual='NOT_RUN')
        finally:r.close()
        self.assertEqual([],r.cleanup['sensors']['errors']);self.assertEqual(1,r.worker_stops)
        self.assertTrue(all(not s.is_alive for s in r.raw.sensors))
        self.assertTrue(r.raw.ego.is_alive and r.raw.lead.is_alive)
        p=os.environ.get('ROUTE_BINDING_EVIDENCE')
        if p:Path(p).mkdir(parents=True,exist_ok=True);(Path(p)/'f01-complete.json').write_text(json.dumps(result,indent=2,default=str))

    def reuse(self,method):
        def selected(direction,session,**kw):return rig('f01-'+session,**kw)
        with patch.object(flow,'Rig',selected):getattr(flow.FlowTests(),method)()

    def test_bad_parent_world_session_source_stale_duplicate(self):
        self.reuse('test_owner_and_packet_failures_latch_before_core')

    def test_old_session_and_world_packets(self):
        self.reuse('test_reused_numeric_ids_old_packet_rejected')

    def test_readback_failure(self):
        self.reuse('test_readback_missing_or_mismatch_never_credits_ack_or_resumes')

    def test_missing_or_late_dds_response(self):
        for kind in ('missing','late'):
            r=rig('offline-f01-dds-'+kind)
            try:
                consumed=len(r.peer.tracker.consumed);applied=r.boundary.normal_requests
                r.raw.emit()
                if kind=='missing':
                    with patch.object(r.cio,'send',lambda *a:None):r.loop.step()
                else:
                    step=r.core.endpoint.core.follow.controller.step
                    def late(*a,**kw):result=step(*a,**kw);r.clock.advance(.201);return result
                    with patch.object(r.core.endpoint.core.follow.controller,'step',late):r.loop.step()
                self.assertIsNotNone(r.loop.termination.request)
                self.assertEqual(consumed,len(r.peer.tracker.consumed))
                self.assertEqual(applied,r.boundary.normal_requests)
                n=len(r.core.endpoint.step_counts)
                r.world.tick();r.loop.step()
                self.assertEqual(n,len(r.core.endpoint.step_counts))
                self.assertEqual(0.,r.raw.ego.commands[-1].throttle)
            finally:r.close()

    def test_duplicate_request_and_forged_release_do_not_apply(self):
        from autonomy.ros2_contract import encode_scenario_request
        for kind in ('duplicate','release'):
            r=rig('offline-f01-'+kind)
            try:
                requests=[];submit=r.peer.tracker.submit
                def capture(request):requests.append(request);return submit(request)
                r.peer.tracker.submit=capture;r.cycle(color=Signal.GREEN)
                if kind=='duplicate':
                    n=len(r.core.endpoint.step_counts)
                    with self.assertRaises(Exception):r.core.endpoint.handle(encode_scenario_request(requests[-1]))
                    self.assertEqual(n,len(r.core.endpoint.step_counts))
                else:
                    r.loop.lease.front.backend.label='person';r.cycle();r.cycle()
                    self.assertTrue(r.boundary.pedestrian_held)
                    r.loop.lease.front.backend.label=None;r.cycle();r.cycle()
                    n=r.boundary.normal_requests
                    # A dishonest reply cannot clear the SR verification latch.
                    owner=r.core.endpoint.core.pedestrian_owner;owner.held=False
                    r.raw.emit();r.loop.step()
                    self.assertEqual(n,r.boundary.normal_requests)
                    self.assertIsNotNone(r.loop.termination.request)
            finally:r.close()
