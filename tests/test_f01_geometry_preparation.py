"""External geometry/physics doubles; production preparation and F01 path."""
import json,math,os,unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import test_f01_live_entry as entry
from autonomy.adapters.scenario_preparation import ActorPreparation

def capture_cleanup_record(r):
    close=r.boundary.close
    def observed_close():
        result=close()
        r.geometry_saved=json.loads((r.boundary.output/'f01-geometry.json').read_text(encoding='utf-8'))
        return result
    r.boundary.close=observed_close

class SettlingScene(entry.Scene):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        p=self.walker
        def pose():
            t=entry.flow.act.transform(p.x,p.y)
            t.location.z=.9+(.5 if self.frame<25 else .05)
            return t
        p.get_transform=pose
        p.get_velocity=lambda:NS(x=0.,y=0.,z=-1.5 if self.frame<25 else 0.)
        p.bounding_box=NS(get_world_vertices=lambda t:[NS(x=t.location.x+x,y=t.location.y+y,z=t.location.z+z)
            for x in (-.25,.25) for y in (-.25,.25) for z in (-.9,.9)])

class GeometryTests(unittest.TestCase):
    def test_settling_to_official_sensor_core_controller_readback_end(self):
        original=entry.rig;captured=[]
        def rig(label):
            r=original(label);captured.append(r);capture_cleanup_record(r)
            self.assertEqual('PENDING',r.boundary.geometry_first['status'])
            self.assertGreater(r.boundary.geometry_first['bodies']['walker']['position_m'][2],1.)
            self.assertTrue(r.boundary.preparation.ready)
            self.assertGreaterEqual(r.boundary.preparation.since.frame,25)
            self.assertTrue(all(c.throttle==0 and c.brake==1 for f,c in r.raw.ego.control_history if f<45))
            return r
        folder=Path(os.environ['ROUTE_BINDING_EVIDENCE'])/'settling-e2e'
        with patch.object(entry,'Scene',SettlingScene),patch.object(entry,'rig',rig),patch.dict(os.environ,ROUTE_BINDING_EVIDENCE=str(folder)):
            entry.EntryTests('test_official_live_entry_complete').test_official_live_entry_complete()
        r=captured[0]
        record=r.geometry_saved
        self.assertEqual('PENDING',record['first']['status']);self.assertIsNone(record['first_failure'])
        self.assertTrue(record['preparation']['ready'])
        (folder/'f01-geometry.json').write_text(json.dumps(record,indent=2),encoding='utf-8')

    def test_road_relative_height_and_bbox_origin(self):
        with patch.object(entry,'Scene',SettlingScene):r=entry.rig('height')
        try:
            b=r.boundary;p=r.raw.walker;pose=p.get_transform;roadmap=b.npc_map;get=roadmap.get_waypoint
            def shifted_pose():
                t=pose();t.location.z+=40.;return t
            def shifted_road(*a,**kw):
                w=get(*a,**kw);w.transform.location.z+=40.;return w
            p.get_transform=shifted_pose;roadmap.get_waypoint=shifted_road
            _,gt=b._collect(b._clock())
            self.assertAlmostEqual(.05,b.geometry_latest['road']['bbox_bottom_height_m'])
            self.assertEqual([],b._supervise(gt))
        finally:r.close()

    def test_nonfinite_bad_road_height_gap_and_binding_fail_closed(self):
        for case in ('nan','road','height','gap','identity','frame'):
            with self.subTest(case=case):
                r=entry.rig('invalid-'+case);b=r.boundary;p=r.raw.walker;capture_cleanup_record(r)
                try:
                    if case=='nan':p.x=float('nan')
                    elif case=='road':
                        get=b.npc_map.get_waypoint
                        def wrong(*a,**kw):
                            w=get(*a,**kw);w.road_id=99;return w
                        b.npc_map.get_waypoint=wrong
                    elif case=='height':
                        get=p.bounding_box.get_world_vertices
                        def high(t):
                            vs=get(t)
                            for v in vs:v.z+=2.
                            return vs
                        p.bounding_box.get_world_vertices=high
                    elif case=='gap':p.x=r.raw.ego.x;p.y=r.raw.ego.y
                    elif case=='identity':p.attributes['role_name']='wrong'
                    clock=b._clock()
                    if case=='frame':clock=type(clock)(clock.timestamp_s,clock.frame+1)
                    try:
                        _,gt=b._collect(clock)
                        reasons=b._supervise(gt)
                        self.assertTrue(reasons);self.assertIn('F01_GT_TWO_METRE_VETO',reasons)
                    except (ValueError,RuntimeError) as exc:self.assertNotEqual('gap',case,str(exc))
                    self.assertIsNotNone(b.geometry_failure)
                    self.assertFalse((b.output/'f01-geometry.json').exists())
                finally:r.close()
                saved=r.geometry_saved
                self.assertIsNotNone(saved['first_failure'])

    def test_npc_pending_uses_existing_timeout_and_hold(self):
        r=entry.rig('pending-timeout')
        try:
            b=r.boundary;_,gt=b._collect(b._clock());old=b.preparation
            config={'actors':old.actors,'initial_gap_tolerance_m':old.drift_limit,
                'evaluation_contract':{'normal_sensor_and_gt_stop_mps':old.speed_limit,'continuous_hold_s':old.hold_s}}
            prep=ActorPreparation(config,old.ground_z);clock=b._clock();cls=type(clock)
            geometry={'ego':True,'lead':True,'additional_ready':False}
            for i in range(41):
                self.assertEqual([],prep.observe(cls(clock.timestamp_s+i*.05,clock.frame+i),gt['gap'],geometry))
                self.assertFalse(prep.ready)
            self.assertEqual(['PHYSICS_SETTLING_TIMEOUT'],prep.observe(cls(clock.timestamp_s+2.05,clock.frame+41),gt['gap'],geometry))
        finally:r.close()

    def test_invalid_geometry_brakes_through_existing_owner_before_record_io(self):
        r=entry.rig('geometry-abort');b=r.boundary;capture_cleanup_record(r)
        try:
            before=b.normal_confirmations;r.raw.walker.x=float('nan');r.raw.emit()
            r.loop.step()
            self.assertIsNotNone(r.loop.termination.request)
            self.assertFalse((b.output/'f01-geometry.json').exists())
            self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
            self.assertEqual(before,b.normal_confirmations)
            r.world.tick();r.loop.step()
            self.assertTrue(r.loop.termination.result['brake_confirmed'])
            n=len(r.controller_calls);r.loop.step();self.assertEqual(n,len(r.controller_calls))
        finally:r.close()
        self.assertEqual('F01_NPC_INVALID_GEOMETRY',r.geometry_saved['first_failure']['failure'])

    def test_common_preparation_without_npc_gate_unchanged(self):
        # Shared optional gate does not affect P1A/P1E preparation or first
        # official request; no full endpoint/lead regression replay.
        for moving in (False,True):
            r=entry.flow.Rig(moving=moving,label='geometry-regression-'+str(moving))
            try:
                self.assertTrue(r.boundary.preparation.ready)
                self.assertEqual(1,r.boundary.normal_requests)
                self.assertEqual(1,len(r.controller_calls))
                self.assertEqual(1,r.boundary.normal_confirmations)
                self.assertEqual(3,len(r.phase.link.records))
            finally:r.close()

if __name__=='__main__':unittest.main()
