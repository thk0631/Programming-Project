"""R83 focused tests: current production core, codec, scene and actuation contracts."""
from pathlib import Path
from dataclasses import replace,asdict
from types import SimpleNamespace as NS
import copy,json,math,tempfile,unittest
from unittest.mock import patch
from autonomy.scenario_approach import *
from autonomy.scenario_conflict import load_profile_config
from autonomy.scenario_continuity import make_moving_packet
from autonomy.ros2_contract import *
from autonomy.adapters.scenario_bridge import load_stationary_lead_bridge,load_stationary_lead_layout
from autonomy.adapters.scenario_backend import ScenarioCoreEndpoint
from autonomy.adapters.scenario_runtime import prepare_xosc
from autonomy.adapters.scenario_live3_authority import scope_for
from autonomy.adapters import scenario_approach_scene as scene
from test_scenario_conflict_stop import packet
from test_ros2_scenario_contract import request
ROOT=Path(__file__).resolve().parents[1]

def sample(frame=20,*,risk=False,progress=3.,speed=0.,previous=None,binding=None):
 c=load(ROOT);q=request(frame,speed=speed);r=load_stationary_lead_layout(ROOT,PROFILE)[1]
 ego=replace(q.estimate.ego,position=r.at(progress),yaw_rad=-c['ego_route'][0]['yaw_rad'])
 q=replace(q,estimate=replace(q.estimate,ego=ego),selection=None,binding=binding or q.binding)
 p=packet(q,risk=risk);cfg=load_profile_config(ROOT,PROFILE)
 from autonomy.crossing_yield import ConflictZone
 ev=[]
 for e in p.evidence:
  objects=tuple(replace(o,world_surface_points_m=((44.,-190.,1.),)) for o in e.objects)
  ev.append(replace(e,objects=objects))
 p=replace(p,config_sha256=cfg['sha256'],zone=ConflictZone(**cfg['zone']),evidence=tuple(ev))
 return with_conflicts(q,make_moving_packet(previous,p),approach=True)

def endpoint(q,profile=PROFILE):
 core=load_stationary_lead_bridge(ROOT,profile=profile,requested_speed_mps=.6,conflict_config=load_profile_config(ROOT,profile))
 e=ScenarioCoreEndpoint(q.binding,core);e.start();return e

class ApproachTests(unittest.TestCase):
 def test_scope_old_profiles_unmodified(self):
  self.assertEqual((600,600,1),(scope_for(PROFILE)['normal_cycles'],scope_for(PROFILE)['max_positive_throttle_applications'],scope_for(PROFILE)['max_driving_attempts']))
  self.assertEqual(0,scope_for('intersection_crossing_stop_v1')['max_positive_throttle_applications'])
  self.assertEqual(361,scope_for('remote_follow_limited_v1')['normal_cycles'])
 def test_v4_roundtrip_unknown_approach_then_risk_stop_latched_single_step(self):
  a=sample();e=endpoint(a);last=None
  for f,risk in ((20,False),(21,True),(22,False)):
   q=sample(f,risk=risk,speed=0 if f==20 else .6,previous=last)
   wire=encode_scenario_request(q);self.assertEqual(q,decode_scenario_request(wire,q.binding))
   with patch.object(e.core.follow.controller,'step',wraps=e.core.follow.controller.step) as step:
    reply=decode_scenario_reply(e.handle(wire),q);self.assertEqual(1,step.call_count)
   self.assertTrue(reply.valid,reply.detail);c=reply.detail['conflict_constraint']
   self.assertFalse(c['approach']['clearance']);self.assertFalse(c['approach']['restart_allowed'])
   if f==20:self.assertGreater(reply.command.throttle,0);self.assertEqual('UNKNOWN',c['status'])
   else:self.assertEqual((0.,1.),(reply.command.throttle,reply.command.brake))
   last=q.conflicts
  self.assertEqual(3,sum(e.step_counts.values()))
  with self.assertRaises(RuntimeError):e.handle(wire)
 def test_v3_cannot_open_new_core_and_v4_cannot_open_old_core(self):
  q=sample();old=ScenarioMovingRequest(q.binding,q.request_id,q.clock,q.estimate,None,q.conflicts)
  for e,r in ((endpoint(q),old),(endpoint(q,'intersection_crossing_stop_v1'),q)):
   with self.assertRaisesRegex(ValueError,'SCOPE_MISMATCH'):e.handle(encode_scenario_request(r))
   self.assertEqual({},e.step_counts)
 def test_old_v3_unknown_still_full_brake(self):
  q=sample();q=ScenarioMovingRequest(q.binding,q.request_id,q.clock,q.estimate,None,q.conflicts)
  e=endpoint(q,'intersection_crossing_stop_v1');reply=decode_scenario_reply(e.handle(encode_scenario_request(q)),q)
  self.assertEqual((0.,1.),(reply.command.throttle,reply.command.brake))
 def test_room_speed_heading_veto_remote(self):
  for kw in ({'progress':10.},{'speed':1.4}):
   q=sample(**kw);e=endpoint(q);r=decode_scenario_reply(e.handle(encode_scenario_request(q)),q)
   self.assertEqual((0.,1.),(r.command.throttle,r.command.brake))
 def test_forged_reply_cannot_label_risk_as_approach(self):
  q=sample(risk=True);e=endpoint(q);r=decode_scenario_reply(e.handle(encode_scenario_request(q)),q)
  d=copy.deepcopy(r.detail);d['conflict_constraint']['reason']='BOUNDED_UPSTREAM_APPROACH_UNKNOWN_NOT_CLEAR'
  with self.assertRaises(ValueError):encode_scenario_reply(replace(r,detail=d),q)
 def test_unknown_stop_and_boundary_stop_not_success(self):
  rows=[dict(frame=i,timestamp_s=i*.05,gt_progress_m=i*.1,sensor_speed_mps=.5 if i<12 else 0.,gt_speed_mps=.5 if i<12 else 0.,throttle=.3 if i<12 else 0.,brake=0 if i<12 else 1.,reason='STOP_LINE_BOUNDARY',fresh_risk=False) for i in range(40)]
  self.assertEqual('NOT_PASSED',scene.evaluate(rows,set(range(40)))['status'])
  rows[12].update(reason='CONFLICT_RISK_STOP',stop_latch='STOP_LINE_BOUNDARY',fresh_risk=True,sensor_speed_mps=.5,gt_speed_mps=.5)
  self.assertEqual('NOT_PASSED',scene.evaluate(rows,set(range(40)))['status'])
  rows[12]['stop_latch']='CONFLICT_RISK_STOP'
  self.assertEqual('PASS',scene.evaluate(rows,set(range(40)))['status'])
  self.assertEqual('NOT_PASSED',scene.evaluate(rows,set(range(12)))['status'])
  rows[-1]['throttle']=.1;self.assertEqual('NOT_PASSED',scene.evaluate(rows,set(range(40)))['status'])
 def test_xosc_actual_writer_no_duplicate_actions_original_unchanged(self):
  import xml.etree.ElementTree as ET
  p=ROOT/'config/scenarios/m4_town02_stationary_lead.xosc';b=p.read_bytes()
  with tempfile.TemporaryDirectory() as tmp:
   t=ET.parse(prepare_xosc(ROOT,tmp,'r83-synthetic',follow_window=True,intersection=True,approach_yield=True))
   self.assertEqual(1,len(t.findall(".//ParameterDeclaration[@name='projectCrossingMove']")))
   self.assertEqual(load(ROOT)['actors']['hero']['carla_y_m'],float(t.find(".//Private[@entityRef='hero']//WorldPosition").get('y')))
   self.assertEqual(2,len(t.findall('.//ScenarioObject')));self.assertEqual('2.0',t.find('.//Story//AbsoluteTargetSpeed').get('value'))
  self.assertEqual(b,p.read_bytes())
 def test_actual_stop_waypoint_missing_or_downstream_design_block(self):
  c=load(ROOT);r=c['ego_route']
  for pts in ([],[NS(road_id=8,lane_id=-1,s=r[0]['s'],transform=NS(location=NS(x=r[0]['x'],y=r[0]['y'],z=0.))) ]):
   w=NS(get_traffic_light_from_opendrive_id=lambda i:NS(id=4,get_stop_waypoints=lambda:pts))
   with self.assertRaises(RuntimeError):scene.verify_stop_boundary(w,c)
 def test_postactual_stop_gate_logs_empty_vs_wrong_boundary_without_relaxation(self):
  from autonomy.adapters.scenario_lifecycle import LifecycleJournal
  c=load(ROOT);r=c['ego_route']
  for points,reason in (([],'NO_ROAD8_LANE_MINUS1_WAYPOINT'),
      ([NS(road_id=8,lane_id=-1,s=r[0]['s'],transform=NS(location=NS(x=r[0]['x'],y=r[0]['y'],z=0.)))],'DESIGN_NOT_STRICTLY_UPSTREAM_OR_NONFINITE')):
   with tempfile.TemporaryDirectory() as tmp:
    journal=LifecycleJournal(tmp);proofs=[]
    world=NS(get_traffic_light_from_opendrive_id=lambda i:NS(id=4,get_stop_waypoints=lambda:points))
    with self.assertRaisesRegex(RuntimeError,'APPROACH_DESIGN_BOUNDARY_NOT_UPSTREAM'):
     journal.call('R83_STOP_BOUNDARY_READBACK',lambda:scene.verify_stop_boundary(world,c,record=proofs.append))
    self.assertEqual(1,len(proofs));self.assertEqual(reason,proofs[0]['failure_detail'])
    self.assertEqual(len(points),len(proofs[0]['returned_waypoints']))
    events=[json.loads(s) for s in journal.path.read_text().splitlines()]
    self.assertEqual(['STARTED','FAILED'],[v['state'] for v in events])
 def test_postactual_stop_gate_retains_pass_and_logs_original_geometry(self):
  c=load(ROOT);p=c['ego_design_boundary_source']
  point=NS(road_id=8,lane_id=-1,s=p['stop_s'],transform=NS(location=NS(x=p['stop_x_m'],y=p['stop_y_m'],z=0.)))
  proofs=[];w=NS(get_traffic_light_from_opendrive_id=lambda i:NS(id=4,get_stop_waypoints=lambda:[point],get_opendrive_id=lambda:'466',get_transform=lambda:NS(location=NS(x=48.52,y=203.28,z=.22))))
  v=scene.verify_stop_boundary(w,c,record=proofs.append)
  self.assertEqual('PASS',v['status']);self.assertEqual([v],proofs)
  self.assertGreater(v['stop_waypoint_progress_m'][0],c['ego_no_go_s_m'])
 def test_independent_red_signal_boundary_and_speed_veto(self):
  c=load(ROOT)
  row=dict(footprint_gap_m=12.,target_speed_mps=2.,ego_speed_mps=.6,timestamp_s=1.,
   ego_no_go_remaining_m=10.,ego=dict(valid=True,route_lane=[8,-1],junction_id=-1),npc=dict(valid=True),
   ego_signal={'state':'Red'},stage='JUNCTION',signal={'state':'Green'})
  self.assertEqual([],scene.safety_errors(row,c)) # Red only permits upstream approach, never entry.
  for changes in ({'ego_no_go_remaining_m':0.},{'ego_speed_mps':1.4},{'ego_signal':{'state':'Unknown'}},
                  {'ego':dict(valid=True,route_lane=[236,-1],junction_id=188)}):
   self.assertTrue(scene.safety_errors(dict(row,**changes),c))
 def test_stale_and_missing_stop_no_acceleration(self):
  q=sample();old=q.conflicts;q=sample(23);q=replace(q,conflicts=old)
  e=endpoint(q);r=decode_scenario_reply(e.handle(encode_scenario_request(q)),q)
  self.assertEqual((0.,1.),(r.command.throttle,r.command.brake))
  self.assertEqual('APPROACH_INPUT_STOP',r.detail['conflict_constraint']['reason'])
 def test_approach_termination_requires_ego_risk_stop_even_after_npc_exit(self):
  from autonomy.adapters.scenario_termination import ApproachTermination,ConflictStopTermination
  p=NS(events=[],epoch=1);e={'status':'NOT_PASSED'}
  t=ApproachTermination(lambda:None,lambda r:None,p,motion_evaluation=lambda:{},approach_evaluation=lambda:e)
  with patch.object(ConflictStopTermination,'decision',return_value='CONFLICT_STOP_COMPLETE'):
   self.assertIsNone(t.decision(SimulationClock(1.,20)));e['status']='PASS'
   self.assertEqual('CONFLICT_STOP_COMPLETE',t.decision(SimulationClock(1.,20)))
 def test_initial_geometry_and_connected_map_no_client(self):
  import carla
  c=load(ROOT);m=carla.Map('Town02',Path('D:/CARLA/0.9.16/CarlaUE4/Content/Carla/Maps/OpenDrive/Town02.xodr').read_text())
  light=NS(id=1,get_state=lambda:'Green',get_elapsed_time=lambda:1.,get_green_time=lambda:10.)
  w=NS(id=1,get_map=lambda:m,get_traffic_light_from_opendrive_id=lambda i:light)
  self.assertEqual('PASS',scene.base.verify_topology(w,carla,c)['status'])
  q=sample();room=sensor_room(q.estimate.ego,c);self.assertGreater(room['available_m']-room['required_m'],3.)

class RuntimePathTests(unittest.TestCase):
 def test_actual_owner_classes_dds_double_core_apply_readback_no_restart(self):
  import test_scenario_live3_execution as live
  from autonomy.adapters.scenario_session import ScenarioSession
  from autonomy.adapters.scenario_actuation import ScenarioActuation
  from autonomy.adapters.scenario_live3_runtime import ActualLive3Runtime
  old_a=live.approval;old_s=ScenarioSession.__init__;old_b=ActualLive3Runtime.bind
  def approval():
   a=old_a();a.update(scope_for(PROFILE),requested_speed_kmh=REQUESTED_KMH);return a
  def bind(self,*a,**kw):kw['requested_speed_mps']=.6;return old_b(self,*a,**kw)
  def initialize(self,session_id,world,current,root,output,factory,**kw):
   def sensors(*args):
    lease=factory(*args);original=lease.read;previous=[None]
    def read(clock,**opts):
     e,s,d=original(clock,**opts)
     if e.status=='READY':
      q=sample(clock.frame,risk=clock.frame>=202,speed=.6 if clock.frame>=202 else 0.,previous=previous[0],binding=kw['phase_contract'].binding)
      p=q.conflicts
      lease.front=NS(conflict_packet=p);previous[0]=p
      return q.estimate,None,d
     return e,s,d
    lease.read=read;return lease
   kw.update(moving_start=lambda c:True,requested_speed_mps=.6)
   return old_s(self,session_id,world,current,root,output,sensors,**kw)
  # Only synthetic external physical observations are injected. Real scoped
  # session/phase/DDS adapter/core/apply/readback/cleanup methods execute.
  def proposal(boundary,proposal,estimate,detail,gt):
   from autonomy.adapters.scenario_approach_scene import check_proposal
   gt['crossing_motion']={'ego_no_go_remaining_m':12.}
   return check_proposal(boundary,proposal,estimate,detail,gt)
  original_check=scene.check_proposal
  def check(*a):
   a[-1]['crossing_motion']={'ego_no_go_remaining_m':12.};return original_check(*a)
  fixture=live.LivePathTests()
  with patch.object(live,'approval',approval),patch.object(ScenarioSession,'__init__',initialize),patch.object(ActualLive3Runtime,'bind',bind),patch.object(ScenarioActuation,'_check_initial_gap',lambda *a:None),patch.object(ScenarioActuation,'_supervise',lambda *a,**k:[]),patch.object(ScenarioActuation,'crossing_motion_summary',return_value={'status':'NOT_PASSED'}),patch.object(scene,'check_proposal',check):
   fixture.setUp();r=fixture.r
   try:
    proposals=[]
    for i in range(3):
     p=r.loop.step();proposals.append(p)
     self.assertFalse(r.child.guard.fault.is_set(),(r.child.guard.reason,r.loop.termination.request,r.core.service.endpoint.core.reason))
     r.world.tick();r.boundary.confirm_previous(r.now())
    self.assertGreater(proposals[0].throttle,0)
    self.assertEqual((0.,1.),(proposals[1].throttle,proposals[1].brake))
    self.assertEqual((0.,1.),(proposals[2].throttle,proposals[2].brake))
    self.assertEqual((3,3,9),(r.boundary.normal_requests,r.boundary.normal_confirmations,len(r.phase.link.records)))
    self.assertEqual(r.core.service.endpoint.step_counts,r.peer.tracker.consumed)
   finally:fixture.tearDown()

if __name__=='__main__':unittest.main()
