"""Focused R84 producer tests. Real R83 inputs vs explicitly synthetic variants."""
from pathlib import Path
import importlib.util,json,unittest
from dataclasses import replace
from autonomy.adapters.scenario_sensors import FrontPipeline
from autonomy.m3_raw import RadarDetection
from autonomy.types import Signal,Source
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/replay_observations.py'
spec=importlib.util.spec_from_file_location('r84_replay',p);replay=importlib.util.module_from_spec(spec);spec.loader.exec_module(replay)
class RestartProducerTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.raw,cls.configs,cls.producer,poses=replay.setup()
  rows=[json.loads(l) for l in (cls.raw/'sensors/front-observations.jsonl').read_text().splitlines()]
  cls.args=replay.inputs(rows[-1],cls.configs,poses[116743],cls.raw)
 def test_saved_frame_red_and_blind_corridor(self):
  out=self.producer.observe(*self.args)
  self.assertEqual(Signal.RED,out['signal'].observation.state)
  self.assertEqual((0,0),(out['details']['rgb_frustum_count'],out['details']['radar_frustum_count']))
  self.assertFalse(out['corridor'].free_space)
 def test_empty_detections_and_radar_never_clear(self):
  rgb,rad,ego,clock,d=self.args
  out=self.producer.observe(rgb,replace(rad,detections=()),ego,clock,None)
  self.assertFalse(out['corridor'].free_space);self.assertFalse(out['corridor'].risk_resolved)
 def test_synthetic_green_is_classified_but_space_still_unknown(self):
  rgb,rad,ego,clock,d=self.args;roi=self.producer.observe(*self.args)['details']['lamp_roi'];b=bytearray(rgb.payload)
  for y in range(roi[1],roi[3]):
   for x in range(roi[0],roi[2]):b[4*(y*rgb.width+x):4*(y*rgb.width+x)+4]=bytes((0,255,0,255))
  out=self.producer.observe(replace(rgb,payload=bytes(b)),rad,ego,clock,None)
  self.assertEqual(Signal.GREEN,out['signal'].observation.state);self.assertFalse(out['corridor'].free_space)
 def test_mismatched_frames_and_gt_pose_rejected(self):
  rgb,rad,ego,clock,d=self.args
  with self.assertRaises(ValueError):self.producer.observe(rgb,replace(rad,stamp=replace(rad.stamp,frame=rad.stamp.frame-1)),ego,clock,d)
  with self.assertRaises(ValueError):self.producer.observe(rgb,rad,replace(ego,ego=replace(ego.ego,stamp=replace(ego.ego.stamp,source=Source.GROUND_TRUTH))),clock,d)
 def test_positive_near_obstacle(self):
  rgb,rad,ego,clock,d=self.args
  out=self.producer.observe(rgb,replace(rad,detections=(RadarDetection(.5,0.,0.,0.),)),ego,clock,d)
  self.assertEqual('RISK',out['details']['status']);self.assertFalse(out['corridor'].free_space)
 def test_existing_pipeline_optional_hook_and_no_reused_color(self):
  p=FrontPipeline.__new__(FrontPipeline);p.restart_observer=None
  self.assertEqual({},p._restart_detail(*self.args))
  p.restart_observer=self.producer
  out=p._restart_detail(*self.args)
  self.assertEqual(116743,out['restart_observation']['frame'])
  self.assertFalse(p.restart_observation['corridor'].free_space)
if __name__=='__main__':unittest.main()
