"""Changed candidate path: operating sensor/codec/core/apply boundaries."""
import unittest,math,json
from pathlib import Path
from dataclasses import replace,asdict
from unittest.mock import patch
from types import SimpleNamespace as NS
import numpy as np
import test_f01_resume20 as scene
from test_f01_road19 import Road19Scene
from test_f01_observation_recovery import hood_scene
from autonomy.adapters.restart_depth import decode
from autonomy.m3_vehicle_detection import RawDetection
from autonomy.pedestrian_resume import PathDeparture,PersonPathEnvelope
OUT=Path(__file__).resolve().parents[1]/'results/analysis/2026-11-10-f01-path-risk'

class MultiScene(Road19Scene):
    """External pixel/ray scene only; second independent off-path silhouette."""
    def render(self):
        raw=super().render();self.boxes=[self.box] if self.box else []
        x=46.-self.progress;y=8.;lo=np.array([x-.25,y-.25,0.]);hi=np.array([x+.25,y+.25,1.8])
        if x<=1:return raw
        with np.errstate(divide='ignore',invalid='ignore'):
            a=(lo-self.mount)/self.rays;b=(hi-self.mount)/self.rays
            near=np.minimum(a,b).max(axis=2);far=np.maximum(a,b).min(axis=2)
        depth=decode(raw,self.plan.config['depth_width'],self.plan.config['depth_height'])
        depth=np.minimum(depth,np.where((near>0)&(far>=near),near,1000.))
        corners=np.array([[a,b,z] for a in (x-.25,x+.25) for b in (y-.25,y+.25) for z in (0.,1.8)])-np.array([1.5,0.,2.])
        if (corners[:,0]>.1).all():
            u=640+640*corners[:,1]/corners[:,0];v=360-640*corners[:,2]/corners[:,0]
            box=(float(u.min()),float(v.min()),float(u.max()),float(v.max()))
            if 4<box[0]<box[2]<1276 and 4<box[1]<box[3]<716:self.boxes.append(box)
        val=np.rint(np.clip(depth,0,1000)/1000*16777215).astype(np.uint32)
        return np.stack(((val>>16)&255,(val>>8)&255,val&255,np.full_like(val,255)),axis=-1).astype(np.uint8).tobytes()

def detect_multiple(backend,image,**kwargs):
    if kwargs.get('phase_wait'):kwargs['phase_wait'].check()
    boxes=list(backend.scene.boxes)
    if boxes and backend.scene.clipped:boxes[0]=(0.,boxes[0][1],boxes[0][2],boxes[0][3])
    return scene.DetectionBatch('SUCCESS',image.origin,backend.metadata,tuple(RawDetection(b,'person',.99,0) for b in boxes),True)

def env(i,lat,along=44.,observed=True):
    return PersonPathEnvelope(i,along-.5 if observed else None,along+.5 if observed else None,
        lat-.4 if observed else None,lat+.4 if observed else None,observed,'TEST_SENSOR_ENVELOPE' if observed else 'UNKNOWN',
        (100.+100*i,100.,130.+100*i,200.))

def clear(*candidates,calibrated=True):return NS(candidates=candidates,calibrated=calibrated,path_half_width_m=1.5)

class PathRiskTests(unittest.TestCase):
    def test_flicker_recovery_and_distinct_nearby_trends(self):
        p=PathDeparture();p.observe(clear(env(0,4),env(1,8)),0.,20.,80.)
        for i in range(1,25):
            self.assertFalse(p.observe(clear(env(0,4+i*.06)),i*.05,20.,80.))
        for i in range(25,37):
            self.assertTrue(p.observe(clear(env(0,4+i*.06),env(1,8)),i*.05,20.,80.))
        p=PathDeparture()
        for i in range(12):
            self.assertTrue(p.observe(clear(env(0,7.9),env(1,9.7)),i*.05,20.,80.))
        p=PathDeparture()
        self.assertFalse(p.observe(clear(env(0,4),env(1,8,observed=False)),0.,20.,80.))
        for i in range(1,13):
            self.assertFalse(p.observe(clear(env(0,4)),i*.05,20.,80.))
        self.assertFalse(p.observe(clear(env(0,4),env(2,12)),.625,20.,80.))
        for i in range(13,25):
            # The unrelated new candidate must also remain accounted for.
            self.assertEqual(i>13,p.observe(clear(env(0,4),env(1,8),env(2,12)),i*.05,20.,80.))
        p=PathDeparture()
        for i in range(25):
            self.assertFalse(p.observe(clear(env(0,4+i*.06),env(1,8,observed=False)),i*.05,20.,80.))
        for i in range(25,37):
            self.assertEqual(i>25,p.observe(clear(env(0,4+i*.06),env(1,8)),i*.05,20.,80.))

    def test_multiple_outside_independent_and_count_not_veto(self):
        p=PathDeparture()
        for i in range(12):self.assertTrue(p.observe(clear(env(0,3.+i*.06),env(1,-7.)),i*.05,20.,80.))
        self.assertEqual('ALL_CANDIDATES_OUTSIDE_NONAPPROACHING',p.reason)

    def test_one_intrudes_unknown_loss_depth_and_inward(self):
        for bad in (clear(env(0,4),env(1,0)),clear(env(0,4),env(1,8,observed=False)),clear(),clear(env(0,4),calibrated=False)):
            p=PathDeparture()
            self.assertFalse(p.observe(bad,0.,20.,80.))
        p=PathDeparture();self.assertTrue(p.observe(clear(env(0,4),env(1,8)),0.,20.,80.))
        for i in range(1,15):self.assertFalse(p.observe(clear(env(0,4)),i*.05,20.,80.))
        p=PathDeparture();p.observe(clear(env(0,4)),0.,20.,80.)
        results=[p.observe(clear(env(0,4-i*.04)),i*.05,20.,80.) for i in range(1,11)]
        self.assertIn(False,results)
        self.assertLess(.5-p.since,.5) # no continuous .5s safe window

    def test_road19_multiple_official_full_flow(self):
        with patch.object(scene,'Scene',MultiScene),patch.object(scene.Backend,'detect',detect_multiple),patch.object(scene,'OUT',OUT),hood_scene():
            scene.ResumeTests('test_command_driven_cross_stop_clear_resume_destination').test_command_driven_cross_stop_clear_resume_destination()
        result=json.loads((OUT/'complete-flow.json').read_text())
        release=[h for h in result['history'] if h['control']['released']]
        self.assertTrue(release)
        self.assertTrue(any(h['clearance']['person_count']==2 for h in release))

    def test_operating_multiple_one_risk_then_clear_reentry(self):
        with patch.object(scene,'Scene',MultiScene),patch.object(scene.Backend,'detect',detect_multiple),hood_scene():
            r=scene.rig('path-risk-reentry');report=[]
            try:
                # Move the independent scene gradually; sensor generation remains
                # production factory/callback -> strict wire -> separate core.
                speed=0.
                for _ in range(140):
                    applied=r.raw.ego.commands[-1]
                    speed=max(0.,speed+(3*applied.throttle-5*applied.brake-.1*speed)*.05)
                    r.step(r.raw.progress+speed*.05)
                    if r.raw.progress>=20.:break
                r.raw.sensor_lateral=0.;r.raw.walk(0.)
                for _ in range(35):
                    applied=r.raw.ego.commands[-1]
                    speed=max(0.,speed+(3*applied.throttle-5*applied.brake-.1*speed)*.05)
                    r.step(r.raw.progress+speed*.05)
                owner=r.core.service.endpoint.core.pedestrian_owner
                self.assertTrue(owner.risk_seen);self.assertFalse(owner.released)
                self.assertEqual(0.,r.raw.ego.commands[-1].throttle)
                for i in range(1,81):
                    r.raw.sensor_lateral=i*.1;r.raw.walk(i*.1);r.step()
                for _ in range(25):r.step()
                self.assertTrue(owner.released,str(owner.detail))
                report.append(dict(case='two_outside_released',clearance=asdict(r.loop.lease.clearance_input)))
                r.raw.sensor_lateral=0.;r.raw.walk(0.)
                for _ in range(2):r.step()
                self.assertFalse(owner.released);self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
                report.append(dict(case='one_reentered_stop',clearance=asdict(r.loop.lease.clearance_input)))
                for case in ('missing','invalid','clipped'):
                    r.raw.person_visible=False if case=='missing' else True
                    r.raw.depth_invalid=case=='invalid'
                    r.raw.clipped=case=='clipped'
                    for _ in range(12):r.step()
                    self.assertFalse(owner.released)
                    self.assertEqual(0.,r.raw.ego.commands[-1].throttle)
                from autonomy.ros2_contract import decode_scenario_request,encode_scenario_request
                req=next(decode_scenario_request(w,r.binding) for t,w in reversed(r.bus.sent) if t.endswith('/request'))
                bad=replace(req,clearance=replace(req.clearance,path_half_width_m=.1))
                with self.assertRaisesRegex(ValueError,'CANDIDATE_SET'):encode_scenario_request(bad)
                with self.assertRaises(ValueError):encode_scenario_request(replace(req,clearance=replace(req.clearance,candidates=())))
                self.assertTrue(scene.obs.stop(r)['brake_confirmed'])
            finally:r.close()
            self.assertEqual([],r.cleanup['core']['errors'])
            (OUT/'multiple-risk-cases.json').write_text(json.dumps(dict(cases=report,cleanup=r.cleanup),indent=2,default=str))

    def test_operating_stale_codec_transport_faults(self):
        with patch.object(scene,'Scene',Road19Scene),patch.object(scene,'OUT',OUT),hood_scene():
            scene.ResumeTests('test_strict_clearance_lineage_and_fault_cleanup').test_strict_clearance_lineage_and_fault_cleanup()
            scene.ResumeTests('test_duplicate_delayed_response_and_wrong_state_owner').test_duplicate_delayed_response_and_wrong_state_owner()

if __name__=='__main__':unittest.main()
