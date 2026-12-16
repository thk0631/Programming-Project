"""Offline checks for B/I map permissions and sensor-only passing."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

import carla
import numpy as np

from sketch_passing import Passing, passing_link


class LanePermissions(unittest.TestCase):
    def test_one_way_two_lanes_and_no_reverse_junctions(self):
        text = (Path(__file__).resolve().parents[1]/'maps/sketch_town_wide.xodr').read_text()
        town = carla.Map('map',text)
        root = ET.fromstring(text)
        for road,outer in ((1,2),(2,-2)):
            lanes = root.find(f"road[@id='{road}']/lanes/laneSection")
            self.assertEqual({int(w.get('id')) for w in lanes.findall("*/*[@type='driving']")},
                             {outer,outer//2})
            path = []
            for s in np.arange(180.,580.,.4):
                p = town.get_waypoint_xodr(road,outer,float(s))
                left = p.get_left_lane()
                self.assertEqual(p.lane_change,carla.LaneChange.Left)
                self.assertEqual(left.lane_change,carla.LaneChange.Right)
                self.assertEqual(left.lane_id,outer//2)
                self.assertEqual(left.get_right_lane().lane_id,outer)
                self.assertAlmostEqual(p.transform.rotation.yaw,left.transform.rotation.yaw,places=3)
                self.assertEqual(p.get_right_lane().lane_type,carla.LaneType.Shoulder)
                self.assertEqual(left.get_left_lane().lane_type,carla.LaneType.Shoulder)
                q = p.transform.location
                path.append((q.x,q.y))
            self.assertAlmostEqual(passing_link(town,np.array(path),(0,len(path)))[2],3.5)
        for j in root.findall('junction/connection'):
            road = root.find("road[@id='%s']"%j.get('connectingRoad'))
            for tag in ('predecessor','successor'):
                ref = int(road.find('link/'+tag).get('elementId'))
                if ref in (1,2):
                    connected = int(road.find('lanes/laneSection/right/lane/link/'+tag).get('id'))
                    self.assertEqual(connected,2 if ref==1 else -2)
                    if tag=='predecessor':
                        self.assertEqual(int(j.find('laneLink').get('from')),connected)
        for side in (-1,1):
            self.assertEqual(town.get_waypoint_xodr(3,side,100.).lane_change,carla.LaneChange.NONE)


class LeadTracking(unittest.TestCase):
    def setUp(self):
        self.route = np.column_stack([np.arange(0.,800.,.4),np.zeros(2000)])
        self.p = Passing(self.route,(0,len(self.route),3.5))
        self.t = 0.

    def scan(self,lead=10.,other=None,free=True,width=1.7):
        s = 300.+self.t*9.
        pts = []
        if lead is not None:
            x = 345.+lead/3.6*self.t
            pts = [(x,y) for y in np.linspace(-width/2,width/2,10)]
        if other is not None:
            pts.append((s+other,-3.5))
        shift = self.p.offset(s)
        result = self.p.update(np.array(pts).reshape(-1,2),round(s/.4),np.array([s,shift]),
                               shift,9.,self.t,free)
        self.t += .08
        return result

    def test_requires_a_continuous_measured_lead(self):
        for speed,width in [(0.,1.7),(10.,.55),(34.,1.7),(-10.,1.7),(None,1.7)]:
            self.setUp()
            for _ in range(40):
                self.scan(speed,width=width)
            self.assertEqual(self.p.state,'LANE')

    def test_follow_with_oncoming_or_car_behind(self):
        for other in (65.,-20.,.5):
            self.setUp()
            for _ in range(44):
                cap,brake = self.scan(other=other)
            self.assertEqual(self.p.state,'FOLLOW')
            self.assertFalse(brake)
            self.assertLess(cap,9.)
            self.assertEqual(self.p.offset(320.),0.)

    def test_cancel_before_moving_left(self):
        for _ in range(17):
            self.scan()
        self.assertEqual(self.p.indicator,'left')
        self.scan(other=30.)
        self.assertIsNone(self.p.indicator)
        self.assertEqual(self.p.offset(326.),0.)

    def test_scan_loss_cannot_confirm_return(self):
        for _ in range(80):
            self.scan()
        self.assertEqual(self.p.state,'PASS')
        for _ in range(10):
            _,stop = self.scan(None)
        self.assertTrue(stop)
        self.assertFalse(self.p.done)

    def test_left_pass_and_observed_return(self):
        seen = []
        for _ in range(160):
            self.scan()
            if not seen or seen[-1]!=self.p.state:
                seen.append(self.p.state)
        self.assertEqual(seen,['LANE','FOLLOW','LEFT','PASS','RIGHT','DONE'])
        self.assertTrue(self.p.alongside)
        self.assertAlmostEqual(self.p.velocity*3.6,10.)
        self.assertEqual(self.p.offset(400.),0.)
        self.assertIsNone(self.p.indicator)


if __name__=='__main__':
    unittest.main()
