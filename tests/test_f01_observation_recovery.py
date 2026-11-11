"""Saved actual inputs and changed sensor boundary; never starts CARLA/DDS."""
import sys,json,hashlib,zlib,math,unittest,types
from pathlib import Path
from dataclasses import replace,asdict
from unittest.mock import patch
from types import SimpleNamespace as NS
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/analysis/2026-11-10-f01-observation-fix'
RUN=ROOT/'results/m4/m4sr-live3-b72c88deedc7499380155eba410cb7c2'
from autonomy.ros2_contract import decode_scenario_request,encode_scenario_request,ScenarioBinding,_scenario_value
from autonomy.scenario_pedestrian_resume import load
from autonomy.adapters.pedestrian_clearance import ClearanceProducer,normalize_persons
from autonomy.adapters.restart_depth import DepthCorridor,DepthFrame,decode
from autonomy.adapters.conflict_observations import ConflictObservationAdapter
from autonomy.scenario_conflict import make_packet
from autonomy.m3_vehicle_detection import VehicleShadowResult,RawDetection,CameraMeasurement,DetectorMetadata,DetectionDiagnostics
from autonomy.m3_raw import FrontRgbPacket,FrontSensorConfig,SensorMount,RgbSpec,RadarSpec,FrontRadarPacket
from autonomy.sensor_contract import MeasurementOrigin
import test_f01_resume20 as scene

def saved():
    rows={}
    for line in (RUN/'sensors/front-observations.jsonl').read_text(encoding='utf8').splitlines():
        row=json.loads(line);f=row['clock']['frame']
        if 114191<=f<=114209:rows[f]=row
    doc=json.loads((RUN/'ros2-core/result.json').read_text(encoding='utf8'))
    reqs={}
    for e in doc['events']:
        if e['event']!='receive':continue
        w=json.loads(e['wire'])
        if w.get('kind')!='request':continue
        f=w['payload']['clock']['frame']
        if f in rows:reqs[f]=decode_scenario_request(e['wire'],ScenarioBinding(**w['payload']['binding']))
    return rows,reqs

class RecoveryTests(unittest.TestCase):
    def test_saved_before_after_and_exact_capacity(self):
        rows,reqs=saved();self.assertEqual(19,len(reqs))
        plan=load(ROOT);oldconfig=json.loads((OUT/'remote_pedestrian_resume20_v1.json.before').read_text())
        plan=replace(plan,config={**plan.config,**oldconfig})
        calibration=json.loads((RUN/'sensors/depth-calibration-verified.json').read_text())
        first=reqs[min(reqs)];row=rows[min(reqs)];origin=row['producer']['detection']['origin']
        camera=FrontSensorConfig(origin['config_reference'],origin['sensor_id'],'sensor.camera.rgb','112',SensorMount((1.5,0.,2.),(0.,0.,0.)),0.,RgbSpec(1280,720,90.))
        rr=row['radar_raw'];radar=FrontSensorConfig(rr['config_reference'],rr['sensor_id'],'sensor.other.radar','112',SensorMount((2.539901828765869,0.,.8),(0.,0.,0.)),0.,RadarSpec(30.,10.,60.,1500))
        namespace={'__name__':'autonomy.adapters._saved_clearance','__package__':'autonomy.adapters'}
        exec(compile((OUT/'pedestrian_clearance.py.before').read_bytes(),'saved-operating-clearance.py','exec'),namespace)
        old=namespace['ClearanceProducer'](plan,first.binding,camera,DepthCorridor(plan.config,calibration))
        new=ClearanceProducer(plan,first.binding,camera,DepthCorridor(plan.config,calibration))
        adapter=ConflictObservationAdapter(camera,radar,zones={'crossing':first.pedestrian.zone,'pedestrian':first.pedestrian.zone},bounded_wire=True,geometry_evidence=plan.config['f01']['sha256'])
        report=[]
        for f,req in reqs.items():
            row=rows[f];raw=zlib.decompress((RUN/'sensors'/row['rgb_raw_file']).read_bytes());depth=(RUN/'sensors'/row['depth']['raw_file']).read_bytes()
            self.assertEqual(row['rgb_sha256'],hashlib.sha256(raw).hexdigest());self.assertEqual(row['depth']['sha256'],hashlib.sha256(depth).hexdigest())
            dr=row['producer']['detection']
            detection=VehicleShadowResult(dr['status'],dr['failure_reason'],_scenario_value(dr['origin'],CameraMeasurement,wire=True),DetectorMetadata(**dr['backend']),dr['policy_reference'],(),tuple(RawDetection(tuple(v['bbox_xyxy_px']),v['raw_label'],v['confidence'],v['raw_class_id']) for v in dr['raw_detections']),DetectionDiagnostics(len(dr['raw_detections'])))
            rgb=FrontRgbPacket(camera.sensor_id,camera.reference,req.clearance.rgb.stamp,0.,1280,720,90.,'BGRA8',raw)
            frame=DepthFrame(req.clearance.depth,960,720,90.,depth,tuple(row['depth']['transform']))
            before=old.observe(frame,rgb,detection,req.estimate,req.clock,req.pedestrian)
            after=new.observe(frame,rgb,detection,req.estimate,req.clock,req.pedestrian)
            self.assertEqual(before.reason,req.clearance.reason)
            self.assertEqual(0.,before.visible_distance_m);self.assertEqual(0.,after.visible_distance_m) # real blind space MUST remain unknown
            selected,normalization=normalize_persons(detection)
            adapter.collect(selected,_scenario_value(row['radar_raw'],FrontRadarPacket,wire=True),req.estimate,req.clock)
            packet=make_packet(req.binding,plan.config['f01'],adapter.last_evidence,row['rgb_sha256'])
            decoded=decode_scenario_request(encode_scenario_request(replace(req,pedestrian=packet,clearance=after)),req.binding)
            self.assertEqual(after,decoded.clearance);self.assertFalse(normalization['overflow'])
            self.assertNotEqual('PERSON_CAPACITY_UNKNOWN',after.reason)
            if f==114209:self.assertEqual('RISK',req.pedestrian.evidence[1].status);self.assertEqual('UNKNOWN',packet.evidence[1].status)
            report.append(dict(frame=f,normalization=normalization,old_clearance=asdict(before),new_clearance=asdict(after),
                old_risk=req.pedestrian.evidence[1].status,new_risk=packet.evidence[1].status,depth=new.detail,
                wire_objects_before=len(req.pedestrian.evidence[1].objects),wire_objects_after=len(packet.evidence[1].objects),
                old_surface_normalization=row['producer']['conflict_observations']['pedestrian']['normalization']))
        (OUT/'actual-replay.json').write_text(json.dumps(report,indent=2),encoding='utf8')
        base=replace(detection,raw_detections=(RawDetection((10.,10.,20.,40.),'person',.9,1),)*40)
        _,n=normalize_persons(base);self.assertEqual(1,n['eligible_unique_count']);self.assertEqual(39,len(n['excluded']))
        for count in (32,33,100):
            _,n=normalize_persons(replace(base,raw_detections=tuple(RawDetection((float(i),10.,float(i+2),40.),'person',.9,1) for i in range(count))))
            self.assertEqual(count,n['eligible_unique_count']);self.assertEqual(count>32,n['overflow'])

    def test_new_mount_first_request_with_actual_hood_occlusion_model(self):
        with hood_scene():
            r=scene.rig('hood-mount')
            try:
                for _ in range(6):r.step()
                self.assertIsNone(r.loop.termination.request)
                self.assertGreater(r.loop.lease.clearance_input.visible_distance_m,12.)
                self.assertGreater(r.raw.ego.commands[-1].throttle,0.)
                self.assertEqual(r.boundary.normal_requests,len(r.controller_calls))
                result=dict(depth=r.loop.lease.clearance_producer.detail,normal=r.boundary.normal_requests,
                    controller=len(r.controller_calls),readbacks=r.boundary.normal_confirmations,ack=len(r.phase.link.records),terminal=scene.obs.stop(r))
            finally:r.close()
        result['cleanup']=r.cleanup;(OUT/'new-mount-first.json').write_text(json.dumps(result,indent=2,default=str))

    def test_changed_mount_clutter_to_destination_operating_flow(self):
        rows,_=saved();dr=rows[114203]['producer']['detection']['raw_detections']
        clutter=tuple(RawDetection(tuple(d['bbox_xyxy_px']),d['raw_label'],d['confidence'],d['raw_class_id']) for d in dr if d['raw_label']=='person')
        original=scene.Backend.detect
        def detect(backend,image,**kwargs):
            result=original(backend,image,**kwargs)
            # Reuse actual collection clutter throughout; the independent scene
            # renderer supplies the moving person's new sensor observations.
            return replace(result,detections=clutter+result.detections) if hasattr(result,'detections') else replace(result,raw_detections=clutter+result.raw_detections)
        with hood_scene(),patch.object(scene,'OUT',OUT),patch.object(scene.Backend,'detect',detect):
            scene.ResumeTests('test_command_driven_cross_stop_clear_resume_destination').test_command_driven_cross_stop_clear_resume_destination()

    def test_changed_selection_loss_ambiguity_reentry_and_other_stops(self):
        with hood_scene(),patch.object(scene,'OUT',OUT):
            scene.ResumeTests('test_loss_ambiguity_occlusion_clearance_and_reentry').test_loss_ambiguity_occlusion_clearance_and_reentry()

    def test_true_capacity_fault_still_blocks_after_loss(self):
        with hood_scene(),patch.object(scene,'OUT',OUT):
            scene.ResumeTests('test_new_profile_capacity_stop_and_loss_never_release').test_new_profile_capacity_stop_and_loss_never_release()

    def test_changed_sensor_lineage_and_fault_cleanup(self):
        with hood_scene(),patch.object(scene,'OUT',OUT):
            scene.ResumeTests('test_strict_clearance_lineage_and_fault_cleanup').test_strict_clearance_lineage_and_fault_cleanup()

    def test_saved_wire_core_controller_before_after(self):
        import ast
        import autonomy.pedestrian_resume as policy
        from autonomy.adapters.scenario_bridge import ScenarioCoreBridge
        rows,reqs=saved();proofs={v['frame']:v for v in json.loads((OUT/'actual-replay.json').read_text())}
        plan=load(ROOT);plan=replace(plan,binding=reqs[min(reqs)].endpoint)
        node=next(n for n in ast.parse((OUT/'pedestrian_resume.py.before').read_text()).body if isinstance(n,ast.ClassDef) and n.name=='PedestrianObservedResume')
        ns=dict(vars(policy));exec(compile(ast.Module(body=[node],type_ignores=[]),'saved-policy.py','exec'),ns)
        oldclass=ns['PedestrianObservedResume'];currentclass=policy.PedestrianObservedResume
        first=rows[min(reqs)];origin=first['producer']['detection']['origin'];rr=first['radar_raw']
        camera=FrontSensorConfig(origin['config_reference'],origin['sensor_id'],'sensor.camera.rgb','112',SensorMount((1.5,0.,2.),(0.,0.,0.)),0.,RgbSpec(1280,720,90.))
        radar=FrontSensorConfig(rr['config_reference'],rr['sensor_id'],'sensor.other.radar','112',SensorMount((2.539901828765869,0.,.8),(0.,0.,0.)),0.,RadarSpec(30.,10.,60.,1500))
        adapter=ConflictObservationAdapter(camera,radar,zones={'crossing':reqs[min(reqs)].pedestrian.zone,'pedestrian':reqs[min(reqs)].pedestrian.zone},bounded_wire=True,geometry_evidence=plan.config['f01']['sha256'])
        output=[]
        for version in ('before','after'):
            core=ScenarioCoreBridge(plan.route,wheelbase_m=plan.config['wheelbase_m'],max_steer_rad=plan.config['max_steer_rad'],requested_speed_mps=20/3.6,prepared_route=plan)
            calls=[];original=core.follow.controller.step
            def step(ego,target,dt):calls.append(ego.stamp.frame);return original(ego,target,dt)
            core.follow.controller.step=step;core.start()
            with patch.object(policy,'PedestrianObservedResume',oldclass if version=='before' else currentclass):
                for f,request in reqs.items():
                    if version=='after':
                        dr=rows[f]['producer']['detection']
                        detection=VehicleShadowResult(dr['status'],dr['failure_reason'],_scenario_value(dr['origin'],CameraMeasurement,wire=True),DetectorMetadata(**dr['backend']),dr['policy_reference'],(),tuple(RawDetection(tuple(v['bbox_xyxy_px']),v['raw_label'],v['confidence'],v['raw_class_id']) for v in dr['raw_detections']),DetectionDiagnostics(len(dr['raw_detections'])))
                        selected,_=normalize_persons(detection)
                        adapter.collect(selected,_scenario_value(rows[f]['radar_raw'],FrontRadarPacket,wire=True),request.estimate,request.clock)
                        packet=make_packet(request.binding,plan.config['f01'],adapter.last_evidence,rows[f]['rgb_sha256'])
                        clearance=_scenario_value(proofs[f]['new_clearance'],policy.PedestrianClearance,wire=True)
                        request=replace(request,pedestrian=packet,clearance=clearance)
                    request=decode_scenario_request(encode_scenario_request(request),request.binding)
                    command,detail=core.observe(request.estimate,request.selection,request.clock,endpoint=request.endpoint,pedestrian=request.pedestrian,clearance=request.clearance)
                    self.assertEqual('RUNNING',detail['state'],detail)
                    self.assertEqual((0.,1.),(command.throttle,command.brake))
                    output.append(dict(version=version,frame=f,command=asdict(command),target=detail['target'],policy=detail['pedestrian_stop']))
                self.assertEqual(list(reqs),calls)
                self.assertEqual(version=='before',core.pedestrian_owner.risk_seen)
                self.assertIsNone(core.pedestrian_owner.fault)
            self.assertEqual([],core.close()['sensor_cleanup_errors'])
        (OUT/'actual-wire-core-comparison.json').write_text(json.dumps(output,indent=2,default=str))

    def test_legacy_collector_selection_remains_opt_in(self):
        from autonomy.adapters.scenario_sensors import FrontPipeline
        rows,reqs=saved();row=rows[114209];req=reqs[114209];plan=load(ROOT)
        dr=row['producer']['detection'];o=dr['origin'];rr=row['radar_raw']
        camera=FrontSensorConfig(o['config_reference'],o['sensor_id'],'sensor.camera.rgb','112',SensorMount((1.5,0.,2.),(0.,0.,0.)),0.,RgbSpec(1280,720,90.))
        radar=FrontSensorConfig(rr['config_reference'],rr['sensor_id'],'sensor.other.radar','112',SensorMount((2.539901828765869,0.,.8),(0.,0.,0.)),0.,RadarSpec(30.,10.,60.,1500))
        detection=VehicleShadowResult(dr['status'],dr['failure_reason'],_scenario_value(o,CameraMeasurement,wire=True),DetectorMetadata(**dr['backend']),dr['policy_reference'],(),tuple(RawDetection(tuple(v['bbox_xyxy_px']),v['raw_label'],v['confidence'],v['raw_class_id']) for v in dr['raw_detections']),DetectionDiagnostics(len(dr['raw_detections'])))
        for enabled,expected in ((False,'RISK'),(True,'UNKNOWN')):
            collector=FrontPipeline.__new__(FrontPipeline)
            collector.conflict_observer=ConflictObservationAdapter(camera,radar,zones={'crossing':req.pedestrian.zone,'pedestrian':req.pedestrian.zone},bounded_wire=True,geometry_evidence=plan.config['f01']['sha256'])
            collector.conflict_config=plan.config['f01'];collector.conflict_binding=req.binding;collector.resume_person_selection=enabled
            rgb=NS(payload=zlib.decompress((RUN/'sensors'/row['rgb_raw_file']).read_bytes()))
            detail=collector._conflict_detail(detection,_scenario_value(rr,FrontRadarPacket,wire=True),req.estimate,req.clock,rgb)
            self.assertEqual(expected,collector.conflict_packet.evidence[1].status)
            self.assertEqual(enabled,'person_normalization' in detail)


class hood_scene:
    """External ray renderer includes own body (missing in the old synthetic flow)."""
    def __enter__(self):
        original=scene.Scene.render
        def render(s):
            payload=original(s);c=s.plan.config;depth=decode(payload,c['depth_width'],c['depth_height'])
            # Conservative enclosing own-body box from saved static calibration.
            lo=np.array([-2.45248,-.91836,.0037064]);hi=np.array([2.439902,.918361,1.493984])
            with np.errstate(divide='ignore',invalid='ignore'):
                a=(lo-s.mount)/s.rays;b=(hi-s.mount)/s.rays
                near=np.minimum(a,b).max(axis=2);far=np.maximum(a,b).min(axis=2)
            hit=(near>0)&(far>=near);depth=np.minimum(depth,np.where(hit,near,1000.))
            value=np.rint(np.clip(depth,0,1000)/1000*16777215).astype(np.uint32)
            return np.stack(((value>>16)&255,(value>>8)&255,value&255,np.full_like(value,255)),axis=-1).astype(np.uint8).tobytes()
        self.patch=patch.object(scene.Scene,'render',render);self.patch.start();return self
    def __exit__(self,*args):self.patch.stop()

if __name__=='__main__':unittest.main()
