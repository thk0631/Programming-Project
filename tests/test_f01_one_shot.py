"""Single-crossing experiment; external World/transport/physics are synthetic."""
import unittest,json
from pathlib import Path
from unittest.mock import patch
from contextlib import contextmanager
from dataclasses import replace,asdict
from types import SimpleNamespace as NS
import test_f01_resume20 as scene
import test_f01_path_risk as prior
import autonomy.scenario_pedestrian_resume as configuration
from autonomy.scenario_pedestrian_resume import load
from autonomy.pedestrian_one_shot import POLICY,OneShotYield
from autonomy.pedestrian_resume import PedestrianObservedResume
from autonomy.ros2_contract import (_scenario_value,ScenarioPedestrianResumeRequest,
    encode_scenario_request,decode_scenario_request,scenario_reply_from_core,encode_scenario_reply)
from autonomy.adapters.scenario_bridge import ScenarioCoreBridge
from autonomy.adapters.scenario_phase import PhaseRecord,CONTRACT

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/analysis/2026-11-10-f01-one-shot-yield'
RUN='m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e'

@contextmanager
def selected(policy=POLICY):
    with patch.object(configuration,'load',lambda root:load(root,resume_policy=policy)),\
         patch.object(scene,'load',lambda root:load(root,resume_policy=policy)):
        yield

def recorded_requests():
    plan=load(ROOT,resume_policy=POLICY)
    events=json.loads((ROOT/'results/m4'/RUN/'ros2-core/result.json').read_bytes())['events']
    rows=[]
    for e in events:
        if e['event']!='receive':continue
        w=json.loads(e['wire'])
        if w.get('kind')!='request':continue
        r=w['payload'];r['binding']['core_config_sha256']=plan.binding.config_sha256
        r['endpoint']=asdict(plan.binding);r['clearance']['loss_4s']['policy']=POLICY
        q=_scenario_value(r,ScenarioPedestrianResumeRequest,wire=True)
        rows.append(decode_scenario_request(encode_scenario_request(q),q.binding))
    return plan,rows

def bridge(plan):
    c=ScenarioCoreBridge(plan.route,wheelbase_m=plan.config['wheelbase_m'],max_steer_rad=plan.config['max_steer_rad'],requested_speed_mps=20/3.6,prepared_route=plan)
    c.start();return c

def observe(core,q):
    cmd,d=core.observe(q.estimate,q.selection,q.clock,endpoint=q.endpoint,pedestrian=q.pedestrian,clearance=q.clearance)
    reply=scenario_reply_from_core(q,cmd,d);encode_scenario_reply(reply,q)
    return reply

def receipt(q,epoch=1):
    return PhaseRecord(CONTRACT,asdict(q.binding),epoch,q.clock.frame,q.request_id,'ACK_END','core')

class PolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.plan,cls.rows=recorded_requests()

    def seed(self):
        c=bridge(self.plan);self.addCleanup(c.close)
        for q in self.rows:
            r=observe(c,q)
            if c.pedestrian_owner.released:return c,q,r
        self.fail('No initial release')

    def test_no_completion_until_matching_readback_receipt(self):
        c,q,r=self.seed();o=c.pedestrian_owner
        self.assertEqual(118115,q.clock.frame);self.assertFalse(o.pedestrian_yield_completed)
        with self.assertRaisesRegex(ValueError,'END_BINDING'):
            o.confirm_resume_end(replace(receipt(q),frame=q.clock.frame-1),q,r)
        self.assertFalse(o.pedestrian_yield_completed)
        o.confirm_resume_end(receipt(q),q,r);self.assertTrue(o.pedestrian_yield_completed)
        self.assertEqual(118116,o.completion['readback_frame'])
        fresh=OneShotYield(self.plan,q.binding);self.assertFalse(fresh.pedestrian_yield_completed)

    def test_stop_and_confirmation_cannot_complete_early(self):
        c=bridge(self.plan);self.addCleanup(c.close);states=set()
        for i,q in enumerate(self.rows):
            r=observe(c,q);o=c.pedestrian_owner;states.add(o.state)
            if o.released:break
            o.confirm_resume_end(receipt(q,i+1),q,r)
            self.assertFalse(o.pedestrian_yield_completed)
        self.assertTrue({'BRAKE_YIELD','HOLD','CLEARANCE_CONFIRM'}<=states)
        self.assertGreaterEqual(q.clock.timestamp_s-o.stopped_since,1.)
        self.assertGreaterEqual(q.clock.timestamp_s-o.clear_since,.5-1e-7)

    def test_completed_person_reentry_ignored_but_depth_and_contracts_remain(self):
        for kind in ('person','depth','uncalibrated','stale','detector','session'):
            with self.subTest(kind=kind):
                c,q,r=self.seed();o=c.pedestrian_owner;o.confirm_resume_end(receipt(q),q,r)
                q=next(x for x in self.rows if x.clock.frame==118116)
                if kind=='person':
                    v=q.clearance.candidates[0]
                    cs=tuple(replace(v,index=i,lateral_min_m=-.5,lateral_max_m=.5) for i in range(len(q.clearance.candidates)))
                    q=replace(q,clearance=replace(q.clearance,candidates=cs,body_lateral_min_m=-.5,body_lateral_max_m=.5))
                elif kind=='depth':q=replace(q,clearance=replace(q.clearance,visible_distance_m=1.))
                elif kind=='uncalibrated':q=replace(q,clearance=replace(q.clearance,calibrated=False))
                elif kind=='stale':q=replace(q,clock=replace(q.clock,frame=q.clock.frame+1))
                elif kind=='detector':q=replace(q,clearance=replace(q.clearance,loss_4s=replace(q.clearance.loss_4s,detector_fresh=False)))
                else:q=replace(q,clearance=replace(q.clearance,session_id='wrong-session'))
                cmd,d=c.observe(q.estimate,q.selection,q.clock,endpoint=q.endpoint,pedestrian=q.pedestrian,clearance=q.clearance)
                if kind=='person':self.assertGreater(d['target']['speed_mps'],0.);self.assertFalse(o.detail['held'])
                elif 'target' in d:self.assertEqual(0.,d['target']['speed_mps'])
                else:self.assertEqual(1.,cmd.brake)
                c.close()

    def test_risk_packet_scope_and_required_completion_proof(self):
        c,q,r=self.seed();o=c.pedestrian_owner;o.confirm_resume_end(receipt(q),q,r)
        q=next(x for x in self.rows if x.clock.frame==118116)
        # Actual supported pedestrian RISK geometry, re-stamped to this synthetic
        # current frame; no GT is passed to the operating policy.
        risk=next(x.pedestrian.evidence[1] for x in self.rows if x.pedestrian.evidence[1].status=='RISK')
        current=q.pedestrian.evidence[1]
        objects=tuple(replace(v,measurement_id=f'{current.origins[0].sensor_id}/{q.clock.frame}/{v.raw_detection_index}') for v in risk.objects)
        e=replace(current,status='RISK',objects=objects)
        q=replace(q,pedestrian=replace(q.pedestrian,evidence=(q.pedestrian.evidence[0],e)))
        r=observe(c,q);self.assertGreater(r.detail['target']['speed_mps'],0.)
        d=dict(r.detail);proof=dict(d['pedestrian_stop']);pd=dict(proof['path_departure']);pd.pop('one_shot')
        proof['path_departure']=pd;d['pedestrian_stop']=proof
        with self.assertRaisesRegex(ValueError,'PROOF_REQUIRED'):
            encode_scenario_reply(replace(r,detail=d),q)
        nxt=next(x for x in self.rows if x.clock.frame==118117)
        crossing=nxt.pedestrian.evidence[0]
        cars=tuple(replace(v,raw_label='car',measurement_id=f'{crossing.origins[0].sensor_id}/{nxt.clock.frame}/{v.raw_detection_index}') for v in risk.objects)
        nxt=replace(nxt,pedestrian=replace(nxt.pedestrian,evidence=(replace(crossing,status='RISK',objects=cars),nxt.pedestrian.evidence[1])))
        r=observe(c,nxt);self.assertEqual(0.,r.detail['target']['speed_mps']);self.assertEqual(1.,r.command.brake)
        self.assertTrue(o.pedestrian_yield_completed)

    def test_original_policy_still_holds_at_h5_inward_observation(self):
        p=load(ROOT,resume_policy='pedestrian_last_valid_4s_v1');c=bridge(p);self.addCleanup(c.close)
        for q in self.rows:
            q=replace(q,binding=replace(q.binding,core_config_sha256=p.binding.config_sha256),endpoint=p.binding,
                clearance=replace(q.clearance,loss_4s=replace(q.clearance.loss_4s,policy='pedestrian_last_valid_4s_v1')))
            r=observe(c,q)
            if q.clock.frame==118151:
                self.assertEqual('HOLD',c.pedestrian_owner.state);self.assertEqual(0.,r.detail['target']['speed_mps']);break

class OfficialTests(unittest.TestCase):
    def test_complete_to_80m_with_person_changes_after_confirmed_resume(self):
        from test_f01_recovery import NpcPath
        approval=scene.approval
        result={};history=[]
        with selected(),patch.object(scene,'Scene',prior.Road19Scene),prior.hood_scene(),\
                patch.object(scene,'approval',lambda:dict(approval(),normal_cycle_deadline_mode='diagnostic_only')):
            r=scene.rig('one-shot');v=0.;completed_at=None
            try:
                callback=r.core.phase.end_confirmed_callback
                transitions=[]
                def confirmed(record):
                    owner=r.core.service.endpoint.core.pedestrian_owner
                    before=owner.pedestrian_yield_completed
                    callback(record)
                    if not before and owner.pedestrian_yield_completed:
                        transitions.append(dict(frame=record.frame,readback_frame=r.raw.frame,
                            stage=r.phase.stage,completion=owner.completion))
                r.core.phase.end_confirmed_callback=confirmed
                npc=NpcPath(r,'remote_pedestrian_resume20_v1',1.2)
                for i in range(1190):
                    a=r.raw.ego.commands[-1];v=max(0.,v+(3*a.throttle-5*a.brake-.1*v)*.05)
                    npc.step();r.raw.sensor_lateral=npc.lateral()
                    if completed_at is not None:
                        r.raw.person_visible=i%3==0
                        # Observed outside box alternates inward: repeated tracking
                        # churn must not command another pedestrian stop.
                        r.raw.sensor_lateral=7. if i%2 else 6.8
                    cmd=r.step(r.raw.progress+v*.05)
                    self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                    o=r.core.service.endpoint.core.pedestrian_owner
                    if o.pedestrian_yield_completed:
                        if completed_at is None:completed_at=r.raw.frame
                        self.assertTrue(r.boundary.pedestrian_yield_completed)
                        self.assertFalse(o.detail['held'])
                    history.append(dict(frame=r.raw.frame,progress=r.raw.progress,speed=v,state=o.state,
                        completed=o.pedestrian_yield_completed,cap=o.cap,throttle=cmd.throttle,brake=cmd.brake))
                    if i%100==0:print('one-shot-cycle',i,round(r.raw.progress,2),o.state,o.pedestrian_yield_completed,flush=True)
                    if r.boundary.trial.summary()['complete']:break
                self.assertTrue(r.boundary.trial.summary()['complete'],r.boundary.trial.summary())
                self.assertGreater(r.raw.progress,79.5);self.assertEqual(1,len(transitions))
                self.assertEqual(transitions[0]['frame']+1,transitions[0]['readback_frame'])
                n=r.boundary.normal_requests;self.assertEqual(n,len(r.controller_calls))
                self.assertEqual(n,r.boundary.normal_confirmations);self.assertEqual(n*3,len(r.phase.link.records))
                self.assertEqual([1]*n,list(r.core.service.endpoint.step_counts.values()))
                terminal=scene.obs.stop(r);self.assertTrue(terminal['brake_confirmed'])
                result=dict(normal=n,controller=n,apply=n,readback=n,ack=n*3,trial=r.boundary.trial.summary(),
                    terminal=terminal,transitions=transitions,scope='SYNTHETIC_WORLD_BUS_SENSOR_RENDERER_PHYSICS_OFFICIAL_OPERATING_FUNCTIONS')
            finally:
                r.close();result.update(history=history,cleanup=r.cleanup)
                (OUT/'official-one-shot.json').write_text(json.dumps(result,indent=2,default=str),encoding='utf8')
            self.assertFalse(r.cleanup['core']['errors']);self.assertEqual(1,r.worker_stops)

if __name__=='__main__':unittest.main()
