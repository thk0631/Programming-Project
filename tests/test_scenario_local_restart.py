"""Focused v5 production-path tests; synthetic inputs are NOT actual evidence."""
from pathlib import Path
from dataclasses import replace
from types import SimpleNamespace as NS
from unittest.mock import patch
import unittest,math,json,tempfile
import numpy as np
from autonomy.scenario_local_restart import *
from autonomy.adapters.restart_depth import DepthCorridor,DepthFrame,decode as decode_depth,rotation
from autonomy.ros2_contract import *
from autonomy.adapters.scenario_bridge import load_stationary_lead_bridge
from autonomy.adapters.scenario_backend import ScenarioCoreEndpoint
from autonomy.scenario_conflict import load_profile_config
from autonomy.types import Signal
from test_scenario_approach import sample
ROOT=Path(__file__).resolve().parents[1]

def permission(q,green=True,clear=True,calibrated=True):
    o=q.conflicts.evidence[0].origins
    current=Stamp(Source.SENSOR,q.clock.timestamp_s,q.clock.frame,True)
    return LocalPermission(replace(current,source=Source.DERIVED),MeasurementOrigin('test-depth',current),
        MeasurementOrigin(o[0].sensor_id,current),MeasurementOrigin(o[1].sensor_id,current),'1'*64,'2'*64,'3'*64,
        'ego-front-x2.45:4.45-y-1.5:1.5',('1' if clear else '0')*600,('1' if clear else '0')*600,
        calibrated,'GREEN' if green else 'RED','opendrive:466/road:8/lane:-1',.001,0,q.clock.timestamp_s+.1)

def request5(frame=20,**kw):
    q=sample(frame,**kw)
    return ScenarioLocalRestartRequest(q.binding,q.request_id,q.clock,q.estimate,q.selection,q.conflicts,permission(q))

def pack(d):
    v=np.clip(np.round(d/1000*16777215),0,16777215).astype(np.uint32)
    return np.stack(((v>>16)&255,(v>>8)&255,v&255,np.full_like(v,255)),axis=-1).astype(np.uint8).tobytes()

class DepthTests(unittest.TestCase):
    def setUp(self):self.p=DepthCorridor(load(ROOT),{'readback_verified':True})
    def flat(self):
        # Known horizontal plane: axial distance depends on row, not unit ray.
        rays=self.p.rays@self.p.R.T
        return (-.215377569-self.p.t[2])/rays[:,:,2]
    def obs(self,d,frame=20):
        q=request5(frame);e=replace(q.estimate,ego=replace(q.estimate.ego,position=replace(q.estimate.ego.position,z_m=.215377569)))
        p=q.local
        image=DepthFrame(p.depth_origin,640,480,self.p.c['depth_fov'],pack(d),(0.,)*6)
        rgb=NS(sensor_id=p.rgb_origin.sensor_id,stamp=p.rgb_origin.stamp,payload=b'synthetic')
        radar=NS(sensor_id=p.radar_origin.sensor_id,stamp=p.radar_origin.stamp)
        signal=NS(observation=NS(state=Signal.GREEN,stamp=rgb.stamp))
        return self.p.observe(image,rgb,radar,e,q.clock,signal)
    def test_packed_bytes_units_edges_and_rotation(self):
        a=np.array([[1.,2.,256.,999.]])
        np.testing.assert_allclose(decode_depth(pack(a),4,1),a,atol=.00006)
        self.assertAlmostEqual(1.,np.linalg.det(rotation(-65,21,5)),places=12)
        d=self.flat();p,detail=self.obs(d)
        self.assertEqual(600,detail['floor_cells']);self.assertEqual(600,detail['volume_cells'])
        self.assertFalse(p.calibration_verified)
        self.obs(d,21);p,detail=self.obs(d,22)
        self.assertTrue(local_clear(p));self.assertEqual('GREEN',p.signal_color)
    def test_obstacle_occlusion_invalid_maxrange_never_clear(self):
        d=self.flat()
        for f in (20,21,22):self.obs(d,f)
        cam,u,v,ok=self.p.project(np.array([[3.25,0.,.4]]))
        for frame,value in enumerate((0.,1000.,float(cam[0,0])),23):
            modified=d.copy();x,y=int(u[0]),int(v[0]);modified[y-12:y+13,x-12:x+13]=value
            p,_=self.obs(modified,frame);self.assertFalse(local_clear(p))
            self.assertTrue(p.calibration_verified) # Occupancy is not a broken calibration.
    def test_mismatched_frame_and_calibration_never_fabricated(self):
        self.p.calibration['readback_verified']=False
        for f in (20,21):p,_=self.obs(self.flat(),f)
        self.assertFalse(p.calibration_verified)
        with self.assertRaisesRegex(RuntimeError,'DEPTH_CALIBRATION_REJECTED'):self.obs(self.flat(),22)
        q=request5();bad=replace(q.local,depth_origin=replace(q.local.depth_origin,stamp=replace(q.local.depth_origin.stamp,frame=19)))
        with self.assertRaises(ValueError):validate_local(bad,q.clock)

class LocalCoreTests(unittest.TestCase):
    def endpoint(self,q):
        core=load_stationary_lead_bridge(ROOT,profile=PROFILE,requested_speed_mps=.6,conflict_config=load_profile_config(ROOT,PROFILE))
        e=ScenarioCoreEndpoint(q.binding,core);e.start();return e
    def test_codec_endpoint_real_controller_one_step_release_once_stop(self):
        e=self.endpoint(request5());last=None;states=[];release=None
        for frame in range(20,100):
            progress=4.5 if release is None else 4.5+min(.55,(frame-release)*.02)
            q=request5(frame,risk=frame==21,previous=last,progress=progress,speed=.5 if frame==21 else 0.)
            wire=encode_scenario_request(q);self.assertEqual(q,decode_scenario_request(wire,q.binding))
            with patch.object(e.core.follow.controller,'step',wraps=e.core.follow.controller.step) as step:
                reply=decode_scenario_reply(e.handle(wire),q);self.assertEqual(1,step.call_count)
            self.assertTrue(reply.valid);state=reply.detail['conflict_constraint']['restart']['state'];states.append(state)
            if state=='RESTART_LIMITED' and release is None:release=frame
            if state in ('YIELD_HOLD','WAIT_LOCAL_CLEAR_AND_GREEN','FINAL_HOLD'):self.assertEqual((0.,1.),(reply.command.throttle,reply.command.brake))
            last=q.conflicts
        self.assertIn('APPROACH',states);self.assertIn('YIELD_HOLD',states);self.assertIn('RESTART_LIMITED',states)
        self.assertEqual('FINAL_HOLD',states[-1]);self.assertEqual(1,e.core.conflict_constraint.release_count)
        self.assertTrue(all(v==1 for v in e.step_counts.values()))
    def test_red_unknown_missing_cells_current_risk_block_release(self):
        for color,clear in [('RED',True),('UNKNOWN',True),('GREEN',False)]:
            e=self.endpoint(request5());last=None
            for frame in range(20,48):
                q=request5(frame,risk=frame==21,previous=last)
                q=replace(q,local=replace(permission(q,clear=clear),signal_color=color))
                reply=decode_scenario_reply(e.handle(encode_scenario_request(q)),q);last=q.conflicts
            self.assertNotEqual('RESTART_LIMITED',e.core.conflict_constraint.state)
            self.assertEqual(1.,reply.command.brake)
    def test_fault_boundary_and_malformed_proof_do_not_resume(self):
        e=self.endpoint(request5());q=request5(progress=12.)
        a=decode_scenario_reply(e.handle(encode_scenario_request(q)),q)
        self.assertEqual('FINAL_HOLD',a.detail['conflict_constraint']['restart']['state'])
        q=request5(21,previous=q.conflicts);a=decode_scenario_reply(e.handle(encode_scenario_request(q)),q)
        self.assertEqual(0.,a.command.throttle)
        e._abort('TEST_HARD_FAULT')
        with self.assertRaises(Exception):e.handle(encode_scenario_request(request5(22)))
        with self.assertRaises(ValueError):encode_scenario_request(replace(q,local=replace(q.local,floor_cells='1')))
    def test_production_xosc_writer_retains_original_and_adds_park(self):
        from autonomy.adapters.scenario_runtime import prepare_xosc
        from autonomy.adapters.scenario_live3_authority import scope_for
        import xml.etree.ElementTree as ET
        with tempfile.TemporaryDirectory() as t:
            p=prepare_xosc(ROOT,t,'OFFLINE-NOT-A-RUN',follow_window=True,intersection=True,approach_yield=True,local_restart=True)
            tree=ET.parse(p)
            self.assertEqual(1,len(tree.findall('.//Event[@name="R84ParkAfterRearExit"]')))
            self.assertEqual('0',tree.find('.//Event[@name="R84ParkAfterRearExit"]//AbsoluteTargetSpeed').get('value'))
        self.assertEqual(1600,scope_for(PROFILE)['normal_cycles'])
        self.assertEqual(600,scope_for('intersection_ego_approach_yield_v1')['normal_cycles'])

class MeasuredGroundTests(DepthTests):
    def plane(self,a=.0004,b=0.,c=.008):
        r=self.p.rays@self.p.R.T;t=self.p.t
        return (a*t[0]+b*t[1]+c-t[2])/(r[:,:,2]-a*r[:,:,0]-b*r[:,:,1])

    def test_measured_height_and_tilt_not_world_zero(self):
        for frame in (20,21,22):p,d=self.obs(self.plane(.02,.01),frame)
        self.assertTrue(p.calibration_verified)
        np.testing.assert_allclose(d['model']['coefficients_ego_z_ax_by_c'],[.02,.01,.008],atol=.0001)
        self.assertEqual('CALIBRATED',d['calibration_state'])

    def test_complete_missing_depth_rejects_and_latches_after_three_new_frames(self):
        for frame in (20,21):p,d=self.obs(np.zeros((480,640)),frame)
        self.assertFalse(p.calibration_verified);self.assertEqual('SPACE_UNKNOWN',d['space_status'])
        with self.assertRaisesRegex(RuntimeError,'DEPTH_CALIBRATION_REJECTED'):self.obs(np.zeros((480,640)),22)
        self.assertEqual('CALIBRATION_REJECTED',self.p.last_detail['calibration_state'])
        with self.assertRaisesRegex(RuntimeError,'LATCHED'):self.obs(self.plane(),23)

    def test_high_flat_surface_cannot_replace_ground(self):
        for frame in (20,21):p,_=self.obs(self.plane(c=.3),frame)
        self.assertFalse(p.calibration_verified)
        with self.assertRaisesRegex(RuntimeError,'DEPTH_CALIBRATION_REJECTED'):self.obs(self.plane(c=.3),22)

    def test_unstable_models_have_bounded_acquisition(self):
        for frame in range(20,39):p,_=self.obs(self.plane(c=.008 if frame%2 else -.04),frame)
        self.assertFalse(p.calibration_verified)
        with self.assertRaisesRegex(RuntimeError,'BUDGET_EXHAUSTED'):self.obs(self.plane(),39)

    def test_required_volume_corners_and_footprint_are_visible_in_candidate(self):
        pts=np.array([[x,y,.008+z] for x in (2.45,4.45) for y in (-1.5,1.5) for z in (0,2.2)])
        self.assertTrue(self.p.project(pts)[3].all())
        old=DepthCorridor(dict(self.p.c,depth_fov=110.),{})
        self.assertFalse(old.project(pts)[3].all())

    def test_risk_before_calibration_cannot_skip_acquire_or_release(self):
        e=LocalCoreTests().endpoint(request5());last=None
        for frame in range(20,25):
            q=request5(frame,risk=frame==21,previous=last)
            q=replace(q,local=replace(q.local,calibration_verified=False))
            reply=decode_scenario_reply(e.handle(encode_scenario_request(q)),q);last=q.conflicts
            self.assertEqual('ACQUIRE',reply.detail['conflict_constraint']['restart']['state'])
            self.assertEqual((0.,1.),(reply.command.throttle,reply.command.brake))
        self.assertEqual(0,e.core.conflict_constraint.release_count)

    def test_production_sensor_read_rejected_calibration_calls_existing_abort(self):
        from autonomy.adapters.scenario_sensors import BorrowedSensorLease
        from autonomy.m3_raw import FrontRadarPacket
        import queue,io
        lease=BorrowedSensorLease.__new__(BorrowedSensorLease)
        with tempfile.TemporaryDirectory() as t:
            lease.folder=Path(t);(lease.folder/'rgb').mkdir();(lease.folder/'depth').mkdir()
            lease.closed=False;lease.owned=[];lease.depth_enabled=True;lease.depth_producer=self.p;lease.driving=False
            lease.start_clock=NS(frame=19);lease.front_queue=queue.Queue();lease.callback_error=None
            lease.tap=NS(collect=lambda *a,**kw:(None,None,{'collector_violation':False}))
            lease.provider=NS(update=lambda *a:NS(status='READY',ego=NS(speed_mps=0.)))
            lease.callbacks={};lease.stream=io.StringIO();lease._verify_depth_pose=lambda *a:None
            from autonomy.sensor_binding import SensorLeaseIdentity,RuntimeSensorBinding,BoundSensorPacket
            from autonomy.m3_raw import FrontSensorConfig,SensorMount,RgbSpec,RadarSpec
            lease.session_id='offline-depth-read';lease.world=NS(id=1)
            lease.ego=NS(id=12,is_alive=True,get_world=lambda:lease.world)
            lease.sensor_identity=SensorLeaseIdentity(lease.session_id,1,12);lease._bound_sensors=[]
            camera=FrontSensorConfig('offline-rgb','rgb','sensor.camera.rgb','12',SensorMount((1.5,0.,2.),(0.,0.,0.)),0.,RgbSpec(1280,720,90.))
            radar=FrontSensorConfig('offline','radar','sensor.other.radar','12',camera.mounting,0.,RadarSpec(30.,10.,60.,1500))
            lease.sensor_bindings={kind:RuntimeSensorBinding(lease.sensor_identity,kind,sid,cfg.sensor_type,cfg)
                for kind,sid,cfg in [('rgb',10,camera),('radar',11,radar)]}
            faults=[];fault=NS(is_set=lambda:bool(faults))
            wait=NS(check=lambda:None,get=lambda q,*a:q.get_nowait(),phase=NS(failure_owner=object(),guard=NS(abort=faults.append,fault=fault)))
            for i in (20,21,22):
                q=request5(i);st=q.local.depth_origin.stamp
                lease.front=NS(update=lambda *a,**k:(None,{}),restart_observation={'signal':NS(observation=NS(state=Signal.GREEN,stamp=st))})
                lease.front_queue.put(('rgb',BoundSensorPacket(lease.sensor_bindings['rgb'],NS(sensor_id='rgb',config_reference='offline-rgb',stamp=st,payload=b'RGB'))))
                lease.front_queue.put(('radar',BoundSensorPacket(lease.sensor_bindings['radar'],FrontRadarPacket('radar','offline',st,0.,()))))
                lease.front_queue.put(('depth',DepthFrame(q.local.depth_origin,640,480,self.p.c['depth_fov'],pack(np.zeros((480,640))),(0.,)*6)))
                if i<22:lease.read(q.clock,phase_wait=wait)
                else:
                    with self.assertRaisesRegex(RuntimeError,'DEPTH_CALIBRATION_REJECTED'):lease.read(q.clock,phase_wait=wait)
            self.assertEqual(1,len(faults));self.assertEqual('CALIBRATION_REJECTED',lease.deferred_failure_row['depth']['calibration_state'])
            self.assertTrue((lease.folder/'depth/000000022.bgra').exists())

class RuntimeTests(unittest.TestCase):
    def test_natural_green_wait_80s_and_npc_40s_are_distinct(self):
        from autonomy.adapters.scenario_restart_scene import RestartTermination
        from autonomy.sensor_contract import SimulationClock
        motion={'status':'PASS','complete_traversal':True}
        phase=NS(events=[])
        t=RestartTermination(lambda:None,lambda r:None,phase,motion_evaluation=lambda:motion,
            boundary=lambda:NS(approach_rows=[],approach_confirmed_frames=set()))
        t.activate(SimulationClock(10.,200))
        self.assertIsNone(t.decision(SimulationClock(50.,1000)))
        self.assertEqual('LOCAL_RESTART_CONTROL_WINDOW_EXPIRED',t.decision(SimulationClock(90.,1800)))
        motion['complete_traversal']=False
        self.assertEqual('NPC_MOTION_WINDOW_EXPIRED',t.decision(SimulationClock(50.,1000)))
        phase.events=[dict(event='CYCLE_COMPLETE',epoch=i) for i in range(1600)]
        motion['complete_traversal']=True
        self.assertEqual('LOCAL_RESTART_REQUEST_LIMIT',t.decision(SimulationClock(50.,1000)))

    def test_depth_lease_readback_ownership_close_and_late_callback(self):
        import carla
        from autonomy.adapters.scenario_sensors import BorrowedSensorLease
        from autonomy.adapters.scenario_lifecycle import LifecycleJournal
        from autonomy.m3_raw import FrontSensorConfig,SensorMount,RgbSpec,RadarSpec
        from autonomy.adapters.scenario_runtime import prepare_xosc
        with tempfile.TemporaryDirectory() as t:
            lease=BorrowedSensorLease.__new__(BorrowedSensorLease)
            lease.api=carla;lease.folder=Path(t);lease.owned=[];lease.errors=[];lease.closed=False
            lease.tap=lease.stream=lease.backend=None;lease.callbacks={};lease.lifecycle=LifecycleJournal(t)
            lease.front=NS(association=NS(record_capacity=256));events=[];attrs={};ego=NS(id=12,get_transform=lambda:carla.Transform(),
                bounding_box=carla.BoundingBox(carla.Location(),carla.Vector3D(2.44,1.,.8)))
            sensor=NS(id=13,parent=ego,type_id='sensor.camera.depth',attributes=attrs,is_alive=True,
                listen=lambda cb:events.append('listen'),stop=lambda:events.append('stop'),destroy=lambda:(events.append('destroy') or True))
            sensor_snapshot={}
            def spawn(bp,transform,attach_to):
                sensor_snapshot['actor']=NS(get_transform=lambda:transform)
                sensor.get_transform=lambda:carla.Transform() # Spawn-time cache predates new actor.
                return sensor
            light=NS(id=91,get_stop_waypoints=lambda:[NS(road_id=8,lane_id=-1)],
                get_light_boxes=lambda:[carla.BoundingBox(carla.Location(48.3,203.5,2.7),carla.Vector3D(.14,.23,.61))])
            lease.ego=ego;lease.world=NS(id=5,spawn_actor=spawn,get_traffic_light_from_opendrive_id=lambda _:light,
                get_blueprint_library=lambda:NS(find=lambda _:NS(set_attribute=lambda k,v:attrs.update({k:v}))))
            configs=(FrontSensorConfig('r','rgb','sensor.camera.rgb','12',SensorMount((1.5,0.,2.),(0.,0.,0.)),0.,RgbSpec(1280,720,90.)),
                     FrontSensorConfig('a','radar','sensor.other.radar','12',SensorMount((2.54,0.,.8),(0.,0.,0.)),0.,RadarSpec(30.,10.,60.,1500)))
            lease.sensor_manifest=[];lease._setup_depth(ROOT,'OFFLINE',configs)
            self.assertTrue(lease.depth_enabled);self.assertEqual([sensor],lease.owned)
            self.assertEqual(1664,lease.front.association.record_capacity)
            self.assertEqual(str(load(ROOT)['depth_fov']),attrs['fov'])
            self.assertFalse(lease.depth_producer.calibrated)
            self.assertFalse(lease.depth_producer.calibration['readback_verified'])
            # First SR frame supplies both actor snapshots and image extrinsics.
            q=request5();pose=(2.35,0.,3.2,-65.,0.,0.)
            packet=DepthFrame(MeasurementOrigin('13',q.local.depth_origin.stamp),int(attrs['image_size_x']),
                int(attrs['image_size_y']),float(attrs['fov']),b'',pose)
            snap=NS(frame=q.clock.frame,timestamp=NS(elapsed_seconds=q.clock.timestamp_s),
                find=lambda actor_id:ego if actor_id==12 else sensor_snapshot['actor'] if actor_id==13 else None)
            lease.world.get_snapshot=lambda:snap
            lease._verify_depth_pose(packet,q.clock)
            self.assertTrue(lease.depth_producer.calibration['readback_verified'])
            self.assertFalse(lease.depth_producer.calibrated) # Still needs three floor observations.
            proof=json.loads((Path(t)/'depth-pose-readbacks.jsonl').read_text().splitlines()[-1])
            self.assertEqual(12,proof['ego_id']);self.assertEqual(13,proof['depth_id'])
            self.assertEqual(.01,proof['tolerance']['translation_m'])
            self.assertEqual(4,len(proof['ego_matrix']));self.assertLess(proof['rotation_angle_error_deg'],.1)
            with self.assertRaisesRegex(RuntimeError,'DEPTH_INTRINSIC_FRAME_READBACK'):
                lease._verify_depth_pose(replace(packet,fov=110.),q.clock)
            lease.world.id=99
            with self.assertRaisesRegex(RuntimeError,'DEPTH_POSE_FRAME_WORLD_BINDING'):
                lease._verify_depth_pose(packet,q.clock)
            lease.world.id=5
            with self.assertRaisesRegex(RuntimeError,'DEPTH_POSE_FRAME_WORLD_BINDING'):
                lease._verify_depth_pose(replace(packet,origin=replace(packet.origin,sensor_id='other')),q.clock)
            with self.assertRaisesRegex(RuntimeError,'DEPTH_EXTRINSIC_READBACK'):
                lease._verify_depth_pose(replace(packet,transform=(0.,)*6),q.clock)
            snap.frame-=1
            with self.assertRaisesRegex(RuntimeError,'DEPTH_POSE_FRAME_WORLD_BINDING'):
                lease._verify_depth_pose(packet,q.clock)
            snap.frame+=1;snap.find=lambda _:None
            with self.assertRaisesRegex(RuntimeError,'DEPTH_POSE_ACTOR_ABSENT'):
                lease._verify_depth_pose(packet,q.clock)
            lease.close();lease.close();lease._depth_callback(13,None)
            self.assertEqual(['listen','stop','destroy'],events);self.assertEqual([],lease.errors)

    def test_real_session_codec_core_actuator_readback_ack_and_cleanup(self):
        import test_scenario_live3_execution as live
        from autonomy.adapters.scenario_session import ScenarioSession
        from autonomy.adapters.scenario_actuation import ScenarioActuation
        from autonomy.adapters.scenario_live3_runtime import ActualLive3Runtime
        from autonomy.adapters.scenario_live3_authority import scope_for
        from autonomy.adapters import scenario_restart_scene as scene
        old_a=live.approval;old_s=ScenarioSession.__init__;old_b=ActualLive3Runtime.bind;old_check=scene.check_proposal
        def approval():
            a=old_a();a.update(scope_for(PROFILE),requested_speed_kmh=2.16);return a
        def bind(self,*a,**kw):kw['requested_speed_mps']=.6;return old_b(self,*a,**kw)
        def initialize(self,session_id,world,current,root,output,factory,**kw):
            def sensors(*args):
                lease=factory(*args);original=lease.read;previous=[None]
                def read(clock,**opts):
                    e,s,d=original(clock,**opts)
                    if e.status=='READY':
                        q=request5(clock.frame,risk=clock.frame==202,speed=.5 if clock.frame==202 else 0.,
                            progress=4.5+min(.55,max(0,clock.frame-225)*.02),previous=previous[0],binding=kw['phase_contract'].binding)
                        lease.front=NS(conflict_packet=q.conflicts);lease.local_permission=q.local;previous[0]=q.conflicts
                        return q.estimate,None,d
                    return e,s,d
                lease.read=read;return lease
            kw.update(moving_start=lambda c:True,requested_speed_mps=.6)
            return old_s(self,session_id,world,current,root,output,sensors,**kw)
        def physical(*a):
            a[-1]['crossing_motion']={'ego_no_go_remaining_m':12.,'ego_signal':{'state':'Green'}}
            return old_check(*a)
        fixture=live.LivePathTests()
        with patch.object(live,'approval',approval),patch.object(ScenarioSession,'__init__',initialize),patch.object(ActualLive3Runtime,'bind',bind),patch.object(ScenarioActuation,'_check_initial_gap',lambda *a:None),patch.object(ScenarioActuation,'_supervise',lambda *a,**k:[]),patch.object(ScenarioActuation,'crossing_motion_summary',return_value={'status':'NOT_PASSED'}),patch.object(scene,'check_proposal',physical):
            fixture.setUp();r=fixture.r
            try:
                for i in range(70):
                    r.loop.step()
                    self.assertFalse(r.child.guard.fault.is_set(),(r.child.guard.reason,r.loop.termination.request,r.core.service.endpoint.core.reason))
                    r.world.tick();r.boundary.confirm_previous(r.now())
                self.assertEqual((70,70,210),(r.boundary.normal_requests,r.boundary.normal_confirmations,len(r.phase.link.records)))
                self.assertEqual(r.core.service.endpoint.step_counts,r.peer.tracker.consumed)
                self.assertEqual(1,r.core.service.endpoint.core.conflict_constraint.release_count)
                self.assertEqual('FINAL_HOLD',r.core.service.endpoint.core.conflict_constraint.state)
            finally:fixture.tearDown()

if __name__=='__main__':unittest.main()
