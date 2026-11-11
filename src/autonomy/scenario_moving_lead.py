"""P1E straight moving-lead opt-in. Existing v1 lead wire, no actuator or GT.

This is normal yield-state memory, not object tracking or fault recovery.
Frame-local bbox indices are deliberately never used as persistent identity.
"""
from dataclasses import dataclass, replace
import hashlib
import json
import math
from pathlib import Path

from .behavior import BehaviorConfig
from .m3_follow import lead_input_error

PROFILE = 'remote_straight_moving_lead_v1'
CONFIG = 'config/scenarios/remote_straight_moving_lead_v1.json'
LIVE_CONFIG = 'config/scenarios/remote_straight_moving_lead_live10_v1.json'
SCOPE = 'REMOTE_MOVING_LEAD_LIMITED'
LIVE_CYCLES = 601


@dataclass(frozen=True)
class MovingLeadPlan:
    route: object
    layout: dict
    config: dict
    sha256: str
    signal_plan: object = None

    def verify_binding(self, binding):
        if binding.core_config_sha256 != self.sha256:
            raise ValueError('MOVING_LEAD_PLAN_BINDING')


def load_moving_lead(root, *, signal_plan=None, live=False):
    from .adapters.scenario_bridge import load_stationary_lead_layout
    root = Path(root)
    payload = (root / CONFIG).read_bytes()
    config = json.loads(payload)
    expected = dict(profile=PROFILE, default_enabled=False, actual_enabled=False,
        requested_speed_mps=20/3.6, lead_max_speed_mps=10/3.6,
        scene_owner='scenario_runner', window_s=18.,
        stages=[dict(after_follow_active_s=t, speed_mps=s) for t,s in
                ((0.,2.),(4.,.5),(7.,0.),(10.,1.5))])
    if config != expected:
        raise ValueError('MOVING_LEAD_OFFLINE_CONFIG')
    if live:
        live_bytes=(root/LIVE_CONFIG).read_bytes();trial=json.loads(live_bytes)
        if trial!=dict(profile=PROFILE,requested_speed_mps=10/3.6,window_s=30.,restart_after_active_s=12.):
            raise ValueError('MOVING_LEAD_LIVE_TRIAL_CONFIG')
        if signal_plan is not None:raise ValueError('MOVING_LEAD_LIVE_SIGNAL_NOT_SELECTED')
        config={**config,'actual_enabled':True,'requested_speed_mps':trial['requested_speed_mps'],
            'window_s':trial['window_s'],'stages':[dict(v) for v in config['stages']]}
        config['stages'][-1]['after_follow_active_s']=trial['restart_after_active_s']
        payload+=live_bytes
    layout, route = load_stationary_lead_layout(root)
    headings = [math.atan2(b.y_m-a.y_m,b.x_m-a.x_m)
                for a,b in zip(route.points,route.points[1:])]
    if not headings or any(abs(math.atan2(math.sin(h-headings[0]),math.cos(h-headings[0])))>.01 for h in headings):
        raise ValueError('MOVING_LEAD_STRAIGHT_ROUTE_ONLY')
    if signal_plan is not None:
        if signal_plan.route.points != route.points:raise ValueError('MOVING_LEAD_SIGNAL_ROUTE')
        route = signal_plan.route
    digest = hashlib.sha256(payload + (root/'config/scenarios/m4_town02_stationary_lead.json').read_bytes()
        + (root/layout['route_file']).read_bytes()
        + (signal_plan.sha256.encode() if signal_plan is not None else b'')).hexdigest()
    return MovingLeadPlan(route,layout,config,digest,signal_plan)


class MovingLeadHold:
    def __init__(self):
        self.last = None
        self.ids = None
        self.holding = False
        self.departures = 0

    def bind(self, estimate, selection, clock):
        from .ros2_contract import _scenario_selection
        _scenario_selection(selection,clock)  # strict existing vehicle/lineage/finite support contract
        if lead_input_error(selection,clock):raise ValueError('MOVING_LEAD_INVALID_INPUT')
        obs = selection.observation
        diag = selection.diagnostics
        if min(diag['supporting_point_count'],diag['velocity_supporting_point_count']) < 6:
            raise ValueError('MOVING_LEAD_RADAR_SUPPORT')
        ids = tuple(o.sensor_id for o in selection.evidence.origins)
        if self.ids is not None and ids != self.ids:raise ValueError('MOVING_LEAD_SENSOR_IDENTITY')
        self.ids = ids
        key = (obs.stamp.frame,obs.stamp.timestamp_s)
        if self.last is not None and (key[0]<self.last[0][0] or key[1]<self.last[0][1]):
            raise ValueError('MOVING_LEAD_OBSERVATION_REGRESSION')
        new = self.last is None or key != self.last[0]
        if new and self.last is not None and (key[0]<=self.last[0][0] or key[1]<=self.last[0][1]):
            raise ValueError('MOVING_LEAD_FRAME_TIME_INCONSISTENT')
        if not new and selection != self.last[1]:raise ValueError('MOVING_LEAD_RELABELED_OBSERVATION')
        cfg=BehaviorConfig()
        gap = cfg.standstill_gap_m
        lead_speed=max(0.,estimate.ego.speed_mps+obs.relative_speed_mps)
        if (obs.gap_m <= gap or (key==(clock.frame,clock.timestamp_s) and
                estimate.ego.speed_mps<=.2 and lead_speed<=.2 and
                (obs.gap_m-gap)/cfg.time_headway_s<=.2)):
            self.holding=True
        elif self.holding and new and key==(clock.frame,clock.timestamp_s) and estimate.ego.speed_mps+obs.relative_speed_mps>.2:
            self.holding=False
            self.departures+=1
        self.last=(key,selection)
        hold=self.holding
        def constrain(target):
            return replace(target,speed_mps=0.,stop_required=True,
                reasons=target.reasons+('moving_lead_wait_fresh_departure',)) if hold else target
        return constrain


def create_moving_lead_bridge(plan):
    from .adapters.scenario_bridge import ScenarioCoreBridge
    return ScenarioCoreBridge(plan.route,wheelbase_m=plan.layout['wheelbase_m'],
        max_steer_rad=plan.layout['max_steer_rad'],requested_speed_mps=plan.config['requested_speed_mps'],
        signal_plan=plan.signal_plan,moving_lead_plan=plan)


def require_authority(plan,guard,binding,role):
    """Existing sealed owner only; no TestWorld authority can enable this trial."""
    plan.verify_binding(binding)
    authority=getattr(guard,'phase_live_authority',None)
    if authority is None:
        if plan.config['actual_enabled'] or not guard.offline_only or getattr(guard,'phase_test_authority',None) is not None:
            raise ValueError('MOVING_LEAD_ACTUAL_DISABLED')
        return
    from .adapters.scenario_live3_authority import require
    require(authority,binding,role)
    if (authority.approval['phase_brake_profile']!=PROFILE or authority.approval['requested_speed_kmh']!=10
            or not plan.config['actual_enabled'] or plan.sha256!=load_moving_lead(authority.root,live=True).sha256):
        raise ValueError('MOVING_LEAD_LIVE_SCOPE')


def require_scope(world,phase,plan):
    authority=getattr(phase.guard,'phase_live_authority',None)
    if authority is None:
        from .scenario_endpoint import require_offline
        require_offline(world,phase)
    else:authority.world(world)
    require_authority(plan,phase.guard,phase.binding,'peer')
