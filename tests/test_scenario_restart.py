from dataclasses import replace
import unittest
from autonomy.scenario_restart import *
from autonomy.types import *
from autonomy.sensor_contract import SimulationClock,MeasurementOrigin
from autonomy.m3_world import ObservationEvidence
from autonomy.controller import Controller
class RestartTests(unittest.TestCase):
 def setUp(self):self.g=RestartConstraint('upstream','SYNTHETIC_TEST_ONLY')
 def go(self,f,risk='RESOLVED',bad=None,green=True,progress=0.,speed=0.):
  s=Stamp(Source.SENSOR,f*.05,f,True);d=replace(s,source=Source.DERIVED)
  rgb=MeasurementOrigin('rgb',s);radar=MeasurementOrigin('radar',s)
  e=CorridorEvidence('upstream',d,rgb,radar,True,False,True,True,'SYNTHETIC_TEST_ONLY',f*.05+.1)
  if bad:e=replace(e,**bad)
  signal=SignalEstimate(TrafficSignalObservation(True,Signal.GREEN if green else Signal.RED,10.,d),ObservationEvidence((rgb,),True,None),'SYNTHETIC',())
  b=MotionTarget(Point(10.,0.),.6,False,Behavior.CRUISE,(),d)
  return self.g.constrain(b,clock=SimulationClock(f*.05,f),sensor_speed_mps=speed,sensor_progress_m=progress,boundary_room_m=9.,risk=risk,corridor=e,signal=signal)
 def test_three_frames_and_baseline_controller(self):
  self.assertTrue(self.go(1,'RISK',speed=.5).stop_required)
  self.assertTrue(self.go(2).stop_required);self.assertTrue(self.go(3).stop_required)
  t=self.go(4);self.assertEqual(.3,t.speed_mps)
  cmd=Controller().step(EgoState(Point(0.,0.),0.,0.,t.stamp),t)
  self.assertGreater(cmd.throttle,0)
  self.assertTrue(self.go(5,progress=.5).stop_required)
  self.assertTrue(self.go(6).stop_required)
 def test_missing_or_occluded_or_red(self):
  for bad,green,risk in [({'coverage_complete':False},True,'RESOLVED'),({'occluded':True},True,'RESOLVED'),({'free_space':False},True,'RESOLVED'),({},False,'RESOLVED'),({},True,'UNKNOWN'),({'expiry_s':0.},True,'RESOLVED')]:
   self.g=RestartConstraint('upstream','SYNTHETIC_TEST_ONLY');self.go(1,'RISK')
   for f in range(2,6):self.assertTrue(self.go(f,bad=bad,green=green,risk=risk).stop_required)
 def test_no_prior_risk(self):
  for f in range(1,6):self.assertTrue(self.go(f).stop_required)
 def test_risk_recurrence_latches(self):
  self.go(1,'RISK');self.go(2);self.go(3);self.go(4)
  self.assertTrue(self.go(5,'RISK').stop_required)
  for f in range(6,10):self.assertTrue(self.go(f).stop_required)
 def test_duplicate_not_new_confirmation(self):
  self.go(1,'RISK');self.go(2);self.assertTrue(self.go(2).stop_required)
  for f in range(3,7):self.assertTrue(self.go(f).stop_required)
if __name__=='__main__':unittest.main()
