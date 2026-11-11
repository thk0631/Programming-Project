"""Production SR/peer/core/Controller observation mode with external physics/Bus only."""
import json,math,os,unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import test_f01_live_entry as entry
from autonomy.adapters.scenario_observation import POLICY,selected

OLD_APPROVAL=entry.approval

def approval():
    a=OLD_APPROVAL();a['observation_policy']=dict(POLICY);return a

class Scene(entry.Scene):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        for actor,end,z,vz in ((self.ego,26,.38,-2.45),(self.lead,30,.3,-1.9),(self.walker,28,1.1715,-.4)):
            oldpose=actor.get_transform;oldvelocity=actor.get_velocity
            def pose(actor=actor,z=z,old=oldpose):
                t=old();t.location.z=z;return t
            def velocity(actor=actor,end=end,vz=vz,old=oldvelocity):
                v=old();v.z=vz if self.frame<end else 0.;return v
            actor.get_transform=pose;actor.get_velocity=velocity
        self.walker.bounding_box=NS(get_world_vertices=lambda t:[NS(x=t.location.x+x,y=t.location.y+y,z=t.location.z+z)
            for x in (-.25,.25) for y in (-.25,.25) for z in (-.93,.93)])

def rig(label):
    with patch.object(entry,'approval',approval),patch.object(entry,'Scene',Scene):return entry.rig('observe-'+label)

def stop(r):
    o=r.boundary.debug_observe
    (r.boundary.output.parent/POLICY['user_stop']).write_text(json.dumps(dict(run_id=r.boundary.session_id,action='STOP')),encoding='utf-8')
    if r.loop.lease:r.raw.emit()
    r.loop.step()
    if r.loop.termination.result is None:r.world.tick();r.loop.step()
    return r.loop.termination.result

class ObservationTests(unittest.TestCase):
    def test_three_actor_settling_first_real_control_and_user_stop(self):
        r=rig('first')
        try:
            b=r.boundary;o=b.debug_observe
            self.assertTrue(b.preparation.ready,b.preparation.summary())
            self.assertEqual(5.,b.preparation.timeout_s)
            self.assertGreaterEqual(b.preparation.since.frame,30)
            self.assertEqual(-2.45,b.geometry_first['bodies']['ego']['velocity_mps'][2])
            self.assertEqual([0.],b.geometry_first['bodies']['ego']['speed_horizontal_mps'])
            self.assertAlmostEqual(.2415,b.geometry_first['road']['bbox_bottom_height_m'])
            self.assertEqual(1,b.normal_requests)
            self.assertEqual(1,len(r.controller_calls));self.assertEqual(3,len(r.phase.link.records))
            self.assertNotIn('F01_GT_SPEED_CAP',o.violation_counts)
            r.step(.03)
            self.assertGreater(r.raw.ego.commands[-1].throttle,0.)
            result=stop(r)
            self.assertTrue(result['brake_confirmed'],result)
            self.assertEqual('DEBUG_USER_STOP',result['reason']);self.assertFalse(result['formal_pass'])
        finally:r.close()

    def test_risk_hold_continues_full_sixty_seconds(self):
        r=rig('full-window')
        try:
            for _ in range(45):r.step(r.raw.progress+.03)
            self.assertEqual(1,r.parameters['projectF01Start'])
            r.backend.person=True;r.raw.walk(1.)
            for _ in range(2):c=r.step(r.raw.progress+.03)
            self.assertEqual((0.,1.),(c.throttle,c.brake))
            for delta in (.015,.005,0.):r.step(r.raw.progress+delta)
            r.backend.person=False;r.raw.walk(3.)
            for _ in range(26):r.step()
            self.assertTrue(r.boundary.trial.summary()['complete'],r.boundary.trial.summary())
            o=r.boundary.debug_observe;completed_at=r.raw.frame
            while (r.raw.frame*.05-o.start.timestamp_s)<60.-1e-7:
                c=r.step();self.assertEqual((0.,1.),(c.throttle,c.brake))
                self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            self.assertGreater(r.raw.frame-completed_at,1000)
            result=r.terminal()
            self.assertEqual('DEBUG_OBSERVATION_COMPLETE',result['reason'])
            n=r.boundary.normal_requests
            self.assertEqual(n,len(r.controller_calls));self.assertEqual(n,r.boundary.normal_confirmations)
            self.assertEqual([1]*n,list(r.core.service.endpoint.step_counts.values()))
            self.assertEqual(r.core.service.endpoint.step_counts,r.peer.service.tracker.consumed)
            self.assertEqual(3*n,len(r.phase.link.records));self.assertTrue(result['brake_confirmed'])
            out=Path(os.environ['ROUTE_BINDING_EVIDENCE']);out.mkdir(parents=True,exist_ok=True)
            (out/'full-window.json').write_text(json.dumps(dict(normal=n,controller=n,apply=n,readback=n,ack=3*n,terminal=result,trial=r.boundary.trial.summary(),actual='NOT_RUN'),indent=2),encoding='utf-8')
        finally:r.close()
        self.assertTrue(all(not s.is_alive for s in r.raw.sensors));self.assertEqual(1,r.worker_stops)

    def test_driving_violations_record_without_brake_override_or_early_exit(self):
        r=rig('violations')
        try:
            b=r.boundary;before=b.normal_requests
            b._collision('ego',NS(frame=r.raw.frame,timestamp=r.raw.frame*.05,other_actor=NS(id=114)))
            r.raw.walker.x=r.raw.ego.x;r.raw.walker.y=r.raw.ego.y
            roadmap=r.raw.get_map()
            old=roadmap.get_waypoint
            def outside(*a,**kw):
                w=old(*a,**kw);w.road_id=99;return w
            roadmap.get_waypoint=outside;r.raw.get_map=lambda:roadmap;b.npc_map=roadmap
            for _ in range(4):r.step(r.raw.progress+.08)
            self.assertEqual(before+4,b.normal_requests)
            self.assertIsNone(r.loop.termination.request)
            self.assertFalse(r.phase.guard.fault.is_set())
            self.assertFalse(b.supervisor_interventions)
            self.assertIn('F01_GT_SPEED_CAP',b.debug_observe.violation_counts)
            self.assertIn('F01_GT_TWO_METRE_VETO',b.debug_observe.violation_counts)
            self.assertTrue(any('COLLISION' in k for k in b.debug_observe.violation_counts))
            self.assertTrue('BODY_OR_ROUTE_VIOLATION' in b.debug_observe.violation_counts)
            roadmap.get_waypoint=lambda *a,**kw:None
            r.step(r.raw.progress+.03)
            self.assertIsNone(r.loop.termination.request)
            self.assertIsNone(b.geometry_latest['road']['bbox_bottom_height_m'])
            self.assertEqual('DEBUG_COMPLETED_WITH_VIOLATIONS',stop(r)['status'])
        finally:r.close()

    def test_control_faults_brake_once_then_observe_without_normal_restart(self):
        for kind in ('world','stale','missing','readback','nonfinite'):
            with self.subTest(kind=kind):
                r=rig('fault-'+kind)
                try:
                    if kind in ('world','stale'):
                        send=r.peer.io.send
                        def corrupt(wire):
                            v=json.loads(wire)
                            if kind=='world':v['payload']['binding']['world_id']+=1
                            else:
                                for e in v['payload']['pedestrian']['evidence']:e['stamp']['frame']-=5
                            return send(json.dumps(v))
                        r.peer.io.send=corrupt
                    if kind=='missing':r.core.io.send=lambda *a:None
                    if kind=='nonfinite':r.raw.walker.x=float('nan')
                    r.raw.emit();r.loop.step()
                    if kind=='readback':
                        r.world.tick()
                        with patch.object(r.raw.ego,'get_control',return_value=entry.flow.common.API.VehicleControl(throttle=.8,brake=0.,steer=0.)):
                            r.loop.step()
                    self.assertIsNotNone(r.loop.termination.request)
                    if not r.boundary.debug_observe.hold:r.world.tick();r.loop.step()
                    self.assertTrue(r.boundary.debug_observe.hold)
                    self.assertIsNone(r.loop.termination.result,str(r.loop.termination.result))
                    n=len(r.controller_calls);applies=len(r.raw.ego.commands)
                    for _ in range(6):r.world.tick();r.loop.step()
                    self.assertEqual(n,len(r.controller_calls));self.assertEqual(applies,len(r.raw.ego.commands))
                    self.assertGreaterEqual(r.boundary.debug_observe.observation_ticks,6)
                    self.assertTrue(r.phase.guard.fault.is_set());self.assertIsNone(r.loop.termination.result)
                    self.assertEqual('DEBUG_USER_STOP',stop(r)['reason'])
                finally:r.close()

    def test_preparation_five_second_budget_and_braked_observation(self):
        class Slow(Scene):
            def __init__(self,*a,**kw):
                super().__init__(*a,**kw)
                self.walker.get_velocity=lambda:NS(x=0.,y=0.,z=-.4 if self.frame<90 else 0.)
        class Never(Slow):
            def __init__(self,*a,**kw):
                super().__init__(*a,**kw);self.walker.get_velocity=lambda:NS(x=0.,y=0.,z=-.4)
        for cls in (Slow,Never):
            with self.subTest(scene=cls.__name__),patch.object(entry,'approval',approval),patch.object(entry,'Scene',cls):r=entry.rig('observe-prep-'+cls.__name__)
            try:
                for _ in range(100):
                    if r.boundary.normal_requests or r.boundary.debug_observe.hold:break
                    r.step()
                if cls is Slow:
                    self.assertTrue(r.boundary.preparation.ready)
                    self.assertGreaterEqual(r.boundary.preparation.since.frame,90)
                    self.assertEqual(1,r.boundary.normal_requests)
                else:
                    self.assertFalse(r.boundary.preparation.ready)
                    self.assertEqual('PHYSICS_SETTLING_TIMEOUT',r.boundary.preparation.reason)
                    self.assertEqual('PREPARATION_NOT_READY',r.boundary.preparation.state)
                    self.assertEqual(0,r.boundary.normal_requests)
                    r.loop.step()  # Rig.step already consumed the first observation permit.
                    for _ in range(5):r.world.tick();r.loop.step()
                    self.assertIsNone(r.loop.termination.result)
                    self.assertGreater(r.boundary.debug_observe.observation_ticks,0)
                self.assertEqual('DEBUG_USER_STOP',stop(r)['reason'])
            finally:r.close()

    def test_explicit_contract_and_sr_parameter_events_xsd(self):
        import ast,operator,re,tempfile
        from lxml import etree
        from autonomy.adapters import scenario_live3_authority as auth
        from autonomy.adapters.scenario_runtime import prepare_xosc
        auth.validate(approval())
        self.assertFalse(selected(OLD_APPROVAL()))
        for change in ({'window_s':61.},{'preparation_s':6.},{'violations':'ABORT'},{'window_s':True}):
            with self.assertRaises(ValueError):auth.validate({**approval(),'observation_policy':{**POLICY,**change}})
        sr=entry.ROOT/'results/dependencies/scenario_runner-v0.9.16/srunner'
        ns=dict(re=re,operator=operator,AtomicCondition=type('AtomicCondition',(),{'__init__':lambda self,*a:None}),
            py_trees=NS(common=NS(Status=NS(RUNNING='RUNNING',SUCCESS='SUCCESS'))))
        for file,cls in (('tools/openscenario_parser.py','ParameterRef'),('scenariomanager/scenarioatomics/atomic_trigger_conditions.py','CheckParameter')):
            path=sr/file;module=ast.parse(path.read_text(encoding='utf-8'))
            node=next(n for n in module.body if isinstance(n,ast.ClassDef) and n.name==cls)
            exec(compile(ast.Module(body=[node],type_ignores=[]),str(path),'exec'),ns)
        r=rig('npc-events')
        try:
            ns['CarlaDataProvider']=NS(get_osc_global_param_value=lambda key:r.parameters.get(key,0))
            with tempfile.TemporaryDirectory() as d:
                x=prepare_xosc(entry.ROOT,Path(d),'offline-observe',follow_window=True,prepared_endpoint=True,endpoint_live=True,endpoint_profile=entry.PROFILE,observation=True)
                tree=etree.parse(str(x));schema=etree.XMLSchema(etree.parse(str(sr/'openscenario/OpenSCENARIO.xsd')));schema.assertValid(tree)
                self.assertFalse(tree.findall('.//TraveledDistanceCondition'))
                self.assertEqual(1,len(tree.findall('.//Pedestrian')))
                for name in ('projectF01Start','projectF01End'):
                    condition=tree.find(".//ParameterCondition[@parameterRef='%s']"%name)
                    atom=ns['CheckParameter'](name,ns['ParameterRef'](condition.get('value')),operator.eq)
                    self.assertEqual('RUNNING',atom.update())
                    if name.endswith('Start'):
                        for _ in range(34):r.step(r.raw.progress+.03)
                    else:
                        # Horizontal travel only; change vertical origin without release.
                        old=r.raw.walker.get_transform
                        def vertical():
                            t=old();t.location.z+=3.;return t
                        r.raw.walker.get_transform=vertical;r.step()
                        self.assertEqual('RUNNING',atom.update())
                        r.raw.walk(0.);r.step();r.raw.walk(3.);r.step()
                    self.assertEqual('SUCCESS',atom.update())
                stop(r)
        finally:r.close()

    def test_debug_final_evaluation_never_formal_pass(self):
        from autonomy.adapters.scenario_runtime import finalize_result
        # Existing formal F01 assessor rejects missing risk/physical-stop/cleanup.
        entry.EntryTests('test_final_assessor_requires_f01_and_external_cleanup').test_final_assessor_requires_f01_and_external_cleanup()
        runtime,supervisor=entry.flow.endpoint_fixture.fixtures.RuntimeTests.finalization_evidence(self)
        counts={f'request-{i}':1 for i in range(1,23)}
        runtime.update(scope=entry.auth.ENDPOINT_SCOPE,ros2_in_control_path=True,world_restored=True,
            weather_precheck={'status':'PASS'},live3_termination={'status':'DEBUG_COMPLETED_WITH_VIOLATIONS','reason':'DEBUG_USER_STOP','brake_confirmed':True},
            diagnostic_requests=22,diagnostic_confirmations=22,actor_preparation={'ready':True},
            diagnostic_cleanup={'sensors':{'errors':[]}},pedestrian_trial={'status':'F01_NOT_VERIFIED','complete':False},
            endpoint={'route_binding':{'profile':entry.PROFILE},'pre_drive_brake_confirmed':True,'collision_cleanup':True},
            debug_observation={'policy':dict(POLICY),'violations':{'COLLISION':1},'control_fault':None},
            live3_cleanup={'consumed':counts,'ack_count':66,'errors':[],'context':{'status':'PASS'},
                'core':{'worker':{'status':'PASS'},'io':{'status':'PASS'}},
                'remote_core':{'status':'PASS','step_counts':counts,'stop_lf':True,'errors':[]}})
        result=finalize_result(runtime,supervisor)
        self.assertEqual('DEBUG_COMPLETED_WITH_VIOLATIONS',result['status'],result)
        self.assertFalse(result['formal_pass']);self.assertFalse(result['m4_complete'])
        self.assertFalse(result['f01_functional_evidence']['complete'])
        self.assertEqual('DEBUG_INCOMPLETE',finalize_result({**runtime,'world_restored':False},supervisor)['status'])

    def test_bad_parent_and_collision_callback_latch_control_not_observation(self):
        class BadParent(Scene):
            def __init__(self,moving,bad=None):super().__init__(moving,'parent')
        for kind in ('parent','callback'):
            with self.subTest(kind=kind):
                if kind=='parent':
                    with patch.object(entry,'approval',approval),patch.object(entry,'Scene',BadParent):r=entry.rig('observe-bad-parent')
                    r.loop.step()
                else:
                    r=rig('bad-callback');r.boundary._collision('ego',NS())
                    r.raw.emit();r.loop.step();r.world.tick();r.loop.step()
                try:
                    self.assertTrue(r.boundary.debug_observe.hold)
                    n=len(r.controller_calls)
                    if kind=='parent':self.assertEqual(0,n)
                    for _ in range(4):r.world.tick();r.loop.step()
                    self.assertEqual(n,len(r.controller_calls));self.assertIsNone(r.loop.termination.result)
                    self.assertEqual('DEBUG_USER_STOP',stop(r)['reason'])
                finally:r.close()

if __name__=='__main__':unittest.main()
