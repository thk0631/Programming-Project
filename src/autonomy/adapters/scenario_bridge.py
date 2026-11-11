"""Offline OSC external-control boundary; no CARLA imports or actuator access.

ScenarioRunner owns world/vehicles/ticks. The in-process OSC controller hook
supplies sensor-derived values here; the existing M3 runner cannot co-run.
This module is deliberately NOT a runnable ScenarioRunner actor controller.
"""
from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path

from ..controller import Controller
from ..behavior import BehaviorConfig
from ..m2_readiness import brake_candidate
from ..m3_follow import SensorFollowControl, ControlAdmissionError
from ..sensor_contract import EgoEstimate, SimulationClock
from ..route import Route
from ..types import EgoState, Point, Source, finite


def load_stationary_lead_layout(project_root,profile=None):
    """Validated geometry/config only; no Controller created on the SR peer."""
    root = Path(project_root)
    config = json.loads((root / 'config/scenarios/m4_town02_stationary_lead.json').read_bytes())
    if (config['id'] != 'm4_town02_stationary_lead' or config['map'] != 'Town02'
            or config['status'] != 'OFFLINE_ONLY' or config['actuation_enabled'] is not False
            or config['controller_policy'] != 'baseline'
            or config['owners']['world'] != 'scenario_runner'
            or config['owners']['vehicles'] != 'scenario_runner'
            or config['owners']['tick'] != 'scenario_runner'
            or config['owners']['sensors'] != 'project_sensor_adapter'
            or config['dt_s'] != .05 or config['route_file'] != 'config/m1_route.json'):
        raise ValueError('Unsupported scenario contract')
    if profile=='intersection_crossing_stop_v1':
        from ..scenario_intersection import layout
        config=layout(root,config)
    if profile=='intersection_ego_approach_yield_v1':
        from ..scenario_approach import layout
        config=layout(root,config)
    if profile=='intersection_local_depth_restart_v1':
        from ..scenario_approach import layout
        config=layout(root,config)
    if profile=='intersection_driving_v1':
        from ..scenario_driving import layout
        config=layout(root,config)
    route_bytes = (root / config['route_file']).read_bytes()
    if hashlib.sha256(route_bytes).hexdigest() != config['route_sha256']:
        raise ValueError('Route source changed')
    route = Route([Point(p['x_m'], p['y_m'], p['z_m'])
                   for p in json.loads(route_bytes)['route']])
    return config,route


def load_stationary_lead_bridge(project_root, *, requested_speed_mps=None, conflict_config=None, profile=None):
    """Load the one approved offline scenario. Actor/GT setup stays outside core."""
    config,route=load_stationary_lead_layout(project_root,profile)
    from ..scenario_driving import PROFILE as DP,policy
    bridge=ScenarioCoreBridge(route, wheelbase_m=config['wheelbase_m'],
                              max_steer_rad=config['max_steer_rad'],
                              requested_speed_mps=requested_speed_mps,conflict_config=conflict_config,
                              driving_constraint=policy(project_root) if profile==DP else None)
    if profile==DP:
        from ..scenario_driving import initial_route_hint
        bridge.follow.hint=initial_route_hint(project_root)
    return bridge


@dataclass(frozen=True)
class ScenarioOwnership:
    world: str = 'scenario_runner'
    vehicles: str = 'scenario_runner'
    tick: str = 'scenario_runner'
    sensors: str = 'project_sensor_adapter'
    dt_s: float = .05
    actuation_enabled: bool = False

    def validate(self):
        if self != ScenarioOwnership():
            raise ValueError('Unsupported ownership, timing or live actuation')


def load_prepared_endpoint_bridge(project_root, *, profile, live=False, signal_plan=None):
    from ..scenario_endpoint import load_prepared_endpoint
    prepared=load_prepared_endpoint(project_root,profile=profile,live=live)
    if signal_plan is not None:
        from dataclasses import replace
        if (live and profile!='remote_route_signal_live10_v1') or signal_plan.route.points!=prepared.route.points:raise ValueError('SIGNAL_OFFLINE_ENDPOINT_BINDING')
        prepared=replace(prepared,route=signal_plan.route)
    return ScenarioCoreBridge(prepared.route,wheelbase_m=prepared.config['wheelbase_m'],
        max_steer_rad=prepared.config['max_steer_rad'],requested_speed_mps=prepared.config['requested_speed_mps'],prepared_route=prepared,signal_plan=signal_plan)


def create_prepared_turn_bridge(plan):
    """Explicit offline plan, reusing the one core and its one Controller."""
    p=plan.prepared
    return ScenarioCoreBridge(p.route,wheelbase_m=p.config['wheelbase_m'],max_steer_rad=p.config['max_steer_rad'],
        requested_speed_mps=p.config['requested_speed_mps'],prepared_route=p,signal_plan=plan.signal_plan,turn_plan=plan)


class ScenarioCoreBridge:
    """One session, latched failure, explicit sensor cleanup, command proposals only.

    EgoEstimate comes from existing SensorEgoProvider/readiness. LeadSelection
    comes from existing RGB/Radar sensor producer. No GT/setup input is accepted.
    Disposal callbacks must own sensors only, never the borrowed ego/world.
    """
    def __init__(self, route, *, wheelbase_m, max_steer_rad,
                 ownership=ScenarioOwnership(), requested_speed_mps=None, conflict_config=None,
                 driving_constraint=None, prepared_route=None, signal_plan=None, turn_plan=None, moving_lead_plan=None):
        ownership.validate()
        self.ownership = ownership
        self._geometry = (wheelbase_m, max_steer_rad)
        behavior = BehaviorConfig()
        # R85 offline opt-in; no existing live profile/codec supplies this object.
        if driving_constraint is not None:
            from ..intersection_driving import IntersectionDrivingConstraint
            if type(driving_constraint) is not IntersectionDrivingConstraint or conflict_config is not None:
                raise ValueError('DRIVING_FEATURE_SCOPE')
            from dataclasses import replace
            behavior = replace(behavior, cruise_speed_mps=driving_constraint.cruise)
        from ..scenario_endpoint import PreparedEndpoint
        if prepared_route is not None and (type(prepared_route) is not PreparedEndpoint
                or prepared_route.route is not route or conflict_config is not None or driving_constraint is not None
                or requested_speed_mps!=prepared_route.config['requested_speed_mps']):raise ValueError('ENDPOINT_CORE_SCOPE')
        self.moving_lead_plan=moving_lead_plan
        self.moving_lead_hold=None
        if moving_lead_plan is not None:
            from ..scenario_moving_lead import MovingLeadPlan,MovingLeadHold
            if (type(moving_lead_plan) is not MovingLeadPlan or moving_lead_plan.route is not route
                    or moving_lead_plan.signal_plan is not signal_plan or prepared_route is not None
                    or conflict_config is not None or driving_constraint is not None
                    or requested_speed_mps!=moving_lead_plan.config['requested_speed_mps']):
                raise ValueError('MOVING_LEAD_CORE_SCOPE')
            self.moving_lead_hold=MovingLeadHold()
        from ..scenario_pedestrian import with_lead
        self.pedestrian_with_lead=with_lead(prepared_route)
        if self.pedestrian_with_lead:
            from ..scenario_moving_lead import MovingLeadHold
            if self.moving_lead_hold is not None:raise ValueError('F01_DUPLICATE_LEAD_OWNER')
            self.moving_lead_hold=MovingLeadHold()
        self.pedestrian_owner=None
        self.prepared_route=prepared_route
        self.turn_plan=turn_plan
        if bool(prepared_route is not None and prepared_route.config.get('turn_profile'))!=(turn_plan is not None):
            raise ValueError('TURN_CORE_OPT_IN_REQUIRED')
        if turn_plan is not None:
            from ..scenario_turns import PreparedTurnPlan,PreparedMapRoute
            if (type(turn_plan) not in (PreparedTurnPlan,PreparedMapRoute) or turn_plan.prepared is not prepared_route
                    or turn_plan.signal_plan is not signal_plan):raise ValueError('TURN_CORE_SCOPE')
            turn_plan.verify_integrity()
        self.signal_owner=None
        if signal_plan is not None:
            from ..scenario_signal import RemoteRouteSignals
            if signal_plan.route.points!=route.points or conflict_config is not None or driving_constraint is not None:
                raise ValueError('SIGNAL_CORE_SCOPE')
            # Bind to the same prepared polyline object used by the one Controller.
            if signal_plan.route is not route:
                raise ValueError('SIGNAL_CORE_ROUTE_OBJECT')
            self.signal_owner=RemoteRouteSignals(signal_plan)
        self.driving_constraint = driving_constraint
        if requested_speed_mps is not None:
            if (not finite(requested_speed_mps) or requested_speed_mps <= 0
                    or requested_speed_mps > behavior.cruise_speed_mps):
                raise ValueError('Trial request must be a positive cap within existing cruise')
            from dataclasses import replace
            behavior = replace(behavior, cruise_speed_mps=requested_speed_mps)
        self.follow = SensorFollowControl(route, Controller(wheelbase_m, max_steer_rad),
                                          behavior_config=behavior)
        self.state = 'CREATED'
        self.reason = None
        self.last_clock = None
        self._disposals = []
        self.cleanup_errors = []
        from ..scenario_conflict import ConflictStopConstraint
        from ..scenario_approach import ApproachConstraint
        cls=ApproachConstraint if conflict_config and 'approach' in conflict_config else ConflictStopConstraint
        if conflict_config and conflict_config.get('local_restart'):
            from ..scenario_local_restart import LocalRestartConstraint
            cls=LocalRestartConstraint
        self.conflict_constraint=cls(conflict_config) if conflict_config is not None else None

    def register_sensor_cleanup(self, sensor_identity, dispose):
        if self.state not in ('CREATED', 'RUNNING'):
            raise RuntimeError('Session no longer accepts sensors')
        if not isinstance(sensor_identity, str) or not sensor_identity or not callable(dispose):
            raise ValueError('Explicit owned sensor identity and cleanup required')
        if sensor_identity in [identity for identity, _ in self._disposals]:
            raise ValueError('Duplicate sensor ownership')
        self._disposals.append((sensor_identity, dispose))

    def start(self):
        if self.state != 'CREATED':
            raise RuntimeError('New session required; no automatic resume')
        self.state = 'RUNNING'

    def _stop(self, reason, clock):
        self.state = 'ABORTED'
        self.reason = self.reason or reason
        self.follow.controller = Controller(*self._geometry)
        # Invalid clocks cannot be relabeled as a current valid command.
        safe_clock = clock if type(clock) is SimulationClock and clock.valid() else self.last_clock
        return (brake_candidate(safe_clock) if safe_clock else None,
                {'state': self.state, 'reason': self.reason, 'applied': False,
                 'actuation_enabled': False, 'command_is_proposal': True})

    def observe(self, estimate, selection, clock, *, admission=None, conflicts=None, local=None, driving=None, endpoint=None, signals=None, turns=None, pedestrian=None, clearance=None):
        # Optional transport gate precedes last_clock, FOLLOW and Controller mutation.
        if admission is not None:admission.enter_core()
        if self.state == 'CLOSED':
            raise RuntimeError('Session is closed')
        if self.state != 'RUNNING':
            return self._stop('SESSION_NOT_RUNNING', clock)
        if type(clock) is not SimulationClock or not clock.valid():
            return self._stop('INVALID_CLOCK', clock)
        if self.last_clock and (clock.frame != self.last_clock.frame + 1 or
                not math.isclose(clock.timestamp_s-self.last_clock.timestamp_s,
                                 self.ownership.dt_s, rel_tol=0, abs_tol=1e-7)):
            return self._stop('NON_CONSECUTIVE_TICK', clock)
        self.last_clock = clock
        if type(estimate) is not EgoEstimate or estimate.status != 'READY':
            return self._stop('EGO_NOT_READY', clock)
        try:
            if (self.signal_owner is None)!=(signals is None):raise ValueError('SIGNAL_CORE_OPT_IN')
            if (self.turn_plan is None)!=(turns is None) or (turns is not None and turns!=self.turn_plan.binding):
                raise ValueError('TURN_CORE_BINDING')
            if (self.prepared_route is None)!=(endpoint is None):raise ValueError('ENDPOINT_FEATURE_SCOPE')
            if self.prepared_route is not None and (endpoint!=self.prepared_route.binding or (selection is not None and not self.pedestrian_with_lead)):
                raise ValueError('ENDPOINT_ROUTE_OR_LEAD_SCOPE')
            if (self.conflict_constraint is None)!=(conflicts is None):
                raise ValueError('CONFLICT_FEATURE_SELECTION')
            from ..scenario_approach import ApproachConstraint
            constraint=(self.conflict_constraint.bind_approach(conflicts,clock,estimate) if type(self.conflict_constraint) is ApproachConstraint
                else self.conflict_constraint.bind(conflicts,clock) if self.conflict_constraint and not self.conflict_constraint.config.get('local_restart') else None)
            from ..scenario_local_restart import LocalRestartConstraint
            if type(self.conflict_constraint) is LocalRestartConstraint:
                constraint=self.conflict_constraint.bind_local(conflicts,clock,estimate,local)
            elif local is not None:raise ValueError('LOCAL_SCOPE_MISMATCH')
            if (self.driving_constraint is None)!=(driving is None):raise ValueError('DRIVING_SCOPE_MISMATCH')
            if self.driving_constraint is not None:
                projected=self.follow.route.project(estimate.ego.position,self.follow.hint)
                if abs(projected.s-driving.path.sensor_progress_m)>.05:
                    raise ValueError('DRIVING_SENSOR_ROUTE_PROGRESS')
                constraint=self.driving_constraint.bind(driving,clock,estimate)
            from ..scenario_integrated import selected,validate_lead_scope
            integrated=selected(self.prepared_route)
            active=validate_lead_scope(self.prepared_route,estimate.ego,selection) if integrated else self.pedestrian_with_lead
            if self.pedestrian_with_lead and active:
                from ..scenario_pedestrian import validate_lead_packet
                validate_lead_packet(selection,pedestrian,clock)
            if self.moving_lead_hold is not None and (not integrated or active):
                constraint=self.moving_lead_hold.bind(estimate,selection,clock)
            elif integrated and self.moving_lead_hold.holding:raise ValueError('INTEGRATED_LEAD_EXIT_WHILE_HELD')
            if self.prepared_route is not None:
                from ..scenario_pedestrian import config,owner
                f01=config(self.prepared_route)
                if (f01 is not None)!=(pedestrian is not None):raise ValueError('F01_CORE_OPT_IN')
                if f01 is not None:
                    from types import SimpleNamespace
                    from dataclasses import asdict
                    if self.pedestrian_owner is None:
                        self.pedestrian_owner=owner(self.prepared_route,SimpleNamespace(**{k:getattr(pedestrian,k) for k in ('run_id','session_id','world_id','ego_id')}))
                    lead_constraint=constraint
                    def constraint(base):
                        if lead_constraint is not None:base=lead_constraint(base)
                        from ..pedestrian_resume import PROFILE as RP
                        kwargs={'clearance':clearance} if self.prepared_route.binding.profile==RP else {}
                        if not kwargs and clearance is not None:raise ValueError('F01_CLEARANCE_OPT_IN')
                        target=self.pedestrian_owner.constrain(base,estimate.ego,pedestrian,clock,**kwargs)
                        self.pedestrian_owner.detail['base_target']=asdict(base)
                        return target
                    constraint.f01_owner=self.pedestrian_owner
                    constraint.lead_owner=self.moving_lead_hold if self.pedestrian_with_lead else None
            elif pedestrian is not None:raise ValueError('F01_CORE_SCOPE')
            stop_only=None
            if self.conflict_constraint and self.conflict_constraint.continuity is not None:
                from ..scenario_continuity import validate_stop_inputs
                validate_stop_inputs(conflicts,selection,clock,estimate=estimate,config=self.conflict_constraint.config)
                stop_only=conflicts
            return self._observe_ready(estimate, selection, clock, admission=admission,target_constraint=constraint,stop_only_packet=stop_only,driving=driving,signals=signals)
        except (AttributeError, TypeError, ValueError, OverflowError):
            return self._stop('MALFORMED_SENSOR_INPUT', clock)

    def _observe_ready(self, estimate, selection, clock, *, admission=None,target_constraint=None,stop_only_packet=None,driving=None,signals=None):
        ego = estimate.ego
        if (type(ego) is not EgoState or ego.stamp.source not in (Source.SENSOR, Source.DERIVED)
                or not ego.stamp.fresh(clock.timestamp_s, 0., clock.frame)
                or ego.stamp.frame != clock.frame or not ego.position.valid()
                or not finite(ego.speed_mps) or ego.speed_mps < 0 or not finite(ego.yaw_rad)):
            return self._stop('INVALID_EGO', clock)
        origins = estimate.origins
        # SensorEgoProvider derives speed from two consecutive GNSS/IMU pairs.
        if (type(origins) is not tuple or len(origins) != 4
                or len({o.sensor_id for o in origins}) != 2
                or [o.sensor_id for o in origins[:2]] != [o.sensor_id for o in origins[2:]]
                or any(not isinstance(o.sensor_id, str) or not o.sensor_id
                       or o.stamp.source is not Source.SENSOR
                       or not o.stamp.fresh(clock.timestamp_s, .1, clock.frame)
                       or o.stamp.frame != clock.frame-(1 if i<2 else 0)
                       for i,o in enumerate(origins))
                or origins[0].stamp.timestamp_s != origins[1].stamp.timestamp_s
                or origins[2].stamp.timestamp_s != origins[3].stamp.timestamp_s
                or origins[3].stamp.timestamp_s != ego.stamp.timestamp_s
                or not math.isclose(origins[2].stamp.timestamp_s-origins[0].stamp.timestamp_s,
                                    .05,rel_tol=0,abs_tol=1e-7)):
            return self._stop('INVALID_EGO_LINEAGE', clock)
        try:
            if self.signal_owner is not None:
                command,detail=self.follow.step(ego,selection,clock,admission=admission,prepared_route=self.prepared_route,
                    signal_owner=self.signal_owner,signals=signals,turn_plan=self.turn_plan,target_constraint=target_constraint)
            elif self.prepared_route is not None:
                command,detail=self.follow.step(ego,selection,clock,admission=admission,prepared_route=self.prepared_route,turn_plan=self.turn_plan,target_constraint=target_constraint)
            elif target_constraint is not None:
                command, detail = self.follow.step(ego,selection,clock,admission=admission,target_constraint=target_constraint,
                    **({'driving_observation':driving} if driving is not None else {}),
                    **({'stop_only_packet':stop_only_packet} if stop_only_packet is not None else {}))
                if self.conflict_constraint is not None:
                    detail['conflict_constraint']=self.conflict_constraint.details
                if self.driving_constraint is not None:
                    detail['intersection_driving']=self.driving_constraint.details
            elif admission is None:
                command, detail = self.follow.step(ego, selection, clock)
            else:
                command, detail = self.follow.step(ego, selection, clock, admission=admission)
        except ControlAdmissionError:
            raise  # Latched by transport; do not reset or hide partial core state.
        except Exception as exc:
            return self._stop('CORE_EXCEPTION:'+type(exc).__name__, clock)
        if self.pedestrian_owner is not None:detail['pedestrian_stop']=self.pedestrian_owner.detail
        if self.follow.abort_reason:
            return self._stop(self.follow.abort_reason, clock)
        return command, {**detail, 'state': self.state, 'applied': False,
                         'actuation_enabled': False, 'command_is_proposal': True}

    def close(self, reason='SCENARIO_ENDED'):
        """Timeout/story completion is never evidence of successful following."""
        if self.state == 'CLOSED':
            return self.summary
        self.reason = self.reason or reason
        self.follow.controller = Controller(*self._geometry)
        for identity, dispose in reversed(self._disposals):
            try:
                if dispose() is not True:
                    self.cleanup_errors.append(identity+':NOT_CONFIRMED')
            except Exception as exc:
                self.cleanup_errors.append(identity+':'+type(exc).__name__)
        self._disposals.clear()
        self.state = 'CLOSED'
        self.summary = {'state': self.state, 'reason': self.reason,
                        'sensor_cleanup_errors': list(self.cleanup_errors),
                        'scenario_performance': 'NOT_EVALUATED',
                        'world_vehicle_cleanup': 'EXTERNAL_OWNER_MUST_CONFIRM',
                        'actuation_enabled': False}
        return self.summary


def require_live_integration():
    raise RuntimeError('NOT_READY: standalone bridge actuation disabled; use the explicitly approved scenario runtime and supervisor')
