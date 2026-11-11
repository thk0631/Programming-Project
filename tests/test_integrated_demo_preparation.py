"""Focused preparation checks; no CARLA server or real DDS participants."""
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch

from autonomy.adapters.integrated_demo_candidate import build_candidate, require_execution_ready
from autonomy.adapters.scenario_observation import Observation
from autonomy.sensor_contract import SimulationClock

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(os.environ['DEMO_EVIDENCE'])


class CandidateTests(unittest.TestCase):
    def test_real_saved_map_continuity_turns_body_and_unbound_signals(self):
        document, report = build_candidate(ROOT)
        (OUT / 'candidate-route.json').write_text(json.dumps(document, indent=2), encoding='utf8')
        (OUT / 'candidate-assessment.json').write_text(json.dumps(report, indent=2), encoding='utf8')
        self.assertAlmostEqual(236.8884613864568, report['length_m'])
        self.assertEqual(6, report['waypoint_edges_verified'])
        self.assertEqual({'LEFT', 'RIGHT', 'STRAIGHT'}, {x['direction'] for x in report['turns']})
        self.assertEqual([], report['body']['errors'])
        self.assertGreater(report['body']['minimum_margin_m'], 0.)
        self.assertIn('MISSING_LAMP_BINDING:465', report['blockers'])
        self.assertIn('MISSING_LAMP_BINDING:475', report['blockers'])
        self.assertEqual({'465','461','475'}, {x['identity'] for x in report['signals'] if x['route_stops']})
        self.assertTrue(all(x['status']=='HISTORICAL_STOP_ON_OTHER_LANE_RUNTIME_REBIND_REQUIRED'
                            for x in report['signals'] if x['identity']=='476'))
        with self.assertRaisesRegex(ValueError, 'DEMO_ACTUAL_BLOCKED'):
            require_execution_ready(report)


class CompletionTests(unittest.TestCase):
    def test_unconfirmed_endpoint_and_legacy_stop_do_not_finish(self):
        with tempfile.TemporaryDirectory() as temp:
            boundary = NS(output=Path(temp)/'sensors',session_id='offline-destination',
                          prepared_route=NS(binding=NS(profile='remote_pedestrian_resume20_v1')),
                          normal_stop_candidate=lambda:False)
            obs=Observation(boundary);clock=SimulationClock(1.,20)
            self.assertIsNone(obs.decision(clock,normal_stop=True))
            boundary.normal_stop_candidate=lambda:True
            self.assertIsNone(obs.decision(clock,normal_stop=False))
            boundary.prepared_route.binding.profile='remote_pedestrian_stop_live5_v1'
            self.assertIsNone(obs.decision(clock,normal_stop=True))
            self.assertFalse(obs.ending)

    def test_confirmed_endpoint_and_explicit_user_stop(self):
        with tempfile.TemporaryDirectory() as temp:
            boundary=NS(output=Path(temp)/'sensors',session_id='offline-destination',
                        prepared_route=NS(binding=NS(profile='remote_pedestrian_resume20_v1')),
                        normal_stop_candidate=lambda:True)
            obs=Observation(boundary)
            self.assertEqual('DEBUG_OBSERVATION_COMPLETE',obs.decision(SimulationClock(1.,20),normal_stop=True))
            self.assertEqual('DESTINATION_STOP_CONFIRMED',obs.completion_trigger)
            self.assertTrue(obs.ending)
            (Path(temp)/'debug-stop.json').write_text(json.dumps(dict(run_id=boundary.session_id,action='STOP')))
            self.assertEqual('DEBUG_USER_STOP',Observation(boundary).decision(SimulationClock(1.,20),normal_stop=True))

    def test_official_one_shot_endpoint_closes_without_another_normal_command(self):
        import test_f01_one_shot as prior_test
        scene=prior_test.scene;prior=prior_test.prior
        from test_f01_recovery import NpcPath
        original_approval=scene.approval
        result={};history=[]
        with prior_test.selected(),patch.object(scene,'Scene',prior.Road19Scene),prior.hood_scene(),\
                patch.object(scene,'approval',lambda:dict(original_approval(),normal_cycle_deadline_mode='diagnostic_only')):
            r=scene.rig('integrated-prep-destination');speed=0.;released=False
            try:
                npc=NpcPath(r,'remote_pedestrian_resume20_v1',1.2)
                for i in range(1190):
                    a=r.raw.ego.commands[-1]
                    speed=max(0.,speed+(3*a.throttle-5*a.brake-.1*speed)*.05)
                    npc.step();r.raw.sensor_lateral=npc.lateral()
                    if released:r.raw.person_visible=i%3==0;r.raw.sensor_lateral=7. if i%2 else 6.8
                    # Follow the SR owner order. The older Rig.step always
                    # consumes readback itself, including a terminal brake;
                    # termination must own that final readback instead.
                    r.raw.position(r.raw.progress+speed*.05)
                    if r.loop.lease:r.raw.emit()
                    with patch.dict('sys.modules',{'srunner.tools.openscenario_parser':NS(ParameterRef=lambda value:int(value))}):
                        r.loop.step()
                    r.world.tick()
                    if r.loop.termination.request:r.loop.step()
                    else:r.boundary.confirm_previous(SimulationClock(r.raw.frame*.05,r.raw.frame))
                    owner=r.core.service.endpoint.core.pedestrian_owner
                    released=released or owner.pedestrian_yield_completed
                    history.append(dict(frame=r.raw.frame,progress_m=r.raw.progress,speed_mps=speed,
                                        state=owner.state,one_shot=owner.pedestrian_yield_completed))
                    if r.loop.termination.request:break
                    if i%100==0:print('destination-check',i,round(r.raw.progress,2),flush=True)
                self.assertTrue(released)
                self.assertTrue(r.boundary.trial.summary()['complete'])
                self.assertGreater(r.raw.progress,79.5)
                self.assertEqual('DESTINATION_STOP_CONFIRMED',r.boundary.debug_observe.completion_trigger)
                self.assertEqual('DEBUG_OBSERVATION_COMPLETE',r.loop.termination.request['reason'])
                count=r.boundary.normal_requests
                self.assertIsNotNone(r.loop.termination.result)
                self.assertEqual(count,r.boundary.normal_requests)
                self.assertEqual(count,r.boundary.normal_confirmations)
                self.assertEqual(count,len(r.controller_calls))
                self.assertEqual(3*count,len(r.phase.link.records))
                self.assertTrue(r.loop.termination.result['brake_confirmed'])
                result=dict(normal=count,controller=count,apply=count,readback=count,ack=count*3,
                            trial=r.boundary.trial.summary(),terminal=r.loop.termination.result,
                            actual='NOT_RUN',scope='F01_ENDPOINT_CHANGE_ONLY_NOT_SIX_FEATURE_INTEGRATION',history=history)
            finally:
                r.close();result['cleanup']=r.cleanup
                (OUT/'official-destination.json').write_text(json.dumps(result,indent=2,default=str),encoding='utf8')
            self.assertFalse(r.cleanup['core']['errors'])
            self.assertEqual(1,r.worker_stops)


if __name__=='__main__':unittest.main()
