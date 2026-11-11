"""R85 isolated junction76 driving profile, distinct from R84 local restart."""
import copy,hashlib,json
from pathlib import Path
from .crossing_yield import ConflictZone
from .intersection_driving import BrakingEnvelope,IntersectionDrivingConstraint
PROFILE='intersection_driving_v1'
SCOPE='INTERSECTION_DRIVING'
CONFIG='config/scenarios/m4_intersection_driving.json'
ROUTE='config/scenarios/m4_driving_ego_route.json'

def load(root):
    c=json.loads((Path(root)/CONFIG).read_bytes())
    # R85 c06 approved candidate only. Reject delivery/type mistakes before spawn;
    # actual blueprint, same-frame image and relative-pose readbacks remain mandatory.
    if (type(c.get('depth_width')) is not int or type(c.get('depth_height')) is not int or
        (c['depth_width'],c['depth_height'],c.get('depth_fov'))!=(1920,1440,120.) or
        c.get('depth_xyz')!=[2.35,0.,3.2] or c.get('depth_rotation')!=[-56.5,0.,0.] or
        type(c.get('depth_path_lookahead_m')) not in (int,float) or
        c['depth_path_lookahead_m']!=30.):
        raise ValueError('DRIVING_DEPTH_CONFIG_CONTRACT')
    if (c['profile']!=PROFILE or c['map']!='Town02' or c['junction_id']!=76 or
        c['requested_speed_kmh']!=20 or c['design_speed_kmh']!=35 or c['max_requests']!=1600 or
        c['control_window_s']!=80. or c['max_motion_s']!=40. or c['maximum_speed_mps']!=10/3.6 or
        c['route_file']!=ROUTE or hashlib.sha256((Path(root)/ROUTE).read_bytes()).hexdigest()!=c['route_sha256'] or
        c['actors']['hero']['blueprint']!='vehicle.lincoln.mkz_2020' or
        c['actors']['lead']['blueprint']!='vehicle.lincoln.mkz_2020'):
        raise ValueError('DRIVING_PROFILE_CONTRACT')
    return c

def layout(root,base):
    c=load(root);out=copy.deepcopy(base)
    out.update(actors=c['actors'],route_file=ROUTE,route_sha256=c['route_sha256'])
    return out

def initial_route_hint(root):
    """Static spawn-based search cursor; subsequent projections use sensor Ego."""
    c=load(root);p=c['actors']['hero']
    return min(range(len(c['ego_route'])-1),key=lambda i:
        (c['ego_route'][i]['x']-p['carla_x_m'])**2+(c['ego_route'][i]['y']-p['carla_y_m'])**2)

def conflict_config(root):
    c=load(root)
    return dict(profile=PROFILE,zone=c['zone'],coordinates='project_world_xy_m',max_age_s=.1,
        geometry_source='STATIC_SCENARIO_ROUTE_DESIGN_NOT_ACTOR_OBSERVATION',
        sha256=hashlib.sha256((Path(root)/CONFIG).read_bytes()).hexdigest())

def policy(root):
    c=load(root)
    from .adapters.intersection_object_tracks import route_contract
    zone=ConflictZone(**c['zone'])
    return IntersectionDrivingConstraint(zone=ConflictZone(**c['zone']),route_sha256=c['route_sha256'],
        envelope=BrakingEnvelope(c['brake_deceleration_design_mps2'],.1,.2,1.,.3,c['ego_speed_limit_mps'],
            'DESIGN_ASSUMPTION_NOT_MEASURED_BRAKING'),cruise_mps=c['requested_speed_kmh']/3.6,
        conflict_entry_m=c['conflict_entry_m'],conflict_exit_m=c['conflict_exit_m'],
        controlled_single_crossing=True,near_path_required_m=2.,clear_hold_s=.15,
        stop_line_m=c['signal_stop']['progress_m'],
        curve_intervals=((c['junction_entry_m'],c['junction_exit_m'],2.),),
        npc_route_contract=route_contract(c['npc_route'],zone,c['maximum_speed_mps']))


class CruiseRelease:
    """SR NPC release uses sensor speed, never commands the Ego or changes lights."""
    def __init__(self,config):
        self.c=config;self.since=None;self.reached=False;self.released=False;self.rows=[]
    def observe(self,estimate,clock,driving):
        if (estimate.status!='READY' or estimate.ego.stamp.frame!=clock.frame or
            estimate.ego.stamp.timestamp_s!=clock.timestamp_s):raise ValueError('CRUISE_SENSOR_STAMP')
        speed=estimate.ego.speed_mps*3.6
        band=self.c['cruise_band_kmh'];self.reached|=speed>=self.c['requested_speed_kmh']
        if band[0]<=speed<=band[1]:self.since=clock.timestamp_s if self.since is None else self.since
        else:self.since=None;self.reached=False
        held=clock.timestamp_s-self.since if self.since is not None else 0.
        from .types import Signal
        ready=(not self.released and self.reached and held>=self.c['cruise_hold_s'] and
            driving.signal.state is Signal.GREEN and driving.signal.stamp.frame==clock.frame)
        self.rows.append(dict(frame=clock.frame,timestamp_s=clock.timestamp_s,speed_kmh=speed,
            held_s=held,reached_target=self.reached,rgb_green=driving.signal.state is Signal.GREEN,release=ready))
        if ready:self.released=True
        return ready
