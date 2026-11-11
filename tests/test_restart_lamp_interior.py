"""R84 lamp geometry regression; actual stored RGB, no new inference or RPC."""
import unittest,json,zlib,hashlib
from pathlib import Path
from types import SimpleNamespace as NS
from dataclasses import replace
from autonomy.adapters.restart_observations import lamp_interior_roi
from autonomy.m3_signal import observe_signal,projected_roi,SignalRegion,ColorPolicy
from autonomy.m3_signal_shadow import camera_points
from autonomy.m3_raw import FrontSensorConfig,SensorMount,RgbSpec,FrontRgbPacket
from autonomy.sensor_contract import SimulationClock
from autonomy.types import Stamp,Source,Point,Signal
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'results/m4/m4sr-live3-c706cc96f62e4a0484037a6d3c24cb49'

class LampInteriorTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.rows={v['clock']['frame']:v for v in map(json.loads,(RAW/'sensors/front-observations.jsonl').read_text().splitlines())}
  cls.poses={v['clock']['frame']:v['detail']['ego_estimate']['ego'] for v in map(json.loads,(RAW/'sensors/commands.jsonl').read_text().splitlines()) if v.get('detail',{}).get('ego_estimate')}
  cls.vertices=json.loads((RAW/'sensors/depth-calibration.json').read_bytes())['lamp_vertices']
  s=next(s for s in json.loads((RAW/'sensors/sensor-ownership.json').read_bytes())['sensors'] if s['kind']=='rgb');a=s['attributes']
  cls.camera=FrontSensorConfig(f"{RAW.name}-rgb-{s['id']}",str(s['id']),'sensor.camera.rgb','ego112',SensorMount(tuple(s['mount_xyz']),(0.,0.,0.)),0.,RgbSpec(int(a['image_size_x']),int(a['image_size_y']),float(a['fov'])))
  h=json.loads((ROOT/'config/m3_signal_hsv_temporary.json').read_bytes())
  cls.policy=ColorPolicy(tuple((Signal[k],*v) for k,v in h['hue_bands'].items()),h['min_saturation'],h['min_value'],h['minimum_pixels'],h['minimum_fraction'])
 def args(self,f):
  row=self.rows[f];e=self.poses[f];t=row['clock']['timestamp_s'];stamp=Stamp(Source.SENSOR,t,f,True)
  ego=NS(position=Point(**e['position']),yaw_rad=e['yaw_rad'],stamp=stamp)
  b=zlib.decompress((RAW/'sensors'/row['rgb_raw_file']).read_bytes());self.assertEqual(row['rgb_sha256'],hashlib.sha256(b).hexdigest())
  packet=FrontRgbPacket(self.camera.sensor_id,self.camera.reference,stamp,0.,1280,720,90.,'BGRA8',b,None)
  return packet,ego,SimulationClock(t,f)
 def classify(self,f,*,old=False,payload=None):
  packet,ego,clock=self.args(f)
  if payload is not None:packet=replace(packet,payload=payload)
  roi=projected_roi(camera_points(self.vertices,ego,self.camera.mounting.translation_m),self.camera.spec) if old else lamp_interior_roi(self.vertices,ego,self.camera)
  return observe_signal(packet,self.camera,SignalRegion(True,True,roi,9.,clock.frame,clock.timestamp_s),clock,self.policy,max_age_s=.1),roi
 def test_actual_background_red_reproduction_and_geometry_fix(self):
  old,outer=self.classify(117913,old=True);new,inner=self.classify(117913)
  self.assertEqual(Signal.UNKNOWN,old.observation.state);self.assertEqual(dict(old.color_counts)['red'],7)
  self.assertEqual(Signal.GREEN,new.observation.state);self.assertEqual(dict(new.color_counts)['red'],0)
  self.assertEqual((726,320,733,363),inner)
  self.assertTrue(outer[0]<inner[0]<inner[2]<outer[2])
 def test_actual_red_and_green_sequence_no_temporal_reuse(self):
  self.assertEqual(Signal.RED,self.classify(117905)[0].observation.state)
  for f in range(117906,117940):self.assertEqual(Signal.GREEN,self.classify(f)[0].observation.state,f)
 def test_dark_and_two_lit_colors_remain_unknown(self):
  p,e,c=self.args(117913);b=bytearray(len(p.payload));roi=lamp_interior_roi(self.vertices,e,self.camera)
  self.assertEqual(Signal.UNKNOWN,self.classify(117913,payload=bytes(b))[0].observation.state)
  for y in range(roi[1],roi[3]):
   for x in range(roi[0],roi[2]):b[4*(y*1280+x):4*(y*1280+x)+4]=bytes((0,0,255,255) if y<(roi[1]+roi[3])//2 else (0,255,0,255))
  self.assertEqual(Signal.UNKNOWN,self.classify(117913,payload=bytes(b))[0].observation.state)
 def test_bad_geometry_and_stale_image_never_green(self):
  p,e,c=self.args(117913)
  self.assertIsNone(lamp_interior_roi([(-100.,0.,0.)]*8,e,self.camera))
  v=observe_signal(replace(p,stamp=replace(p.stamp,timestamp_s=c.timestamp_s-.2)),self.camera,SignalRegion(True,True,(726,320,733,363),9.,c.frame,c.timestamp_s),c,self.policy,max_age_s=.1)
  self.assertNotEqual(Signal.GREEN,v.observation.state)

if __name__=='__main__':unittest.main()
