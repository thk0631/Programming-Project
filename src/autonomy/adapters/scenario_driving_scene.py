"""ScenarioRunner environment/NPC ownership and independent R85 evaluation."""
from dataclasses import asdict
import math
from ..scenario_driving import load
from .scenario_intersection_scene import body,footprint_gap,project
from .scenario_termination import FollowTermination


def configure_xosc(tree,root):
    from .scenario_crossing_scene import configure_xosc as base
    base(tree,root);c=load(root)
    for role in ('hero','lead'):
        p=tree.find(f".//Init/Actions/Private[@entityRef='{role}']//WorldPosition")
        for key,field in (('x','carla_x_m'),('y','carla_y_m'),('h','carla_yaw_rad'),('z','carla_spawn_z_m')):
            p.set(key,str(c['actors'][role][field]))
    private=tree.find(".//Init/Actions/Private[@entityRef='lead']")
    private.find('.//Controller/Properties/Property[@name="module"]').set('value',c['target_controller'])
    tree.find('.//Story/Act/ManeuverGroup/Maneuver/Event//SpeedActionTarget/AbsoluteTargetSpeed').set('value',str(c['target_speed_mps']))
    from .scenario_restart_scene import add_park_action
    add_park_action(tree)  # Only after the rear fully leaves; no yielding NPC.
    tree.find('FileHeader').set('description','CARLA:R85_J76_SENSOR_REMOTE_DRIVING')


def record(clock,world,ego,target,ego_state,target_state,c):
    eb=body(ego,ego_state,c['ego_route']);nb=body(target,target_state,c['npc_route'])
    ev=ego_state.get_velocity();nv=target_state.get_velocity()
    lamp=world.get_traffic_light_from_opendrive_id(c['ego_signal_opendrive_id'])
    if lamp is None:raise RuntimeError('DRIVING_SIGNAL_ASSOCIATION_LOST')
    entry=min(p['progress_m'] for p in c['npc_route'] if p['junction_id']==c['junction_id'])
    end=max(p['progress_m'] for p in c['npc_route'] if p['junction_id']==c['junction_id'])
    return dict(frame=clock.frame,timestamp_s=clock.timestamp_s,ego=eb,npc=nb,
        ego_speed_mps=math.sqrt(ev.x**2+ev.y**2+ev.z**2),target_speed_mps=math.sqrt(nv.x**2+nv.y**2+nv.z**2),
        footprint_gap_m=footprint_gap(eb['vertices_xy'],nb['vertices_xy']),
        stage='EXIT' if nb['rear_s_m']>end+1. else 'JUNCTION' if nb['front_s_m']>=entry else 'APPROACH',
        ego_signal=str(lamp.get_state()).split('.')[-1],
        ego_stop_remaining_m=c['signal_stop']['progress_m']-eb['front_s_m'],
        role='GROUND_TRUTH_INDEPENDENT_EVALUATION_AND_VETO_ONLY')


def safety_errors(row,c):
    errors=[]
    if not row['ego']['valid'] or not row['npc']['valid']:errors.append('DRIVING_BODY_CORRIDOR')
    if row['footprint_gap_m']<c['minimum_footprint_gap_m']:errors.append('DRIVING_MINIMUM_GAP')
    if row['ego_speed_mps']>c['ego_speed_limit_mps'] or row['target_speed_mps']>c['maximum_speed_mps']:
        errors.append('DRIVING_SPEED_BOUND')
    if any(not math.isfinite(row[k]) for k in ('ego_speed_mps','target_speed_mps','footprint_gap_m','ego_stop_remaining_m')):
        errors.append('DRIVING_NONFINITE')
    return errors


def summary(rows,c):
    rows=sorted({r['frame']:r for r in rows}.values(),key=lambda r:r['frame'])
    entry=next((r for r in rows if r['stage']=='JUNCTION'),None)
    exit=next((r for r in rows if r['stage']=='EXIT'),None)
    return dict(status='PASS' if entry and exit and not any(safety_errors(r,c) for r in rows) else 'NOT_PASSED',
        complete_traversal=bool(entry and exit),junction_entry_frame=entry['frame'] if entry else None,
        junction_exit_frame=exit['frame'] if exit else None,
        min_gap_m=min((r['footprint_gap_m'] for r in rows),default=None))


def verify_geometry(world,api,c):
    m=world.get_map();records=[]
    for key in ('ego_route','npc_route'):
        for p in c[key]:
            w=m.get_waypoint_xodr(p['road_id'],p['lane_id'],p['s'])
            if (w is None or w.lane_type!=api.LaneType.Driving or w.junction_id!=p['junction_id'] or
                math.hypot(w.transform.location.x-p['x'],w.transform.location.y-p['y'])>.02):
                raise RuntimeError('DRIVING_MAP_SAMPLE_CHANGED')
        for a,b in zip(c[key],c[key][1:]):
            w=m.get_waypoint_xodr(a['road_id'],a['lane_id'],a['s'])
            # CARLA next() advances OpenDRIVE reference s; lane-centre arc
            # length differs from reference-line length on a curved connector.
            distance=abs(b['s']-a['s']) if (a['road_id'],a['lane_id'])==(b['road_id'],b['lane_id']) else b['progress_m']-a['progress_m']
            if distance<=0 or not any(v.road_id==b['road_id'] and v.lane_id==b['lane_id'] and
                math.hypot(v.transform.location.x-b['x'],v.transform.location.y-b['y'])<.05 for v in w.next(distance)):
                raise RuntimeError('DRIVING_ROUTE_DISCONNECTED')
        records.append(dict(route=key,samples=len(c[key]),connected=True))
    result=dict(status='PASS',world_id=world.id,map=m.name,junction_id=c['junction_id'],routes=records)
    light=world.get_traffic_light_from_opendrive_id(c['ego_signal_opendrive_id'])
    if light is None:raise RuntimeError('DRIVING_LAMP_MISSING')
    stops=[w for w in light.get_stop_waypoints() if [w.road_id,w.lane_id]==c['ego_signal_lane']]
    if len(stops)!=1:raise RuntimeError('DRIVING_SIGNAL_LANE_AMBIGUOUS')
    p=stops[0].transform.location;s=c['signal_stop']
    if math.hypot(p.x-s['x'],p.y-s['y'])>.1:raise RuntimeError('DRIVING_STOP_REFERENCE_CHANGED')
    result['stop_line']=dict(road=stops[0].road_id,lane=stops[0].lane_id,s=stops[0].s,x=p.x,y=p.y)
    return result


class DrivingTermination(FollowTermination):
    window_s=80.
    def __init__(self,stop,record,phase,boundary,release):
        super().__init__(stop,record);self.phase=phase;self.boundary=boundary;self.release=release
        self.proposals={};self.measurements={};self.result_evidence=None
    def proposed(self,detail):
        if self.phase.epoch in self.proposals:raise RuntimeError('DUPLICATE_DRIVING_PROPOSAL')
        self.proposals[self.phase.epoch]=detail
        b=self.boundary()
        self.measurements[self.phase.epoch]=dict(observation=asdict(b.driving_observation),application=b.last_application)
    def decision(self,clock,*,normal_stop=False):
        b=self.boundary();epochs={e['epoch'] for e in self.phase.events if e['event']=='CYCLE_COMPLETE'}
        confirmed=[v for k,v in self.proposals.items() if k in epochs]
        motion=summary(b.crossing_rows,b.crossing_config)
        risks=[d for d in confirmed if 'SENSOR_COLLISION_WINDOW' in d['intersection_driving']['reasons']]
        resume=[d for d in confirmed if d['intersection_driving']['state']=='RESUME']
        after=[d for d in confirmed if d['intersection_driving']['state']=='POST_INTERSECTION']
        final=[r for r in b.crossing_rows if r['ego']['rear_s_m']>b.crossing_config['junction_exit_m']]
        post_hold=(final[-1]['timestamp_s']-final[0]['timestamp_s']) if final else 0.
        release=self.release();steady=bool(release and release.released)
        rows=sorted({r['frame']:r for r in b.crossing_rows}.values(),key=lambda r:r['frame'])
        released=next((r for r in (release.rows if release else []) if r['release']),None)
        gt_cruise=[r for r in rows if released and released['timestamp_s']-2.-1e-7<=r['timestamp_s']<=released['timestamp_s']]
        steady_gt=bool(len(gt_cruise)>=40 and gt_cruise[-1]['timestamp_s']-gt_cruise[0]['timestamp_s']>=2.-1e-7 and
            max(r['ego_speed_mps']*3.6 for r in gt_cruise)>=20. and
            all(18.<=r['ego_speed_mps']*3.6<=22.5 for r in gt_cruise))
        risk_epochs=[k for k in epochs if k in self.proposals and 'SENSOR_COLLISION_WINDOW' in self.proposals[k]['intersection_driving']['reasons']]
        risk_measurements=[self.measurements[k] for k in sorted(risk_epochs)]
        first=risk_measurements[0]['observation'] if risk_measurements else None
        risk_time=first['crossing']['stamp']['timestamp_s'] if first else None
        braking=[r for r in rows if risk_time is not None and risk_time<=r['timestamp_s']<=risk_time+2.]
        reduced=bool(braking and braking[0]['ego_speed_mps']-min(r['ego_speed_mps'] for r in braking)>=.5)
        brake_requested=any(v['application']['command']['brake']>0 for v in risk_measurements)
        signal_green=bool(first and first['signal']['state']=='green')
        risks_after_cruise=bool(first and released and risk_time>=released['timestamp_s'])
        npc_junction=[r for r in rows if r['stage']=='JUNCTION']
        no_npc_yield=bool(npc_junction and min(r['target_speed_mps'] for r in npc_junction)>=.8*b.crossing_config['target_speed_mps'])
        ego_entry=next((r for r in rows if r['ego']['front_s_m']>=b.crossing_config['junction_entry_m']),None)
        npc_first=bool(ego_entry and motion['junction_exit_frame'] is not None and motion['junction_exit_frame']<ego_entry['frame'])
        started_stopped=bool(rows and rows[0]['ego_speed_mps']<=.2)
        passed=bool(started_stopped and steady and steady_gt and risks_after_cruise and signal_green and reduced and brake_requested and
            no_npc_yield and npc_first and resume and after and motion['status']=='PASS' and post_hold>=2 and
            final[-1]['ego_speed_mps']*3.6>=18. and not b.abort_reason and not self.phase.guard.fault.is_set())
        self.result_evidence=dict(status='PASS' if passed else 'NOT_PASSED',normal_cycles=len(confirmed),
            steady_before_npc_release=steady,risk_count=len(risks),resume_count=len(resume),
            post_junction_count=len(after),post_junction_s=post_hold,npc_motion=motion,
            initial_stopped=started_stopped,gt_cruise=steady_gt,risk_after_cruise=risks_after_cruise,
            actual_rgb_green_at_risk=signal_green,remote_risk_brake=brake_requested,gt_deceleration=reduced,
            npc_no_yield=no_npc_yield,npc_before_ego=npc_first,first_risk_timestamp_s=risk_time)
        if passed:return 'CONFLICT_STOP_COMPLETE'
        moving=next((r for r in rows if r['target_speed_mps']>.2),None)
        if moving and clock.timestamp_s-moving['timestamp_s']>=b.crossing_config['max_motion_s'] and not motion['complete_traversal']:
            return 'DRIVING_NPC_MOTION_LIMIT'
        if len(epochs)>=1600:return 'DRIVING_REQUEST_LIMIT'
        if self.start and clock.timestamp_s-self.start.timestamp_s>=self.window_s:return 'DRIVING_WINDOW_EXPIRED'
        return None
    def complete(self,*,brake_confirmed,error=None):
        if self.result is not None:return self.result
        if self.request is None:raise RuntimeError('NO_TERMINATION_REQUEST')
        ok=(self.request['reason']=='CONFLICT_STOP_COMPLETE' and brake_confirmed and error is None and
            (self.result_evidence or {}).get('status')=='PASS' and not self.phase.guard.fault.is_set())
        self.result={**self.request,'status':'DRIVING_COMPLETE' if ok else 'NOT_PASSED',
            'brake_confirmed':brake_confirmed,'error':error,'driving':self.result_evidence}
        try:self.record(dict(event='DRIVING_TERMINATED',**self.result))
        finally:self.stop_scenario()
        return self.result
