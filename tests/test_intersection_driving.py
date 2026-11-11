"""R85 focused synthetic tests. None is an actual driving/braking claim."""
from dataclasses import replace
from types import SimpleNamespace
import unittest

from autonomy.intersection_driving import (BrakingEnvelope,ObservedPath,DrivingObservation,
    IntersectionDrivingConstraint,arrival_window,conflict_windows)
from autonomy.crossing_yield import CrossingTrack,CrossingObservation,ConflictZone
from autonomy.types import Source,Stamp,Point,Signal,TrafficSignalObservation
from autonomy.sensor_contract import MeasurementOrigin
from autonomy.adapters.scenario_bridge import ScenarioCoreBridge
from autonomy.adapters.intersection_surface_motion import SurfaceMotionProducer
from autonomy.adapters.intersection_path_observations import RouteDepthProducer
from autonomy.adapters.restart_depth import DepthFrame
from test_scenario_bridge import ScenarioBridgeTests

ZONE=ConflictZone('cross','project_world_xy_m',39.,43.,-2.,2.)
HASH='a'*64

def envelope():return BrakingEnvelope(2.,.1,.25,1.,.3,35/3.6,'SYNTHETIC_ONLY')
def policy():return IntersectionDrivingConstraint(zone=ZONE,route_sha256=HASH,envelope=envelope(),
    cruise_mps=22/3.6,conflict_entry_m=39.,conflict_exit_m=43.)

def inputs(frame=20,speed=0.,progress=0.,tracks=(),clear=True,room=60.,green=True):
    e,s,c=ScenarioBridgeTests().inputs(frame,speed,100.)
    e=replace(e,ego=replace(e.ego,position=Point(progress,0)))
    s=replace(s,observation=replace(s.observation,exists=False,on_route=False,gap_m=None,relative_speed_mps=None))
    stamp=Stamp(Source.SENSOR,c.timestamp_s,c.frame,True)
    origin=MeasurementOrigin('depth',stamp)
    path=ObservedPath(origin,HASH,HASH,progress,room,60.,True)
    signal=TrafficSignalObservation(True,Signal.GREEN if green else Signal.RED,35.-progress,e.ego.stamp)
    crossing=CrossingObservation('cross','project_world_xy_m',('rgb','radar'),stamp,
        tuple(replace(t,stamp=stamp) for t in tracks),clear,not clear,'SYNTHETIC_PROOF' if clear else None,8.)
    return e,s,c,DrivingObservation(path,signal,MeasurementOrigin('rgb',stamp),crossing)

def track(y=0.):return CrossingTrack('sensor-track',41.,y,2.5,1.,0.,2. if y else 0.,.2,Stamp(Source.SENSOR,1.,20,True))

class EnvelopeTests(unittest.TestCase):
    def test_distance_increases_and_inverse(self):
        e=envelope();last=0.
        for speed in (0.,10/3.6,20/3.6,25/3.6,35/3.6):
            d=e.stopping_distance(speed);self.assertGreater(d,last);last=d
            self.assertAlmostEqual(speed,e.admissible_speed(d))

    def test_local_two_metres_does_not_allow20(self):
        self.assertLess(envelope().admissible_speed(2.),20/3.6)
        self.assertGreater(envelope().stopping_distance(35/3.6),25.)

    def test_no_nonfinite_or_unsupported_speed(self):
        with self.assertRaises(ValueError):replace(envelope(),deceleration_mps2=float('nan'))
        with self.assertRaises(ValueError):replace(envelope(),supported_speed_mps=36/3.6)
        with self.assertRaises(ValueError):replace(envelope(),command_delay_s=.1)

    def test_arrival_overlap_and_noncollision_timing(self):
        e,s,c,o=inputs(tracks=(track(),))
        window=arrival_window(30.,40.,6.,.3,1.,8.)
        self.assertTrue(conflict_windows(ZONE,o.crossing,window,8.)[0]['collision_possible'])
        crossing=replace(o.crossing,tracks=(replace(track(),y_m=0.,vy_mps=10.),))
        self.assertFalse(conflict_windows(ZONE,crossing,window,8.)[0]['collision_possible'])


class DrivingBridgeTests(unittest.TestCase):
    def bridge(self,p=None):
        from autonomy.route import Route
        b=ScenarioCoreBridge(Route([Point(0,0),Point(150,0)]),wheelbase_m=2.86,max_steer_rad=1.22,driving_constraint=p or policy())
        b.start();return b

    def test_existing_default_cannot_raise_speed(self):
        from autonomy.route import Route
        with self.assertRaises(ValueError):ScenarioCoreBridge(Route([Point(0,0),Point(150,0)]),
            wheelbase_m=2.86,max_steer_rad=1.22,requested_speed_mps=35/3.6)

    def test_synthetic_approach_yield_resume_passage_single_step(self):
        b=self.bridge();steps=[];original=b.follow.controller.step
        def count(*a,**kw):steps.append(a[0].stamp.frame);return original(*a,**kw)
        b.follow.controller.step=count
        values=[]
        for frame in range(20,46):
            actors=(track(),) if frame==21 else (track(20.),) if frame>21 else ()
            e,s,c,o=inputs(frame,0.,55. if frame==45 else 0.,actors)
            command,detail=b.observe(e,s,c,driving=o);values.append(command)
            self.assertTrue(detail['command_is_proposal']);self.assertFalse(detail['applied'])
        self.assertEqual(list(range(20,46)),steps)
        self.assertGreater(values[0].throttle,0.)
        self.assertEqual(values[1].brake,1.)
        self.assertGreater(values[-1].throttle,0.)
        self.assertEqual('POST_INTERSECTION',b.driving_constraint.state)

    def test_missing_actor_is_not_observed_exit(self):
        b=self.bridge()
        for frame in range(20,45):
            e,s,c,o=inputs(frame,tracks=(track(),) if frame==20 else ())
            command,_=b.observe(e,s,c,driving=o)
            self.assertEqual(1.,command.brake)
        self.assertIn('sensor-track',b.driving_constraint.must_exit)

    def test_unknown_space_never_releases(self):
        b=self.bridge();e,s,c,o=inputs(clear=False)
        command,_=b.observe(e,s,c,driving=o);self.assertEqual(1.,command.brake)
        self.assertIn('SPACE_OR_CONFLICT_COVERAGE_UNKNOWN',b.driving_constraint.details['reasons'])

    def test_observed_room_shorter_than_stopping_distance(self):
        b=self.bridge();e,s,c,o=inputs(speed=20/3.6,room=2.)
        command,_=b.observe(e,s,c,driving=o);self.assertEqual(1.,command.brake)
        self.assertIn('OBSERVED_PATH_TOO_SHORT',b.driving_constraint.details['reasons'])

    def test_rgb_red_veto_even_with_clear_space(self):
        b=self.bridge();e,s,c,o=inputs(green=False)
        command,_=b.observe(e,s,c,driving=o);self.assertEqual(1.,command.brake)

    def test_stale_then_fresh_stays_fault(self):
        b=self.bridge();e,s,c,o=inputs()
        o=replace(o,path=replace(o.path,origin=replace(o.path.origin,stamp=replace(o.path.origin.stamp,frame=19))))
        command,_=b.observe(e,s,c,driving=o);self.assertEqual(1.,command.brake)
        e,s,c,o=inputs(21);command,_=b.observe(e,s,c,driving=o)
        self.assertEqual(1.,command.brake);self.assertIsNotNone(b.driving_constraint.fault)

    def test_gt_or_surface_radial_velocity_rejected(self):
        for item in (replace(track(),stamp=Stamp(Source.GROUND_TRUTH,1.,20,True)),
                     replace(track(),velocity_kind='RADAR_RADIAL'),replace(track(),vx_mps=float('nan'))):
            b=self.bridge();e,s,c,o=inputs();o=replace(o,crossing=replace(o.crossing,tracks=(item,)))
            command,_=b.observe(e,s,c,driving=o);self.assertEqual(1.,command.brake)
            self.assertIsNotNone(b.driving_constraint.fault)

    def test_driving_evidence_cannot_enter_old_scope(self):
        from autonomy.route import Route
        b=ScenarioCoreBridge(Route([Point(0,0),Point(150,0)]),wheelbase_m=2.86,max_steer_rad=1.22);b.start()
        e,s,c,o=inputs();command,info=b.observe(e,s,c,driving=o)
        self.assertEqual('ABORTED',info['state']);self.assertEqual(1.,command.brake)

    def test_reported_progress_must_match_sensor_ego(self):
        b=self.bridge();e,s,c,o=inputs()
        o=replace(o,path=replace(o.path,sensor_progress_m=10.))
        command,info=b.observe(e,s,c,driving=o)
        self.assertEqual('ABORTED',info['state']);self.assertEqual(1.,command.brake)


class SurfaceTests(unittest.TestCase):
    def packet(self,frame,shift=0.,duplicate=False):
        from autonomy.scenario_conflict import SurfaceObject,FeatureEvidence,ConflictPacket
        s=Stamp(Source.SENSOR,frame*.05,frame,True)
        obj=SurfaceObject(str(frame),0,2,'car',.9,(10.,10.,30.,30.),(0,1,2),
            ((shift,0.,1.),(shift+.1,0.,1.),(shift,0.1,1.)),(1.,1.,1.),())
        e=FeatureEvidence('crossing','UNKNOWN','outside',s,(),(obj,obj) if duplicate else (obj,))
        return ConflictPacket('run','session',123,1,HASH,ZONE,(e,),HASH)

    def test_actual_units_surface_velocity_not_object_exit(self):
        p=SurfaceMotionProducer();p.observe(self.packet(20));r=p.observe(self.packet(21,.1))[0]
        self.assertAlmostEqual(2.,r['velocity_mps'][0]);self.assertFalse(r['clearance_authority'])
        self.assertFalse(r['exit_confirmed'])

    def test_ambiguous_boxes_have_no_velocity(self):
        p=SurfaceMotionProducer();p.observe(self.packet(20));r=p.observe(self.packet(21,.1,True))
        self.assertTrue(all(x['velocity_mps'] is None for x in r))

    def test_gap_resets_and_duplicate_rejected(self):
        p=SurfaceMotionProducer();p.observe(self.packet(20))
        self.assertIsNone(p.observe(self.packet(25,.1))[0]['velocity_mps'])
        with self.assertRaises(ValueError):p.observe(self.packet(25,.1))


class DepthPathTests(unittest.TestCase):
    def test_unobserved_long_path_stays_unknown(self):
        import numpy as np
        from autonomy.route import Route
        config=dict(depth_width=640,depth_height=480,depth_fov=120.,depth_xyz=[2.35,0.,3.2],depth_rotation=[-65.,0.,0.])
        cal={'readback_verified':True,'ego_corners':[[-2.44,-1.,0.],[2.44,1.,1.5]]}
        p=RouteDepthProducer(Route([Point(0,0),Point(100,0)]),HASH,config,cal)
        rays=p.depth.rays@p.depth.R.T
        d=np.where(rays[:,:,2]<-.01,(-.2-3.2)/np.minimum(rays[:,:,2],-.01),999.)
        packed=np.clip(np.rint(d*(16777215./1000)),0,16777215).astype(np.uint32)
        rgba=np.stack(((packed>>16)&255,(packed>>8)&255,packed&255,np.full_like(packed,255)),axis=-1).astype('uint8').tobytes()
        for frame in (20,21,22):
            e,s,c,o=inputs(frame)
            dframe=DepthFrame(o.path.origin,640,480,120.,rgba,(2.35,0.,3.2,-65.,0.,0.))
            proof,detail=p.observe(dframe,e,c,requested_distance_m=30.,pose_verified=True)
        self.assertTrue(proof.calibration_verified)
        self.assertGreater(proof.clear_distance_m,1.5)
        self.assertLess(proof.clear_distance_m,10.)
        self.assertNotEqual(30.,proof.clear_distance_m)

    def test_missing_pose_readback_cannot_certify(self):
        from autonomy.route import Route
        config=dict(depth_width=640,depth_height=480,depth_fov=120.,depth_xyz=[2.35,0.,3.2],depth_rotation=[-65.,0.,0.])
        p=RouteDepthProducer(Route([Point(0,0),Point(100,0)]),HASH,config,{'readback_verified':True})
        e,s,c,o=inputs();f=DepthFrame(o.path.origin,640,480,120.,bytes(640*480*4),())
        proof,_=p.observe(f,e,c,requested_distance_m=30.)
        self.assertFalse(proof.calibration_verified);self.assertEqual(0.,proof.clear_distance_m)


if __name__=='__main__':unittest.main()
