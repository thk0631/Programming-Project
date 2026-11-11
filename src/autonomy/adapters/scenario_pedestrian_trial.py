"""SR-owned NPC trial adaptation. No Ego controller, tick or apply path."""
import math
import json
import xml.etree.ElementTree as ET
from dataclasses import asdict,replace
from .scenario_observation import from_phase,Observation

from .scenario_endpoint_runtime import EndpointActuation
from ..scenario_pedestrian_trial import PROFILE,ROLE,point,geometry,TrialEvaluation

def verify_map(world,api,prepared):
    from ..scenario_endpoint import verify_map as verify_ego
    proof=verify_ego(world,api,prepared);roadmap=world.get_map();rows=[]
    for lateral in (4.,3.,1.,0.):
        pos=point(prepared,lateral)
        wp=roadmap.get_waypoint(api.Location(x=pos['x'],y=pos['y'],z=0.),project_to_road=False,lane_type=api.LaneType.Driving)
        if wp is None or wp.is_junction or wp.road_id!=12 or wp.lane_id not in (-1,1):
            raise ValueError('F01_NPC_MAP_CORRIDOR')
        rows.append(dict(lateral_m=lateral,road=wp.road_id,lane=wp.lane_id,width_m=wp.lane_width))
    proof.update(npc_path=rows,budget=geometry(prepared),dynamic_visibility='ACTUAL_NOT_VERIFIED')
    return proof

def configure_xosc(tree,prepared,*,observation=False):
    from ..pedestrian_resume import PROFILE as RP
    resume=prepared.binding.profile==RP
    if resume:
        from ..scenario_pedestrian_resume import geometry as resume_geometry
    if (not resume and (prepared.binding.profile!=PROFILE or not geometry(prepared)['geometric_budget_pass'])) or (resume and not resume_geometry(prepared)['geometry_pass']):
        raise ValueError('F01_TRIAL_GEOMETRY')
    if tree.find(f".//ScenarioObject[@name='{ROLE}']") is not None:raise ValueError('F01_DUPLICATE_NPC')
    obj=ET.SubElement(tree.find('Entities'),'ScenarioObject',name=ROLE)
    ped=ET.SubElement(obj,'Pedestrian',model=prepared.config['pedestrian_model'],name=prepared.config['pedestrian_model'],mass='90',pedestrianCategory='pedestrian')
    ET.SubElement(ped,'ParameterDeclarations');box=ET.SubElement(ped,'BoundingBox')
    ET.SubElement(box,'Center',x='0',y='0',z='.9');ET.SubElement(box,'Dimensions',width='.5',length='.5',height='1.8')
    ET.SubElement(ET.SubElement(ped,'Properties'),'Property',name='type',value='simulation')
    private=ET.SubElement(tree.find('.//Init/Actions'),'Private',entityRef=ROLE)
    pos=ET.SubElement(ET.SubElement(ET.SubElement(private,'PrivateAction'),'TeleportAction'),'Position')
    ET.SubElement(pos,'WorldPosition',**{k:str(v) for k,v in point(prepared,prepared.config['lateral_start_m']).items()})
    group=ET.SubElement(tree.find('.//Story/Act'),'ManeuverGroup',maximumExecutionCount='1',name='F01NpcOnly')
    act=tree.find('.//Story/Act');act.remove(group);act.insert(0,group)
    ET.SubElement(ET.SubElement(group,'Actors',selectTriggeringEntities='false'),'EntityRef',entityRef=ROLE)
    maneuver=ET.SubElement(group,'Maneuver',name='F01Crossing')
    for name,speed,entity in [('F01Start',prepared.config['walker_speed_mps'],'hero'),('F01End',0.,ROLE)]:
        event=ET.SubElement(maneuver,'Event',name=name,priority='overwrite')
        action=ET.SubElement(ET.SubElement(ET.SubElement(ET.SubElement(event,'Action',name=name),'PrivateAction'),'LongitudinalAction'),'SpeedAction')
        ET.SubElement(action,'SpeedActionDynamics',dynamicsShape='step',value='0',dynamicsDimension='time')
        ET.SubElement(ET.SubElement(action,'SpeedActionTarget'),'AbsoluteTargetSpeed',value=str(speed))
        if entity=='hero':
            routing=ET.SubElement(ET.SubElement(ET.SubElement(event,'Action',name='F01NpcRoute'),'PrivateAction'),'RoutingAction')
            follow=ET.SubElement(routing,'FollowTrajectoryAction')
            route=ET.SubElement(follow,'Trajectory',name='F01OneWaySidewalkCrossing' if resume else 'F01ReturnWithinRoad',closed='false')
            ET.SubElement(route,'ParameterDeclarations')
            polyline=ET.SubElement(ET.SubElement(route,'Shape'),'Polyline')
            # SR PedestrianControl normalizes its first target vector before
            # dropping reached waypoints. Never place that target at spawn.
            # Its 1m arrival radius is accounted for by a final target 1m beyond
            # the stop line, still on the 4m sidewalk. The SR end event stops
            # at the selected lateral stop line before reaching this target.
            vertices=((1.,prepared.config['lateral_start_m']+prepared.config['walker_speed_mps']),
                      ((prepared.config['lateral_end_m']+1.-prepared.config['lateral_start_m'])/prepared.config['walker_speed_mps'],prepared.config['lateral_end_m']+1.)) if resume else ((4.,0.),(8.,4.))
            for time,lateral in vertices:
                waypoint=ET.SubElement(polyline,'Vertex',time=str(time))
                ET.SubElement(ET.SubElement(waypoint,'Position'),'WorldPosition',**{k:str(v) for k,v in point(prepared,lateral).items()})
            ET.SubElement(ET.SubElement(follow,'TimeReference'),'None')
            ET.SubElement(follow,'TrajectoryFollowingMode',followingMode='position')
        condition=ET.SubElement(ET.SubElement(ET.SubElement(event,'StartTrigger'),'ConditionGroup'),'Condition',name=name,delay='0',conditionEdge='rising')
        if observation:
            parameter='project'+name
            ET.SubElement(tree.find('ParameterDeclarations'),'ParameterDeclaration',name=parameter,parameterType='integer',value='0')
            ET.SubElement(ET.SubElement(condition,'ByValueCondition'),'ParameterCondition',parameterRef=parameter,value='1',rule='equalTo')
            continue
        by=ET.SubElement(condition,'ByEntityCondition')
        ET.SubElement(ET.SubElement(by,'TriggeringEntities',triggeringEntitiesRule='any'),'EntityRef',entityRef=entity)
        test=ET.SubElement(by,'EntityCondition')
        ET.SubElement(test,'TraveledDistanceCondition',value=str(1. if entity=='hero' else 6.))

class PedestrianTrialActuation(EndpointActuation):
    def __init__(self,*args,pedestrian,**kwargs):
        self.trial=TrialEvaluation();self.trial_pending=None;self.pedestrian_actor=pedestrian
        self.geometry_first=None;self.geometry_failure=None;self.geometry_latest=None
        self.pedestrian_yield_completed=False
        super().__init__(*args,**kwargs)
        self.npc_map=self.world.get_map()  # immutable map geometry, not a live actor query
        from ..pedestrian_resume import PROFILE as RP
        if self.prepared_route.binding.profile not in (PROFILE,RP):raise ValueError('F01_TRIAL_SCOPE')
        if self.resume20:
            from .scenario_pedestrian_resume import ResumeEvaluation
            self.trial=ResumeEvaluation();self.last_view=None
        self.debug_observe=Observation(self) if from_phase(self.phase_contract) else None
        self._walker_identity()

    def _check_initial_gap(self,clock,gap,stage):
        try:return super()._check_initial_gap(clock,gap,stage)
        except RuntimeError as exc:
            if not self.debug_observe or str(exc) not in ('ENDPOINT_INITIAL_ACTOR_PLACEMENT','ENDPOINT_INITIAL_ACTOR_GAP'):raise
            self.debug_observe.violation(str(exc),clock,dict(stage=stage,gap=gap))

    def _walker_identity(self):
        p=self.pedestrian_actor
        if (not p.is_alive or p.get_world().id!=self.world.id or p.id in (self.ego_id,self.lead_id)
                or p.attributes.get('role_name')!=ROLE or p.type_id!=self.prepared_route.config['pedestrian_model']
                or self.world.get_actor(p.id) is None):raise ValueError('F01_SR_WALKER_BINDING')

    def _collect(self,clock):
        row=dict(event='F01_GEOMETRY',clock=asdict(clock),world_id=self.world.id,
            session_id=self.session_id,ego_id=self.ego_id,actor_id=self.pedestrian_actor.id,
            actor_role=self.pedestrian_actor.attributes.get('role_name'),actor_type=self.pedestrian_actor.type_id,
            phase='PREPARATION' if self.preparation and not self.preparation.ready else 'DRIVING',
            scope='GT_SAFETY_ONLY_NOT_PERCEPTION')
        self.geometry_latest=row
        try:
            return self._collect_geometry(clock,row)
        except Exception as exc:
            row.update(status='FAILED',failure=str(exc))
            if self.geometry_failure is None:self.geometry_failure=row
            raise
        finally:
            if self.geometry_first is None:self.geometry_first=row

    def _collect_geometry(self,clock,row):
        truth,gt=super()._collect(clock);self._walker_identity()
        snapshot=self.world.get_snapshot()
        if snapshot.frame!=clock.frame:raise ValueError('F01_WALKER_SNAPSHOT_FRAME')
        p=snapshot.find(self.pedestrian_actor.id);e=snapshot.find(self.ego_id)
        if p is None or e is None:raise ValueError('F01_WALKER_NOT_IN_SNAPSHOT')
        pose=p.get_transform();v=p.get_velocity();speed=math.sqrt(v.x*v.x+v.y*v.y+v.z*v.z)
        center=self.route.at(self.prepared_route.config['crossing_s_m']);h=self.prepared_route.config.get('crossing_heading_rad',self.prepared_route.start['yaw_rad'])
        dx,dy=pose.location.x-center.x_m,-pose.location.y-center.y_m
        along=dx*math.cos(h)+dy*math.sin(h);lateral=-dx*math.sin(h)+dy*math.cos(h)
        from .scenario_intersection_scene import footprint_gap
        def vector(v):return [v.x,v.y,v.z]
        def body(actor,state):
            t=state.get_transform();r=t.rotation
            return dict(position_m=vector(t.location),rotation_deg=[r.pitch,r.yaw,r.roll],
                velocity_mps=vector(state.get_velocity()),
                vertices_m=[vector(v) for v in actor.bounding_box.get_world_vertices(t)])
        bodies=dict(ego=body(self.ego,e),walker=body(self.pedestrian_actor,p))
        if not self.resume20:
            n=snapshot.find(self.lead_id)
            if n is None:raise ValueError('F01_MONITOR_NOT_IN_SNAPSHOT')
            bodies['monitor']=body(self.lead,n)
        for b in bodies.values():
            velocity=b['velocity_mps'];b['speed_3d_mps']=[math.sqrt(sum(v*v for v in velocity))]
            b['speed_horizontal_mps']=[math.hypot(*velocity[:2])]
        # Preserve raw 3D velocities. Only road progress/overspeed uses planar motion.
        gt['sample']['raw_speed_3d_mps']=truth.speed_mps
        truth=replace(truth,speed_mps=math.hypot(*bodies['ego']['velocity_mps'][:2]))
        gt['sample']['speed_mps']=truth.speed_mps
        row['ego_progress_m']=gt['sample']['progress_m']
        for prefix,role in ((('ego','ego'),) if self.resume20 else (('ego','ego'),('lead','monitor'))):
            gt['gap'][prefix+'_raw_speed_3d_mps']=gt['gap'][prefix+'_gt_speed_mps']
            gt['gap'][prefix+'_gt_speed_mps']=math.hypot(*bodies[role]['velocity_mps'][:2])
        self.endpoint_truth=truth
        row.update(bodies=bodies,along_m=along,lateral_m=lateral,
            speed_3d_mps=speed,speed_horizontal_mps=math.hypot(v.x,v.y))
        finite=all(math.isfinite(n) for b in bodies.values() for key,values in b.items()
            for value in values for n in (value if isinstance(value,list) else [value]))
        row['finite']=finite
        if not finite or not all(math.isfinite(n) for n in (along,lateral,speed)):
            raise ValueError('F01_NPC_INVALID_GEOMETRY')
        polygons=[sorted({tuple(v[:2]) for v in b['vertices_m']}) for b in (bodies['ego'],bodies['walker'])]
        if any(len(poly)<3 for poly in polygons):raise ValueError('F01_NPC_DEGENERATE_BODY')
        gap=footprint_gap(*polygons);row['gap_m']=gap
        # CARLA world Z is not height above the road and a walker's actor
        # origin need not be its feet. Use its transformed bbox and road plane.
        wp=self.npc_map.get_waypoint(pose.location,project_to_road=True,lane_type=self.api.LaneType.Any if self.resume20 else self.api.LaneType.Driving)
        if wp is None:
            if not self.debug_observe:raise ValueError('F01_NPC_ROAD_REFERENCE_MISSING')
            bottom=None;row['road']=dict(status='REFERENCE_MISSING',bbox_bottom_height_m=None)
        else:
            t=wp.transform;r=t.rotation;pitch,yaw,roll=map(math.radians,(r.pitch,r.yaw,r.roll))
            normal=(math.cos(yaw)*math.sin(pitch)*math.cos(roll)+math.sin(yaw)*math.sin(roll),
                    math.sin(yaw)*math.sin(pitch)*math.cos(roll)-math.cos(yaw)*math.sin(roll),
                    math.cos(pitch)*math.cos(roll))
            road=vector(t.location)
            bottom=min(sum((xyz[i]-road[i])*normal[i] for i in range(3)) for xyz in bodies['walker']['vertices_m'])
            row['road']=dict(road_id=wp.road_id,lane_id=wp.lane_id,is_junction=wp.is_junction,
                position_m=road,normal=normal,bbox_bottom_height_m=bottom)
            if not all(math.isfinite(n) for n in (*road,*normal,bottom,gap)):
                raise ValueError('F01_NPC_INVALID_GEOMETRY')
        settling=self.preparation is not None and not self.preparation.ready
        # .5m OSC spawn + SR's documented .2m lift is a bounded settling
        # envelope, not a larger driving clearance. .2m is the existing
        # preparation v_stop * 1s pose budget, not exact ground contact.
        height_valid=bottom is not None and -.2<=bottom<=(.7 if settling else .2)
        road_valid=wp is not None and wp.road_id==self.prepared_route.config['road_id'] and wp.lane_id in ((-3,-2,-1,1,2,3) if self.resume20 else (-1,1)) and not wp.is_junction
        row['predicates']=dict(road=road_valid,height=height_valid,gap=gap>=2.,
            corridor=abs(along)<=.5 and (self.prepared_route.config['lateral_start_m']-.5 if self.resume20 else -.5)<=lateral<=(self.prepared_route.config['lateral_end_m']+.5 if self.resume20 else 4.5),
            speed=(math.hypot(v.x,v.y) if settling else speed)<=(.2 if settling else 1.2))
        row['bounds']=dict(bottom_height_m=[-.2,.7 if settling else .2],ready_bottom_max_m=None if self.debug_observe else .2,
            height_is_ground_contact_measurement=False,height_is_readiness_gate=not bool(self.debug_observe),
            minimum_gap_m=2.,along_abs_max_m=.5,lateral_m=[self.prepared_route.config['lateral_start_m']-.5,self.prepared_route.config['lateral_end_m']+.5] if self.resume20 else [-.5,4.5],
            initial_lateral_m=[self.prepared_route.config['lateral_start_m']-.5,self.prepared_route.config['lateral_start_m']+.5],initial_horizontal_speed_max_mps=.2,normal_speed_max_mps=self.prepared_route.config['walker_speed_mps']+.2)
        ready=(speed<=.2 if self.debug_observe else bottom<=.2 and speed<=.2 and abs(lateral-4.)<=.5)
        row.update(status='PENDING' if settling and not ready else 'READY',additional_ready=ready)
        if self.debug_observe:
            # A rendered bbox/waypoint plane is not a measured foot contact.
            # Keep its raw height for diagnosis, without calling .2415m a fault.
            self.debug_observe.diagnostic('F01_NPC_ROAD_RELATIVE_GEOMETRY',clock,
                dict(state='ROAD_REFERENCE_VALID' if road_valid else 'ROAD_REFERENCE_INVALID',
                     bbox_bottom_height_m=bottom,ground_contact='NOT_MEASURED',road=row['road']))
            if not road_valid:self.debug_observe.violation('F01_NPC_ROAD_REFERENCE',clock,row['road'])
        elif not road_valid or not height_valid:raise ValueError('F01_NPC_ROAD_RELATIVE_GEOMETRY')
        if settling:
            gt['preparation_geometry'].update(additional_ready=ready,walker_position=bodies['walker']['position_m'])
        gt['f01_walker']=dict(actor_id=self.pedestrian_actor.id,frame=clock.frame,along_m=along,lateral_m=lateral,speed_mps=speed,gap_m=gap,
            horizontal_speed_mps=math.hypot(v.x,v.y),
            scope='SCENE_SAFETY_AND_EVALUATION_ONLY_NOT_PERCEPTION')
        if self.debug_observe:self.debug_observe.npc_progress(gt)
        return truth,gt

    def _supervise(self,gt,*,settling=False):
        w=gt['f01_walker'];traffic=gt['traffic']
        if self.debug_observe and any('callback_error' in c for c in gt['collisions']):
            raise RuntimeError('COLLISION_CALLBACK_INVALID')
        # Only this SR-registered actor is expected; all other traffic remains a veto.
        checked={**gt,'traffic':{**traffic,'walkers':[i for i in traffic['walkers'] if i!=self.pedestrian_actor.id]}}
        reasons=super()._supervise(checked,settling=settling)
        if (self.pedestrian_actor.id not in traffic['walkers'] or abs(w['along_m'])>.5
                or not (self.prepared_route.config['lateral_start_m']-.5 if self.resume20 else -.5)<=w['lateral_m']<=(self.prepared_route.config['lateral_end_m']+.5 if self.resume20 else 4.5) or (not settling and w['speed_mps']>self.prepared_route.config['walker_speed_mps']+.2)):reasons.append('F01_NPC_CORRIDOR_OR_SPEED')
        if settling and (abs(w['lateral_m']-self.prepared_route.config['lateral_start_m'])>.5 or w['horizontal_speed_mps']>.2):reasons.append('F01_NPC_INITIAL_PLACEMENT')
        if w['gap_m']<2.:reasons.append('F01_GT_TWO_METRE_VETO')
        if gt['sample']['speed_mps']>self.prepared_route.config['speed_limit_mps']:reasons.append('F01_GT_SPEED_CAP')
        if reasons and self.geometry_failure is None:
            self.geometry_failure={**self.geometry_latest,'status':'FAILED','failure':list(reasons)}
        if self.debug_observe:
            from ..sensor_contract import SimulationClock
            clock=SimulationClock(**self.geometry_latest['clock'])
            for reason in reasons:self.debug_observe.violation(reason,clock,dict(geometry=self.geometry_latest,gt=gt))
            return []
        return reasons

    def close(self):
        if self.closed:return super().close()
        # No diagnostic file IO on the failure-to-brake path. Existing close
        # runs after terminal braking/readback; preserve nonfinite values as text.
        def safe(value):
            if isinstance(value,float) and not math.isfinite(value):return repr(value)
            if isinstance(value,dict):return {k:safe(v) for k,v in value.items()}
            if isinstance(value,(list,tuple)):return [safe(v) for v in value]
            return value
        try:
            data=dict(first=self.geometry_first,first_failure=self.geometry_failure,last=self.geometry_latest,
                preparation=self.preparation.summary() if self.preparation else None)
            with (self.output/'f01-geometry.json').open('x',encoding='utf-8') as stream:
                json.dump(safe(data),stream,allow_nan=False,indent=2)
        except Exception as exc:self.cleanup_errors.append('F01_GEOMETRY_RECORD:'+str(exc))
        return super().close()

    def _endpoint_valid(self,proposal,estimate,selection,clock,detail):
        if self.prepared_route.config.get('resume_policy')=='pedestrian_one_shot_yield_v1':
            one=detail['pedestrian_stop']['path_departure'].get('one_shot',{})
            if one.get('pedestrian_yield_completed') is not self.pedestrian_yield_completed:
                raise ValueError('F01_ONE_SHOT_PEER_READBACK_LATCH_MISMATCH')
        if self.debug_observe and estimate.ego.speed_mps>self.prepared_route.config['speed_limit_mps']:
            self.debug_observe.violation('F01_SENSOR_SPEED_CAP',clock,dict(speed_mps=estimate.ego.speed_mps))
        if (not self.debug_observe and estimate.ego.speed_mps>self.prepared_route.config['speed_limit_mps'] or
                detail['target']['speed_mps']>self.prepared_route.config['requested_speed_mps']):raise ValueError('F01_SENSOR_OR_TARGET_SPEED_CAP')
        return super()._endpoint_valid(proposal,estimate,selection,clock,detail)

    def step(self,proposal,estimate,selection,clock,detail,**kwargs):
        result=super().step(proposal,estimate,selection,clock,detail,**kwargs)
        if result['normal_sensor_control']:
            self.trial_pending=(self.pedestrian_input,detail['pedestrian_stop'],detail['target'],asdict(proposal))
        return result

    def confirm_previous(self,clock):
        pending=self.trial_pending
        result=super().confirm_previous(clock)
        if result and pending is not None and result['reason'].startswith('NORMAL_SENSOR_'):
            row=self.endpoint_rows[-1]
            packet,proof,target,proposal=pending
            if (self.prepared_route.config.get('resume_policy')=='pedestrian_one_shot_yield_v1'
                    and proof['state']=='RESUME' and proof['released'] and not proof['held']
                    and not proof['fault'] and target['speed_mps']>0 and result['actual']['brake']<1.):
                if not self.pedestrian_yield_completed:
                    self._record(dict(event='F01_ONE_SHOT_YIELD_COMPLETED',clock=row['clock'],
                        readback_clock=result['readback_clock'],scope='PERSON_YIELD_ONLY_DEPTH_CONTRACTS_REMAIN'))
                self.pedestrian_yield_completed=True
            if self.debug_observe:
                packet,proof,target,proposal=pending
                self.debug_observe.confirmed_control=dict(clock=row['clock'],readback_clock=result['readback_clock'],
                    base_target_mps=proof['base_target']['speed_mps'],final_target_mps=target['speed_mps'],
                    reason=proof['reason'],held=proof['held'],proposal=proposal,actual=result['actual'],
                    features={e.feature:dict(status=e.status,reason=e.reason,objects=len(e.objects)) for e in packet.evidence})
                if self.resume20:
                    self.debug_observe.confirmed_control.update(state=proof['state'],released=proof['released'],
                        waiting_reason=proof['path_departure']['reason'],measurement_reason=proof['clearance']['reason'],
                        path_departure=proof['path_departure'],visible_distance_m=proof['clearance']['visible_distance_m'],
                        body_lateral_min_m=proof['clearance']['body_lateral_min_m'],
                        crossing_distance_m=self.prepared_route.config['crossing_s_m']-proof['progress_m'],
                        destination_remaining_m=self.route.length-proof['progress_m'])
            self.trial.observe(dict(clock=row['clock'],progress_m=self.route.length-row['gt_remaining_m'],
                sensor_progress_m=self.route.length-row['sensor_remaining_m'],
                sensor_speed_mps=row['sensor_speed_mps'],gt_speed_mps=row['gt_speed_mps']),*pending)
            if self.resume20:
                self.trial.departed |= self.geometry_latest['lateral_m']>=self.prepared_route.config['far_side_clear_lateral_m']+.4
                self.trial.destination |= bool(self.endpoint_completion.last and self.endpoint_completion.last['complete'])
                from .scenario_pedestrian_resume import follow_spectator
                follow_spectator(self,clock)
            self.trial_pending=None
            self._record(dict(event='F01_TRIAL_AFTER_READBACK',clock=row['clock'],evaluation=self.trial.summary()))
        return result

    def normal_stop_candidate(self):
        return super().normal_stop_candidate() and self.trial.summary()['complete']

    def emergency_stop(self,reason,clock=None):
        self.trial_pending=None
        if not reason.startswith('FINALIZATION:') and self.geometry_failure is None and self.geometry_latest is not None:
            self.geometry_failure={**self.geometry_latest,'status':'FAILED','failure':str(reason)}
        return super().emergency_stop(reason,clock)
