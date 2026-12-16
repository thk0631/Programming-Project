"""Surface paint and the three-lamp signal for the Sketch Town review."""
import xml.etree.ElementTree as ET

import carla
import cv2
import numpy as np
from pathlib import Path


def arrow_paint(origin, forward, *, prohibited=False):
    """Flat, filled arrows, with a white X facing drivers entering the wrong way."""
    scale = 1.45 if prohibited else 1.
    if prohibited:
        forward = -1. * forward
    right = carla.Vector3D(-forward.y,forward.x,0.)
    white = carla.Color(2,2,2)
    # CARLA strokes have height as well as width. Overlap narrow strips
    # instead of raising a single half-metre-thick beam above the roadway.
    stroke = .07

    def point(s, d):
        p = origin + forward*(s*scale) + right*(d*scale)
        return carla.Location(p.x,p.y,p.z+.005)

    # A 50 cm shaft and a solid, swept head, enlarged on the wide exits.
    head_shift = .30 if prohibited else 0.
    for d in np.linspace(-1.,1.,2*round(18*scale)+1):
        tip = head_shift+2.6-2.18*abs(d)
        if abs(d)>=.25:
            start = head_shift+.93-.63*abs(d)
        elif prohibited:
            # Leave a narrow band of bare pavement around the white X.
            gap = .52+abs(d)
            yield point(-2.8,d), point(-1.-gap,d), stroke, white
            start = -1.+gap
        else:
            start = -2.6
        yield point(start,d), point(tip,d), stroke, white
    if prohibited:
        for sign in (-1,1):
            for d in np.linspace(-.15,.15,15):
                yield point(-2.+d,sign*(-1.-d)), point(d,sign*(1.-d)), stroke, white


class FodShaker:
    """Visual grate on the outbound lane of the wide G entrance."""
    half_length = 3.
    half_width = 1.8
    pitch = .375

    def __init__(self, waypoint):
        self.pose = waypoint.transform
        p = self.pose.location
        f = self.pose.get_forward_vector()
        self.center = np.array([p.x, p.y])
        self.forward = np.array([f.x, f.y])

    def lines(self):
        pose = self.pose
        def point(s, d, z):
            p = pose.location + pose.get_forward_vector()*s + pose.get_right_vector()*d
            return carla.Location(p.x, p.y, p.z+z)

        dark, steel, yellow = carla.Color(0,0,0), carla.Color(1,1,1), carla.Color(5,3,0)
        a, b = self.half_length, self.half_width
        # Recessed bed, longitudinal supports and transverse steel bars.
        for s in np.arange(-a+.06, a, .12):
            yield point(s,-b,.01), point(s,b,.01), .14, dark
        for d in np.linspace(-b,b,9):
            yield point(-a,d,.085), point(a,d,.085), .06, steel
        for s in np.arange(-a, a+.01, self.pitch):
            yield point(s,-b,.10), point(s,b,.10), .11, steel
        for d in (-b,b):
            yield point(-a,d,.12), point(a,d,.12), .16, yellow

    def bounce(self, pos, yaw, speed):
        """Preview pixels only. Approximate the Charger's axles 3 m apart."""
        if speed < .1 or abs(pos[0]-self.center[0]) > 6:
            return 0.
        heading = np.array([np.cos(yaw),np.sin(yaw)])
        offset = 0.
        for axle in (-1.5,1.5):
            delta = pos-self.center+axle*heading
            s = delta @ self.forward
            d = delta @ (-self.forward[1],self.forward[0])
            if abs(s) <= self.half_length and abs(d) < self.half_width:
                offset += .8*np.sin(2*np.pi*s/self.pitch)
        return offset


class SketchMarkings:
    def __init__(self, town):
        self.paint = []
        self.signal = []
        self.shaker = None
        root = ET.fromstring(town.to_opendrive())
        roads = {node.get('name'): node for node in root.findall('road')}
        if not all(name in roads for name in ('B', 'I', 'G_in', 'H_gate')):
            return
        white, yellow = carla.Color(2, 2, 2), carla.Color(5, 3, 0)
        # The original two-way map has no prohibited entrance at either end.
        one_way = {}
        for name, ids in (('B',(1,2)), ('I',(-1,-2))):
            driving = roads[name].findall("lanes/laneSection/*/lane[@type='driving']")
            if {int(lane.get('id')) for lane in driving} == set(ids):
                one_way[name] = ids

        def lanes(name, distance, ids=(-1, 1)):
            road_id = int(roads[name].get('id'))
            return [town.get_waypoint_xodr(road_id, k, distance) for k in ids]

        def point(wp, fraction):
            t = wp.transform
            p = t.location + t.get_right_vector() * (wp.lane_width * fraction)
            return carla.Location(p.x, p.y, p.z + .055)

        def centre(name, distance):
            ids = one_way.get(name,(-1,1))
            a, b = lanes(name, distance, ids)
            p = (a.transform.location + b.transform.location) / 2
            return carla.Location(p.x, p.y, p.z + .055)

        def solid(name, start, end, color, step=1.):
            # Sample the bends and reuse each endpoint so there are no gaps.
            a = centre(name, start)
            for s in np.arange(start+step, end, step):
                b = centre(name, float(s))
                self.paint.append((a, b, .16, color))
                a = b
            self.paint.append((a, centre(name, end), .16, color))

        def dashed(name, start=0.):
            length = float(roads[name].get('length'))
            for s in range(0, int(length), 7):
                end = min(s+3, length-.01)
                if end > start:
                    self.paint.append((centre(name, max(start,s)), centre(name, end), .16, white))

        # G is driven towards decreasing OpenDRIVE s. Only the Alpha side
        # of the departure bay connects to the white approach line.
        stop_s = 2.
        solid('G_in', stop_s, float(roads['G_in'].get('length'))-.001, white)
        plaza = roads.get('G_plaza')
        if plaza is not None and plaza.find("lanes/laneSection/right/lane[@type='driving']") is not None:
            middle = float(plaza.get('length'))/2
            self.paint.append((centre('G_plaza', 0.), centre('G_plaza', middle), .16, white))
            dashed('G_plaza', middle)

        # Include the shoulders. The two lane tangents diverge in the taper,
        # so use their centres at the same s to get the road's cross-section.
        a, b = lanes('G_in', stop_s)
        across = (b.transform.location-a.transform.location).make_unit_vector()
        stop_width = .38

        def edge(wp, side):
            shoulder = wp.get_right_lane()
            width = wp.lane_width/2
            if shoulder and shoulder.lane_type == carla.LaneType.Shoulder:
                width += shoulder.lane_width
            # CARLA extends both end caps by half the stroke width.
            p = wp.transform.location + across*(side*(width-stop_width/2))
            return carla.Location(p.x, p.y, p.z+.02)

        self.paint.append((edge(a,-1), edge(b,1), stop_width, white))

        for name in ('B','I'):
            dashed(name)
        for name,ids in one_way.items():
            # B ends at Delta (s=0), I at Alpha (s=length). Keep both
            # crossed arrows inside the flared exit, clear of the junction.
            s = 6. if name=='B' else float(roads[name].get('length'))-6.
            a,b = lanes(name,s,ids)
            # Align the pair with the road, not the diverging lane tangents.
            across = (b.transform.location-a.transform.location).make_unit_vector()
            forward = carla.Vector3D(across.y,-across.x,0.)
            for lane in (a,b):
                self.paint.extend(arrow_paint(lane.transform.location,forward,prohibited=True))
        length = float(roads['H_gate'].get('length'))
        solid('H_gate', 0., length-.01, yellow, step=2.)
        for distance in range(30, int(length), 6):
            for a, b in zip(lanes('H_gate', distance), lanes('H_gate', min(distance+3, length-.01))):
                self.paint.append((point(a, .5), point(b, .5), .16, white))

        if float(roads['G_in'].get('length')) > 130:
            self.shaker = FodShaker(lanes('G_in', 14., (1,))[0])
            self.paint.extend(self.shaker.lines())

        # Face inbound traffic at the H end of the plaza.
        _, incoming = lanes('H_gate', 1.)
        t = incoming.transform
        right = t.get_right_vector()

        def fixture(offset, height, forward=0.):
            p = t.location + right * offset + t.get_forward_vector() * forward
            return carla.Location(p.x, p.y, p.z + height)

        metal = carla.Color(1, 1, 1)
        dark = carla.Color(0, 0, 0)
        self.paint.extend([
            (fixture(7, 0), fixture(7, 5.6), .24, metal),
            (fixture(7, 5.6), fixture(-1.3, 5.6), .23, metal),
            (fixture(-1.55, 5.34), fixture(.8, 5.34), .90, dark),
        ])
        self.signal = [fixture(offset, 5.34, -.58) for offset in (-1.23, -.4, .43)]

        self.face_corners = [fixture(u, z, -.65) for u,z in
                             [(-1.69,5.82),(.89,5.82),(.89,4.86),(-1.69,4.86)]]
        source = cv2.imread(str(Path(__file__).with_name('signal_face.png')))
        face = cv2.cvtColor(source[66:194, 23:377], cv2.COLOR_BGR2RGB)
        y, x = np.indices(face.shape[:2])
        face[(face.min(axis=2)>150) & (y<16)] = (24,26,30)
        self.faces = []
        for active in range(3):
            texture = face.copy()
            for j, cx in enumerate((58,176,292)):
                lens = (x-cx)**2 + (y-69)**2 < 46**2
                if j != active:
                    texture[lens] = texture[lens]//9+5
                else:
                    texture[lens] = np.clip(texture[lens]*1.4,0,255)
            self.faces.append(texture)

    def render_face(self, rgb, frame):
        if not self.signal:
            return
        h,w = rgb.shape[:2]
        matrix = np.asarray(frame.transform.get_inverse_matrix())
        focal = w/(2*np.tan(np.radians(frame.fov/2)))
        x,y,z,_ = matrix @ np.array([[p.x,p.y,p.z,1] for p in self.face_corners]).T
        if min(x)<1 or max(x)>100:
            return
        dst = np.float32(np.column_stack((w/2+focal*y/x,h/2-focal*z/x)))
        if dst[1,0] <= dst[0,0]:
            return
        transform = cv2.getPerspectiveTransform(np.float32([[0,0],[353,0],[353,127],[0,127]]),dst)
        cv2.warpPerspective(self.faces[self.active],transform,(w,h),dst=rgb,borderMode=cv2.BORDER_TRANSPARENT)

    def draw(self, debug, lifetime=61.):
        for a, b, width, color in self.paint:
            debug.draw_line(a, b, width, color, lifetime, True)

    def draw_lamps(self, debug, now, lifetime=.25):
        phase = now % 23
        active = 0 if phase < 10 else 2 if phase < 20 else 1
        self.active = active
        colors = (carla.Color(2, 0, 0), carla.Color(3, 2, 0), carla.Color(0, 2, 0))
        for i, lamp in enumerate(self.signal):
            top = carla.Location(lamp.x, lamp.y, lamp.z+.09)
            bottom = carla.Location(lamp.x, lamp.y, lamp.z-.09)
            debug.draw_line(bottom, top, .48, colors[i] if i == active else carla.Color(0, 0, 0),
                            lifetime, True)
