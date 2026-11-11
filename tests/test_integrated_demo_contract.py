"""Focused integrated contract gates; external APIs/bus are doubles, no Client."""
import copy,json,tempfile,unittest
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import carla
from test_integrated_demo_flow import Rig,Scene,ROOT
from autonomy.scenario_integrated import load_plan,NAME,require_guard,validate_lead_scope
from autonomy.adapters.scenario_integrated_runtime import SignalEnvironment
from autonomy.sensor_contract import SimulationClock
from autonomy.types import EgoState,Stamp,Source

class ContractTests(unittest.TestCase):
    def test_explicit_live_plan_manifest_and_authority(self):
        from test_scenario_live3_execution import approval
        from autonomy.adapters import scenario_live3_authority as auth
        from autonomy.adapters.scenario_observation import POLICY,selected
        from autonomy.ros2_contract import ScenarioBinding
        from autonomy.adapters.scenario_ros2_node import load_scenario_dds_core
        a=approval();a.update(auth.scope_for('remote_pedestrian_resume20_v1',NAME))
        a.update(requested_speed_kmh=20,criteria=auth.criteria_for(a['phase_brake_profile']),
            observation_policy={**POLICY,'window_s':180.},normal_cycle_deadline_mode='diagnostic_only')
        auth.validate(a,ROOT);self.assertTrue(selected(a))
        offline=load_plan(ROOT,a['session_id']);live=load_plan(ROOT,a['session_id'],live=True)
        self.assertNotEqual(offline.prepared.binding,live.prepared.binding)
        b=ScenarioBinding(a['run_id'],a['session_id'],17,112,live.prepared.binding.config_sha256)
        guard=NS(offline_only=True,phase_live_authority=None,phase_test_authority=None)
        with self.assertRaisesRegex(ValueError,'LIVE_AUTHORITY_REQUIRED'):require_guard(live,guard,b,'peer')
        authority=auth.LiveAuthority(auth._SEAL,ROOT,a,'1'*64,auth.Lease(580.,600.,lambda:0.),'core',b)
        guard.offline_only=False;guard.phase_live_authority=authority
        require_guard(live,guard,b,'core')
        # Constructor uses the real ROS2 node selection and exact live plan;
        # dummy I/O is not started and cannot contact ROS/CARLA.
        from autonomy.adapters.scenario_phase import PhaseGuard,RemotePhase
        guard=PhaseGuard(lambda:0.,live_authority=authority);RemotePhase(b,guard)
        io=NS(guard=guard,binding=b,role='core',offline_only=False)
        service=load_scenario_dds_core(ROOT,b,io,requested_speed_mps=20/3.6)
        self.assertEqual(NAME,service.endpoint.core.prepared_route.config['integration'])
        with self.assertRaises(ValueError):require_guard(offline,guard,b,'core')
        a['observation_policy']['window_s']=60.
        with self.assertRaisesRegex(ValueError,'OBSERVATION_POLICY'):auth.validate(a)

    def test_segment_lead_scope_and_local_heading(self):
        p=load_plan(ROOT,'offline-segments').prepared
        from autonomy.m3_urban_ego import project_static
        import math
        for station,active in ((89.,False),(90.,True),(110.,True),(117.,False),(180.,False)):
            q=p.route.at(station);other=p.route.at(station+.5)
            e=EgoState(q,1.,math.atan2(other.y_m-q.y_m,other.x_m-q.x_m),Stamp(Source.DERIVED,1.,20,True))
            self.assertEqual(active,validate_lead_scope(p,e,object() if active else None))
            with self.assertRaises(ValueError):validate_lead_scope(p,e,None if active else object())
        e=replace(e,position=p.route.at(100.),yaw_rad=0.)
        with self.assertRaisesRegex(ValueError,'NOT_ALIGNED'):validate_lead_scope(p,e,object())

    def test_environment_unknown_red_and_restore_need_fresh_snapshot(self):
        scene=Scene(load_plan(ROOT,'offline-environment'))
        env=scene.environment;env.readback(SimulationClock(scene.frame*.05,scene.frame))
        scene.lights['465'].state=carla.TrafficLightState.Red
        with self.assertRaisesRegex(RuntimeError,'STATE_VETO:465'):env.readback(SimulationClock(scene.frame*.05,scene.frame))
        self.assertEqual('PENDING_NEXT_FRAME',env.close()['status'])
        self.assertEqual('RESTORE_NOT_VERIFIED',env.confirm_restore()['status'])
        scene.tick()  # external asynchronous snapshot, not an extra SR owner
        self.assertEqual('PASS',env.confirm_restore()['status'])
        self.assertEqual([10.,3.,2.],scene.lights['465'].times)

    def test_stale_mixed_session_and_parent_stop_before_core(self):
        for kind in ('stale','session','parent'):
            with self.subTest(kind=kind):
                r=Rig('negative-'+kind)
                try:
                    r.raw.emit();lease=r.loop.lease
                    if kind=='parent':next(s for s in lease.owned if s.type_id.endswith('radar')).parent=r.raw.lead
                    elif kind=='session':lease.session_id+='-wrong'
                    else:
                        rows=[lease.front_queue.get_nowait() for _ in range(2)]
                        for k,v in rows:
                            if k=='rgb':v=replace(v,packet=replace(v.packet,stamp=replace(v.packet.stamp,frame=v.packet.stamp.frame-1,timestamp_s=v.packet.stamp.timestamp_s-.05)))
                            lease.front_queue.put_nowait((k,v))
                    n=len(r.core.endpoint.step_counts);r.loop.step()
                    self.assertTrue(r.pg.fault.is_set());self.assertEqual(n,len(r.core.endpoint.step_counts))
                    self.assertEqual(1.,r.raw.ego.commands[-1].brake)
                finally:r.close()

    def test_confirmed_diagnostics_and_retired_lead_signal_supervision(self):
        from autonomy.adapters.scenario_integrated_runtime import IntegratedActuation
        from autonomy.adapters.scenario_pedestrian_trial import PedestrianTrialActuation
        r=Rig('confirmed-diagnostics')
        try:
            self.assertEqual(r.boundary.normal_confirmations,len(r.boundary.integration_rows))
            row=r.boundary.integration_rows[-1]
            self.assertEqual(row['clock']['frame']+1,row['readback_clock']['frame'])
            r.raw.lead.is_alive=False;r.raw.actors.pop(r.raw.lead.id,None)
            r.boundary.npc_schedule.lead_ended=True
            r.raw.ego.get_traffic_light=lambda:r.raw.lights['475']
            gt={'traffic':{'relevant_signal':True,'other_vehicles':[]}}
            with patch.object(PedestrianTrialActuation,'_supervise',side_effect=lambda value,**kw:value):
                checked=IntegratedActuation._supervise(r.boundary,gt)
            self.assertTrue(checked['traffic']['expected_prepared_turn_signal'])
        finally:r.close()

    def test_missing_readback_no_ack_or_next_normal_step(self):
        r=Rig('negative-readback')
        try:
            r.raw.emit();r.loop.step();r.world.tick()
            n=len(r.core.endpoint.step_counts);acks=len(r.phase.link.records);confirmed=r.boundary.normal_confirmations
            with patch.object(r.raw.ego,'get_control',side_effect=RuntimeError('EXTERNAL_READBACK_UNAVAILABLE')):r.loop.step()
            self.assertEqual(n,len(r.core.endpoint.step_counts));self.assertEqual(acks,len(r.phase.link.records))
            self.assertEqual(confirmed,r.boundary.normal_confirmations);self.assertTrue(r.pg.fault.is_set())
        finally:r.close()

    def test_depth_invalid_cannot_grant_initial_acceleration(self):
        r=Rig('negative-depth')
        try:
            r.raw.depth_invalid=True;r.raw.emit();r.loop.step()
            self.assertEqual(0.,r.raw.ego.commands[-1].throttle)
            self.assertEqual(1.,r.raw.ego.commands[-1].brake)
        finally:r.close()

if __name__=='__main__':unittest.main()
