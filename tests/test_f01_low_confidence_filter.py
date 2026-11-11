import json,unittest
from pathlib import Path
from types import SimpleNamespace as NS
from dataclasses import replace,asdict
from unittest.mock import patch
from contextlib import contextmanager
import autonomy.scenario_pedestrian_resume as configuration
import test_f01_path_risk as prior
import test_f01_resume20 as scene
from autonomy.pedestrian_resume import LossEvidence4s,PersonMeasurement4s,WeakPathRegion4s,PathDeparture
from autonomy.pedestrian_last_valid_4s import LastValid4s,POLICY,validate_evidence
from autonomy.scenario_pedestrian_resume import load
import numpy as np
from autonomy.adapters.restart_depth import decode
from autonomy.m3_vehicle_detection import RawDetection
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/analysis/2026-11-10-f01-low-confidence-filter'

@contextmanager
def selected():
    # Same explicit choice in both independently loaded peer/core plans.
    with patch.object(configuration,'load',lambda root:load(root,resume_policy=POLICY)),\
         patch.object(scene,'load',lambda root:load(root,resume_policy=POLICY)):
        yield

def observed(now,*candidates,weak=(),valid=True,fresh=True):
    frame=round(now/.05)+1
    return NS(candidates=candidates,person_count=len(candidates),calibrated=valid,path_half_width_m=1.5,
        visible_distance_m=30.,depth=NS(stamp=NS(frame=frame)),rgb_sha256='a'*64,depth_sha256='b'*64,
        loss_4s=LossEvidence4s(POLICY,frame,now,fresh,tuple(PersonMeasurement4s(i,.99,20. if v.observed else None)
            for i,v in enumerate(candidates)),tuple(weak)))

class WeakHumanScene(prior.Road19Scene):
    """Additional physical human-shaped object in external sensor fixture.

    Only synthetic rays/bbox enter production. Object truth is evaluation only.
    """
    def render(self):
        raw=super().render();x=12.-self.progress
        if not getattr(self,'obstacle_enabled',False):return raw
        lo=np.array([x-.25,-.25,0.]);hi=np.array([x+.25,.25,1.8])
        with np.errstate(divide='ignore',invalid='ignore'):
            a=(lo-self.mount)/self.rays;b=(hi-self.mount)/self.rays
            near=np.minimum(a,b).max(axis=2);far=np.maximum(a,b).min(axis=2)
        depth=decode(raw,self.plan.config['depth_width'],self.plan.config['depth_height'])
        depth=np.minimum(depth,np.where((near>0)&(far>=near),near,1000.))
        corners=np.array([[u,v,z] for u in (x-.25,x+.25) for v in (-.25,.25) for z in (0.,1.8)])-np.array([1.5,0.,2.])
        u=640+640*corners[:,1]/corners[:,0];v=360-640*corners[:,2]/corners[:,0]
        self.weak_box=(float(u.min()),float(v.min()),float(u.max()),float(v.max()))
        val=np.rint(np.clip(depth,0,1000)/1000*16777215).astype(np.uint32)
        return np.stack(((val>>16)&255,(val>>8)&255,val&255,np.full_like(val,255)),axis=-1).astype(np.uint8).tobytes()

def weak_human_detection(backend,image,**kwargs):
    if kwargs.get('phase_wait'):kwargs['phase_wait'].check()
    return scene.DetectionBatch('SUCCESS',image.origin,backend.metadata,
        (RawDetection(backend.scene.weak_box,'person',.2,0),) if getattr(backend.scene,'obstacle_enabled',False) else (),True)

class FilterTests(unittest.TestCase):
    def test_low_confidence_physical_human_depth_stop(self):
        with selected(),patch.object(scene,'Scene',WeakHumanScene),\
             patch.object(scene.Backend,'detect',weak_human_detection),prior.hood_scene():
            r=scene.rig('weak-physical-human');history=[];speed=0.;stopped=0
            try:
                for _ in range(300):
                    applied=r.raw.ego.commands[-1]
                    speed=max(0.,speed+(3*applied.throttle-5*applied.brake-.1*speed)*.05)
                    if r.raw.progress>=3.:r.raw.obstacle_enabled=True
                    r.step(r.raw.progress+speed*.05)
                    owner=r.core.service.endpoint.core.pedestrian_owner
                    cmd=r.raw.ego.commands[-1]
                    history.append(dict(frame=r.raw.frame,progress=r.raw.progress,speed=speed,
                        depth=r.loop.lease.clearance_input.visible_distance_m,
                        throttle=cmd.throttle,brake=cmd.brake,proof=owner.detail))
                    self.assertLess(r.raw.progress+2.45,11.75)
                    stopped=stopped+1 if speed<=.2 and getattr(r.raw,'obstacle_enabled',False) else 0
                    if stopped>=21:break
                self.assertGreaterEqual(stopped,21)
                self.assertGreater(max(h['speed'] for h in history),.2)
                self.assertTrue(any(h['proof']['path_departure']['filtered_new_person_count'] for h in history))
                self.assertEqual((0.,1.),(cmd.throttle,cmd.brake))
                terminal=scene.obs.stop(r);self.assertTrue(terminal['brake_confirmed'])
            finally:
                r.close()
                (OUT/'weak-physical-human-attempt.json').write_text(json.dumps(dict(history=history,
                    cleanup=r.cleanup),indent=2,default=str),encoding='utf8')
            (OUT/'weak-physical-human.json').write_text(json.dumps(dict(history=history,
                cleanup=r.cleanup,terminal=terminal,truth='EXTERNAL_SYNTHETIC_HUMAN_SHAPE; NOT_ACTUAL_DETECTOR_RECALL'),indent=2,default=str),encoding='utf8')

    def test_new_weak_excluded_but_linked_weak_is_retained(self):
        for linked in (False,True):
            p=self.seed()
            bbox=prior.env(0,8.).bbox_xyxy_px if linked else (620.,360.,650.,400.)
            weak=WeakPathRegion4s(37,.49,bbox,30.,70.,'UNOBSERVED_PATH_INTERSECTION')
            for i in range(11,110):
                ready=p.observe(observed(i*.05,weak=(weak,)),i*.05,20.,80.)
            self.assertEqual(not linked,ready)
            self.assertEqual(0 if linked else 1,p.diagnostics()['filtered_new_person_count'])
            self.assertEqual(1,len(p.tracks))
            if linked:
                self.assertEqual('LINKED_PERSON_PATH_REGION_UNPROVEN',p.reason)
                self.assertFalse(p.observe(observed(5.5),5.5,20.,80.))
                self.assertTrue(p.linked_pending)
            else:self.assertIsNone(p.weak_unresolved_end)

    def seed(self,lat=8.,known=True):
        p=LastValid4s()
        for i in range(11):p.observe(observed(i*.05,prior.env(0,lat,observed=known)),i*.05,20.,80.)
        return p

    def test_four_seconds_and_new_detection_resets(self):
        p=self.seed()
        for i in range(11,91):self.assertFalse(p.observe(observed(i*.05),i*.05,20.,80.))
        self.assertTrue(p.observe(observed(4.55),4.55,20.,80.))
        self.assertFalse(p.tracks[0]['blocking']);self.assertTrue(p.tracks[0]['reachable_policy_blocking'])
        self.assertEqual(.55,p.loss_since);self.assertEqual('LAST_VALID_MEASUREMENT',p.tracks[0]['position_semantics'])
        self.assertFalse(p.observe(observed(4.6,prior.env(0,8)),4.6,20.,80.));self.assertIsNone(p.loss_since)
        for i in range(93,173):self.assertFalse(p.observe(observed(i*.05),i*.05,20.,80.))
        self.assertTrue(p.observe(observed(8.65),8.65,20.,80.))
        self.assertEqual(1,len(p.tracks))

    def test_inside_unknown_inward_and_weak_unobserved_hold(self):
        for kind in ('inside','unknown','inward'):
            p=self.seed(0. if kind=='inside' else 8.,kind!='unknown')
            for i in range(11,110):
                weak=(WeakPathRegion4s(2,.2,(620.,360.,650.,400.),30.,70.,'UNOBSERVED_PATH_INTERSECTION'),) if kind=='weak' and i==11 else ()
                c=observed(i*.05,*((prior.env(0,7.),) if kind=='inward' and i==11 else ()),weak=weak)
                self.assertFalse(p.observe(c,i*.05,20.,80.),kind)
            if kind=='weak':self.assertEqual(70.,p.weak_unresolved_end)

    def test_depth_invalid_freshness_time_and_binding(self):
        for mode in ('depth','detector','gap'):
            p=self.seed()
            for i in range(11,80):p.observe(observed(i*.05),i*.05,20.,80.)
            now=4.1 if mode=='gap' else 4.
            self.assertFalse(p.observe(observed(now,valid=mode!='depth',fresh=mode!='detector'),now,20.,80.))
            self.assertIsNone(p.loss_since)
        c=observed(0.,prior.env(0,8));c.loss_4s=replace(c.loss_4s,frame=8)
        with self.assertRaises(ValueError):LastValid4s().observe(c,0.,20.,80.)

    def test_explicit_selection_preserves_original_policy(self):
        from autonomy.pedestrian_resume import PedestrianObservedResume
        old=load(ROOT,resume_policy='pedestrian_observed_resume_v1');new=load(ROOT,resume_policy=POLICY)
        self.assertNotEqual(old.binding.config_sha256,new.binding.config_sha256)
        self.assertEqual(PathDeparture,type(PedestrianObservedResume(old,None).departure))
        self.assertEqual(LastValid4s,type(PedestrianObservedResume(new,None).departure))
        with self.assertRaises(ValueError):load(ROOT,resume_policy='unbound-policy')

    def test_multiple_candidates_and_third_unknown(self):
        for unknown in (False,True):
            p=LastValid4s()
            cs=(prior.env(0,8),prior.env(1,-8))+((prior.env(2,0,observed=False),) if unknown else ())
            for i in range(11):p.observe(observed(i*.05,*cs),i*.05,20.,80.)
            for i in range(11,92):value=p.observe(observed(i*.05),i*.05,20.,80.)
            self.assertEqual(not unknown,value)
            self.assertEqual(3 if unknown else 2,len(p.tracks))

    def test_weak_cone_requires_observed_intersection(self):
        from autonomy.adapters.pedestrian_clearance import weak_path_regions
        from autonomy.m3_vehicle_detection import RawDetection
        camera=NS(spec=NS(horizontal_fov_deg=90.),mounting=NS(translation_m=(1.5,0.,2.)))
        detection=NS(raw_detections=(RawDetection((100.,380.,130.,430.),'person',.2,0),
            RawDetection((620.,360.,660.,400.),'person',.2,0),RawDetection((0.,380.,20.,450.),'person',.2,0)))
        rows=weak_path_regions(detection,camera,20.,80.,30.,True,1.5)
        self.assertEqual('CURRENT_PATH_VOLUME_OBSERVED',rows[0].status)
        self.assertEqual('UNOBSERVED_PATH_INTERSECTION',rows[1].status)
        self.assertEqual('INVALID_BOX',rows[2].status)
        self.assertGreater(rows[1].end_s_m,52.45)

    def test_official_four_seconds_to_destination(self):
        original=scene.Backend.detect
        def detect(backend,*args,**kwargs):
            # External synthetic sensor scene: disappearance after measured exit.
            if backend.scene.sensor_lateral>=7.8:backend.scene.person_visible=False
            batch=original(backend,*args,**kwargs)
            # A new weak proposal persists during absence and route travel.
            # No physical obstacle is present at this synthetic background box.
            if not backend.scene.person_visible:
                batch=replace(batch,detections=(*batch.detections,RawDetection((620.,360.,650.,400.),'person',.2,0)))
            return batch
        with selected(),patch.object(scene,'Scene',prior.Road19Scene),\
             patch.object(scene.Backend,'detect',detect),patch.object(scene,'OUT',OUT),prior.hood_scene():
            scene.ResumeTests('test_command_driven_cross_stop_clear_resume_destination').test_command_driven_cross_stop_clear_resume_destination()
        result=json.loads((OUT/'complete-flow.json').read_bytes())
        first=next(h for h in result['history'] if h['control']['released'])
        self.assertGreaterEqual(first['control']['path_departure']['absence_elapsed_sim_s'],4.5-1e-7)
        self.assertTrue(result['trial']['destination_hold'])
        self.assertTrue(first['control']['path_departure']['filtered_new_person_count'])

    def test_official_codec_stale_and_transport(self):
        with selected(),patch.object(prior,'OUT',OUT):
            prior.PathRiskTests('test_operating_stale_codec_transport_faults').test_operating_stale_codec_transport_faults()

    def test_official_reentry_and_second_four_second_window(self):
        with selected(),patch.object(scene,'Scene',prior.Road19Scene),prior.hood_scene():
            r=scene.rig('4s-reentry');history=[];speed=0.
            try:
                for _ in range(140):
                    applied=r.raw.ego.commands[-1]
                    speed=max(0.,speed+(3*applied.throttle-5*applied.brake-.1*speed)*.05)
                    r.step(r.raw.progress+speed*.05)
                    if r.raw.progress>=20.:break
                for i in range(1,116):
                    r.raw.sensor_lateral=-3.5+i*.1;r.raw.walk(r.raw.sensor_lateral)
                    applied=r.raw.ego.commands[-1]
                    speed=max(0.,speed+(3*applied.throttle-5*applied.brake-.1*speed)*.05)
                    r.step(r.raw.progress+speed*.05)
                for _ in range(12):r.step()
                owner=r.core.service.endpoint.core.pedestrian_owner
                self.assertTrue(owner.risk_seen);self.assertFalse(owner.released)
                r.raw.person_visible=False
                for _ in range(95):r.step()
                self.assertTrue(owner.released,str(owner.detail));history.append(owner.detail)
                self.assertGreater(owner.detail['cap_mps'],0.)
                r.raw.person_visible=True
                for i in range(1,81):
                    r.raw.sensor_lateral=8.-i*.1;r.raw.walk(r.raw.sensor_lateral);r.step()
                    self.assertFalse(owner.released)
                self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
                for i in range(1,81):
                    r.raw.sensor_lateral=i*.1;r.raw.walk(r.raw.sensor_lateral);r.step()
                r.raw.person_visible=False
                for _ in range(80):
                    r.step();self.assertFalse(owner.released)
                for _ in range(15):r.step()
                self.assertTrue(owner.released,str(owner.detail));history.append(owner.detail)
                # Current Depth invalidation revokes the second release.
                r.raw.depth_invalid=True;r.step()
                self.assertFalse(owner.released)
                self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
                terminal=scene.obs.stop(r)
                self.assertTrue(terminal['brake_confirmed'])
                result=dict(normal=r.boundary.normal_requests,readback=r.boundary.normal_confirmations,
                    controller=len(r.controller_calls),releases=history,terminal=terminal)
            finally:r.close()
            self.assertFalse(r.cleanup['core']['errors']);result['cleanup']=r.cleanup
            (OUT/'reentry.json').write_text(json.dumps(result,indent=2,default=str),encoding='utf8')

if __name__=='__main__':unittest.main()
