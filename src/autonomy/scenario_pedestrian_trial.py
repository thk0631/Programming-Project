"""Explicit 5 km/h F01 trial plan and independent evaluation. No actuator access."""
from dataclasses import replace
import hashlib,json,math
from pathlib import Path

PROFILE='remote_pedestrian_stop_live5_v1'
SCHEMA='autonomy.scenario.pedestrian_endpoint.v1'
CONFIG='config/scenarios/remote_pedestrian_stop_live5_v1.json'
ROLE='f01_pedestrian'

def load(root):
    from .scenario_endpoint import load_prepared_endpoint,PROFILE as BASE
    from .scenario_turns import digest
    raw=(Path(root)/CONFIG).read_bytes();c=json.loads(raw)
    expected=dict(profile=PROFILE,default_enabled=False,actual_enabled=True,requested_speed_mps=4/3.6,speed_limit_mps=5/3.6,
        crossing_s_m=14.,lateral_start_m=4.,lateral_end_m=4.,turn_lateral_m=0.,walker_speed_mps=1.,trigger_progress_m=1.,
        minimum_pre_risk_progress_m=1.,minimum_actor_gap_m=2.,stop_hold_s=1.,window_s=60.,
        pedestrian_model='walker.pedestrian.0001',pedestrian_role=ROLE)
    if c!=expected:raise ValueError('F01_TRIAL_EXACT_CONFIG')
    base=load_prepared_endpoint(root,profile=BASE,live=True)
    origin=base.route.at(14.);h=base.start['yaw_rad']
    corners=[(origin.x_m+u*math.cos(h)-v*math.sin(h),origin.y_m+u*math.sin(h)+v*math.cos(h))
             for u in (-2.,2.) for v in (-1.5,1.5)]
    f=dict(profile='pedestrian_stop_hold_v1',zone=dict(identity='f01-road12-crossing',coordinates='project_world_xy_m',
        x_min=min(x for x,y in corners),x_max=max(x for x,y in corners),
        y_min=min(y for x,y in corners),y_max=max(y for x,y in corners)),
        front_m=2.439901828765869,half_width_m=1.,max_age_s=.1)
    f['sha256']=digest(f)
    config={**base.config,**c,'f01':f}
    sha=hashlib.sha256(raw+base.binding.config_sha256.encode()).hexdigest()
    return replace(base,binding=replace(base.binding,profile=PROFILE,config_sha256=sha),config=config)

def point(prepared,lateral):
    p=prepared.route.at(prepared.config['crossing_s_m']);h=prepared.config.get('crossing_heading_rad',prepared.start['yaw_rad'])
    from .pedestrian_resume import PROFILE as RESUME_PROFILE
    # Resume crossing advances in positive project lateral, i.e. CARLA
    # (-sin(h),-cos(h)). Keep the legacy return-within-road trial unchanged.
    heading=-h-math.pi/2 if prepared.binding.profile==RESUME_PROFILE else -h+math.pi/2
    return dict(x=p.x_m-lateral*math.sin(h),y=-(p.y_m+lateral*math.cos(h)),z=.5,h=heading)

def geometry(prepared):
    """Conservative budget, not a measured CARLA braking guarantee."""
    v=prepared.config['speed_limit_mps'];target=prepared.config['requested_speed_mps'];latency=.1+.2+.05
    # Existing target policy uses 2 m/s². Physical achievement is a live condition.
    budget=2.+v*latency+v*v/4.
    # At nominal crossing speed, entry into +/-1.5 m zone takes 2.5 seconds.
    ego=1.+v*2.5
    available=12.-prepared.config['f01']['front_m']-ego
    camera_angle=math.degrees(math.atan2(1.5,14.-ego-1.5))
    radar_angle=math.degrees(math.atan2(1.5,14.-ego-prepared.config['f01']['front_m']-.1))
    return dict(speed_kmh=v*3.6,requested_speed_kmh=target*3.6,latency_s=latency,deceleration_assumption_mps2=2.,
        target_model_trigger_after_s=1./target,target_model_risk_after_trigger_s=2.5,
        target_model_available_m=12.-prepared.config['f01']['front_m']-(1.+target*2.5),
        time_scope='Nominal simulation geometry only; not measured braking or worst-case wall latency',
        nominal_zone_entry_camera_angle_deg=camera_angle,nominal_zone_entry_radar_angle_deg=radar_angle,
        nominal_horizontal_fov_pass=camera_angle<45. and radar_angle<15.,
        optics_source='existing front_specs RGB90/Radar30; current mounts must be rebound',
        required_m=budget,nominal_available_m=available,model_margin_m=available-budget,
        geometric_budget_pass=available>budget,physical_braking='ACTUAL_NOT_VERIFIED',
        visibility_occlusion_and_person_radar='ACTUAL_NOT_VERIFIED')

class TrialEvaluation:
    """Confirmed sensor/GT readbacks only; cannot release hold or command Ego."""
    def __init__(self):
        self.rows=[];self.risk=None;self.progress0=None;self.sensor0=None;self.pre_motion=False
        self.slowed=False;self.loss=False;self.since=None;self.held=False;self.errors=[]
    def observe(self,row,packet,proof,target,command):
        clock=row['clock'];progress=row['progress_m'];sensor=row['sensor_speed_mps'];gt=row['gt_speed_mps']
        if self.progress0 is None:self.progress0=progress;self.sensor0=row['sensor_progress_m']
        if self.rows and (clock['frame']!=self.rows[-1]['clock']['frame']+1 or
                abs(clock['timestamp_s']-self.rows[-1]['clock']['timestamp_s']-.05)>1e-6):self.errors.append('NONCONTIGUOUS_READBACK')
        e=packet.evidence[1]
        fresh=(e.stamp.frame==clock['frame'] and abs(e.stamp.timestamp_s-clock['timestamp_s'])<1e-7)
        if self.risk is None:
            if proof['reason']=='pedestrian_capacity_stop_latched' and 'CAPACITY_STOP_BEFORE_RISK' not in self.errors:
                self.errors.append('CAPACITY_STOP_BEFORE_RISK')
            if (not proof['held'] and min(sensor,gt)>.2 and progress-self.progress0>=1.
                    and row['sensor_progress_m']-self.sensor0>=1. and command['throttle']>0.):self.pre_motion=True
            if e.status=='RISK' and fresh:
                self.risk=dict(clock=clock,sensor_speed_mps=sensor,gt_speed_mps=gt,pre_motion=self.pre_motion)
                if not self.pre_motion or min(sensor,gt)<=.2:self.errors.append('NO_MOVING_PRE_RISK_APPROACH')
                if (proof['reason']!='pedestrian_risk_latched' or target['speed_mps']!=0.
                        or proof['base_target']['speed_mps']<=0. or proof['base_target']['stop_required']):self.errors.append('NOT_F01_RISK_STOP')
        if self.risk:
            if not proof['held'] or target['speed_mps']!=0. or command['throttle']!=0.:self.errors.append('F01_RELEASE_OR_POSITIVE_COMMAND')
            self.slowed |= sensor<self.risk['sensor_speed_mps']-.1 and gt<self.risk['gt_speed_mps']-.1
            if fresh and clock['frame']>self.risk['clock']['frame'] and e.status=='UNKNOWN':self.loss=True
            stopped=max(sensor,gt)<=.2 and command['brake']==1.
            if not stopped:self.since=None
            elif self.since is None:self.since=clock['timestamp_s']
            self.held=bool(stopped and clock['timestamp_s']-self.since>=1.-1e-9)
        self.rows.append(dict(row,person_status=e.status,person_frame=e.stamp.frame,fresh=fresh,held=proof['held']))
    def summary(self):
        return dict(complete=bool(self.pre_motion and self.risk and self.slowed and self.loss and self.held and not self.errors),
            pre_risk_motion=self.pre_motion,new_risk=self.risk,physical_speed_decrease=self.slowed,
            observation_loss_after_risk=self.loss,one_second_stop=self.held,errors=list(self.errors),
            source='CONFIRMED_READBACKS_SENSOR_AND_INDEPENDENT_GT; NOT_PERCEPTION_INPUT')
