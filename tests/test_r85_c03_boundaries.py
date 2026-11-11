from dataclasses import replace
import unittest
from test_intersection_driving import inputs, policy
from test_scenario_phase import Harness

class ApproachTests(unittest.TestCase):
    def evaluate(self, *, room=4.5, progress=0., state='APPROACH', green=True):
        p=policy();p.controlled_single_crossing=True;p.state=state
        e,s,c,o=inputs(room=room,progress=progress,clear=False,green=green)
        p.bind(o,c,e)
        return p

    def test_unknown_distant_crossing_allows_only_depth_bounded_initial_approach(self):
        p=self.evaluate()
        self.assertGreater(p.details['cap_mps'],0.)
        self.assertLess(p.details['cap_mps'],20/3.6)
        self.assertFalse(p.details['global_clearance'])

    def test_missing_local_space_holds(self):
        self.assertEqual(0.,self.evaluate(room=0.).details['cap_mps'])

    def test_unknown_does_not_release_yield(self):
        self.assertEqual(0.,self.evaluate(state='YIELD').details['cap_mps'])

    def test_unknown_cannot_enter_conflict(self):
        self.assertEqual(0.,self.evaluate(progress=37.).details['cap_mps'])

    def test_red_still_holds(self):
        self.assertEqual(0.,self.evaluate(green=False).details['cap_mps'])

class TickTests(unittest.TestCase):
    def test_late_normal_native_return_does_not_issue_expired_settings_rpc(self):
        h=Harness()
        try:
            h.first_request();old=h.raw.tick;calls=[]
            original=h.phase.tick_returned;clock=h.phase._world_clock;validating=[False]
            def checked_clock():
                if validating[0]:calls.append('UNEXPECTED_RPC')
                return clock()
            def checked_return(*a):
                validating[0]=True
                try:return original(*a)
                finally:validating[0]=False
            h.phase.tick_returned=checked_return;h.phase._world_clock=checked_clock
            def late(**kw):
                h.pg.abort('NATIVE_IN_FLIGHT');h.clock.advance(.201)
                result=old(**kw)
                return result
            h.raw.tick=late
            with self.assertRaisesRegex(RuntimeError,'TIMEOUT'):h.world.tick()
            self.assertEqual([],calls)
            self.assertEqual('NOT_VERIFIED',h.phase.confirmation()['status'])
            self.assertIsNone(h.phase.inflight)
            events=[e['event'] for e in h.phase.events]
            self.assertIn('NATIVE_TICK_RETURN',events)
            self.assertIn('POST_TICK_VALIDATION_END',events)
        finally:h.close()
