"""Focused visible/lost branches; external sensors/clocks only, no CARLA server."""
import json,unittest
from pathlib import Path
from unittest.mock import patch
import test_f01_low_confidence_filter as old
import test_f01_path_risk as prior
import test_f01_resume20 as scene
from autonomy.pedestrian_last_valid_4s import LastValid4s

OUT=Path(__file__).resolve().parents[1]/'results/analysis/2026-11-10-f01-path-resume-deadline'

class VisibleTests(unittest.TestCase):
    def seed(self,*vs):
        p=LastValid4s()
        for i in range(11):p.observe(old.observed(i*.05,*vs),i*.05,20.,80.)
        return p

    def test_visible_safe_without_absence_and_inward_veto(self):
        p=self.seed(prior.env(0,8.))
        self.assertTrue(p.memory_clear);self.assertIsNone(p.loss_since)
        self.assertEqual('CURRENT_PERSONS_OUTSIDE_NONCLOSING_PATH_CONFIRMED',p.reason)
        self.assertFalse(p.observe(old.observed(.55,prior.env(0,7.5)),.55,20.,80.))

    def test_mixed_safe_visible_and_lost_requires_each_lost_four_seconds(self):
        p=self.seed(prior.env(0,8.),prior.env(1,-8.))
        for i in range(11,90):
            self.assertFalse(p.observe(old.observed(i*.05,prior.env(0,8.)),i*.05,20.,80.))
        self.assertTrue(p.observe(old.observed(4.5,prior.env(0,8.)),4.5,20.,80.))
        self.assertIsNone(p.loss_since)

    def test_visible_inside_unknown_or_third_hazard_hold(self):
        for v in (prior.env(1,0.),prior.env(1,8.,observed=False)):
            p=self.seed(prior.env(0,8.),v)
            self.assertFalse(p.memory_clear)
        p=self.seed(prior.env(0,8.))
        self.assertFalse(p.observe(old.observed(.55,prior.env(0,8.,observed=False)),.55,20.,80.))
        self.assertIsNotNone(p.tracks[0]['last'])

    def test_four_seconds_preserved_and_safe_reacquisition_independent(self):
        p=self.seed(prior.env(0,8.))
        for i in range(11,91):self.assertFalse(p.observe(old.observed(i*.05),i*.05,20.,80.))
        self.assertTrue(p.observe(old.observed(4.55),4.55,20.,80.))
        self.assertTrue(p.observe(old.observed(4.6,prior.env(0,8.)),4.6,20.,80.))
        self.assertIsNone(p.loss_since)
        self.assertFalse(p.observe(old.observed(4.65,prior.env(0,0.)),4.65,20.,80.))

    def test_faults_and_weak_filter_preserved(self):
        for name in ('test_new_weak_excluded_but_linked_weak_is_retained',
                     'test_depth_invalid_freshness_time_and_binding',
                     'test_inside_unknown_inward_and_weak_unobserved_hold'):
            getattr(old.FilterTests(name),name)()

    def test_official_visible_person_destination(self):
        with old.selected(),patch.object(scene,'Scene',prior.Road19Scene),patch.object(scene,'OUT',OUT),prior.hood_scene():
            scene.ResumeTests('test_command_driven_cross_stop_clear_resume_destination').test_command_driven_cross_stop_clear_resume_destination()
        result=json.loads((OUT/'complete-flow.json').read_bytes())
        first=next(h for h in result['history'] if h['control']['released'])
        self.assertGreater(first['clearance']['person_count'],0)
        self.assertEqual('CURRENT_PERSONS_OUTSIDE_NONCLOSING_PATH_CONFIRMED',first['control']['path_departure']['reason'])
        self.assertEqual(0.,first['control']['path_departure']['absence_elapsed_sim_s'])

    def test_official_absence_reentry_and_second_resume(self):
        # Retain the real factory/producer/codec/core/apply/readback rig.
        # Hide only AFTER two valid outside measurements and BEFORE clearance
        # has lasted .5s, so the separate absence branch must do the release.
        with old.selected(),patch.object(scene,'Scene',prior.Road19Scene),prior.hood_scene():
            r=scene.rig('visible-then-absence');speed=0.;history=[]
            try:
                def step():
                    nonlocal speed
                    cmd=r.raw.ego.commands[-1]
                    speed=max(0.,speed+(3*cmd.throttle-5*cmd.brake-.1*speed)*.05)
                    r.step(r.raw.progress+speed*.05)
                    self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                    return r.core.service.endpoint.core.pedestrian_owner
                for _ in range(140):
                    owner=step()
                    if r.raw.progress>=20.:break
                for i in range(1,116):
                    r.raw.sensor_lateral=-3.5+i*.1;r.raw.walk(r.raw.sensor_lateral);owner=step()
                    if owner.state=='CLEARANCE_CONFIRM':break
                self.assertEqual('CLEARANCE_CONFIRM',owner.state)
                self.assertFalse(owner.released)
                r.raw.person_visible=False
                for _ in range(90):
                    owner=step();self.assertFalse(owner.released)
                for _ in range(3):
                    owner=step()
                    if owner.released:break
                self.assertTrue(owner.released,str(owner.detail))
                self.assertGreaterEqual(owner.departure.absence_elapsed,4.5-1e-7)
                history.append(owner.detail)
                r.raw.person_visible=True
                # Continuous spatial observations connect the departing track
                # back into the path; avoid inventing a teleport association.
                for i in range(1,61):
                    r.raw.sensor_lateral=max(0.,r.raw.sensor_lateral-.1);r.raw.walk(r.raw.sensor_lateral);owner=step()
                self.assertFalse(owner.released);self.assertEqual(0.,owner.detail['cap_mps'])
                for i in range(1,81):
                    r.raw.sensor_lateral=i*.1;r.raw.walk(r.raw.sensor_lateral);owner=step()
                for _ in range(105):
                    owner=step()
                    if owner.released:break
                self.assertTrue(owner.released,str(owner.detail));history.append(owner.detail)
                self.assertGreater(owner.detail['cap_mps'],0.)
                r.raw.depth_invalid=True;owner=step()
                self.assertFalse(owner.released);self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
                terminal=scene.obs.stop(r);self.assertTrue(terminal['brake_confirmed'])
                counts=dict(normal=r.boundary.normal_requests,readback=r.boundary.normal_confirmations,controller=len(r.controller_calls))
            finally:r.close()
            self.assertFalse(r.cleanup['core']['errors'])
            (OUT/'absence-reentry.json').write_text(json.dumps(dict(counts=counts,releases=history,terminal=terminal,cleanup=r.cleanup),indent=2,default=str),encoding='utf8')

class CompletionDeadlineTests(unittest.TestCase):
    def setUp(self):
        from test_scenario_phase import Harness
        self.h=Harness()
    def tearDown(self):self.h.close()
    def finish(self):
        h=self.h;h.first_request();limit=h.pg.deadline
        h.world.tick()
        h.clock.value=limit-.02
        h.boundary.confirm_previous(h.current())
        self.assertEqual('COMPLETE',h.phase.stage)
        return limit
    def test_completed_cycle_old_deadline_cannot_abort_next_preparation(self):
        h=self.h;old_limit=self.finish();new_limit=h.pg.deadline
        self.assertEqual('PREPARE',h.pg.deadline_kind)
        self.assertAlmostEqual(h.clock()+2.,new_limit)
        h.clock.value=old_limit+.004;h.phase.check_live()
        h.phase.prepare(h.current())
        self.assertEqual(new_limit,h.pg.deadline)
        self.assertFalse(h.pg.fault.is_set())
    def test_completed_cycle_has_finite_nonrenewable_preparation(self):
        h=self.h;self.finish();h.clock.value=h.pg.deadline+.000001
        with self.assertRaisesRegex(RuntimeError,'PREPARE_DEADLINE'):h.phase.prepare(h.current())
        self.assertTrue(h.pg.fault.is_set())
    def test_unfinished_cycle_and_late_end_still_abort(self):
        h=self.h;h.first_request();h.world.tick();h.clock.value=h.pg.deadline+.000001
        with self.assertRaisesRegex(RuntimeError,'CYCLE_DEADLINE'):h.boundary.confirm_previous(h.current())
        self.assertTrue(h.pg.fault.is_set())

if __name__=='__main__':unittest.main()
