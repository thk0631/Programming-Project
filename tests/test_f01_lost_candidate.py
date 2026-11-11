"""Focused lost-hypothesis state and official operating-boundary checks."""
import json,unittest
from dataclasses import replace,asdict
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace as NS
import test_f01_path_risk as prior
import test_f01_resume20 as scene
from autonomy.pedestrian_resume import PathDeparture

OUT=Path(__file__).resolve().parents[1]/'results/analysis/2026-11-10-f01-lost-candidate'

def clear(*candidates,visible=30.,calibrated=True):
    return NS(candidates=candidates,visible_distance_m=visible,calibrated=calibrated,path_half_width_m=1.5)

class FlickerScene(prior.Road19Scene):
    """External pixel/ray scene only; second independent off-path silhouette."""
    def render(self):
        raw=super().render();self.boxes=[self.box] if self.box else []
        x=44.-self.progress;y=8.;lo=prior.np.array([x-.25,y-.25,0.]);hi=prior.np.array([x+.25,y+.25,1.8])
        if x<=1:return raw
        with prior.np.errstate(divide='ignore',invalid='ignore'):
            a=(lo-self.mount)/self.rays;b=(hi-self.mount)/self.rays
            near=prior.np.minimum(a,b).max(axis=2);far=prior.np.maximum(a,b).min(axis=2)
        depth=prior.decode(raw,self.plan.config['depth_width'],self.plan.config['depth_height'])
        depth=prior.np.minimum(depth,prior.np.where((near>0)&(far>=near),near,1000.))
        corners=prior.np.array([[a,b,z] for a in (x-.25,x+.25) for b in (y-.25,y+.25) for z in (0.,1.8)])-prior.np.array([1.5,0.,2.])
        if (corners[:,0]>.1).all():
            u=640+640*corners[:,1]/corners[:,0];v=360-640*corners[:,2]/corners[:,0]
            box=(float(u.min()),float(v.min()),float(u.max()),float(v.max()))
            if 4<box[0]<box[2]<1276 and 4<box[1]<box[3]<716:self.boxes.append(box)
        val=prior.np.rint(prior.np.clip(depth,0,1000)/1000*16777215).astype(prior.np.uint32)
        return prior.np.stack(((val>>16)&255,(val>>8)&255,val&255,prior.np.full_like(val,255)),axis=-1).astype(prior.np.uint8).tobytes()

def flicker(backend,image,**kwargs):
    result=prior.detect_multiple(backend,image,**kwargs)
    # Independent exterior hypothesis leaves the detection stream after many
    # measured outside observations. Its absence is not given to the core as GT.
    if backend.scene.sensor_lateral>2. and len(result.detections if hasattr(result,'detections') else result.raw_detections)>1:
        from dataclasses import replace
        field='detections' if hasattr(result,'detections') else 'raw_detections'
        return replace(result,**{field:getattr(result,field)[:1]})
    return result

class LostCandidateTests(unittest.TestCase):
    def test_known_outside_requires_positive_current_space_and_continuity(self):
        p=PathDeparture()
        for i in range(12):p.observe(clear(prior.env(0,4),prior.env(1,8)),i*.05,20.,80.)
        self.assertTrue(p.observe(clear(prior.env(0,4)),.6,20.,80.))
        lost=[t for t in p.tracks if not t['present']]
        self.assertEqual(1,len(lost));self.assertTrue(lost[0]['last_safety_proven'])
        # Fresh but occluded/short or invalid Depth retracts the certificate.
        for i,c in enumerate((clear(prior.env(0,4),visible=10.),clear(prior.env(0,4),calibrated=False)),13):
            self.assertFalse(p.observe(c,i*.05,20.,80.));self.assertTrue(p.missing_blockers)
        for i in range(15,25):self.assertFalse(p.observe(clear(prior.env(0,4)),i*.05,20.,80.))
        self.assertTrue(p.observe(clear(prior.env(0,4)),1.25,20.,80.))
        self.assertFalse(p.observe(clear(prior.env(0,4)),2.,20.,80.)) # stale/gap cannot count

    def test_two_safe_and_third_unknown_inside_or_inward_remain_hold(self):
        for case in ('unlocalized','inside','inward','insufficient_margin','single_sample','beyond_depth'):
            with self.subTest(case=case):
                p=PathDeparture()
                for i in range(12):
                    lat=0. if case=='inside' else 3. if case=='insufficient_margin' else 8.-i*.04 if case=='inward' else 8.
                    third=prior.env(2,lat,along=70. if case=='beyond_depth' else 44.,observed=case!='unlocalized')
                    if case=='single_sample' and i<11:third=prior.env(2,lat,observed=False)
                    p.observe(clear(prior.env(0,4),prior.env(1,-7),third),i*.05,20.,80.)
                for i in range(12,100):
                    self.assertFalse(p.observe(clear(prior.env(0,4),prior.env(1,-7)),i*.05,20.,80.))
                    self.assertTrue(p.missing_blockers)

    def test_safe_memory_never_clears_new_risk_or_zero_candidates(self):
        p=PathDeparture()
        for i in range(12):p.observe(clear(prior.env(0,4),prior.env(1,8)),i*.05,20.,80.)
        self.assertTrue(p.observe(clear(prior.env(0,4)),.6,20.,80.))
        self.assertFalse(p.observe(clear(prior.env(0,4),prior.env(2,0)),.65,20.,80.))
        self.assertFalse(p.observe(clear(),.7,20.,80.))
        for i in range(15,40):self.assertFalse(p.observe(clear(prior.env(0,4)),i*.05,20.,80.))

    def test_official_flicker_release_through_destination(self):
        with patch.object(scene,'Scene',FlickerScene),patch.object(scene.Backend,'detect',flicker),patch.object(scene,'OUT',OUT),prior.hood_scene():
            scene.ResumeTests('test_command_driven_cross_stop_clear_resume_destination').test_command_driven_cross_stop_clear_resume_destination()
        result=json.loads((OUT/'complete-flow.json').read_bytes())
        self.assertTrue(result['trial']['complete'])
        self.assertTrue(any(h['control']['released'] and h['clearance']['person_count']==1 for h in result['history']))
        first=next(h for h in result['history'] if h['control']['released'])
        self.assertTrue(any(t['state']=='LOST_OUTSIDE_PATH_SPACE_CONFIRMED' for t in first['control']['path_departure']['tracks']))

    def test_official_reentry_and_unknown_stop(self):
        with patch.object(scene,'Scene',prior.MultiScene),patch.object(scene.Backend,'detect',prior.detect_multiple),prior.hood_scene():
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
                # Continuous observed crossing, not the older fixture's 3.5m
                # teleport (which correctly leaves an unsafe missing hypothesis).
                for i in range(1,36):
                    r.raw.sensor_lateral=-3.5+i*.1;r.raw.walk(r.raw.sensor_lateral)
                    applied=r.raw.ego.commands[-1]
                    speed=max(0.,speed+(3*applied.throttle-5*applied.brake-.1*speed)*.05)
                    r.step(r.raw.progress+speed*.05)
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

    def test_official_stale_transport_and_cleanup(self):
        with patch.object(prior,'OUT',OUT):
            prior.PathRiskTests('test_operating_stale_codec_transport_faults').test_operating_stale_codec_transport_faults()

    def test_existing_candidate_association_cases(self):
        prior.PathRiskTests('test_flicker_recovery_and_distinct_nearby_trends').test_flicker_recovery_and_distinct_nearby_trends()

if __name__=='__main__':unittest.main()
