"""Paved edges, projection and wheel-paint checks. No CARLA server required."""
from pathlib import Path
from types import SimpleNamespace
import unittest
import xml.etree.ElementTree as ET

import carla
import numpy as np

from collision_avoidance_system.sketch_hangars import named_hangars, parking_stops, placements
from collision_avoidance_system.sketch_markings import SketchMarkings
from collision_avoidance_system.sketch_plaza import Plaza
from preview_sketch_taxi import c_straight, f_parking, taxi_pavement
from sketch_pavement import Pavement, ground_projection
from sketch_traffic import taxi_path, wheel_path


class PavementTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        xml = Path(__file__).resolve().parents[1] / 'maps/sketch_town_wide.xodr'
        cls.town = carla.Map('map',xml.read_text())

    def test_white_crossed_arrows_only_at_one_way_exits(self):
        strokes = [(a,b) for a,b,w,c in SketchMarkings(self.town).paint if w==.07]
        roads = ET.fromstring(self.town.to_opendrive())
        south = float(roads.find("road[@name='I']").get('length'))
        for road,lanes,s in ((1,(1,2),6.), (2,(-1,-2),south-6.)):
            for lane in lanes:
                pose = self.town.get_waypoint_xodr(road,lane,s).transform
                forward,right = pose.get_forward_vector(),pose.get_right_vector()
                nearby = [(a,b) for a,b in strokes if ((a+b)/2).distance(pose.location)<4.]
                # All strokes point against traffic and both diagonals cross the shaft.
                self.assertTrue(all((b-a).dot(forward)<0 for a,b in nearby))
                offsets = [(b-a).dot(right) for a,b in nearby]
                self.assertLess(min(offsets),-2.)
                self.assertGreater(max(offsets),2.)
                for segment in nearby:
                    strokes.remove(segment)
        self.assertFalse(strokes)

    def test_bold_white_plaza_arrows(self):
        plaza = Plaza(self.town)
        pose = plaza.departure()
        forward,right = pose.get_forward_vector(),pose.get_right_vector()
        for distance in (10.,20.,30.):
            center = pose.location+forward*distance
            shaft = [(a-center).dot(right) for a,b,w,c in plaza.arrows
                     if a.distance(center)<3 and (b-a).dot(forward)>4.]
            self.assertGreater(max(shaft)-min(shaft),.4)
        for a,b,w,c in plaza.arrows + SketchMarkings(self.town).paint:
            if w==.07:
                self.assertEqual((c.r,c.g,c.b),(2,2,2))

    def test_one_way_corners_match_adjoining_pavement(self):
        # Removing reverse turns must not cut away the inside of the bend.
        # Check the outside edge of the shoulder against both adjoining roads.
        def edge(road, lane, end):
            s = lengths[road]-.001 if end else .001
            w = self.town.get_waypoint_xodr(road,lane,s)
            self.assertIsNotNone(w, (road,lane,s))
            self.assertEqual(w.lane_type,carla.LaneType.Shoulder)
            return w.transform.location + w.transform.get_right_vector()*(w.lane_width/2)

        lengths = {int(r.get('id')):float(r.get('length'))
                   for r in ET.fromstring(self.town.to_opendrive()).findall('road')}
        for turn, start, finish in (
                (22, (1,-1,False), (3,2,False)),
                (28, (3,-2,False), (2,1,False)),
                (42, (10,-2,False), (1,-1,True)),
                (59, (2,1,True), (14,2,False))):
            with self.subTest(turn=turn):
                self.assertLess(edge(turn,1,False).distance(edge(*start)),.01)
                self.assertLess(edge(turn,1,True).distance(edge(*finish)),.01)

    def test_only_stop_bar_spans_the_paved_g_entrance(self):
        markings = SketchMarkings(self.town)
        bars = [(a,b,w) for a,b,w,c in markings.paint if w==.38]
        self.assertEqual(len(bars),1)
        a,b,width = bars[0]
        lanes = [self.town.get_waypoint_xodr(16,i,2.) for i in (-1,1)]
        paved = sum(lane.lane_width+lane.get_right_lane().lane_width for lane in lanes)
        self.assertAlmostEqual(a.distance(b)+width,paved,places=4)
        mid = (a+b)/2
        for lane in lanes:
            self.assertAlmostEqual(mid.distance_2d(lane.transform.location),lane.lane_width/2,places=4)
        self.assertIsNotNone(markings.shaker)
        self.assertEqual(len(markings.signal),3)

    def test_white_line_runs_from_stop_to_departure(self):
        markings = SketchMarkings(self.town)
        plaza = Plaza(self.town)
        goal = plaza.point(plaza.middle,0.,.055)
        a,b = next((a,b) for a,b,w,c in markings.paint if w==.38)
        tip = (a+b)/2
        white = [(a,b) for a,b,w,c in markings.paint if w==.16 and c.r==c.g==c.b]
        while tip.distance_2d(goal)>.01:
            segment = next((s for s in white if tip.distance_2d(s[0])<.01),None)
            self.assertIsNotNone(segment, str(tip))
            white.remove(segment)
            tip = segment[1]
        for road,s in ((16,2.1),(16,137.),(17,1.),(17,42.)):
            mark = self.town.get_waypoint_xodr(road,1,s).left_lane_marking
            self.assertEqual(mark.type,carla.LaneMarkingType.Solid)
            self.assertEqual(mark.color,carla.LaneMarkingColor.White)
        for road,lane,s in ((17,1,50.),(1,2,40.),(2,-2,40.)):
            mark = self.town.get_waypoint_xodr(road,lane,s).left_lane_marking
            self.assertEqual(mark.type,carla.LaneMarkingType.Broken)

    def test_taxi_previews_include_both_endpoints(self):
        for route in (c_straight,f_parking):
            position,length,*_ = route(self.town)
            line,normal = taxi_pavement(position,length).stripes[0]
            self.assertTrue(np.isfinite(normal).all())
            for i,s in ((0,0),(-1,length)):
                self.assertAlmostEqual(np.linalg.norm(line[i]-position(s)),4.0635,places=4)

    def test_front_contact_on_every_arrival_and_departure(self):
        layout = tuple(placements(self.town))
        for station in (False,True):
            stops = dict(named_hangars(layout)) if station else parking_stops(layout)
            self.assertEqual(len(stops),8)
            for key,home in stops.items():
                for slot in range(4):
                    path = taxi_path(home,key.startswith('알파'),slot,station)
                    wheels = wheel_path(path)
                    for i in (0,len(path)//2,len(path)-1):
                        heading = path[min(i+4,len(path)-1)]-path[max(i-4,0)]
                        np.testing.assert_allclose(wheels[i]-path[i],4.0635*heading/np.linalg.norm(heading),atol=1e-6)
                    # Place an overhead camera on the bend with the greatest turn.
                    turn = np.linalg.norm(np.diff(path,n=2,axis=0),axis=1).argmax()+1
                    frame = SimpleNamespace(fov=90.,transform=carla.Transform(
                        carla.Location(*wheels[turn],5.),carla.Rotation(pitch=-90)))
                    rgb = np.full((128,128,3),[112,101,97],np.uint8)
                    Pavement([wheels]).render(rgb,frame)
                    self.assertTrue(self.yellow(rgb[64,64]),(station,key,slot))

    @staticmethod
    def yellow(pixel):
        r,g,b = pixel
        return r>200 and g>145 and b<75

    def test_same_point_from_two_viewpoints(self):
        p = Pavement([np.array([[-100,2],[100,2]])])
        for yaw in (0.,15.):
            pose = carla.Transform(carla.Location(0,0,8),carla.Rotation(pitch=-25,yaw=yaw))
            frame = SimpleNamespace(fov=90.,transform=pose)
            rgb = np.full((480,800,3),[117,105,101],np.uint8)
            p.render(rgb,frame)
            for x in (10.,16.,26.):
                d,lateral,up,_ = np.asarray(pose.get_inverse_matrix()) @ [x,2,0,1]
                u,v = round(400+400*lateral/d),round(240-400*up/d)
                self.assertTrue(self.yellow(rgb[v,u]))
                ground = ground_projection(800,480,400,pose) @ [u,v,1.]
                self.assertAlmostEqual(ground[1]/ground[2],2.,delta=.08)

    def test_preserve_vehicle_grass_markings_and_sky(self):
        frame = SimpleNamespace(fov=90.,transform=carla.Transform(carla.Location(z=8)))
        p = Pavement([np.array([[-20.,0.],[200.,0.]])])
        image = np.full((200,240,3),[105,93,90],np.uint8)
        colours = [(255,0,75),(0,0,0),(220,220,220),(0,210,0),(98,117,70),(240,199,0)]
        for i,colour in enumerate(colours):
            image[110+i*12:122+i*12,100:140] = colour
        before = image.copy()
        p.render(image,frame)
        np.testing.assert_array_equal(image[:100],before[:100])
        np.testing.assert_array_equal(image[110:182,100:140],before[110:182,100:140])
        self.assertTrue(self.yellow(image[190,120]))
        self.assertFalse(np.array_equal(image[190,95],before[190,95]))


if __name__=='__main__':
    unittest.main()
