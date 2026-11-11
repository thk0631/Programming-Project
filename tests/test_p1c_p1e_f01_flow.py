"""Three existing policies through official production constructors and wire path.

Only World/Actor, Bus, detector backend, raw measurements and motion are synthetic.
No integrated vehicle dynamics or actual perception accuracy claim.
"""
import json
import os
import unittest
from dataclasses import asdict
from pathlib import Path
from unittest.mock import patch

import test_f01_p1e_combined as combined
from autonomy.controller import Controller
from autonomy.types import Signal


class TripleTests(unittest.TestCase):
    def complete(self, person_on_red):
        calls=[];step=Controller.step
        def traced(owner,ego,target,dt):
            calls.append(dict(owner=id(owner),frame=ego.stamp.frame,target=asdict(target)))
            return step(owner,ego,target,dt)
        label='signal-first' if person_on_red else 'person-first'
        events=[]
        with patch.object(Controller,'step',traced):
            r=combined.rig('offline-triple-'+label)
            try:
                core=r.core.endpoint.core
                owners=(core.signal_owner,core.moving_lead_hold,core.pedestrian_owner,core.follow.controller)
                def cycle(color=Signal.GREEN,move=False):
                    c=r.cycle(r.raw.progress+.025 if move else None,color)
                    self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
                    self.assertEqual(owners,(core.signal_owner,core.moving_lead_hold,core.pedestrian_owner,core.follow.controller))
                    row=r.boundary.endpoint_rows[-1]
                    self.assertEqual(row['readback_clock']['frame'],row['clock']['frame']+1)
                    self.assertEqual(json.loads(json.dumps(calls[-1]['target'])),row['constraint_evidence']['final_target'])
                    return c,row['constraint_evidence']
                def stopped(c):self.assertEqual((0.,1.),(c.throttle,c.brake))
                def event(name):
                    events.append(dict(name=name,progress_m=r.raw.progress,**r.boundary.endpoint_rows[-1]))
                # A: valid GREEN2 does not interfere with lead slowing/stop/fresh departure.
                stopped(cycle()[0]);self.assertGreater(cycle()[0].throttle,0.)
                for _ in range(4):cycle(move=True)
                r.raw.gap=4.;r.raw.relative_speed=-.4
                for _ in range(2):cycle(move=True)
                self.assertLess(calls[-1]['target']['speed_mps'],1.)
                event('A_LEAD_SLOW')
                r.raw.gap=2.95;r.raw.relative_speed=0.
                for _ in range(4):stopped(cycle()[0])
                self.assertTrue(core.moving_lead_hold.holding);self.assertFalse(core.pedestrian_owner.held)
                event('A_GREEN_LEAD_STOP')
                r.raw.gap=8.;r.raw.relative_speed=2.
                for _ in range(2):c,_=cycle()
                self.assertGreater(c.throttle,0.);self.assertEqual(1,core.moving_lead_hold.departures)
                event('A_FRESH_LEAD_RESTART')
                for _ in range(2):cycle(move=True)
                # B: moving lead cannot release RED. Prescribed sensor motion remains before line.
                for _ in range(21):
                    c,e=cycle(Signal.RED);stopped(c)
                    self.assertIn('signal_stop_limit',e['final_target']['reasons'])
                    self.assertFalse(e['lead']['hold']);self.assertFalse(e['pedestrian']['held'])
                    self.assertLess(core.signal_owner.detail['front_s'],r.plan.signal_plan.geometry[0].stop_s)
                    self.assertFalse(r.boundary.normal_stop_candidate())
                event('B_RED_MOVING_LEAD_STOP_ONE_SECOND')
                stopped(cycle(Signal.UNKNOWN)[0]);stopped(cycle()[0])
                self.assertEqual(1,core.signal_owner.detail['green_count'])
                stopped(cycle(Signal.UNKNOWN)[0]);self.assertEqual(0,core.signal_owner.detail['green_count'])
                # GREEN2 alone cannot release an independently stopped lead.
                r.raw.gap=2.95;r.raw.relative_speed=0.
                for _ in range(3):stopped(cycle()[0])
                self.assertGreaterEqual(core.signal_owner.detail['green_count'],2)
                self.assertTrue(core.moving_lead_hold.holding);self.assertFalse(core.pedestrian_owner.held)
                event('B_GREEN2_STILL_LEAD_HELD')
                r.raw.gap=8.;r.raw.relative_speed=2.
                for _ in range(2):c,_=cycle()
                self.assertGreater(c.throttle,0.);self.assertEqual(2,core.moving_lead_hold.departures)
                event('B_GREEN2_AND_FRESH_LEAD_RESTART')
                for _ in range(2):cycle(move=True)
                # C/D: distinguish person onset during RED versus during GREEN.
                color=Signal.RED if person_on_red else Signal.GREEN
                if person_on_red:
                    stopped(cycle(Signal.RED)[0]);self.assertFalse(core.pedestrian_owner.held)
                    event('D_SIGNAL_ONLY_BEFORE_PERSON')
                r.loop.lease.front.backend.person=True
                for _ in range(2):c,e=cycle(color,move=not person_on_red)
                stopped(c);self.assertTrue(core.pedestrian_owner.held)
                self.assertEqual('RISK',e['pedestrian']['observation_status'])
                self.assertEqual(0.,e['final_target']['speed_mps'])
                if not person_on_red:self.assertGreater(core.follow.world.ego.speed_mps,.2)
                event('C_PERSON_RISK_ON_'+color.value.upper())
                r.loop.lease.front.backend.person=False
                for i in range(25):
                    if r.boundary.normal_stop_candidate():break
                    r.raw.gap=2.95 if i<4 else 8.;r.raw.relative_speed=0. if i<4 else 2.
                    c,e=cycle(Signal.RED if i<4 else Signal.GREEN);stopped(c)
                    self.assertTrue(e['pedestrian']['held'])
                    if i==3:
                        self.assertTrue(e['lead']['hold']);event('D_RED_LEAD_AND_PERSON_HELD')
                self.assertTrue(r.boundary.pedestrian_complete)
                self.assertEqual('UNKNOWN',e['pedestrian']['observation_status'])
                self.assertFalse(e['lead']['hold']);self.assertFalse(e['signal']['hold'])
                self.assertGreaterEqual(e['signal']['green_count'],2)
                self.assertEqual(3,core.moving_lead_hold.departures)
                event('D_GREEN_LEAD_DEPARTURE_PERSON_LOST_STILL_HELD')
                n=r.boundary.normal_requests
                self.assertEqual(n,len(calls));self.assertEqual(1,len({x['owner'] for x in calls}))
                self.assertEqual(n,r.boundary.normal_confirmations)
                self.assertEqual([1]*n,list(r.core.endpoint.step_counts.values()))
                self.assertEqual(r.core.endpoint.step_counts,r.peer.tracker.consumed)
                self.assertEqual(3*n,len(r.phase.link.records))
                self.assertEqual(n,len(r.boundary.endpoint_rows))
                r.loop.step();r.world.tick();r.loop.step()
                self.assertEqual('PEDESTRIAN_STOP_HELD',r.loop.termination.result['status'])
                self.assertTrue(r.loop.termination.result['brake_confirmed'])
                self.assertFalse(r.pg.fault.is_set());self.assertIsNone(r.boundary.abort_reason)
                result=dict(requests=n,controller_steps=len(calls),normal_applies=n,readbacks=n,acks=3*n,
                    controller_instances=1,events=events,terminal=r.loop.termination.result,actual='NOT_RUN')
            finally:r.close()
        self.assertTrue(all(not s.is_alive for s in r.raw.sensors));self.assertEqual(1,r.worker_stops)
        self.assertEqual([],r.cleanup['sensors']['errors']);self.assertTrue(r.raw.ego.is_alive and r.raw.lead.is_alive)
        out=Path(os.environ['ROUTE_BINDING_EVIDENCE']);out.mkdir(parents=True,exist_ok=True)
        (out/('triple-'+label+'.json')).write_text(json.dumps(result,indent=2),encoding='utf8')

    def test_signal_then_person_complete(self):self.complete(True)
    def test_person_then_signal_complete(self):self.complete(False)

    def test_signal_wire_faults_brake_without_resume(self):
        for kind in ('stale','mixed_frame','source','camera','plan','duplicate_changed'):
            with self.subTest(kind=kind):
                r=combined.rig('offline-triple-wire-'+kind)
                try:
                    history=[];send=r.pio.send
                    def capture(wire):history.append(json.loads(wire));return send(wire)
                    r.pio.send=capture
                    for _ in range(3):r.cycle(color=Signal.GREEN)
                    before=r.boundary.normal_requests
                    def corrupt(wire):
                        value=json.loads(wire);m=value['payload']['signals']['measurement']
                        if kind=='stale':
                            for stamp in (m['origin']['stamp'],m['pose']['stamp'],m['observation']['stamp']):
                                stamp['frame']-=6;stamp['timestamp_s']-=.3
                        elif kind=='mixed_frame':m['pose']=history[0]['payload']['signals']['measurement']['pose']
                        elif kind=='source':m['origin']['stamp']['source']='ground_truth'
                        elif kind=='camera':m['origin']['sensor_id']='different-camera'
                        elif kind=='plan':m['plan_sha256']='0'*64
                        else:
                            m=history[-1]['payload']['signals']['measurement']
                            value['payload']['signals']['measurement']=m
                            m['observation']['state']='red'
                        return send(json.dumps(value))
                    r.pio.send=corrupt;r.raw.emit();r.loop.step()
                    self.assertIsNotNone(r.loop.termination.request)
                    self.assertEqual(before,r.boundary.normal_requests)
                    self.assertEqual(before,len(r.peer.tracker.consumed))
                    after=len(r.core.endpoint.step_counts)
                    r.world.tick();r.loop.step()
                    self.assertTrue(r.loop.termination.result['brake_confirmed'])
                    self.assertEqual((0.,1.),(r.raw.ego.commands[-1].throttle,r.raw.ego.commands[-1].brake))
                    r.loop.step();self.assertEqual(after,len(r.core.endpoint.step_counts))
                finally:r.close()

    def test_apply_failure_no_normal_credit_or_restart(self):
        r=combined.rig('offline-triple-apply-failure')
        try:
            for _ in range(2):r.cycle(color=Signal.GREEN)
            confirmed=r.boundary.normal_confirmations;rows=len(r.boundary.endpoint_rows)
            apply=r.raw.ego.apply_control;attempts=[]
            def fail_once(command):
                attempts.append(command)
                if len(attempts)==1:raise RuntimeError('EXTERNAL_APPLY_FAILURE')
                return apply(command)
            with patch.object(r.raw.ego,'apply_control',fail_once):
                r.raw.emit();r.loop.step()
                self.assertIsNotNone(r.loop.termination.request)
                self.assertTrue(r.boundary.application_errors)
                self.assertEqual(confirmed,r.boundary.normal_confirmations)
                self.assertEqual(rows,len(r.boundary.endpoint_rows))
                n=len(r.core.endpoint.step_counts)
                # API failure is unknown delivery, not permission to retry or tick.
                self.assertEqual('NOT_VERIFIED',r.phase.confirmation()['status'])
                with self.assertRaisesRegex(RuntimeError,'NOT_VERIFIED_COMMAND_PROGRESS'):
                    r.world.tick()
                r.loop.step();self.assertEqual(n,len(r.core.endpoint.step_counts))
                self.assertEqual(1,len(attempts))
                self.assertFalse(r.boundary.normal_stop_candidate())
        finally:r.close()

    def test_replayed_green_does_not_become_green2(self):
        r=combined.rig('offline-triple-replayed-green')
        try:
            history=[];send=r.pio.send
            def capture(wire):history.append(json.loads(wire));return send(wire)
            r.pio.send=capture
            self.assertEqual(0.,r.cycle(color=Signal.GREEN).throttle)
            self.assertEqual(1,r.core.endpoint.core.signal_owner.detail['green_count'])
            before=r.boundary.normal_requests
            def replay(wire):
                value=json.loads(wire)
                value['payload']['signals']=history[-1]['payload']['signals']
                return send(json.dumps(value))
            r.pio.send=replay;r.raw.emit();r.loop.step()
            self.assertEqual(1,r.core.endpoint.core.signal_owner.detail['green_count'])
            self.assertEqual(before,r.boundary.normal_requests)
            self.assertEqual(before,len(r.peer.tracker.consumed))
            self.assertIsNotNone(r.loop.termination.request)
            n=len(r.core.endpoint.step_counts)
            r.world.tick();r.loop.step()
            self.assertTrue(r.loop.termination.result['brake_confirmed'])
            r.loop.step();self.assertEqual(n,len(r.core.endpoint.step_counts))
        finally:r.close()
