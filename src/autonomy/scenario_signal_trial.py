"""Explicit P1C low-speed selection. Static geometry is never signal color."""
from dataclasses import asdict
import hashlib,json
from pathlib import Path
from types import SimpleNamespace
from .scenario_endpoint import PreparedEndpoint,EndpointRouteBinding,COORDINATES
from .scenario_signal import PreparedSignalPlan,PROFILE as SIGNAL,ColorPolicy
from .m3_raw import FrontSensorConfig,SensorMount,RgbSpec
from .types import Point,Signal
from .route import Route
from .m3_urban_ego import project_static

PROFILE='remote_route_signal_live10_v1'
CONFIG='config/scenarios/remote_route_signal_live10_v1.json'
NATURAL_ENVIRONMENT='NATURAL_CYCLE_READ_ONLY_V1'
# Test admission/expiry budgets, not Controller parameters or measured travel times.
NATURAL_APPROACH_S=20.
NATURAL_GREEN_WAIT_S=35.
NATURAL_STOP_RESERVE_S=.3  # Abort .2 + guard .05 + one .05 frame
PRE_EGO_GATE='PRE_EGO_NATURAL_SIGNAL_PHASE_GATE'
# One observed 3-controller cycle: 45 s + at most one quantization frame per
# stage (strict >), plus two frames for acquisition/readback. No cycle retry.
PRE_EGO_TICKS=911
PRE_EGO_S=45.55
TOTAL_SIMULATION_S=120.


def natural_cycle_budget(values):
    if (len(values)!=3 or len({v['id'] for v in values})!=3 or any(
            v['frozen'] is not False or (v['green'],v['yellow'],v['red'])!=(10.,3.,2.) for v in values)):
        raise ValueError('P1C_NATURAL_CYCLE_SETTINGS_NOT_APPROVED')
    nominal=sum(v[k] for v in values for k in ('green','yellow','red'))
    return dict(nominal_cycle_s=nominal,max_ticks=PRE_EGO_TICKS,
        max_simulation_s=PRE_EGO_S,quantization_frames=9,readback_margin_frames=2)


def natural_restore_not_needed(result):
    return (result.get('status')=='NOT_NEEDED' and result.get('mode')==NATURAL_ENVIRONMENT
        and type(result.get('mutation_count')) is int and result['mutation_count']==0
        and result.get('changed') is False and result.get('errors')==[] and result.get('restored_ids')==[])


def natural_controller_ids(xodr,signal_ids):
    """Verify one distinct controller per group lamp; never infer ordering from IDs."""
    import xml.etree.ElementTree as ET
    ids=set(signal_ids)
    if len(ids)!=len(signal_ids) or len(ids)<2:raise ValueError('P1C_NATURAL_CONTROLLER_BINDING')
    found={}
    for controller in ET.fromstring(xodr).findall('controller'):
        signals={c.get('signalId') for c in controller.findall('control')}
        if signals & ids:
            if len(signals)!=1 or not signals<=ids:raise ValueError('P1C_NATURAL_SHARED_CONTROLLER')
            key=next(iter(signals))
            if key in found:raise ValueError('P1C_NATURAL_AMBIGUOUS_CONTROLLER')
            found[key]=controller.get('id')
    if set(found)!=ids or None in found.values() or len(set(found.values()))!=len(ids):
        raise ValueError('P1C_NATURAL_CONTROLLER_BINDING')
    return found


def natural_red_window(values,target_id,dt_s=.05):
    """Conservative window only when target's own RED stage is visibly active.

    Finished controllers reset elapsed to zero. A single positive elapsed on
    target RED, with every other controller idle RED/zero, identifies its stage
    without assuming controller ordering. All other controllers run before its
    next GREEN. Unknown phases are rejected, not estimated from red_time alone.
    """
    import math
    if (not values or len({v['id'] for v in values})!=len(values)
            or sum(v['id']==target_id for v in values)!=1):raise ValueError('P1C_NATURAL_GROUP')
    for v in values:
        if (v['state']!='Red' or v['frozen'] is not False
                or any(not math.isfinite(v[k]) or v[k]<=0 for k in ('red','yellow','green'))
                or not math.isfinite(v['elapsed']) or v['elapsed']<0):
            raise ValueError('P1C_NATURAL_PHASE_NOT_VERIFIED')
        if v['id']!=target_id and v['elapsed']!=0.:raise ValueError('P1C_NATURAL_PHASE_NOT_VERIFIED')
    target=next(v for v in values if v['id']==target_id)
    if not 0.<target['elapsed']<target['red']:raise ValueError('P1C_NATURAL_PHASE_NOT_VERIFIED')
    lower=target['red']-target['elapsed']+sum(v[k] for v in values if v['id']!=target_id for k in ('green','yellow','red'))
    upper=lower+(1+3*(len(values)-1))*dt_s
    if lower<NATURAL_APPROACH_S+NATURAL_STOP_RESERVE_S or upper>NATURAL_GREEN_WAIT_S:
        raise ValueError('P1C_NATURAL_WINDOW_INSUFFICIENT')
    return dict(red_remaining_lower_s=lower,green_wait_upper_s=upper,
        approach_budget_s=NATURAL_APPROACH_S,stop_reserve_s=NATURAL_STOP_RESERVE_S,
        green_wait_limit_s=NATURAL_GREEN_WAIT_S,meaning='BOUNDED_TEST_ADMISSION_NOT_MEASURED_ARRIVAL')

def load(root):
    root=Path(root);raw=(root/CONFIG).read_bytes();c=json.loads(raw)
    fixed=dict(profile=PROFILE,default_enabled=False,actual_enabled=True,map='Town02',dt_s=.05,
        coordinate_system=COORDINATES,requested_speed_mps=10/3.6,window_s=60.,
        first_point=50,last_point=108,stationary_actor_point=124,road_id=5,lane_id=1,
        route_file='config/m3_urban_town02_candidate.json',signal_profile=SIGNAL,signal_identity='467',
        front_m=2.439901828765869,red_stop_hold_s=1.,
        signal_environment=NATURAL_ENVIRONMENT,pre_ego_signal_gate=PRE_EGO_GATE,
        pre_ego_max_ticks=PRE_EGO_TICKS,pre_ego_simulation_s=PRE_EGO_S,total_simulation_s=TOTAL_SIMULATION_S)
    if any(c.get(k)!=v or type(c.get(k)) is not type(v) for k,v in fixed.items()):raise ValueError('P1C_LIVE_PROFILE')
    for n,k in ((c['route_file'],'route_sha256'),('config/m3_urban_signal_reference.json','signal_reference_sha256'),
                ('config/m3_signal_hsv_temporary.json','color_policy_sha256')):
        if hashlib.sha256((root/n).read_bytes()).hexdigest()!=c[k]:raise ValueError('P1C_STATIC_SOURCE_CHANGED')
    doc=json.loads((root/c['route_file']).read_bytes());points=doc['route'][50:109]
    if any((p['road_id'],p['lane_id'],p['is_junction'])!=(5,1,False) for p in doc['route'][50:125]):
        raise ValueError('P1C_STRAIGHT_APPROACH_ONLY')
    route=Route([Point(p['x_m'],p['y_m'],p['z_m']) for p in points])
    binding=EndpointRouteBinding(PROFILE,hashlib.sha256(raw).hexdigest(),c['route_sha256'],c['route_id'],'Town02',COORDINATES,.05)
    # Monitor at s=3 keeps its front upstream of junction188. Endpoint s=11
    # preserves >2m bumper gap even with .5m endpoint and .5m placement errors.
    return PreparedEndpoint(binding,route,c,points[0],points[-1],doc['route'][124])

def geometry(root,prepared):
    doc=json.loads((Path(root)/prepared.config['route_file']).read_bytes())
    points=doc['route'][50:109];points[0]=dict(points[0],advance_m=0.)
    return dict(route=points,map='Town02',approved_corridor=[[5,1,-1]],
        endpoint_address=[points[-1][k] for k in ('road_id','lane_id','s')],xodr_sha256=doc['xodr_sha256'])

def signal_plan(root,session_id):
    root=Path(root);p=load(root);doc=geometry(root,p)
    ref=json.loads((root/'config/m3_urban_signal_reference.json').read_bytes())['signals'][0]
    if ref['xodr_id']!='467' or len(ref['stop_waypoints'])!=1 or len(ref['lamp_boxes'])!=1:raise ValueError('P1C_SIGNAL_REFERENCE')
    w=ref['stop_waypoints'][0];stop=project_static(p.route,Point(*w['xyz']))
    if (w['road'],w['lane'])!=(5,1) or stop.distance>.15 or not 15.<stop.s<p.route.length-1.:
        raise ValueError('P1C_STOP_GEOMETRY')
    camera=FrontSensorConfig(session_id+'-signal-rgb',session_id+'-signal-rgb','sensor.camera.rgb',session_id+'-hero',
        SensorMount((1.5,0.,2.),(0.,0.,0.)),0.,RgbSpec(1280,720,90.))
    h=json.loads((root/'config/m3_signal_hsv_temporary.json').read_bytes())
    policy=ColorPolicy(tuple((Signal(k.lower()),*v) for k,v in h['hue_bands'].items()),
        h['min_saturation'],h['min_value'],h['minimum_pixels'],h['minimum_fraction'])
    b=dict(identity='467',activate_s=0.,stop_s=stop.s,target=dict(road=5,lane=1,
        stop_world=[w['xyz'][0],-w['xyz'][1],w['xyz'][2]],lamp_world_points=[[x,-y,z] for x,y,z in ref['lamp_boxes'][0]]))
    return PreparedSignalPlan(profile=SIGNAL,route=p.route,route_points=doc['route'],bindings=[b],
        camera=camera,policy=policy,front_m=p.config['front_m'],initial_remote_hold=True)

def require_plan(world,phase,prepared,plan):
    from .scenario_endpoint import require_scope,require_offline
    if plan is not None:plan.verify_integrity()
    from .scenario_integrated import selected,load_plan
    if selected(prepared):
        require_scope(world,phase,prepared)
        authority=getattr(phase.guard,'phase_live_authority',None)
        if authority is not None and plan.sha256!=load_plan(authority.root,phase.binding.session_id,live=True).signal_plan.sha256:
            raise ValueError('INTEGRATED_LIVE_SIGNAL_PLAN')
        return
    if prepared is None or prepared.binding.profile!=PROFILE:
        require_offline(world,phase);return
    require_scope(world,phase,prepared)
    authority=phase.guard.phase_live_authority
    expected=signal_plan(authority.root,phase.binding.session_id)
    if plan is None or plan.sha256!=expected.sha256:raise ValueError('P1C_LIVE_SIGNAL_PLAN')

def supervision(root,prepared,signals):
    return SimpleNamespace(document=geometry(root,prepared),route=prepared.route,signal_plan=signals)
