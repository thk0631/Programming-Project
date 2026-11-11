"""Explicit six-feature Town02 contract; no actor/GT control inputs.

One prepared route, one core and one Controller. Lead evidence is accepted only
on the measured road7 straight. The successful F01 owner remains unchanged.
"""
import copy
import hashlib
import json
import math
from dataclasses import asdict,replace
from pathlib import Path

NAME='town02_integrated_demo_v1'
SCHEMA='autonomy.scenario.integrated_demo.v1'
WINDOW_S=180.
LEAD_START=90.
LEAD_END=116.
PEDESTRIAN_START=153.99464631071965

def selected(prepared):
    return prepared is not None and prepared.config.get('integration')==NAME

def lead_active(prepared,ego):
    if not selected(prepared):return False
    from .m3_urban_ego import project_static
    return LEAD_START<=project_static(prepared.route,ego.position).s<=LEAD_END

def validate_lead_scope(prepared,ego,selection):
    active=lead_active(prepared,ego)
    if active!=(selection is not None):raise ValueError('INTEGRATED_LEAD_SEGMENT_SCOPE')
    if active:
        from .m3_urban_ego import project_static
        s=project_static(prepared.route,ego.position).s
        a=prepared.route.at(s);b=prepared.route.at(min(s+15.,135.))
        yaw=math.atan2(b.y_m-a.y_m,b.x_m-a.x_m)
        if abs(math.remainder(ego.yaw_rad-yaw,2*math.pi))>.05:
            raise ValueError('INTEGRATED_LEAD_NOT_ALIGNED_TO_STRAIGHT')
    return active

def approval_selected(approval):
    value=approval.get('integration')
    if value is None:return False
    if value!=NAME or approval.get('phase_brake_profile')!='remote_pedestrian_resume20_v1':
        raise ValueError('INTEGRATED_APPROVAL_SCOPE')
    return True

def load_plan(root,session_id,*,live=False):
    """Deterministic independent peer/core construction from pinned files."""
    from .scenario_pedestrian_resume import load
    from .scenario_turns import PreparedMapRoute,digest
    from .scenario_signal import PreparedSignalPlan,PROFILE as SIGNAL
    from .adapters.generated_route_binding import CATALOG,CATALOG_SHA
    from types import SimpleNamespace
    from .m3_urban_ego import route_from,project_static
    from .m3_raw import FrontSensorConfig,SensorMount,RgbSpec
    from .m3_signal import ColorPolicy
    from .types import Signal,Point
    root=Path(root);settings=json.loads((root/'config/scenarios/integrated_demo_v1.json').read_bytes())
    if (settings['integration']!=NAME or settings['actual_enabled'] is not False or
            settings['window_s']!=WINDOW_S or settings['lead_interval_m']!=[LEAD_START,LEAD_END] or
            settings['environment_green_signals']!=['465','475'] or settings['rgb_signals']!=['461']):
        raise ValueError('INTEGRATED_EXPLICIT_SELECTION')
    raw=(root/settings['route_file']).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=settings['route_sha256']:raise ValueError('INTEGRATED_ROUTE_HASH')
    doc=json.loads(raw);route=route_from(doc)
    if abs(route.length-236.8884613864568)>1e-5:raise ValueError('INTEGRATED_ROUTE_LENGTH')
    # Core is a plain ROS2 Python process; it must not import the CARLA wheel.
    # Reuse the pinned saved-map proof and static inputs. Runtime SR independently
    # rebinds every waypoint and the 461 lamp to the actual World before actors.
    catalog_raw=(root/CATALOG).read_bytes()
    if hashlib.sha256(catalog_raw).hexdigest()!=CATALOG_SHA:raise ValueError('ROUTE_EVIDENCE_CATALOG_CHANGED')
    catalog=json.loads(catalog_raw);sources={}
    for key,entry in catalog['sources'].items():
        path=(root/entry['path']).resolve()
        if not path.is_relative_to(root.resolve()) or hashlib.sha256(path.read_bytes()).hexdigest()!=entry['sha256']:
            raise ValueError('ROUTE_EVIDENCE_SOURCE_CHANGED:'+key)
        sources[key]=json.loads(path.read_bytes())
    if (hashlib.sha256((root/settings['map_file']).read_bytes()).hexdigest()!=catalog['xodr_sha256'] or
            doc['xodr_sha256']!=catalog['xodr_sha256']):raise ValueError('INTEGRATED_SAVED_MAP_HASH')
    corners=sources['front']['bounding_box_corners']
    if len(corners)!=8 or any(len(p)!=3 or any(not math.isfinite(v) for v in p) for p in corners):
        raise ValueError('INTEGRATED_BODY_CALIBRATION')
    binder=SimpleNamespace(sources=sources,front=max(p[0] for p in corners),
        camera=next(v for v in sources['front']['sensors'] if v['kind']=='rgb')['config'])
    c=copy.deepcopy(binder.camera);mount=c.pop('mounting');spec=c.pop('spec')
    c.update(sensor_id=session_id+'-rgb',reference=session_id+'-camera',parent_ego_reference=session_id+'-hero')
    camera=FrontSensorConfig(**c,mounting=SensorMount(tuple(mount['translation_m']),tuple(mount['rotation_deg'])),spec=RgbSpec(**spec))
    reg=next(v for v in binder.sources['registration']['observed'] if v['xodr_id']=='461')
    stop=reg['stop_waypoints'][0];sp=project_static(route,Point(*stop['xyz']))
    h=binder.sources['policy']
    color=ColorPolicy(tuple((Signal(k.lower()),*v) for k,v in h['hue_bands'].items()),h['min_saturation'],h['min_value'],h['minimum_pixels'],h['minimum_fraction'])
    signals=PreparedSignalPlan(profile=SIGNAL,route=route,route_points=doc['route'],camera=camera,policy=color,initial_remote_hold=True,
        front_m=binder.front,bindings=[dict(identity='461',activate_s=38.85817072074578,stop_s=sp.s,
            target=dict(road=8,lane=1,stop_world=[stop['xyz'][0],-stop['xyz'][1],stop['xyz'][2]],
                        lamp_world_points=[[x,-y,z] for x,y,z in reg['lamp_boxes'][0]]))])
    old=load(root,resume_policy='pedestrian_one_shot_yield_v1');cfg=copy.deepcopy(old.config)
    if type(live) is not bool:raise ValueError('INTEGRATED_LIVE_SELECTION_TYPE')
    cfg.update(integration=NAME,actual_enabled=live,window_s=WINDOW_S,max_requests=3601,
        crossing_s_m=200.8884669292866,crossing_heading_rad=old.start['yaw_rad'],
        pedestrian_segment_start_m=PEDESTRIAN_START,lead_interval_m=[LEAD_START,LEAD_END],
        environment_green_signals=['465','475'],route_id=NAME)
    # Global route uses the same crossing world coordinates as the live10 plan.
    plan=PreparedMapRoute(document=doc,stationary_actor=None,vehicle_config=cfg,
        signal_plan=signals,signal_coverage='DEMO_ENVIRONMENT_GATED_V1')
    return plan

def prepared_from_approval(root,approval):
    if approval_selected(approval):return load_plan(root,approval['session_id'],live=True).prepared
    from .scenario_endpoint import load_prepared_endpoint
    return load_prepared_endpoint(root,profile=approval['phase_brake_profile'],live=True)

def require_guard(plan,guard,binding,role):
    plan.verify_integrity()
    if not selected(plan.prepared) or plan.prepared.binding.config_sha256!=binding.core_config_sha256:
        raise ValueError('INTEGRATED_GUARD_PLAN')
    authority=getattr(guard,'phase_live_authority',None)
    if authority is None:
        if (not guard.offline_only or plan.prepared.config['actual_enabled'] or
                getattr(guard,'phase_test_authority',None) is not None):raise ValueError('INTEGRATED_LIVE_AUTHORITY_REQUIRED')
        return
    from .adapters.scenario_live3_authority import require
    require(authority,binding,role)
    if not approval_selected(authority.approval):raise ValueError('INTEGRATED_EXPLICIT_APPROVAL_REQUIRED')
    expected=load_plan(authority.root,binding.session_id,live=True)
    if plan.binding!=expected.binding or plan.prepared.binding!=expected.prepared.binding:
        raise ValueError('INTEGRATED_LIVE_SOURCE_PLAN_MISMATCH')

def require_world(world,phase,plan):
    require_guard(plan,phase.guard,phase.binding,'peer')
    authority=getattr(phase.guard,'phase_live_authority',None)
    if authority is None:
        from .scenario_endpoint import require_offline
        require_offline(world,phase)
    else:authority.world(world)

def check_request(request):
    from .ros2_contract import _scenario_selection
    from .m3_urban_ego import project_static
    # Peer/core/apply separately check the exact prepared plan. Codec checks the
    # selected schema and finite sensor-derived progress, never a GT stage flag.
    if request.endpoint.route_id!=NAME:raise ValueError('INTEGRATED_ROUTE_ID')
    if request.selection is not None:
        _scenario_selection(request.selection,request.clock)
        from .scenario_pedestrian import validate_lead_packet
        validate_lead_packet(request.selection,request.pedestrian,request.clock)

def check_reply(target,request,detail):
    progress=detail['prepared_route']['progress_m']
    active=LEAD_START<=progress<=LEAD_END
    if (progress<PEDESTRIAN_START)!=(detail['pedestrian_stop']['state']=='INACTIVE_BEFORE_ROAD19'):
        raise ValueError('INTEGRATED_REPLY_PEDESTRIAN_STAGE')
    if active!=(request.selection is not None):raise ValueError('INTEGRATED_REPLY_LEAD_SCOPE')
    if active:
        from .scenario_pedestrian import check_lead_target
        check_lead_target(target,request)
