"""Explicit F01 selection on the existing prepared route, OFFLINE only."""
from dataclasses import asdict
from math import sqrt,isclose,isfinite,atan2,sin,cos
from .scenario_turns import digest
from .crossing_yield import ConflictZone
from .m3_conflict_core import route_conflict_entry
from .pedestrian_stop import PedestrianStopHold

SCHEMA='autonomy.scenario.pedestrian_stop.v1'
LEAD_SCHEMA='autonomy.scenario.pedestrian_moving_lead.v1'
LEAD_POLICY='moving_lead_hold_v1'

def config(prepared):
    c=prepared.config.get('f01')
    from .pedestrian_resume import PROFILE as RP,POLICY
    if prepared.binding.profile==RP:
        if c is None or c['profile']!=POLICY or c['sha256']!=digest({k:v for k,v in c.items() if k!='sha256'}):raise ValueError('F01_RESUME_SELECTION')
        return c
    if c is None:return None
    expected={'profile','zone','front_m','half_width_m','max_age_s','sha256'}
    if 'lead_policy' in c:
        expected.add('lead_policy')
        if c['lead_policy']!=LEAD_POLICY:raise ValueError('F01_LEAD_SELECTION')
        # P1E distance/relative-speed semantics are straight-route only. Signed
        # total yaw is insufficient: two opposite turns can cancel each other.
        headings=[atan2(b.y_m-a.y_m,b.x_m-a.x_m) for a,b in zip(prepared.route.points,prepared.route.points[1:])]
        if not headings or any(abs(atan2(sin(h-headings[0]),cos(h-headings[0])))>.01 for h in headings):
            raise ValueError('F01_LEAD_STRAIGHT_ROUTE_ONLY')
    if (set(c)!=expected
            or c['profile']!='pedestrian_stop_hold_v1' or c['max_age_s']!=.1
            or c['sha256']!=digest({k:v for k,v in c.items() if k!='sha256'})
            or (prepared.config['actual_enabled'] and prepared.binding.profile!='remote_pedestrian_stop_live5_v1') or not 0<c['front_m']<10
            or not 0<c['half_width_m']<5):raise ValueError('F01_SELECTION')
    if route_conflict_entry(prepared.route,ConflictZone(**c['zone']),c['half_width_m']) is None:
        raise ValueError('F01_ZONE_NOT_ON_ROUTE')
    return c


def with_lead(prepared):
    from .scenario_integrated import selected
    if selected(prepared):return True
    c=config(prepared) if prepared is not None else None
    return c is not None and c.get('lead_policy')==LEAD_POLICY


def validate_lead_packet(selection,packet,clock):
    """Both features must be from the same original RGB/Radar production frame."""
    from .ros2_contract import _scenario_selection
    _scenario_selection(selection,clock)
    for e in packet.evidence:
        if (tuple(e.origins[:2])!=selection.evidence.origins or
                (e.stamp.frame,e.stamp.timestamp_s)!=(selection.observation.stamp.frame,selection.observation.stamp.timestamp_s)):
            raise ValueError('F01_LEAD_OBSERVATION_MIX')


def check_lead_target(target,request):
    """Stateless reply ceiling, using the existing lead policy, not another owner."""
    from .behavior import decide,BehaviorConfig
    from .types import WorldState,RouteProgress,TrafficSignalObservation,Signal
    ego=request.estimate.ego
    world=WorldState(ego,request.selection.observation,
        TrafficSignalObservation(False,Signal.UNKNOWN,None,ego.stamp),
        RouteProgress(target.target,0.,False,ego.stamp),ego.stamp)
    ceiling=decide(world,BehaviorConfig())
    if target.speed_mps>ceiling.speed_mps or 'lead_gap_limit' not in target.reasons:
        raise ValueError('F01_LEAD_TARGET_CAP')

def owner(prepared,binding):
    from .scenario_integrated import selected
    if selected(prepared):
        from .integrated_pedestrian_stage import IntegratedPedestrianStage
        return IntegratedPedestrianStage(prepared,binding)
    c=config(prepared)
    from .pedestrian_resume import PROFILE as RP,PedestrianObservedResume
    if prepared.binding.profile==RP:
        if prepared.config.get('resume_policy')=='pedestrian_one_shot_yield_v1':
            from .pedestrian_one_shot import OneShotYield
            return OneShotYield(prepared,binding)
        return PedestrianObservedResume(prepared,binding)
    return PedestrianStopHold(prepared.route,ConflictZone(**c['zone']),binding=binding,config=c,
                              front_m=c['front_m'],half_width_m=c['half_width_m'])

def check(proof,target,packet,clock):
    from .ros2_contract import _scenario_value
    from .types import MotionTarget
    fields={'reason','held','zone_gap_m','measurement_frame','observation_status','clearance','actual','base_target'}
    if set(proof)!=fields or type(proof['held']) is not bool or not isfinite(proof['zone_gap_m']):raise ValueError('F01_PROOF')
    e=packet.evidence[1];held=proof['held'];gap=proof['zone_gap_m']
    capacity=any(v.reason=='CONFLICT_CAPACITY_STOP' for v in packet.evidence)
    required=capacity or e.status=='RISK' or not e.stamp.fresh(clock.timestamp_s,.1,clock.frame) or gap<=2
    reason='pedestrian_capacity_stop_latched' if capacity else 'pedestrian_risk_latched' if e.status=='RISK' else 'pedestrian_stop_latched' if held else 'pedestrian_unverified_boundary_approach'
    b=_scenario_value(proof['base_target'],MotionTarget,wire=True)
    cap=0. if held else sqrt(4*max(0.,gap-2))
    if (required and not held or proof['reason']!=reason or proof['measurement_frame']!=e.stamp.frame
            or proof['observation_status']!=e.status or proof['clearance']!='NOT_PROVEN' or proof['actual']!='NOT_RUN'
            or target.speed_mps!=min(b.speed_mps,cap) or target.stop_required!=(b.stop_required or target.speed_mps==0)
            or target.reasons!=(*b.reasons,reason) or target.target!=b.target or target.stamp!=b.stamp
            or target.behavior!=b.behavior):raise ValueError('F01_TARGET_PROOF')

def check_geometry(prepared,proof,ego,packet):
    c=config(prepared)
    if packet.config_sha256!=c['sha256'] or asdict(packet.zone)!=c['zone']:raise ValueError('F01_CONFIG_BINDING')
    gap=route_conflict_entry(prepared.route,packet.zone,c['half_width_m'])-prepared.route.project(ego.position).s-c['front_m']
    if not isclose(gap,proof['zone_gap_m'],abs_tol=1e-6):raise ValueError('F01_GEOMETRY_PROOF')
