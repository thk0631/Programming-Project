"""R85 production codec/endpoint/profile checks, no ROS or CARLA server."""
from dataclasses import replace
from pathlib import Path
import json,tempfile,unittest
from unittest.mock import Mock
from autonomy.ros2_contract import (ScenarioDrivingRequest,ScenarioBinding,encode_scenario_request,
    decode_scenario_request,decode_scenario_reply,encode_scenario_reply,ScenarioRequest)
from autonomy.adapters.scenario_backend import ScenarioCoreEndpoint,RequestTracker
from autonomy.adapters.scenario_bridge import load_stationary_lead_bridge
from autonomy.scenario_driving import load,PROFILE,CruiseRelease
from autonomy.types import Point,Signal
import test_intersection_driving as fixture
ROOT=Path(__file__).resolve().parents[1]

class ConnectionTests(unittest.TestCase):
    def setup_core(self):
        b=fixture.DrivingBridgeTests().bridge();b.state='CREATED'
        self.binding=ScenarioBinding('new-run','new-session',123,12,'b'*64)
        e=ScenarioCoreEndpoint(self.binding,b);e.start();return e
    def request(self,frame=20):
        e,_,c,o=fixture.inputs(frame)
        return ScenarioDrivingRequest(self.binding,'request-'+str(frame-19),c,e,None,o)
    def test_production_codec_endpoint_one_step_each(self):
        ep=self.setup_core();old=ep.core.follow.controller.step
        ep.core.follow.controller.step=Mock(wraps=old)
        for f in range(20,24):
            r=self.request(f);wire=encode_scenario_request(r)
            self.assertEqual(r,decode_scenario_request(wire,self.binding))
            reply=decode_scenario_reply(ep.handle(wire),r)
            self.assertTrue(reply.valid);self.assertFalse(reply.detail['applied'])
            self.assertGreater(reply.command.throttle,0)
        self.assertEqual(4,ep.core.follow.controller.step.call_count)
        self.assertEqual({f'request-{i}':1 for i in range(1,5)},ep.step_counts)
    def test_duplicate_does_not_call_again(self):
        ep=self.setup_core();wire=encode_scenario_request(self.request())
        ep.handle(wire)
        with self.assertRaises(Exception):ep.handle(wire)
        self.assertEqual({'request-1':1},ep.step_counts)
    def test_request_version_and_binding_not_interchangeable(self):
        ep=self.setup_core();r=self.request();wire=encode_scenario_request(r)
        wrong=json.loads(wire);wrong['schema']='autonomy.scenario.local_restart.v5'
        with self.assertRaises(ValueError):decode_scenario_request(json.dumps(wrong),self.binding)
        with self.assertRaises(ValueError):decode_scenario_request(wire,replace(self.binding,session_id='other'))
    def test_remote_target_tamper_rejected(self):
        ep=self.setup_core();r=self.request();reply=decode_scenario_reply(ep.handle(encode_scenario_request(r)),r)
        d=dict(reply.detail);d['target']=dict(d['target'],speed_mps=35.)
        with self.assertRaises(ValueError):encode_scenario_reply(replace(reply,detail=d),r)
    def test_production_profile_route_core(self):
        b=load_stationary_lead_bridge(ROOT,profile=PROFILE,requested_speed_mps=20/3.6)
        self.assertIsNotNone(b.driving_constraint);self.assertIsNone(b.conflict_constraint)
        self.assertGreater(b.follow.route.length,110.)
        c=load(ROOT)
        self.assertLess(c['geometry_crossing']['centerline_distance_m'],.3)
        self.assertGreater(c['signal_stop']['progress_m']-2.45-18.2246-20/3.6*2,20.)
    def test_cruise_release_requires_reached20_two_seconds_green(self):
        gate=CruiseRelease(load(ROOT));f=20
        for _ in range(42):
            e,_,c,o=fixture.inputs(f,speed=19/3.6);f+=1
            self.assertFalse(gate.observe(e,c,o))
        e,_,c,o=fixture.inputs(f,speed=20/3.6)
        self.assertTrue(gate.observe(e,c,o));f+=1
        e,_,c,o=fixture.inputs(f,speed=20/3.6)
        self.assertFalse(gate.observe(e,c,o))
    def test_scope_cap_does_not_change_old_profiles(self):
        from autonomy.adapters.scenario_live3_authority import scope_for
        p=scope_for(PROFILE)
        self.assertEqual(1600,p['normal_cycles']);self.assertTrue(p['normal_driving_authorized'])
        self.assertEqual(361,scope_for('remote_follow_limited_v1')['normal_cycles'])
        self.assertFalse(scope_for('phase_brake_only_live3_v1')['normal_driving_authorized'])
    def test_actual_runtime_xosc_writer(self):
        from autonomy.adapters.scenario_runtime import prepare_xosc
        import xml.etree.ElementTree as ET
        with tempfile.TemporaryDirectory() as tmp:
            path=prepare_xosc(ROOT,tmp,'test-not-actual',follow_window=True,driving=True)
            tree=ET.parse(path)
            self.assertEqual('2.5',tree.find('.//Story/Act/ManeuverGroup/Maneuver/Event//AbsoluteTargetSpeed').get('value'))
            self.assertFalse(tree.findall(".//Actors/EntityRef[@entityRef='hero']"))

if __name__=='__main__':unittest.main()
