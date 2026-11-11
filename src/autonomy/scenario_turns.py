"""P1D explicit prepared turns. Static map geometry is never sensor evidence.

No new Controller, planner, participant, or actual activation capability. The
endpoint binding retains its termination role; the separate turn schema binds
the selected geometry and optional P1C signal plan to that endpoint.
"""
from dataclasses import dataclass, asdict, replace
import copy
import hashlib
import json
import math
from pathlib import Path

from .types import Point, Source, Signal, TrafficSignalObservation, finite
from .route import Route
from .m3_urban_ego import project_static
from .scenario_endpoint import PreparedEndpoint, EndpointRouteBinding, PROFILE as ENDPOINT, COORDINATES

SCHEMA = 'autonomy.scenario.prepared_turn.v1'
MAP_SCHEMA = 'autonomy.scenario.prepared_map_route.v1'
MAP_PROFILE = 'remote_prepared_map_route_v1'
PROFILES = {'remote_prepared_left_v1': 'LEFT', 'remote_prepared_right_v1': 'RIGHT'}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


@dataclass(frozen=True)
class TurnBinding:
    profile: str
    plan_sha256: str
    route_sha256: str
    coordinates: str
    signal_plan_sha256: str | None


def validate_binding(value, endpoint, signals):
    if (type(value) is not TurnBinding or value.profile not in (*PROFILES,MAP_PROFILE) or value.coordinates != COORDINATES
            or value.route_sha256 != endpoint.route_sha256
            or value.signal_plan_sha256 != (signals.plan_sha256 if signals is not None else None)):
        raise ValueError('TURN_REQUEST_BINDING')
    if value.profile==MAP_PROFILE and signals is None:raise ValueError('MAP_ROUTE_SIGNAL_BINDING_REQUIRED')
    for h in (value.plan_sha256, value.route_sha256):
        if len(h) != 64 or any(c not in '0123456789abcdef' for c in h):raise ValueError('TURN_HASH')


class PreparedTurnPlan:
    def __init__(self, *, profile, document, stationary_actor, vehicle_config, signal_plan=None,
                 evidence='SYNTHETIC_FIXTURE_NOT_MAP'):
        if profile not in PROFILES or document.get('turn') != PROFILES[profile] or document.get('map') != 'Town02':
            raise ValueError('TURN_EXPLICIT_ROUTE_SELECTION')
        self._initialize(profile,document,stationary_actor,vehicle_config,signal_plan,evidence)

    def _initialize(self,profile,document,stationary_actor,vehicle_config,signal_plan,evidence):
        from .m3_urban import curvature_profile
        if signal_plan is not None:signal_plan.verify_integrity()
        self.document = copy.deepcopy(document)
        points = self.document['route']
        corridor = self.document['approved_corridor']
        observed = []
        for i, p in enumerate(points):
            if (any(type(p[k]) is not int for k in ('road_id','lane_id','junction_id','section_id'))
                    or p['lane_id'] == 0 or type(p['is_junction']) is not bool
                    or p['is_junction'] != (p['junction_id'] != -1)
                    or not all(finite(p[k]) for k in ('x_m','y_m','z_m','yaw_rad','s','lane_width_m','advance_m'))
                    or p['lane_width_m'] <= 0):raise ValueError('TURN_ROUTE_GEOMETRY')
            key=[p[k] for k in ('road_id','lane_id','junction_id')]
            if not observed or observed[-1]!=key:observed.append(key)
            if i:
                a=points[i-1];dx=p['x_m']-a['x_m'];dy=p['y_m']-a['y_m'];d=math.hypot(dx,dy)
                if (not 0 < d <= 1.05 or not 0 < p['advance_m'] <= 1.
                        or abs(math.remainder(math.atan2(dy,dx)-a['yaw_rad'],2*math.pi))>.2
                        or abs(math.remainder(p['yaw_rad']-a['yaw_rad'],2*math.pi))>.2):
                    raise ValueError('TURN_ROUTE_DISCONTINUITY')
        if len(points)<3 or observed!=corridor or len({tuple(x) for x in corridor})!=len(corridor):
            raise ValueError('TURN_CORRIDOR_ORDER')
        angle=sum(math.remainder(b['yaw_rad']-a['yaw_rad'],2*math.pi) for a,b in zip(points,points[1:]))
        if profile in PROFILES and not .2 < angle*(1 if document['turn']=='LEFT' else -1) < math.pi:
            raise ValueError('TURN_DIRECTION_MISMATCH')
        self.route=signal_plan.route if signal_plan is not None else Route([Point(p['x_m'],p['y_m'],p['z_m']) for p in points])
        if self.route.points!=tuple(Point(p['x_m'],p['y_m'],p['z_m']) for p in points):raise ValueError('TURN_SIGNAL_ROUTE')
        self.signal_plan=signal_plan;self.profile=profile;self.evidence=evidence
        self.caps=tuple(curvature_profile(self.route,[p['yaw_rad'] for p in points]))
        self.yaw_change=angle
        raw_hash=digest(self.document)
        c=copy.deepcopy(vehicle_config)
        c.update(actual_enabled=bool(c.get('actual_enabled')) if c.get('integration')=='town02_integrated_demo_v1' else False,default_enabled=False,turn_profile=profile,route_sha256=raw_hash,
                 requested_speed_mps=20/3.6,route_id=('map-route-' if profile==MAP_PROFILE else 'p1d-')+profile,coordinate_system=COORDINATES)
        for k in ('road_id','lane_id','first_point','last_point','stationary_actor_point','route_file'):c.pop(k,None)
        self.binding=TurnBinding(profile,digest(dict(document=self.document,config=c,monitor=stationary_actor,
            signal_plan=signal_plan.sha256 if signal_plan is not None else None,evidence=evidence)),raw_hash,COORDINATES,
            signal_plan.sha256 if signal_plan is not None else None)
        # Endpoint is a termination contract, NOT an assertion of road12 geometry.
        from .scenario_integrated import selected,NAME
        integrated=c.get('integration')==NAME
        if integrated:c.update(route_id=NAME,road_id=19,lane_id=-1)
        b=EndpointRouteBinding('remote_pedestrian_resume20_v1' if integrated else ENDPOINT,digest(dict(config=c,turn=asdict(self.binding))),raw_hash,c['route_id'],'Town02',COORDINATES,.05)
        self.prepared=PreparedEndpoint(b,self.route,c,points[0],points[-1],copy.deepcopy(stationary_actor))
        self._integrity_sha256=digest(self._integrity_payload())

    def _integrity_payload(self):
        p=self.prepared
        return dict(document=self.document,profile=self.profile,evidence=self.evidence,
            binding=asdict(self.binding),endpoint_binding=asdict(p.binding),config=p.config,
            start=p.start,end=p.end,monitor=p.stationary_actor,caps=self.caps,yaw_change=self.yaw_change,
            route=dict(points=[asdict(v) for v in self.route.points],lengths=self.route.lengths,
                cumulative=self.route.cumulative,length=self.route.length),
            signal_plan=self.signal_plan.sha256 if self.signal_plan is not None else None)

    def verify_integrity(self):
        """Keep the selected plan's original contents; never reseal a mutation."""
        try:
            if self.signal_plan is not None:self.signal_plan.verify_integrity()
            valid=(self.prepared.route is self.route
                and (self.signal_plan is None or self.signal_plan.route is self.route)
                and digest(self._integrity_payload())==self._integrity_sha256)
        except (AttributeError, TypeError, ValueError, OverflowError) as exc:
            raise ValueError('TURN_PLAN_CONTENT_CHANGED') from exc
        if not valid:raise ValueError('TURN_PLAN_CONTENT_CHANGED')

    def proof(self, ego, clock):
        self.verify_integrity()
        if (ego.stamp.source not in (Source.SENSOR,Source.DERIVED) or not ego.stamp.valid
                or ego.stamp.frame!=clock.frame or ego.stamp.timestamp_s!=clock.timestamp_s
                or not all(finite(v) for v in (ego.speed_mps,ego.yaw_rad)) or ego.speed_mps<0):
            raise ValueError('TURN_CURRENT_SENSOR_POSE_REQUIRED')
        p=project_static(self.route,ego.position);row=self.document['route'][p.segment]
        self.prepared.proof(ego,p.segment)
        error=math.remainder(ego.yaw_rad-row['yaw_rad'],2*math.pi)
        if abs(error)>.35:raise ValueError('TURN_HEADING_CORRIDOR')
        return dict(binding=asdict(self.binding),segment=p.segment,progress_m=p.s,
            road_id=row['road_id'],lane_id=row['lane_id'],junction_id=row['junction_id'],
            curve_cap_mps=min(self.caps[p.segment:p.segment+2]),
            lookahead=asdict(self.route.at(p.s+4.+.3*ego.speed_mps)))

    def constrain(self, world, target, clock):
        from .m3_urban import constrained_target, straight_lead_guard
        proof=self.proof(world.ego,clock)
        if world.lead is not None:
            from .scenario_pedestrian import with_lead
            from .scenario_integrated import selected,validate_lead_scope
            if selected(self.prepared):
                validate_lead_scope(self.prepared,world.ego,world.lead)
            reason=straight_lead_guard(world.lead,0. if selected(self.prepared) else self.yaw_change,expected_lead=with_lead(self.prepared))
            if reason:raise ValueError(reason)
        # P1C owns UNKNOWN hold. Do not turn UNKNOWN into GREEN or bypass it.
        geometry_world=world
        if world.signal.relevant and (not world.signal.stamp.valid or world.signal.state is Signal.UNKNOWN):
            geometry_world=replace(world,signal=TrafficSignalObservation(False,Signal.UNKNOWN,None,world.ego.stamp))
        cap,_,_=constrained_target(geometry_world,proof['curve_cap_mps'],self.route.length-proof['progress_m'],
                                  lead_enabled=world.lead is not None)
        if cap.speed_mps<target.speed_mps:
            target=replace(target,speed_mps=cap.speed_mps,stop_required=cap.stop_required,
                reasons=tuple(dict.fromkeys((*target.reasons,*cap.reasons))))
        return target,proof

    def check_reply(self, detail, command, ego, clock):
        proof=self.proof(ego,clock);t=detail['target']
        if (detail.get('prepared_turn')!=proof or t['speed_mps']>proof['curve_cap_mps']+1e-9
                or t['target']!=proof['lookahead']):raise ValueError('TURN_REPLY_GEOMETRY_OR_CAP')
        if not t['stop_required']:
            p=t['target'];dx=p['x_m']-ego.position.x_m;dy=p['y_m']-ego.position.y_m
            local_y=-math.sin(ego.yaw_rad)*dx+math.cos(ego.yaw_rad)*dy
            if abs(local_y)>1e-7 and command.steer*local_y<=0:raise ValueError('TURN_WRONG_STEERING_DIRECTION')


class PreparedMapRoute(PreparedTurnPlan):
    """Explicit offline common route contract; map validation stays in adapter.

    Supports multiple lane-follow/connector segments without claiming that
    missing signal geometry means signal-free. This is not actual authority.
    """
    def __init__(self, *, document, stationary_actor, vehicle_config, signal_plan,
                 signal_coverage):
        if (document.get('map')!='Town02' or not document.get('xodr_sha256')
                or signal_coverage not in ('SYNTHETIC_OFFLINE_BOUND','SAVED_EVIDENCE_OFFLINE_BOUND','DEMO_ENVIRONMENT_GATED_V1') or signal_plan is None):
            raise ValueError('MAP_ROUTE_SIGNAL_BINDING_REQUIRED')
        integrated=signal_coverage=='DEMO_ENVIRONMENT_GATED_V1'
        if integrated and (vehicle_config.get('integration')!='town02_integrated_demo_v1' or type(vehicle_config.get('actual_enabled')) is not bool):raise ValueError('DEMO_EXPLICIT_SCOPE')
        window=180. if integrated else 120.
        if vehicle_config.get('window_s')!=window or vehicle_config.get('dt_s')!=.05:
            raise ValueError('MAP_ROUTE_FINITE_WINDOW_REQUIRED')
        if signal_coverage=='SAVED_EVIDENCE_OFFLINE_BOUND':
            proof=vehicle_config.get('saved_route_binding',{})
            if (proof.get('status')!='BOUND_STATIC_OFFLINE' or proof.get('issues')!=[]
                    or proof.get('actual')!='NOT_RUN' or proof.get('runtime_binding')!='RUNTIME_REBIND_REQUIRED'
                    or proof.get('map_sha256')!=document['xodr_sha256']
                    or proof.get('generation_sha256')!=document.get('generation_sha256')
                    or digest(proof.get('body',{}).get('monitor'))!=digest(stationary_actor)):
                raise ValueError('MAP_ROUTE_SAVED_EVIDENCE_REQUIRED')
        self._initialize(MAP_PROFILE,document,stationary_actor,vehicle_config,signal_plan,
                         'SAVED_MAP_GEOMETRY_SYNTHETIC_SIGNAL_BINDING_NOT_ACTUAL' if signal_coverage=='SYNTHETIC_OFFLINE_BOUND'
                         else 'SAVED_MAP_AND_HISTORICAL_STATIC_BINDING_RUNTIME_REBIND_REQUIRED')
        # A necessary lower bound, not a promise of completion within 120 s.
        minimum=sum(d/min(20/3.6,a,b) for d,a,b in zip(self.route.lengths,self.caps,self.caps[1:]))
        if minimum+self.prepared.config['stop_hold_s']>=window:
            raise ValueError('MAP_ROUTE_CANNOT_FIT_FINITE_WINDOW')

    def constrain(self,world,target,clock):
        # Multiple turns can cancel signed yaw; that never validates curved lead metrics.
        from .scenario_pedestrian import with_lead
        if world.lead is not None and world.lead.exists and not with_lead(self.prepared):raise ValueError('MAP_ROUTE_LEAD_UNSUPPORTED')
        return super().constrain(world,target,clock)


def load_turn_plan(root, *, profile, stationary_actor, signal_plan=None):
    root=Path(root);c=json.loads((root/'config/scenarios/remote_prepared_turns_v1.json').read_bytes())
    if c['default_enabled'] is not False or c['actual_enabled'] is not False or profile not in PROFILES:
        raise ValueError('TURN_OFFLINE_PROFILE_REQUIRED')
    source=c['routes'][PROFILES[profile]]
    if source is None:raise ValueError('TURN_CANONICAL_MAP_ROUTE_NOT_AVAILABLE')
    path=(root/source['file']).resolve()
    if not path.is_relative_to((root/'config').resolve()):raise ValueError('TURN_ROUTE_PATH')
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=source['sha256']:raise ValueError('TURN_ROUTE_SOURCE_CHANGED')
    base=json.loads((root/'config/scenarios/remote_prepared_endpoint_v1.json').read_bytes())
    return PreparedTurnPlan(profile=profile,document=json.loads(raw),stationary_actor=stationary_actor,
        vehicle_config=base,signal_plan=signal_plan,evidence='SAVED_MAP_GEOMETRY_NOT_CURRENT_WORLD')
