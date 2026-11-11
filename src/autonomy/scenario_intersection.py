"""Explicit opt-in static junction design. No actor observation or simulator API."""
import copy
import hashlib
import json
from pathlib import Path
PROFILE='intersection_crossing_stop_v1'
SCOPE='INTERSECTION_CROSSING_STOP'
CONFIG='config/scenarios/m4_intersection_crossing.json'
CONFLICT_CONFIG='config/scenarios/m4_intersection_conflict.json'
ROUTE='config/scenarios/m4_intersection_ego_route.json'

def load(root):
    c=json.loads((Path(root)/CONFIG).read_bytes())
    if (c['profile']!=PROFILE or c['map']!='Town02' or c['junction_id']!=188
            or c['max_requests']!=600 or c['max_motion_s']!=40.
            or c['maximum_speed_mps']!=10/3.6 or c['target_speed_mps']!=2.
            or c['ego_speed_limit_mps']!=.2 or c['minimum_footprint_gap_m']!=2.
            or c['route_file']!=ROUTE or c['signal_policy']!='READ_ONLY_GREEN_ENTRY_NO_SIGNAL_MUTATION'):
        raise ValueError('INTERSECTION_SCENE_CONTRACT')
    if hashlib.sha256((Path(root)/ROUTE).read_bytes()).hexdigest()!=c['route_sha256']:
        raise ValueError('INTERSECTION_ROUTE_HASH')
    return c

def layout(root,base):
    c=load(root);out=copy.deepcopy(base)
    out.update(actors=c['actors'],route_file=ROUTE,route_sha256=c['route_sha256'])
    return out
