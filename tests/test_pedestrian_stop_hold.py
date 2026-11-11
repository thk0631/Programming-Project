"""Production producer -> strict conflict codec -> stop policy -> one Controller.

Synthetic sensor/model values. This is NOT official factory/session E2E.
"""
from dataclasses import asdict,replace
import unittest
from unittest.mock import patch
from autonomy.pedestrian_stop import PedestrianStopHold
from autonomy.m3_conflict_core import ConflictCore
from autonomy.scenario_conflict import make_packet
from autonomy.ros2_contract import ScenarioConflictRequest,encode_scenario_request,decode_scenario_request
from test_m3_conflict_observations import inputs,adapter
from test_m3_conflict_core import ROUTE,ZONE
from test_ros2_scenario_contract import request
from autonomy.types import Signal,TrafficSignalObservation,LeadVehicleObservation


class StopTests(unittest.TestCase):
    def setUp(self):
        self.binding=request().binding
        self.config=dict(zone=asdict(ZONE),sha256='a'*64,max_age_s=.1)
        self.policy=PedestrianStopHold(ROUTE,ZONE,binding=self.binding,config=self.config)
        self.core=ConflictCore(ROUTE,pedestrian_stop_hold=self.policy)
        self.producer=adapter()

    def values(self,frame=100,label='person',empty=False):
        w,d,r,e,c=inputs(frame,label=label)
        if empty:d=replace(d,raw_detections=())
        self.producer.collect(d,r,e,c)
        p=make_packet(self.binding,self.config,self.producer.last_evidence,'b'*64)
        q=ScenarioConflictRequest(self.binding,'f01-'+str(frame),c,e,request().selection,p)
        # Match all existing lead timestamps/origins to these synthetic inputs.
        lead=replace(q.selection,observation=replace(q.selection.observation,stamp=w.stamp),
            evidence=replace(q.selection.evidence,origins=p.evidence[1].origins[:2]))
        q=replace(q,selection=lead)
        q=decode_scenario_request(encode_scenario_request(q),self.binding)
        return replace(w,ego=e.ego),q

    def step(self,w,q,**kwargs):
        return self.core.step(w,curve_cap_mps=5.,remaining_m=kwargs.get('remaining',30.),
            ego_origins=q.estimate.origins,pedestrian_packet=q.conflicts)

    def test_approach_risk_controller_stop_and_disappearance_hold(self):
        with patch.object(self.core.controller,'step',wraps=self.core.controller.step) as calls:
            w,q=self.values(empty=True);target,command,_=self.step(w,q)
            self.assertGreater(command.throttle,0);self.assertLessEqual(target.speed_mps,20/3.6)
            w,q=self.values(101);target,command,_=self.step(w,q)
            self.assertEqual((0.,1.),(command.throttle,command.brake))
            for frame in range(102,124):
                w,q=self.values(frame,empty=True);target,command,_=self.step(w,q)
                self.assertEqual((0.,1.),(command.throttle,command.brake))
                self.assertTrue(self.policy.held)
            self.assertEqual(24,calls.call_count)

    def test_wrong_label_unknown_boundary_never_grants_entry(self):
        w,q=self.values(label='suitcase')
        self.assertEqual('UNKNOWN',q.conflicts.evidence[1].status)
        w=replace(w,ego=replace(w.ego,position=ROUTE.at(5.)))
        _,command,_=self.step(w,q);self.assertEqual(1.,command.brake)

    def test_invalid_missing_duplicate_and_stale_latch(self):
        for kind in ('missing','world','duplicate','stale'):
            self.setUp();w,q=self.values(empty=True)
            if kind=='missing':q=replace(q,conflicts=None)
            if kind=='world':q=replace(q,conflicts=replace(q.conflicts,world_id=999))
            if kind=='duplicate':self.step(w,q)
            if kind=='stale':
                newer=inputs(105)[0];w=replace(newer,ego=replace(newer.ego,stamp=replace(newer.stamp,source=w.ego.stamp.source)))
            if kind=='stale':self.assertEqual(1.,self.step(w,q)[1].brake)
            else:
                with self.assertRaises((ValueError,AttributeError)):self.step(w,q)
            self.assertTrue(self.policy.held)

    def test_existing_constraints_not_relaxed(self):
        w,q=self.values();self.step(w,q)
        for frame,cause in enumerate(('signal','lead','endpoint'),101):
            w,q=self.values(frame,empty=True)
            if cause=='signal':w=replace(w,signal=TrafficSignalObservation(True,Signal.RED,2.,w.stamp))
            if cause=='lead':w=replace(w,lead=LeadVehicleObservation(True,True,2.,0.,w.stamp))
            target,command,_=self.step(w,q,remaining=.1 if cause=='endpoint' else 30.)
            self.assertTrue(target.stop_required);self.assertEqual(0.,command.throttle)
