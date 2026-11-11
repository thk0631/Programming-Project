"""Explicit connected presentation route; geometry only, never run authority.

Uses the saved CARLA Map and the existing canonical sampler/body validator.
No Client, World, tick, Actor creation, new controller or online GT feedback.
Missing production contracts or lamp/stop observations remain blockers.
"""
import json
import hashlib
import math
from pathlib import Path
import xml.etree.ElementTree as ET

from .generated_route import SavedMapRouter, TOWN02_SHA256
from .generated_route_binding import SavedRouteBinder
from ..scenario_turns import digest
from ..m3_urban_ego import route_from, project_static
from ..types import Point

CONFIG = 'config/scenarios/integrated_demo_candidate_v1.json'


def build_candidate(root):
    root = Path(root)
    c = json.loads((root / CONFIG).read_bytes())
    if (c['schema'] != 'town02_integrated_demo_candidate_v1' or
            c['actual_enabled'] is not False or c['default_enabled'] is not False or
            c['target_kmh'] != 20. or c['caution_kmh'] != 25. or
            c['pedestrian_policy'] != 'pedestrian_one_shot_yield_v1'):
        raise ValueError('DEMO_CANDIDATE_ONLY_NO_ACTUAL_AUTHORITY')
    roadmap = root / c['map_file']
    router = SavedMapRouter(roadmap, expected_sha256=TOWN02_SHA256)
    key = lambda w: (w.road_id, w.lane_id, w.junction_id)
    edges = {(key(a), key(b)) for a, b in router.map.get_topology()}
    corridor = [tuple(row) for row in c['corridor']]
    if any((a, b) not in edges for a, b in zip(corridor, corridor[1:])):
        raise ValueError('DEMO_DISCONNECTED_MAP_TOPOLOGY')
    a, ap = router._endpoint(router.address(*c['start']))
    b, bp = router._endpoint(router.address(*c['goal']))
    document = router._sample(a, b, ap, bp, corridor)
    document['origin'] = 'EXPLICIT_CORRIDOR_CANONICAL_STAGE_ONLY'
    document['generation_sha256'] = digest(document)
    router.verify(document)
    route = route_from(document)
    turns = []
    segments = []
    for road, lane, junction in corridor:
        indices = [i for i, p in enumerate(document['route'])
                   if (p['road_id'], p['lane_id'], p['junction_id']) == (road, lane, junction)]
        rows = [document['route'][i] for i in indices]
        yaw = sum(math.remainder(b['yaw_rad'] - a['yaw_rad'], 2 * math.pi)
                  for a, b in zip(rows, rows[1:]))
        segment = dict(road=road, lane=lane, junction=junction,
                       begin_m=route.cumulative[indices[0]], end_m=route.cumulative[indices[-1]],
                       yaw_change_deg=math.degrees(yaw))
        segments.append(segment)
        if junction != -1:
            turns.append({**segment, 'direction': 'LEFT' if yaw > .2 else 'RIGHT' if yaw < -.2 else 'STRAIGHT'})
    if not {'LEFT', 'RIGHT'} <= {r['direction'] for r in turns}:
        raise ValueError('DEMO_BOTH_TURNS_REQUIRED')
    binder = SavedRouteBinder(root, roadmap)
    margins = []
    body_errors = []
    for i, row in enumerate(document['route']):
        try:
            margins.append(binder._body(document, route, row))
        except ValueError as exc:
            body_errors.append(dict(sample=i, reason=str(exc)))
    crossing_pose = router.address(*c['pedestrian_crossing'])
    crossing = project_static(route, Point(*(crossing_pose[k] for k in ('x_m', 'y_m', 'z_m'))))
    if crossing.distance > .15:
        raise ValueError('DEMO_CROSSING_NOT_ON_ROUTE')
    h = crossing_pose['yaw_rad']
    def pedestrian_position(lateral):
        return dict(x=crossing_pose['x_m'] - lateral * math.sin(h),
                    y=-(crossing_pose['y_m'] + lateral * math.cos(h)), z=.5)
    xml = ET.fromstring(roadmap.read_bytes())
    observed = binder.sources['registration']['observed']
    stop_raw = (root / c['signal_stop_evidence']).read_bytes()
    if hashlib.sha256(stop_raw).hexdigest() != c['signal_stop_evidence_sha256']:
        raise ValueError('DEMO_STOP_EVIDENCE_HASH')
    stop_document = json.loads(stop_raw)
    if stop_document['map'] != 'Carla/Maps/Town02':
        raise ValueError('DEMO_STOP_EVIDENCE_MAP')
    stop_records = stop_document['signal_boundaries']['stops']
    signals = []
    blockers = ['COMBINED_ONE_SHOT_TURN_SIGNAL_LEAD_CODEC_NOT_IMPLEMENTED',
                'P1E_WHOLE_ROUTE_STRAIGHT_ONLY_CONTRACT',
                'NPC_MULTI_SEGMENT_ACTION_AND_READBACK_NOT_VALIDATED',
                'CURRENT_WINDOWS_RESIDUES_AND_DDS_CLEANUP_NOT_VERIFIED']
    for segment in segments:
        if segment['junction'] != -1:
            continue
        road, lane = segment['road'], segment['lane']
        for signal in xml.findall(f"road[@id='{road}']/signals/signal"):
            if signal.get('dynamic') != 'yes':
                continue
            ident = signal.get('id')
            matches = [v for v in observed if v['xodr_id'] == ident]
            approach = signal.get('orientation') == ('+' if lane > 0 else '-')
            matching_stops = [v for v in matches if any((s['road'], s['lane']) == (road, lane)
                                                       for s in v['stop_waypoints'])]
            measured = [v for v in stop_records if v['opendrive_id']==ident]
            current_lane = [v for v in measured if (v['road'],v['lane'])==(road,lane)]
            projected_stops = []
            for stop in current_lane:
                canonical = router.address(road,lane,stop['s'])
                xyz = [canonical['x_m'],-canonical['y_m'],canonical['z_m']]
                if math.dist(xyz,stop['carla_xyz'])>.15:
                    raise ValueError('DEMO_STOP_MAP_MISMATCH:'+ident)
                xyz = stop['carla_xyz']
                projection = project_static(route,Point(xyz[0],-xyz[1],xyz[2]))
                if projection.distance>.15:raise ValueError('DEMO_STOP_ROUTE_MISMATCH:'+ident)
                projected_stops.append(dict(route_progress_m=projection.s,record=stop))
            status = ('HISTORICAL_STOP_LAMP_AVAILABLE_RUNTIME_REBIND_REQUIRED' if matching_stops else
                      'HISTORICAL_STOP_AVAILABLE_LAMP_UNBOUND' if current_lane else
                      'HISTORICAL_STOP_ON_OTHER_LANE_RUNTIME_REBIND_REQUIRED' if measured else 'UNBOUND')
            signals.append(dict(identity=ident, road=road, lane=lane,
                                orientation=signal.get('orientation'), map_approach_candidate=approach,
                                status=status, historical_records=matching_stops,
                                measured_stops=measured,route_stops=projected_stops,
                                note='Orientation is not proof of visibility or absence of interference.'))
            if approach and not matching_stops:
                blockers.append(('MISSING_LAMP_BINDING:' if current_lane else 'MISSING_STOP_AND_LAMP_BINDING:') + ident)
    blockers.append('CURRENT_WORLD_STOP_LAMP_REBIND_REQUIRED')
    if body_errors or not margins or min(margins) < 0:
        blockers.append('ROUTE_BODY_GEOMETRY_NOT_PROVEN')
    report = dict(status='BLOCKED', actual='NOT_RUN', map='Town02', map_sha256=TOWN02_SHA256,
                  route_sha256=document['generation_sha256'], length_m=route.length,
                  start_carla_xyz=[ap['canonical']['x_m'], -ap['canonical']['y_m'], ap['canonical']['z_m']],
                  goal_carla_xyz=[bp['canonical']['x_m'], -bp['canonical']['y_m'], bp['canonical']['z_m']],
                  corridor=c['corridor'], waypoint_edges_verified=len(corridor)-1,
                  sampled_next_connections=len(document['route'])-1,
                  body=dict(samples=len(margins), minimum_margin_m=min(margins) if margins else None,
                            errors=body_errors, scope='HISTORICAL_BBOX_REPOSITIONED_ON_REAL_SAVED_MAP'),
                  turns=turns, segments=segments, signals=signals,
                  pedestrian=dict(route_progress_m=crossing.s, center=pedestrian_position(0.),
                                  start=pedestrian_position(c['pedestrian_lateral_start_m']),
                                  end=pedestrian_position(c['pedestrian_lateral_end_m']),
                                  action_status='PLACEMENT_ONLY_NOT_SR_ACTION_BOUND'),
                  lead=dict(segment=next(s for s in segments if [s['road'], s['lane']]==c['lead_candidate_road_lane']),
                            status='STRAIGHT_PLACEMENT_CANDIDATE_NOT_MOVING_LEAD_INTEGRATION'),
                  target_kmh=20., caution_kmh=25., blockers=sorted(set(blockers)),
                  sources={**binder.catalog['sources'], 'live10_stops':dict(path=c['signal_stop_evidence'],
                            sha256=c['signal_stop_evidence_sha256'],scope='HISTORICAL_API_NOT_CURRENT_WORLD_NOT_PAINTED_LINE')})
    return document, report


def require_execution_ready(report):
    # This adapter intentionally provides geometry, not a new live entrypoint.
    raise ValueError('DEMO_ACTUAL_BLOCKED:' + ','.join(report.get('blockers', ['NO_EXECUTION_AUTHORITY'])))
