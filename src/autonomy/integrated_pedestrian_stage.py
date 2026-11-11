"""Explicit road19 F01 activation; existing P1C/P1D/P1E before that stage.

The straight-road F01 full-body Depth clearance policy is not a validated
curved-junction free-space planner. Before road19 it supplies no driving grant.
The existing route/signal/lead Controller decides; sensor contracts stay strict.
"""
from dataclasses import asdict,replace
from math import isclose
from .pedestrian_one_shot import OneShotYield,POLICY
from .pedestrian_resume import validate_clearance
from .scenario_conflict import validate_packet
from .scenario_integrated import selected,PEDESTRIAN_START
from .m3_urban_ego import project_static
from .types import Source

class IntegratedPedestrianStage(OneShotYield):
    def __init__(self,prepared,binding):
        if not selected(prepared):raise ValueError('INTEGRATED_F01_SCOPE')
        super().__init__(prepared,binding);self.stage_entered=False
    def constrain(self,base,ego,packet,clock,clearance):
        s=project_static(self.prepared.route,ego.position).s
        if s>=PEDESTRIAN_START:
            self.stage_entered=True
            return super().constrain(base,ego,packet,clock,clearance)
        if self.stage_entered:raise ValueError('INTEGRATED_F01_STAGE_REGRESSION')
        validate_packet(packet,self.binding,clock,config=self.prepared.config['f01'])
        validate_clearance(clearance,self.binding,packet,clock,self.prepared.binding.route_sha256)
        if (not isclose(s,clearance.progress_m,abs_tol=1e-5) or not ego.stamp.valid
                or ego.stamp.source not in (Source.SENSOR,Source.DERIVED)
                or ego.stamp.frame!=clock.frame or ego.stamp.timestamp_s!=clock.timestamp_s
                or clearance.loss_4s is None or not clearance.loss_4s.detector_fresh
                or clearance.loss_4s.policy!=POLICY):raise ValueError('INTEGRATED_F01_INACTIVE_SENSOR_CONTRACT')
        if self.last and (clock.frame!=self.last.frame+1 or not isclose(clock.timestamp_s-self.last.timestamp_s,.05,abs_tol=1e-7)):
            raise ValueError('INTEGRATED_F01_FRAME_CONTINUITY')
        self.last=clock
        risk=any(e.status in ('RISK','INVALID','STALE') or e.reason=='CONFLICT_CAPACITY_STOP' for e in packet.evidence)
        limit=0. if risk or not clearance.calibrated else 20/3.6
        reason='integrated_f01_inactive_risk_veto' if risk else 'integrated_depth_calibration_hold' if not clearance.calibrated else 'integrated_f01_inactive_before_road19'
        path=self.departure.diagnostics()
        path['one_shot']=dict(policy=POLICY,pedestrian_yield_completed=False,completion=None,
            limitation='ROAD19_ONLY; PERSON_YIELD_DISABLED_AFTER_FIRST_CONFIRMED_RESUME')
        self.detail=dict(state='INACTIVE_BEFORE_ROAD19',reason=reason,fault=None,risk_seen=False,
            held=False,released=False,cap_mps=limit,clearance_since_s=None,stopped_since_s=None,
            progress_m=s,base_target=asdict(base),clearance=asdict(clearance),path_departure=path)
        speed=min(base.speed_mps,limit)
        return replace(base,speed_mps=speed,stop_required=base.stop_required or speed==0.,reasons=(*base.reasons,reason))
