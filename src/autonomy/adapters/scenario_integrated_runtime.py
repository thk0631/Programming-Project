"""Integrated SR registration and environment actions. Never an Ego writer/ticker.

Signal setters/NPC triggers are scenario inputs, not sensor evidence. Actual
entry requires an explicit integrated approval and the existing sealed owner.
"""
import math
from dataclasses import asdict
from ..scenario_integrated import selected, WINDOW_S
from ..m3_urban_ego import project_static
from ..types import Point,Signal
from .scenario_pedestrian_trial import PedestrianTrialActuation


class SignalEnvironment:
    """Bounded owned signal changes; fresh readback on the SR owner's next tick.

    No freeze(): CARLA freeze changes all lights, beyond this local scope.
    A group/cycle that overrides a requested state causes a veto, not a retry.
    """
    expected={'465':(4,-1,20.292133),'461':(8,1,7.662141),'475':(7,1,13.769808)}
    def __init__(self,world,api,plan=None):
        self.world,self.api=world,api;self.lights={};self.saved={};self.pending=None
        self.target={};self.last_frame=None;self.rows=[];self.restoring=False;self.restored=False
        self.red_stop_since=None;self.green_requested=False
        self.plan=plan;self.proof={'world_id':world.id};self.unavailable=None

    def begin(self):
        if self.saved:raise RuntimeError('INTEGRATED_SIGNAL_SINGLE_USE')
        # Validate all actors/stops BEFORE mutating any light.
        for key,(road,lane,s) in self.expected.items():
            light=self.world.get_traffic_light_from_opendrive_id(key)
            if light is None or str(light.get_opendrive_id())!=key or not light.is_alive:
                raise ValueError('INTEGRATED_SIGNAL_ACTOR_BINDING:'+key)
            stops=light.get_stop_waypoints()
            if not any(w.road_id==road and w.lane_id==lane and abs(w.s-s)<.1 for w in stops):
                raise ValueError('INTEGRATED_SIGNAL_STOP_BINDING:'+key)
            if light.is_frozen():raise ValueError('INTEGRATED_SIGNAL_ALREADY_FROZEN:'+key)
            self.lights[key]=light
        if self.plan is not None:
            boxes=self.lights['461'].get_light_boxes()
            expected=self.plan.signal_plan.geometry[0].lamp_world_points
            if len(boxes)!=1:raise ValueError('INTEGRATED_461_LAMP_AMBIGUOUS')
            observed=[(v.x,v.y,v.z) for v in boxes[0].get_world_vertices(self.api.Transform())]
            if len(observed)!=len(expected) or any(min(math.dist(a,b) for b in observed)>.05 for a in expected):
                raise ValueError('INTEGRATED_461_HISTORICAL_LAMP_MISMATCH')
        elif getattr(self.world,'evidence_source',None)!='TEST_DOUBLE_NOT_CARLA':
            raise ValueError('INTEGRATED_REAL_LAMP_PLAN_REQUIRED')
        for key,light in self.lights.items():
            self.saved[key]=(light.get_state(),light.get_green_time(),light.get_yellow_time(),light.get_red_time())
        for state,g,y,r in self.saved.values():
            if any(not math.isfinite(v) or v<0 for v in (g,y,r)):
                self.saved.clear();raise ValueError('INTEGRATED_SIGNAL_INVALID_BASELINE_TIMING')
        self.pending=self.world.get_snapshot().frame
        for key,light in self.lights.items():
            self.target[key]=self.api.TrafficLightState.Red if key=='461' else self.api.TrafficLightState.Green
            light.set_green_time(WINDOW_S+30.);light.set_red_time(WINDOW_S+30.)
            light.set_state(self.target[key])

    def readback(self,clock):
        if not self.saved or self.pending is None:raise RuntimeError('INTEGRATED_SIGNAL_NOT_PREPARED')
        if clock.frame<=self.pending:raise RuntimeError('INTEGRATED_SIGNAL_READBACK_REQUIRES_NEXT_FRAME')
        if self.last_frame is not None and clock.frame<self.last_frame:raise RuntimeError('INTEGRATED_SIGNAL_FRAME_REGRESSION')
        if self.world.get_snapshot().frame!=clock.frame:raise RuntimeError('INTEGRATED_SIGNAL_SNAPSHOT_MISMATCH')
        for key,light in self.lights.items():
            if not light.is_alive or light.get_state()!=self.target[key]:
                raise RuntimeError('INTEGRATED_SIGNAL_STATE_VETO:'+key)
            if self.restoring:
                saved=self.saved[key]
                if any(abs(a-b)>1e-4 for a,b in zip((light.get_green_time(),light.get_yellow_time(),light.get_red_time()),saved[1:])):
                    raise RuntimeError('INTEGRATED_SIGNAL_RESTORE_TIMING:'+key)
        if self.world.get_snapshot().frame!=clock.frame:raise RuntimeError('INTEGRATED_SIGNAL_MIXED_READBACK')
        self.last_frame=clock.frame
        if self.restoring:self.restored=True
        if not self.rows or self.rows[-1]['target']!={k:str(v) for k,v in self.target.items()}:
            self.rows.append(dict(frame=clock.frame,target={k:str(v) for k,v in self.target.items()},
                role='ENVIRONMENT_READBACK_NOT_RGB_RECOGNITION',restored=self.restored))

    def after_control(self,clock,detail,sensor_speed):
        # Environment release follows the sensor-controlled RED stop. It never
        # sends a GREEN observation to the Controller.
        if self.green_requested:return
        signal=detail.get('route_signal',{}).get('effective',{})
        red=signal.get('relevant') is True and signal.get('state') in ('red', Signal.RED) and detail['target']['speed_mps']==0.
        if red and sensor_speed<=.2:
            if self.red_stop_since is None:self.red_stop_since=clock.timestamp_s
            if clock.timestamp_s-self.red_stop_since>=1.:
                self.lights['461'].set_state(self.api.TrafficLightState.Green)
                self.target['461']=self.api.TrafficLightState.Green
                self.pending=clock.frame;self.green_requested=True
        else:self.red_stop_since=None

    def restore(self):
        if not self.saved:return
        if self.restoring:raise RuntimeError('INTEGRATED_SIGNAL_RESTORE_SINGLE_USE')
        self.restoring=True;self.pending=self.world.get_snapshot().frame
        # Caller keeps the sole SR owner for one final readback. If server is
        # dead, restored remains False and must be reported NOT_VERIFIED.
        for key,light in self.lights.items():
            state,g,y,r=self.saved[key]
            light.set_green_time(g);light.set_yellow_time(y);light.set_red_time(r);light.set_state(state)
            self.target[key]=state

    def close(self):
        if self.unavailable:return dict(status='RESTORE_NOT_VERIFIED',error=self.unavailable)
        try:
            self.restore()
            return dict(status='PENDING_NEXT_FRAME',changed=bool(self.saved),tick_created=False)
        except Exception as exc:
            self.unavailable=str(exc);return dict(status='RESTORE_NOT_VERIFIED',error=str(exc))

    def confirm_restore(self):
        if not self.saved:return dict(status='NOT_REQUIRED',changed=False)
        if self.unavailable:return dict(status='RESTORE_NOT_VERIFIED',error=self.unavailable)
        from ..sensor_contract import SimulationClock
        try:
            snapshot=self.world.get_snapshot()
            self.readback(SimulationClock(snapshot.timestamp.elapsed_seconds,snapshot.frame))
            return dict(status='PASS' if self.restored else 'RESTORE_NOT_VERIFIED',rows=self.rows,changed=True)
        except Exception as exc:return dict(status='RESTORE_NOT_VERIFIED',error=str(exc),rows=self.rows)


class NpcSchedule:
    """Existing SR SpeedAction/FollowTrajectory parameters; no Ego control.

    These GT positions are only triggers for scene Actors, never request data.
    """
    def __init__(self,prepared,write):
        self.prepared,self.write=prepared,write;self.start=None;self.stage=-1
        self.ped_started=False;self.ped_ended=False;self.lead_ended=False
    def step(self,clock,progress,speed,walker_lateral):
        if self.start is None and progress>=88.:self.start=clock.timestamp_s
        if self.start is not None:
            elapsed=clock.timestamp_s-self.start
            stage=sum(elapsed>=t for t in (0.,4.,7.,12.))-1
            if stage>self.stage:self.write('projectLeadStage',stage+1);self.stage=stage
        if progress>116. and not self.lead_ended:
            self.write('projectLeadEnd',1);self.lead_ended=True
        c=self.prepared.config;distance=c['crossing_s_m']-progress
        if (not self.ped_started and c['trigger_distance_m'][0]<=distance<=c['trigger_distance_m'][1]
                and c['trigger_speed_mps'][0]<=speed<=c['trigger_speed_mps'][1]
                and c['trigger_ttc_s'][0]<=distance/max(speed,.01)<=c['trigger_ttc_s'][1]):
            self.write('projectF01Start',1);self.ped_started=True
        if self.ped_started and not self.ped_ended and walker_lateral>=c['lateral_end_m']-.15:
            self.write('projectF01End',1);self.ped_ended=True


class IntegratedActuation(PedestrianTrialActuation):
    def __init__(self,*args,environment,lead_actor,npc_schedule=None,**kwargs):
        self.environment,self.integrated_lead,self.npc_schedule=environment,lead_actor,npc_schedule
        self.integration_rows=[];self.integration_pending=None
        super().__init__(*args,**kwargs)
        if not selected(self.prepared_route):raise ValueError('INTEGRATED_EXPLICIT_RUNTIME_SCOPE')
    def _collect(self,clock):
        self.environment.readback(clock)
        truth,gt=super()._collect(clock)
        if self.npc_schedule:self.npc_schedule.step(clock,gt['sample']['progress_m'],gt['sample']['speed_mps'],gt['f01_walker']['lateral_m'])
        return truth,gt
    def _supervise(self,gt,*,settling=False):
        actor=self.integrated_lead;snapshot=self.world.get_snapshot()
        state=snapshot.find(actor.id)
        retired=not actor.is_alive and state is None and self.npc_schedule and self.npc_schedule.lead_ended
        if not retired:
            if not actor.is_alive or actor.get_world().id!=self.world.id or state is None:
                raise RuntimeError('INTEGRATED_NPC_LEAD_BINDING')
            from .scenario_intersection_scene import footprint_gap
            e=snapshot.find(self.ego_id)
            gap=footprint_gap(*[list({(v.x,v.y) for v in a.bounding_box.get_world_vertices(s.get_transform())})
                for a,s in ((self.ego,e),(actor,state))])
            if gap<2.:raise RuntimeError('INTEGRATED_LEAD_PHYSICAL_GAP')
        traffic={**gt['traffic'],'other_vehicles':[i for i in gt['traffic']['other_vehicles'] if i!=actor.id]}
        light=self.ego.get_traffic_light() if traffic['relevant_signal'] else None
        if light is not None and str(light.get_opendrive_id()) in ('465','475'):
            # readback above verified GREEN; environment-only, never RGB credit.
            traffic['expected_prepared_turn_signal']=True
        return super()._supervise({**gt,'traffic':traffic},settling=settling)
    def step(self,proposal,estimate,selection,clock,detail,**kw):
        self.integrated_detail=detail
        result=super().step(proposal,estimate,selection,clock,detail,**kw)
        if result['normal_sensor_control']:
            # Scene transition is issued before the sole owner's next tick;
            # current control used RGB RED and remains stopped this cycle.
            self.environment.after_control(clock,detail,estimate.ego.speed_mps)
            self.integration_pending=dict(clock=asdict(clock),request_id=self.phase_contract.request_id,
                progress_m=detail['prepared_route']['progress_m'],road_id=detail['prepared_turn']['road_id'],
                sensor_speed_mps=estimate.ego.speed_mps,target=detail['target'],signal=detail['route_signal'],
                lead_observed=selection is not None and selection.observation.exists and selection.observation.stamp.valid,
                pedestrian_state=detail['pedestrian_stop']['state'],proposal=asdict(proposal))
        return result

    def confirm_previous(self,clock):
        pending=self.integration_pending
        result=super().confirm_previous(clock)
        if result and pending is not None and result['reason'].startswith('NORMAL_SENSOR_'):
            self.integration_pending=None
            row=dict(event='INTEGRATED_CONTROL_AFTER_READBACK_AND_END_ACK',**pending,
                readback_clock=result['readback_clock'],one_shot=self.pedestrian_yield_completed,
                evidence='SENSOR_CONTROL_WITH_APPLY_READBACK_ACK_NOT_ENVIRONMENT_RECOGNITION')
            self.integration_rows.append(row);self._record(row)
        return result



def create_session(*,root,session_id,world,current_world,ego,lead,pedestrian,output,
                   sensor_factory,peer,phase,carla_api,exclusive_writer_check,stop_scenario,
                   plan,environment,npc_schedule=None):
    from ..scenario_endpoint import require_offline
    from .scenario_session import ScenarioSession
    from .scenario_actuation import ActuationCriteria
    from .scenario_live3_authority import criteria_for
    require_offline(world,phase);plan.verify_integrity();p=plan.prepared
    if (not selected(p) or peer.turn_plan is not plan or peer.signal_plan is not plan.signal_plan
            or peer.binding!=phase.binding or peer.phase_contract is not phase
            or session_id!=phase.binding.session_id or ego.id!=phase.binding.ego_id
            or sensor_factory.endpoint_binding!=p.binding):raise ValueError('INTEGRATED_RUNTIME_BINDING')
    def boundary(w,a,folder,validate):
        result=IntegratedActuation(w,a,None,p,folder/'endpoint',pedestrian=pedestrian,
            environment=environment,lead_actor=lead,npc_schedule=npc_schedule,
            carla_api=carla_api,session_id=session_id,validate_session=lambda actor:validate(),
            exclusive_writer_check=exclusive_writer_check,signal_plan=plan.signal_plan,turn_plan=plan,
            criteria=ActuationCriteria(**criteria_for(p.binding.profile)),enabled=True,phase_contract=phase)
        try:result.arm(session_id)
        except BaseException:result.close();raise
        return result
    return ScenarioSession(session_id,world,current_world,root,output,sensor_factory,
        expected_ego_id=ego.id,live_boundary_factory=boundary,actuation_approved=True,
        requested_speed_mps=20/3.6,follow_complete=stop_scenario,backend='offline_remote',
        offline_backend_factory=lambda *a:peer,time_contract='sr_step_bound_v1',phase_contract=phase,
        phase_brake_profile=p.binding.profile,prepared_route=p,signal_plan=plan.signal_plan,turn_plan=plan)


def configure_xosc(tree,plan):
    """Reuse official NPC speed/trajectory actions, never Ego story actions."""
    import xml.etree.ElementTree as ET
    from types import SimpleNamespace
    from .scenario_moving_lead_runtime import configure_moving_lead_xosc
    from .scenario_pedestrian_trial import configure_xosc as pedestrian_xosc
    plan.verify_integrity();p=plan.prepared
    if not selected(p):raise ValueError('INTEGRATED_XOSC_SCOPE')
    def pose(s):
        q=p.route.at(s);j=project_static(p.route,q).segment;heading=plan.document['route'][j]['yaw_rad']
        return dict(x=str(q.x_m),y=str(-q.y_m),z='.5',h=str(-heading))
    for name,s in (('hero',0.),('lead',103.)):
        node=tree.find(f".//Init/Actions/Private[@entityRef='{name}']//TeleportAction/Position/WorldPosition")
        if node is None:raise ValueError('INTEGRATED_XOSC_ACTOR:'+name)
        node.attrib.update(pose(s))
    configure_moving_lead_xosc(tree,SimpleNamespace(config={'stages':[
        dict(after_follow_active_s=t,speed_mps=v) for t,v in ((0.,2.),(4.,.5),(7.,0.),(12.,1.5))]}))
    declarations=tree.find('ParameterDeclarations')
    declarations.find("ParameterDeclaration[@name='projectMovingLeadActive']").set('name','projectLeadStage')
    ET.SubElement(declarations,'ParameterDeclaration',name='projectLeadEnd',parameterType='integer',value='0')
    maneuver=tree.find('.//Story/Act/ManeuverGroup/Maneuver')
    events=maneuver.findall('Event')
    for i,event in enumerate(events):
        condition=event.find('.//Condition');condition.set('delay','0')
        node=condition.find('ByValueCondition/ParameterCondition')
        node.set('parameterRef','projectLeadStage');node.set('value',str(i+1))
    route_action=ET.Element('Action',name='IntegratedLeadRoad7Route')
    events[0].insert(1,route_action)
    routing=ET.SubElement(ET.SubElement(route_action,'PrivateAction'),'RoutingAction')
    follow=ET.SubElement(routing,'FollowTrajectoryAction')
    trajectory=ET.SubElement(follow,'Trajectory',name='Road7StraightOnly',closed='false')
    ET.SubElement(trajectory,'ParameterDeclarations');poly=ET.SubElement(ET.SubElement(trajectory,'Shape'),'Polyline')
    for t,s in ((1.,105.),(16.,134.)):
        ET.SubElement(ET.SubElement(ET.SubElement(poly,'Vertex',time=str(t)),'Position'),'WorldPosition',**pose(s))
    ET.SubElement(ET.SubElement(follow,'TimeReference'),'None');ET.SubElement(follow,'TrajectoryFollowingMode',followingMode='position')
    # Explicit scenario removal ends this straight-only demonstration. The
    # free path must subsequently be measured; deletion is not a CLEAR input.
    event=ET.SubElement(maneuver,'Event',name='IntegratedLeadRetire',priority='overwrite')
    entity=ET.SubElement(ET.SubElement(ET.SubElement(event,'Action',name='RetireRoad7Lead'),'GlobalAction'),'EntityAction',entityRef='lead')
    ET.SubElement(entity,'DeleteEntityAction')
    condition=ET.SubElement(ET.SubElement(ET.SubElement(event,'StartTrigger'),'ConditionGroup'),'Condition',name='Road7LeadFinished',delay='0',conditionEdge='rising')
    ET.SubElement(ET.SubElement(condition,'ByValueCondition'),'ParameterCondition',parameterRef='projectLeadEnd',value='1',rule='equalTo')
    pedestrian_xosc(tree,p,observation=True)
    if tree.findall(".//Actors/EntityRef[@entityRef='hero']"):raise ValueError('INTEGRATED_SECOND_EGO_WRITER')


def verify_live_map(world,api,plan):
    """Read-only static map binding; no dynamic visibility or RGB success claim."""
    import hashlib
    roadmap=world.get_map();rows=[]
    digest=hashlib.sha256(roadmap.to_opendrive().encode()).hexdigest()
    if roadmap.name.split('/')[-1]!='Town02' or digest!=plan.document['xodr_sha256']:
        raise ValueError('INTEGRATED_LIVE_MAP_HASH')
    for p in plan.document['route']:
        w=roadmap.get_waypoint_xodr(p['road_id'],p['lane_id'],p['s'])
        if w is None or math.dist((w.transform.location.x,-w.transform.location.y),(p['x_m'],p['y_m']))>.1:
            raise ValueError('INTEGRATED_LIVE_WAYPOINT_BINDING')
        rows.append([w.road_id,w.lane_id,w.s])
    return dict(world_id=world.id,map_sha256=digest,points=rows,actual_visibility='NOT_VERIFIED',
        signal_461='RGB_REQUIRED',signals_465_475='ENVIRONMENT_GREEN_READBACK_REQUIRED')
