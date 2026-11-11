"""Town02 stored road19 single-Ego pedestrian crossing selection."""
import json,hashlib,math
from pathlib import Path
from dataclasses import replace
from .pedestrian_resume import PROFILE,POLICY
from .route import Route
from .types import Point

CONFIG='config/scenarios/remote_pedestrian_resume20_v1.json'

def load(root, *, resume_policy=None):
    from .scenario_endpoint import PreparedEndpoint,EndpointRouteBinding,COORDINATES
    from .scenario_turns import digest
    root=Path(root);raw=(root/CONFIG).read_bytes();c=json.loads(raw)
    if c!=SETTINGS:raise ValueError('F01_RESUME_EXACT_SELECTION')
    route_raw=(root/c['route_file']).read_bytes()
    if hashlib.sha256(route_raw).hexdigest()!=c['route_sha256']:raise ValueError('F01_RESUME_ROUTE_HASH')
    doc=json.loads(route_raw);points=doc['route']
    if doc['map']!='Town02' or doc['dt']!=.05 or doc['source']!='ground_truth_map' or doc['map_sha256']!=c['map_sha256']:
        raise ValueError('F01_RESUME_MAP_SOURCE')
    if len(points)!=161 or any(abs(p['s']-(3.+i*.5))>1e-6 for i,p in enumerate(points)):
        raise ValueError('F01_RESUME_ROUTE_SAMPLING')
    route=Route([Point(p['x_m'],p['y_m'],p['z_m']) for p in points])
    if any((p['road_id'],p['lane_id'])!=(19,-1) or not 3.-1e-6<=p['s']<=83.+1e-6 for p in points):raise ValueError('F01_RESUME_STORED_ROUTE')
    origin=route.at(c['crossing_s_m']);h=points[0]['yaw_rad']
    corners=[(origin.x_m+u*math.cos(h)-v*math.sin(h),origin.y_m+u*math.sin(h)+v*math.cos(h)) for u in (-2.,2.) for v in (-1.5,1.5)]
    f=dict(profile=POLICY,zone=dict(identity='f01-resume20-road19',coordinates='project_world_xy_m',
        x_min=min(x for x,y in corners),x_max=max(x for x,y in corners),y_min=min(y for x,y in corners),y_max=max(y for x,y in corners)),
        front_m=2.439901828765869,half_width_m=1.,max_age_s=.1)
    f['sha256']=digest(f)
    cfg={**c,'f01':f,'first_point':0,'last_point':160,'stationary_actor_point':None,
        'actor_policy':'SR_OWNED_SINGLE_EGO_ONE_WALKER','route_id':'town02_road19_s3_s83_resume20_v1'}
    selection=root/'config/scenarios/f01_resume_policy_selection.json'
    if resume_policy is None and selection.exists():
        document=json.loads(selection.read_bytes())
        if set(document)!={'resume_policy'}:raise ValueError('F01_RESUME_POLICY_SELECTION')
        resume_policy=document['resume_policy']
    selected=POLICY if resume_policy is None else resume_policy
    policy_raw=b''
    if selected!=POLICY:
        from .pedestrian_last_valid_4s import POLICY as NEW_POLICY,SETTINGS as NEW_SETTINGS
        from .pedestrian_one_shot import POLICY as ONE,SETTINGS as ONE_SETTINGS
        if selected not in (NEW_POLICY,ONE):raise ValueError('F01_RESUME_UNKNOWN_POLICY')
        policy_raw=(root/'config/scenarios/pedestrian_last_valid_4s_v1.json').read_bytes()
        if json.loads(policy_raw)!=NEW_SETTINGS:raise ValueError('F01_4S_EXACT_SELECTION')
        cfg.update(resume_policy=selected,resume_policy_parameters=NEW_SETTINGS.copy())
        if selected==ONE:
            one_raw=(root/'config/scenarios/pedestrian_one_shot_yield_v1.json').read_bytes()
            if json.loads(one_raw)!=ONE_SETTINGS:raise ValueError('F01_ONE_SHOT_EXACT_SELECTION')
            policy_raw+=one_raw
            cfg['one_shot_parameters']=ONE_SETTINGS.copy()
    sha=hashlib.sha256(raw+route_raw+policy_raw).hexdigest()
    binding=EndpointRouteBinding(PROFILE,sha,c['route_sha256'],cfg['route_id'],'Town02',COORDINATES,.05)
    return PreparedEndpoint(binding,route,cfg,points[0],points[-1],None)

SETTINGS=dict(profile=PROFILE,default_enabled=False,actual_enabled=True,
    map='Town02',coordinate_system='project right-handed; CARLA y/yaw negated',dt_s=.05,road_id=19,lane_id=-1,
    route_file='config/routes/f01_road19_resume20_v1.json',
    route_sha256='2526dd0eebfdb4f1b735fc5f3cec0f05966d8ece163e44a3b0901eddb6786151',
    map_sha256='953c05f17def231239ffcadba3307628a82d0d335b67b4e29c3098f7aed1dd7d',
    wheelbase_m=2.86046875,max_steer_rad=1.2217303432379762,position_tolerance_m=.5,stop_speed_mps=.2,
    lead_sensor_scope='DISABLED_CLOSED_PREPARED_SCENE_NOT_FREE_SPACE',
    owners=dict(world='scenario_runner',vehicles='scenario_runner',tick='scenario_runner',sensors='project_sensor_adapter'),
    speed_caution_kmh=25.,cruise_band_kmh=[19.,21.],cruise_hold_s=3.,requested_speed_mps=20/3.6,
    speed_limit_mps=25/3.6,speed_limit_handling='CAUTION_RECORD_ONLY',crossing_s_m=44.,
    lateral_start_m=-3.5,lateral_end_m=8.,far_side_clear_lateral_m=6.3,walker_speed_mps=1.2,
    trigger_distance_m=[30.,34.],trigger_speed_mps=[4.5,25/3.6],trigger_ttc_s=[4.,7.6],
    minimum_actor_gap_m=2.,stop_hold_s=1.,window_s=60.,max_requests=1201,
    pedestrian_model='walker.pedestrian.0001',pedestrian_role='f01_pedestrian',
    depth_width=960,depth_height=720,depth_fov=135.,depth_xyz=[2.35,0.,2.4],depth_rotation=[-40.,0.,0.],
    depth_range_m=35.,depth_sample_spacing_m=.15,depth_error_margin_m=.02,depth_body_headroom_m=.2,
    rgb_extent_margin_m=.4,clear_confirmation_s=.5,spectator_interval_s=.2,
    participation='ONE_EGO_ONE_WALKER_NO_MONITOR',clearance='RGB_BODY_ENVELOPE_AND_CURRENT_DEPTH_VOLUME')

def geometry(prepared):
    from .scenario_pedestrian_trial import point
    c=prepared.config;v=20/3.6;warning=25/3.6;latency=.35;a=2.
    risk_delay=(abs(c['lateral_start_m'])-1.5)/c['walker_speed_mps']
    room=c['trigger_distance_m'][0]-v*risk_delay-2.-c['f01']['front_m']
    required=2.+v*latency+v*v/(2*a)
    return dict(map='Town02',road=c['road_id'],lane=c['lane_id'],length_m=prepared.route.length,
        start=prepared.start,destination=prepared.end,crossing=point(prepared,0.),
        sidewalk_start=point(prepared,c['lateral_start_m']),sidewalk_end=point(prepared,c['lateral_end_m']),
        source='stored Town02.xodr road19/lane-1 s3..83; explicit .5m samples; not visibility evidence',
        nominal_required_m=required,nominal_available_m=room,nominal_margin_m=room-required,
        caution_speed_required_m=2.+warning*latency+warning*warning/(2*a),
        deceleration_assumption_mps2=a,latency_assumption_s=latency,
        geometry_pass=room>required,actual_detection_and_braking='ACTUAL_NOT_VERIFIED')
