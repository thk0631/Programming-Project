"""Live08 follow-up: release continuity and bounded diagnostic cycle contract."""
import unittest,json
from pathlib import Path
from unittest.mock import patch
import test_f01_low_confidence_filter as old
import test_f01_path_risk as prior
import test_f01_visible_departure as visible
import test_f01_resume20 as scene
from autonomy.pedestrian_last_valid_4s import LastValid4s
from autonomy.adapters.scenario_phase import PhaseGuard

OUT=Path(__file__).resolve().parents[1]/'results/analysis/2026-11-10-f01-resume-continuity'
PROFILE='remote_pedestrian_resume20_v1'

class PolicyTests(unittest.TestCase):
    def seed(self):
        p=LastValid4s()
        for i in range(11):p.observe(old.observed(i*.05,prior.env(0,8.)),i*.05,20.,80.)
        self.assertTrue(p.memory_clear);p.set_release(True)
        return p

    def test_released_loss_reacquisition_and_reentry(self):
        p=self.seed()
        for i in range(11,60):
            vs=(prior.env(0,8.),) if i%3==0 else ()
            self.assertTrue(p.observe(old.observed(i*.05,*vs),i*.05,20.,80.))
        self.assertFalse(p.observe(old.observed(3.,prior.env(0,7.)),3.,20.,80.))
        p.set_release(False);self.assertFalse(p.released_tracks)
        self.assertFalse(p.observe(old.observed(3.05),3.05,20.,80.))

    def test_new_independent_unknown_or_intruding_candidate_still_blocks(self):
        for v in (prior.env(1,0.),prior.env(1,8.,observed=False)):
            p=self.seed()
            self.assertFalse(p.observe(old.observed(.55,prior.env(0,8.),v),.55,20.,80.))
            p.set_release(False)
            self.assertFalse(p.observe(old.observed(.6),.6,20.,80.))

    def test_current_depth_freshness_time_and_weak_risk_still_block(self):
        for kwargs in ({'valid':False},{'fresh':False}):
            p=self.seed();self.assertFalse(p.observe(old.observed(.55,**kwargs),.55,20.,80.))
        p=self.seed();self.assertFalse(p.observe(old.observed(.65),.65,20.,80.))
        old.FilterTests('test_new_weak_excluded_but_linked_weak_is_retained').test_new_weak_excluded_but_linked_weak_is_retained()

    def test_unreleased_visible_and_four_second_branches_unchanged(self):
        for n in ('test_four_seconds_preserved_and_safe_reacquisition_independent',
                  'test_mixed_safe_visible_and_lost_requires_each_lost_four_seconds',
                  'test_visible_inside_unknown_or_third_hazard_hold'):
            getattr(visible.VisibleTests(n),n)()

    def test_old_person_behind_ego_does_not_mask_new_short_depth_prefix(self):
        p=self.seed()
        c=old.observed(.55);c.visible_distance_m=3.
        # Previously cleared person is now behind Ego; its old path interval
        # being covered cannot prove the NEW forward stopping corridor safe.
        self.assertFalse(p.observe(c,.55,50.,80.,horizon_s=.35+5./2.))

class TimingTests(unittest.TestCase):
    def harness(self,mode='diagnostic_only'):
        import test_scenario_phase as oldphase
        original=oldphase.PhaseGuard
        def factory(clock,**kwargs):
            return original(clock,**kwargs,diagnostic_profile=PROFILE,normal_cycle_deadline_mode=mode)
        with patch.object(oldphase,'PhaseGuard',factory):h=oldphase.Harness()
        self.addCleanup(h.close)
        return h

    def test_cycle_exceeds_200ms_with_readback_and_ack_continues(self):
        h=self.harness();h.first_request();start=h.pg.cycle_started
        h.clock.value=start+.19;h.world.tick()
        exchange=h.link.exchange
        def delayed(wire,wait):
            if json.loads(wire)['stage']=='END':h.clock.advance(.03)
            return exchange(wire,wait)
        h.link.exchange=delayed
        h.boundary.confirm_previous(h.current())
        self.assertEqual('COMPLETE',h.phase.stage)
        self.assertFalse(h.pg.fault.is_set());self.assertEqual(1,len(h.pg.cycle_warnings))
        self.assertTrue(any(e['event']=='ACK_END' for e in h.phase.events))
        h.phase.prepare(h.current());self.assertEqual('PREPARE',h.phase.stage)

    def test_strict_mode_keeps_cycle_deadline(self):
        h=self.harness('strict');h.first_request();h.world.tick();h.clock.value=h.pg.deadline+.001
        with self.assertRaisesRegex(RuntimeError,'CYCLE_DEADLINE'):h.boundary.confirm_previous(h.current())

    def test_no_reply_still_times_out(self):
        h=self.harness();h.pio.wait=lambda seconds:h.clock.advance(.01)
        with self.assertRaises(Exception):h.first_request()
        self.assertTrue(h.pg.fault.is_set());self.assertIn('TIMEOUT',h.pg.reason)

    def test_missing_ack_has_own_finite_bound(self):
        h=self.harness();h.first_request();h.world.tick()
        exchange=h.link.exchange
        def missing(wire,wait):
            if json.loads(wire)['stage']=='END':h.clock.advance(.201)
            return exchange(wire,wait)
        h.link.exchange=missing
        with self.assertRaisesRegex(RuntimeError,'PHASE_ACK_TIMEOUT'):h.boundary.confirm_previous(h.current())

    def test_stalled_cycle_still_aborts(self):
        h=self.harness();h.first_request();h.clock.value=h.pg.cycle_started+2.001
        with self.assertRaisesRegex(RuntimeError,'CYCLE_IO_STALL_TIMEOUT'):h.pg.check()

    def test_wrong_readback_still_aborts(self):
        h=self.harness();h.first_request();h.world.tick()
        from dataclasses import replace
        with self.assertRaises(RuntimeError):h.phase.readback(h.boundary,replace(h.current(),frame=h.current().frame+1))
        self.assertTrue(h.pg.fault.is_set())

    def test_stale_command_before_apply_rejected(self):
        h=self.harness()
        before=h.phase.before_apply
        def delay(cmd,clock,normal):
            if normal:h.clock.advance(.201)
            return before(cmd,clock,normal)
        h.phase.before_apply=delay
        with self.assertRaises(Exception):h.first_request()
        self.assertEqual('STALE_COMMAND_BEFORE_APPLY',h.pg.reason)

    def test_diagnostic_scope_is_explicit(self):
        with self.assertRaisesRegex(ValueError,'F01_DEBUG_CYCLE_MODE_SCOPE'):
            PhaseGuard(lambda:0.,offline_only=True,normal_cycle_deadline_mode='diagnostic_only')
        self.assertEqual('strict',PhaseGuard(lambda:0.,offline_only=True).normal_cycle_deadline_mode)

class OfficialTests(unittest.TestCase):
    def test_official_resume_loss_delays_destination(self):
        from test_f01_recovery import NpcPath
        approval=scene.approval
        with old.selected(),patch.object(scene,'Scene',prior.Road19Scene),prior.hood_scene(),\
                patch.object(scene,'approval',lambda:dict(approval(),normal_cycle_deadline_mode='diagnostic_only')):
            r=scene.rig('continuity-diagnostic');history=[];v=0.;released=False;result={}
            readback=r.phase.readback;exchange=r.phase.link.exchange
            def paced(boundary,clock):
                if r.phase.stage=='READBACK' and r.phase.epoch%100==0:
                    r.clock.value=max(r.clock.value,r.phase.guard.cycle_started+.19)
                return readback(boundary,clock)
            def ack(wire,wait):
                if json.loads(wire)['stage']=='END' and r.phase.epoch%100==0:r.clock.advance(.03)
                return exchange(wire,wait)
            r.phase.readback=paced;r.phase.link.exchange=ack
            try:
                self.assertEqual('diagnostic_only',r.phase.guard.normal_cycle_deadline_mode)
                npc=NpcPath(r,PROFILE,1.2)
                for i in range(1190):
                    applied=r.raw.ego.commands[-1]
                    v=max(0.,v+(3.*applied.throttle-5.*applied.brake-.1*v)*.05)
                    npc.step();r.raw.sensor_lateral=npc.lateral()
                    if released:r.raw.person_visible=False
                    c=r.step(r.raw.progress+v*.05)
                    self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                    owner=r.core.service.endpoint.core.pedestrian_owner
                    if released:self.assertTrue(owner.released,owner.detail)
                    released=released or owner.released
                    history.append(dict(frame=r.raw.frame,progress=r.raw.progress,speed=v,
                        released=owner.released,state=owner.state,cap=owner.cap,
                        reason=owner.departure.reason,persons=r.loop.lease.clearance_input.person_count,
                        throttle=c.throttle,brake=c.brake))
                    if i%100==0:print('continuity-cycle',i,round(r.raw.progress,2),owner.state,flush=True)
                    if r.boundary.trial.summary()['complete']:break
                self.assertTrue(r.boundary.trial.summary()['complete'],r.boundary.trial.summary())
                self.assertGreater(r.raw.progress,79.5);self.assertGreater(max(h['speed'] for h in history),4.5)
                self.assertGreater(len(r.phase.guard.cycle_warnings),0)
                n=r.boundary.normal_requests
                self.assertEqual(n,len(r.controller_calls));self.assertEqual(n,r.boundary.normal_confirmations)
                self.assertEqual(n*3,len(r.phase.link.records))
                self.assertEqual([1]*n,list(r.core.service.endpoint.step_counts.values()))
                terminal=scene.obs.stop(r);self.assertTrue(terminal['brake_confirmed'])
                result=dict(normal=n,controller=n,apply=n,readback=n,ack=n*3,
                    trial=r.boundary.trial.summary(),terminal=terminal,warnings=r.phase.guard.cycle_warnings,
                    scope='OFFICIAL_OPERATING_PATH; SYNTHETIC_WORLD_BUS_CLOCK_SENSOR_RENDERER_AND_PHYSICS')
            finally:
                r.close();result.update(history=history,cleanup=r.cleanup)
                (OUT/'official-continuity.json').write_text(json.dumps(result,indent=2,default=str),encoding='utf8')
            self.assertFalse(r.cleanup['core']['errors']);self.assertEqual(1,r.worker_stops)

    def test_official_absence_reentry_second_resume_depth_fault(self):
        approval=scene.approval
        with patch.object(scene,'approval',lambda:dict(approval(),normal_cycle_deadline_mode='diagnostic_only')),\
                patch.object(visible,'OUT',OUT):
            visible.VisibleTests('test_official_absence_reentry_and_second_resume').test_official_absence_reentry_and_second_resume()

if __name__=='__main__':unittest.main()
