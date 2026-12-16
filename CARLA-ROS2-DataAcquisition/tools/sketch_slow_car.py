"""Scripted background traffic. No references to the shuttle perception code."""
import math

import carla
import numpy as np


class SlowCar:
    """A native car with fixed arc-length speed, independent of the shuttle."""
    def __init__(self, route, arc, links, leg):
        self.leg = leg
        self.start = self.actor = None
        self.last = None
        self.clearance = math.inf
        self.finished = False
        self.rebind(route,arc,links)

    def rebind(self,route,arc,links):
        """An apron detour can move an upcoming road to later route indices."""
        if self.start is not None or self.finished:
            return
        a,b = links[self.leg]
        self.path = route[a:b].copy()
        self.distance = arc[a:b]-arc[a]
        self.trigger = a+int(np.searchsorted(self.distance,210.))

    def advance(self, world, tick, index):
        if self.finished or index < self.trigger:
            return
        if self.start is None:
            self.start = tick+1
        # Spawn beyond sensor range. The actor is placed for the NEXT scan.
        # Leave room to unwind the entry bend before drawing alongside.
        s = 315.+(tick+1-self.start)*.08*(10./3.6)
        if s >= self.distance[-1]-10.:
            self.close()
            return
        p = np.array([np.interp(s,self.distance,col) for col in self.path.T])
        j = np.searchsorted(self.distance,s)
        direction = self.path[j+2]-self.path[j-2]
        yaw = math.atan2(direction[1],direction[0])
        pose = carla.Transform(carla.Location(*p,.04),carla.Rotation(yaw=math.degrees(yaw)))
        if self.actor is None:
            bp = world.get_blueprint_library().find('vehicle.audi.a2')
            bp.set_attribute('role_name','sketch_slow_car')
            bp.set_attribute('color','35,100,215')
            self.actor = world.spawn_actor(bp,pose)
            self.actor.set_simulate_physics(False)
            print('Background slow car 10 km/h',flush=True)
        else:
            self.actor.set_transform(pose)
        self.current = self.last
        self.last = (tick+1,p,yaw)

    def audit(self, tick, pos, yaw):
        """Post-step conservative separating-axis gap, never a control input."""
        if self.actor is None or self.current is None or tick!=self.current[0]:
            return
        _,p,angle = self.current
        def axes(a):
            c,s = math.cos(a),math.sin(a)
            return np.array([[c,s],[-s,c]])
        ego,other = axes(yaw),axes(angle)
        unit = np.vstack((ego,other))
        extent = abs(unit@ego.T)@[2.55,1.05]+abs(unit@other.T)@[2.1,1.]
        gap = max(abs(unit@(p-pos))-extent)
        self.clearance = min(self.clearance,gap)
        # Retire only once well behind and out of the rear sensor's range.
        if (p-pos)@ego[0] < -86.:
            self.close()

    def close(self):
        if self.actor is not None:
            self.actor.destroy()
            self.actor = None
        self.finished = True
