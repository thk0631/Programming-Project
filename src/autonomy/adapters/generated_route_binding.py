"""Saved Town02 evidence -> selected route signals/body/monitor, OFFLINE ONLY.

Historical static records never provide color or a current actor identity.
CARLA objects stay here; geometry uses the saved Map, never Client/World RPC.
"""
from dataclasses import asdict
import copy
import hashlib
import json
import math
from pathlib import Path
from types import SimpleNamespace as NS
import xml.etree.ElementTree as ET

from .generated_route import SavedMapRouter
from .scenario_turn_geometry import body_geometry
from .scenario_intersection_scene import footprint_gap
from ..m3_urban_ego import route_from,project_static
from ..m3_raw import FrontSensorConfig,SensorMount,RgbSpec
from ..m3_signal import ColorPolicy
from ..scenario_signal import PreparedSignalPlan,PROFILE as SIGNAL
from ..scenario_turns import digest
from ..types import Point,EgoState,Stamp,Source,Signal

CATALOG='config/scenarios/generated_route_evidence_v1.json'
CATALOG_SHA='597d187c618feeab2863b22063116851840c3852efe96ed44c69b7deff65b6ec'
COVERAGE='SAVED_EVIDENCE_OFFLINE_BOUND'


class SavedRouteBinder:
    def __init__(self,root,xodr_path):
        self.root=Path(root).resolve()
        raw=(self.root/CATALOG).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=CATALOG_SHA:raise ValueError('ROUTE_EVIDENCE_CATALOG_CHANGED')
        self.catalog=json.loads(raw);self.sources={}
        for key,entry in self.catalog['sources'].items():
            path=(self.root/entry['path']).resolve()
            if not path.is_relative_to(self.root) or hashlib.sha256(path.read_bytes()).hexdigest()!=entry['sha256']:
                raise ValueError('ROUTE_EVIDENCE_SOURCE_CHANGED:'+key)
            self.sources[key]=json.loads(path.read_bytes())
        self.router=SavedMapRouter(xodr_path,expected_sha256=self.catalog['xodr_sha256'])
        self.xml=ET.fromstring(Path(xodr_path).read_bytes())
        s=self.sources
        if (s['result']['environment']['map']!='Town02' or s['pre']['map']!='Town02'
                or s['result']['binding']['observed']!=s['registration']['observed']
                or s['front']['ego_blueprint']!=self.catalog['supported_vehicle']):
            raise ValueError('ROUTE_EVIDENCE_SESSION_MAP')
        self.corners=s['front']['bounding_box_corners']
        if len(self.corners)!=8 or any(len(p)!=3 or any(not math.isfinite(v) for v in p) for p in self.corners):
            raise ValueError('ROUTE_EVIDENCE_BODY_MISSING')
        self.front=max(p[0] for p in self.corners)
        self.camera=next(v for v in s['front']['sensors'] if v['kind']=='rgb')['config']
        self._evidence_seal=digest(self._evidence())

    def _evidence(self):
        return [self.catalog,self.sources,self.corners,self.front,self.camera,ET.tostring(self.xml,encoding='unicode')]

    def _pose(self,row):
        api=self.router.api
        return api.Transform(api.Location(x=row['x_m'],y=-row['y_m'],z=row['z_m']),
                             api.Rotation(yaw=-math.degrees(row['yaw_rad'])))

    def _vertices(self,row):
        t=self._pose(row)
        return [t.transform(self.router.api.Location(x=x,y=y,z=z)) for x,y,z in self.corners]

    def _body(self,doc,route,row):
        actor=NS(bounding_box=NS(get_world_vertices=lambda t:self._vertices(row)))
        return body_geometry(NS(document=doc,route=route),actor,NS(get_transform=lambda:self._pose(row)),
                             self.router.map,self.router.api)[0]

    def monitor_selection(self, document, route):
        """Finite same-lane downstream candidates; no destination substitution.

        Half-metre placement and .05-rad heading errors are the existing
        EndpointActuation limits. Rotation displacement is bounded by r*angle.
        Gap includes a conservative bound between adjacent route samples.
        Rejection is a finite-search result, not general impossibility proof.
        """
        rows=document['route'];end=rows[-1];sign=-1 if end['lane_id']>0 else 1
        road=self.xml.find(f"road[@id='{end['road_id']}']")
        room=end['s'] if sign<0 else float(road.get('length'))-end['s']
        radius=max(math.hypot(x,y) for x,y,z in self.corners)
        rotation=radius*.05;pad=.5+rotation
        policy=dict(name='SAME_LANE_FINITE_V1',preferred_offset_m=8.,step_m=.25,
                    downstream_sign=sign,available_center_distance_m=room,
                    position_error_per_actor_m=.5,heading_error_per_actor_rad=.05,
                    rotation_displacement_bound_m=rotation,minimum_gap_m=2.,
                    interval_coverage='FINITE_SAMPLES_NOT_CONTINUOUS_FEASIBILITY_PROOF')
        offsets=[8.]+[i*.25 for i in range(1,int(room/.25)+1) if i*.25!=8.]
        offsets=[v for v in offsets if v<room]
        footprints=[[[v.x,v.y] for v in self._vertices(p)] for p in rows]
        sweep=max((math.hypot(b['x_m']-a['x_m'],b['y_m']-a['y_m'])+
                   radius*abs(math.remainder(b['yaw_rad']-a['yaw_rad'],2*math.pi))
                   for a,b in zip(rows,rows[1:])),default=0.)
        route_margins=[self._body(document,route,p) for p in rows]
        trials=[];selected=None
        for offset in offsets:
            trial=dict(offset_m=offset,s=end['s']+sign*offset)
            try:
                row={**end,**self.router.address(end['road_id'],end['lane_id'],trial['s']), 's':trial['s']}
                margin=self._body(document,route,row)
                # Expanded corner box contains all admitted planar pose errors.
                for v in self._vertices(row):
                    for dx,dy in ((-pad,-pad),(-pad,pad),(pad,-pad),(pad,pad)):
                        w=self.router.map.get_waypoint(self.router.api.Location(x=v.x+dx,y=v.y+dy,z=v.z),
                            project_to_road=False,lane_type=self.router.api.LaneType.Driving)
                        if w is None or (w.road_id,w.lane_id,w.section_id,w.is_junction)!=(end['road_id'],end['lane_id'],end['section_id'],False):
                            raise ValueError('MONITOR_UNCERTAINTY_BODY_OUTSIDE_SAME_LANE')
                fp=[[v.x,v.y] for v in self._vertices(row)]
                gaps=[footprint_gap(f,fp) for f in footprints]
                lower=min(gaps)-2*pad-sweep
                trial.update(monitor=row,body_margin_m=margin,endpoint_gap_m=gaps[-1],
                    minimum_sample_gap_m=min(gaps),worst_route_gap_m=lower,
                    route_interpolation_displacement_bound_m=sweep)
                if min(margin,min(route_margins))-pad<0:raise ValueError('MONITOR_OR_ROUTE_BODY_UNCERTAINTY_MARGIN')
                if lower<2.:raise ValueError('MONITOR_MINIMUM_GAP_WITH_PLACEMENT_TOLERANCE')
                trial['status']='PASS'
                if selected is None:selected=trial
            except ValueError as exc:trial.update(status='REJECT',reason=str(exc))
            trials.append(trial)
        return dict(policy=policy,candidates=trials,selected=selected,
                    minimum_route_margin_m=min(route_margins),
                    status='SELECTED' if selected else 'NO_FEASIBLE_SAMPLED_SAME_LANE_CANDIDATE')

    def analyze(self,document,session_id):
        if digest(self._evidence())!=self._evidence_seal:raise ValueError('ROUTE_EVIDENCE_CONTENT_CHANGED')
        self.router.verify(document)
        if not document.get('planner'):raise ValueError('ROUTE_REAL_GENERATOR_REQUIRED')
        if not isinstance(session_id,str) or not session_id:raise ValueError('ROUTE_SESSION_REQUIRED')
        d=copy.deepcopy(document);route=route_from(d);rows=d['route'];issues=[];decisions=[];bindings=[]
        camera=copy.deepcopy(self.camera)
        camera.update(sensor_id=session_id+'-rgb',reference=session_id+'-camera',parent_ego_reference=session_id+'-hero')
        c=copy.deepcopy(camera);m=c.pop('mounting');spec=c.pop('spec')
        cam=FrontSensorConfig(**c,mounting=SensorMount(tuple(m['translation_m']),tuple(m['rotation_deg'])),spec=RgbSpec(**spec))
        h=self.sources['policy'];policy=ColorPolicy(tuple((Signal(k.lower()),*v) for k,v in h['hue_bands'].items()),
            h['min_saturation'],h['min_value'],h['minimum_pixels'],h['minimum_fraction'])
        # This pinned Town02 evidence has right-hand +/-1 driving lanes. Other
        # lanes are unsupported. Orientation is map association, not RGB proof.
        segments=[]
        for i,p in enumerate(rows):
            key=(p['road_id'],p['lane_id'],p['section_id'],p['junction_id'])
            if not segments or segments[-1][0]!=key:segments.append([key,i,i])
            else:segments[-1][2]=i
        observed=self.sources['registration']['observed']
        for (road,lane,section,junction),first,last in segments:
            if junction!=-1:
                if self.xml.find(f"road[@id='{road}']").findall('signals/signal'):
                    issues.append('UNSUPPORTED_JUNCTION_SIGNAL:'+str(road))
                continue
            if abs(lane)!=1 or section!=0:issues.append('UNSUPPORTED_LANE_OR_SECTION');continue
            road_xml=self.xml.find(f"road[@id='{road}']")
            candidates=[x for x in road_xml.findall('signals/signal') if x.get('dynamic')=='yes'
                and x.get('type')=='1000001' and x.get('orientation')==('+' if lane>0 else '-')]
            if not candidates:issues.append('UNBOUND_NOT_SIGNAL_FREE:'+str(road));continue
            for candidate in candidates:
                ident=candidate.get('id');matches=[x for x in observed if x['xodr_id']==ident]
                entry=dict(identity=ident,road=road,lane=lane,section=section,
                    xodr_signal_s=float(candidate.get('s')),orientation=candidate.get('orientation'),
                    lane_association='PINNED_TOWN02_ORIENTATION_AND_OBSERVED_STOP_WAYPOINT')
                decisions.append(entry)
                controllers=sorted({c.get('id') for c in self.xml.findall('controller')
                                    if any(s.get('signalId')==ident for s in c)})
                junctions=sorted({j.get('id') for j in self.xml.findall('junction')
                                 if any(c.get('id') in controllers for c in j.findall('controller'))})
                downstream=road_xml.find('link/'+('predecessor' if lane>0 else 'successor'))
                entry.update(xodr_controller_ids=controllers,xodr_junction_ids=junctions)
                if (len(controllers)!=1 or len(junctions)!=1 or downstream is None
                        or downstream.get('elementType')!='junction' or downstream.get('elementId')!=junctions[0]):
                    issues.append('SIGNAL_JUNCTION_ASSOCIATION:'+ident);continue
                if len(matches)!=1:
                    entry['status']='UNBOUND_NO_HISTORICAL_STOP_OR_LAMP';issues.append('UNBOUND_SIGNAL:'+ident);continue
                record=matches[0]
                if len(record['stop_waypoints'])!=1 or len(record['lamp_boxes'])!=1:
                    issues.append('AMBIGUOUS_STOP_OR_LAMP:'+ident);continue
                stop=record['stop_waypoints'][0]
                if (stop['road'],stop['lane'])!=(road,lane):issues.append('STOP_APPROACH_MISMATCH:'+ident);continue
                w=self.router.map.get_waypoint_xodr(road,lane,stop['s'])
                canonical=self.router.address(road,lane,stop['s'])
                if w.section_id!=section or math.dist(stop['xyz'],[canonical[k] for k in ('x_m','y_m','z_m')])>.15:
                    issues.append('STOP_MAP_MISMATCH:'+ident);continue
                sign=-1 if lane>0 else 1
                before=(stop['s']-rows[first]['s'])*sign
                beyond=(stop['s']-rows[last]['s'])*sign
                entry.update(stop_waypoint=copy.deepcopy(stop),stop_evidence='HISTORICAL_CARLA_GET_STOP_WAYPOINTS',
                    painted_stopline='NOT_VERIFIED',historical_actor_id=record['actor_id'],
                    runtime_actor_status='RUNTIME_REBIND_REQUIRED')
                if before<=0:
                    entry['status']='START_AFTER_STOP_UNSUPPORTED';issues.append('START_AFTER_STOP:'+ident);continue
                if beyond>0:
                    # Omit only a measured boundary beyond the last road's goal,
                    # with room for front, endpoint tolerance, and 2m stop offset.
                    if last==len(rows)-1 and beyond>self.front+.5+2.:
                        entry.update(status='BEYOND_ENDPOINT_WITH_BODY_STOP_MARGIN',distance_after_goal_m=beyond);continue
                    issues.append('ENDPOINT_TOO_CLOSE_TO_STOP:'+ident);entry['status']='UNBOUND_ENDPOINT_STOP';continue
                p=project_static(route,Point(*stop['xyz']))
                activate=route.cumulative[first]
                if p.distance>.15 or (rows[p.segment]['road_id'],rows[p.segment]['lane_id'])!=(road,lane):
                    issues.append('STOP_ROUTE_MISMATCH:'+ident);continue
                if abs(math.remainder(rows[p.segment]['yaw_rad']-canonical['yaw_rad'],2*math.pi))>.01:
                    issues.append('STOP_DIRECTION_MISMATCH:'+ident);continue
                if p.s-activate<2+(20/3.6)**2/4+.25*(20/3.6):issues.append('ACTIVATION_BRAKING_ROOM:'+ident)
                bindings.append(dict(identity=ident,activate_s=activate,stop_s=p.s,target=dict(road=road,lane=lane,
                    stop_world=[stop['xyz'][0],-stop['xyz'][1],stop['xyz'][2]],
                    lamp_world_points=[[x,-y,z] for x,y,z in record['lamp_boxes'][0]])))
                entry.update(status='BOUND_STATIC_OFFLINE',activate_s=activate,stop_s=p.s,
                             last_approach_sample_after_stop_m=route.cumulative[last]-p.s,
                             next_route_junction_id=rows[last+1]['junction_id'] if last+1<len(rows) else None)
        bindings.sort(key=lambda b:b['stop_s'])
        if not bindings:issues.append('UNBOUND_NOT_SIGNAL_FREE')
        roi_rows=[]
        if bindings:
            plan=PreparedSignalPlan(profile=SIGNAL,route=route,route_points=rows,bindings=bindings,
                                    camera=cam,policy=policy,front_m=self.front)
            for g in plan.geometry:
                for i,row in enumerate(rows):
                    progress=route.cumulative[i]
                    if not g.activate_s<=progress+self.front<=g.stop_s-2:continue
                    ego=EgoState(Point(row['x_m'],row['y_m'],row['z_m']),0.,row['yaw_rad'],Stamp(Source.DERIVED,i*.05,i,True))
                    roi=plan.roi(g,ego)
                    roi_rows.append(dict(identity=g.identity,progress_m=progress,roi=roi,
                        grade='GEOMETRIC_PROJECTION_NOT_VISIBILITY_OR_RGB_IDENTIFICATION'))
                    if roi is None:issues.append('ROI_OUT_OF_VIEW:'+g.identity)
        monitor=None;body=dict(grade='HISTORICAL_DIMENSIONS_REPOSITIONED_ON_SAVED_MAP_NOT_CURRENT_ACTORS')
        try:
            margins=[self._body(d,route,p) for p in rows]
            if min(margins)<0:raise ValueError('BODY_OUTSIDE_ROUTE_STRIP')
            placement=self.monitor_selection(d,route);body['placement']=placement
            if placement['selected'] is None:raise ValueError('MONITOR_NO_SAME_LANE_ROOM')
            monitor=placement['selected']['monitor'];end=rows[-1]
            margin=self._body(d,route,monitor)
            if margin<0:raise ValueError('MONITOR_BODY_OUTSIDE_ROUTE_STRIP')
            gap=footprint_gap([[v.x,v.y] for v in self._vertices(end)],[[v.x,v.y] for v in self._vertices(monitor)])
            if gap-1.<2.:raise ValueError('MONITOR_MINIMUM_GAP_WITH_PLACEMENT_TOLERANCE')
            body.update(status='OFFLINE_CANDIDATE_PASS',minimum_route_margin_m=min(margins),monitor_margin_m=margin,
                endpoint_body_gap_m=gap,worst_gap_with_two_half_metre_placement_errors=gap-1.,
                corners=self.corners,monitor=monitor,runtime_status='RUNTIME_REBIND_REQUIRED')
        except ValueError as exc:
            body.update(status='UNBOUND',reason=str(exc));issues.append(str(exc))
        report=dict(status='BOUND_STATIC_OFFLINE' if not issues else 'UNBOUND_NOT_SIGNAL_FREE',
            issues=sorted(set(issues)),map_sha256=self.router.sha256,generation_sha256=d['generation_sha256'],
            session_id=session_id,catalog_sha256=CATALOG_SHA,sources=self.catalog['sources'],
            historical_run_id=self.sources['result']['run_id'],historical_started=self.sources['result']['started'],
            historical_map_name='Town02',historical_full_xodr_hash='NOT_RECORDED_IN_SELECTED_RUN',
            map_cross_check='SAVED_MAP_HASH_AND_CANONICAL_STOP_ROAD_LANE_POSE',signals=decisions,
            roi=roi_rows,body=body,actual='NOT_RUN',runtime_binding='RUNTIME_REBIND_REQUIRED',
            rgb_scope='GEOMETRY_ONLY_UNTIL_MEASURED_SAME_FRAME_RGB',occlusion='UNKNOWN')
        return dict(document=d,session_id=session_id,signals=bindings,camera=camera,policy=asdict(policy),
            front_m=self.front,monitor=monitor,signal_coverage=COVERAGE,evidence_binding=report)

    def select(self,document,session_id):
        selection=self.analyze(document,session_id)
        if selection['evidence_binding']['status']!='BOUND_STATIC_OFFLINE':
            raise ValueError('ROUTE_BINDING_UNBOUND:'+','.join(selection['evidence_binding']['issues']))
        config=json.loads((self.root/'config/scenarios/remote_prepared_endpoint_v1.json').read_bytes())
        config['saved_route_binding']=copy.deepcopy(selection['evidence_binding'])
        selection['vehicle_config']=config
        return selection

    def validate_selection(self,selection):
        expected=self.select(selection['document'],selection['session_id'])
        if digest(expected)!=digest(selection):raise ValueError('ROUTE_EVIDENCE_SELECTION_CHANGED')
