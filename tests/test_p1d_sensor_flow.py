"""P1D official factories end to end; only external APIs/measurements are doubled.

Positions are prescribed on the saved route, NOT a vehicle dynamics simulation.
Signal installation/ROI and monitor placement are synthetic, never actual proof.
"""
from dataclasses import asdict, replace
import json
import math
import os
from pathlib import Path
import shutil
import tempfile
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch

import test_scenario_actuation as act
import test_scenario_hook as sensors
import test_p1c_sensor_flow as common
import test_scenario_turns as turns
import test_scenario_prepared_endpoint as endpoint
from test_m2_localization import measurements
from autonomy.scenario_turns import load_turn_plan
from autonomy.scenario_signal import PreparedSignalPlan, PROFILE as SIGNAL
from autonomy.m3_raw import FrontSensorConfig, SensorMount, RgbSpec
from autonomy.m3_signal import ColorPolicy
from autonomy.m3_urban_ego import project_static
from autonomy.adapters.scenario_endpoint_runtime import prepared_endpoint_sensors, create_prepared_endpoint_session
from autonomy.adapters.scenario_bridge import create_prepared_turn_bridge
from autonomy.sensor_contract import SimulationClock
from autonomy.types import Point, EgoState, Stamp, Source, Signal

ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=[]


def plan_spec(direction, session):
    p=turns.make_plan(direction, signals=True)
    camera=replace(p.signal_plan.camera, sensor_id=session+'-rgb', reference=session+'-camera',
        parent_ego_reference=session+'-hero', spec=RgbSpec(1280,720,90.))
    return dict(profile=p.profile, monitor=p.prepared.stationary_actor, camera=asdict(camera),
        policy=asdict(p.signal_plan.policy), front_m=2.44,
        signals=[dict(identity=g.identity,activate_s=g.activate_s,stop_s=g.stop_s,
            target=dict(road=g.road_id,lane=g.lane_id,lamp_world_points=g.lamp_world_points,
                stop_world=g.stop_world)) for g in p.signal_plan.geometry])


def restore_plan(wire):
    """Independent JSON process input -> existing official plan constructors."""
    d=json.loads(wire)
    p=load_turn_plan(ROOT,profile=d['profile'],stationary_actor=d['monitor'])
    c=d['camera'];m=c.pop('mounting');spec=c.pop('spec')
    camera=FrontSensorConfig(**c,mounting=SensorMount(tuple(m['translation_m']),tuple(m['rotation_deg'])),spec=RgbSpec(**spec))
    policy=d['policy'];policy['bands']=tuple((Signal(s),lo,hi) for s,lo,hi in policy['bands'])
    sp=PreparedSignalPlan(profile=SIGNAL,route=p.route,route_points=p.document['route'],bindings=d['signals'],
        camera=camera,policy=ColorPolicy(**policy),front_m=d['front_m'])
    return load_turn_plan(ROOT,profile=d['profile'],stationary_actor=d['monitor'],signal_plan=sp)


class Scene(act.World):
    evidence_source='TEST_DOUBLE_NOT_CARLA'
    spawn_actor=common.Scene.spawn_actor
    get_blueprint_library=common.Scene.get_blueprint_library
    get_actor=common.Scene.get_actor
    get_snapshot=common.Scene.get_snapshot

    def __init__(self,plan,world_id=17,ego_id=112,base=117):
        super().__init__();self.id=world_id;self.ego.id=ego_id;self.lead.id=ego_id+1
        self.plan=plan;self.base=base;self.bad=None;self.actors={};self.frame=19
        self.progress=0.;self.color=Signal.RED;self.ticks=0;self.bad_lane=False
        for actor,point in ((self.ego,plan.prepared.start),(self.lead,plan.prepared.stationary_actor)):
            actor.x=point['x_m'];actor.y=-point['y_m'];actor.yaw=point['yaw_rad']
            def pose(a=actor):
                t=act.transform(a.x,a.y);t.rotation.yaw=-math.degrees(a.yaw)
                t.get_forward_vector=lambda:NS(x=math.cos(a.yaw),y=-math.sin(a.yaw),z=0.)
                return t
            actor.get_transform=pose
            local=[NS(x=x,y=y,z=z) for x in (-2.45,2.44) for y in (-.92,.92) for z in (0.,1.49)]
            def vertices(t,local=local):
                a=math.radians(t.rotation.yaw);c,s=math.cos(a),math.sin(a)
                return [NS(x=t.location.x+c*v.x-s*v.y,y=t.location.y+s*v.x+c*v.y,z=v.z) for v in local]
            actor.bounding_box=NS(get_world_vertices=vertices,get_local_vertices=lambda local=local:local)
        def light():
            e=EgoState(Point(self.ego.x,-self.ego.y),self.ego.speed,self.ego.yaw,Stamp(Source.GROUND_TRUTH,self.frame*.05,self.frame,True))
            front=plan.signal_plan.front(e).s
            g=next((g for g in plan.signal_plan.geometry if g.activate_s<=front<=g.stop_s+.5),None)
            return NS(get_opendrive_id=lambda:g.identity) if g else None
        self.ego.get_traffic_light=light
        self.ego.is_at_traffic_light=lambda:light() is not None

    def get_map(self):
        def waypoint(v,**kw):
            p=project_static(self.plan.route,Point(v.x,-v.y));r=self.plan.document['route'][p.segment]
            return NS(road_id=999 if self.bad_lane else r['road_id'],lane_id=r['lane_id'],junction_id=r['junction_id'],
                is_junction=r['is_junction'],lane_width=r['lane_width_m'],s=r['s'],lane_type='Driving')
        return NS(name='Town02',to_opendrive=sensors.World().get_map().to_opendrive,get_waypoint=waypoint)

    def tick(self,**kw):self.frame+=1;self.ticks+=1;return self.frame

    def position(self,s):
        p=self.plan.route.at(s);q=project_static(self.plan.route,p)
        self.ego.speed=math.hypot(p.x_m-self.ego.x,p.y_m+self.ego.y)/.05
        self.progress=s;self.ego.x=p.x_m;self.ego.y=-p.y_m
        self.ego.yaw=math.remainder(self.plan.document['route'][q.segment]['yaw_rad'],2*math.pi)

    def emit(self):
        c=SimulationClock(self.frame*.05,self.frame);p=Point(self.ego.x,-self.ego.y)
        g,i=measurements(c.frame,c.timestamp_s,p,self.ego.yaw)
        sp=self.plan.signal_plan;e=EgoState(p,self.ego.speed,self.ego.yaw,Stamp(Source.DERIVED,c.timestamp_s,c.frame,True))
        front=sp.front(e).s;active=next((x for x in sp.geometry if x.activate_s<=front<=x.stop_s+.5),None)
        roi=sp.roi(active,e) if active else None
        pixel={Signal.RED:b'\0\0\xff\xff',Signal.GREEN:b'\0\xff\0\xff',Signal.UNKNOWN:b'\0\0\0\xff'}[self.color]
        payload=bytearray(1280*720*4)
        if roi:
            line=pixel*(roi[2]-roi[0])
            for y in range(roi[1],roi[3]):payload[(y*1280+roi[0])*4:(y*1280+roi[2])*4]=line
        class Radar(list):pass
        radar=Radar();radar.frame=c.frame;radar.timestamp=c.timestamp_s
        for s in self.sensors:
            if not s.is_alive or not hasattr(s,'callback') or s.type_id.endswith('collision'):continue
            if s.type_id.endswith('gnss'):v=NS(frame=c.frame,timestamp=c.timestamp_s,latitude=g.latitude_deg,longitude=g.longitude_deg,altitude=g.altitude_m)
            elif s.type_id.endswith('imu'):v=NS(frame=c.frame,timestamp=c.timestamp_s,compass=i.compass_rad,accelerometer=NS(x=0.,y=0.,z=9.81),gyroscope=NS(x=0.,y=0.,z=0.))
            elif s.type_id.endswith('rgb'):v=NS(frame=c.frame,timestamp=c.timestamp_s,width=1280,height=720,fov=90.,raw_data=bytes(payload))
            else:v=radar
            s.callback(v)


class Rig:
    def __init__(self,direction='LEFT',session='offline-p1d-left',world_id=17,ego_id=112,base=117,bad=None,
                 plan_wire=None,plan_loader=restore_plan):
        self.tmp=tempfile.TemporaryDirectory();self.out=Path(self.tmp.name);self.closed=False
        self.direction=direction;self.session_id=session;self.worker_stops=0;self.stops=[]
        self.wire=json.dumps(plan_spec(direction,session)) if plan_wire is None else plan_wire
        self.plan=plan_loader(self.wire);self.core_plan=plan_loader(self.wire)
        self.raw=Scene(self.plan,world_id,ego_id,base);self.raw.bad=bad
        self.binding=endpoint.ScenarioBinding(session,session,world_id,ego_id,self.plan.prepared.binding.config_sha256)
        self.clock=endpoint.SteadyDouble();self.clock.value=0.
        self.pg=endpoint.PhaseGuard(self.clock,offline_only=True);self.cg=endpoint.PhaseGuard(self.clock,offline_only=True)
        self.cg.bind_session_deadline(40.)
        self.phase=endpoint.PhaseContract(self.binding,self.pg,endpoint.OfflinePhaseLink(endpoint.RemotePhase(self.binding,self.cg)),offline_only=True)
        self.world=endpoint.PacedWorld(self.raw,self.out,NS(request=lambda fn:(fn(),{'test_double':True})),phase_contract=self.phase)
        self.bus=endpoint.Bus();api=self.bus.api()
        self.pio=endpoint.create_scenario_io(self.binding,'peer',self.pg,_test_api=api)
        self.cio=endpoint.create_scenario_io(self.binding,'core',self.cg,_test_api=api)
        self.core=endpoint.ScenarioDdsCore(self.binding,create_prepared_turn_bridge(self.core_plan),self.cio,time_contract='sr_step_bound_v1')
        for obj in (self.pg,self.cg,self.pio,self.cio):endpoint.manual_start(obj)
        self.process=NS(exit=None)
        def stop():self.worker_stops+=1;self.core.close();self.process.exit=0
        def spawn(s,w,t):self.core.start();return endpoint.WorkerHandle(s,w,t,lambda:True,lambda:self.process.exit,stop,lambda _:self.process.exit)
        worker=endpoint.OwnedScenarioWorker(session,'offline-core',spawn,close_timeout_s=.2)
        self.peer=endpoint.ScenarioDdsPeer(self.binding,self.pio,worker,time_contract='sr_step_bound_v1',turn_plan=self.plan,signal_plan=self.plan.signal_plan)
        def pump(_):
            self.pio.pump_once();self.cio.pump_once();self.core.process_once()
            self.clock.advance(.00001);self.cio.pump_once();self.pio.pump_once()
        self.pio.wait=pump
        self.factory=prepared_endpoint_sensors(profile=self.plan.profile,root=ROOT,session_id=session,
            carla_api=common.API,backend=common.Backend(),signal_plan=self.plan.signal_plan,turn_plan=self.plan)
        try:
            self.session=create_prepared_endpoint_session(profile=self.plan.profile,root=ROOT,session_id=session,
                world=self.world,current_world=lambda:self.world,ego=self.raw.ego,stationary_actor=self.raw.lead,
                output=self.out/'session',sensor_factory=self.factory,peer=self.peer,phase=self.phase,carla_api=common.API,
                exclusive_writer_check=lambda:True,stop_scenario=lambda:self.stops.append(True),signal_plan=self.plan.signal_plan,turn_plan=self.plan)
            self.loop=self.session.claim(self.raw.ego);self.boundary=self.loop.boundary
            for _ in range(45):
                self.cycle()
                if self.loop.termination.request or self.boundary.normal_requests:break
        except BaseException:
            self.close();raise

    def now(self):return SimulationClock(self.raw.frame*.05,self.raw.frame)

    def cycle(self,s=None,color=None):
        self.raw.position(self.raw.progress if s is None else s)
        if color is not None:self.raw.color=color
        if self.loop.lease:self.raw.emit()
        command=self.loop.step();self.world.tick();self.boundary.confirm_previous(self.now())
        return command

    def close(self):
        if self.closed:return
        self.closed=True
        self.cleanup=self.loop.close() if hasattr(self,'loop') else None
        self.peer.close();self.core.close();self.world.close()
        if os.environ.get('P1D_FLOW_EVIDENCE'):
            dest=Path(os.environ['P1D_FLOW_EVIDENCE'])/(self.session_id+'-world-'+str(self.raw.id))
            shutil.copytree(self.out,dest)
            (dest/'fixture-input.json').write_text(self.wire,encoding='utf8')
            (dest/'cleanup.json').write_text(json.dumps(self.cleanup,default=str,indent=2),encoding='utf8')
        self.tmp.cleanup()


class FlowTests(unittest.TestCase):
    def test_signal_wait_within_profile_window_does_not_exhaust_collector(self):
        r=Rig('LEFT','offline-finite-signal-wait')
        try:
            start=r.now().timestamp_s
            while r.now().timestamp_s-start<26.:
                c=r.cycle(color=Signal.RED)
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                self.assertEqual((0.,1.),(c.throttle,c.brake))
            self.assertFalse(r.boundary.normal_stop_candidate())
            self.assertEqual(0.,r.cycle(color=Signal.UNKNOWN).throttle)
            self.assertEqual(0.,r.cycle(color=Signal.GREEN).throttle)
            self.assertGreater(r.cycle(color=Signal.GREEN).throttle,0.)
            self.assertLess(r.now().timestamp_s-start,r.plan.prepared.config['window_s'])
            self.assertEqual(r.boundary.normal_requests*3,len(r.phase.link.records))
        finally:r.close()

    def assert_fault_no_more_steps(self,r,n):
        self.assertIsNotNone(r.loop.termination.request)
        self.assertTrue(r.pg.fault.is_set())
        self.assertEqual(n,len(r.core.endpoint.step_counts))
        for _ in range(2):self.assertEqual(0.,r.loop.step().throttle)
        self.assertEqual(n,len(r.core.endpoint.step_counts))
        self.assertFalse(r.boundary.normal_stop_candidate())

    def test_reused_numeric_ids_old_packet_rejected(self):
        for kind in ('world','session'):
            with self.subTest(kind=kind):
                name='offline-reuse-'+kind
                old=Rig('RIGHT',name,world_id=81)
                try:
                    old.raw.emit();rows=[old.loop.lease.front_queue.get_nowait() for _ in range(2)]
                    old_rgb=next(v for k,v in rows if k=='rgb')
                    old_identity=old.loop.lease.sensor_identity
                finally:old.close()
                r=Rig('RIGHT',name if kind=='world' else name+'-new',world_id=91 if kind=='world' else 81)
                try:
                    self.assertNotEqual(old_identity,r.loop.lease.sensor_identity)
                    self.assertEqual(old_rgb.binding.actor_id,r.loop.lease.sensor_bindings['rgb'].actor_id)
                    r.raw.emit();q=r.loop.lease.front_queue
                    rows=[q.get_nowait() for _ in range(2)]
                    for k,v in rows:q.put_nowait((k,old_rgb if k=='rgb' else v))
                    n=len(r.core.endpoint.step_counts);r.loop.step();self.assert_fault_no_more_steps(r,n)
                finally:r.close()

    def test_owner_and_packet_failures_latch_before_core(self):
        for kind in ('parent','world','session','type','source','stale','duplicate'):
            with self.subTest(kind=kind):
                r=Rig('LEFT','offline-invalid-'+kind)
                try:
                    r.raw.emit();lease=r.loop.lease
                    sensor=next(s for s in lease.owned if s.type_id.endswith('radar'))
                    if kind=='parent':sensor.parent=r.raw.lead
                    elif kind=='world':sensor.get_world=lambda:NS(id=999)
                    elif kind=='session':lease.session_id+='-changed'
                    elif kind=='type':sensor.type_id='sensor.camera.depth'
                    else:
                        rows=[lease.front_queue.get_nowait() for _ in range(2)]
                        for k,v in rows:
                            if k=='rgb':
                                stamp=replace(v.packet.stamp,**({'source':Source.GROUND_TRUTH} if kind=='source' else
                                    {'frame':v.packet.stamp.frame-1,'timestamp_s':v.packet.stamp.timestamp_s-.05} if kind=='stale' else {}))
                                v=replace(v,packet=replace(v.packet,stamp=stamp))
                            lease.front_queue.put_nowait((k,v))
                            if k=='rgb' and kind=='duplicate':lease.front_queue.put_nowait((k,v))
                    n=len(r.core.endpoint.step_counts);r.loop.step();self.assert_fault_no_more_steps(r,n)
                finally:r.close()

    def test_partial_creation_or_listen_failure_cleans_only_owned(self):
        for kind in ('parent','duplicate','dead','world','type','listen'):
            with self.subTest(kind=kind):
                worlds=[];spawn=Scene.spawn_actor
                def fail(w,bp,mount,attach_to):
                    if w not in worlds:worlds.append(w)
                    s=spawn(w,bp,mount,attach_to)
                    if bp.name.endswith('radar'):
                        if kind=='parent':s.parent=w.lead
                        elif kind=='duplicate':s.id=w.sensors[-2].id
                        elif kind=='dead':s.is_alive=False
                        elif kind=='world':s.get_world=lambda:NS(id=w.id+1)
                        elif kind=='type':s.type_id='sensor.camera.depth'
                        else:
                            def listen(_):raise RuntimeError('EXTERNAL_LISTEN_FAILURE')
                            s.listen=listen
                    return s
                with patch.object(Scene,'spawn_actor',fail),self.assertRaises((ValueError,RuntimeError)):
                    Rig('RIGHT','offline-partial-'+kind)
                self.assertEqual(1,len(worlds));w=worlds[0]
                self.assertTrue(all(not s.is_alive for s in w.sensors))
                self.assertTrue(w.ego.is_alive and w.lead.is_alive)

    def test_readback_missing_or_mismatch_never_credits_ack_or_resumes(self):
        for missing in (False,True):
            with self.subTest(missing=missing):
                r=Rig('RIGHT','offline-readback-'+str(missing))
                try:
                    r.raw.emit();r.loop.step();r.world.tick()
                    n=len(r.core.endpoint.step_counts);acks=len(r.phase.link.records);confirmed=r.boundary.normal_confirmations
                    effect={'side_effect':RuntimeError('EXTERNAL_READBACK_UNAVAILABLE')} if missing else {
                        'return_value':common.API.VehicleControl(throttle=.7,brake=0.,steer=0.)}
                    with patch.object(r.raw.ego,'get_control',**effect):r.loop.step()
                    self.assertEqual(acks,len(r.phase.link.records))
                    self.assertEqual(confirmed,r.boundary.normal_confirmations)
                    self.assertTrue(r.boundary.readback_errors)
                    self.assert_fault_no_more_steps(r,n)
                finally:r.close()

    def test_monitor_footprint_keeps_two_metre_veto_and_body_corridor(self):
        from autonomy.adapters.m3_detector_adapter import M3DetectorAdapter
        r=Rig('RIGHT','offline-monitor-geometry')
        try:
            r.raw.position(22.)
            _,gt=r.boundary._collect(r.now())
            self.assertLess(gt['gap']['longitudinal_gt_gap_m'],2.)
            self.assertGreater(gt['gap']['monitor_footprint_gap_m'],60.)
            # Axis measurement is preserved; no lower threshold or fake lead.
            self.assertEqual(2.,r.boundary.criteria.minimum_safe_gap_m)
            self.assertNotIn('APPROVED_GT_MINIMUM_GAP_GUARD',r.boundary._supervise(gt))
            for gap in (1.9,2.1):
                e=r.raw.ego;l=r.raw.lead;l.yaw=e.yaw
                l.x=e.x+(4.89+gap)*math.cos(e.yaw);l.y=e.y-(4.89+gap)*math.sin(e.yaw)
                _,gt=r.boundary._collect(r.now())
                self.assertAlmostEqual(gap,gt['gap']['monitor_footprint_gap_m'])
                self.assertEqual(gap<2.,'APPROVED_GT_MINIMUM_GAP_GUARD' in r.boundary._supervise(gt))
            r.raw.bad_lane=True
            with self.assertRaisesRegex(ValueError,'TURN_BODY_LANE_NOT_APPROVED'):r.boundary._collect(r.now())
        finally:r.close()

    def test_plan_mutated_after_factory_and_during_execution_rejected(self):
        p=restore_plan(json.dumps(plan_spec('RIGHT','offline-mutable')))
        factory=prepared_endpoint_sensors(profile=p.profile,root=ROOT,session_id='offline-mutable',
            carla_api=common.API,backend=common.Backend(),signal_plan=p.signal_plan,turn_plan=p)
        p.document['route'][0]['lane_id']=999
        with self.assertRaisesRegex(ValueError,'TURN_PLAN_CONTENT_CHANGED'):factory(None,None,None)
        r=Rig('RIGHT','offline-plan-runtime')
        try:
            r.core_plan.caps=tuple(99. for _ in r.core_plan.caps)
            calls=[];c=r.core.endpoint.core.follow.controller;step=c.step
            c.step=lambda *a,**k:(calls.append(True),step(*a,**k))[1]
            r.raw.emit();r.loop.step()
            self.assertTrue(r.pg.fault.is_set());self.assertEqual([],calls)
            self.assertEqual(1,r.boundary.normal_requests)
        finally:r.close()

    def complete(self,direction):
        r=Rig(direction,'offline-complete-'+direction.lower())
        try:
            self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            lease=r.loop.lease
            self.assertIsNot(r.plan.signal_plan,r.core_plan.signal_plan)
            self.assertEqual(r.plan.binding,r.core_plan.binding)
            self.assertEqual(str(r.raw.ego.id),lease.front.camera.parent_ego_reference)
            self.assertEqual(str(r.raw.ego.id),lease.front.radar.parent_ego_reference)
            self.assertEqual(r.session_id+'-hero',r.plan.signal_plan.camera.parent_ego_reference)
            events=[];curved=[];seen_roads=set()
            controller=r.core.endpoint.core.follow.controller;original=controller.step;calls=[]
            def traced(ego,target,dt):
                calls.append((ego.stamp.frame,asdict(target)))
                return original(ego,target,dt)
            controller.step=traced
            def cycle(s=None,color=None):
                command=r.cycle(s,color)
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                row=r.plan.proof(r.core.endpoint.core.follow.world.ego,r.now().__class__((r.raw.frame-1)*.05,r.raw.frame-1))
                seen_roads.add(row['road_id'])
                target=calls[-1][1]
                if 'curvature_limit' in target['reasons']:
                    curved.append(dict(progress_m=row['progress_m'],cap_mps=row['curve_cap_mps'],steer=command.steer))
                    self.assertLessEqual(target['speed_mps'],row['curve_cap_mps']+1e-9)
                return command
            def signal_stop(name):
                for _ in range(21):
                    c=cycle(color=Signal.RED);self.assertEqual((0.,1.),(c.throttle,c.brake))
                    self.assertFalse(r.boundary.normal_stop_candidate())
                c=cycle(color=Signal.UNKNOWN);self.assertEqual(0.,c.throttle)
                c=cycle(color=Signal.GREEN);self.assertEqual(0.,c.throttle)
                first=r.raw.frame-1
                c=cycle(color=Signal.GREEN);self.assertGreater(c.throttle,0.)
                events.append(dict(signal=name,red_hold_s=1.,unknown_hold=True,green1_hold=True,
                    green_frames=[first,r.raw.frame-1],released=True))
            signal_stop('fixture-A')
            # Continuous prescribed sensor positions. Commands do not integrate
            # vehicle dynamics; speed/cap/steer are only observed and checked.
            stop_b=r.plan.signal_plan.geometry[1].stop_s-r.plan.signal_plan.front_m-1.
            while r.raw.progress<stop_b:cycle(min(stop_b,r.raw.progress+.25),Signal.GREEN)
            signal_stop('fixture-B')
            while r.raw.progress<r.plan.route.length-.2:
                cycle(min(r.plan.route.length-.2,r.raw.progress+.25),Signal.GREEN)
            for _ in range(24):
                if r.boundary.normal_stop_candidate():break
                cycle()
            self.assertTrue(r.boundary.normal_stop_candidate(),r.boundary.endpoint_completion.last)
            self.assertTrue(curved)
            sign=1 if direction=='LEFT' else -1
            self.assertTrue(any(x['steer']*sign>0 for x in curved))
            self.assertEqual({p['road_id'] for p in r.plan.document['route']},seen_roads)
            n=r.boundary.normal_requests
            self.assertEqual(n,r.boundary.normal_confirmations)
            self.assertEqual([1]*n,list(r.core.endpoint.step_counts.values()))
            self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
            self.assertEqual(n-1,len(calls)) # tracing starts after bootstrap request
            self.assertEqual(n*3,len(r.phase.link.records))
            self.assertAlmostEqual(1.,r.boundary.endpoint_completion.last['hold']['duration_s'])
            self.assertAlmostEqual(.2,r.boundary.endpoint_completion.last['gt_remaining_m'],places=6)
            r.loop.step();self.assertIsNone(r.loop.termination.result)
            r.world.tick();r.loop.step()
            self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.loop.termination.result['status'])
            self.assertTrue(r.loop.termination.result['brake_confirmed'])
            self.assertEqual(n,r.boundary.normal_requests)
            self.assertFalse(r.pg.fault.is_set(),r.pg.reason)
            evidence=dict(direction=direction,scope='SYNTHETIC_EXTERNALS_NOT_ACTUAL',route_points=len(r.plan.route.points),
                route_length_m=r.plan.route.length,roads=sorted(seen_roads),binding=asdict(r.plan.binding),
                independent_core_plan=True,normal_requests=n,steps=sum(r.core.endpoint.step_counts.values()),
                consumes=sum(r.peer.tracker.consumed.values()),applies=n,readbacks=r.boundary.normal_confirmations,
                acks=len(r.phase.link.records),signals=events,curve_samples=curved,
                sensor_binding=lease.signal_runtime_binding,callbacks=lease.callbacks,
                endpoint=r.boundary.endpoint_completion.last,termination=r.loop.termination.result)
        finally:r.close()
        self.assertEqual([],r.cleanup['sensors']['errors'])
        self.assertTrue(all(not s.is_alive for s in r.raw.sensors))
        self.assertTrue(r.raw.ego.is_alive and r.raw.lead.is_alive)
        self.assertEqual(1,r.worker_stops)
        counts={k:v['count'] for k,v in lease.callbacks.items()}
        for sensor in lease.owned:sensor.callback(None)
        self.assertEqual(counts,{k:v['count'] for k,v in lease.callbacks.items()})
        evidence.update(cleanup='OWN_SENSORS_ONLY_PASS',worker_stops=r.worker_stops,late_callbacks_ignored=True)
        EVIDENCE.append(evidence)

    def test_left_complete(self):self.complete('LEFT')

    def test_right_complete(self):self.complete('RIGHT')

    def test_mutated_selected_turn_content_rejected_before_factory_or_core(self):
        for label in ('document','caps','endpoint','signal'):
            with self.subTest(label=label):
                p=restore_plan(json.dumps(plan_spec('LEFT','offline-plan')))
                if label=='document':p.document['route'][0]['x_m']+=1.
                elif label=='caps':p.caps=tuple(99. for _ in p.caps)
                elif label=='endpoint':p.prepared.config['requested_speed_mps']=99.
                else:p.signal_plan.front_m+=.1
                with self.assertRaises(ValueError):create_prepared_turn_bridge(p)
                with self.assertRaises(ValueError):
                    prepared_endpoint_sensors(profile=p.profile,root=ROOT,session_id='offline-plan',
                        carla_api=common.API,backend=common.Backend(),signal_plan=p.signal_plan,turn_plan=p)

    def test_factory_to_first_remote_request_both_directions(self):
        for direction in ('LEFT','RIGHT'):
            with self.subTest(direction=direction):
                r=Rig(direction,'offline-factory-'+direction.lower())
                try:
                    self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                    self.assertEqual(1,r.boundary.normal_requests)
                    self.assertIsNot(r.plan,r.core_plan)
                    self.assertEqual(r.plan.binding,r.core_plan.binding)
                    self.assertEqual({'gnss','imu','rgb','radar'},set(r.loop.lease.sensor_bindings))
                finally:r.close()
