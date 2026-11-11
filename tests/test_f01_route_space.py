"""Focused stored-depth and moving forward-volume boundary, no live resources."""
import json,sys,math,zlib,hashlib,unittest
from pathlib import Path
from dataclasses import replace,asdict
from unittest.mock import patch
import numpy as np
from autonomy.scenario_pedestrian_resume import load
from autonomy.adapters.restart_depth import DepthCorridor,DepthFrame,decode
from autonomy.adapters.pedestrian_clearance import ClearanceProducer
from autonomy.ros2_contract import decode_scenario_request,encode_scenario_request,ScenarioBinding,_scenario_value
from autonomy.m3_vehicle_detection import VehicleShadowResult,RawDetection,CameraMeasurement,DetectorMetadata,DetectionDiagnostics
from autonomy.m3_raw import FrontRgbPacket,FrontSensorConfig,SensorMount,RgbSpec
import test_f01_resume20 as scene
from test_f01_observation_recovery import hood_scene
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/analysis/2026-11-10-f01-route-space'
RUN=ROOT/'results/m4/m4sr-live3-6075b106a94e44338b65035ed2f03dae'
FRAMES=[116508,116528,116548,116568,116588,116608,116648]

def inputs():
    rows={r['clock']['frame']:r for r in map(json.loads,(RUN/'sensors/front-observations.jsonl').read_text().splitlines())}
    reqs={}
    for e in json.loads((RUN/'ros2-core/result.json').read_text())['events']:
        if e['event']!='receive':continue
        w=json.loads(e['wire'])
        if w.get('kind')=='request':
            r=decode_scenario_request(e['wire'],ScenarioBinding(**w['payload']['binding']));reqs[r.clock.frame]=r
    return rows,reqs

class Canopy:
    """Synthetic world-fixed high return; NOT a reconstruction of unseen space."""
    def __enter__(self):
        original=scene.Scene.render
        def render(s):
            raw=original(s);c=s.plan.config;d=decode(raw,c['depth_width'],c['depth_height'])
            # Measurements at the failed boundary were roughly x=51.5m world
            # progress, y=.9..1.1m, z=2.5m. Finite box is a model assumption.
            lo=np.array([51.4-s.progress,.85,2.50]);hi=np.array([54.-s.progress,3.,5.])
            if getattr(s,'low_obstacle',False):lo=np.array([3.5,-1.,0.]);hi=np.array([4.5,1.,1.4])
            with np.errstate(divide='ignore',invalid='ignore'):
                a=(lo-s.mount)/s.rays;b=(hi-s.mount)/s.rays
                near=np.minimum(a,b).max(axis=2);far=np.maximum(a,b).min(axis=2)
            hit=(near>0)&(far>=near);d=np.minimum(d,np.where(hit,near,1000.))
            if s.depth_invalid:d[:]=1000.
            n=np.rint(np.clip(d,0,1000)/1000*16777215).astype(np.uint32)
            return np.stack(((n>>16)&255,(n>>8)&255,n&255,np.full_like(n,255)),axis=-1).astype(np.uint8).tobytes()
        self.p=patch.object(scene.Scene,'render',render);self.p.start();return self
    def __exit__(self,*a):self.p.stop()

class RouteSpaceTests(unittest.TestCase):
    def test_saved_same_input_and_remote_state(self):
        rows,reqs=inputs();plan=load(ROOT)
        oldplan=replace(plan,config={**plan.config,'depth_xyz':[2.54,0.,4.],'depth_fov':120.})
        calibration=json.loads((RUN/'sensors/depth-calibration-verified.json').read_text())
        first=rows[min(reqs)];o=first['producer']['detection']['origin']
        camera=FrontSensorConfig(o['config_reference'],o['sensor_id'],'sensor.camera.rgb','112',SensorMount((1.5,0.,2.),(0.,0.,0.)),0.,RgbSpec(1280,720,90.))
        ns={'__name__':'autonomy.adapters._saved_route_space','__package__':'autonomy.adapters'}
        exec(compile((OUT/'pedestrian_clearance.py.before').read_bytes(),'saved-route-space.py','exec'),ns)
        result=[];updated={}
        # Include already successful body/risk/release frames as direct influence
        # checks. Actual new camera images do not exist and are never invented.
        selected=FRAMES+[116168,116256,116288,116408,116428]
        for target in sorted(selected):
            old=ns['ClearanceProducer'](oldplan,reqs[target].binding,camera,DepthCorridor(oldplan.config,calibration))
            new=ClearanceProducer(oldplan,reqs[target].binding,camera,DepthCorridor(oldplan.config,calibration))
            for f in range(target-2,target+1):
                r=rows[f];req=reqs[f];dr=r['producer']['detection']
                raw=zlib.decompress((RUN/'sensors'/r['rgb_raw_file']).read_bytes());depth=(RUN/'sensors'/r['depth']['raw_file']).read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(),r['rgb_sha256']);self.assertEqual(hashlib.sha256(depth).hexdigest(),r['depth']['sha256'])
                detection=VehicleShadowResult(dr['status'],dr['failure_reason'],_scenario_value(dr['origin'],CameraMeasurement,wire=True),DetectorMetadata(**dr['backend']),dr['policy_reference'],(),tuple(RawDetection(tuple(v['bbox_xyxy_px']),v['raw_label'],v['confidence'],v['raw_class_id']) for v in dr['raw_detections']),DetectionDiagnostics(len(dr['raw_detections'])))
                rgb=FrontRgbPacket(camera.sensor_id,camera.reference,req.clearance.rgb.stamp,0.,1280,720,90.,'BGRA8',raw)
                frame=DepthFrame(req.clearance.depth,960,720,120.,depth,tuple(r['depth']['transform']))
                before=old.observe(frame,rgb,detection,req.estimate,req.clock,req.pedestrian)
                after=new.observe(frame,rgb,detection,req.estimate,req.clock,req.pedestrian)
            self.assertAlmostEqual(before.visible_distance_m,req.clearance.visible_distance_m)
            self.assertEqual((before.reason,before.body_lateral_min_m,before.body_lateral_max_m),(after.reason,after.body_lateral_min_m,after.body_lateral_max_m))
            updated[target]=after
            result.append(dict(frame=target,progress=after.progress_m,crossing_distance=44-after.progress_m,
                before_visible=before.visible_distance_m,after_same_image_visible=after.visible_distance_m,
                new_camera='NOT_AVAILABLE_IN_SAVED_INPUT',old_detail=old.detail,new_detail=new.detail))
        self.assertEqual(2.,next(x for x in result if x['frame']==116648)['before_visible'])
        self.assertLess(updated[116648].visible_distance_m,4.) # cannot unocclude old camera data
        from autonomy.adapters.scenario_bridge import ScenarioCoreBridge
        coreout=[]
        for version in ('before','after'):
            bound=replace(plan,binding=reqs[min(reqs)].endpoint)
            core=ScenarioCoreBridge(bound.route,wheelbase_m=bound.config['wheelbase_m'],max_steer_rad=bound.config['max_steer_rad'],requested_speed_mps=20/3.6,prepared_route=bound)
            core.start();calls=[];step=core.follow.controller.step
            def wrapped(ego,target,dt):calls.append(ego.stamp.frame);return step(ego,target,dt)
            core.follow.controller.step=wrapped
            try:
                # Replay only the state-building prefix needed for comparison,
                # not the actual SR/World run or a new physical test.
                for f,req in reqs.items():
                    if f>max(FRAMES):break
                    if version=='after' and f in updated:req=replace(req,clearance=updated[f])
                    req=decode_scenario_request(encode_scenario_request(req),req.binding)
                    cmd,detail=core.observe(req.estimate,req.selection,req.clock,endpoint=req.endpoint,pedestrian=req.pedestrian,clearance=req.clearance)
                    self.assertEqual('RUNNING',detail['state'])
                    if f in selected:coreout.append(dict(frame=f,version=version,target=detail['target'],policy=detail['pedestrian_stop'],command=asdict(cmd)))
                self.assertEqual(len(calls),len(set(calls)));self.assertTrue(core.pedestrian_owner.released)
            finally:self.assertEqual([],core.close()['sensor_cleanup_errors'])
        (OUT/'saved-comparison.json').write_text(json.dumps(dict(frames=result,core=coreout,scope='SAME_ACTUAL_INPUT; NEW_CAMERA_NOT_MEASURED'),indent=2,default=str))

    def test_new_view_obstruction_invalid_and_normal_binding(self):
        reports=[]
        with hood_scene(),Canopy():
            r=scene.rig('route-space-obstructions')
            try:
                for _ in range(5):r.step()
                self.assertGreater(r.loop.lease.clearance_input.visible_distance_m,12.)
                self.assertGreater(r.raw.ego.commands[-1].throttle,0.)
                for name,field,value in [('occupied','low_obstacle',True),('invalid','depth_invalid',True)]:
                    setattr(r.raw,field,value)
                    for _ in range(3):r.step()
                    self.assertEqual(0.,r.boundary.debug_observe.confirmed_control['final_target_mps'])
                    self.assertEqual(0.,r.raw.ego.commands[-1].throttle)
                    reports.append(dict(case=name,depth=r.loop.lease.clearance_producer.detail))
                    setattr(r.raw,field,False)
                terminal=scene.obs.stop(r);self.assertTrue(terminal['brake_confirmed'])
            finally:r.close()
        (OUT/'obstruction-check.json').write_text(json.dumps(dict(cases=reports,terminal=terminal,cleanup=r.cleanup),indent=2,default=str))

    def test_new_view_command_driven_under_canopy_to_destination(self):
        # Changed high-occluder geometry is the test, not an unconditional rerun
        # of the previous flat unobstructed 563-cycle evidence.
        with hood_scene(),Canopy(),patch.object(scene,'OUT',OUT):
            scene.ResumeTests('test_command_driven_cross_stop_clear_resume_destination').test_command_driven_cross_stop_clear_resume_destination()

if __name__=='__main__':unittest.main()
