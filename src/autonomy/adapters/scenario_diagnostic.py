"""External-double diagnostic only. C7 DDS requires its sealed test authority.
No CARLA runtime activation authority; the old offline profile stays offline.
"""
from threading import get_ident

PROFILE='phase_brake_only_offline_v1'
MODE='PHASE_BRAKE_ONLY'


def require_offline_profile(profile,world,phase,*,moving_lead_plan=None):
    from ..scenario_moving_lead import PROFILE as MOVING_PROFILE
    if moving_lead_plan is not None and profile!=MOVING_PROFILE:
        raise ValueError('MOVING_LEAD_PROFILE_PLAN_MISMATCH')
    if profile==MOVING_PROFILE:
        from ..scenario_moving_lead import require_scope,load_moving_lead,MovingLeadPlan
        from ..scenario_signal import PreparedSignalPlan
        from pathlib import Path
        authority=getattr(phase.guard,'phase_live_authority',None)
        root=authority.root if authority else Path(__file__).resolve().parents[3]
        if moving_lead_plan is None:
            plan=load_moving_lead(root,live=authority is not None)
        else:
            plan=moving_lead_plan
            if (type(plan) is not MovingLeadPlan or plan.signal_plan is not None
                    and type(plan.signal_plan) is not PreparedSignalPlan):
                raise ValueError('MOVING_LEAD_SELECTED_PLAN')
            if plan.signal_plan is not None:plan.signal_plan.verify_integrity()
            # Carry the selected composition through both session and actuator.
            # Revalidate its canonical config; never drop the signal-plan hash.
            expected=load_moving_lead(root,signal_plan=plan.signal_plan,live=authority is not None)
            if (plan.sha256!=expected.sha256 or plan.config!=expected.config
                    or plan.layout!=expected.layout or plan.route.points!=expected.route.points):
                raise ValueError('MOVING_LEAD_SELECTED_PLAN')
        require_scope(world,phase,plan);return
    from ..scenario_endpoint import PROFILES as ENDPOINT_PROFILES,require_scope
    if profile in ENDPOINT_PROFILES:
        require_scope(world,phase);return
    from .scenario_live3_runtime import LIVE_PROFILES,require_live3_double
    if profile in LIVE_PROFILES:
        authority=getattr(getattr(phase,'guard',None),'phase_live_authority',None)
        if authority is not None:
            from .scenario_live3_authority import require
            require(authority,phase.binding,'peer');authority.world(world)
            if authority.approval['phase_brake_profile']!=profile:raise ValueError('LIVE3_PROFILE_BINDING')
        else:
            require_live3_double(world,phase)
            if phase.live3_world_binding.runtime.profile!=profile:raise ValueError('LIVE3_PROFILE_BINDING')
        return
    from .scenario_phase_test_authority import C7_PROFILE,require
    if profile==C7_PROFILE:
        from m4_phase_test_world import TestWorld
        raw=getattr(world,'_world',world)
        if type(raw) is not TestWorld or phase is None or raw.binding!=phase.binding:
            raise ValueError('PHASE_C7_TEST_WORLD_ONLY')
        authority=getattr(phase.guard,'phase_test_authority',None)
        if not phase.guard.offline_only:
            require(authority,phase.binding,'peer')
            if authority.profile!=C7_PROFILE:raise ValueError('PHASE_C7_AUTHORITY_REQUIRED')
            authority.world(world)
        elif authority is not None:raise ValueError('PHASE_C7_MIXED_AUTHORITY')
        if phase.owner_thread!=get_ident():raise ValueError('PHASE_C7_OWNER_THREAD')
        return
    if (profile!=PROFILE or getattr(world,'evidence_source',None)!='TEST_DOUBLE_NOT_CARLA'
            or phase is None or not getattr(phase.guard,'offline_only',False)
            or getattr(phase.guard,'phase_test_authority',None) is not None
            or phase.owner_thread!=get_ident()):
        raise ValueError('PHASE_BRAKE_ONLY_ACTUAL_DISABLED_OR_INVALID_PROFILE')
    if phase.binding.world_id!=world.id:
        raise ValueError('PHASE_BRAKE_WORLD_BINDING')


def reject_actual_diagnostic(approval):
    """Called before imports/actors/processes; a saved test receipt cannot open it."""
    if approval.get('phase_brake_profile') in ('phase_brake_only_live3_v1','phase_brake_only_live3_functional_v1','phase_brake_only_live3_functional_v2','remote_follow_limited_v1','conflict_stop_diagnostic_v1','moving_crossing_stop_v1','intersection_crossing_stop_v1','intersection_ego_approach_yield_v1','intersection_local_depth_restart_v1','intersection_driving_v1','remote_prepared_endpoint_v1','remote_prepared_endpoint_20kmh_v1','remote_route_signal_live10_v1','remote_pedestrian_stop_live5_v1','remote_pedestrian_resume20_v1','remote_straight_moving_lead_v1'):
        from .scenario_live3_authority import validate
        try:validate(approval)
        except ValueError as exc:raise ValueError('PHASE_BRAKE_ONLY_ACTUAL_DISABLED:'+str(exc)) from exc
        return
    if (approval.get('scope')==MODE or approval.get('mode')==MODE or
            'phase_brake_profile' in approval):
        raise ValueError('PHASE_BRAKE_ONLY_ACTUAL_DISABLED')
