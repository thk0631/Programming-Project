"""Saved Town02 -> CARLA GlobalRoutePlanner -> canonical plain route document.

Only Map/Waypoint geometry is used. No Client, World, Actor, tick or controller.
Navigation's existing A* is reused; lane-change graph edges are never built.
"""
import copy
import hashlib
import math
from pathlib import Path

from ..scenario_turns import digest
from .m3_signal_route import canonical_signal_target
from .m3_urban_route import validate_urban_route
from .route_map_validation import POSITION_TOLERANCE_M

TOWN02_SHA256='953c05f17def231239ffcadba3307628a82d0d335b67b4e29c3098f7aed1dd7d'
POLICY=dict(version='saved-map-lane-follow-v1',sampling_m=.5,lane_changes=False,
    maximum_points=2401,projection_tolerance_m=POSITION_TOLERANCE_M,
    heading_tolerance_rad=.2,start_goal_junctions=False)


class SavedMapRouter:
    def __init__(self,xodr_path,*,expected_sha256):
        raw=Path(xodr_path).read_bytes()
        if expected_sha256!=TOWN02_SHA256 or hashlib.sha256(raw).hexdigest()!=expected_sha256:
            raise ValueError('AUTO_ROUTE_MAP_HASH_MISMATCH')
        import carla
        self.api=carla
        self.map=carla.Map('Town02',raw.decode('utf8'))
        self.sha256=expected_sha256

    def address(self,road_id,lane_id,s):
        """Resolve an explicit map address to plain input coordinates/direction."""
        w=self.map.get_waypoint_xodr(road_id,lane_id,s)
        if w is None:raise ValueError('AUTO_ROUTE_ADDRESS_NOT_FOUND')
        t=w.transform
        return dict(x_m=t.location.x,y_m=-t.location.y,z_m=t.location.z,
                    yaw_rad=math.remainder(-math.radians(t.rotation.yaw),2*math.pi))

    def _endpoint(self,value):
        if (type(value) is not dict or set(value)!={'x_m','y_m','z_m','yaw_rad'}
                or any(type(v) not in (int,float) or not math.isfinite(v) for v in value.values())):
            raise ValueError('AUTO_ROUTE_EXPLICIT_FINITE_POSE_REQUIRED')
        loc=self.api.Location(x=value['x_m'],y=-value['y_m'],z=value['z_m'])
        w=self.map.get_waypoint(loc,project_to_road=False,lane_type=self.api.LaneType.Driving)
        if w is None:raise ValueError('AUTO_ROUTE_OFF_ROAD')
        error=w.transform.location.distance(loc)
        heading=math.remainder(value['yaw_rad']+math.radians(w.transform.rotation.yaw),2*math.pi)
        if w.is_junction:raise ValueError('AUTO_ROUTE_AMBIGUOUS_JUNCTION_ENDPOINT')
        if error>POSITION_TOLERANCE_M:raise ValueError('AUTO_ROUTE_PROJECTION_OUT_OF_TOLERANCE')
        if abs(heading)>POLICY['heading_tolerance_rad']:raise ValueError('AUTO_ROUTE_WRONG_DIRECTION')
        return w,dict(requested=copy.deepcopy(value),canonical=self.address(w.road_id,w.lane_id,w.s),
            address=[w.road_id,w.section_id,w.lane_id,w.s],projection_error_m=error,heading_error_rad=heading)

    @staticmethod
    def trace_corridor(trace):
        corridor=[]
        for w,option in trace:
            name=option.name
            if name not in ('LANEFOLLOW','STRAIGHT','LEFT','RIGHT'):
                raise ValueError('AUTO_ROUTE_UNSUPPORTED_MANEUVER:'+name)
            key=(w.road_id,w.lane_id,w.junction_id)
            if not corridor or corridor[-1]!=key:corridor.append(key)
        if not corridor or len(corridor)!=len(set(corridor)):
            raise ValueError('AUTO_ROUTE_REPEATED_OR_EMPTY_CORRIDOR')
        return corridor

    def generate(self,start,goal,*,allow_lane_changes=False):
        if allow_lane_changes is not False:raise ValueError('AUTO_ROUTE_LANE_CHANGE_UNSUPPORTED')
        a,ap=self._endpoint(start);b,bp=self._endpoint(goal)
        try:
            from agents.navigation.global_route_planner import GlobalRoutePlanner
        except ImportError as exc:
            raise RuntimeError('AUTO_ROUTE_PLANNER_DEPENDENCY_MISSING:'+str(exc)) from exc
        class LaneFollowingPlanner(GlobalRoutePlanner):
            def _lane_change_link(self):pass
        planner=LaneFollowingPlanner(self.map,POLICY['sampling_m'])
        try:trace=planner.trace_route(a.transform.location,b.transform.location)
        except Exception as exc:
            if type(exc).__name__ in ('NetworkXNoPath','NodeNotFound'):
                raise ValueError('AUTO_ROUTE_NO_PATH') from exc
            raise
        corridor=self.trace_corridor(trace)
        document=self._sample(a,b,ap,bp,corridor)
        document['planner']=dict(name='CARLA 0.9.16 GlobalRoutePlanner',
            source_sha256=hashlib.sha256(Path(__import__('inspect').getfile(GlobalRoutePlanner)).read_bytes()).hexdigest(),
            trace_options=[option.name for _,option in trace])
        document['generation_sha256']=digest(document)
        return document

    def _sample(self,a,b,ap,bp,corridor):
        """Canonical resampling only; never infer/search a missing corridor."""
        rows=[];advances=[];w=a;index=0
        key=lambda v:(v.road_id,v.lane_id,v.junction_id)
        if key(a)!=corridor[0] or key(b)!=corridor[-1]:raise ValueError('AUTO_ROUTE_TRACE_ENDPOINT_MISMATCH')
        for _ in range(POLICY['maximum_points']):
            rows.append(dict(road_id=w.road_id,lane_id=w.lane_id,s=w.s,junction_id=w.junction_id))
            if key(w)==key(b) and abs(w.s-b.s)<1e-5:break
            step=POLICY['sampling_m']
            if index==len(corridor)-1:
                dx=b.transform.location.x-w.transform.location.x;dy=b.transform.location.y-w.transform.location.y
                f=w.transform.get_forward_vector()
                if dx*f.x+dy*f.y<=0:raise ValueError('AUTO_ROUTE_GOAL_BEHIND_OR_UNREACHABLE')
                step=min(step,abs(b.s-w.s))
            choices=[v for v in w.next(step) if key(v) in corridor[index:index+2]]
            if len(choices)!=1:raise ValueError('AUTO_ROUTE_NO_UNIQUE_FORWARD_SUCCESSOR')
            n=choices[0]
            if key(n)!=key(w):index+=1
            if key(n)!=corridor[index]:raise ValueError('AUTO_ROUTE_CORRIDOR_ORDER')
            advances.append(step);w=n
        else:raise ValueError('AUTO_ROUTE_FINITE_POINT_BUDGET_EXCEEDED')
        d=canonical_signal_target(self.map,dict(route=rows))
        for i,p in enumerate(d['route']):
            p.update(junction_id=rows[i]['junction_id'],advance_m=0. if i==0 else advances[i-1])
        if len(d['route'])<3:raise ValueError('AUTO_ROUTE_TOO_SHORT')
        d.update(map='Town02',xodr_sha256=self.sha256,approved_corridor=[list(x) for x in corridor],
            endpoint_address=[w.road_id,w.lane_id,d['route'][-1]['s']],generation_policy=copy.deepcopy(POLICY),
            inputs=dict(start=ap,goal=bp),signal_coverage='UNBOUND_NOT_SIGNAL_FREE',
            status='GEOMETRY_ONLY_NOT_ACTUAL_READY')
        from ..scenario_endpoint import COORDINATES
        d['coordinate_system']=COORDINATES
        d['length_m']=sum(math.hypot(q['x_m']-p['x_m'],q['y_m']-p['y_m']) for p,q in zip(d['route'],d['route'][1:]))
        validate_urban_route(self.map,d)
        end=d['route'][-1];target=bp['requested']
        if math.dist([end[k] for k in ('x_m','y_m','z_m')],[target[k] for k in ('x_m','y_m','z_m')])>POSITION_TOLERANCE_M:
            raise ValueError('AUTO_ROUTE_GOAL_ERROR')
        return d

    def verify(self,document):
        d=copy.deepcopy(document);saved=d.pop('generation_sha256',None)
        if (saved!=digest(d) or d.get('map')!='Town02' or d.get('xodr_sha256')!=self.sha256
                or d.get('generation_policy')!=POLICY):raise ValueError('AUTO_ROUTE_DOCUMENT_CHANGED')
        planner=d.get('planner')
        if planner is not None:
            if planner.get('name')!='CARLA 0.9.16 GlobalRoutePlanner':
                raise ValueError('AUTO_ROUTE_GENERATOR_NOT_BOUND')
            # Bind generated geometry to the installed planner revision as well
            # as the document digest. A resealed provenance edit is not valid.
            from agents.navigation.global_route_planner import GlobalRoutePlanner
            import inspect
            source_hash=hashlib.sha256(Path(inspect.getfile(GlobalRoutePlanner)).read_bytes()).hexdigest()
            if planner.get('source_sha256')!=source_hash:
                raise ValueError('AUTO_ROUTE_GENERATOR_SOURCE_MISMATCH')
            if not planner.get('trace_options') or any(v not in ('LANEFOLLOW','STRAIGHT','LEFT','RIGHT') for v in planner['trace_options']):
                raise ValueError('AUTO_ROUTE_LANE_CHANGE_UNSUPPORTED')
        elif d.get('origin')!='EXPLICIT_CORRIDOR_CANONICAL_STAGE_ONLY':
            raise ValueError('AUTO_ROUTE_ORIGIN_REQUIRED')
        for label in ('start','goal'):
            _,proof=self._endpoint(d['inputs'][label]['requested'])
            if proof!=d['inputs'][label]:raise ValueError('AUTO_ROUTE_INPUT_BINDING')
        validate_urban_route(self.map,d)
        for point,label in ((d['route'][0],'start'),(d['route'][-1],'goal')):
            target=d['inputs'][label]['requested']
            if math.dist([point[k] for k in ('x_m','y_m','z_m')],[target[k] for k in ('x_m','y_m','z_m')])>POSITION_TOLERANCE_M:
                raise ValueError('AUTO_ROUTE_ENDPOINT_ERROR')
        from ..scenario_endpoint import COORDINATES
        length=sum(math.hypot(q['x_m']-p['x_m'],q['y_m']-p['y_m']) for p,q in zip(d['route'],d['route'][1:]))
        if d.get('coordinate_system')!=COORDINATES or d.get('length_m')!=length:
            raise ValueError('AUTO_ROUTE_COORDINATES_OR_LENGTH')

    def prepare(self,document,*,stationary_actor,vehicle_config,signal_plan,signal_coverage):
        """Validate this selected map route, then reuse P1D's common mechanics.

        A canonical-stage document is allowed for explicit OFFLINE integration
        testing, and keeps its origin in the binding. It is never a claim that
        GlobalRoutePlanner executed. generate() emits planner provenance.
        """
        from ..scenario_turns import PreparedMapRoute
        self.verify(document)
        return PreparedMapRoute(document=document,stationary_actor=stationary_actor,
            vehicle_config=vehicle_config,signal_plan=signal_plan,signal_coverage=signal_coverage)


def load_selected_map_route(xodr_path,selected):
    """Reconstruct independent peer/core plans from one explicit plain selection.

    No default route, signal-free fallback, or actual activation is supplied.
    Each receiver validates its own saved map before building its own plan.
    """
    from ..route import Route
    from ..types import Point,Signal
    from ..m3_raw import FrontSensorConfig,SensorMount,RgbSpec
    from ..m3_signal import ColorPolicy
    from ..scenario_signal import PreparedSignalPlan,PROFILE as SIGNAL
    d=copy.deepcopy(selected)
    if d.get('signal_coverage')=='SAVED_EVIDENCE_OFFLINE_BOUND':
        from .generated_route_binding import SavedRouteBinder
        SavedRouteBinder(Path(__file__).resolve().parents[3],xodr_path).validate_selection(d)
    elif d.get('signal_coverage')!='SYNTHETIC_OFFLINE_BOUND':
        raise ValueError('MAP_ROUTE_SIGNAL_BINDING_REQUIRED')
    elif 'evidence_binding' in d or 'saved_route_binding' in d.get('vehicle_config',{}):
        raise ValueError('ROUTE_EVIDENCE_COVERAGE_DOWNGRADE')
    document=d['document']
    router=SavedMapRouter(xodr_path,expected_sha256=document['xodr_sha256'])
    router.verify(document)
    route=Route([Point(p['x_m'],p['y_m'],p['z_m']) for p in document['route']])
    c=d['camera'];m=c.pop('mounting');size=c.pop('spec')
    camera=FrontSensorConfig(**c,mounting=SensorMount(tuple(m['translation_m']),tuple(m['rotation_deg'])),spec=RgbSpec(**size))
    policy=d['policy'];policy['bands']=tuple((Signal(s),lo,hi) for s,lo,hi in policy['bands'])
    signal=PreparedSignalPlan(profile=SIGNAL,route=route,route_points=document['route'],bindings=d['signals'],
        camera=camera,policy=ColorPolicy(**policy),front_m=d['front_m'])
    return router.prepare(document,stationary_actor=d['monitor'],vehicle_config=d['vehicle_config'],
        signal_plan=signal,signal_coverage=d['signal_coverage'])
