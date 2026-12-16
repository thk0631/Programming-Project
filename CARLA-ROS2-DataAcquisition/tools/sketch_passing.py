"""Sensor-initiated passing on the mapped outer roads in either direction."""
from collections import deque
import math

import numpy as np


def passing_link(town, route, link):
    """Require two parallel lanes and explicit permission to move out and back."""
    import carla
    a,b = link
    widths = []
    # Stay away from the tapered ends and the two junctions.
    for p in route[a+250:b-250:10]:
        wp = town.get_waypoint(carla.Location(*p),project_to_road=False)
        left = wp.get_left_lane() if wp else None
        if (not left or left.lane_type != carla.LaneType.Driving or
                left.road_id!=wp.road_id or left.lane_id*wp.lane_id<=0 or
                wp.is_junction or left.is_junction or
                not (wp.lane_change & carla.LaneChange.Left) or
                not (left.lane_change & carla.LaneChange.Right) or
                wp.left_lane_marking.type != carla.LaneMarkingType.Broken or
                left.right_lane_marking.type != carla.LaneMarkingType.Broken):
            raise ValueError('Passing requires two same-direction lanes. Reload Sketch Town.')
        widths.append((wp.lane_width+left.lane_width)/2)
    if not widths or min(widths)<3.4 or np.ptp(widths)>.1:
        raise ValueError('No continuous pair of outer driving lanes')
    return a,b,float(np.median(widths))


class Passing:
    """Track a moving lead from raw returns projected on the mapped curve."""
    SIGNAL = 5.
    SHIFT = 23.

    def __init__(self,route,links):
        self.completed = set()
        self.leg = None
        self.samples = deque(maxlen=11)
        self.rebind(route,links)

    def rebind(self,route,links):
        # Arm on every eligible road, regardless of which background was chosen.
        # Older traces store only a single (start, end, width) tuple.
        self.links = [links] if np.isscalar(links[0]) else links
        self.route = route
        self.arc = np.r_[0.,np.cumsum(np.linalg.norm(np.diff(route,axis=0),axis=1))]
        self.heading = np.unwrap(np.arctan2(*np.gradient(route,axis=0).T[::-1]))
        self.forward = np.column_stack((np.cos(self.heading),np.sin(self.heading)))
        self.start_leg(None)

    def start_leg(self,leg):
        self.leg = leg
        if leg is not None:
            self.begin,self.end,self.width = self.links[leg]
        self.samples.clear()
        self.state = 'LANE'
        self.clear = self.behind = 0
        self.alongside = False
        self.velocity = None
        self.indicator = None
        self.shift_start = 0.
        self.last_seen = -math.inf
        self.rear = None

    @property
    def done(self):
        return self.state=='DONE'

    def change(self,state,t,s):
        print('LiDAR pass',self.state,'->',state,round(t,2),'s at',round(s,2),'m',flush=True)
        self.state = state
        self.indicator = {'LEFT':'left','RIGHT':'right'}.get(state)
        if self.indicator:
            self.shift_start = s+self.SIGNAL

    def offset(self,s):
        if self.state=='PASS':
            return -self.width
        if self.state not in ('LEFT','RIGHT'):
            return 0.
        u = np.clip((s-self.shift_start)/self.SHIFT,0.,1.)
        fraction = u*u*(3.-2.*u)
        return -self.width*(fraction if self.state=='LEFT' else 1.-fraction)

    def project(self,cloud,index,s):
        # Project onto local tangents at 2 m spacing, not a straight rectangle
        # in the ego frame. This keeps neighbouring lanes separate in bends.
        ids = np.arange(max(self.begin,index-200),min(self.end,index+201),5)
        if not len(cloud):
            return np.empty(0),np.empty(0)
        delta = cloud[:,None,:]-self.route[ids]
        nearest = ids[np.argmin(np.einsum('ijk,ijk->ij',delta,delta),axis=1)]
        dx,dy = (cloud-self.route[nearest]).T
        c,sn = self.forward[nearest].T
        return self.arc[nearest]-s+dx*c+dy*sn,dy*c-dx*sn

    def measure(self,x,y,s,t):
        """Estimate lead speed from the same rear surface on consecutive scans."""
        ahead = (abs(y)<1.35)&(x>3.)&(x<62.)
        if not np.any(ahead):
            self.samples.clear()
            return None
        rear = x[ahead].min()
        face = ahead & (x<rear+2.)
        if (face.sum()<5 or np.ptp(y[face])<1.05 or
                abs((y[face].min()+y[face].max())/2)>.55):
            self.samples.clear()
            return None
        if self.samples and (t-self.samples[-1][0]>.13 or abs(s+rear-self.samples[-1][1])>.9):
            self.samples.clear()
        self.samples.append((t,s+rear))
        if len(self.samples)<self.samples.maxlen:
            return None
        times,positions = np.array(self.samples).T
        dt = times-times.mean()
        v = float(dt@positions/(dt@dt))
        if not 1.0<v<4.6 or np.ptp(positions-v*dt)>.55:
            return None
        self.velocity = v
        return rear

    def update(self,cloud,index,pos,shift,speed,t,free):
        """Return a speed cap and brake request. No actor or schedule inputs."""
        leg = next((j for j,(a,b,_) in enumerate(self.links) if a+250<=index<b-250),None)
        if leg!=self.leg:
            self.start_leg(leg)
        if leg is None or leg in self.completed:
            return math.inf,False
        s = self.arc[index]+(pos-self.route[index])@self.forward[index]
        x,y = self.project(cloud,index,s)
        left = (y<-1.30)&(y>-self.width-2.)&(x>-36.)
        clear = not np.any(left)
        self.clear = self.clear+1 if clear else 0
        if self.state in ('LANE','FOLLOW'):
            gap = self.measure(x,y,s,t)
            if gap is None or not free:
                if self.state=='FOLLOW':
                    self.change('LANE',t,s)
                return math.inf,False
            if self.state=='LANE':
                print('LiDAR lead',round(self.velocity*3.6,1),'km/h gap',round(gap,1),'m',flush=True)
                self.change('FOLLOW',t,s)
            # A lane change needs two transitions plus room to pass and signal.
            end = np.searchsorted(self.arc,s+110.)
            gentle = end<self.end-250 and np.ptp(self.heading[index:end])<.36
            if (self.clear>=7 and 30.<gap<38. and speed>self.velocity+2.5
                    and gentle and abs(shift)<.55):
                self.rear = s+gap
                self.last_seen = t
                self.change('LEFT',t,s)
            else:
                # With no opening, keep a following gap rather than repeatedly
                # accelerating up to the raw near-brake threshold.
                return max(0.,self.velocity+.28*(gap-15.)),False

        in_lane = abs(y)<1.45
        if self.state=='LEFT' and (not clear or not free) and s<=self.shift_start:
            self.change('FOLLOW',t,s)
            self.samples.clear()
            return self.velocity,False
        # Continue checking the destination lane after committing. Never cut
        # across a newly occupied lane or interpret missing scans as clearance.
        if not free or np.any(left & (x>-5.)):
            return 0.,True
        if self.state=='LEFT' and s>=self.shift_start+self.SHIFT and shift<-self.width+.45:
            self.change('PASS',t,s)
        if self.state in ('LEFT','PASS'):
            dt = t-self.last_seen
            expected = self.rear+dt*self.velocity
            lead = x[in_lane & (x+s>expected-1.5) & (x+s<expected+6.)]
            if len(lead)>=3:
                self.last_seen = t
                # Keep the longitudinal estimate anchored to the observed back,
                # allowing for visibility changing from back to side to front.
                self.rear = expected+float(np.clip(s+lead.min()-expected,-.09,.09))
                if shift<-self.width+.55 and lead.min()<1. and lead.max()>-1.:
                    self.alongside = True
                rear_clear = lead.max()<-11. and not np.any(in_lane & (x>-11.) & (x<38.))
                self.behind = self.behind+1 if self.alongside and rear_clear else 0
            else:
                self.behind = 0
                if dt>.6:
                    return 0.,True
            if self.state=='PASS' and self.behind>=4:
                print('LiDAR lead behind',round(-lead.max(),1),'m',flush=True)
                self.change('RIGHT',t,s)
        if self.state=='RIGHT':
            if np.any(in_lane & (x>-9.) & (x<34.)):
                if s<=self.shift_start:
                    self.behind = 0
                    self.change('PASS',t,s)
                return 0.,True
            if s>=self.shift_start+self.SHIFT and abs(shift)<.25:
                self.completed.add(leg)
                self.change('DONE',t,s)
        return 8.,False
