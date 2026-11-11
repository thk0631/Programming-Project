import unittest,json
from unittest.mock import patch
from dataclasses import replace
from pathlib import Path
import test_f01_one_shot as one
import test_f01_path_risk as prior
import test_f01_resume20 as scene
import test_f01_resume_continuity as timing
import test_f01_visible_departure as visible

class Boundaries(unittest.TestCase):
    def test_new_policy_codec_stale_duplicate_delayed_and_wrong_owner(self):
        with one.selected(),patch.object(prior,'OUT',one.OUT):
            prior.PathRiskTests('test_operating_stale_codec_transport_faults').test_operating_stale_codec_transport_faults()

    def test_new_policy_depth_measured_physical_obstacle(self):
        import test_f01_low_confidence_filter as weak
        with one.selected(),patch.object(scene,'Scene',weak.WeakHumanScene),prior.hood_scene():
            r=scene.rig('one-shot-depth-obstacle')
            try:
                r.raw.obstacle_enabled=True
                r.raw.position(9.)
                r.step()
                c=r.loop.lease.clearance_input
                self.assertLessEqual(c.visible_distance_m,2.)
                self.assertEqual(0.,r.core.service.endpoint.core.pedestrian_owner.detail['cap_mps'])
                self.assertEqual(1.,r.raw.ego.commands[-1].brake)
                self.assertTrue(scene.obs.stop(r)['brake_confirmed'])
            finally:r.close()

    def test_new_policy_peer_rejects_premature_completion(self):
        with one.selected(),patch.object(scene,'Scene',prior.Road19Scene),prior.hood_scene():
            r=scene.rig('one-shot-premature-flag')
            try:
                owner=r.core.service.endpoint.core.pedestrian_owner
                self.assertFalse(owner.pedestrian_yield_completed)
                proof=dict(owner.detail,path_departure=dict(owner.detail['path_departure'],
                    one_shot=dict(owner.detail['path_departure']['one_shot'],pedestrian_yield_completed=True)))
                with self.assertRaisesRegex(ValueError,'PEER_READBACK_LATCH_MISMATCH'):
                    r.boundary._endpoint_valid(None,None,None,None,{'pedestrian_stop':proof})
                self.assertFalse(r.boundary.pedestrian_yield_completed)
                self.assertTrue(scene.obs.stop(r)['brake_confirmed'])
            finally:r.close()

    def test_no_ack_wrong_readback_and_strict_cycle_still_abort(self):
        for n in ('test_missing_ack_has_own_finite_bound','test_wrong_readback_still_aborts','test_strict_mode_keeps_cycle_deadline'):
            case=timing.TimingTests(n)
            try:getattr(case,n)()
            finally:case.doCleanups()

    def test_existing_four_second_and_visible_policies_preserved(self):
        for n in ('test_four_seconds_preserved_and_safe_reacquisition_independent','test_visible_inside_unknown_or_third_hazard_hold'):
            getattr(visible.VisibleTests(n),n)()

    def test_p1a_p1e_first_official_request(self):
        import test_p1ae_sensor_flow as flow
        flow.FlowTests('test_01_official_factories_reach_first_remote_request').test_01_official_factories_reach_first_remote_request()

    def test_p1d_both_directions_first_official_request(self):
        import test_p1d_sensor_flow as flow
        flow.FlowTests('test_factory_to_first_remote_request_both_directions').test_factory_to_first_remote_request_both_directions()

    def test_p1c_first_official_request(self):
        import test_p1c_sensor_flow as flow
        r=flow.Rig(session='offline-one-shot-p1c-regression')
        try:
            self.assertIsNone(r.loop.termination.request)
            self.assertEqual(1,r.boundary.normal_requests)
        finally:r.close()

if __name__=='__main__':unittest.main()
