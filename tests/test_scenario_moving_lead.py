"""P1E production codec/core/session/actuator with explicit in-memory API doubles.
All kinematics, RGB pixels and Radar returns below are synthetic, not actual.
"""
from dataclasses import replace
import math
import json
import tempfile
import xml.etree.ElementTree as ET
from types import SimpleNamespace as NS
from unittest.mock import patch
import unittest

import test_scenario_prepared_endpoint as old
import test_scenario_bridge as bridge_fixture
from autonomy.scenario_moving_lead import load_moving_lead,create_moving_lead_bridge,MovingLeadHold,PROFILE
from autonomy.adapters.scenario_moving_lead_runtime import create_moving_lead_session,moving_lead_sensors
from autonomy.m3_sensor_lead import SensorLeadFrame,LeadCandidate,LeadPoint,select_lead
from autonomy.m3_gap import IDENTITY_MOUNT
from autonomy.sensor_contract import MeasurementOrigin
from autonomy.types import Source,Signal
from autonomy.ros2_contract import ScenarioRequest,encode_scenario_request,decode_scenario_request

EVIDENCE=[]


def select(estimate,clock,route,gap=10.,relative=0.,**changes):
    raw=replace(estimate.ego.stamp,source=Source.SENSOR)
    index=clock.frame%3  # bbox index changes; it is NOT a persistent track ID
    frame=SensorLeadFrame(MeasurementOrigin('rgb',raw),MeasurementOrigin('radar',raw),
        (LeadCandidate(index,'VEHICLE',.8,(0,0,10,10)),),
        tuple(LeadPoint((gap+2.,0.,0.),relative,(index,),False) for _ in range(6)),True)
    frame=replace(frame,**changes)
    selection=select_lead(frame,estimate.ego,route,IDENTITY_MOUNT,
        [(x,y,z) for x in (-2,2) for y in (-1,1) for z in (0,1)],
        lane_half_width_m=2.,clock=clock,max_age_s=.25,minimum_support=6)
    return selection


class MovingRig:
    def __init__(self,signal_plan=None):
        self.plan=load_moving_lead(old.ROOT,signal_plan=signal_plan)
        self.gap=10.;self.relative=2.;self.corrupt=None;self.color=Signal.RED;self.last=None;self.releases=[];self.targets=[]
        route=self.plan.route;start=route.points[0];lead=route.at(14.)
        yaw=math.atan2(route.points[1].y_m-start.y_m,route.points[1].x_m-start.x_m)
        proxy=NS(route=route,binding=NS(config_sha256=self.plan.sha256),
            start=dict(x_m=start.x_m,y_m=start.y_m,yaw_rad=yaw),
            stationary_actor=dict(x_m=lead.x_m,y_m=lead.y_m,yaw_rad=yaw))
        peer=old.ScenarioDdsPeer
        def core(*a,**k):
            result=create_moving_lead_bridge(self.plan);step=result.follow.controller.step
            def observed(ego,target,dt):self.targets.append(target);return step(ego,target,dt)
            result.follow.controller.step=observed
            return result
        def session(**kw):
            factory=kw['sensor_factory'];lease=factory(None,None,None);read=lease.read
            factory.moving_lead_sha256=lease.moving_lead_sha256=self.plan.sha256
            factory.signal_plan=lease.signal_plan=self.plan.signal_plan
            def measured(clock,**opts):
                e,l,d=read(clock,**opts)
                if e.status=='READY':
                    l=select(e,clock,route,self.gap,self.relative)
                    if self.corrupt:l=self.corrupt(l)
                    self.last=(e,l,clock)
                    if signal_plan is not None:
                        from test_scenario_turns import sample
                        from autonomy.scenario_signal import SignalInput,PROFILE as SIGNAL
                        lease.signal_input=SignalInput(SIGNAL,signal_plan.sha256,sample(signal_plan,e,clock,self.color))
                return e,l,d
            lease.read=measured
            kw.pop('profile');kw['lead']=kw.pop('stationary_actor')
            return create_moving_lead_session(**kw,plan=self.plan,
                release_movement=lambda c:(self.releases.append(c) or True))
        self.r=old.Rig.__new__(old.Rig)
        try:
            with patch.object(old,'load_prepared_endpoint',lambda *a,**k:proxy),\
                 patch.object(old,'load_prepared_endpoint_bridge',core),\
                 patch.object(old,'ScenarioDdsPeer',lambda *a,**k:peer(*a,**k,moving_lead_plan=self.plan,signal_plan=signal_plan)),\
                 patch.object(old,'create_prepared_endpoint_session',session):
                old.Rig.__init__(self.r)
        except BaseException:
            if getattr(self.r,'session',None):self.r.session.close()
            if getattr(self.r,'world',None):self.r.world.close()
            if getattr(self.r,'tmp',None):self.r.tmp.cleanup()
            raise

    def cycle(self,gap,relative,speed=0.):
        self.gap,self.relative=gap,relative
        self.r.sensor_speed=speed;self.r.raw.ego.speed=speed
        self.r.raw.lead.speed=max(0.,speed+relative)
        # Independent synthetic GT minimum-gap supervision, never injected as selection.
        progress=self.r.progress+gap+4.;p=self.plan.route.at(progress)
        if progress>self.plan.route.length:
            yaw=self.r.plan.start['yaw_rad'];extra=progress-self.plan.route.length
            p=replace(p,x_m=p.x_m+extra*math.cos(yaw),y_m=p.y_m+extra*math.sin(yaw))
        self.r.raw.lead.x=p.x_m;self.r.raw.lead.y=-p.y_m
        command=self.r.cycle()
        return command,self.r.peer.tracker.events

    def close(self):self.r.close()


class MovingTests(unittest.TestCase):
    def test_moving_slower_stop_fresh_departure_single_core_readback_ack(self):
        rig=MovingRig();r=rig.r
        try:
            commands=[]
            for args in ((10.,2.,0.),(4.,-1.5,2.),(3.,0.,0.),(3.2,0.,0.),(5.,1.5,0.)):
                command,_=rig.cycle(*args);commands.append(command)
                self.assertIsNone(r.loop.termination.request)
                self.assertFalse(r.boundary.normal_stop_candidate())
            self.assertGreater(commands[0].throttle,0)
            self.assertGreater(commands[1].brake,0)
            self.assertEqual((0.,1.),(commands[2].throttle,commands[2].brake))
            self.assertEqual((0.,1.),(commands[3].throttle,commands[3].brake))
            self.assertGreater(commands[4].throttle,0)
            counts=r.core.endpoint.step_counts
            self.assertTrue(counts);self.assertEqual({1},set(counts.values()))
            self.assertEqual(counts,r.peer.tracker.consumed)
            self.assertEqual(len(counts),r.boundary.normal_requests)
            self.assertEqual(len(counts),r.boundary.normal_confirmations)
            acks=r.phase.link.records
            self.assertEqual(3*len(counts),len(acks))
            self.assertEqual(1,r.core.endpoint.core.moving_lead_hold.departures)
            self.assertEqual(1,len(rig.releases))
            EVIDENCE.append(dict(steps=len(counts),consume=len(counts),apply=r.boundary.normal_requests,
                readback=r.boundary.normal_confirmations,ack=len(acks),throttle=[c.throttle for c in commands],
                brake=[c.brake for c in commands],actual='NOT_RUN'))
            EVIDENCE[-1]['target_mps']=[t.speed_mps for t in rig.targets]
        finally:rig.close()
        self.assertEqual(1,r.worker_stops);self.assertTrue(r.lease.closed)

    def test_producer_negative_classes_support_source_and_distinguish_absence(self):
        rig=MovingRig()
        try:
            e,l,c=rig.last;route=rig.plan.route
            absent=select(e,c,route,candidates=())
            invalid=select(e,c,route,radar=None)
            self.assertTrue(absent.observation.stamp.valid);self.assertFalse(absent.observation.exists)
            self.assertFalse(invalid.observation.stamp.valid)
            cases=[absent,invalid,select(e,c,route,candidates=(LeadCandidate(0,'suitcase',.99,(0,0,10,10)),)),
                select(e,c,route,candidates=(LeadCandidate(0,'VEHICLE',.071740,(0,0,10,10)),)),
                select(e,c,route,points=()),select(e,c,route,relative=float('nan')),
                select(e,c,route,velocity_eligible=False),select(e,c,route,gap=-3.),
                replace(l,observation=replace(l.observation,stamp=replace(l.observation.stamp,source=Source.GROUND_TRUTH))),
                replace(l,observation=replace(l.observation,stamp=replace(l.observation.stamp,frame=c.frame-20,timestamp_s=c.timestamp_s-1)))]
            for value in cases:
                with self.subTest(value=value.diagnostics):
                    with self.assertRaises(ValueError):MovingLeadHold().bind(e,value,c)
            wire=encode_scenario_request(ScenarioRequest(rig.r.binding,'offline-roundtrip',c,e,l))
            decoded=decode_scenario_request(wire,rig.r.binding)
            self.assertEqual(l,decoded.selection)
        finally:rig.close()

    def test_sensor_loss_fault_latches_no_reacceleration(self):
        rig=MovingRig();r=rig.r
        try:
            rig.cycle(10.,1.)
            rig.corrupt=lambda l:replace(l,observation=replace(l.observation,exists=False))
            r.loop.step()
            self.assertIn('READINESS_LOST_AFTER_START',r.loop.termination.request['reason'])
            before=sum(r.core.endpoint.step_counts.values());rig.corrupt=None
            r.world.tick();r.loop.step()
            self.assertEqual(before,sum(r.core.endpoint.step_counts.values()))
            self.assertEqual(0.,r.raw.ego.get_control().throttle)
        finally:rig.close()

    def test_late_reply_is_not_consumed_and_aborts(self):
        rig=MovingRig();r=rig.r
        try:
            before=sum(r.peer.tracker.consumed.values())
            r.pio.wait=lambda seconds:r.clock.advance(.201)
            r.loop.step()
            self.assertEqual(before,sum(r.peer.tracker.consumed.values()))
            self.assertTrue(r.pg.fault.is_set());self.assertEqual(0.,r.raw.ego.get_control().throttle)
        finally:rig.close()

    def test_reused_relabelled_regressed_origins_never_release_stop(self):
        rig=MovingRig()
        try:
            e,l,c=rig.last;hold=MovingLeadHold()
            stopped=select(e,c,rig.plan.route,gap=3.,relative=0.)
            hold.bind(e,stopped,c);hold.bind(e,stopped,c)
            self.assertTrue(hold.holding)
            with self.assertRaises(ValueError):hold.bind(e,replace(stopped,observation=replace(stopped.observation,gap_m=5.,relative_speed_mps=2.)),c)
            with self.assertRaises(ValueError):hold.bind(e,stopped,replace(c,timestamp_s=c.timestamp_s+1,frame=c.frame+20))
            self.assertTrue(hold.holding)
        finally:rig.close()

    def test_plan_and_actual_scope_no_creation_on_sensor_factory(self):
        plan=load_moving_lead(old.ROOT)
        from autonomy.ros2_contract import ScenarioBinding
        with self.assertRaises(ValueError):plan.verify_binding(ScenarioBinding('offline','offline',17,3,'0'*64))
        with patch('autonomy.adapters.scenario_sensors.BorrowedSensorLease') as lease:
            factory=moving_lead_sensors(plan=plan,root=old.ROOT,session_id='offline',carla_api=object(),backend=object())
            lease.assert_not_called();factory(object(),object(),object())
            self.assertIs(plan,lease.call_args.kwargs['moving_lead_plan'])
        from autonomy.adapters.scenario_diagnostic import reject_actual_diagnostic
        with self.assertRaises(ValueError):reject_actual_diagnostic({'phase_brake_profile':PROFILE})
        from autonomy.m3_urban import straight_lead_guard
        e,selection,c=bridge_fixture.ScenarioBridgeTests().inputs()
        self.assertEqual('CURVED_LEAD_METRICS_NOT_VALIDATED',straight_lead_guard(selection.observation,.2))
        import copy
        rig=MovingRig()
        try:
            boundary=rig.r.boundary;_,gt=boundary._collect(rig.r.now())
            for change,reason in ((lambda g:g['gap'].update(lead_gt_speed_mps=3.),'MOVING_LEAD_GT_SPEED_LIMIT'),
                (lambda g:g['gap']['lead_transform'].update(rotation_deg=(0.,float('nan'),0.)),'MOVING_LEAD_GT_STRAIGHT_CORRIDOR'),
                (lambda g:g['gap'].update(lead_world_corners=[(0.,0.,0.)]),'MOVING_LEAD_GT_STRAIGHT_CORRIDOR')):
                bad=copy.deepcopy(gt);change(bad);self.assertIn(reason,boundary._supervise(bad))
            caution=copy.deepcopy(gt);caution['gap']['ego_gt_speed_mps']=25/3.6
            self.assertFalse(boundary._supervise(caution))
        finally:rig.close()

    def test_red_unknown_green2_and_endpoint_remain_stricter_than_departure(self):
        import test_scenario_signal as signal_fixture
        from autonomy.scenario_signal import PreparedSignalPlan,PROFILE as SIGNAL
        base=signal_fixture.make_plan();route=load_moving_lead(old.ROOT).route
        doc=json.loads((old.ROOT/'config/m1_route.json').read_bytes())['route']
        g=base.geometry[0]
        signal=PreparedSignalPlan(profile=SIGNAL,route=route,route_points=doc,camera=base.camera,
            policy=base.policy,front_m=base.front_m,bindings=[dict(identity=g.identity,activate_s=g.activate_s,stop_s=g.stop_s,
                target=dict(road=g.road_id,lane=g.lane_id,stop_world=g.stop_world,lamp_world_points=g.lamp_world_points))])
        rig=MovingRig(signal);r=rig.r
        try:
            c,_=rig.cycle(10.,1.);self.assertEqual((0.,1.),(c.throttle,c.brake))
            rig.cycle(3.1,0.)  # normal stopped threshold, not exact 3.0m only
            rig.color=Signal.UNKNOWN;c,_=rig.cycle(5.,1.)
            self.assertEqual((0.,1.),(c.throttle,c.brake))
            rig.color=Signal.GREEN;c,_=rig.cycle(5.,1.)
            self.assertEqual((0.,1.),(c.throttle,c.brake))
            c,_=rig.cycle(5.,1.);self.assertGreater(c.throttle,0)
            # Independent existing endpoint cap composition. We do NOT put a
            # far-ahead lead beyond the route and pretend that it is observed.
            from autonomy.controller import endpoint_target
            limited=endpoint_target(rig.targets[-1],.2)
            e,l,clock=rig.last;constraint=MovingLeadHold().bind(e,l,clock)
            self.assertEqual(0.,constraint(limited).speed_mps)
            self.assertIn('endpoint_limit',limited.reasons)
            self.assertFalse(r.boundary.normal_stop_candidate());self.assertIsNone(r.loop.termination.request)
        finally:rig.close()

    def test_selected_plan_preserves_strict_run_config_and_signal_scope(self):
        from autonomy.adapters.scenario_diagnostic import require_offline_profile
        import test_scenario_signal as signal_fixture
        rig=MovingRig();r=rig.r
        try:
            # Selected config and signal must describe the same canonical plan.
            # Supplying a plan cannot authorize a new profile or actual feature.
            bad_plans=(replace(rig.plan,sha256='0'*64),
                replace(rig.plan,config={**rig.plan.config,'requested_speed_mps':99.}),
                replace(rig.plan,signal_plan=signal_fixture.make_plan()))
            for plan in bad_plans:
                with self.subTest(plan=plan.sha256,signal=plan.signal_plan is not None):
                    with self.assertRaisesRegex(ValueError,'MOVING_LEAD_'):
                        require_offline_profile(PROFILE,r.world,r.phase,moving_lead_plan=plan)
            with self.assertRaisesRegex(ValueError,'MOVING_LEAD_PROFILE_PLAN_MISMATCH'):
                require_offline_profile('phase_brake_only_offline_v1',r.world,r.phase,moving_lead_plan=rig.plan)
            with self.assertRaisesRegex(ValueError,'MOVING_LEAD_LIVE_SIGNAL_NOT_SELECTED'):
                load_moving_lead(old.ROOT,live=True,signal_plan=signal_fixture.make_plan())
            for field,value,reason in (('run_id','foreign-offline-run','MOVING_LEAD_RUNTIME_BINDING'),
                                      ('core_config_sha256','1'*64,'MOVING_LEAD_PLAN_BINDING')):
                with self.subTest(field=field):
                    original=r.phase.binding;r.phase.binding=replace(original,**{field:value})
                    try:
                        with self.assertRaisesRegex(ValueError,reason):
                            create_moving_lead_session(plan=rig.plan,root=old.ROOT,
                                session_id=r.binding.session_id,world=r.world,current_world=lambda:r.world,
                                ego=r.raw.ego,lead=r.raw.lead,output=r.out/'rejected-session',
                                sensor_factory=r.session.factory,peer=r.peer,phase=r.phase,carla_api=old.API,
                                exclusive_writer_check=lambda:True,stop_scenario=lambda:None,
                                release_movement=lambda _:True)
                    finally:r.phase.binding=original
        finally:rig.close()

    def test_duplicate_request_frame_does_not_step_twice(self):
        rig=MovingRig();r=rig.r
        try:
            r.loop.step();before=sum(r.core.endpoint.step_counts.values())
            r.loop.step()
            self.assertEqual(before,sum(r.core.endpoint.step_counts.values()))
            self.assertIsNotNone(r.loop.termination.request)
            self.assertEqual(0.,r.raw.ego.get_control().throttle)
        finally:rig.close()

    def test_scene_copy_keeps_sr_owner_start_latch_and_finite_session(self):
        from autonomy.adapters.scenario_moving_lead_runtime import configure_moving_lead_xosc
        from autonomy.adapters.scenario_termination import FollowTermination
        source=old.ROOT/'config/scenarios/m4_town02_stationary_lead.xosc';before=source.read_bytes()
        plan=load_moving_lead(old.ROOT)
        with tempfile.TemporaryDirectory() as folder:
            path=old.prepare_xosc(old.ROOT,folder,'offline-moving-lead',follow_window=True)
            tree=ET.parse(path);configure_moving_lead_xosc(tree,plan)
            events=tree.findall('.//Maneuver/Event')
            self.assertEqual([2.,.5,0.,1.5],[float(e.find('.//AbsoluteTargetSpeed').get('value')) for e in events])
            self.assertEqual([0.,4.,7.,10.],[float(e.find('.//Condition').get('delay')) for e in events])
            self.assertTrue(all(e.find('.//ParameterCondition').get('parameterRef')=='projectMovingLeadActive' for e in events))
            self.assertEqual('0',tree.find(".//Init/Actions/Private[@entityRef='lead']//AbsoluteTargetSpeed").get('value'))
            self.assertEqual([],tree.findall('.//ParameterAction'))
            from lxml import etree
            schema=etree.XMLSchema(etree.parse(str(old.ROOT/'results/dependencies/scenario_runner-v0.9.16/srunner/openscenario/OpenSCENARIO.xsd')))
            schema.assertValid(etree.fromstring(ET.tostring(tree.getroot())))
        self.assertEqual(before,source.read_bytes())
        t=FollowTermination(lambda:None,lambda row:None)
        from autonomy.sensor_contract import SimulationClock
        t.activate(SimulationClock(1.,20))
        self.assertEqual('TIME_WINDOW_EXPIRED',t.decision(SimulationClock(19.,380),normal_stop=False))


if __name__=='__main__':unittest.main()
