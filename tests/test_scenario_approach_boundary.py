"""Focused R83 continuation boundary tests; no Client/ROS/actuation processes."""
import json,math,unittest,copy
from types import SimpleNamespace as NS
from pathlib import Path
from autonomy.scenario_approach import load,sensor_room
from autonomy.adapters import scenario_approach_scene as scene
from autonomy.adapters.scenario_intersection_scene import project
from test_scenario_approach import ROOT,sample,endpoint
from autonomy.ros2_contract import encode_scenario_request,decode_scenario_reply

class BoundaryTests(unittest.TestCase):
 def world(self,c,*,offset=0.,lane=-1,identity='466'):
  ref=c['ego_design_boundary_source'];p=NS(x=ref['stop_x_m'],y=ref['stop_y_m']+offset,z=0.)
  w=NS(road_id=8,lane_id=lane,s=ref['stop_s']-offset,transform=NS(location=p))
  return NS(get_traffic_light_from_opendrive_id=lambda i:NS(id=123,get_opendrive_id=lambda:identity,
      get_stop_waypoints=lambda:[w],get_transform=lambda:NS(location=NS(x=48.519978,y=203.279953,z=.22))))
 def test_old_fails_new_passes_same_saved_actual_stop_with_both_operands(self):
  c=load(ROOT);old=copy.deepcopy(c);old['ego_no_go_s_m']=22.8587086944345
  logged=[]
  with self.assertRaisesRegex(RuntimeError,'NOT_UPSTREAM'):scene.verify_stop_boundary(self.world(c),old,record=logged.append)
  self.assertFalse(logged[0]['comparisons'][0]['passes'])
  actual=scene.verify_stop_boundary(self.world(c),c)
  self.assertEqual('PASS',actual['status']);self.assertAlmostEqual(1.,actual['comparisons'][0]['upstream_margin_m'])
 def test_current_signal_identity_wrong_lane_and_shift_fail_closed(self):
  c=load(ROOT)
  for args in ({'identity':'461'},{'lane':1},{'offset':.11},{'offset':-2.}):
   proof=[]
   with self.assertRaises(RuntimeError):scene.verify_stop_boundary(self.world(c,**args),c,record=proof.append)
   self.assertEqual('FAIL',proof[0]['status'])
 def test_new_room_keeps_budget_and_boundary_stop_does_not_become_risk(self):
  c=load(ROOT);q=sample(speed=.3);room=sensor_room(q.estimate.ego,c)
  self.assertGreater(room['available_m']-6.3,3.)
  far=sample(progress=7.,speed=.3);e=endpoint(far);r=decode_scenario_reply(e.handle(encode_scenario_request(far)),far)
  self.assertEqual('STOP_LINE_BOUNDARY',r.detail['conflict_constraint']['reason']);self.assertEqual(1.,r.command.brake)
 def test_stored_body_fits_real_road8_and_front_upstream_without_client(self):
  import carla
  c=load(ROOT);ref=json.loads((ROOT/'results/analysis/2026-10-12-m4-system-integration/resume-82/continuation-01/FINAL_ASSESSMENT.json').read_bytes())
  body=ref['entry_sample']['ego'];cx,cy,_=body['center_xyz'];hero=c['actors']['hero']
  m=carla.Map('Town02',Path('D:/CARLA/0.9.16/CarlaUE4/Content/Carla/Maps/OpenDrive/Town02.xodr').read_text())
  for x,y in body['vertices_xy']:
   px=hero['carla_x_m']+x-cx;py=hero['carla_y_m']+y-cy
   wp=m.get_waypoint(carla.Location(x=px,y=py,z=0.))
   self.assertEqual((8,-1,-1),(wp.road_id,wp.lane_id,wp.junction_id))
   p=project((px,py),c['ego_route']);self.assertGreater(p['margin_m'],0.)
   self.assertGreater(c['ego_no_go_s_m']-p['s_m'],6.3+1.)
 def test_npc_and_previous_route_files_unchanged(self):
  c=load(ROOT);old=json.loads((ROOT/'config/scenarios/m4_intersection_crossing.json').read_bytes())
  for k in ('npc_route','entry','exit','target_speed_mps','maximum_speed_mps'):
   self.assertEqual(old[k],c[k])
  self.assertEqual(old['actors']['lead'],c['actors']['lead'])
