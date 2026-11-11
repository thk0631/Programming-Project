# 직접 확인한 소스 발췌

실행 가능한 패치가 아니라, R84 후속 개발의 수정 지점 근거다. R83 기본 계약은 유지한다.

## extracted/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/offline-source/src/autonomy/adapters/restart_observations.py
```text
1: """R84 sensor producer: measured corridor visibility, positive obstacles, RGB lamp.
2: 
3: Frustum coverage is NOT unoccluded free space. Sparse radar hit rays and RGB
4: boxes cannot certify the unmeasured cells between rays. No CARLA state input.
5: """
6: from dataclasses import asdict, replace
7: from math import atan2, hypot, radians
8: from ..m3_raw import SensorMount, raw_packet_error
9: from ..m3_radar_camera import radar_to_camera, polar_to_local, project_camera
10: from ..m3_signal import observe_signal, SignalRegion, projected_roi
11: from ..m3_signal_shadow import camera_points
12: from ..sensor_contract import MeasurementOrigin
13: from ..types import Source, finite
14: from ..scenario_restart import CorridorEvidence
15: 
16: ZERO = SensorMount((0.,0.,0.),(0.,0.,0.))
17: 
18: 
19: class RestartObservationProducer:
20:     """Own no sensors; optional consumer of the existing same-frame pipeline.
21: 
22: Static floor/lamp geometry is map calibration, never dynamic occupancy truth.
23: The supplied lamp association must have a recorded road/lane reference; live
24: readback of that static geometry remains a separate precondition for actuation.
25: """
26:     def __init__(self, camera, radar, *, lamp_vertices, lamp_reference,
27:                  color_policy, ground_z_m, stop_xy, zone_id='road8-upstream',
28:                  front_m=2.45, length_m=2., half_width_m=1.25):
29:         if (camera.parent_ego_reference != radar.parent_ego_reference or
30:                 camera.mounting.rotation_deg != (0.,0.,0.) or
31:                 not lamp_reference or len(lamp_vertices)!=8 or
32:                 not all(finite(v) for p in lamp_vertices for v in p) or
33:                 not finite(ground_z_m) or not all(finite(v) and v>0 for v in
34:                     (front_m,length_m,half_width_m))):
35:             raise ValueError('EXPLICIT_RESTART_SENSOR_GEOMETRY_REQUIRED')
36:         self.camera,self.radar=camera,radar
37:         self.vertices=tuple(lamp_vertices);self.lamp_reference=lamp_reference
38:         self.policy=color_policy;self.ground=ground_z_m;self.stop_xy=stop_xy
39:         self.zone=zone_id;self.front=front_m;self.length=length_m;self.half=half_width_m
40: 
41:     def observe(self, rgb, radar, estimate, clock, detection=None):
42:         errors=[]
43:         for packet,config in ((rgb,self.camera),(radar,self.radar)):
44:             e=raw_packet_error(packet,config,clock,max_image_bytes=1280*720*4,max_radar_detections=256)
45:             if e:errors.append(str(e))
46:             if (packet.stamp.frame!=clock.frame or packet.stamp.timestamp_s!=clock.timestamp_s or
47:                     not packet.stamp.fresh(clock.timestamp_s,.1,clock.frame)):
48:                 errors.append('SAME_FRESH_FRAME_REQUIRED')
49:         ego=estimate.ego
50:         if (estimate.status!='READY' or not ego.position.valid() or not finite(ego.yaw_rad) or
51:                 ego.stamp.source not in (Source.DERIVED,Source.SENSOR) or
52:                 ego.stamp.frame!=clock.frame or ego.stamp.timestamp_s!=clock.timestamp_s or
53:                 not ego.stamp.valid or len(estimate.origins)!=4):
54:             errors.append('SENSOR_EGO_NOT_READY')
55:         origins=estimate.origins
56:         if (len(origins)!=4 or any(type(o) is not MeasurementOrigin or
57:                 o.stamp.source is not Source.SENSOR or not o.sensor_id or
58:                 not o.stamp.fresh(clock.timestamp_s,.1+1e-9,clock.frame) for o in origins)):
59:             errors.append('FOUR_SENSOR_ORIGINS_REQUIRED')
60:         elif (origins[0].stamp!=origins[1].stamp or origins[2].stamp!=origins[3].stamp or
61:               origins[0].stamp.frame!=clock.frame-1 or origins[2].stamp.frame!=clock.frame or
62:               origins[2].stamp.timestamp_s!=clock.timestamp_s or
63:               origins[0].sensor_id!=origins[2].sensor_id or origins[1].sensor_id!=origins[3].sensor_id or
64:               origins[0].sensor_id==origins[1].sensor_id):
65:             errors.append('FOUR_SENSOR_ORIGINS_MISMATCH')
66:         if errors:raise ValueError(';'.join(errors))
67:         # Road8 is level in the stored XODR; retain this assumption explicitly.
68:         floor_z=self.ground-ego.position.z_m
69:         points=[(self.front+self.length*i/8,self.half*j/4,floor_z)
70:                 for i in range(9) for j in range(-4,5)]
71:         returns=[radar_to_camera(polar_to_local(p),self.radar.mounting,ZERO) for p in radar.detections]
72:         fresh_detection=(detection is not None and detection.status=='SUCCESS' and
73:                          detection.origin.stamp==rgb.stamp)
74:         boxes=tuple(d.bbox_xyxy_px for d in detection.raw_detections if d.confidence>=.1) if fresh_detection else ()
75:         cells=[]
76:         for point in points:
77:             cp=radar_to_camera(point,ZERO,self.camera.mounting);uv=project_camera(cp,self.camera.spec)
78:             in_rgb=uv is not None and 0<=uv[0]<rgb.width and 0<=uv[1]<rgb.height
79:             rp=radar_to_camera(point,ZERO,self.radar.mounting)
80:             in_radar=(rp[0]>0 and abs(atan2(rp[1],rp[0]))<=radians(self.radar.spec.horizontal_fov_deg/2)
81:                 and abs(atan2(rp[2],hypot(rp[0],rp[1])))<=radians(self.radar.spec.vertical_fov_deg/2)
82:                 and rp[0]<=self.radar.spec.range_m)
83:             overlaps=tuple(k for k,b in enumerate(boxes) if in_rgb and b[0]<=uv[0]<b[2] and b[1]<=uv[1]<b[3])
84:             pixel=None
85:             if in_rgb and rgb.payload is not None:
86:                 index=4*(int(uv[1])*rgb.width+int(uv[0]));pixel=tuple(rgb.payload[index:index+3])
87:             cells.append(dict(ego_local_floor_xyz=point,pixel_uv=uv,in_rgb_frustum=in_rgb,
88:                 in_radar_frustum=in_radar,pixel_bgr=pixel,detected_bbox_overlap=overlaps,
89:                 occupancy='UNKNOWN',reason='OUT_OF_RGB_VIEW' if not in_rgb else
90:                     'POSSIBLE_OCCLUSION' if overlaps else 'NO_POSITIVE_DEPTH_OR_ROAD_SURFACE_PROOF'))
91:         obstacles=tuple(i for i,p in enumerate(returns) if self.front<=p[0]<=self.front+self.length
92:                         and abs(p[1])<=self.half and floor_z+.1<=p[2]<=floor_z+2.)
93:         roi=projected_roi(camera_points(self.vertices,ego,self.camera.mounting.translation_m),self.camera.spec)
94:         from math import cos,sin
95:         # Project static CARLA stop point into sensor-derived forward direction.
96:         gap=(self.stop_xy[0]-ego.position.x_m)*cos(ego.yaw_rad)+(-self.stop_xy[1]-ego.position.y_m)*sin(ego.yaw_rad)-self.front
97:         signal=observe_signal(rgb,self.camera,SignalRegion(True,True,roi,gap,clock.frame,clock.timestamp_s),clock,self.policy,max_age_s=.1)
98:         origin=MeasurementOrigin(rgb.sensor_id,rgb.stamp);ro=MeasurementOrigin(radar.sensor_id,radar.stamp)
99:         corridor=CorridorEvidence(self.zone,replace(rgb.stamp,source=Source.DERIVED),origin,ro,
100:             False, bool(obstacles or any(c['detected_bbox_overlap'] for c in cells)),False,False,
101:             'R84_RGB_RADAR_VISIBILITY_V1',clock.timestamp_s+.1)
102:         return dict(corridor=corridor,signal=signal,details=dict(
103:             frame=clock.frame,timestamp_s=clock.timestamp_s,source='sensor',
104:             rgb_frustum_count=sum(c['in_rgb_frustum'] for c in cells),
105:             radar_frustum_count=sum(c['in_radar_frustum'] for c in cells),sample_count=len(cells),
106:             cells=cells,obstacle_return_indices=obstacles,radar_return_count=len(returns),
107:             status='RISK' if obstacles else 'UNKNOWN',free_space=False,
108:             occlusion_status='POSSIBLE_OCCLUSION' if corridor.occluded else 'UNKNOWN',
109:             risk_resolved=False,lamp_roi=roi,lamp_reference=self.lamp_reference,
110:             signal=asdict(signal),detection_same_frame=fresh_detection,
111:             limitation='POSITIVE_OBSTACLES_AND_FRUSTUM_ONLY; UNMEASURED_VOLUME_NOT_CLEAR'))
```

## extracted/src/autonomy/scenario_restart.py
```text
75:             self.terminal='ABORT_LATCHED'
76:             return stop(self.terminal)
77:         if risk == 'RISK':
78:             self.risk_seen = True
79:             return stop('CONFLICT_RISK_STOP')
80:         if risk not in ('UNKNOWN','RESOLVED'):
81:             return stop('RESTART_OBSERVATION_INVALID')
82:         if not self.risk_seen:
83:             return stop('PRIOR_RISK_REQUIRED')
84:         if sensor_speed_mps <= .2:
85:             self.stopped = True
86:         if not self.stopped:
87:             return stop('PRIOR_STOP_REQUIRED')
88:         def fresh(s, source):
89:             return (type(s) is Stamp and s.source is source and
90:                     s.frame == clock.frame and
91:                     s.fresh(clock.timestamp_s, .1+1e-9, clock.frame))
92:         e=corridor
93:         from .sensor_contract import MeasurementOrigin
94:         if (type(e) is not CorridorEvidence or e.zone_id != self.zone_id or
95:                 e.producer_reference != self.producer or not fresh(e.stamp,Source.DERIVED) or
96:                 not finite(e.expiry_s) or not clock.timestamp_s <= e.expiry_s <= e.stamp.timestamp_s+.1+1e-9 or
97:                 any(type(o) is not MeasurementOrigin or not o.sensor_id or
98:                     not fresh(o.stamp,Source.SENSOR) or o.stamp.timestamp_s != e.stamp.timestamp_s
99:                     for o in (e.rgb_origin,e.radar_origin)) or
100:                 e.rgb_origin.sensor_id == e.radar_origin.sensor_id or
101:                 e.coverage_complete is not True or e.occluded is not False or
102:                 e.risk_resolved is not True or e.free_space is not True or risk != 'RESOLVED'):
103:             return stop('CORRIDOR_UNKNOWN')
104:         if (type(signal) is not SignalEstimate or
105:                 signal.observation.relevant is not True or signal.observation.state is not Signal.GREEN or
106:                 not fresh(signal.observation.stamp,Source.DERIVED) or
107:                 signal.evidence.coverage_valid is not True or not signal.evidence.origins or
108:                 any(o.sensor_id != e.rgb_origin.sensor_id or o.stamp != e.rgb_origin.stamp
109:                     for o in signal.evidence.origins)):
110:             return stop('GREEN_NOT_SENSOR_VERIFIED')
111:         if (not fresh(base.stamp,Source.DERIVED) or base.stop_required or
112:                 not finite(base.speed_mps) or base.speed_mps <= 0 or boundary_room_m <= 6.3):
113:             return stop('EXISTING_CONSTRAINT_OR_BOUNDARY_STOP')
114:         if self.clear_frames and self.clear_frames[-1] != clock.frame-1:
115:             self.clear_frames=[]
116:         self.clear_frames=(self.clear_frames+[clock.frame])[-3:]
117:         if not self.started and len(self.clear_frames)<3:
118:             self.details=dict(reason='THREE_NEW_FRAMES_REQUIRED',restart_allowed=False,
119:                               clear_frames=tuple(self.clear_frames),actual_authority=False)
120:             return replace(base,speed_mps=0.,stop_required=True,reasons=(*base.reasons,'THREE_NEW_FRAMES_REQUIRED'))
121:         if not self.started:
122:             self.started=True;self.start_progress=sensor_progress_m
123:         if sensor_progress_m < self.start_progress or sensor_progress_m-self.start_progress >= .5:
124:             self.terminal='LIMITED_RESTART_DISTANCE_STOP'
125:             return stop(self.terminal)
126:         self.details=dict(reason='LIMITED_SENSOR_RELEASE',restart_allowed=True,
127:                           clear_frames=tuple(self.clear_frames),actual_authority=False)
128:         return replace(base,speed_mps=min(base.speed_mps,.3),
129:                        reasons=(*base.reasons,'LIMITED_SENSOR_RELEASE'))
```

## baseline_r83/src/autonomy/scenario_approach.py
```text
48: 
49: class ApproachConstraint(ConflictStopConstraint):
50:  def __init__(self,config):
51:   super().__init__(config);self.stop_latch=None
52:  def bind_approach(self,packet,clock,estimate):
53:   old=super().bind(packet,clock);c=self.config['approach'];room=sensor_room(estimate.ego,c)
54:   fresh=clock.timestamp_s-packet.evidence[0].stamp.timestamp_s<=.1+1e-9
55:   status_ok=all(e.status in ('RISK','UNKNOWN') for e in packet.evidence)
56:   risk=fresh and any(e.status=='RISK' for e in packet.evidence)
57:   reason=('CONFLICT_RISK_STOP' if risk else 'APPROACH_INPUT_STOP' if not fresh or not status_ok else
58:           'STOP_LINE_BOUNDARY' if not room['geometry_valid'] or room['available_m']<=room['required_m'] else None)
59:   if self.stop_latch is None and reason:self.stop_latch=reason
60:   if self.stop_latch is not None:reason=reason or 'APPROACH_STOP_LATCHED'
61:   else:reason='BOUNDED_UPSTREAM_APPROACH_UNKNOWN_NOT_CLEAR'
62:   def constrain(base):
63:    old(base) # Preserve independently checked sensor provenance and continuity.
64:    speed=min(base.speed_mps,c['approach_target_mps']) if self.stop_latch is None else 0.
65:    target=replace(base,speed_mps=speed,stop_required=base.stop_required or self.stop_latch is not None,
66:                   reasons=(*base.reasons,reason))
67:    self.details.update(constrained_target=asdict(target),reason=reason,
68:        approach=dict(profile=PROFILE,policy=c['approach_policy'],clearance=False,restart_allowed=False,
69:           stop_latch=self.stop_latch,sensor_speed_mps=estimate.ego.speed_mps,**room))
70:    return target
71:   constrain.approach_owner=self
72:   return constrain
73: 
74: def check_reply(c,target,base,request):
75:  """v4 only. v1/v2/v3 retain their exact stop-only/lead contracts."""
76:  a=c['approach'];allowed={'CONFLICT_RISK_STOP','APPROACH_INPUT_STOP','STOP_LINE_BOUNDARY','APPROACH_STOP_LATCHED','BOUNDED_UPSTREAM_APPROACH_UNKNOWN_NOT_CLEAR'}
77:  if (set(a)!={'profile','policy','clearance','restart_allowed','stop_latch','sensor_speed_mps','sensor_progress_m','sensor_lateral_m','sensor_heading_error_rad','available_m','required_m','geometry_valid'} or
78:      a['profile']!=PROFILE or a['policy']!='BOUNDED_UPSTREAM_UNKNOWN_NOT_CLEAR' or a['clearance'] is not False or a['restart_allowed'] is not False or
79:      a['sensor_speed_mps']!=request.estimate.ego.speed_mps or c['reason'] not in allowed or
80:      a['required_m']!=6.3 or type(a['geometry_valid']) is not bool):raise ValueError('APPROACH_REPLY_PROOF')
81:  if c['reason']=='BOUNDED_UPSTREAM_APPROACH_UNKNOWN_NOT_CLEAR':
82:   if (c['status']!='UNKNOWN' or a['stop_latch'] is not None or not a['geometry_valid'] or
83:       a['available_m']<=a['required_m'] or request.estimate.ego.speed_mps>5/3.6 or
84:       request.clock.timestamp_s-request.conflicts.evidence[0].stamp.timestamp_s>.1+1e-9 or
85:       not all(e.status=='UNKNOWN' for e in request.conflicts.evidence) or
86:       target.speed_mps!=min(base.speed_mps,.6) or target.stop_required!=base.stop_required):
87:    raise ValueError('APPROACH_NOT_AUTHORIZED')
88:  elif (a['stop_latch'] not in allowed-{'BOUNDED_UPSTREAM_APPROACH_UNKNOWN_NOT_CLEAR','APPROACH_STOP_LATCHED'} or
89:        not target.stop_required or target.speed_mps!=0):raise ValueError('APPROACH_STOP_REQUIRED')
90:  if c['status']=='RISK' and c['reason']!='CONFLICT_RISK_STOP':raise ValueError('RISK_MUST_STOP')
91: 
92: def allow_target(constraint,target):
93:  # Callable returned by the one new scoped constraint, not arbitrary bypass flag.
94:  owner=getattr(constraint,'approach_owner',None)
95:  return type(owner) is ApproachConstraint and owner.details['constrained_target']==asdict(target)
```

## baseline_r83/src/autonomy/m3_follow.py
```text
90:             if selection is not None:age=clock.timestamp_s-selection.observation.stamp.timestamp_s
91:         waiting=not stop_only and selection is None and not self.seen and clock.timestamp_s-self.started<=TIMING.max_age_s
92:         if self.abort_reason or reason:
93:             if not waiting and not self.abort_reason:self.abort_reason=reason
94:             target=MotionTarget(None,0.,True,Behavior.EMERGENCY_STOP,
95:                 (self.abort_reason or 'WAITING_FOR_FIRST_SENSOR_OBSERVATION',),
96:                 Stamp(Source.DERIVED,clock.timestamp_s,clock.frame,True))
97:             command=brake_candidate(clock)
98:         else:
99:             self.seen=True
100:             projection=self.route.project(ego.position,self.hint);self.hint=projection.segment
101:             route=RouteProgress(self.route.at(projection.s+4.+.3*ego.speed_mps),
102:                 min(1.,max(0.,projection.s/self.route.length)),False,ego.stamp)
103:             # Signal Behavior explicitly disabled for this single-lead scenario.
104:             # This is a scenario scope declaration, NOT camera signal perception.
105:             signal=TrafficSignalObservation(False,Signal.UNKNOWN,None,ego.stamp)
106:             # Explicit route-only base in v3; None is a scope declaration, not a
107:             # fabricated clear/absent-lead sensor observation. Constraint must stop.
108:             self.world=WorldState(ego,None if stop_only else selection.observation,signal,route,ego.stamp)
109:             behavior=replace(self.behavior_config,lead_enabled=False) if stop_only else self.behavior_config
110:             target=endpoint_target(decide(self.world,behavior),self.route.length-projection.s)
111:             if target.behavior is Behavior.EMERGENCY_STOP:self.abort_reason='BEHAVIOR_INVALID_INPUT'
112:             if target_constraint is not None:target=target_constraint(target)
113:             if stop_only and (not target.stop_required or target.speed_mps!=0):
114:                 from .scenario_approach import allow_target
115:                 if not allow_target(target_constraint,target):raise ValueError('STOP_ONLY_TARGET_REQUIRED')
116:             if admission is not None:admission.enter_step()
117:             command=self.controller.step(ego,target,.05)
118:         return command,dict(behavior=target.behavior.value,target=asdict(target),
119:             observation_status='VALID_CONFLICT_STOP' if stop_only else 'WAITING' if waiting else 'INVALID' if reason else 'VALID_LEAD' if selection.observation.exists else 'VALID_ABSENCE',
120:             observation=asdict(selection.observation) if selection else None,
121:             observation_age_s=age,abort_reason=self.abort_reason,
122:             controller_input_origin='SENSOR_ONLY',signal_mode='DISABLED_BY_SCENARIO',
123:             freshness_bound_s=TIMING.max_age_s,
124:             observation_validation_started_monotonic_s=validation_started)
```
