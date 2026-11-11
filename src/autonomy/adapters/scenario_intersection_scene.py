"""SR-only junction environment and independent geometry evaluation. No actuator."""
import math
import xml.etree.ElementTree as ET
from ..scenario_intersection import load

def configure_xosc(tree,root):
    c=load(root)
    # This connection is geometrically straight. Reuse the proven official
    # longitudinal SR controller (steer=0); route geometry is a safety veto.
    # Installed SR AssignRouteAction has len(times=None) and is not activated.
    from .scenario_crossing_scene import configure_xosc as base
    base(tree,root)
    for role in ('hero','lead'):
        pose=tree.find(f".//Init/Actions/Private[@entityRef='{role}']//WorldPosition")
        for key,field in (('x','carla_x_m'),('y','carla_y_m'),('h','carla_yaw_rad'),('z','carla_spawn_z_m')):
            pose.set(key,str(c['actors'][role][field]))
    private=tree.find(".//Init/Actions/Private[@entityRef='lead']")
    private.find('.//Controller/Properties/Property[@name="module"]').set('value',c['target_controller'])
    event=tree.find('.//Story/Act/ManeuverGroup/Maneuver/Event')
    event.find('Action').set('name','CrossingSpeed2mps')
    event.find('.//SpeedActionTarget/AbsoluteTargetSpeed').set('value',str(c['target_speed_mps']))
    tree.find('FileHeader').set('description','CARLA:M4Town02RealIntersection_STOP_ONLY')

def project(point,route):
    best=None;progress=0.
    for a,b in zip(route,route[1:]):
        dx=b['x']-a['x'];dy=b['y']-a['y'];length=math.hypot(dx,dy)
        if length<=0:raise ValueError('DEGENERATE_INTERSECTION_ROUTE')
        u=((point[0]-a['x'])*dx+(point[1]-a['y'])*dy)/length**2
        q=max(0.,min(1.,u));distance=math.hypot(point[0]-a['x']-q*dx,point[1]-a['y']-q*dy)
        candidate=dict(distance_m=distance,s_m=progress+q*length,heading_rad=math.atan2(dy,dx),segment=a,
                       margin_m=min(a['lane_width_m'],b['lane_width_m'])/2-distance)
        if best is None or distance<best['distance_m']:best=candidate
        progress+=length
    return best

def body(actor,state,route):
    t=state.get_transform();vertices=actor.bounding_box.get_world_vertices(t)
    xy=sorted(set((float(v.x),float(v.y)) for v in vertices))
    p=project((t.location.x,t.location.y),route)
    corners=[project(v,route) for v in xy]
    heading=math.atan2(math.sin(math.radians(t.rotation.yaw)-p['heading_rad']),math.cos(math.radians(t.rotation.yaw)-p['heading_rad']))
    # Centre and every physical bbox corner, not just project_to_road=True.
    return dict(vertices_xy=xy,center_xyz=[t.location.x,t.location.y,t.location.z],yaw_deg=t.rotation.yaw,
        s_m=p['s_m'],rear_s_m=min(v['s_m'] for v in corners),front_s_m=max(v['s_m'] for v in corners),
        margin_m=min(v['margin_m'] for v in corners),heading_error_rad=heading,
        route_lane=[p['segment']['road_id'],p['segment']['lane_id']],junction_id=p['segment']['junction_id'],
        valid=all(math.isfinite(v) for xyv in xy for v in xyv) and all(v['margin_m']>=0 for v in corners) and abs(heading)<.15)

def footprint_gap(a,b):
    def polygon(v):
        cx=sum(x for x,y in v)/len(v);cy=sum(y for x,y in v)/len(v)
        return sorted(v,key=lambda p:math.atan2(p[1]-cy,p[0]-cx))
    a,b=polygon(a),polygon(b)
    separated=False
    for poly in (a,b):
        for p,q in zip(poly,poly[1:]+poly[:1]):
            nx,ny=-(q[1]-p[1]),q[0]-p[0]
            pa=[x*nx+y*ny for x,y in a];pb=[x*nx+y*ny for x,y in b]
            separated|=max(pa)<min(pb) or max(pb)<min(pa)
    if not separated:return 0.
    def edge(p,x,y):
        dx,dy=y[0]-x[0],y[1]-x[1];d=dx*dx+dy*dy
        t=max(0.,min(1.,((p[0]-x[0])*dx+(p[1]-x[1])*dy)/d)) if d else 0
        return math.hypot(p[0]-x[0]-t*dx,p[1]-x[1]-t*dy)
    return min(edge(p,x,y) for points,poly in ((a,b),(b,a)) for p in points for x,y in zip(poly,poly[1:]+poly[:1]))

def signal(world,c):
    actor=world.get_traffic_light_from_opendrive_id(c['npc_signal_opendrive_id'])
    if actor is None:raise RuntimeError('INTERSECTION_SIGNAL_NOT_VERIFIED')
    state=str(actor.get_state()).split('.')[-1]
    return dict(actor_id=actor.id,opendrive_id=c['npc_signal_opendrive_id'],state=state,
        elapsed_s=actor.get_elapsed_time(),green_s=actor.get_green_time())

def can_release(world,c):
    s=signal(world,c)
    s['ready']=s['state']=='Green' and s['green_s']-s['elapsed_s']>=c['green_remaining_required_s']
    return s

def record(clock,world,ego,target,ego_state,target_state,c):
    eb=body(ego,ego_state,c['ego_route']);nb=body(target,target_state,c['npc_route'])
    ev,tv=ego_state.get_velocity(),target_state.get_velocity()
    entry=project((c['entry']['x'],c['entry']['y']),c['npc_route'])['s_m']
    exit=project((c['exit']['x'],c['exit']['y']),c['npc_route'])['s_m']
    conflict=(40.7<=nb['center_xyz'][0]<=48.7 and 187.5<=nb['center_xyz'][1]<=193.6)
    return dict(frame=clock.frame,timestamp_s=clock.timestamp_s,world_id=world.id,ego_id=ego.id,actor_id=target.id,
        ego=eb,npc=nb,target_xyz_m=nb['center_xyz'],target_yaw_deg=nb['yaw_deg'],
        target_speed_mps=math.sqrt(tv.x**2+tv.y**2+tv.z**2),ego_speed_mps=math.sqrt(ev.x**2+ev.y**2+ev.z**2),
        footprint_gap_m=footprint_gap(eb['vertices_xy'],nb['vertices_xy']),target_inside_road=nb['valid'],
        conflict_zone_occupied=conflict,
        entry_s_m=entry,exit_s_m=exit,stage='EXIT' if nb['rear_s_m']>exit+c['exit_rear_margin_m'] else 'JUNCTION' if nb['front_s_m']>=entry else 'APPROACH',
        signal=signal(world,c),role='INDEPENDENT_GT_TOPOLOGY_SAFETY_EVALUATION_ONLY')

def safety_errors(r,c):
    reasons=[]
    if not all(math.isfinite(v) for v in (r['footprint_gap_m'],r['target_speed_mps'],r['ego_speed_mps'],r['timestamp_s'])):
        reasons.append('INTERSECTION_NONFINITE_SAFETY')
    if not r['ego']['valid'] or not r['npc']['valid']:reasons.append('INTERSECTION_BODY_CORRIDOR')
    if r['footprint_gap_m']<c['minimum_footprint_gap_m']:reasons.append('INTERSECTION_FOOTPRINT_MINIMUM_GAP')
    if r['target_speed_mps']>c['maximum_speed_mps'] or r['ego_speed_mps']>.2:reasons.append('INTERSECTION_SPEED_BOUND')
    start=c['actors']['hero'];x,y,_=r['ego']['center_xyz']
    if math.hypot(x-start['carla_x_m'],y-start['carla_y_m'])>.2:reasons.append('INTERSECTION_EGO_MOVED')
    # Before crossing the stop/junction line, require green. Once legally inside,
    # clearing the intersection is allowed even when the cycle changes.
    if r['stage']=='APPROACH' and r['target_speed_mps']>.2 and r['signal']['state']!='Green':
        reasons.append('INTERSECTION_SIGNAL_CHANGED_BEFORE_ENTRY')
    return reasons

def summary(rows,c,*,safety_check=safety_errors,freeze_at_exit=False):
    rows=sorted({r['frame']:r for r in rows}.values(),key=lambda r:r['frame'])
    first=next((r for r in rows if math.dist(rows[0]['target_xyz_m'][:2],r['target_xyz_m'][:2])>=.1),None) if rows else None
    entry=next((r for r in rows if r['stage']=='JUNCTION'),None)
    exit=next((r for r in rows if r['stage']=='EXIT'),None)
    distances=[math.dist(a['target_xyz_m'][:2],b['target_xyz_m'][:2]) for a,b in zip(rows,rows[1:])]
    continuous=all(b['frame']>a['frame'] and d<=c['maximum_speed_mps']*(b['timestamp_s']-a['timestamp_s'])+.03 for a,b,d in zip(rows,rows[1:],distances))
    entered_green=entry is not None and entry['signal']['state']=='Green'
    zone=next((r for r in rows if r['conflict_zone_occupied']),None)
    traversed=bool(entry and zone and exit and entry['frame']<=zone['frame']<exit['frame'] and rows[0]['stage']=='APPROACH'
                   and exit['npc']['route_lane']==[5,-1])
    elapsed=(exit if freeze_at_exit and exit else rows[-1])['timestamp_s']-first['timestamp_s'] if first else 0.
    ok=traversed and entered_green and continuous and elapsed<=40 and all(not safety_check(r,c) for r in rows)
    return dict(status='PASS' if ok else 'NOT_PASSED',samples=rows,displacement_m=math.dist(rows[0]['target_xyz_m'][:2],rows[-1]['target_xyz_m'][:2]) if rows else 0.,
        distance_travelled_m=sum(distances),max_target_speed_mps=max((r['target_speed_mps'] for r in rows),default=0.),
        first_motion_frame=first['frame'] if first else None,first_motion_timestamp_s=first['timestamp_s'] if first else None,
        junction_entry_frame=entry['frame'] if entry else None,junction_exit_frame=exit['frame'] if exit else None,
        conflict_zone_frame=zone['frame'] if zone else None,
        legal_green_entry=entered_green,continuous_path=continuous,complete_traversal=traversed,motion_elapsed_s=elapsed,
        role='INDEPENDENT_GT_EVALUATION_NOT_SENSOR_IDENTITY')

def verify_topology(world,api,c):
    m=world.get_map();records=[]
    endpoint_adjustments=[]
    def waypoint(p):
        w=m.get_waypoint_xodr(p['road_id'],p['lane_id'],p['s'])
        # CARLA next() can return a representable road-end s for which its own
        # XODR lookup returns None. Move 0.1 mm inward; retain pose/ID checks.
        if w is None and p['s']>=.0001:
            w=m.get_waypoint_xodr(p['road_id'],p['lane_id'],p['s']-.0001)
            if w is not None:endpoint_adjustments.append(dict(road_id=p['road_id'],lane_id=p['lane_id'],original_s=p['s'],lookup_s=p['s']-.0001))
        return w
    for key in ('ego_route','npc_route'):
        for p in c[key]:
            wp=waypoint(p)
            if wp is None or wp.lane_type!=api.LaneType.Driving:raise RuntimeError('INTERSECTION_NON_DRIVING_TOPOLOGY')
            t=wp.transform
            if math.hypot(t.location.x-p['x'],t.location.y-p['y'])>.02 or wp.junction_id!=p['junction_id']:
                raise RuntimeError('INTERSECTION_ACTUAL_MAP_MISMATCH')
        for a,b in zip(c[key],c[key][1:]):
            wp=waypoint(a)
            if not any(w.road_id==b['road_id'] and w.lane_id==b['lane_id'] and w.transform.location.distance(api.Location(x=b['x'],y=b['y'],z=b['z']))<.05 for w in wp.next(.5)):
                raise RuntimeError('INTERSECTION_ROUTE_NOT_CONNECTED')
        records.append(dict(route=key,samples=len(c[key]),connected=True))
    return dict(status='PASS',world_id=world.id,map=m.name,junction_id=c['junction_id'],routes=records,
                endpoint_adjustments=endpoint_adjustments,signal=signal(world,c),signal_changes=0)
