"""Road19 change: real saved map and operating factories; no live resources."""
import json,math,unittest,tempfile,hashlib
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import carla
import test_f01_resume20 as scene
from test_f01_observation_recovery import hood_scene
from autonomy.scenario_pedestrian_resume import load,geometry
from autonomy.adapters.scenario_pedestrian_resume import verify_map,verify_signal_boundaries
from autonomy.adapters.generated_route import SavedMapRouter,TOWN02_SHA256
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/analysis/2026-11-10-f01-road19'
MAP=ROOT/'results/analysis/2026-10-12-m4-system-integration/resume-82/package/_references/Town02.xodr'
ROUTER=SavedMapRouter(MAP,expected_sha256=TOWN02_SHA256)
SAVED=ROOT/'results/analysis/2026-11-10-f01-road-observe-02/execution/traffic-lights-read-only.json'

def save(name,data):
    (OUT/(name+'.json')).write_text(json.dumps(data,indent=2,default=str),encoding='utf8')

def lights():
    result=[]
    for row in json.loads(SAVED.read_bytes()):
        stops=[]
        for w in row['stops']:
            p=w['pose'];t=carla.Transform(carla.Location(x=p['x'],y=p['y'],z=p['z']),carla.Rotation(yaw=p['yaw'],pitch=p['pitch'],roll=p['roll']))
            stops.append(NS(road_id=w['road'],lane_id=w['lane'],s=w['s'],transform=t))
        # Observed inventory did not record OpenDRIVE id. Bind independently
        # by landmark position within .5m, never infer id from Actor id.
        pose=row['pose'];matches=[]
        for landmark in ROUTER.map.get_all_landmarks_of_type('1000001'):
            loc=landmark.transform.location
            if math.hypot(loc.x-pose['x'],loc.y-pose['y'])<.5:matches.append(landmark.id)
        matches=sorted(set(matches)) # signalReference may repeat the same landmark
        if len(matches)!=1:raise AssertionError(('SAVED_SIGNAL_LANDMARK_BINDING',row['id'],matches))
        result.append(NS(id=row['id'],type_id='traffic.traffic_light',get_stop_waypoints=lambda s=stops:s,get_opendrive_id=lambda x=matches[0]:x))
    return scene.entry.Actors(result)

class Road19Scene(scene.Scene):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        from autonomy.scenario_pedestrian_trial import point
        heading=math.degrees(point(self.plan,self.plan.config['lateral_start_m'])['h'])
        self.walker.get_transform=lambda:carla.Transform(carla.Location(x=self.walker.x,y=self.walker.y,z=self.walker_z),carla.Rotation(yaw=heading))
    def get_map(self):
        # Actual saved geometry, synthetic localization georeference matching
        # the test GNSS generator. Live factory keeps actual World georeference.
        return NS(name='Town02',get_waypoint=ROUTER.map.get_waypoint,
                  to_opendrive=lambda:scene.flow.sensors.World().get_map().to_opendrive())

class Road19Tests(unittest.TestCase):
    def test_map_bbox_crossing_signals_and_schema(self):
        p=load(ROOT);self.assertEqual(19,p.config['road_id']);self.assertEqual(161,len(p.route.points))
        actors=lights();world=NS(id=117,get_map=lambda:ROUTER.map,get_actors=lambda:actors)
        proof=verify_map(world,carla,p)
        calibration=json.loads((ROOT/'results/m4/m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361/sensors/depth-calibration-verified.json').read_bytes())
        corners=calibration['ego_corners'];minimum=100.;count=0
        for i in range(161):
            wp=ROUTER.map.get_waypoint_xodr(19,-1,3+i*.5)
            for x,y,z in corners:
                loc=wp.transform.transform(carla.Location(x=x,y=y,z=z))
                w=ROUTER.map.get_waypoint(loc,project_to_road=False,lane_type=carla.LaneType.Driving)
                self.assertIsNotNone(w);self.assertEqual((19,-1,False),(w.road_id,w.lane_id,w.is_junction))
                h=math.radians(w.transform.rotation.yaw);d=loc-w.transform.location
                minimum=min(minimum,w.lane_width/2-abs(-math.sin(h)*d.x+math.cos(h)*d.y));count+=1
        from autonomy.scenario_pedestrian_trial import point
        crosschecks=0
        for i in range(126):
            pos=point(p,-3.5+i*.1)
            for dx in (-.3,.3):
                for dy in (-.3,.3):
                    contained=False
                    for lane in (-3,-2,-1,1,2,3):
                        w=ROUTER.map.get_waypoint_xodr(19,lane,47);h=math.radians(w.transform.rotation.yaw)
                        ox,oy=pos['x']+dx-w.transform.location.x,pos['y']+dy-w.transform.location.y
                        contained |= abs(-ox*math.sin(h)+oy*math.cos(h))<=w.lane_width/2+.002 and abs(ox*math.cos(h)+oy*math.sin(h))<=.6
                    self.assertTrue(contained);crosschecks+=1
        from lxml import etree
        from autonomy.adapters.scenario_runtime import prepare_xosc
        x=prepare_xosc(ROOT,Path(tempfile.mkdtemp(prefix='schema-',dir=OUT)),'offline-road19-schema',follow_window=True,prepared_endpoint=True,endpoint_live=True,endpoint_profile=scene.PROFILE,observation=True)
        tree=etree.parse(str(x));etree.XMLSchema(etree.parse(str(ROOT/'results/dependencies/scenario_runner-v0.9.16/srunner/openscenario/OpenSCENARIO.xsd'))).assertValid(tree)
        self.assertEqual(1,len(tree.findall('.//Vehicle')));self.assertEqual(1,len(tree.findall('.//Pedestrian')))
        self.assertFalse(tree.findall(".//*[@entityRef='lead']"))
        hero=tree.find(".//Private[@entityRef='hero']//WorldPosition")
        npc=tree.find(".//Private[@entityRef='f01_pedestrian']//WorldPosition")
        self.assertAlmostEqual(55.659309,float(hero.get('x')),places=5)
        self.assertAlmostEqual(306.532379,float(hero.get('y')),places=5)
        self.assertAlmostEqual(310.047302,float(npc.get('y')),places=5)
        targets=tree.findall('.//Trajectory/Shape/Polyline/Vertex/Position/WorldPosition')
        self.assertGreater(float(npc.get('y')),float(targets[0].get('y')))
        self.assertGreater(float(targets[0].get('y')),float(targets[1].get('y')))
        dx=float(targets[0].get('x'))-float(npc.get('x'));dy=float(targets[0].get('y'))-float(npc.get('y'))
        heading=float(npc.get('h'))
        self.assertAlmostEqual(0.,math.remainder(heading-math.atan2(dy,dx),2*math.pi),places=5)
        self.assertGreater(math.cos(float(hero.get('h'))),.999)
        save('geometry-signal-proof',dict(proof=proof,geometry=geometry(p),body_checks=count,body_min_margin_m=minimum,crossing_checks=crosschecks,
             source_stop_sha256=hashlib.sha256(SAVED.read_bytes()).hexdigest(),signal_ids_bound_by='saved CARLA actor pose matched to stored OpenDRIVE landmark within .5m',
             painted_stop_line='NOT_MEASURED',dynamic_visibility='NOT_VERIFIED'))

    def test_signal_intrusion_missing_and_old_road_rejected(self):
        p=load(ROOT);actors=lights();world=NS(id=117,get_map=lambda:ROUTER.map,get_actors=lambda:actors)
        reverse=next(a for a in actors if a.get_opendrive_id()=='476');stop=reverse.get_stop_waypoints()[0]
        with patch.object(stop,'lane_id',-1):
            with self.assertRaisesRegex(ValueError,'INTERSECTS_ROUTE'):verify_signal_boundaries(world,p)
        with patch.object(reverse,'get_stop_waypoints',lambda:[]):
            with self.assertRaisesRegex(ValueError,'STOP_MISSING'):verify_signal_boundaries(world,p)
        with patch.object(world,'get_actors',lambda:scene.entry.Actors([])):
            with self.assertRaisesRegex(ValueError,'INVENTORY_MISSING'):verify_signal_boundaries(world,p)
        actors.append(NS(id=999,type_id='vehicle.external'))
        with self.assertRaisesRegex(ValueError,'EXTERNAL_TRAFFIC_OCCUPIED'):verify_map(world,carla,p)
        from dataclasses import replace
        with self.assertRaisesRegex(ValueError,'MAP_ROUTE_MISMATCH'):
            verify_map(world,carla,replace(p,config={**p.config,'road_id':12}))

    def test_official_road19_full_flow(self):
        with patch.object(scene,'Scene',Road19Scene),patch.object(scene,'OUT',OUT),hood_scene():
            scene.ResumeTests('test_command_driven_cross_stop_clear_resume_destination').test_command_driven_cross_stop_clear_resume_destination()

    def test_changed_road_invalid_depth_and_codec(self):
        with patch.object(scene,'Scene',Road19Scene),patch.object(scene,'OUT',OUT),hood_scene():
            r=scene.rig('road19-invalid-depth')
            try:
                for _ in range(3):r.step()
                self.assertGreater(r.raw.ego.commands[-1].throttle,0)
                self.assertTrue(all(x==[19,-1] for x in r.boundary.endpoint_gt['body_lanes']))
                r.raw.depth_invalid=True
                for _ in range(3):r.step()
                self.assertEqual(0,r.raw.ego.commands[-1].throttle)
                self.assertEqual(0,r.boundary.debug_observe.confirmed_control['final_target_mps'])
                save('invalid-depth',dict(clearance=r.loop.lease.clearance_producer.detail,terminal=scene.obs.stop(r)))
            finally:r.close()
            scene.ResumeTests('test_strict_clearance_lineage_and_fault_cleanup').test_strict_clearance_lineage_and_fault_cleanup()

    def test_road19_transport_failure(self):
        with patch.object(scene,'Scene',Road19Scene),patch.object(scene,'OUT',OUT),hood_scene():
            scene.ResumeTests('test_duplicate_delayed_response_and_wrong_state_owner').test_duplicate_delayed_response_and_wrong_state_owner()

    def test_active_server_loss_never_confirms_brake(self):
        with patch.object(scene,'Scene',Road19Scene),hood_scene():
            r=scene.rig('road19-server-loss')
            try:
                n=len(r.controller_calls);applies=len(r.raw.ego.commands)
                def dead(*a,**kw):raise RuntimeError('INJECTED_CARLA_SERVER_UNAVAILABLE')
                with patch.object(r.raw,'get_snapshot',dead),patch.object(r.raw.ego,'apply_control',dead):
                    errors=[]
                    for _ in range(2):
                        try:r.loop.step()
                        except Exception as exc:errors.append(str(exc))
                    self.assertEqual(n,len(r.controller_calls));self.assertEqual(applies,len(r.raw.ego.commands))
                    self.assertTrue(r.phase.guard.fault.is_set())
                    self.assertNotEqual('CONFIRMED',r.phase.confirmation()['status'])
                    save('active-server-loss',dict(errors=errors,request=r.loop.termination.request,
                         confirmation=r.phase.confirmation(),normal_controller_delta=len(r.controller_calls)-n,
                         safety='SERVER_UNAVAILABLE_BRAKE_DELIVERY_NOT_VERIFIED',world_restore='NOT_VERIFIED'))
            finally:r.close()

if __name__=='__main__':unittest.main()
