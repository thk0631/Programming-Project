"""Continuous station or landing preview from G."""
from collections import Counter, deque
from pathlib import Path
import argparse
import sketch_routes
import sketch_rgb
from sketch_trace import SensorTrace
from sketch_ground import ensure_ground
from sketch_lidar import DELTA_ENTRY
from sketch_encounters import EncounterHistory, KINDS, SPECIAL
import secrets
import time
from sketch_traffic import Traffic, wheel_path
from sketch_pavement import Pavement
from sketch_solid import SolidScenery
from sketch_yield import Yield, shoulders
from sketch_passing import Passing, passing_link
from sketch_slow_car import SlowCar
from queue import Queue, Empty
import math
import xml.etree.ElementTree as ET

import carla
import cv2
import numpy as np
import pygame

from collision_avoidance_system.sketch_exhibit import draw_ground_cover
from collision_avoidance_system.sketch_hangars import placements, named_hangars, parking_stops, draw_layout
from collision_avoidance_system.sketch_plaza import Plaza
from collision_avoidance_system.sketch_markings import SketchMarkings
from preview_sketch_grass import grass_image
from sketch_hangar import shade_hangar


LIDAR_RANGE_M = 72
LIDAR_PANEL_SIZE = (140, 150)
DELTA_HALF_WIDTH = 5.4  # fixed half-width of the crossing traffic envelope
SHUTTLE_RADIUS = math.hypot(2.55, 1.)  # front corner at any steering angle
DELTA_BUFFER = 3.5
SIGNAL_LEAD_M = 5.


def turn_windows(headings,arc,inbound,outbound,ring):
    """Signed turns along the final route, excluding bends within a through road."""
    # G_in and B/I are continuous lanes even where their headings change
    # substantially. The connectors, apron and pickup loops contain actual turns.
    headings = np.unwrap(headings)
    curvature = np.gradient(headings,arc)
    sign = np.where((abs(curvature)>.003)&(ring==0),np.sign(curvature),0)
    sign[:inbound] = 0
    sign[outbound+1:] = 0
    cuts = np.r_[0,np.flatnonzero(np.diff(sign))+1,len(sign)]
    windows = []
    for start,stop in zip(cuts,cuts[1:]):
        if not sign[start]:
            continue
        if abs(headings[stop-1]-headings[start])<math.radians(35):
            continue
        # CARLA yaw increases clockwise. Snap the entry to the road boundary
        # if the sampled tangent changes one sample into the connector.
        if start==inbound+1 or (start>=2 and ring[start-2] and not ring[start-1]):
            start -= 1
        windows.append((arc[start],arc[stop-1],'right' if sign[stop-1]>0 else 'left'))
    return windows


def indicator_at(windows,progress,hazard):
    """Hazards temporarily override a turn. Use distance along the route."""
    if hazard:
        return 'hazard'
    for start,end,direction in reversed(windows):
        if start-SIGNAL_LEAD_M<=progress<=end:
            return direction
    return 'off'


class ShuttleControls:
    """Apply the pedal command and lights together, including emergency stops."""
    def __init__(self, car):
        self.car = car
        self.last_lights = None
        self.brake_frames = deque(maxlen=16)
        lamps = carla.VehicleLightState
        self.signals = {'off':lamps.NONE, 'left':lamps.LeftBlinker,
                        'right':lamps.RightBlinker, 'hazard':lamps.LeftBlinker|lamps.RightBlinker}

    def apply(self, control, indicator):
        self.car.apply_control(control)
        # set_light_state replaces the entire mask. A turn or hazard change
        # must not clear Brake, and releasing the pedal must keep the blinkers.
        flags = int(self.signals[indicator])
        if control.brake > 0.:
            flags |= int(carla.VehicleLightState.Brake)
        if flags != self.last_lights:
            self.car.set_light_state(carla.VehicleLightState(flags))
            self.last_lights = flags

    def record_tick(self, tick):
        # The tick just simulated used the previous control command.
        if self.last_lights & int(carla.VehicleLightState.Brake):
            self.brake_frames.append(tick)

    def show_brake_lights(self, rgb, frame):
        # The rigidly attached 800x480 chase camera resolves only four red
        # pixels per side on Low. Enhance those lenses on the display copy,
        # below the amber indicators and before the camera-shake effect.
        if frame not in self.brake_frames:
            return
        patch = rgb[338:378,356:444]
        light = np.zeros_like(patch)
        for a,b in [((13,26),(21,29)),((74,26),(66,29)),((39,8),(48,8))]:
            cv2.line(light,a,b,(235,62,27),2,cv2.LINE_AA)
        halo = cv2.GaussianBlur(light,(11,11),2.)
        cv2.add(patch,halo,dst=patch)
        cv2.add(patch,light,dst=patch)


def lidar_panel(points):
    """Top-down sensor frame. Leave the top strip free for the legend."""
    width, height = LIDAR_PANEL_SIZE
    center = (width//2, 82)
    radius = 65
    panel = np.zeros((height, width, 3), np.uint8)
    for r in (radius//2, radius):
        cv2.circle(panel, center, r, (36, 63, 69), 1, cv2.LINE_AA)
    cx, cy = center
    cv2.fillConvexPoly(panel, np.array([(cx,cy-4),(cx+2,cy+2),(cx-2,cy+2)]),
                       (255,90,40))
    # CARLA x points forward and y points right. Keep equal scales on both axes.
    scale = radius / LIDAR_RANGE_M
    px = np.rint(points @ np.array([[0.,-scale],[scale,0.]]) + center).astype(int)
    px = px[(px[:,0]>=0)&(px[:,0]<width)&(px[:,1]>=0)&(px[:,1]<height)]
    panel[px[:,1],px[:,0]] = (0,255,185)
    return panel


def resample(points):
    points = np.array(points)
    arc = np.r_[0., np.cumsum(np.linalg.norm(np.diff(points,axis=0),axis=1))]
    return np.column_stack([np.interp(np.arange(0,arc[-1],.4),arc,v) for v in points.T])


def vehicle_network(town):
    # Select permitted streets before constructing the directed junction graph.
    elements = ET.fromstring(town.to_opendrive()).findall('road')
    streets = {'B', 'I', 'A_access', 'F_access', 'top_access', 'lowleft_access',
               'bottom_access', 'E12', 'E23', 'G_in', 'G_plaza', 'H_gate'}
    roads = {r.get('name'): r for r in elements if r.get('name') in streets}
    edges = {}
    for road in elements:
        name = road.get('name')
        if '->' not in name:
            continue
        source, target = name.split(':')[-1].split('->')
        if source in roads and target in roads:
            edges.setdefault(source, {})[target] = name
            roads[name] = road
    return roads, edges


def outer_speed_profile(s, endpoint):
    """Move the 85 m slowdown 20 m upstream at the north road's Delta end."""
    north_to_delta = np.linalg.norm(endpoint-(-210.,-41.))<2.
    remaining = s[-1]-s-(20. if north_to_delta else 0.)
    u = np.clip(np.minimum(s,remaining)/85.,0.,1.)
    return (20+20*u*u*(3-2*u))/3.6


def limit_delta_entry(route, arc, limits, begin, end):
    """Slow on the north approach before reaching the shared crossing."""
    if np.linalg.norm(route[end]-(-210.,-41.)) >= 2.:
        return
    # Use the nearest edge of the mapped traffic corridor, not its centre.
    # Keep a low approach speed up to the last buffered stopping position.
    # Only sensor evidence may trigger a stop.
    line = DELTA_ENTRY[1] - DELTA_HALF_WIDTH - SHUTTLE_RADIUS - DELTA_BUFFER
    crossing = np.flatnonzero(route[end:,1] >= line)
    if not len(crossing):
        return
    region = slice(begin,end+crossing[0]+1)
    remaining = arc[end]-arc[region]
    u = np.clip((remaining-20.)/25.,0.,1.)
    limits[region] -= np.maximum(0.,limits[region]-2.5)*(1-u*u*(3-2*u))


def drive_profile(route,inbound,private,turns):
    gates = [max(0,i-50) for i in turns]
    # Round the tangent changes at the apron entrances without moving the
    # access-road endpoints. Blend into the original route over eight metres.
    for visit in turns:
        section = slice(visit-85, visit+86)
        window = route[section]
        smooth = cv2.GaussianBlur(window, (1, 31), sigmaX=5., sigmaY=5.)
        blend = np.clip((85-np.abs(np.arange(-85,86)))/20,0,1)
        route[section] += blend[:,None]*(smooth-window)
    # Limit lateral acceleration and taper the speed before each curve.
    headings = np.unwrap(np.arctan2(*np.gradient(route,axis=0).T[::-1]))
    arc_length = np.r_[0.,np.cumsum(np.linalg.norm(np.diff(route,axis=0),axis=1))]
    curvature = abs(np.gradient(headings,arc_length))
    curvature = np.convolve(curvature, np.ones(9)/9, mode="same")
    limits = np.minimum(7.,np.sqrt(1.5/np.maximum(.001,curvature)))
    # Blend from 20 to 40 km/h and back. Apply curve limits before the
    # backwards braking pass; these spans cover only the outer lanes.
    ring = np.zeros(len(route),dtype=int)
    blend = np.zeros(len(route))
    for number,(a,b) in enumerate(private,1):
        s = arc_length[a:b]-arc_length[a]
        u = np.clip(np.minimum(s,s[-1]-s)/85.,0.,1.)
        blend[a:b] = u*u*(3-2*u)
        ring[a:b] = number
        # Preserve the original steering lookahead and all turn limits.
        limits[a:b] = np.minimum(outer_speed_profile(s,route[b]),
                                 np.sqrt(3.4/np.maximum(.001,curvature[a:b])))
        limit_delta_entry(route,arc_length,limits,a,b)
    for visit in turns:
        limits = np.minimum(limits, 3.25 + .17*np.maximum(0.,abs(arc_length-arc_length[visit])-22))
    # Creep up to the blind shared junction on G_in in every mission.
    # No scene schedule, actor state or time input to the speed profile.
    approach = (route[:,0]>220)&(route[:,0]<249)&(abs(route[:,1]+21)<8)&(np.arange(len(route))<=inbound+10)
    limits[approach] = np.minimum(limits[approach],1.2)
    # Approach either E12 refuge with room to steer and brake.
    e12 = (abs(route[:,0]-198)<1)&(route[:,1]>-77)&(route[:,1]<-60)&(np.sin(headings)>.99)
    e12 |= (abs(route[:,0]-208)<1)&(route[:,1]<-36)&(route[:,1]>-53)&(np.sin(headings)<-.99)
    limits[e12] = np.minimum(limits[e12],3.25)
    for i in range(len(limits)-2,-1,-1):
        limits[i] = min(limits[i],math.sqrt(limits[i+1]**2+2*.4*1.2))
    for i in range(1,len(limits)):
        if ring[i]:
            limits[i] = min(limits[i],math.sqrt(limits[i-1]**2+.8))
    return gates,headings,arc_length,limits,ring,blend


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed",type=int,help="Replay a fixed draw without changing the automatic rotation")
    parser.add_argument("--mode",choices=("station","landing"),default="landing")
    parser.add_argument("--second",type=int,choices=(2,4))
    parser.add_argument("--alpha2-delta3", action="store_true")
    parser.add_argument("--alpha-tour",action="store_true",help="Station A1 A2 A4 with raw LiDAR")
    parser.add_argument("--via",nargs="+",type=str.upper,choices=sketch_routes.CODES)
    parser.add_argument('--south-first',action='store_true',help=argparse.SUPPRESS)
    parser.add_argument('--require-encounter',action='store_true',help='Require a scheduled encounter and completed LiDAR yield')
    parser.add_argument('--encounter',choices=('auto','crossing')+SPECIAL+KINDS)
    parser.add_argument('--pass-slow',action='store_true',
                        help='Put the single slow car on the first southern return')
    parser.add_argument('--section',choices=('alpha-entry','alpha-exit','delta-entry','delta-dock','deer','pass-slow','outer'),
                        help='Preview a short section. Use outer to keep normal automatic assignments')
    parser.add_argument('--leg',type=int,help='Outer-road traversal to preview, starting at 1 (--section outer)')
    parser.add_argument('--parked',nargs=2,type=str.upper,choices=('D1','D2','D3','D4'),
                        help='Two parked models for the fixed Delta entry test route')
    parser.add_argument('--hangars',action='store_true',
                        help='Keep all eight models inside their hangars for an entry control run')
    parser.add_argument('--rgb',action='store_true',help='Use four RGB views for stationary stand checks')
    parser.add_argument('--trace',help='Write sensor observations and decisions to a new ZIP for replay')
    parser.add_argument('--section-offset',type=int,choices=range(-5,6),default=0,
                        help='Shift the section start in metres for repeatability checks')
    args = parser.parse_args()
    automatic = args.seed is None and args.section is None and args.encounter in (None,'auto','deer')
    if args.seed is None:
        args.seed = secrets.randbits(32)
    if args.south_first:
        parser.error('South road I now returns from Delta only. Remove --south-first or use --section pass-slow.')
    if args.section_offset and not args.section:
        parser.error('--section-offset requires --section')
    alpha_entry = args.section=='alpha-entry'
    alpha_exit = args.section=='alpha-exit'
    dock = args.section=='delta-dock'
    deer_section = args.section=='deer'
    pass_section = args.section=='pass-slow'
    outer_section = args.section=='outer'
    if args.leg is not None and (not outer_section or args.leg<1):
        parser.error('--leg requires --section outer and a positive traversal number')
    if args.pass_slow and args.section and not pass_section:
        parser.error('Use --section pass-slow to test passing in isolation')
    if args.encounter=='deer' and args.section and not deer_section:
        parser.error('Use --section deer for a short outer-road crossing')
    station_entry = args.section=='delta-entry' and args.mode=='station'
    parked_section = args.section=='delta-entry' and not station_entry and args.encounter is None
    if args.hangars and (not (alpha_entry or parked_section) or args.parked or
                         args.encounter is not None or args.require_encounter):
        parser.error('--hangars requires a static alpha-entry or delta-entry test without --parked')
    if args.parked and (not parked_section or len(set(args.parked))!=2):
        parser.error('--parked requires two different bays and --section delta-entry without --encounter')
    parked_codes = tuple(sorted(args.parked or ('D2','D3')))
    if outer_section:
        if args.second or args.alpha2_delta3 or args.alpha_tour or args.encounter not in (None,'auto'):
            parser.error('Use --section outer with --via and automatic encounters')
        args.via = args.via or ['D2']
        args.leg = args.leg or 1
    elif pass_section:
        if (args.second or args.alpha2_delta3 or args.alpha_tour or args.encounter
                or (args.via and not args.via[0].startswith('D'))):
            parser.error('pass-slow section uses only the first return from Delta without --encounter')
        args.via = args.via or ['D2']
        args.pass_slow = True
    elif deer_section:
        if (args.second or args.alpha2_delta3 or args.alpha_tour or args.encounter not in (None,'deer')
                or (args.via and not args.via[0].startswith('D'))):
            parser.error('deer section uses the first outer road toward Delta')
        args.via = args.via or ['D2']
        args.encounter = 'deer'
    elif alpha_exit:
        moving = args.mode=='station'
        preset = ['A2','A3'] if moving else ['D2','A2','A3','A1']
        allowed_encounters = (None,'overtake') if moving else (None,)
        if (args.second or args.alpha2_delta3 or args.alpha_tour or
                (args.via and args.via!=preset) or args.encounter not in allowed_encounters or
                (not moving and args.require_encounter)):
            parser.error('alpha-exit uses landing D2 A2 A3 A1 or station A2 A3 with overtake')
        args.via = preset
        args.encounter = 'overtake' if moving else 'auto'
    elif alpha_entry:
        if (args.mode!='landing' or args.second or args.alpha2_delta3 or
                args.alpha_tour or args.require_encounter or args.encounter is not None or
                (args.via and args.via!=['D2','A2'])):
            parser.error('alpha-entry reproduces the D2 A2 landing turn with A2 parked')
        args.via = ['D2','A2']
    elif dock:
        if (args.mode!='landing' or args.second or args.alpha2_delta3 or
                args.alpha_tour or (args.via and not args.via[0].startswith('D'))):
            parser.error('delta-dock requires a Delta landing from the north')
        args.via = args.via or ['D2','D3','D4','A2','A3']
    elif station_entry:
        if (not args.via or not args.via[0].startswith('D') or
                args.second or args.alpha2_delta3 or args.alpha_tour):
            parser.error('station delta-entry requires --via starting at Delta from the north')
    elif args.section:
        if (args.mode!='landing' or args.second or args.alpha2_delta3 or
                args.alpha_tour or (args.via and args.via!=['D2','D3'])):
            parser.error('delta-entry uses northbound access to landing D2 D3')
        args.via = ['D2','D3']
    args.encounter = args.encounter or 'auto'
    if args.alpha_tour and (args.mode!="station" or args.second or args.alpha2_delta3):
        parser.error("--alpha-tour requires --mode station without another preset")
    mixed = args.alpha2_delta3
    if mixed and args.second:
        parser.error("Choose either --alpha2-delta3 or --second")
    second = args.second or (2 if args.mode=="station" else 4)
    station = args.mode=="station"
    codes = ('A2', 'D3') if mixed else ('A1', f'A{second}')
    if args.alpha_tour:
        codes = ('A1','A2','A4')
    if args.via:
        if mixed or args.second or args.alpha_tour or len(set(args.via))!=len(args.via):
            parser.error("Use --via with distinct stops and no other preset")
        codes = tuple(args.via)
    has_delta = any(k.startswith('D') for k in codes)
    if (args.pass_slow or outer_section) and not has_delta:
        parser.error('An outer-road preview or --pass-slow requires a Delta stop in --via')
    title = args.mode.upper()+' G > '+' > '.join(codes)+' > G'
    if outer_section:
        title = f'OUTER ROAD   LEG {args.leg}'
    elif pass_section:
        title = 'SOUTH I   SLOW CAR'
    elif deer_section:
        title = 'NORTH B   DEER CROSSING'
    elif alpha_exit:
        title = 'A2 > A3  '+('OVERTAKE' if station else 'PARKED')
    elif alpha_entry:
        title = 'ALPHA > NORTH  PARKED A2'
    elif dock:
        title = 'DELTA  '+codes[0]+' PICKUP TEST'
    elif station_entry:
        title = 'DELTA ENTRY  STATION '+codes[0]
    elif args.section:
        title = 'DELTA ENTRY  D2 > D3'
        if parked_section:
            title = 'DELTA ENTRY  PARKED '+' + '.join(parked_codes)
    if args.hangars:
        title = ('ALPHA > NORTH' if alpha_entry else 'DELTA ENTRY')+'  ALL IN HANGARS'
    if args.rgb:
        title += '  RGB+LiDAR'
    client = carla.Client('localhost',2000)
    # Loading the extra vehicle mesh on a cold server can stall one tick.
    tick_timeout = 45. if has_delta and args.section in (None,'outer','pass-slow') else 10.
    client.set_timeout(tick_timeout)
    world = client.get_world()
    town = world.get_map()
    layout = tuple(placements(town))
    labels = dict(named_hangars(layout)) if station else parking_stops(layout)
    destinations = tuple(('알파 ' if k[0]=='A' else '델타 ')+k[1] for k in codes)
    stops = len(destinations)
    solids = SolidScenery(client,world)
    scenery = tuple('델타 '+k[1] for k in parked_codes) if parked_section else destinations
    if args.hangars:
        # Use exactly the same shuttle route, sensors and decision logic.
        # Only the independent background changes.
        hangars = dict(named_hangars(layout))
        traffic = Traffic(hangars,args.seed,'station',tuple(hangars),solids,tour=True)
        print('Static hangars',len(traffic.tracks),flush=True)
    else:
        traffic = Traffic(labels,args.seed,args.mode,scenery,solids,tour=True,requested=args.encounter)
    plaza = Plaza(town)
    markings = SketchMarkings(town)
    history = None
    try:
        roads = vehicle_network(town)[0]
        if alpha_exit and not station:
            # Recreate the landing route after the D2 apron wait, with
            # the four arrivals already parked. No observations are seeded.
            route,inbound,outbound,private,visits = sketch_routes.build(
                town,roads,codes,resample,True,edge_waits={0:None})
            turns = visits[:-1]
            traffic.start_delta_section(advance_encounter=False)
        elif parked_section or args.hangars:
            route,inbound,outbound,private,visits = sketch_routes.build(
                town,roads,codes,resample,not station)
            turns = visits[:-1]
        else:
            if automatic:
                history = EncounterHistory(Path(__file__).resolve().parents[1]/'.lab/sketch_encounters.json')
            route,inbound,outbound,private,visits,turns = sketch_routes.schedule(
                town,roads,codes,resample,traffic,section=args.section,
                force_first=args.pass_slow,history=history)
            if history is not None:
                print('Apron replay --seed',args.seed,'--encounter',traffic.kind,flush=True)
    except (ValueError,OSError) as exc:
        parser.error(str(exc))
    # Paint all eight routes once, including inactive ones. No times or live poses.
    pavement = Pavement(wheel_path(path) for key,(path,_) in traffic.tracks.items()
                        if key!=traffic.transit)
    crossings = traffic.crossings
    slow_leg = traffic.slow_leg
    if outer_section:
        if args.leg>len(private):
            parser.error(f'This route has {len(private)} outer road traversals')
        # Ignore skipped scenery in this test only. The controller still monitors
        # both kinds of objects on every outer road using the same sensor logic.
        crossings = [animal for animal in crossings if animal.leg==args.leg-1]
        if slow_leg!=args.leg-1:
            slow_leg = None
    if args.require_encounter and not (traffic.scenario or crossings or slow_leg is not None):
        parser.error("No local encounter for this route")
    gates,headings,arc_length,limits,ring,blend = drive_profile(route,inbound,private,turns)
    signals = turn_windows(headings,arc_length,inbound,outbound,ring)
    slow_car = SlowCar(route,arc_length,private,slow_leg) if slow_leg is not None else None
    if slow_car:
        print('Encounter plan slow car I leg',slow_leg+1,'of',len(private),flush=True)
    passing = None
    if private and args.section in (None,'outer','pass-slow','deer'):
        try:
            passing = Passing(route,[passing_link(town,route,span) for span in private])
        except ValueError as exc:
            parser.error(str(exc))
    stats = {}
    edge_waits = {}
    # Decide at the approach fork, using only the current pickup observation.
    forks = {}
    if not station and args.section in (None,'delta-dock'):
        for j,code in enumerate(codes):
            if code.startswith('D') and (not j or not codes[j-1].startswith('D')):
                begin_leg = visits[j-1] if j else 0
                leg = route[begin_leg:visits[j]]
                forks[j] = begin_leg+int(np.argmin(np.linalg.norm(leg-[-226.,-24.5],axis=1)))
    begin = 0
    initial_stage = 0
    if outer_section:
        a,b = private[args.leg-1]
        initial_stage = int(np.searchsorted(visits,a))
        start_s = arc_length[a]
        # Use the same window for either event in both directions.
        begin = int(np.searchsorted(arc_length,start_s+105.+args.section_offset))
        section_end = int(np.searchsorted(arc_length,arc_length[b]-125.))
        if not station:
            traffic.start_delta_section(advance_encounter=False)
    elif pass_section:
        a,_ = private[slow_leg]
        initial_stage = int(np.searchsorted(visits,a))
        start_s = arc_length[a]
        begin = int(np.searchsorted(arc_length,start_s+190.+args.section_offset))
        section_end = int(np.searchsorted(arc_length,start_s+460.))
        if not station:
            traffic.start_delta_section(advance_encounter=False)
    elif deer_section:
        crossing_s = arc_length[crossings[0].crossing]
        begin = int(np.searchsorted(arc_length,crossing_s-130.+args.section_offset))
        section_end = int(np.searchsorted(arc_length,crossing_s+60.))
        if not station:
            traffic.start_delta_section(advance_encounter=False)
    elif alpha_exit:
        initial_stage = codes.index('A3')
        exit_s = arc_length[visits[initial_stage-1]]
        begin = int(np.searchsorted(arc_length,exit_s+args.section_offset))
        section_end = int(np.searchsorted(arc_length,exit_s+125.))
        print('A2 exit section',begin,section_end,flush=True)
    elif alpha_entry:
        # At this turn A2 has already arrived. Move only background scenery
        # to its parking position. Do not pre-populate perception or arrivals.
        if not args.hangars:
            traffic.start_delta_section(advance_encounter=False)
        turn = arc_length[private[0][0]]
        begin = int(np.searchsorted(arc_length,turn-76.+args.section_offset))
        section_end = int(np.searchsorted(arc_length,turn+25.))
        print('Alpha entry section',begin,section_end,flush=True)
    elif args.section:
        # Station departures use their normal route trigger even in a short run.
        if not station_entry and not args.hangars:
            traffic.start_delta_section(advance_encounter=not dock)
        exit_s = arc_length[private[0][1]]
        begin = int(np.searchsorted(arc_length,exit_s-170.+args.section_offset))
        section_end = int(np.searchsorted(arc_length,exit_s+55.))
        if dock:
            section_end = visits[0]+10
        print('Delta entry section',begin,section_end,
              'hangars' if args.hangars else 'parked' if parked_section else traffic.kind,flush=True)
    guard = Yield(shoulders(town,route,headings),route,parking_stops(layout),
                  dict(named_hangars(layout)))
    guard.passing = passing
    if args.rgb:
        guard.perception.vision = sketch_rgb.StandVision(guard.perception.bays,dict(named_hangars(layout)))
    origin = town.transform_to_geolocation(carla.Location())
    scale = np.array([100/town.transform_to_geolocation(carla.Location(100,0,0)).longitude,
                      100/town.transform_to_geolocation(carla.Location(0,100,0)).latitude])
    original = world.get_settings()
    settings = world.get_settings()
    settings.synchronous_mode = True
    settings.fixed_delta_seconds = .08
    settings.max_substeps = 10
    actors = []
    def spawn(name,pose,parent=None,**attrs):
        bp = world.get_blueprint_library().find(name)
        for k,v in attrs.items():
            bp.set_attribute(k,str(v))
        actor = world.spawn_actor(bp,pose,attach_to=parent)
        actors.append(actor)
        return actor
    trace = SensorTrace(args.trace,guard) if args.trace else None
    try:
        ensure_ground(world)
        world.apply_settings(settings)
        pose = plaza.departure()
        if args.section:
            pose = carla.Transform(carla.Location(*route[begin],.35),
                                   carla.Rotation(yaw=math.degrees(headings[begin])))
        car = spawn('vehicle.dodge.charger_2020',pose,color='210,10,4')
        controls = ShuttleControls(car)
        indicator = 'off'
        controls.apply(carla.VehicleControl(brake=1.),indicator)
        display,fixes,imu,hits = [deque(maxlen=n) for n in (1,80,1,10)]
        spawn('sensor.camera.rgb',carla.Transform(carla.Location(x=-10,z=8),
              carla.Rotation(pitch=-25)),car,image_size_x=800,image_size_y=480,sensor_tick=.08).listen(display.append)
        feeds = {}
        if args.rgb:
            for angle in sketch_rgb.CAMERAS:
                feeds[angle] = deque(maxlen=1)
                spawn('sensor.camera.rgb',carla.Transform(carla.Location(z=2.15),
                      carla.Rotation(yaw=angle)),car,image_size_x=sketch_rgb.WIDTH,
                      image_size_y=sketch_rgb.HEIGHT,fov=sketch_rgb.FOV,
                      sensor_tick=.08).listen(feeds[angle].append)
        scans = Queue()
        spawn("sensor.lidar.ray_cast",carla.Transform(carla.Location(z=2.15)),car,
              channels=64,range=LIDAR_RANGE_M,points_per_second=800000,rotation_frequency=12.5,
              upper_fov=5,lower_fov=-20,dropoff_general_rate=0,dropoff_zero_intensity=0,
              noise_stddev=0).listen(scans.put)
        spawn('sensor.other.gnss',carla.Transform(),car).listen(fixes.append)
        spawn('sensor.other.imu',carla.Transform(),car).listen(imu.append)
        spawn('sensor.other.collision',carla.Transform(),car).listen(hits.append)
        pygame.init()
        screen = pygame.display.set_mode((800,480))
        pygame.display.set_caption(title)
        font = pygame.font.Font(None,26)
        lidar_legend = pygame.font.Font(None,18).render(
            f'LiDAR   360°   {LIDAR_RANGE_M} m',True,'white')
        clock = pygame.time.Clock()
        lifetime = 135. if dock else 100. if args.section else len(route)*.4/3+120
        draw_ground_cover(world.debug,lifetime)
        draw_layout(world.debug,layout,lifetime,keyed=True)
        plaza.draw(world.debug,lifetime,True)
        markings.draw(world.debug,lifetime)
        index,stage = begin,initial_stage
        frame_lags = Counter()
        progress = arc_length[index]
        stops_in_section = 0
        was_stopped = True
        start = hold = None
        last = -1
        hazard = False
        cruise = 0.
        pedal = 0.
        last_steer = 0.
        def fix(g):
            return np.array([g.longitude-origin.longitude,g.latitude-origin.latitude])*scale
        missed = 0
        while True:
            clock.tick(30)
            tick = world.tick(tick_timeout)
            controls.record_tick(tick)
            for deer in crossings:
                deer.advance(world,tick,index)
            if slow_car:
                slow_car.advance(world,tick,index)
            try:
                scan = scans.get(timeout=5)
                while scan.frame<tick:
                    scan = scans.get(timeout=5)
            except Empty:
                controls.apply(carla.VehicleControl(brake=1.),indicator)
                missed += 1
                print('LiDAR frame missing, braking',tick,flush=True)
                if missed>=3:
                    raise RuntimeError('LiDAR stream unavailable')
                continue
            missed = 0
            if scan.frame!=tick:
                raise RuntimeError("LiDAR frame mismatch")
            if any(e.type==pygame.QUIT or (e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE)
                   for e in pygame.event.get()):
                break
            if not display or len(fixes)<6 or not imu:
                continue
            images = {}
            # GNSS and IMU callbacks may complete after the scan. Never turn
            # a late pose into apparent motion, including in LiDAR-only mode.
            deadline = time.monotonic()+.1
            while (fixes[-1].frame<tick or imu[-1].frame<tick) and time.monotonic()<deadline:
                time.sleep(.0005)
            if fixes[-1].frame!=tick or imu[-1].frame!=tick:
                controls.apply(carla.VehicleControl(brake=1.),indicator)
                print('Skipped unmatched pose, braking',tick,fixes[-1].frame,imu[-1].frame,flush=True)
                continue
            # A late spectator image may repeat on screen. Consuming it
            # would skip the next LiDAR/control tick if rendering falls behind.
            frame = display[-1]
            g = fixes[-1]
            if start is None:
                start = g.timestamp
            t = g.timestamp-start
            pos = fix(g)
            earlier = fixes[-3]
            speed = np.linalg.norm(pos-fix(earlier))/max(.01,g.timestamp-earlier.timestamp)
            inertial = imu[-1]
            yaw = inertial.compass-math.pi/2
            index += int(np.argmin(np.linalg.norm(route[index:index+32]-pos,axis=1)))
            normal = np.array([-math.sin(headings[index]),math.cos(headings[index])])
            offset = guard.offset + (passing.offset(arc_length[index]) if passing else 0.)
            error = np.linalg.norm(route[index]-pos+offset*normal)
            if args.rgb:
                for angle,feed in feeds.items():
                    if feed:
                        photo = feed[-1]
                        images[angle] = (photo.frame,np.frombuffer(photo.raw_data,np.uint8)
                                         .reshape(photo.height,photo.width,4))
                pose = (pos,yaw) if g.frame==inertial.frame==tick else None
                guard.perception.vision.prepare(tick,pose,images)
                if args.section and len(images)==len(feeds):
                    frames = (scan.frame,g.frame,inertial.frame,frame.frame,*(images[a][0] for a in feeds))
                    frame_lags[tuple(tick-n for n in frames)] += 1
            traffic.update(world.debug,t,pos,yaw,index,destinations[:stage])
            if history is not None and traffic.actual:
                try:
                    history.record(traffic)
                except OSError as exc:
                    print('Cannot save apron history:',exc,flush=True)
                history = None
            for deer in crossings:
                deer.audit(tick,pos,yaw)
            if slow_car:
                slow_car.audit(tick,pos,yaw)
            blocked,lidar_cap = guard.update(scan,pos,yaw,route[index],headings[index],index,speed,t)
            if trace:
                trace.record(guard,scan,g,inertial,images,pos,yaw,index,headings[index],
                             speed,t,blocked,lidar_cap)
            if args.section:
                if speed<.08 and not was_stopped:
                    stops_in_section += 1
                    was_stopped = True
                    print('Section stop',round(t,2),pos.round(1),'SMALL CROSSING' if guard.small.active else guard.state,
                          'yaw',round(math.degrees(yaw),1),flush=True)
                elif speed>.5:
                    was_stopped = False
                if index>=section_end:
                    print('Section complete',round(t,2),'s stops',stops_in_section,flush=True)
                    break
                if t>(128 if dock else 95):
                    raise RuntimeError(f'{args.section} section timed out')
            if hold is not None and t-hold>=3 and stage<stops:
                stage += 1
                hold = None
            ready = station or stage==stops or guard.perception.parked(destinations[stage],t)
            if trace and not station and stage<stops:
                trace.frames[-1]['pickup'] = destinations[stage]
            if stage in forks and index>=forks[stage]:
                del forks[stage]
                if not ready:
                    edge_waits[stage] = None
                    route,inbound,outbound,private,visits = sketch_routes.build(
                        town,roads,codes,resample,True,edge_waits=edge_waits)
                    turns = visits[:-1]
                    gates,headings,arc_length,limits,ring,blend = drive_profile(
                        route,inbound,private,turns)
                    signals = turn_windows(headings,arc_length,inbound,outbound,ring)
                    traffic.rebind(private)
                    for deer in crossings:
                        deer.rebind(route,private)
                    if slow_car:
                        slow_car.rebind(route,arc_length,private)
                    if passing:
                        passing.rebind(route,[passing_link(town,route,span) for span in private])
                    for j,point in edge_waits.items():
                        gates[j] = point
                    for j in forks:
                        leg = route[visits[j-1]:visits[j]]
                        forks[j] = visits[j-1]+int(np.argmin(np.linalg.norm(leg-[-226.,-24.5],axis=1)))
                    guard.perception.route = route
                    guard.margins = shoulders(town,route,headings)
                    if dock:
                        section_end = visits[0]+10
                    print('Delta edge approach',codes[stage],round(t,2),route[gates[stage]].round(1),flush=True)
            goal = visits[stage] if ready else gates[stage]
            shared = inbound <= index < outbound and not any(a <= index < b for a,b in private)
            segment = ring[index]
            if segment:
                data = stats.setdefault(segment,[t,progress,0.,0.,0.])
                if blend[index]>=.999:
                    data[2] += speed*3.6
                    data[3] += 1
                data[4] = speed*3.6
            elif stats:
                for key,(start_time,start_s,total,count,end_speed) in stats.items():
                    print('Ring',key,'mean',round(3.6*(progress-start_s)/(t-start_time),1),
                          'middle',round(total/max(count,1),1),'exit',round(end_speed,1),flush=True)
                stats.clear()
            forward = np.array([math.cos(headings[index]), math.sin(headings[index])])
            progress = arc_length[index] + np.dot(pos-route[index],forward)
            gap = arc_length[goal]-progress
            if error>6 or hits:
                raise RuntimeError((pos,error,[(h.other_actor.type_id,h.normal_impulse) for h in hits]))
            if ready and gap<.55 and speed<.08 and hold is None:
                hold = t
                print('STOP',stage,pos.round(1),round(t,1),flush=True)
            target = math.sqrt(2.0*max(0.,gap-.35))
            target = min(target,limits[index],lidar_cap)
            cruise = min(target,cruise+.08*1.35)
            target = cruise
            stop = blocked or gap<.55 or hold is not None or t<1
            if stop:
                cruise = 0.
            boarding = hold is not None and stage < stops
            at_edge = stage in edge_waits and not ready and gap<.55
            requested_hazard = at_edge or boarding or (shared and blocked) or guard.state!="LANE" or guard.small.active
            if hazard != requested_hazard:
                hazard = requested_hazard
                print('Hazards',hazard,round(t,1),flush=True)
            requested = indicator_at(signals,progress,hazard)
            if passing and passing.indicator and not hazard:
                requested = passing.indicator
            if indicator != requested:
                indicator = requested
                print('Indicator',indicator,'at',round(t,2),'route m',round(progress,2),flush=True)
            aim = min(len(route)-1,np.searchsorted(arc_length,progress+4.4+1.2*blend[index]))
            dx,dy = route[aim]-pos
            offset = guard.offset + (passing.offset(progress) if passing else 0.)
            dx -= offset*math.sin(headings[aim])
            dy += offset*math.cos(headings[aim])
            steer = np.clip(math.atan2(5.8*(dy*math.cos(yaw)-dx*math.sin(yaw)),
                                      max(2.,dx*dx+dy*dy))/1.22,-.9,.9)
            last_steer += float(np.clip(steer-last_steer,-.065,.065))
            # One signed pedal command. Safety stops bypass comfort limits.
            # The outer-road throttle bias overshoots the slow entry target.
            # Taper it below the normal 20 km/h ring speed.
            boost = .30*min(1.,(limits[index]/(20./3.6))**2) if segment else 0.
            if passing and passing.state=='FOLLOW':
                boost = 0.
            request = .19 + .23*(target-speed) + boost
            if stop:
                request = -.45
            if blocked:
                pedal = -.75
            else:
                pedal += float(np.clip(request-pedal,-.07,.07))
                if not stop and pedal < 0 and speed < .1:
                    pedal = 0.
            controls.apply(carla.VehicleControl(steer=last_steer,
                throttle=min(.65,max(0.,pedal)), brake=max(0.,-pedal)),indicator)
            rgb = cv2.cvtColor(np.frombuffer(frame.raw_data,np.uint8).reshape(480,800,4),cv2.COLOR_BGRA2RGB)
            pavement.render(rgb,frame)
            mask = cv2.inRange(rgb,(0,126,0),(49,255,49))
            if cv2.countNonZero(mask):
                cv2.copyTo(grass_image(800,480,90,frame.transform),mask,rgb)
            shade_hangar(rgb)
            for deer in crossings:
                deer.render(rgb,frame)
            controls.show_brake_lights(rgb,frame.frame)
            # Animate only the spectator view, before drawing the fixed HUD.
            shake = markings.shaker.bounce(pos,yaw,speed) if markings.shaker else 0.
            if shake:
                rgb = cv2.warpAffine(rgb,np.float32([[1,0,0],[0,1,shake]]),
                                     (800,480),borderMode=cv2.BORDER_REPLICATE)
            screen.blit(pygame.image.frombuffer(rgb,(800,480),'RGB'),(0,0))
            name = '' if parked_section else (*codes,'G')[stage]
            status = 'VISITED' if hold else 'WAIT' if stop else 'DRIVE'
            if hold is not None and stage<stops:
                status = 'DROP OFF / HAZARDS' if station else 'PICK UP / HAZARDS'
            if at_edge:
                status = 'EDGE WAIT / HAZARDS'
            if guard.small.active:
                status = 'LiDAR CROSSING / HAZARDS'
            elif guard.state!='LANE':
                status = guard.state+' / HAZARDS'
                if guard.state=='HOLD':
                    status = guard.status
            elif blocked:
                status = 'LiDAR STOP'
            elif passing and passing.state not in ('LANE','DONE'):
                status = 'LiDAR '+passing.state
            panel = lidar_panel(guard.points)
            screen.blit(pygame.image.frombuffer(panel,LIDAR_PANEL_SIZE,'RGB'),(650,260))
            screen.blit(lidar_legend,(655,262))
            text = f'{title}   |   {name}   {status}    {speed*3.6:.1f} km/h'
            screen.blit(font.render(text,True,'white','#16242c'),(10,10))
            arrivals = sorted((at,k) for k,at in guard.perception.arrived.items() if k in destinations)
            summary = 'Arrivals   ' + '   '.join(f'{codes[destinations.index(k)]} {at:.1f}s' for at,k in arrivals)
            if station:
                summary = ' + '.join(codes)+f'   |   LiDAR passages: {guard.observations}'
            screen.blit(font.render(summary,True,'white','#16242c'),(10,448))
            pygame.display.flip()
            if int(t/10)!=last:
                last=int(t/10)
                print(round(t),pos.round(1),status,round(speed*3.6,1),'km/h hazards',hazard,flush=True)
            if stage==stops and hold is not None and t-hold>12:
                break
        if frame_lags:
            print('Frame lag (LiDAR GNSS IMU display front right rear left)',frame_lags.most_common(),flush=True)
        expected = 0 if parked_section or alpha_entry or (alpha_exit and not station) else len(traffic.movements) or 1
        for deer in crossings:
            print('Deer',deer.road,'grass exit',deer.crossed,'finished',deer.finished,
                  'clearance',round(deer.clearance,2),'m',flush=True)
        if slow_car:
            outcome = 'DONE' if slow_car.leg in passing.completed else 'INCOMPLETE'
            print('Slow pass',outcome,'minimum clearance',round(slow_car.clearance,2),'m',flush=True)
        if not pass_section and not outer_section and (not crossings or traffic.scenario):
            print('Actual gates',len(traffic.actual),'planned',expected,flush=True)
        if crossings and traffic.scenario:
            print('LiDAR traffic passages',guard.perception.passages,'small crossings',guard.small.passages,flush=True)
        if passing:
            print('LiDAR completed overtakes',len(passing.completed),flush=True)
        if not pass_section:
            print('LiDAR confirmed passages',guard.observations,flush=True)
            print('LiDAR completed yields' ,guard.cycles,flush=True)
        print('Model contacts',traffic.contacts,'physical contacts',len(hits),flush=True)
        if args.require_encounter and slow_car and (
                passing.completed!={slow_car.leg} or not 0.<slow_car.clearance<math.inf or hits or traffic.contacts):
            raise RuntimeError('Slow car pass or verified lane return incomplete')
        if (args.require_encounter and traffic.kind.startswith('delta-') and
                guard.perception.delta_arrivals!=set(traffic.movements)):
            raise RuntimeError('Intermediate landing not confirmed at the correct bay')
        if args.require_encounter and traffic.kind in ('overtake','head-on') and traffic.kind not in guard.edge_passes:
            raise RuntimeError('No confirmed stationary edge pass for requested direction')
        if args.require_encounter and crossings:
            if (hits or traffic.contacts or guard.small.passages!=len(crossings) or
                    any(not d.finished or not d.crossed or d.clearance<=0 or index<=d.crossing
                        for d in crossings)):
                raise RuntimeError('Deer crossing, LiDAR clearance or drive-away incomplete')
        if args.require_encounter and traffic.scenario and (len(traffic.actual)!=expected or
                guard.perception.passages!=expected or guard.cycles<=guard.small.passages):
            raise RuntimeError('Encounter incomplete. Check actual gates and LiDAR observations.')
    finally:
        if slow_car:
            slow_car.close()
        for deer in crossings:
            deer.close()
        if solids:
            solids.close()
        for actor in reversed(actors):
            actor.destroy()
        world.apply_settings(original)
        pygame.quit()
        if trace:
            trace.close()


if __name__=='__main__':
    main()
