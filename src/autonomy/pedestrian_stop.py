"""F01 sensor surface risk: bounded approach and permanent stop, no clearance.

This target policy has no Controller, transport, actor, tick or actuator access.
Before the configured zone, UNKNOWN permits only a braking-limited approach to
its boundary. It never grants permission to enter that unobserved zone.
"""
from dataclasses import replace, asdict
from math import sqrt, isfinite
import copy

from .m3_conflict_core import route_conflict_entry
from .scenario_conflict import validate_packet
from .types import Source


class PedestrianStopHold:
    def __init__(self, route, zone, *, binding, config, front_m=2.5, half_width_m=1.):
        if not isfinite(front_m) or front_m <= 0 or front_m > 10 or asdict(zone)!=config['zone']:
            raise ValueError('PEDESTRIAN_FRONT_GEOMETRY')
        self.entry=route_conflict_entry(route,zone,half_width_m)
        if self.entry is None:raise ValueError('PEDESTRIAN_ZONE_NOT_ON_ROUTE')
        self.route,self.binding,self.config=route,binding,copy.deepcopy(config)
        self.front=front_m;self.held=False;self.last_frame=None;self.last_packet=None
        self.detail=None

    def constrain(self, base, ego, packet, clock):
        # Untrusted/absent input latches before validation raises. A caller may
        # terminate safely, but cannot catch an error and resume this instance.
        try:
            validate_packet(packet,self.binding,clock,config=self.config)
            if (ego.stamp.source not in (Source.SENSOR,Source.DERIVED)
                    or not ego.stamp.valid or ego.stamp.frame!=clock.frame
                    or ego.stamp.timestamp_s!=clock.timestamp_s or not ego.position.valid()
                    or not isfinite(ego.speed_mps) or ego.speed_mps<0 or not isfinite(ego.yaw_rad)):
                raise ValueError('PEDESTRIAN_CURRENT_SENSOR_POSE')
            if self.last_frame is not None and clock.frame<=self.last_frame:
                raise ValueError('PEDESTRIAN_NONINCREASING_FRAME')
            self.last_frame=clock.frame
            pedestrian=packet.evidence[1]
            if packet.evidence[0].origins[2:]!=pedestrian.origins[2:]:
                raise ValueError('PEDESTRIAN_POSE_ORIGINS')
            fresh=pedestrian.stamp.fresh(clock.timestamp_s,.1,clock.frame)
            gap=self.entry-self.route.project(ego.position).s-self.front
            risk=pedestrian.status=='RISK'
            capacity=any(e.reason=='CONFLICT_CAPACITY_STOP' for e in packet.evidence)
            self.held |= risk or capacity or not fresh or gap<=2.
            reason=('pedestrian_capacity_stop_latched' if capacity else 'pedestrian_risk_latched' if risk else 'pedestrian_stop_latched' if self.held
                    else 'pedestrian_unverified_boundary_approach')
            cap=0. if self.held else sqrt(4.*max(0.,gap-2.))
            speed=min(base.speed_mps,cap)
            target=replace(base,speed_mps=speed,stop_required=base.stop_required or speed==0.,
                           reasons=(*base.reasons,reason))
            self.detail=dict(reason=reason,held=self.held,zone_gap_m=gap,
                             measurement_frame=pedestrian.stamp.frame,
                             observation_status=pedestrian.status,clearance='NOT_PROVEN',
                             actual='NOT_RUN')
            return target
        except (ValueError,TypeError,AttributeError):
            self.held=True
            raise
