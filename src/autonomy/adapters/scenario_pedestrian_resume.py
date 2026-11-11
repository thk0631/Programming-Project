"""Single-Ego SR scene adaptation; existing sole actuation path is inherited."""
import math
from .scenario_pedestrian_trial import configure_xosc as npc_xosc,verify_map as old_verify
from ..scenario_pedestrian_trial import point
from ..pedestrian_resume import PROFILE


def configure_xosc(tree,prepared,*,observation=False):
    if not observation or prepared.binding.profile!=PROFILE:raise ValueError('F01_RESUME_DEBUG_SELECTION')
    for parent in tree.iter():
        for child in list(parent):
            if ((child.tag=='ScenarioObject' and child.get('name')=='lead') or
                    (child.tag=='Private' and child.get('entityRef')=='lead') or
                    (child.tag=='ManeuverGroup' and child.find(".//EntityRef[@entityRef='lead']") is not None)):
                parent.remove(child)
    hero=tree.find(".//Private[@entityRef='hero']//WorldPosition")
    p=prepared.start
    for k,v in dict(x=p['x_m'],y=-p['y_m'],z=.5,h=-p['yaw_rad']).items():hero.set(k,str(v))
    npc_xosc(tree,prepared,observation=True)
    vehicles=tree.findall('.//Entities/ScenarioObject/Vehicle')
    if len(vehicles)!=1 or len(tree.findall('.//Entities/ScenarioObject/Pedestrian'))!=1:raise ValueError('F01_RESUME_SCENE_PARTICIPANTS')


def verify_map(world,api,prepared):
    from ..scenario_endpoint import verify_map as ego_map
    from ..scenario_pedestrian_resume import geometry
    proof=ego_map(world,api,prepared);rows=[]
    # Stored lane widths imply [-2,6] driving / .3m shoulders / 4m sidewalks
    # relative to Ego lane centre. Rebind actual map before any traffic spawn.
    for lateral in (prepared.config['lateral_start_m'],-1.,1.,3.,5.,prepared.config['lateral_end_m'],prepared.config['lateral_end_m']+1.):
        p=point(prepared,lateral)
        wp=world.get_map().get_waypoint(api.Location(x=p['x'],y=p['y'],z=0.),project_to_road=False,lane_type=api.LaneType.Any)
        expected=(-3 if lateral< -2.3 else 3 if lateral>6.3 else -1 if lateral<2 else 1)
        if wp is None or wp.road_id!=prepared.config['road_id'] or wp.lane_id!=expected or wp.is_junction:raise ValueError('F01_RESUME_MAP_CROSSING')
        rows.append(dict(lateral_m=lateral,road=wp.road_id,lane=wp.lane_id))
    actors=world.get_actors()
    occupied=[a.id for kind in ('vehicle.*','walker.*') for a in actors.filter(kind)]
    if occupied:raise ValueError('F01_RESUME_EXTERNAL_TRAFFIC_OCCUPIED:'+str(occupied))
    signals=verify_signal_boundaries(world,prepared)
    return dict(proof,crossing=rows,budget=geometry(prepared),external_traffic_ids=occupied,signal_boundaries=signals)


def verify_signal_boundaries(world,prepared):
    """Read current CARLA stop waypoints before actors. No state setter or tick.

    The reverse-lane stop was measured in the failed static survey before its
    cameras crashed. Rebind it here; absence cannot follow from orientation alone.
    Painted stop-line pixels and trigger-volume behaviour remain unmeasured.
    """
    rows=[];reverse=[];lights=list(world.get_actors().filter('traffic.traffic_light*'))
    if not lights:raise ValueError('F01_ROAD19_SIGNAL_INVENTORY_MISSING')
    for light in lights:
        stops=list(light.get_stop_waypoints())
        if not stops:raise ValueError('F01_ROAD19_SIGNAL_STOP_MISSING')
        for wp in stops:
            t=wp.transform;p=t.location
            if not all(math.isfinite(v) for v in (p.x,p.y,p.z,wp.s)):raise ValueError('F01_ROAD19_SIGNAL_NONFINITE')
            row=dict(actor_id=light.id,opendrive_id=str(light.get_opendrive_id()),road=wp.road_id,lane=wp.lane_id,s=wp.s,
                     carla_xyz=[p.x,p.y,p.z],yaw_deg=t.rotation.yaw)
            rows.append(row)
            # Include the start rear and destination nose plus 2m buffer.
            if wp.road_id==19 and wp.lane_id==-1 and 0.<=wp.s<=87.5:
                raise ValueError('F01_ROAD19_SIGNAL_INTERSECTS_ROUTE:'+str(row))
            if wp.road_id==19 and wp.lane_id==1:reverse.append(row)
    if len(reverse)!=1 or reverse[0]['opendrive_id']!='476' or abs(reverse[0]['s']-11.468084172083811)>.5:
        raise ValueError('F01_ROAD19_REVERSE_STOP_BINDING')
    return dict(status='CURRENT_CARLA_STOP_WAYPOINTS_CLEAR_OF_SELECTED_LANE',stops=rows,
        reverse_stop=reverse[0],painted_line='NOT_MEASURED',visibility='NOT_INFERRED',signal_setters=0)


class ResumeEvaluation:
    """Independent readback evaluation, never grants a release."""
    def __init__(self):
        self.rows=[];self.risk=None;self.since=None;self.held=False;self.restarted=False
        self.pre_motion=False;self.slowed=False;self.departed=False;self.destination=False;self.errors=[]

    def observe(self,row,packet,proof,target,command):
        speed=max(row['sensor_speed_mps'],row['gt_speed_mps']);now=row['clock']['timestamp_s']
        if self.risk is None:
            self.pre_motion |= row['progress_m']>=1. and min(row['sensor_speed_mps'],row['gt_speed_mps'])> .2
            if packet.evidence[1].status=='RISK':
                self.risk=dict(clock=row['clock'],sensor_speed_mps=row['sensor_speed_mps'],gt_speed_mps=row['gt_speed_mps'],pre_motion=self.pre_motion)
                if target['speed_mps']!=0 or command['throttle']!=0:self.errors.append('RISK_WITHOUT_STOP_TARGET')
        if self.risk:
            self.slowed |= speed<min(self.risk['sensor_speed_mps'],self.risk['gt_speed_mps'])-.1
            if proof['held'] and speed<=.2 and command['brake']==1.:
                if self.since is None:self.since=now
                self.held |= now-self.since>=1.-1e-7
            elif not self.held:self.since=None
            if proof['released'] and speed>.2 and command['throttle']>0:
                if not self.held:self.errors.append('RESTART_BEFORE_PHYSICAL_HOLD')
                self.restarted=True
        self.rows.append(dict(row,policy=proof,command=command))

    def summary(self):
        complete=bool(self.risk and self.pre_motion and self.slowed and self.held and self.restarted and self.departed and self.destination and not self.errors)
        return dict(status='F01_RESUME_FUNCTIONAL_OBSERVED' if complete else 'F01_RESUME_NOT_VERIFIED',complete=complete,
            pre_risk_motion=self.pre_motion,new_risk=self.risk,physical_speed_decrease=self.slowed,one_second_stop=self.held,
            physical_restart=self.restarted,walker_far_side=self.departed,destination_hold=self.destination,errors=self.errors,
            formal_pass=False,source='CONFIRMED_SENSOR_CONTROL_READBACK_PLUS_INDEPENDENT_GT')


def follow_spectator(boundary,clock):
    """One bounded setter at 5Hz from SR-owned completed cycle; no tick/wait."""
    if boundary.last_view is not None and clock.timestamp_s-boundary.last_view<.2-1e-7:return
    boundary.last_view=clock.timestamp_s
    try:
        snapshot=boundary.world.get_snapshot();actor=snapshot.find(boundary.ego_id)
        if actor is None:raise ValueError('SPECTATOR_EGO_SNAPSHOT_MISSING')
        t=actor.get_transform();h=math.radians(t.rotation.yaw);api=boundary.api
        location=api.Location(x=t.location.x-9.*math.cos(h),y=t.location.y-9.*math.sin(h),z=t.location.z+7.)
        boundary.world.get_spectator().set_transform(api.Transform(location,api.Rotation(pitch=-20.,yaw=t.rotation.yaw)))
    except Exception as exc:
        boundary.debug_observe.diagnostic('SPECTATOR_UPDATE',clock,dict(state='DISPLAY_UNAVAILABLE',error=str(exc)))
