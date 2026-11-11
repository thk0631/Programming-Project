"""R85 c06 indexed decoding and candidate delivery checks, without CARLA."""
import copy, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np
from autonomy.adapters.restart_depth import decode, DepthCorridor
from autonomy.adapters.intersection_path_observations import _PackedDepth
from autonomy.scenario_driving import load, CONFIG, ROUTE

ROOT=Path(__file__).resolve().parents[1]

class IndexedDepthTests(unittest.TestCase):
    def setUp(self):
        self.c=dict(load(ROOT),depth_width=64,depth_height=48)
        self.geometry=DepthCorridor(self.c,{})
        p=np.random.default_rng(83).integers(0,256,(48,64,4),dtype=np.uint8)
        p[0,0,:3]=0;p[-1,-1,:3]=255
        self.payload=p.tobytes();self.old=decode(self.payload,64,48)
        self.new=_PackedDepth(self.payload,64,48,self.geometry)
    def test_sparse_and_grid_decode_exactly_match(self):
        for index in ((slice(None,None,4),slice(None,None,4)),(np.array([0,47,20]),np.array([0,63,10])),(20,10)):
            np.testing.assert_array_equal(self.new[index],self.old[index])
    def test_validity_keeps_zero_and_saturated_invalid(self):
        expected=np.isfinite(self.old)&(self.old>.01)&(self.old<999.)
        np.testing.assert_array_equal(self.new.valid[:,:],expected)
        self.assertFalse(self.new.valid[0,0]);self.assertFalse(self.new.valid[47,63])
    def test_ground_points_and_sparse_points_keep_same_transform(self):
        valid=(self.old>.01)&(self.old<999.)
        points=(self.geometry.rays*np.where(valid,self.old,0)[...,None])@self.geometry.R.T+self.geometry.t
        for index in ((slice(None,None,4),slice(None,None,4)),(np.array([0,47,20]),np.array([0,63,10]))):
            np.testing.assert_array_equal(self.new.points[index],points[index])
    def test_malformed_payload_rejected(self):
        for p in (self.payload[:-1],self.payload+b'0',bytearray(self.payload)):
            with self.assertRaisesRegex(ValueError,'DEPTH_BYTES'):_PackedDepth(p,64,48,self.geometry)
    def test_four_neighbour_sample_unchanged(self):
        points=np.array([[3.,-.5,.1],[4.,.5,1.],[10.,0.,2.1]])
        for a,b in zip(self.geometry.sample(self.old,points),self.geometry.sample(self.new,points)):
            np.testing.assert_array_equal(a,b)

class CandidateTests(unittest.TestCase):
    def test_current_candidate_loads_and_optics_agree(self):
        c=load(ROOT);d=DepthCorridor(c,{})
        self.assertEqual((1920,1440,120.),(c['depth_width'],c['depth_height'],c['depth_fov']))
        self.assertEqual([-56.5,0.,0.],c['depth_rotation'])
        self.assertEqual([2.35,0.,3.2],c['depth_xyz'])
        self.assertAlmostEqual(d.f,1920/(2*np.tan(np.deg2rad(60))))
        self.assertAlmostEqual(2*np.rad2deg(np.arctan(1440/(2*d.f))),104.82182106205009)
    def test_invalid_candidate_rejected_before_spawn(self):
        good=load(ROOT)
        for key,value in (('depth_width','1920'),('depth_height',True),('depth_fov',90.),('depth_rotation',[-65.,0.,0.]),('depth_xyz',[2.35,0.,3.4]),('depth_path_lookahead_m',None),('depth_path_lookahead_m',float('nan'))):
            with self.subTest(key=key,value=value), tempfile.TemporaryDirectory() as t:
                root=Path(t);(root/CONFIG).parent.mkdir(parents=True)
                c=copy.deepcopy(good);c[key]=value;(root/CONFIG).write_text(json.dumps(c),encoding='utf8')
                # No route, sensor, WSL or CARLA access can precede rejection.
                with self.assertRaisesRegex(ValueError,'DRIVING_DEPTH_CONFIG_CONTRACT'):load(root)
    def test_missing_candidate_field_is_rejected(self):
        c=load(ROOT);del c['depth_path_lookahead_m']
        with patch('autonomy.scenario_driving.json.loads',return_value=c):
            with self.assertRaisesRegex(ValueError,'DRIVING_DEPTH_CONFIG_CONTRACT'):load(ROOT)

class ProductionSensorTests(unittest.TestCase):
    def test_production_blueprint_and_pose_consumer(self):
        # CARLA value classes only, no Client/RPC/server or actual sensor.
        import carla
        from types import SimpleNamespace as NS
        from autonomy.adapters.scenario_sensors import BorrowedSensorLease
        from autonomy.adapters.restart_depth import DepthFrame
        from autonomy.m3_raw import FrontSensorConfig, SensorMount, RgbSpec, RadarSpec
        from autonomy.sensor_contract import MeasurementOrigin, SimulationClock
        from autonomy.types import Stamp, Source
        from dataclasses import replace
        c=load(ROOT)
        with tempfile.TemporaryDirectory() as t:
            lease=BorrowedSensorLease.__new__(BorrowedSensorLease)
            lease.driving=True;lease.api=carla;lease.folder=Path(t);lease.owned=[]
            lease.callbacks={};lease.sensor_manifest=[]
            lease.front=NS(association=NS(record_capacity=0))
            attrs={};transforms=[]
            ego=NS(id=12,get_transform=lambda:carla.Transform(),bounding_box=carla.BoundingBox(carla.Location(),carla.Vector3D(2.44,1.,.8)))
            sensor=NS(id=13,parent=ego,type_id='sensor.camera.depth',attributes=attrs,listen=lambda cb:None)
            def spawn(bp,transform,attach_to):
                self.assertIs(attach_to,ego);transforms.append(transform);return sensor
            light=NS(id=91,get_stop_waypoints=lambda:[NS(road_id=c['ego_signal_lane'][0],lane_id=c['ego_signal_lane'][1])],
                     get_light_boxes=lambda:[carla.BoundingBox(carla.Location(48.3,203.5,2.7),carla.Vector3D(.14,.23,.61))])
            lease.ego=ego;lease.world=NS(id=5,spawn_actor=spawn,get_traffic_light_from_opendrive_id=lambda _:light,
                get_blueprint_library=lambda:NS(find=lambda _:NS(set_attribute=lambda k,v:attrs.update({k:v}))))
            configs=(FrontSensorConfig('r','rgb','sensor.camera.rgb','12',SensorMount((1.5,0.,2.),(0.,0.,0.)),0.,RgbSpec(1280,720,90.)),
                FrontSensorConfig('a','radar','sensor.other.radar','12',SensorMount((2.54,0.,.8),(0.,0.,0.)),0.,RadarSpec(30.,10.,60.,1500)))
            lease._setup_depth(ROOT,'OFFLINE_C06',configs)
            self.assertEqual(('1920','1440','120.0'),(attrs['image_size_x'],attrs['image_size_y'],attrs['fov']))
            self.assertEqual(-56.5,transforms[0].rotation.pitch)
            self.assertEqual([sensor],lease.owned)
            clock=SimulationClock(frame=20,timestamp_s=1.)
            origin=MeasurementOrigin('13',Stamp(Source.SENSOR,1.,20,True))
            packet=DepthFrame(origin,1920,1440,120.,b'',tuple(c['depth_xyz']+c['depth_rotation']))
            snap=NS(frame=20,timestamp=NS(elapsed_seconds=1.),find=lambda i:ego if i==12 else NS(get_transform=lambda:transforms[0]))
            lease.world.get_snapshot=lambda:snap
            lease._verify_depth_pose(packet,clock)
            self.assertTrue(lease.depth_producer.calibration['readback_verified'])
            self.assertFalse(lease.depth_producer.calibrated)
            for bad in (replace(packet,width=640),replace(packet,fov=110.)):
                with self.assertRaisesRegex(RuntimeError,'DEPTH_INTRINSIC_FRAME_READBACK'):lease._verify_depth_pose(bad,clock)
            with self.assertRaisesRegex(RuntimeError,'DEPTH_EXTRINSIC_READBACK'):
                lease._verify_depth_pose(replace(packet,transform=(2.35,0.,3.2,-65.,0.,0.)),clock)
            snap.frame=19
            with self.assertRaisesRegex(RuntimeError,'DEPTH_POSE_FRAME_WORLD_BINDING'):lease._verify_depth_pose(packet,clock)

if __name__=='__main__':unittest.main()
