"""Explicit prepared-route endpoint scope; map geometry is not sensor evidence."""
from dataclasses import dataclass, asdict
import hashlib
import json
import math
from pathlib import Path

from .route import Route
from .types import Point, finite
from .m3_urban_ego import project_static

PROFILE='remote_prepared_endpoint_v1'
PROFILE_20='remote_prepared_endpoint_20kmh_v1'
SIGNAL_PROFILE='remote_route_signal_live10_v1'
F01_PROFILE='remote_pedestrian_stop_live5_v1'
from .pedestrian_resume import PROFILE as RESUME_PROFILE
PROFILES=(PROFILE,PROFILE_20,SIGNAL_PROFILE,F01_PROFILE,RESUME_PROFILE)
SCHEMA='autonomy.scenario.prepared_endpoint.v1'
COORDINATES='project right-handed; CARLA y/yaw negated'
CONFIG='config/scenarios/remote_prepared_endpoint_v1.json'
LIVE_CONFIG='config/scenarios/remote_prepared_endpoint_low_speed_v1.json'
LIVE_CONFIG_20='config/scenarios/remote_prepared_endpoint_20kmh_v1.json'
SCOPE='REMOTE_PREPARED_ENDPOINT'
LIVE_CYCLES=1201


@dataclass(frozen=True)
class EndpointRouteBinding:
    profile: str
    config_sha256: str
    route_sha256: str
    route_id: str
    map_name: str
    coordinates: str
    dt_s: float


def validate_binding(value, binding):
    if (type(value) is not EndpointRouteBinding or value.profile not in PROFILES
            or value.map_name!='Town02' or value.coordinates!=COORDINATES or value.dt_s!=.05
            or not value.route_id or len(value.route_id)>128
            or value.config_sha256!=binding.core_config_sha256):
        raise ValueError('ENDPOINT_ROUTE_BINDING')
    for h in (value.config_sha256,value.route_sha256):
        if len(h)!=64 or any(c not in '0123456789abcdef' for c in h):
            raise ValueError('ENDPOINT_SOURCE_HASH')


@dataclass(frozen=True)
class PreparedEndpoint:
    binding: EndpointRouteBinding
    route: Route
    config: dict
    start: dict
    end: dict
    stationary_actor: dict

    def verify(self, world, binding):
        validate_binding(self.binding,binding)
        if world.id!=binding.world_id or world.get_map().name.split('/')[-1]!=self.binding.map_name:
            raise ValueError('ENDPOINT_WORLD_MAP_BINDING')
        settings=world.get_settings()
        if not settings.synchronous_mode or settings.fixed_delta_seconds!=.05:
            raise ValueError('ENDPOINT_TICK_BINDING')

    def proof(self, ego, hint=0):
        p=self.route.project(ego.position,hint)
        if p.distance>1. or abs(p.lateral)>1. or not -.5<=p.s<=self.route.length+.5:
            raise ValueError('ENDPOINT_SENSOR_ROUTE_CORRIDOR')
        return dict(binding=asdict(self.binding),progress_m=p.s,remaining_m=self.route.length-p.s,
                    route_length_m=self.route.length,segment=p.segment)


def load_prepared_endpoint(root, *, profile, live=False):
    if profile not in PROFILES:raise ValueError('EXPLICIT_ENDPOINT_PROFILE_REQUIRED')
    if type(live) is not bool:raise ValueError('ENDPOINT_EXPLICIT_LIVE_SELECTION')
    if profile==PROFILE_20 and not live:raise ValueError('ENDPOINT_20_EXPLICIT_LIVE_CONFIG_REQUIRED')
    if profile==RESUME_PROFILE:
        if not live:raise ValueError('F01_RESUME_EXPLICIT_LIVE_REQUIRED')
        from .scenario_pedestrian_resume import load
        return load(root)
    if profile==F01_PROFILE:
        if not live:raise ValueError('F01_EXPLICIT_LIVE_REQUIRED')
        from .scenario_pedestrian_trial import load
        return load(root)
    if profile==SIGNAL_PROFILE:
        if not live:raise ValueError('SIGNAL_EXPLICIT_LIVE_REQUIRED')
        from .scenario_signal_trial import load
        return load(root)
    root=Path(root);raw=(root/(LIVE_CONFIG_20 if profile==PROFILE_20 else LIVE_CONFIG if live else CONFIG)).read_bytes();c=json.loads(raw)
    expected=dict(profile=profile,default_enabled=False,actual_enabled=live,map='Town02',
        coordinate_system=COORDINATES,dt_s=.05,road_id=12,lane_id=-1,
        requested_speed_mps=(10 if live and profile==PROFILE else 20)/3.6,position_tolerance_m=.5,stop_speed_mps=.2,stop_hold_s=1.,
        window_s=(60. if live else 120.),lead_sensor_scope='DISABLED_CLOSED_PREPARED_SCENE_NOT_FREE_SPACE',
        actor_policy='SR_OWNED_STATIONARY_MONITOR_BEYOND_ENDPOINT',minimum_actor_gap_m=2.)
    if any(c.get(k)!=v or type(c.get(k)) is not type(v) for k,v in expected.items()):
        raise ValueError('ENDPOINT_CONFIG_CONTRACT')
    if profile==PROFILE_20 and any(c.get(k)!=v for k,v in dict(first_point=0,last_point=30,
            stationary_actor_point=40,speed_caution_kmh=25.,cruise_band_kmh=[19.,21.],cruise_hold_s=3.).items()):
        raise ValueError('ENDPOINT_20_ROUTE_SPEED_CONTRACT')
    if c['owners']!={'world':'scenario_runner','vehicles':'scenario_runner','tick':'scenario_runner','sensors':'project_sensor_adapter'}:
        raise ValueError('ENDPOINT_OWNER_CONTRACT')
    routepath=(root/c['route_file']).resolve()
    if not routepath.is_relative_to((root/'config').resolve()):raise ValueError('ENDPOINT_ROUTE_PATH')
    rawroute=routepath.read_bytes()
    if hashlib.sha256(rawroute).hexdigest()!=c['route_sha256']:raise ValueError('ENDPOINT_ROUTE_SOURCE_CHANGED')
    doc=json.loads(rawroute)
    if doc['map']!=c['map'] or doc['dt']!=.05 or doc['source']!='ground_truth_map':
        raise ValueError('ENDPOINT_MAP_ROUTE_CONTRACT')
    lo,hi,park=(c[k] for k in ('first_point','last_point','stationary_actor_point'))
    if any(type(n) is not int for n in (lo,hi,park)) or not 0<=lo<hi<park<len(doc['route']):
        raise ValueError('ENDPOINT_ROUTE_BOUNDS')
    points=doc['route'][lo:hi+1]
    if any((p['road_id'],p['lane_id'])!=(c['road_id'],c['lane_id']) for p in doc['route'][lo:park+1]):
        raise ValueError('ENDPOINT_LANE_BINDING')
    route=Route([Point(p['x_m'],p['y_m'],p['z_m']) for p in points])
    if any(not finite(c[k]) or c[k]<=0 for k in ('wheelbase_m','max_steer_rad')):raise ValueError('ENDPOINT_GEOMETRY')
    b=EndpointRouteBinding(profile,hashlib.sha256(raw).hexdigest(),c['route_sha256'],c['route_id'],c['map'],COORDINATES,.05)
    return PreparedEndpoint(b,route,c,points[0],points[-1],doc['route'][park])


def check_reply(proof, binding, prepared, ego):
    if proof.get('binding')!=asdict(prepared.binding):raise ValueError('ENDPOINT_REPLY_ROUTE')
    validate_binding(prepared.binding,binding)
    p=project_static(prepared.route,ego.position)
    expected=prepared.proof(ego,p.segment)
    if proof!=expected:raise ValueError('ENDPOINT_REPLY_PROGRESS')


def speed_evidence(rows):
    """20kmh trial measurement only; caution never bypasses safety or causes Abort.

    Only confirmed normal readbacks count. GT and sensor remain separate; both
    must stay in the 19..21kmh band for three simulation seconds. No interpolation.
    """
    peak_gt=peak_sensor=hold=best=0.;previous=None;start=None;cautions=[]
    for row in rows:
        clock=row['clock'];g=row['gt_speed_mps']*3.6;s=row['sensor_speed_mps']*3.6
        if not all(finite(x) for x in (g,s,clock['timestamp_s'])):raise ValueError('ENDPOINT_SPEED_EVIDENCE_NONFINITE')
        peak_gt=max(peak_gt,g);peak_sensor=max(peak_sensor,s)
        if max(g,s)>=25.:
            cautions.append(dict(request_id=row['request_id'],clock=clock,gt_kmh=g,sensor_kmh=s,reason='SPEED_CAUTION'))
        continuous=(previous is not None and clock['frame']==previous['frame']+1
                    and abs(clock['timestamp_s']-previous['timestamp_s']-.05)<1e-6)
        if 19.<=g<=21. and 19.<=s<=21.:
            if start is None or not continuous:start=clock['timestamp_s']
            hold=clock['timestamp_s']-start;best=max(best,hold)
        else:start=None
        previous=clock
    return dict(target_kmh=20.,band_kmh=[19.,21.],required_hold_s=3.,max_band_hold_s=best,
        peak_gt_kmh=peak_gt,peak_sensor_kmh=peak_sensor,
        target_band_reached=peak_gt>=19. and peak_sensor>=19.,
        exact_20_reached_gt=peak_gt>=20.,exact_20_reached_sensor=peak_sensor>=20.,
        cruise_hold_pass=best>=3.-1e-6,speed_caution_count=len(cautions),speed_cautions=cautions,
        caution_is_automatic_failure=False,source='CONFIRMED_NORMAL_READBACKS; GT and sensor separately recorded')


def require_offline(world, phase):
    """No actual activation capability: neither historical nor C7 authority works."""
    from threading import get_ident
    if (getattr(world,'evidence_source',None)!='TEST_DOUBLE_NOT_CARLA' or phase is None
            or phase.guard.offline_only is not True or phase.owner_thread!=get_ident()
            or any(getattr(phase.guard,k,None) is not None for k in ('phase_live_authority','phase_test_authority'))
            or phase.binding.world_id!=world.id):
        raise ValueError('ENDPOINT_ACTUAL_DISABLED_OR_INVALID_OWNER')


def require_scope(world, phase, prepared=None):
    """Only sealed P1A live authority can open the low-speed route; C7 cannot."""
    from threading import get_ident
    authority=getattr(getattr(phase,'guard',None),'phase_live_authority',None)
    if authority is None:
        require_offline(world,phase)
        if prepared is not None and prepared.config['actual_enabled']:
            raise ValueError('ENDPOINT_LIVE_AUTHORITY_REQUIRED')
        return
    from .adapters.scenario_live3_authority import require
    require(authority,phase.binding,'peer');authority.world(world)
    if (phase.owner_thread!=get_ident() or phase.guard.offline_only or
            authority.approval['phase_brake_profile'] not in PROFILES or
            authority.approval['requested_speed_kmh']!=(4 if authority.approval['phase_brake_profile']==F01_PROFILE else 20 if authority.approval['phase_brake_profile'] in (PROFILE_20,RESUME_PROFILE) else 10)):
        raise ValueError('ENDPOINT_LIVE_SCOPE')
    from .scenario_integrated import prepared_from_approval
    expected=prepared_from_approval(authority.root,authority.approval)
    if phase.binding.core_config_sha256!=expected.binding.config_sha256 or (prepared is not None and (
            prepared.binding!=expected.binding or prepared.config!=expected.config or
            prepared.route.points!=expected.route.points or prepared.start!=expected.start or
            prepared.stationary_actor!=expected.stationary_actor)):
        raise ValueError('ENDPOINT_LIVE_ROUTE_BINDING')


def preparation_config(prepared, base):
    """Retain the official SR two-actor owner and existing settling criteria."""
    import copy
    result=copy.deepcopy(base)
    from .scenario_integrated import selected
    if selected(prepared):result['route_file']='config/routes/integrated_demo_v1.json'
    if prepared.binding.profile==RESUME_PROFILE:result['actors'].pop('lead')
    for role,point in ((('hero',prepared.start),) if prepared.binding.profile==RESUME_PROFILE else (('hero',prepared.start),('lead',prepared.stationary_actor))):
        result['actors'][role].update(carla_x_m=point['x_m'],carla_y_m=-point['y_m'],
            carla_spawn_z_m=.5,carla_yaw_rad=-point['yaw_rad'])
    return result


def verify_map(world, api, prepared):
    """Read-only map binding before SR actors; not perception/free-space proof."""
    roadmap=world.get_map(); rows=[]
    if roadmap.name.split('/')[-1]!=prepared.binding.map_name:raise ValueError('ENDPOINT_MAP_MISMATCH')
    points=prepared.route.points if prepared.binding.profile==RESUME_PROFILE else (*prepared.route.points,Point(prepared.stationary_actor['x_m'],prepared.stationary_actor['y_m'],prepared.stationary_actor['z_m']))
    for point in points:
        wp=roadmap.get_waypoint(api.Location(x=point.x_m,y=-point.y_m,z=point.z_m),project_to_road=False)
        if wp is None:raise ValueError('ENDPOINT_MAP_POINT_NOT_ON_ROAD')
        location=wp.transform.location
        error=math.hypot(location.x-point.x_m,-location.y-point.y_m)
        yaw=-math.radians(wp.transform.rotation.yaw)
        heading_error=abs(math.atan2(math.sin(yaw-prepared.start['yaw_rad']),math.cos(yaw-prepared.start['yaw_rad'])))
        rows.append(dict(road=wp.road_id,lane=wp.lane_id,junction=wp.is_junction,error_m=error,heading_error_rad=heading_error))
        if (wp.road_id,wp.lane_id)!=(prepared.config['road_id'],prepared.config['lane_id']) or wp.is_junction or error>.5 or heading_error>.05:
            raise ValueError('ENDPOINT_ACTUAL_MAP_ROUTE_MISMATCH:'+json.dumps(rows[-1]))
    return dict(world_id=world.id,map=roadmap.name,route_binding=asdict(prepared.binding),points=rows,
        scope='MAP_GEOMETRY_ONLY; dynamic traffic veto remains in actuation')
