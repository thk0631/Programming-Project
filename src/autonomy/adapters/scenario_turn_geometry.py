"""P1D whole-body map supervision, reusing M3 route-strip margin.

GT is recorded only at the SR safety boundary; never supplied to the core.
"""
import math
from .m3_urban_ego import corner_margin


def body_geometry(plan, actor, state, road_map, api, *, context=None, record=None):
    transform=state.get_transform()
    vertices=actor.bounding_box.get_world_vertices(transform)
    approved={tuple(x) for x in plan.document['approved_corridor']}
    junctions={x[2] for x in approved if x[2]!=-1}
    lanes=[];observed=[]
    def report(status,code=None,index=None,margin=None):
        if record is not None:
            record(dict(event='BODY_GEOMETRY',status=status,code=code,first_failed_vertex=index,
                **(context or {}),expected_corridor=sorted(approved),vertices=observed,
                center_carla=[transform.location.x,transform.location.y,transform.location.z],
                yaw_deg=transform.rotation.yaw,lane_margin_m=margin,
                role_of_evidence='GT_SAFETY_ONLY_NOT_CORE_INPUT'))
    def reject(code,index):
        report('FAIL',code,index)
        raise ValueError(code)
    if len(vertices)!=8:reject('EXPECTED_EIGHT_BODY_CORNERS',None)
    for i,v in enumerate(vertices):
        xyz=[v.x,v.y,v.z]
        if not all(math.isfinite(x) for x in xyz):reject('INVALID_BODY_CORNER',i)
        w=road_map.get_waypoint(v,project_to_road=True,lane_type=api.LaneType.Driving)
        if w is None:
            observed.append(dict(index=i,xyz_carla=xyz,waypoint=None))
            reject('TURN_BODY_LANE_UNKNOWN',i)
        key=(w.road_id,w.lane_id,w.junction_id)
        if record is not None:
            observed.append(dict(index=i,xyz_carla=xyz,waypoint=dict(
                road_id=w.road_id,lane_id=w.lane_id,junction_id=w.junction_id,
                s=w.s,lane_type=str(w.lane_type),is_junction=w.is_junction,
                lane_width_m=w.lane_width)))
        # Existing M3 treatment of overlapping junction connectors. The body
        # must still fit OUR route strip; other connectors' widths are unused.
        if key not in approved and not (w.is_junction and w.junction_id in junctions):
            reject('TURN_BODY_LANE_NOT_APPROVED',i)
        lanes.append(list(key))
    margin=corner_margin(plan.document,plan.route,[[v.x,-v.y,v.z] for v in vertices])
    report('PASS' if margin>=0 else 'FAIL','BODY_OUTSIDE_ROUTE_STRIP' if margin<0 else None,margin=margin)
    return margin,lanes


def expected_signal(plan, ego, truth):
    if plan.signal_plan is None:return False
    light=ego.get_traffic_light()
    if light is None:return False
    identity=str(light.get_opendrive_id())
    front=plan.signal_plan.front(truth).s
    return any(g.identity==identity and g.activate_s<=front<=g.stop_s+.5 for g in plan.signal_plan.geometry)
