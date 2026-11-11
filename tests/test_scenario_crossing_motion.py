"""R81 official action/control and independent motion completion. No CARLA RPC."""
import ast
import math
import operator
from pathlib import Path
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch
from autonomy.adapters import scenario_crossing_scene as scene
from autonomy.adapters.scenario_termination import ConflictStopTermination
from autonomy.sensor_contract import SimulationClock

ROOT=Path(__file__).resolve().parents[1]
SR=ROOT/'results/dependencies/scenario_runner-v0.9.16/srunner'


def official_class(file,name,env):
    parsed=ast.parse((SR/file).read_text(encoding='utf8'))
    cls=next(n for n in parsed.body if isinstance(n,ast.ClassDef) and n.name==name)
    exec(compile(ast.Module(body=[cls],type_ignores=[]),str(SR/file),'exec'),env)
    return env[name]


class MotionTests(unittest.TestCase):
    def test_official_speed_action_reaches_explicit_controller(self):
        # Execute the pinned official class bodies, not an invented speed writer.
        status=NS(RUNNING='RUNNING',SUCCESS='SUCCESS',FAILURE='FAILURE')
        registry={};bb=NS(ActorsWithController=registry)
        env={'math':math,'operator':operator,'py_trees':NS(blackboard=NS(Blackboard=lambda:bb),common=NS(Status=status))}
        basic=official_class('scenariomanager/actorcontrols/basic_control.py','BasicControl',env)
        env['BasicControl']=basic
        cls=official_class('scenariomanager/actorcontrols/vehicle_longitudinal_control.py','VehicleLongitudinalControl',env)
        applied=[];control=NS(throttle=0.,brake=0.,steer=0.,reverse=False)
        actor=NS(id=7,is_alive=True,get_control=lambda:control,get_velocity=lambda:NS(x=0.,y=0.),
                 apply_control=lambda c:applied.append(dict(vars(c))))
        instance=cls(actor);instance.run_step();self.assertEqual(0,applied[-1]['throttle'])
        wrapper=NS(update_target_speed=lambda speed,start_time=None:instance.update_target_speed(speed))
        registry[actor.id]=wrapper
        class Atomic:
            def __init__(self,name,actor):self.logger=NS(debug=lambda *a:None);self._actor=actor
            def initialise(self):pass
        env.update(AtomicBehavior=Atomic,GameTime=NS(get_time=lambda:1.),
                   CarlaDataProvider=NS(get_location=lambda a:NS(x=123.14,y=108.5)))
        action=official_class('scenariomanager/scenarioatomics/atomic_behaviors.py','ChangeActorTargetSpeed',env)(actor,1.,duration=10000)
        action.initialise();instance.run_step()
        self.assertEqual(1.,instance._target_speed)
        self.assertEqual((1.,0.,0.),(applied[-1]['throttle'],applied[-1]['brake'],applied[-1]['steer']))
        self.assertNotIn('_local_planner',vars(instance))

    def make_termination(self,motion):
        p=NS(epoch=0,events=[]);t=ConflictStopTermination(lambda:None,lambda x:None,p,
             require_continuity=True,motion_evaluation=lambda:motion)
        for i in range(1,7):
            p.epoch=i;p.events.append({'event':'CYCLE_COMPLETE','epoch':i})
            t.proposed({'conflict_constraint':dict(status='RISK',measurement_frame=i,new_measurement=True,
                reused=False,base_target={'speed_mps':1.},continuity={
                'verification':'VERIFIED_FROM_PREVIOUS_RECEIVED_SENSOR_FRAME','links':[
                dict(status='TENTATIVE_SENSOR_ASSOCIATION',feature='crossing',previous_frame=i-1,
                     previous_measurement_id=str(i-1),measurement_id=str(i))]})})
        return p,t

    def test_stationary_risk_links_cannot_complete(self):
        p,t=self.make_termination(dict(status='NOT_PASSED',first_motion_frame=None,first_motion_timestamp_s=None))
        self.assertIsNone(t.decision(SimulationClock(1.,6)))
        p.events=[dict(event='CYCLE_COMPLETE',epoch=i) for i in range(1,41)]
        self.assertEqual('CONFLICT_EVIDENCE_LIMIT_NOT_MET',t.decision(SimulationClock(2.,40)))

    def test_movement_and_after_motion_risks_required(self):
        motion=dict(status='PASS',first_motion_frame=5,first_motion_timestamp_s=.5)
        _,t=self.make_termination(motion)
        self.assertIsNone(t.decision(SimulationClock(1.,6)))  # only two after motion
        motion.update(first_motion_frame=3)
        self.assertIsNone(t.decision(SimulationClock(.6,6)))  # observation too short
        self.assertEqual('CONFLICT_STOP_COMPLETE',t.decision(SimulationClock(1.,6)))

    def test_missing_motion_evidence_fail_closed(self):
        _,t=self.make_termination(None)
        self.assertIsNone(t.decision(SimulationClock(1.,6)))

    def test_vertical_settling_not_motion(self):
        c=scene.load(ROOT);rows=[dict(frame=i,timestamp_s=i*.05,target_xyz_m=[123.14,108.5,i*.001],
             target_yaw_deg=-90.,target_speed_mps=.003,ego_speed_mps=0.,target_inside_road=True) for i in range(5)]
        report=scene.summary(rows,c)
        self.assertEqual('NOT_PASSED',report['status']);self.assertIsNone(report['first_motion_frame'])

    def test_actual_tree_target_controller_evidence_readonly(self):
        calls=[];actor=NS(id=7,attributes={'role_name':'lead'},get_control=lambda:NS(
            throttle=1.,brake=0.,steer=0.,hand_brake=False,reverse=False,manual_gear_shift=False,gear=1))
        kind=type('VehicleLongitudinalControl',(),{'__module__':scene.TARGET_CONTROLLER})
        control=kind();control._actor=actor;control._target_speed=1.
        state=NS(get_velocity=lambda:NS(x=0.,y=-.2,z=0.))
        snapshot=NS(frame=22,timestamp=NS(elapsed_seconds=1.1),find=lambda i:state)
        tree=NS(iterate=lambda:[])
        runner=NS(world=NS(id=3,get_snapshot=lambda:snapshot),manager=NS(other_actors=[actor],scenario_tree=tree),
                  lifecycle=NS(record=lambda *a,**kw:calls.append(kw)))
        wrapper=NS(control_instance=control,get_last_longitudinal_command=lambda:1.)
        trees=NS(blackboard=NS(Blackboard=lambda:NS(ActorsWithController={7:wrapper})))
        scene.record_sr_motion(runner,NS(get_osc_global_param_value=lambda k:1),trees)
        self.assertEqual((7,1.),(calls[0]['actor_id'],calls[0]['actual_target_control']['throttle']))
        wrapper.control_instance=NS(_actor=actor)
        with self.assertRaisesRegex(RuntimeError,'OWNER_MISMATCH'):
            scene.record_sr_motion(runner,NS(),trees)


if __name__=='__main__':unittest.main()
