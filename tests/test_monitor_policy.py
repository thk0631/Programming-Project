"""Real saved-map placement; no runtime process or success geometry doubles."""
import copy
import json
import unittest
from autonomy.m3_urban_ego import route_from
from autonomy.scenario_turns import digest
import test_generated_route_binding as prior
import test_generated_route_final as grp

EVIDENCE=[]
def record(name,d):
    prior.emit(name,d);EVIDENCE.append(dict(case=name,**d))

class MonitorTests(unittest.TestCase):
    def test_original_goal_unchanged_rejected_and_right_independent(self):
        b=prior.binder()
        for kind in ('LEFT','RIGHT'):
            d=grp.generated(kind);before=copy.deepcopy(d)
            s=b.analyze(d,'offline-monitor-'+kind)
            self.assertEqual(before,d);self.assertEqual(before,s['document'])
            self.assertIn('MONITOR_NO_SAME_LANE_ROOM',s['evidence_binding']['issues'])
            self.assertIsNone(s['monitor'])
            if kind=='RIGHT':self.assertIn('UNBOUND_SIGNAL:465',s['evidence_binding']['issues'])
            else:self.assertAlmostEqual(d['inputs']['goal']['address'][3],5.,places=4)
            record('original-'+kind,s)

    def test_supported_selection_repeat_restore_and_tampering(self):
        b=prior.binder();d=prior.generated('LEFT');s=b.select(d,'offline-monitor-supported')
        self.assertEqual(d,s['document']);self.assertEqual(digest(s),digest(b.select(d,s['session_id'])))
        chosen=s['evidence_binding']['body']['placement']['selected']
        self.assertGreaterEqual(chosen['worst_route_gap_m'],2.)
        self.assertLess(s['monitor']['s'],d['route'][-1]['s'])
        a=prior.restore(json.dumps(s));c=prior.restore(json.dumps(s));self.assertEqual(a.binding,c.binding)
        for key in ('monitor','policy','gap'):
            bad=copy.deepcopy(s)
            if key=='monitor':bad['monitor']['yaw_rad']+=.06
            elif key=='policy':bad['evidence_binding']['body']['placement']['policy']['step_m']=1.
            else:bad['evidence_binding']['body']['placement']['selected']['worst_route_gap_m']=99.
            with self.subTest(key=key),self.assertRaises(ValueError):prior.restore(json.dumps(bad))
        # Existing nominal eight-metre placement is still recorded, but its
        # former position-only proof is not a heading/sweep uncertainty proof.
        trials=s['evidence_binding']['body']['placement']['candidates']
        self.assertEqual(trials[0]['offset_m'],8.)
        self.assertTrue(any(t['status']=='REJECT' for t in trials))
        record('supported-selection',s)

    def test_original_max_nominal_room_is_insufficient(self):
        b=prior.binder();d=grp.generated('LEFT');end=d['route'][-1]
        p=b.monitor_selection(d,route_from(d))
        # Road8's final five metres are straight; even a point center at s=0
        # has less separation than two recorded half-bodies +2m+pose errors.
        addresses=[b.router.address(8,1,s) for s in (.001,1.,2.,3.,4.,5.)]
        self.assertLess(max(x['yaw_rad'] for x in addresses)-min(x['yaw_rad'] for x in addresses),1e-6)
        body_length=max(x for x,y,z in b.corners)-min(x for x,y,z in b.corners)
        required=body_length+2.+1.
        self.assertLess(end['s'],required)
        self.assertEqual(p['status'],'NO_FEASIBLE_SAMPLED_SAME_LANE_CANDIDATE')
        record('necessary-straight-center-bound',dict(available_center_separation_upper_m=end['s'],
            required_nominal_collinear_separation_m=required,recorded_body_length_m=body_length,
            deficit_m=required-end['s'],scope='SAME_LANE_CENTERLINE_NOMINAL_PLACEMENT; finite lateral/heading configurations not a universal proof',
            body_corners=b.corners,addresses=addresses,placement=p))
