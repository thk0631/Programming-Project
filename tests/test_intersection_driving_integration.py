"""R85 narrow production-path checks with explicitly synthetic external inputs."""
import json,math,tempfile,unittest
from pathlib import Path
from dataclasses import replace,asdict
from types import SimpleNamespace as NS
from unittest.mock import patch
from autonomy.scenario_driving import PROFILE,load,policy
from autonomy.crossing_yield import ConflictZone
from autonomy.intersection_driving import RouteBodyBound,conflict_windows,validate_observation
from autonomy.adapters.intersection_object_tracks import BoundedObjectProducer,BodyPrior,route_contract
from autonomy.types import Stamp,Source,Point
import test_intersection_driving as f
ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=[]

class BodyTests(unittest.TestCase):
    def setUp(self):
        self.route=[dict(x=x,y=0.,lane_width_m=4.) for x in range(0,61)]
        self.zone=ConflictZone('test','project_world_xy_m',20.,25.,-2.,2.)
        self.p=BoundedObjectProducer(self.zone,BodyPrior(5.6,10/3.6,.25,'a'*64),self.route)
    def packet(self,frame,x,*,duplicate=False,empty=False):
        s=Stamp(Source.SENSOR,frame*.05,frame,True)
        o=NS(measurement_id=str(frame),bbox_xyxy_px=(400.,250.,500.,400.),world_surface_points_m=tuple((x+d,0.,.5) for d in (-.1,0.,.1)))
        objects=[] if empty else [o]
        if duplicate:objects.append(NS(measurement_id='duplicate',bbox_xyxy_px=o.bbox_xyxy_px,world_surface_points_m=()))
        return NS(run_id='run',session_id='session',world_id=1,ego_id=2,config_sha256='b'*64,
            evidence=(NS(feature='crossing',stamp=s,objects=objects,origins=(NS(sensor_id='rgb'),NS(sensor_id='radar'))),))
    def test_duplicate_boxes_do_not_drop_positive_support(self):
        for frame in (20,22,24):o=self.p.observe(self.packet(frame,15.+(frame-20)*.05,duplicate=True))
        self.assertEqual(1,len(o.tracks));self.assertFalse(o.coverage_complete)
        self.assertEqual('SURFACE_WITH_FORWARD_ROUTE_BOUND',o.tracks[0].velocity_kind)
    def test_complete_body_exit_not_surface_exit(self):
        for frame in (20,22,24):o=self.p.observe(self.packet(frame,26.))
        b=self.p.bounds[0];self.assertLess(b.rear_min_m,b.conflict_exit_m)
        self.assertTrue(conflict_windows(self.zone,o,(0.,8.),8.,self.p.bounds)[0]['collision_possible'])
        for frame in range(26,100,2):o=self.p.observe(self.packet(frame,26.+(frame-24)*.125))
        self.assertGreater(self.p.bounds[0].rear_min_m,25.)
        self.assertIsNone(conflict_windows(self.zone,o,(0.,8.),8.,self.p.bounds)[0]['npc_window_s'])
    def test_missing_does_not_prove_exit_or_reuse_identity(self):
        for frame in (20,22,24):self.p.observe(self.packet(frame,22.))
        old=self.p.bounds[0].track_id
        self.assertFalse(self.p.observe(self.packet(26,22.,empty=True)).tracks)
        self.assertEqual((),self.p.bounds)
        for frame in (28,30,32):self.p.observe(self.packet(frame,30.))
        self.assertNotEqual(old,self.p.bounds[0].track_id)
    def test_binding_and_replay_rejected(self):
        q=self.packet(20,20.);self.p.observe(q)
        with self.assertRaisesRegex(ValueError,'BODY_ORDER'):self.p.observe(q)
        q=self.packet(22,20.);q.session_id='other'
        with self.assertRaisesRegex(ValueError,'BODY_BINDING'):self.p.observe(q)
    def test_background_and_clipping_not_vehicle_clearance(self):
        q=self.packet(20,20.);q.evidence[0].objects[0].world_surface_points_m=((20.,30.,0.),)*3
        self.assertFalse(self.p.observe(q).tracks)
        q=self.packet(22,20.);q.evidence[0].objects[0].bbox_xyxy_px=(0.,20.,100.,50.)
        self.assertFalse(self.p.observe(q).tracks)
    def test_distinct_ambiguous_vehicle_not_merged(self):
        q=self.packet(20,20.);q.evidence[0].objects.append(NS(measurement_id='other',bbox_xyxy_px=(700.,250.,800.,400.),world_surface_points_m=()))
        o=self.p.observe(q);self.assertTrue(o.occluded);self.assertFalse(o.tracks)


def driving_input(frame,binding=None):
    c=load(ROOT);p=policy(ROOT);e,s,clock,o=f.inputs(frame)
    route=__import__('autonomy.adapters.scenario_bridge',fromlist=['load_stationary_lead_bridge']).load_stationary_lead_bridge(ROOT,profile=PROFILE,requested_speed_mps=20/3.6).follow.route
    progress=35.;a=route.points[0];b=route.points[1];yaw=math.atan2(b.y_m-a.y_m,b.x_m-a.x_m)
    e=replace(e,ego=replace(e.ego,position=route.at(progress),yaw_rad=yaw,speed_mps=0.))
    stamp=o.crossing.stamp;bounds=();tracks=()
    if frame>=203:
        h,v,start,end=p.npc_route_contract;rear=end+1 if frame>=205 else start-6
        bounds=(RouteBodyBound('bounded-sensor-object',h,rear,rear+12,v,start,end),)
        tracks=(replace(f.track(),sensor_track_id='bounded-sensor-object',stamp=stamp,velocity_kind='SURFACE_WITH_FORWARD_ROUTE_BOUND'),)
    crossing=replace(o.crossing,zone_id=c['zone']['identity'],coordinates=c['zone']['coordinates'],tracks=tracks,coverage_complete=False,occluded=False,free_space_evidence=None)
    o=replace(o,path=replace(o.path,route_sha256=c['route_sha256'],sensor_progress_m=progress,clear_distance_m=4.5,requested_distance_m=4.5),crossing=crossing,route_bounds=bounds)
    return e,None,clock,o

class PipelineTests(unittest.TestCase):
    def test_lost_reply_stops_without_apply_or_resume(self):
        self.test_real_session_codec_core_apply_readback_ack(drop=True)
    def test_real_session_codec_core_apply_readback_ack(self,drop=False):
        import test_scenario_live3_execution as live
        from autonomy.adapters.scenario_session import ScenarioSession
        from autonomy.adapters.scenario_actuation import ScenarioActuation
        from autonomy.adapters.scenario_live3_runtime import ActualLive3Runtime
        from autonomy.adapters.scenario_live3_authority import scope_for
        from autonomy.adapters import scenario_ros2_node as ros
        old_core=ros.load_stationary_lead_bridge
        def core(*a,**kw):
            b=old_core(*a,**kw)
            # This fixture starts at s=35; seed only the bounded route search
            # cursor. The real profile starts at s=0 and retains hint=0.
            b.follow.hint=140
            return b
        old_a=live.approval;old_s=ScenarioSession.__init__;old_b=ActualLive3Runtime.bind;old_init=ScenarioActuation.__init__
        def approval():
            a=old_a();a.update(scope_for(PROFILE),requested_speed_kmh=20.);return a
        def bind(self,*a,**kw):kw['requested_speed_mps']=20/3.6;return old_b(self,*a,**kw)
        def actuation(self,world,ego,lead,*a,**kw):
            lead.bounding_box.get_local_vertices=lambda:[NS(x=x,y=y) for x in (-2.,2.) for y in (-.8,.8)]
            return old_init(self,world,ego,lead,*a,**kw)
        def initialize(self,session_id,world,current,root,output,factory,**kw):
            def sensors(*args):
                lease=factory(*args);original=lease.read
                def read(clock,**opts):
                    e,s,d=original(clock,**opts)
                    if e.status=='READY':
                        e,s,c,o=driving_input(clock.frame);assert c==clock
                        lease.front=NS(conflict_packet=None);lease.driving_observation=o
                    return e,s,d
                lease.read=read;return lease
            kw.update(moving_start=lambda c:True,requested_speed_mps=20/3.6)
            return old_s(self,session_id,world,current,root,output,sensors,**kw)
        fixture=live.LivePathTests()
        # Physical preparation/supervision are separate map/geometry tests.
        # This test proves the real session -> DDS codec -> core -> actuation
        # -> next SR frame -> phase ACK path, not CARLA dynamics or actual DDS.
        with patch.object(ros,'load_stationary_lead_bridge',core),patch.object(live,'approval',approval),patch.object(ScenarioSession,'__init__',initialize),patch.object(ActualLive3Runtime,'bind',bind),patch.object(ScenarioActuation,'__init__',actuation),patch.object(ScenarioActuation,'_check_initial_gap',lambda *a:None),patch.object(ScenarioActuation,'_supervise',lambda *a,**k:[]):
            fixture.setUp();r=fixture.r;rows=[]
            try:
                if drop:
                    r.bus.filter=lambda topic,wire:[] if topic=='reply' else [wire]
                    r.loop.step()
                    self.assertTrue(r.child.guard.fault.is_set())
                    self.assertEqual(0,r.boundary.normal_requests)
                    self.assertEqual({},r.peer.tracker.consumed)
                    self.assertEqual({'request-1':1},r.core.service.endpoint.step_counts)
                    r.world.tick();r.loop.step()
                    self.assertTrue(r.child.guard.fault.is_set())
                    self.assertEqual(0,r.raw.ego.commands[-1].throttle)
                    self.assertEqual(1,r.raw.ego.commands[-1].brake)
                    return
                for i in range(12):
                    r.loop.step()
                    self.assertFalse(r.child.guard.fault.is_set(),(r.child.guard.reason,r.loop.termination.request))
                    r.world.tick();r.boundary.confirm_previous(r.now())
                    rows.append(dict(frame=r.now().frame,detail=r.core.service.endpoint.core.driving_constraint.details))
                self.assertEqual((12,12,36),(r.boundary.normal_requests,r.boundary.normal_confirmations,len(r.phase.link.records)))
                self.assertEqual(r.core.service.endpoint.step_counts,r.peer.tracker.consumed)
                self.assertTrue(all(v==1 for v in r.peer.tracker.consumed.values()))
                self.assertTrue(any(x['detail']['state']=='YIELD' for x in rows))
                self.assertTrue(any(x['detail']['state']=='RESUME' for x in rows))
                EVIDENCE.append(dict(actual='NOT_RUN',external='ROS/CARLA/PHYSICAL_SUPERVISION_DOUBLES',rows=rows,step=r.core.service.endpoint.step_counts,consume=r.peer.tracker.consumed,ack=r.phase.link.records))
            finally:fixture.tearDown()

class GeometryTests(unittest.TestCase):
    def test_actual_spawn_footprints_have_real_road_coverage_behind(self):
        from autonomy.adapters.scenario_intersection_scene import project
        c=load(ROOT)
        # First R85 actual, frame115037. Keep measured vertices, not a new box.
        fixtures=(('ego_route',((117.54075622558594,237.83326721191406),(117.5418701171875,235.99655151367188),(122.43313598632812,237.83624267578125),(122.43424987792969,235.99952697753906))),
                  ('npc_route',((44.9373779296875,255.51998901367188),(44.937801361083984,260.412353515625),(46.77408981323242,255.5198211669922),(46.774513244628906,260.4122009277344))))
        for key,vertices in fixtures:
            self.assertLess(min(project(p,c[key][12:])['margin_m'] for p in vertices),-.6)
            self.assertGreater(min(project(p,c[key])['margin_m'] for p in vertices),1.)
    def test_route_prefix_does_not_relax_sideways_violation(self):
        from autonomy.adapters.scenario_intersection_scene import project
        c=load(ROOT)
        for key in ('ego_route','npc_route'):
            p=c[key][12];a=p['yaw_rad']
            outside=(p['x']-3*math.sin(a),p['y']+3*math.cos(a))
            self.assertLess(project(outside,c[key])['margin_m'],0.)
    def test_rotated_lamp_projection_is_geometry_only(self):
        from autonomy.adapters.restart_observations import generic_lamp_roi
        from autonomy.m3_raw import FrontSensorConfig,SensorMount,RgbSpec
        from autonomy.types import Point
        camera=FrontSensorConfig('test','rgb','sensor.camera.rgb','ego',SensorMount((0.,0.,0.),(0.,0.,0.)),0.,RgbSpec(1280,720,90.))
        # CARLA BoundingBox vertex ordering, eight corners of a lamp ahead.
        vertices=[(x,y,z) for x in (20.,20.3) for y in (-.2,.2) for z in (1.,2.)]
        ego=NS(position=Point(0.,0.,0.),yaw_rad=0.,stamp=Stamp(Source.SENSOR,1.,20,True))
        a=generic_lamp_roi(vertices,ego,camera);self.assertIsNotNone(a)
        # World CARLA y-right vs project ego yaw left-handed conversion.
        rotated=[(-y,x,z) for x,y,z in vertices]
        ego=NS(position=Point(0.,0.,0.),yaw_rad=-math.pi/2,stamp=Stamp(Source.SENSOR,1.,20,True))
        self.assertEqual(a,generic_lamp_roi(rotated,ego,camera))
    def test_zero_actual_rows_cannot_pass(self):
        from autonomy.adapters.scenario_driving_scene import DrivingTermination
        b=NS(crossing_rows=[],crossing_config=load(ROOT),abort_reason=None)
        phase=NS(events=[],guard=NS(fault=NS(is_set=lambda:False)))
        t=DrivingTermination(lambda:None,lambda x:None,phase,lambda:b,lambda:None)
        self.assertIsNone(t.decision(f.inputs()[2]))
        self.assertEqual('NOT_PASSED',t.result_evidence['status'])

if __name__=='__main__':unittest.main()
