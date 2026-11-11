"""Borrowed ScenarioRunner ego, owned sensors only. No tick or actuation API."""
from dataclasses import asdict, replace
import hashlib
import math
import json
from pathlib import Path
import queue
import time
import zlib
from types import SimpleNamespace

from .m2_control_adapter import ControlTap
from .m3_front_adapter import front_specs
from ..localization import SensorEgoProvider, TimingPolicy
from ..sensor_coordinates import MapGeoReference, PlanarMount, PROFILE
from ..shadow_profiles import attributes
from ..sensor_contract import MeasurementOrigin, SimulationClock
from ..sensor_binding import (SensorLeaseIdentity, RuntimeSensorBinding,
                              BoundSensorPacket, bind_front_config, unwrap_sensor_packet)
from ..types import Source, Stamp
from ..m3_raw import FrontSensorConfig, SensorMount, RgbSpec, RadarSpec
from ..m3_sensor_bridge import extract_packet
from ..m3_shadow_collector import HistoryPolicy
from ..m3_radar_startup import RadarStartupCollector
from ..m3_radar_camera import RadarCameraShadow
from ..m3_vehicle_detection import CandidatePolicy, detect_candidates
from ..m3_sensor_lead import SensorLeadFrame, LeadCandidate, LeadPoint, select_lead
from .scenario_bridge import load_stationary_lead_bridge,load_stationary_lead_layout
from .scenario_lifecycle import LifecycleJournal


class FrontPipeline:
    """Reuse M3 packet/startup/association/selection; bounded synchronous handoff.

    backend is the existing DetectorBackend contract (may be a separate M3
    process). This class contains no ML imports and no GT/actor data input.
    Caller owns backend timeout and cleanup. Live latency remains NOT_RUN.
    """
    def __init__(self, session, configs, backend, route, corners, lane_half_width=2., *, conflict_observer=None, restart_observer=None, record_capacity=256):
        self.camera,self.radar=configs
        self.backend,self.route,self.corners=backend,route,corners
        self.lane_half_width=lane_half_width
        self.startup=RadarStartupCollector(session,*configs,HistoryPolicy(16,16,128,1280*720*4,256))
        self.association=RadarCameraShadow(session,*configs,record_capacity=record_capacity)
        self.policy=CandidatePolicy('B3B4-collection-0.05-NOT-production',
            tuple((n,'VEHICLE') for n in ('car','motorcycle','bus','truck')),.05,'RGB',1280*720*4,300)
        self.latest=None;self.count=0
        # Explicit future M3 opt-in only; all actual M4 callers keep None.
        self.conflict_observer=conflict_observer
        self.restart_observer=restart_observer
        self.restart_observation=None
        self.conflict_packet=None;self.conflict_binding=None;self.conflict_config=None

    def _conflict_detail(self, detection, radar, estimate, clock, rgb=None):
        if self.conflict_observer is None:return {}
        if detection is None:
            # Intentional stride2 skip: retain original RGB AND radar evidence.
            # Reuse never advances producer continuity or claims an object exit.
            return {'conflict_observations':{k:asdict(v) for k,v in self.conflict_observer.last_evidence.items()},
                    'conflict_reused':True}
        normalization={}
        if getattr(self,'resume_person_selection',False):
            from .pedestrian_clearance import normalize_persons
            detection,normalization=normalize_persons(detection)
        self.conflict_observer.collect(detection,radar,estimate,clock)
        if getattr(self,'conflict_binding',None) is not None:
            from ..scenario_conflict import make_packet
            current=make_packet(self.conflict_binding,self.conflict_config,
                self.conflict_observer.last_evidence,hashlib.sha256(rgb.payload).hexdigest())
            if getattr(self,'continuity_enabled',False):
                from ..scenario_continuity import make_moving_packet
                current=make_moving_packet(self.conflict_packet,current)
            self.conflict_packet=current
        return {'conflict_observations':{k:asdict(v) for k,v in self.conflict_observer.last_evidence.items()},
                **({'person_normalization':normalization} if normalization else {})}

    def update(self, rgb, radar, estimate, clock, *, phase_wait=None):
        if phase_wait:phase_wait.check()
        validity=self.startup.push(radar,clock=clock)
        self.association.retain(radar,validity.radar_velocity,clock=clock)
        self.startup.push(rgb,clock=clock)
        self.count+=1
        if estimate.status!='READY':return None,{'status':'EGO_INITIALIZING'}
        # First READY input is processed, then every other frame (existing stride2).
        if self.count % 2 and self.latest is not None and not getattr(self,'force_each_frame',False):
            restart_detail=self._restart_detail(rgb,radar,estimate,clock,None)
            return self.latest,{'status':'REUSED_ORIGINAL_OBSERVATION',**restart_detail,
                **self._conflict_detail(None,radar,estimate,clock)}
        backend=self.backend
        if phase_wait:
            # Only the wait-side API changes, never image/preprocessing/model.
            from .scenario_phase import PhaseDetectorWait
            backend=PhaseDetectorWait(backend,phase_wait)
        detection=detect_candidates(rgb,self.camera,backend,self.policy,clock=clock)
        self.current_detection=detection
        if phase_wait:phase_wait.check()
        if detection.status!='SUCCESS':raise RuntimeError('DETECTOR:'+str(detection.failure_reason))
        self.association.consume((SimpleNamespace(detection=detection,
            age_frames_at_publication=0,age_simulation_s_at_publication=0.),))
        row=self.association.records()[-1]
        camera=MeasurementOrigin(row['camera_sensor_id'],Stamp(Source.SENSOR,row['camera_timestamp_s'],row['camera_frame'],True))
        radar_origin=MeasurementOrigin(row['radar_sensor_id'],Stamp(Source.SENSOR,row['radar_timestamp_s'],row['radar_frame'],True))
        v=row['radar_velocity_validity']
        packet=SensorLeadFrame(camera,radar_origin,
            tuple(LeadCandidate(c['raw_detection_index'],'VEHICLE',c['confidence'],tuple(c['bbox_xyxy_px'])) for c in row['candidates']),
            tuple(LeadPoint(tuple(p['radar_local_xyz_m']),p['raw']['velocity_mps'],tuple(p['candidate_indices']),p['status']=='AMBIGUOUS') for p in row['points']),
            all(v.get(k) is True for k in ('startup_eligible','raw_packet_valid','raw_velocity_field_valid')) and v['stamp']['valid'] is True,
            row['reason'] if row['status']!='SUCCESS' else None)
        self.latest=select_lead(packet,estimate.ego,self.route,self.radar.mounting,self.corners,
            lane_half_width_m=self.lane_half_width,clock=clock,max_age_s=.25,minimum_support=6)
        return self.latest,{'association':row,'detection':asdict(detection),'selection':asdict(self.latest),
            **self._restart_detail(rgb,radar,estimate,clock,detection),
            **self._conflict_detail(detection,radar,estimate,clock,rgb)}

    def _restart_detail(self,rgb,radar,estimate,clock,detection):
        if self.restart_observer is None:return {}
        # Always use this frame's raw image/radar, never relabel stride2 boxes.
        self.restart_observation=self.restart_observer.observe(rgb,radar,estimate,clock,detection)
        return {'restart_observation':self.restart_observation['details']}


class BorrowedSensorLease:
    """Attach only to the already validated ego; teardown never destroys vehicles.

    Construction is a future live operation. Offline tests inject CARLA-shaped
    doubles; this module never constructs a Client or calls world.tick().
    """
    def __init__(self, world, ego, folder, *, carla_api, project_root, session_id, backend, prepared_route=None, signal_plan=None, moving_lead_plan=None):
        from ..scenario_endpoint import require_scope
        self.moving_lead_sha256=moving_lead_plan.sha256 if moving_lead_plan is not None else None
        if moving_lead_plan is not None:
            from ..scenario_moving_lead import require_scope
            phase=getattr(world,'phase_contract',None);require_scope(world,phase,moving_lead_plan)
            if prepared_route is not None or moving_lead_plan.signal_plan is not signal_plan:raise ValueError('MOVING_LEAD_SENSOR_SCOPE')
        from ..scenario_pedestrian import with_lead
        self.pedestrian_with_lead=with_lead(prepared_route)
        self.endpoint_binding=prepared_route.binding if prepared_route is not None else None
        from ..pedestrian_resume import PROFILE as RESUME_PROFILE
        self.resume20=prepared_route is not None and prepared_route.binding.profile==RESUME_PROFILE
        self.resume_prepared=prepared_route;self.clearance_input=None;self.clearance_producer=None
        self.signal_runtime_binding=None
        self.signal_plan=signal_plan;self.signal_input=None;self.signal_producer=None
        if signal_plan is not None:
            from ..scenario_signal_trial import require_plan
            require_plan(world,getattr(world,'phase_contract',None),prepared_route,signal_plan)
            if (prepared_route or moving_lead_plan) is None or signal_plan.route.points!=(prepared_route or moving_lead_plan).route.points:
                raise ValueError('SIGNAL_SENSOR_ROUTE_SCOPE')
        if prepared_route is not None:
            phase=getattr(world,'phase_contract',None)
            require_scope(world,phase,prepared_route);prepared_route.verify(world,phase.binding)
        self.world,self.ego,self.api=world,ego,carla_api
        self.session_id=session_id
        # A phase-enabled lease retains the existing complete wire binding.
        # Legacy local leases have no invented Run or configuration identity.
        self.sensor_identity=SensorLeaseIdentity(session_id,world.id,ego.id,
            getattr(getattr(world,'phase_contract',None),'binding',None))
        self.sensor_bindings={};self._bound_sensors=[]
        self.p1c=prepared_route is not None and prepared_route.binding.profile=='remote_route_signal_live10_v1'
        if signal_plan is not None:
            self.signal_runtime_binding=dict(session_id=session_id,world_id=world.id,ego_id=ego.id,
                plan_sha256=signal_plan.sha256,logical_ego_reference=signal_plan.camera.parent_ego_reference)
        self.folder=Path(folder);self.owned=[];self.errors=[];self.closed=False
        self.tap=None;self.stream=None;self.backend=backend
        self.front_queue=queue.Queue(maxsize=32);self.callback_error=None
        self.depth_enabled=False;self.local_permission=None
        self.driving=(getattr(getattr(getattr(world,'phase_contract',None),'guard',None),'profile',None)=='intersection_driving_v1')
        self.driving_observation=None;self.driving_path=None;self.driving_crossing=None
        self.callbacks={kind:{'count':0,'last':None} for kind in ('gnss','imu','rgb','radar')}
        self.lifecycle=LifecycleJournal(self.folder)
        snapshot=world.get_snapshot()
        self.start_clock=SimulationClock(snapshot.timestamp.elapsed_seconds,snapshot.frame)
        try:
            self._validate_lease_identity()
            road_map=world.get_map()
            geo=MapGeoReference.from_opendrive(road_map.to_opendrive(),map_id=road_map.name,projection=PROFILE)
            self.provider=SensorEgoProvider(geo,PlanarMount(),TimingPolicy(.1,.1))
            self.tap=ControlTap(self.folder/'localization',self.provider)
            corners=[(v.x,v.y,v.z) for v in ego.bounding_box.get_local_vertices()]
            specs=front_specs(corners)
            if self.driving:specs['radar'][1]['horizontal_fov']='90'
            self.sensor_manifest=[];configs=[]
            for kind,name in [('gnss','sensor.other.gnss'),('imu','sensor.other.imu'),('rgb','sensor.camera.rgb'),('radar','sensor.other.radar')]:
                xyz,attrs=((0.,0.,0.),attributes('N0',kind,2042)) if kind in ('gnss','imu') else specs[kind]
                bp=world.get_blueprint_library().find(name)
                for key,value in attrs.items():
                    if not bp.has_attribute(key):raise RuntimeError('UNSUPPORTED_SENSOR_ATTRIBUTE:'+key)
                    bp.set_attribute(key,value)
                sensor=world.spawn_actor(bp,carla_api.Transform(carla_api.Location(x=xyz[0],y=xyz[1],z=xyz[2])),attach_to=ego)
                self.owned.append(sensor)  # Register before checks/listen can fail.
                if sensor.parent is None or sensor.parent.id!=ego.id or sensor.type_id!=name:
                    raise RuntimeError('SENSOR_PARENT_MISMATCH')
                if (type(sensor.id) is not int or sensor.id<=0 or not sensor.is_alive
                        or sensor.get_world().id!=world.id or sensor.parent.get_world().id!=world.id
                        or len({s.id for s in self.owned})!=len(self.owned)):
                    raise ValueError('COMMON_SENSOR_IDENTITY_OR_DUPLICATE')
                for key,value in attrs.items():
                    if key not in sensor.attributes or abs(float(sensor.attributes[key])-float(value))>1e-6:
                        raise RuntimeError('ACTUAL_SENSOR_ATTRIBUTE_MISMATCH:'+key)
                self.sensor_manifest.append({'kind':kind,'id':sensor.id,'parent_id':ego.id,'attributes':dict(sensor.attributes),'mount_xyz':xyz})
                if kind in ('gnss','imu'):
                    self._listen_bound(sensor,kind)
                else:
                    cfg=FrontSensorConfig(f'{session_id}-{kind}-{sensor.id}',str(sensor.id),name,str(ego.id),
                        SensorMount(xyz,(0.,0.,0.)),0.,RgbSpec(1280,720,90.) if kind=='rgb' else RadarSpec(90. if self.driving else 30.,10.,60.,1500))
                    if signal_plan is not None and kind=='rgb':
                        if signal_plan is None or cfg.mounting!=signal_plan.camera.mounting or cfg.spec!=signal_plan.camera.spec or abs(max(v[0] for v in corners)-signal_plan.front_m)>.01:
                            raise ValueError('P1C_CAMERA_BODY_STATIC_BINDING' if self.p1c else 'SIGNAL_CAMERA_BODY_STATIC_BINDING')
                        # Keep the approved session-scoped logical camera ID for
                        # packet/ROI/wire consumers. Only its collector parent is
                        # bound to the verified physical Ego, like Radar. Never
                        # mutate/re-hash the static plan or invent a new sensor.
                        cfg=bind_front_config(cfg,signal_plan.camera,
                            logical_ego_reference=session_id+'-hero')
                        self.sensor_manifest[-1]['session_camera_binding']=dict(
                            **self.signal_runtime_binding,actual_sensor_id=sensor.id,
                            actual_parent_id=sensor.parent.id,packet_config=asdict(cfg),
                            static_camera_sha256=signal_plan.camera_sha256)
                    self.sensor_manifest[-1]['packet_config']=asdict(cfg)
                    configs.append(cfg)
                    self._listen_bound(sensor,kind,cfg)
            route=(moving_lead_plan.route if moving_lead_plan is not None else prepared_route.route if prepared_route is not None else
                   load_stationary_lead_layout(project_root,getattr(getattr(world,'phase_contract',None),'guard',None).profile)[1] if getattr(world,'phase_brake_mode',False)
                   else load_stationary_lead_bridge(project_root).follow.route)
            # Natural GREEN can arrive after the former 256 stride2 records
            # (~25.6 s). Match this opt-in's existing finite request budget;
            # freshness/history, detector stride and control deadlines stay fixed.
            capacity={}
            if self.p1c:
                from ..scenario_endpoint import LIVE_CYCLES
                capacity['record_capacity']=LIVE_CYCLES
                self.signal_runtime_binding['association_record_capacity']=LIVE_CYCLES
            elif prepared_route is not None and prepared_route.config.get('turn_profile'):
                # P1D's finite endpoint window also permits signal waiting.
                # Keep the existing history/stride; bound records by its tick budget.
                capacity['record_capacity']=math.ceil(prepared_route.config['window_s']/prepared_route.binding.dt_s)+1
                if self.signal_runtime_binding is not None:
                    self.signal_runtime_binding['association_record_capacity']=capacity['record_capacity']
            from .scenario_observation import from_phase
            if from_phase(getattr(world,'phase_contract',None)):
                # Explicit 60s debug observation; same bounded P1C/P1D mechanism.
                # No freshness, history, stride or inference-budget relaxation.
                capacity['record_capacity']=1201
            self.front=FrontPipeline(session_id,configs,backend,route,corners,**capacity)
            if signal_plan is not None:
                from ..scenario_signal import RouteSignalProducer
                expected=replace(signal_plan.camera,parent_ego_reference=str(ego.id))
                if configs[0]!=expected:raise ValueError('SIGNAL_ACTUAL_CAMERA_BINDING')
                self.signal_producer=RouteSignalProducer(signal_plan)
            if prepared_route is not None and prepared_route.config.get('f01'):
                from ..scenario_pedestrian import config
                from ..crossing_yield import ConflictZone
                from .conflict_observations import ConflictObservationAdapter
                cfg=config(prepared_route);phase=world.phase_contract;zone=ConflictZone(**cfg['zone'])
                self.front.conflict_observer=ConflictObservationAdapter(*configs,zones={'crossing':zone,'pedestrian':zone},max_age_s=.1,geometry_evidence=cfg['sha256'],bounded_wire=True)
                self.front.conflict_config=cfg;self.front.conflict_binding=phase.binding
                if self.resume20:
                    self.front.resume_person_selection=True
                    self.front.force_each_frame=True
                    self._setup_resume_depth(prepared_route)
            from ..scenario_conflict import PROFILE as CONFLICT_PROFILE,load_config
            phase=getattr(world,'phase_contract',None)
            if phase is not None and phase.guard.profile in (CONFLICT_PROFILE,'moving_crossing_stop_v1','intersection_crossing_stop_v1','intersection_ego_approach_yield_v1','intersection_local_depth_restart_v1'):
                from .conflict_observations import ConflictObservationAdapter
                from ..crossing_yield import ConflictZone
                cfg=load_config(project_root,'intersection_crossing_stop_v1' if phase.guard.profile in ('intersection_ego_approach_yield_v1','intersection_local_depth_restart_v1') else phase.guard.profile);zone=ConflictZone(**cfg['zone'])
                self.front.conflict_observer=ConflictObservationAdapter(*configs,
                    zones={'crossing':zone,'pedestrian':zone},max_age_s=cfg['max_age_s'],
                    geometry_evidence=cfg['sha256'])
                self.front.conflict_config=cfg;self.front.conflict_binding=phase.binding
                if self.resume20:
                    self.front.force_each_frame=True
                    self._setup_resume_depth(prepared_route)
                self.front.continuity_enabled=phase.guard.profile in ('moving_crossing_stop_v1','intersection_crossing_stop_v1','intersection_ego_approach_yield_v1','intersection_local_depth_restart_v1')
            if phase is not None and phase.guard.profile=='intersection_local_depth_restart_v1':
                self._setup_depth(project_root,session_id,configs)
            if self.driving:
                from ..scenario_driving import load,conflict_config
                from .conflict_observations import ConflictObservationAdapter
                from .intersection_object_tracks import BodyPrior,BoundedObjectProducer
                from ..crossing_yield import ConflictZone
                cfg=conflict_config(project_root);c=load(project_root);zone=ConflictZone(**cfg['zone'])
                self.front.conflict_observer=ConflictObservationAdapter(*configs,zones={'crossing':zone,'pedestrian':zone},
                    max_age_s=.1,geometry_evidence=cfg['sha256'])
                self.front.conflict_config=cfg;self.front.conflict_binding=phase.binding
                if self.resume20:
                    self.front.force_each_frame=True
                    self._setup_resume_depth(prepared_route)
                self.front.continuity_enabled=True
                self.driving_objects=BoundedObjectProducer(zone,BodyPrior(c['body_diameter_bound_m'],c['maximum_speed_mps'],.25,cfg['sha256']),
                    c['npc_route'],width=configs[0].spec.width,height=configs[0].spec.height)
                self.driving_route=route
                self._setup_depth(project_root,session_id,configs)
            (self.folder/'rgb').mkdir(exist_ok=False)
            self.stream=(self.folder/'front-observations.jsonl').open('x',encoding='utf8')
            (self.folder/'sensor-ownership.json').write_text(json.dumps({'session_id':session_id,'ego_id':ego.id,
                'world_id':world.id,'sensors':self.sensor_manifest,'signal_runtime_binding':self.signal_runtime_binding,
                'sensor_identity':asdict(self.sensor_identity),
                'tick_owner':'scenario_runner'},indent=2),encoding='utf8')
        except BaseException as exc:
            phase=getattr(world,'phase_contract',None)
            if phase is None or not phase.defer_failure(self,str(exc)):self.close()
            raise

    def _validate_lease_identity(self):
        phase=getattr(self.world,'phase_contract',None)
        try:
            self.sensor_identity.check(self.session_id,self.world.id,self.ego.id,
                                       getattr(phase,'binding',None))
        except ValueError as exc:
            raise RuntimeError(str(exc)) from exc
        if not self.ego.is_alive or self.ego.get_world().id!=self.sensor_identity.world_id:
            raise RuntimeError('COMMON_SENSOR_EGO_WORLD_IDENTITY')

    def _validate_sensor_bindings(self):
        # Owner-thread observation only. Callbacks never make Actor/World calls.
        self._validate_lease_identity()
        for sensor,binding in self._bound_sensors:
            parent=sensor.parent
            if (not sensor.is_alive or type(sensor.id) is not int or sensor.id!=binding.actor_id
                    or sensor.type_id!=binding.sensor_type or parent is None
                    or parent.id!=binding.identity.ego_id
                    or sensor.get_world().id!=binding.identity.world_id
                    or parent.get_world().id!=binding.identity.world_id):
                raise RuntimeError('COMMON_SENSOR_RUNTIME_IDENTITY_LOST:'+binding.kind)

    def _listen_bound(self,sensor,kind,config=None):
        binding=RuntimeSensorBinding(self.sensor_identity,kind,sensor.id,sensor.type_id,config)
        if kind in self.sensor_bindings:
            raise ValueError('COMMON_SENSOR_DUPLICATE_KIND:'+kind)
        self.sensor_bindings[kind]=binding
        self._bound_sensors.append((sensor,binding))
        self.sensor_manifest[-1]['runtime_binding']=asdict(binding)
        # Registration precedes listen: even a synchronous first callback sees
        # the exact same immutable binding as its collector and packet envelope.
        sensor.listen(lambda data,b=binding:self._bound_callback(b,data))

    def _bound_callback(self,binding,data):
        if self.closed:return
        try:
            if (self.sensor_bindings.get(binding.kind) is not binding
                    or binding.identity is not self.sensor_identity):
                raise ValueError('COMMON_SENSOR_CALLBACK_BINDING')
            if binding.kind in ('gnss','imu'):
                self._localization_callback(binding.kind,binding.actor_id,data)
            else:
                self._front_callback(binding.kind,binding.front_config,data)
        except Exception as exc:
            if self.callback_error is None:self.callback_error=type(exc).__name__+':'+str(exc)

    def _setup_resume_depth(self,prepared):
        from .restart_depth import DepthCorridor
        api=self.api;world=self.world;ego=self.ego;c=prepared.config
        bp=world.get_blueprint_library().find('sensor.camera.depth')
        attrs={'image_size_x':str(c['depth_width']),'image_size_y':str(c['depth_height']),
            'fov':str(c['depth_fov']),'sensor_tick':'0','lens_k':'0','lens_kcube':'0'}
        for k,v in attrs.items():bp.set_attribute(k,v)
        xyz=c['depth_xyz'];rot=c['depth_rotation']
        sensor=world.spawn_actor(bp,api.Transform(api.Location(x=xyz[0],y=xyz[1],z=xyz[2]),
            api.Rotation(pitch=rot[0],yaw=rot[1],roll=rot[2])),attach_to=ego)
        self.owned.append(sensor)
        if sensor.parent is None or sensor.parent.id!=ego.id or sensor.type_id!='sensor.camera.depth':raise RuntimeError('DEPTH_OWNER')
        if any(abs(float(sensor.attributes[k])-float(v))>1e-6 for k,v in attrs.items()):raise RuntimeError('DEPTH_INTRINSIC_READBACK')
        corners=[(v.x,v.y,v.z) for v in ego.bounding_box.get_local_vertices()]
        if max(v[0] for v in corners)>=2.45 or max(abs(v[1]) for v in corners)>=1.5:raise RuntimeError('DEPTH_SWEPT_FOOTPRINT_TOO_SMALL')
        calibration=dict(readback_verified=False,session_id=self.session_id,world_id=world.id,ego_id=ego.id,
            depth_id=sensor.id,requested_xyz=xyz,requested_rotation=rot,attributes=dict(sensor.attributes),ego_corners=corners,
            pose_validation='AWAITING_SAME_FRAME_SNAPSHOT',ground_model='MEASURED_NOT_MAP_GT')
        self.depth_config=c;self.depth_sensor_id=sensor.id;self.depth_producer=DepthCorridor(c,calibration)
        self.sensor_manifest.append(dict(kind='depth',id=sensor.id,parent_id=ego.id,attributes=dict(sensor.attributes),mount_xyz=xyz,mount_rotation=rot))
        (self.folder/'depth').mkdir(exist_ok=False)
        (self.folder/'depth-calibration.json').write_text(json.dumps(calibration,indent=2),encoding='utf8')
        self.callbacks['depth']={'count':0,'last':None};self.depth_enabled=True
        sensor.listen(lambda data:self._depth_callback(sensor.id,data))

    def _setup_depth(self,root,session_id,configs):
        from ..scenario_local_restart import load
        if self.driving:from ..scenario_driving import load
        from .restart_depth import DepthCorridor
        from .restart_observations import RestartObservationProducer
        from ..m3_signal import ColorPolicy
        from ..types import Signal
        c=load(root);api=self.api;world=self.world;ego=self.ego
        # R84 permits 1600 control requests plus bounded bootstrap frames.
        # Only the audit-row storage cap changes; history/freshness stay intact.
        self.front.association.record_capacity=c['max_requests']+64
        signal_id=c['ego_signal_opendrive_id'] if self.driving else '466'
        lane=tuple(c['ego_signal_lane']) if self.driving else (8,-1)
        light=world.get_traffic_light_from_opendrive_id(signal_id)
        if light is None or not any((w.road_id,w.lane_id)==lane for w in light.get_stop_waypoints()):
            raise RuntimeError('R84_LAMP_LANE_MAPPING')
        boxes=light.get_light_boxes()
        if len(boxes)!=1:raise RuntimeError('R84_LAMP_BOX_AMBIGUOUS')
        vertices=tuple((p.x,p.y,p.z) for p in boxes[0].get_world_vertices(api.Transform()))
        h=json.loads((Path(root)/'config/m3_signal_hsv_temporary.json').read_bytes())
        policy=ColorPolicy(tuple((Signal[k],*v) for k,v in h['hue_bands'].items()),
            h['min_saturation'],h['min_value'],h['minimum_pixels'],h['minimum_fraction'])
        stop_xy=((c['signal_stop']['x'],c['signal_stop']['y']) if self.driving else
            (c['ego_design_boundary_source']['stop_x_m'],c['ego_design_boundary_source']['stop_y_m']))
        self.front.restart_observer=RestartObservationProducer(*configs,lamp_vertices=vertices,
            lamp_reference=f'opendrive:{signal_id}/road:{lane[0]}/lane:{lane[1]}',color_policy=policy,ground_z_m=0.,stop_xy=stop_xy,
            generic_lamp=self.driving)
        bp=world.get_blueprint_library().find('sensor.camera.depth')
        attrs={'image_size_x':str(c['depth_width']),'image_size_y':str(c['depth_height']),
            'fov':str(c['depth_fov']),'sensor_tick':'0','lens_k':'0','lens_kcube':'0'}
        for k,v in attrs.items():bp.set_attribute(k,v)
        xyz=c['depth_xyz'];rot=c['depth_rotation']
        sensor=world.spawn_actor(bp,api.Transform(api.Location(x=xyz[0],y=xyz[1],z=xyz[2]),
            api.Rotation(pitch=rot[0],yaw=rot[1],roll=rot[2])),attach_to=ego)
        self.owned.append(sensor)
        if sensor.parent is None or sensor.parent.id!=ego.id or sensor.type_id!='sensor.camera.depth':raise RuntimeError('DEPTH_OWNER')
        if any(abs(float(sensor.attributes[k])-float(v))>1e-6 for k,v in attrs.items()):raise RuntimeError('DEPTH_INTRINSIC_READBACK')
        corners=[(v.x,v.y,v.z) for v in ego.bounding_box.get_local_vertices()]
        if max(v[0] for v in corners)>=2.45 or max(abs(v[1]) for v in corners)>=1.5 or max(v[2] for v in corners)>=2.:
            raise RuntimeError('DEPTH_SWEPT_FOOTPRINT_TOO_SMALL')
        calibration=dict(readback_verified=False,session_id=session_id,world_id=world.id,ego_id=ego.id,
            depth_id=sensor.id,requested_xyz=xyz,requested_rotation=rot,attributes=dict(sensor.attributes),
            lamp_actor_id=light.id,opendrive_id=signal_id,lamp_vertices=vertices,lane=list(lane),ego_corners=corners,
            pose_validation='AWAITING_FIRST_SAME_FRAME_SNAPSHOT_AND_IMAGE',ground_model='MEASURED_LOCAL_SUPPORT_NOT_WORLD_ZERO')
        self.depth_config=c;self.depth_sensor_id=sensor.id
        self.depth_producer=DepthCorridor(c,calibration)
        self.sensor_manifest.append(dict(kind='depth',id=sensor.id,parent_id=ego.id,attributes=dict(sensor.attributes),mount_xyz=xyz,mount_rotation=rot))
        (self.folder/'depth').mkdir(exist_ok=False)
        (self.folder/'depth-calibration.json').write_text(json.dumps(calibration,indent=2),encoding='utf8')
        self.callbacks['depth']={'count':0,'last':None};self.depth_enabled=True
        sensor.listen(lambda data:self._depth_callback(sensor.id,data))

    def _verify_depth_pose(self,packet,clock):
        """Read an existing SR snapshot; never tick or await a new frame here.

        Actor getters at spawn use the last tick, which may predate this actor.
        Calibration may become verified only with its first actual image and
        an Ego/sensor snapshot at that same frame. Subsequent drift aborts.
        """
        import numpy as np
        from .restart_depth import rotation,DepthCorridor
        snapshot=self.world.get_snapshot();c=self.depth_config
        row=dict(frame=clock.frame,timestamp_s=clock.timestamp_s,world_id=self.world.id,
            snapshot_frame=snapshot.frame,snapshot_time_s=snapshot.timestamp.elapsed_seconds,
            ego_id=self.ego.id,depth_id=self.depth_sensor_id,image_sensor_id=packet.origin.sensor_id,
            image_frame=packet.origin.stamp.frame,image_timestamp_s=packet.origin.stamp.timestamp_s,
            image_intrinsics=[packet.width,packet.height,packet.fov],
            requested_intrinsics=[c['depth_width'],c['depth_height'],c['depth_fov']],
            tolerance=dict(translation_m=.01,rotation_matrix_component=.001,image_matrix_component=.01,rtol=0),
            requested_xyz=c['depth_xyz'],requested_rotation=c['depth_rotation'],status='FAIL')
        try:
            if (packet.width!=c['depth_width'] or packet.height!=c['depth_height'] or
                not math.isfinite(packet.fov) or abs(packet.fov-c['depth_fov'])>1e-6):
                raise RuntimeError('DEPTH_INTRINSIC_FRAME_READBACK')
            if (self.world.id!=self.depth_producer.calibration['world_id'] or snapshot.frame!=clock.frame or
                snapshot.timestamp.elapsed_seconds!=clock.timestamp_s or packet.origin.stamp.frame!=clock.frame or
                packet.origin.stamp.timestamp_s!=clock.timestamp_s or packet.origin.sensor_id!=str(self.depth_sensor_id)):
                raise RuntimeError('DEPTH_POSE_FRAME_WORLD_BINDING')
            ego=snapshot.find(self.ego.id);sensor=snapshot.find(self.depth_sensor_id)
            if ego is None or sensor is None:raise RuntimeError('DEPTH_POSE_ACTOR_ABSENT')
            t=packet.transform;api=self.api
            image=api.Transform(api.Location(x=t[0],y=t[1],z=t[2]),api.Rotation(pitch=t[3],yaw=t[4],roll=t[5]))
            sm=np.array(sensor.get_transform().get_matrix());im=np.array(image.get_matrix())
            em=np.array(ego.get_transform().get_matrix())
            relative=np.array(ego.get_transform().get_inverse_matrix())@sm
            target=np.eye(4);target[:3,:3]=rotation(*c['depth_rotation']);target[:3,3]=c['depth_xyz']
            angle=float(np.degrees(np.arccos(np.clip((np.trace(target[:3,:3].T@relative[:3,:3])-1)/2,-1,1))))
            row.update(relative_matrix=relative.tolist(),image_matrix=im.tolist(),sensor_matrix=sm.tolist(),
                ego_matrix=em.tolist(),requested_matrix=target.tolist(),rotation_angle_error_deg=angle,
                translation_error_m=(relative[:3,3]-np.array(c['depth_xyz'])).tolist(),
                rotation_max_error=float(abs(relative[:3,:3]-rotation(*c['depth_rotation'])).max()),
                image_snapshot_max_error=float(abs(im-sm).max()))
            if (not np.allclose(relative[:3,3],c['depth_xyz'],atol=.01,rtol=0) or
                not np.allclose(relative[:3,:3],rotation(*c['depth_rotation']),atol=.001,rtol=0) or
                not np.allclose(im,sm,atol=.01,rtol=0)):
                raise RuntimeError('DEPTH_EXTRINSIC_READBACK')
            row['status']='PASS'
            if not self.depth_producer.calibration['readback_verified']:
                calibration={**self.depth_producer.calibration,'readback_verified':True,'relative_matrix':relative.tolist(),
                    'pose_validation':'SAME_FRAME_IMAGE_SNAPSHOT_NOT_OCCUPANCY','verified_frame':clock.frame}
                self.depth_producer=DepthCorridor(c,calibration)
                with (self.folder/'depth-calibration-verified.json').open('x',encoding='utf8') as f:json.dump(calibration,f,indent=2)
        except BaseException as exc:
            row['error']=type(exc).__name__+':'+str(exc);raise
        finally:
            with (self.folder/'depth-pose-readbacks.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(row,allow_nan=False)+'\n')

    def _depth_callback(self,sensor_id,data):
        if self.closed:return
        try:
            from .restart_depth import DepthFrame
            self._callback_record('depth',str(sensor_id),data)
            t=data.transform
            frame=DepthFrame(MeasurementOrigin(str(sensor_id),Stamp(Source.SENSOR,data.timestamp,data.frame,True)),
                data.width,data.height,data.fov,bytes(data.raw_data),
                (t.location.x,t.location.y,t.location.z,t.rotation.pitch,t.rotation.yaw,t.rotation.roll))
            self.front_queue.put_nowait(('depth',frame))
        except Exception as exc:self.callback_error=type(exc).__name__+':'+str(exc)

    def _localization_callback(self, kind, sensor_id, data):
        if self.closed:return
        self._callback_record(kind,str(sensor_id),data)
        self.tap.push(kind,sensor_id,data)

    def _callback_record(self,kind,sensor_id,data):
        row=self.callbacks[kind];row['count']+=1
        row['last']={'sensor_id':sensor_id,'frame':data.frame,'timestamp_s':data.timestamp,
                     'source':'SENSOR','monotonic_ns':time.monotonic_ns()}

    def _front_callback(self, kind, config, data):
        if self.closed:return
        try:
            self._callback_record(kind,config.sensor_id,data)
            self.callbacks[kind]['last']['config_reference']=config.reference
            self.callbacks[kind]['last']['parent_ego_reference']=config.parent_ego_reference
            binding=self.sensor_bindings[kind]
            if config is not binding.front_config:raise ValueError('COMMON_SENSOR_CALLBACK_CONFIG')
            packet=extract_packet(kind,data,config,time.monotonic_ns(),max_image_bytes=1280*720*4,max_detections=256)
            self.front_queue.put_nowait((kind,BoundSensorPacket(binding,packet)))
        except Exception as exc:
            if self.callback_error is None:self.callback_error=type(exc).__name__+':'+str(exc)

    def read(self, clock, *, phase_wait=None):
        if phase_wait:phase_wait.check()
        if self.closed:raise RuntimeError('SENSOR_LEASE_CLOSED')
        self._validate_sensor_bindings()
        if self.callback_error:raise RuntimeError('SENSOR_CALLBACK:'+self.callback_error)
        if any(not s.is_alive or s.parent is None or s.parent.id!=self.ego.id for s in self.owned):
            raise RuntimeError('SENSOR_IDENTITY_LOST')
        gnss,imu,raw=self.tap.collect(clock,time.monotonic(),**({'phase_wait':phase_wait} if phase_wait else {}))
        if raw['collector_violation']:raise RuntimeError('LOCALIZATION_COLLECTION_INVALID')
        estimate=self.provider.update(gnss,imu,clock)
        packets={};deadline=time.monotonic()+2.
        while len(packets)<(3 if self.depth_enabled else 2):
            if phase_wait:phase_wait.check()
            if self.callback_error:raise RuntimeError('FRONT_CALLBACK:'+self.callback_error)
            remaining=deadline-time.monotonic()
            if remaining<=0:raise RuntimeError('MISSING_FRONT_PACKET')
            try:
                kind,packet=(phase_wait.get(self.front_queue,deadline,time.monotonic) if phase_wait
                             else self.front_queue.get(timeout=remaining))
            except queue.Empty:raise RuntimeError('MISSING_FRONT_PACKET')
            # RGB/Radar provenance is local to this lease, even if a different
            # episode reused every numeric Actor ID and the same frame/time.
            if kind!='depth':
                expected=self.sensor_bindings.get(kind)
                if expected is None:raise RuntimeError('COMMON_SENSOR_PACKET_KIND')
                try:packet=unwrap_sensor_packet(packet,expected)
                except ValueError as exc:raise RuntimeError(str(exc)) from exc
            # Discard only pre-arming samples; later holes/stale never become absence.
            stamp=packet.origin.stamp if kind=='depth' else packet.stamp
            if stamp.frame<=self.start_clock.frame:continue
            if kind in packets or stamp.frame!=clock.frame or stamp.timestamp_s!=clock.timestamp_s:
                raise RuntimeError('FRONT_FRAME_TIME_INVALID')
            packets[kind]=packet
        if self.callback_error:raise RuntimeError('FRONT_CALLBACK:'+self.callback_error)
        image_path=self.folder/'rgb'/f'{clock.frame:09d}.bgra.zlib'
        with image_path.open('xb') as image_file:
            image_file.write(zlib.compress(packets['rgb'].payload,level=1))
        row={'clock':asdict(clock),'radar_raw':asdict(packets['radar']),
             'rgb_stamp':asdict(packets['rgb'].stamp),'rgb_sha256':hashlib.sha256(packets['rgb'].payload).hexdigest(),
             'rgb_bytes':len(packets['rgb'].payload),'rgb_raw_file':str(image_path.relative_to(self.folder)),
             'rgb_format':'zlib-compressed BGRA 1280x720; lossless'}
        if self.depth_enabled:
            p=packets['depth'];path=self.folder/'depth'/f'{clock.frame:09d}.bgra'
            with path.open('xb') as f:f.write(p.payload)
            row['depth']=dict(raw_file=str(path.relative_to(self.folder)),sha256=hashlib.sha256(p.payload).hexdigest(),
                frame=p.origin.stamp.frame,timestamp_s=p.origin.stamp.timestamp_s,transform=p.transform,
                status='ACQUIRED_NOT_YET_EVALUATED')
        try:
            if self.depth_enabled:self._verify_depth_pose(packets['depth'],clock)
            selection,detail=self.front.update(packets['rgb'],packets['radar'],estimate,clock,
                **({'phase_wait':phase_wait} if phase_wait else {}))
            row['producer']=detail
            if getattr(self,'signal_producer',None) is not None:
                from ..scenario_signal import SignalInput,PROFILE as SIGNAL_PROFILE
                self.signal_input=SignalInput(SIGNAL_PROFILE,self.signal_plan.sha256,
                    self.signal_producer.observe(packets['rgb'],estimate,clock))
                row['route_signal']=asdict(self.signal_input)
            if self.resume20 and estimate.status=='READY':
                from .pedestrian_clearance import ClearanceProducer
                if self.clearance_producer is None:
                    self.clearance_producer=ClearanceProducer(self.resume_prepared,self.front.conflict_binding,self.front.camera,self.depth_producer)
                self.clearance_input=self.clearance_producer.observe(p,packets['rgb'],self.front.current_detection,estimate,clock,self.front.conflict_packet)
                row['clearance']=asdict(self.clearance_input)
                row['depth'].update(status='EVALUATED',**self.clearance_producer.detail)
            elif self.driving and estimate.status=='READY':
                from .intersection_path_observations import RouteDepthProducer
                if self.driving_path is None:
                    self.driving_path=RouteDepthProducer(self.driving_route,self.depth_config['route_sha256'],
                        self.depth_config,self.depth_producer.calibration)
                    c=self.depth_config;p0=c['actors']['hero']
                    self.driving_path.hint=min(range(len(c['ego_route'])-1),key=lambda i:
                        (c['ego_route'][i]['x']-p0['carla_x_m'])**2+(c['ego_route'][i]['y']-p0['carla_y_m'])**2)
                path,path_detail=self.driving_path.observe(p,estimate,clock,
                    requested_distance_m=self.depth_config['depth_path_lookahead_m'],
                    pose_verified=self.depth_producer.calibration['readback_verified'])
                packet=self.front.conflict_packet;stamp=packet.evidence[0].stamp
                if self.driving_crossing is None or stamp.frame!=self.driving_crossing.stamp.frame:
                    self.driving_crossing=self.driving_objects.observe(packet)
                self.driving_observation=self._make_driving_observation(path,packets['rgb'])
                row['driving']=dict(observation=asdict(self.driving_observation),objects=self.driving_objects.details,path=path_detail)
                row['depth'].update(status='EVALUATED',**path_detail)
            elif self.depth_enabled and estimate.status=='READY':
                self.local_permission,depth_detail=self.depth_producer.observe(p,packets['rgb'],packets['radar'],
                    estimate,clock,self.front.restart_observation['signal'])
                row['depth'].update(status='EVALUATED',**depth_detail)
                detail['local_permission']=asdict(self.local_permission)
        except BaseException as exc:
            row['producer']={'status':'FAILED','error':type(exc).__name__+':'+str(exc)}
            if self.depth_enabled and 'depth' in row:
                row['depth'].update(getattr(self.depth_producer,'last_detail',{}))
            if phase_wait and phase_wait.phase.failure_owner is not None:
                phase_wait.phase.guard.abort(str(exc))
            raise
        finally:
            if phase_wait and phase_wait.phase.failure_owner is not None and phase_wait.phase.guard.fault.is_set():
                self.deferred_failure_row=row
            else:
                self.stream.write(json.dumps(row,allow_nan=False)+'\n');self.stream.flush()
        detection=detail.get('detection',{})
        if phase_wait:phase_wait.check()
        # Explicit closed-scene endpoint scope, not an assertion of CLEAR or
        # a replacement for stale/failed front callbacks. Full producer logs stay.
        if getattr(self,'endpoint_binding',None) is not None and not self.pedestrian_with_lead:selection=None
        from ..scenario_integrated import selected,lead_active
        if selected(self.resume_prepared) and estimate.status=='READY' and not lead_active(self.resume_prepared,estimate.ego):selection=None
        return estimate,selection,{'localization':raw,'front_status':detail.get('status','PRODUCED'),
            'callbacks':self.callbacks,
            'live_inference':{'status':detection.get('status','NOT_PRODUCED_THIS_FRAME'),
                'frame':packets['rgb'].stamp.frame,'timestamp_s':packets['rgb'].stamp.timestamp_s,
                'input_kind':'CURRENT_CARLA_RGB','rgb_raw_file':row['rgb_raw_file']}}

    def _make_driving_observation(self,path,rgb):
        """Unwrap the existing M3 estimate at the R85 typed message boundary.

        Keep the full estimate/color evidence in front-observations. The wire
        field requires its TrafficSignalObservation, never the estimate wrapper.
        """
        from ..m3_signal import SignalEstimate
        from ..intersection_driving import DrivingObservation
        from ..sensor_contract import MeasurementOrigin
        signal=self.front.restart_observation['signal']
        origin=MeasurementOrigin(rgb.sensor_id,rgb.stamp)
        if type(signal) is not SignalEstimate or signal.evidence.origins!=(origin,):
            raise ValueError('DRIVING_SIGNAL_ESTIMATE_ORIGIN')
        return DrivingObservation(path,signal.observation,origin,self.driving_crossing,self.driving_objects.bounds)

    def close(self):
        if self.closed:return {'errors':list(self.errors),'owned_sensor_ids':[s.id for s in self.owned]}
        self.closed=True
        for sensor in reversed(self.owned):
            try:
                if sensor.is_alive:
                    try:self.lifecycle.call('SENSOR_STOP:'+str(sensor.id),sensor.stop)
                    except Exception as exc:self.errors.append(str(sensor.id)+':STOP:'+str(exc))
                    # A callback stop failure must not skip owned actor destruction.
                    if self.lifecycle.call('SENSOR_DESTROY:'+str(sensor.id),sensor.destroy) is not True:self.errors.append(str(sensor.id)+':DESTROY_NOT_CONFIRMED')
            except Exception as exc:self.errors.append(str(sensor.id)+':'+str(exc))
        row=getattr(self,'deferred_failure_row',None)
        if row is not None:
            try:self.stream.write(json.dumps(row,allow_nan=False)+'\n');self.stream.flush()
            except Exception as exc:self.errors.append('DEFERRED_FAILURE_ROW:'+str(exc))
            self.deferred_failure_row=None
        for resource in (self.backend,self.tap,self.stream):
            if resource is not None:
                try:self.lifecycle.call('RESOURCE_CLOSE:'+type(resource).__name__,resource.close)
                except Exception as exc:self.errors.append(type(resource).__name__+':'+str(exc))
        (self.folder/'callback-summary.json').write_text(json.dumps(self.callbacks,indent=2),encoding='utf8')
        return {'errors':list(self.errors),'owned_sensor_ids':[s.id for s in self.owned],
                'sensor_manifest':getattr(self,'sensor_manifest',[]),
                'signal_runtime_binding':getattr(self,'signal_runtime_binding',None)}
