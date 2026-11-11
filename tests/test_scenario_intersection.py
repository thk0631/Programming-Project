"""R82 scene safety and completion tests. No Client, ROS or external processes."""
import copy,json,math,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace as NS
from autonomy.scenario_intersection import PROFILE,SCOPE,load
from autonomy.scenario_conflict import core_files,load_profile_config
from autonomy.adapters.scenario_live3_authority import scope_for
from autonomy.adapters.scenario_bridge import load_stationary_lead_layout,load_stationary_lead_bridge
from autonomy.adapters.scenario_runtime import prepare_xosc
from autonomy.adapters.scenario_termination import ConflictStopTermination
from autonomy.adapters import scenario_intersection_scene as scene
from autonomy.sensor_contract import SimulationClock
from test_scenario_crossing_motion import MotionTests

ROOT=Path(__file__).resolve().parents[1]

class IntersectionTests(unittest.TestCase):
    def setUp(self):self.c=load(ROOT)
    def test_explicit_profile_preserves_old_limits(self):
        s=scope_for(PROFILE);self.assertEqual((SCOPE,600,0),(s['scope'],s['normal_cycles'],s['max_positive_throttle_applications']))
        self.assertEqual(40,scope_for('moving_crossing_stop_v1')['normal_cycles'])
        self.assertEqual(20,scope_for('conflict_stop_diagnostic_v1')['normal_cycles'])
        self.assertEqual(361,scope_for('remote_follow_limited_v1')['normal_cycles'])
    def test_core_sensor_route_and_hash_binding(self):
        config,route=load_stationary_lead_layout(ROOT,PROFILE)
        self.assertEqual(8,config['actors']['hero'].get('road_id',8))
        self.assertIn(self.c['route_file'],core_files(PROFILE))
        cfg=load_profile_config(ROOT,PROFILE);self.assertTrue(cfg['continuity_enabled'])
        bridge=load_stationary_lead_bridge(ROOT,profile=PROFILE,conflict_config=cfg)
        self.assertEqual(route.length,bridge.follow.route.length)
        self.assertNotEqual(load_stationary_lead_layout(ROOT)[1].length,route.length)
    def test_runtime_xosc_reuses_proven_sr_control_not_broken_route_action(self):
        import xml.etree.ElementTree as ET
        with tempfile.TemporaryDirectory() as d:
            t=ET.parse(prepare_xosc(ROOT,d,'offline-only',follow_window=True,intersection=True))
            self.assertEqual(2,len(t.findall('.//Entities/ScenarioObject')))
            self.assertEqual(self.c['target_controller'],t.find(".//Private[@entityRef='lead']//Property[@name='module']").get('value'))
            self.assertEqual('2.0',t.find('.//Story//AbsoluteTargetSpeed').get('value'))
            self.assertFalse(t.findall('.//AssignRouteAction'))
            self.assertFalse(t.findall('.//SimulationTimeCondition[@value="18"]'))
            self.assertEqual('projectCrossingMove',t.find('.//Event/StartTrigger//ParameterCondition').get('parameterRef'))
    def test_signal_gate_and_missing_signal_fail_closed(self):
        state={'value':'Red'}
        a=NS(id=1,get_state=lambda:state['value'],get_elapsed_time=lambda:1.,get_green_time=lambda:10.)
        w=NS(get_traffic_light_from_opendrive_id=lambda i:a)
        self.assertFalse(scene.can_release(w,self.c)['ready']);state['value']='Green'
        self.assertTrue(scene.can_release(w,self.c)['ready']);a.get_elapsed_time=lambda:6.
        self.assertFalse(scene.can_release(w,self.c)['ready'])
        with self.assertRaisesRegex(RuntimeError,'NOT_VERIFIED'):scene.can_release(NS(get_traffic_light_from_opendrive_id=lambda i:None),self.c)
    def test_full_bbox_gap_not_longitudinal_projection(self):
        a=[(-1,-1),(-1,1),(1,1),(1,-1)];b=[(9,-1),(9,1),(11,1),(11,-1)]
        self.assertEqual(8,scene.footprint_gap(a,b));self.assertEqual(0,scene.footprint_gap(a,a))
    def termination(self,motion):
        phase,old=MotionTests().make_termination(motion)
        t=ConflictStopTermination(lambda:None,lambda r:None,phase,require_continuity=True,intersection=True,motion_evaluation=lambda:motion)
        t.proposals=old.proposals;t.activate(SimulationClock(0.,0));return phase,t
    def test_risk_and_motion_without_exit_cannot_finish(self):
        _,t=self.termination(dict(status='NOT_PASSED',first_motion_frame=1,first_motion_timestamp_s=0.,junction_entry_frame=2))
        self.assertIsNone(t.decision(SimulationClock(1.,6)))
    def test_full_traversal_and_after_entry_sensor_evidence_required(self):
        m=dict(status='PASS',first_motion_frame=1,first_motion_timestamp_s=0.,junction_entry_frame=5)
        _,t=self.termination(m);self.assertIsNone(t.decision(SimulationClock(1.,6)))
        m['junction_entry_frame']=2;self.assertEqual('CONFLICT_STOP_COMPLETE',t.decision(SimulationClock(1.,6)))
    def test_request_and_motion_upper_bounds(self):
        p,t=self.termination(dict(status='NOT_PASSED'))
        self.assertEqual('INTERSECTION_MOTION_WINDOW_EXPIRED',t.decision(SimulationClock(40.,800)))
        p.events=[dict(event='CYCLE_COMPLETE',epoch=i) for i in range(1,601)]
        self.assertEqual('CONFLICT_EVIDENCE_LIMIT_NOT_MET',t.decision(SimulationClock(30.,600)))

    def test_runtime_release_uses_actual_journal_signature_green_wait_and_timeout(self):
        # Execute the exact nested production callback with the REAL journal.
        # Only SR provider/parser and World are external doubles; no dispatch.
        import ast
        from autonomy.adapters.scenario_lifecycle import LifecycleJournal
        tree=ast.parse((ROOT/'src/autonomy/adapters/scenario_runtime.py').read_text())
        fn=next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=='release_crossing')
        fn.body=[n for n in fn.body if not isinstance(n,ast.ImportFrom) or n.module!='srunner.tools.openscenario_parser']
        state={'phase':'Red','parameter':0}
        light=NS(id=1,get_state=lambda:state['phase'],get_elapsed_time=lambda:1.,get_green_time=lambda:10.)
        provider=NS(update_osc_global_params=lambda p:state.update(parameter=p['projectCrossingMove']),get_osc_global_param_value=lambda n:state['parameter'])
        with tempfile.TemporaryDirectory() as d:
            runner=NS(root=ROOT,approval={'phase_brake_profile':PROFILE},world=NS(get_traffic_light_from_opendrive_id=lambda i:light),lifecycle=LifecycleJournal(d))
            env=dict(self=runner,provider=provider,ParameterRef=int,__package__='autonomy.adapters')
            exec(compile(ast.Module(body=[fn],type_ignores=[]),'production release_crossing','exec'),env)
            f=env['release_crossing'];self.assertFalse(f(SimulationClock(1.,20)));self.assertEqual(0,state['parameter'])
            state['phase']='Green';self.assertTrue(f(SimulationClock(1.05,21)));self.assertEqual(1,state['parameter'])
            with self.assertRaisesRegex(RuntimeError,'GREEN_WAIT_TIMEOUT'):f(SimulationClock(42.,840))
            records=[json.loads(x) for x in (Path(d)/'lifecycle-stages.jsonl').read_text().splitlines()]
            self.assertEqual('Green',records[1]['signal']['state'])

class InstalledMapTests(unittest.TestCase):
    """Installed CARLA geometry API only; never creates Client or World."""
    @classmethod
    def setUpClass(cls):
        import carla
        cls.api=carla;cls.c=load(ROOT)
        cls.map=carla.Map('Town02',Path('D:/CARLA/0.9.16/CarlaUE4/Content/Carla/Maps/OpenDrive/Town02.xodr').read_text())
        cls.light=NS(id=1,get_state=lambda:'Green',get_elapsed_time=lambda:1.,get_green_time=lambda:10.)
        cls.world=NS(id=123,get_map=lambda:cls.map,get_traffic_light_from_opendrive_id=lambda i:cls.light)
    def states(self,x=None,ego_offset=0.,yaw_offset=0.):
        api=self.api;c=self.c
        def one(role,id,xoverride=None,offset=0.):
            p=c['actors'][role];y=p['carla_y_m']
            xx=p['carla_x_m'] if xoverride is None else xoverride
            # Exact selected straight connection heading.
            if role=='lead':y+=(xx-p['carla_x_m'])*math.tan(p['carla_yaw_rad'])
            t=api.Transform(api.Location(x=xx+offset,y=y,z=.2),api.Rotation(yaw=math.degrees(p['carla_yaw_rad'])+(yaw_offset if role=='lead' else 0.)))
            a=NS(id=id,bounding_box=api.BoundingBox(api.Location(),api.Vector3D(x=2.45,y=.94,z=.75)))
            s=NS(get_transform=lambda:t,get_velocity=lambda:api.Vector3D(x=2. if role=='lead' and xoverride else 0.,y=0.,z=0.))
            return a,s
        e,es=one('hero',1,offset=ego_offset);n,ns=one('lead',2,x)
        return e,n,es,ns
    def rows(self):
        start=self.c['actors']['lead']['carla_x_m'];rows=[]
        for i in range(270):
            args=self.states(start+i*.1 if i else None)
            rows.append(scene.record(SimulationClock(i*.05,i),self.world,*args,self.c))
        return rows
    def test_actual_map_legal_connections(self):
        self.assertEqual('PASS',scene.verify_topology(self.world,self.api,self.c)['status'])
    def test_full_legal_straight_motion_and_body_exit(self):
        rows=self.rows();s=scene.summary(rows,self.c)
        self.assertEqual('PASS',s['status'],[(r['frame'],scene.safety_errors(r,self.c)) for r in rows if scene.safety_errors(r,self.c)][:3])
        self.assertTrue(s['complete_traversal']);self.assertLess(s['junction_entry_frame'],s['conflict_zone_frame'])
        self.assertGreater(s['junction_exit_frame'],s['conflict_zone_frame'])
        self.assertEqual('NOT_PASSED',scene.summary(rows[:100],self.c)['status'])
    def test_wrong_heading_offroad_red_entry_and_teleport_blocked(self):
        r=scene.record(SimulationClock(.05,1),self.world,*self.states(yaw_offset=90.),self.c)
        self.assertIn('INTERSECTION_BODY_CORRIDOR',scene.safety_errors(r,self.c))
        r=scene.record(SimulationClock(.05,1),self.world,*self.states(ego_offset=3.),self.c)
        self.assertIn('INTERSECTION_EGO_MOVED',scene.safety_errors(r,self.c))
        rows=self.rows();entry=next(r for r in rows if r['stage']=='JUNCTION');entry['signal']['state']='Red'
        self.assertEqual('NOT_PASSED',scene.summary(rows,self.c)['status'])
        rows=self.rows();rows[50]['target_xyz_m'][0]+=20
        self.assertEqual('NOT_PASSED',scene.summary(rows,self.c)['status'])

if __name__=='__main__':unittest.main()
