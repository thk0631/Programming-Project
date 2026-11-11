"""P1C saved XOSC + local carla.Map only. No Client, World, ROS or WSL."""
from pathlib import Path
from types import SimpleNamespace as NS
import hashlib
import itertools
import json
import math
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

try:
    import carla
except ImportError:
    carla=None
from autonomy.scenario_signal_trial import load,geometry,supervision
from autonomy.adapters.scenario_turn_geometry import body_geometry
from autonomy.adapters.scenario_signal_trial import SignalTrialActuation
from autonomy.adapters.scenario_actuation import ScenarioActuation
from autonomy.adapters.m3_urban_route import validate_urban_route
from autonomy.m3_urban_ego import project_static
from autonomy.types import Point
from autonomy.sensor_contract import SimulationClock

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'results/m4/m4sr-live3-0cf2c84881aa4f2b8dd9595c5392970a/scenario.xosc'
MAP=ROOT/'results/analysis/2026-10-12-m4-system-integration/resume-82/package/_references/Town02.xodr'

def raw_actor(role):
    tree=ET.parse(RAW)
    # Official SR openscenario_configuration: CARLA: sets native y/yaw mode.
    assert tree.find('FileHeader').get('description').startswith('CARLA:')
    b=tree.find(f"Entities/ScenarioObject[@name='{role}']/Vehicle/BoundingBox")
    c=b.find('Center');d=b.find('Dimensions')
    box=carla.BoundingBox(carla.Location(**{k:float(c.get(k)) for k in ('x','y','z')}),
        carla.Vector3D(float(d.get('length'))/2,float(d.get('width'))/2,float(d.get('height'))/2))
    p=tree.find(f"Storyboard/Init/Actions/Private[@entityRef='{role}']//WorldPosition")
    t=carla.Transform(carla.Location(**{k:float(p.get(k)) for k in ('x','y','z')}),
        carla.Rotation(yaw=math.degrees(float(p.get('h')))))
    return NS(id=112 if role=='hero' else 113,bounding_box=box),NS(get_transform=lambda:t)

def positioned(role,p,dx=0.,dy=0.,yaw_delta=0.):
    actor,_=raw_actor(role)
    t=carla.Transform(carla.Location(p['x_m']+dx,-p['y_m']+dy,.5),
        carla.Rotation(yaw=-math.degrees(p['yaw_rad'])+math.degrees(yaw_delta)))
    return actor,NS(get_transform=lambda:t)

@unittest.skipIf(carla is None,'Requires already-installed local CARLA Map library; no server')
class GeometryTests(unittest.TestCase):
    report={'scope':'RECONSTRUCTION_NOT_HISTORICAL_ACTOR_SNAPSHOT','client_rpc':0,'world_tick':0}

    @classmethod
    def setUpClass(cls):
        cls.map=carla.Map('Town02-local',MAP.read_text(encoding='utf8'))
        cls.prepared=load(ROOT);cls.plan=supervision(ROOT,cls.prepared,None)
        cls.report['inputs']={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (RAW,MAP)}
        assert hashlib.sha256(MAP.read_bytes()).hexdigest()==cls.plan.document['xodr_sha256']

    def details(self,actor,state):
        t=state.get_transform();rows=[]
        for i,v in enumerate(actor.bounding_box.get_world_vertices(t)):
            w=self.map.get_waypoint(v,project_to_road=True,lane_type=carla.LaneType.Driving)
            center=w.transform;angle=math.radians(center.rotation.yaw)
            lateral=-math.sin(angle)*(v.x-center.location.x)+math.cos(angle)*(v.y-center.location.y)
            p=project_static(self.plan.route,Point(v.x,-v.y,v.z))
            rows.append(dict(index=i,xyz_carla=[v.x,v.y,v.z],tuple=[w.road_id,w.lane_id,w.junction_id],
                s=w.s,lane_type=str(w.lane_type),lane_width_m=w.lane_width,lateral_m=lateral,
                route_progress_m=p.s,route_lateral_m=p.lateral,is_junction=w.is_junction))
        return dict(center=[t.location.x,t.location.y,t.location.z],heading_deg=t.rotation.yaw,
            length_m=actor.bounding_box.extent.x*2,width_m=actor.bounding_box.extent.y*2,vertices=rows)

    def test_original_monitor_failure_reproduced_with_actual_map(self):
        rows={role:self.details(*raw_actor(role)) for role in ('hero','lead')}
        self.assertTrue(all(v['tuple']==[5,1,-1] for v in rows['hero']['vertices']))
        bad=next(v for v in rows['lead']['vertices'] if v['tuple']!=[5,1,-1])
        self.assertEqual((4,[224,1,188]),(bad['index'],bad['tuple']))
        with self.assertRaisesRegex(ValueError,'TURN_BODY_LANE_NOT_APPROVED'):
            body_geometry(self.plan,*raw_actor('lead'),self.map,carla)
        self.report['original']=rows
        self.report['first_reconstructed_failure']=dict(role='monitor',actor_id=113,vertex=bad,
            expected=[5,1,-1],historical_frame=114310,frame_role='first recorded callback; vertex is reconstruction')

    def test_repaired_bodies_and_canonical_route(self):
        self.assertAlmostEqual(29.,self.prepared.route.length,places=3)
        proof=validate_urban_route(self.map,geometry(ROOT,self.prepared))
        records={}
        for role,p in (('hero',self.prepared.start),('lead',self.prepared.stationary_actor)):
            actor,state=positioned(role,p); margin,lanes=body_geometry(self.plan,actor,state,self.map,carla)
            self.assertGreater(margin,1.);self.assertEqual([[5,1,-1]]*8,lanes)
            records[role]=self.details(actor,state)
        self.report['repaired']=records;self.report['canonical_route']=proof

    def test_full_body_spawn_tolerance_and_endpoint_gap(self):
        # Same .5m placement/.05rad heading and .5m endpoint tolerance; no relaxation.
        p=self.prepared.stationary_actor; margins=[];gaps=[]
        for dx,dy,yaw in itertools.product((-.5,0.,.5),(-.5,0.,.5),(-.05,0.,.05)):
            if math.hypot(dx,dy)>.5:continue
            actor,state=positioned('lead',p,dx,dy,yaw)
            margin,lanes=body_geometry(self.plan,actor,state,self.map,carla)
            self.assertGreater(margin,0.);self.assertEqual([[5,1,-1]]*8,lanes)
            margins.append(min(v['s'] for v in self.details(actor,state)['vertices']))
        # Worst longitudinal uncertainty: endpoint .5m downstream, monitor .5m upstream.
        heading=self.prepared.end['yaw_rad'];fx,fy=math.cos(heading),-math.sin(heading)
        for ey,ny in itertools.product((-.05,0.,.05),repeat=2):
            ea,es=positioned('hero',self.prepared.end,.5*fx,.5*fy,ey)
            na,ns=positioned('lead',p,-.5*fx,-.5*fy,ny)
            front=max(v.x*fx+v.y*fy for v in ea.bounding_box.get_world_vertices(es.get_transform()))
            rear=min(v.x*fx+v.y*fy for v in na.bounding_box.get_world_vertices(ns.get_transform()))
            gaps.append(rear-front)
        self.assertGreater(min(gaps),self.prepared.config['minimum_actor_gap_m'])
        self.report['tolerance_proof']=dict(min_monitor_vertex_road_s=min(margins),worst_bumper_gap_m=min(gaps),
            required_gap_m=2.,placement_m=.5,heading_rad=.05,endpoint_tolerance_m=.5,
            scope='STATIC_BOUNDED_GEOMETRY; settling/motion still require actual readback')

    def test_adjacent_lane_junction_and_true_lateral_exit_still_block(self):
        for role,p,dx,dy in [('lead',self.prepared.stationary_actor,-4.,0.),
                ('hero',self.prepared.start,0.,-4.),('hero',self.prepared.start,0.,2.)]:
            with self.subTest(role=role,dx=dx,dy=dy):
                try:margin,_=body_geometry(self.plan,*positioned(role,p,dx,dy),self.map,carla)
                except ValueError:continue
                self.assertLess(margin,0.)  # existing supervisor rejects a projected-but-outside body

    def test_invalid_vertex_and_missing_waypoint_fail_closed(self):
        actor,state=positioned('hero',self.prepared.start)
        bad=NS(id=actor.id,bounding_box=NS(get_world_vertices=lambda _: [NS(x=float('nan'),y=0.,z=0.)]*8))
        with self.assertRaisesRegex(ValueError,'INVALID_BODY_CORNER'):body_geometry(self.plan,bad,state,self.map,carla)
        with self.assertRaisesRegex(ValueError,'TURN_BODY_LANE_UNKNOWN'):
            body_geometry(self.plan,actor,state,NS(get_waypoint=lambda *a,**k:None),carla)

    def test_official_collector_blocks_before_return_and_records_role_frame_tuple(self):
        b=SignalTrialActuation.__new__(SignalTrialActuation); b.api=carla;b.signal_supervision_plan=self.plan;b.route=self.plan.route;b.world=NS(get_map=lambda:self.map)
        b.ego,e=raw_actor('hero');b.lead,n=raw_actor('lead');b.ego_id=b.ego.id;b.lead_id=b.lead.id
        # Same-snapshot actor handles, with no live world and no extra tick.
        for s in (e,n):s.get_velocity=lambda:NS(x=0.,y=0.,z=0.)
        b._same_frame_actors=lambda _: (e,n);b.events=__import__('queue').Queue();b.collisions=[]
        b.collision_sensors=[NS(is_alive=True,is_listening=True)]*2;b.intersection=False
        b.preparation=NS(ready=False);b._start_clock=SimulationClock(1.,1);b.last_clock=None;b._gt_hint=0
        b.last_application=None;b.last_truth=None;b.moving_crossing=False
        b.world.get_actors=lambda:NS(filter=lambda _:[]);b.ego.is_at_traffic_light=lambda:False
        records=[];b._record=records.append
        with patch('autonomy.adapters.scenario_actuation.M3DetectorAdapter.gap_gt_record',return_value={}):
            with self.assertRaisesRegex(ValueError,'TURN_BODY_LANE_NOT_APPROVED'):b._collect(SimulationClock(268.477164093405,114310))
        failure=next(x for x in records if x['status']=='FAIL')
        self.assertEqual(('lead',113,4),(failure['actor_role'],failure['actor_id'],failure['first_failed_vertex']))
        self.assertEqual(114310,failure['clock']['frame']);self.assertEqual(224,failure['vertices'][-1]['waypoint']['road_id'])
        self.report['collector_diagnostic']=failure

    def test_p1d_body_checks_unchanged_on_saved_left_right_geometry(self):
        for path in ('config/m3_urban_town02_candidate.json','config/scenarios/p1d_right_town02_candidate.json'):
            d=json.loads((ROOT/path).read_bytes());p=d['route'][20]
            from autonomy.route import Route
            plan=NS(document=d,route=Route([Point(v['x_m'],v['y_m'],v['z_m']) for v in d['route']]))
            actor,state=positioned('hero',p)
            b=ScenarioActuation.__new__(ScenarioActuation);b.api=carla
            direct=body_geometry(plan,actor,state,self.map,carla)
            self.assertGreater(direct[0],0.)
            self.assertEqual(direct,b._body_geometry(plan,actor,state,self.map,SimulationClock(1.,1),'ego'))

if __name__=='__main__':unittest.main()
