"""Geometric lookahead steering and bounded PI speed feedback."""
from dataclasses import replace
import math
from .types import ControlCommand, Stamp, Source, finite


def endpoint_target(target, remaining_m, deceleration=1.5):
    if not finite(remaining_m) or deceleration <= 0:
        raise ValueError('Invalid endpoint constraint')
    cap=math.sqrt(2*deceleration*max(0.,remaining_m-.25))
    if cap < target.speed_mps:
        return replace(target,speed_mps=cap,stop_required=cap==0,
                       reasons=target.reasons+('endpoint_limit',))
    return target


class Controller:
    def __init__(self,wheelbase_m=2.85,max_steer_rad=.70):
        if not finite(wheelbase_m) or not finite(max_steer_rad) or min(wheelbase_m,max_steer_rad)<=0:
            raise ValueError('Invalid steering geometry')
        self.wheelbase=wheelbase_m
        self.max_steer=max_steer_rad
        self.integral=0.
        self.previous_target=None

    def step(self,ego,target,dt=.05):
        if not finite(dt) or dt<=0:
            raise ValueError('Invalid dt')
        stamp=Stamp(Source.DERIVED,ego.stamp.timestamp_s,ego.stamp.frame,True)
        valid=(ego.position.valid() and finite(ego.yaw_rad) and finite(ego.speed_mps)
               and ego.speed_mps>=0 and finite(target.speed_mps) and target.speed_mps>=0
               and ego.stamp.valid and target.stamp.fresh(ego.stamp.timestamp_s,.1,ego.stamp.frame)
               and target.stamp.frame==ego.stamp.frame)
        if not valid or target.stop_required:
            self.integral=0.
            return ControlCommand(0.,0.,1.,stamp)
        if target.target is None or not target.target.valid():
            self.integral=0.
            return ControlCommand(0.,0.,1.,stamp)
        dx,dy=target.target.x_m-ego.position.x_m,target.target.y_m-ego.position.y_m
        local_y=-math.sin(ego.yaw_rad)*dx+math.cos(ego.yaw_rad)*dy
        angle=math.atan2(2*self.wheelbase*local_y,max(dx*dx+dy*dy,.01))
        steer=max(-1.,min(1.,angle/self.max_steer))
        error=target.speed_mps-ego.speed_mps
        if self.previous_target is not None and target.speed_mps<self.previous_target-.05:
            self.integral=min(0.,self.integral)
        self.previous_target=target.speed_mps
        candidate=max(-2.,min(2.,self.integral+error*dt))
        effort=.55*error+.18*candidate
        if -1 < effort < 1:
            self.integral=candidate
        return ControlCommand(steer,max(0.,min(1.,effort)),max(0.,min(1.,-effort)),stamp)
