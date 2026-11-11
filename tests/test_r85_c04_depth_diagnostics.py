"""Synthetic depth geometry checks; these do not certify a changed real camera."""
import unittest
import numpy as np
from autonomy.route import Route
from autonomy.types import Point
from autonomy.adapters.intersection_path_observations import RouteDepthProducer
from autonomy.adapters.restart_depth import DepthFrame
from test_intersection_driving import inputs, HASH


class DepthDiagnosticsTests(unittest.TestCase):
    def producer(self):
        cfg=dict(depth_width=640,depth_height=480,depth_fov=120.,
                 depth_xyz=[2.35,0.,3.2],depth_rotation=[-65.,0.,0.])
        p=RouteDepthProducer(Route([Point(0,0),Point(100,0)]),HASH,cfg,
            {'readback_verified':True,'ego_corners':[[-2.44,-1.,0.],[2.44,1.,1.5]]})
        rays=p.depth.rays@p.depth.R.T
        distance=np.where(rays[:,:,2]<-.01,-3.4/np.minimum(rays[:,:,2],-.01),999.)
        packed=np.clip(np.rint(distance*(16777215./1000)),0,16777215).astype(np.uint32)
        data=np.stack(((packed>>16)&255,(packed>>8)&255,packed&255,np.full_like(packed,255)),axis=-1).astype('uint8').tobytes()
        return p,data

    def observe(self,p,data,diagnostic=False):
        for n in (20,21,22):
            e,_,c,o=inputs(n)
            f=DepthFrame(o.path.origin,640,480,120.,data,(2.35,0.,3.2,-65.,0.,0.))
            result=p.observe(f,e,c,requested_distance_m=8.,pose_verified=True,
                             inspect_full_range=diagnostic)
        return result

    def test_diagnostic_full_range_keeps_default_proof_and_first_unknown(self):
        a,data=self.producer();b,_=self.producer()
        normal,nd=self.observe(a,data);diagnostic,dd=self.observe(b,data,True)
        self.assertEqual(normal,diagnostic)
        self.assertLess(len(nd['slices']),len(dd['slices']))
        # This ideal synthetic plane need not fail at the same slice as actual data.
        first=next(s for s in dd['slices'] if s['volume_geometric_visible']<s['volume_samples'])
        self.assertEqual('UNKNOWN',first['status'])
        self.assertEqual(0,first['volume_invalid_in_view'])
        self.assertEqual(0,first['volume_blocked_or_mixed'])

    def inject(self,p,kind):
        original=p.depth.sample
        def sample(d,points):
            cam,depth,valid=original(d,points)
            # Artificial one-slice fault followed by genuinely visible synthetic floor.
            if 3.45 < points[0,0] < 3.55:
                depth=depth.copy();valid=valid.copy()
                if kind=='invalid':depth[:,0]=np.nan;valid[0]=False
                else:depth[:,0]=cam[0,0]-.1
            return cam,depth,valid
        p.depth.sample=sample

    def test_far_free_islands_cannot_bridge_unknown(self):
        p,data=self.producer();self.inject(p,'invalid')
        proof,detail=self.observe(p,data,True)
        self.assertAlmostEqual(1.,proof.clear_distance_m)
        self.assertEqual('UNKNOWN',detail['slices'][10]['status'])
        self.assertEqual('OBSERVED_FREE',detail['slices'][11]['status'])
        self.assertEqual(1,detail['slices'][10]['volume_invalid_in_view'])
        self.assertEqual(0,detail['slices'][10]['volume_blocked_or_mixed'])

    def test_blocked_or_mixed_depth_does_not_claim_identified_obstacle(self):
        p,data=self.producer();self.inject(p,'near')
        proof,detail=self.observe(p,data,True)
        self.assertAlmostEqual(1.,proof.clear_distance_m)
        s=detail['slices'][10]
        self.assertEqual(1,s['volume_blocked_or_mixed'])
        self.assertEqual(0,s['volume_invalid_in_view'])
        self.assertEqual('UNKNOWN',s['status'])

    def test_default_still_stops_at_first_injected_invalid_slice(self):
        p,data=self.producer();self.inject(p,'invalid')
        proof,detail=self.observe(p,data)
        self.assertAlmostEqual(1.,proof.clear_distance_m)
        self.assertEqual(11,len(detail['slices']))

    def test_invalid_diagnostic_flag_is_rejected(self):
        p,data=self.producer();e,_,c,o=inputs()
        f=DepthFrame(o.path.origin,640,480,120.,data,())
        with self.assertRaisesRegex(ValueError,'DIAGNOSTIC_MODE_BOOL'):
            p.observe(f,e,c,requested_distance_m=8.,inspect_full_range='false')

    def test_projection_inverse_preserves_sensor_relative_coordinates(self):
        p,_=self.producer();points=np.array([[2.5,-1.,0.],[6.,1.,2.],[14.,0.,.2]])
        cam,u,v,_=p.depth.project(points)
        rays=np.column_stack((np.ones(3),(u-320)/p.depth.f,-(v-240)/p.depth.f))
        recovered=(rays*cam[:,0,None])@p.depth.R.T+p.depth.t
        np.testing.assert_allclose(points,recovered,atol=1e-12)


if __name__=='__main__':unittest.main()
