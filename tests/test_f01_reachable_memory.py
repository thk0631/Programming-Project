"""Reachability is conditional; no candidate speed prior is validated here."""
import unittest,json
from pathlib import Path
from unittest.mock import patch
import test_f01_lost_candidate as previous
import test_f01_path_risk as prior
import test_f01_resume20 as scene
from autonomy.pedestrian_resume import PathDeparture,reachable_envelope
OUT=Path(__file__).resolve().parents[1]/'results/analysis/2026-11-10-f01-reachable-memory'

class ReachableMemoryTests(unittest.TestCase):
    def test_last_valid_evidence_survives_invalid_then_loss(self):
        p=PathDeparture()
        for i in range(12):p.observe(previous.clear(prior.env(0,8)),i*.05,20.,80.)
        t=p.tracks[0];last=t['last'];safe=t['last_safe_evidence'];count=t['samples']
        self.assertFalse(p.observe(previous.clear(prior.env(0,8,observed=False)),.6,20.,80.))
        self.assertEqual(last,t['last']);self.assertEqual(safe,t['last_safe_evidence']);self.assertEqual(count,t['samples'])
        self.assertEqual('DEGRADED_WITH_LAST_VALID_POSITION',t['state'])
        for i in range(13,31):self.assertFalse(p.observe(previous.clear(),i*.05,20.,80.))
        self.assertEqual('LOST_WITH_LAST_VALID_POSITION',t['state'])
        self.assertEqual('UNBOUNDED_NO_VALIDATED_MOTION_BOUND',t['reachability']['status'])
        self.assertTrue(t['blocking']);self.assertFalse(t['lateral_reachable_region_observed'])
        self.assertEqual(last,t['last'])

    def test_conditional_growth_not_frozen_position_or_timeout_clear(self):
        v=prior.env(0,8)
        a=reachable_envelope(v,1.,1.5,maximum_speed_mps=2.,horizon_s=.35)
        self.assertAlmostEqual(1.7,a['radius_m']);self.assertAlmostEqual(v.lateral_min_m-1.7,a['envelope'].lateral_min_m)
        self.assertIsNone(reachable_envelope(v,1.,1.5)['envelope'])
        for speed in (0.,-1.,float('inf')):
            with self.assertRaises(ValueError):reachable_envelope(v,1.,1.5,maximum_speed_mps=speed)
        with self.assertRaises(ValueError):reachable_envelope(v,2.,1.)
        p=PathDeparture(motion_bound_mps=2.) # explicit synthetic assumption ONLY
        for i in range(12):p.observe(previous.clear(prior.env(0,4),prior.env(1,8)),i*.05,20.,80.)
        self.assertTrue(p.observe(previous.clear(prior.env(0,4)),.6,20.,80.))
        for i in range(13,61):p.observe(previous.clear(prior.env(0,4)),i*.05,20.,80.)
        self.assertTrue(p.missing_blockers);self.assertFalse(p.tracks[1]['reachable_path_separated'])
        self.assertEqual(2,len(p.tracks)) # no timer deletion

    def test_third_unknown_inside_inward_and_short_depth(self):
        for kind in ('unknown','inside','inward','short_depth'):
            with self.subTest(kind=kind):
                p=PathDeparture(motion_bound_mps=2.)
                for i in range(12):
                    lat=0. if kind=='inside' else 8.-.05*i if kind=='inward' else 8.
                    p.observe(previous.clear(prior.env(0,4),prior.env(1,-7),prior.env(2,lat,observed=kind!='unknown')),
                              i*.05,20.,80.)
                for i in range(12,30):
                    self.assertFalse(p.observe(previous.clear(prior.env(0,4),prior.env(1,-7),visible=5. if kind=='short_depth' else 30.),i*.05,20.,80.))

    def test_known_observation_association_and_source_json(self):
        from autonomy.ros2_contract import _scenario_json
        p=PathDeparture()
        for i in range(30):p.observe(previous.clear(prior.env(0,8)),i*.05,20.,80.)
        self.assertEqual(1,len(p.tracks))
        self.assertEqual('UNBOUND',_scenario_json(p.diagnostics())['motion_bound_basis'])
        self.assertFalse(p.observe(previous.clear(prior.env(0,0)),1.5,20.,80.))

    def test_official_visible_release_reentry_and_unknown_braking(self):
        with patch.object(previous,'OUT',OUT):
            previous.LostCandidateTests('test_official_reentry_and_unknown_stop').test_official_reentry_and_unknown_stop()

    def test_official_codec_stale_transport_cleanup(self):
        with patch.object(prior,'OUT',OUT):
            prior.PathRiskTests('test_operating_stale_codec_transport_faults').test_operating_stale_codec_transport_faults()

    def test_official_lost_without_bound_brakes_and_cleans(self):
        with patch.object(scene,'Scene',prior.MultiScene),patch.object(scene.Backend,'detect',prior.detect_multiple),prior.hood_scene():
            r=scene.rig('reachable-memory-unbound');report={}
            try:
                speed=0.
                for _ in range(140):
                    applied=r.raw.ego.commands[-1]
                    speed=max(0.,speed+(3*applied.throttle-5*applied.brake-.1*speed)*.05)
                    r.step(r.raw.progress+speed*.05)
                    if r.raw.progress>=20.:break
                # Continuous measured crossing; no teleported identity shortcut.
                for i in range(1,116):
                    r.raw.sensor_lateral=-3.5+i*.1;r.raw.walk(r.raw.sensor_lateral)
                    applied=r.raw.ego.commands[-1]
                    speed=max(0.,speed+(3*applied.throttle-5*applied.brake-.1*speed)*.05)
                    r.step(r.raw.progress+speed*.05)
                for _ in range(25):r.step()
                owner=r.core.service.endpoint.core.pedestrian_owner
                self.assertTrue(owner.risk_seen);self.assertTrue(owner.released,str(owner.detail))
                r.raw.person_visible=False
                for _ in range(3):r.step()
                self.assertFalse(owner.released)
                self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
                self.assertTrue(owner.departure.missing_blockers)
                report=dict(proof=owner.detail,normal=r.boundary.normal_requests,readback=r.boundary.normal_confirmations,
                    controller=len(r.controller_calls),terminal=scene.obs.stop(r),scope='SYNTHETIC_EXTERNAL_WORLD_SENSOR_BUS')
            finally:r.close()
            self.assertTrue(report['terminal']['brake_confirmed']);self.assertFalse(r.cleanup['core']['errors'])
            report['cleanup']=r.cleanup
            (OUT/'official-unbound-hold.json').write_text(json.dumps(report,indent=2,default=str),encoding='utf8')

if __name__=='__main__':unittest.main()
