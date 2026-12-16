"""Offline checks of motion, independent LiDAR evidence and mission geometry."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock

import numpy as np

import preview_alpha_visit as demo
from sketch_encounters import KINDS


class LidarPanelTests(unittest.TestCase):
    def test_full_range_in_every_direction(self):
        angles = np.deg2rad(np.arange(360))
        points = demo.LIDAR_RANGE_M*np.column_stack((np.cos(angles),np.sin(angles)))
        panel = demo.lidar_panel(points)
        self.assertEqual(panel.shape,(150,140,3))
        for x,y in np.rint([70,82]+65*np.column_stack((np.sin(angles),-np.cos(angles)))).astype(int):
            self.assertTupleEqual(tuple(panel[y,x]),(0,255,185))
        self.assertEqual(demo.lidar_panel(points[:0]).shape,panel.shape)


class StandVisionTests(unittest.TestCase):
    def setUp(self):
        self.bay = np.array([-275.5,-31.25])
        self.sensor = demo.sketch_rgb.StandVision({'델타 2':self.bay},{'델타 2':self.bay-[22.,0.]})
        self.image = np.full((400,800,3),160,np.uint8)
        self.image[194:208,370:430] = 0
        self.cloud = self.bay+np.array([[6.7,.3],[6.7,-.3],[1.,0.],[-2.,.5]])

    def feed(self,i,angle=0,delay=2,cloud=None):
        pose = (self.bay+[40.,0.],np.pi-np.deg2rad(angle))
        self.sensor.prepare(i,pose,{angle:(i-delay,self.image)})
        self.sensor.update(self.cloud if cloud is None else cloud)

    def test_all_views_require_stationary_lidar(self):
        for angle in (0,90,180,-90):
            self.sensor = demo.sketch_rgb.StandVision({'bay':self.bay},{'bay':self.bay-[22.,0.]})
            for i in range(12):
                self.feed(i,angle)
            self.assertTrue(self.sensor.stationary(self.bay,1.))
            self.feed(12,angle,cloud=self.cloud+[.6,0.])
            self.assertFalse(self.sensor.stationary(self.bay,1.1))
            self.feed(13,angle,cloud=np.empty((0,2)))
            self.assertFalse(self.sensor.confirmed)

    def test_rgb_confirmation_precedes_overtake_classification(self):
        bay = np.array([203.,-149.])
        route = np.column_stack((np.full(180,198.),-76.+np.arange(180)*.4))
        sensor = demo.Yield(np.zeros(180),route,{'bay':bay},{'bay':bay-[0.,22.]}).perception
        sensor.vision = demo.sketch_rgb.StandVision(sensor.bays,sensor.hangars)
        for i in range(9):
            # Only eight valid edge scans, but six matched rear images.
            sensor.vision.prepare(i,(bay+[0.,40.],np.pi/2),{180:(i-2,self.image)})
            extent = np.linspace(-6.+.6*i,6.73 if i else 4.9,28)
            tracks = sensor.update(bay+np.column_stack((np.zeros(28),extent)),0,.08*i)
            self.assertFalse(tracks)
        self.assertIsNotNone(sensor.tracks[0].velocity())
        self.assertEqual(sensor.vision.confirmed,{'bay'})
        self.assertEqual(sensor.vision.rejected,{'bay'})

    def test_stand_axes_are_map_relative(self):
        for axis in (np.array([0.,1.]),np.array([0.,-1.]),np.array([-1.,0.])):
            self.sensor = demo.sketch_rgb.StandVision({'new':self.bay},{'new':self.bay-22*axis})
            local = self.cloud-self.bay
            cloud = self.bay+local@np.array([axis,[-axis[1],axis[0]]])
            for i in range(12):
                self.feed(i,180,cloud=cloud)
            self.assertEqual(self.sensor.confirmed,{'new'})
            self.sensor.prepare(12,None,{180:(10,self.image)})
            self.sensor.update(cloud)
            self.assertFalse(self.sensor.confirmed)

    def test_unrelated_fresh_image_cannot_keep_stale_lock(self):
        for i in range(12):
            self.feed(i,-90)
        self.assertTrue(self.sensor.confirmed)
        for i in range(12,20):
            self.sensor.prepare(i,(self.bay+[40.,0.],np.pi),{180:(i-2,self.image)})
            self.sensor.update(self.cloud)
        self.assertFalse(self.sensor.confirmed)

    def test_unmatched_or_blank_images_cannot_confirm(self):
        for i in range(12):
            self.feed(i,delay=5)
        self.assertFalse(self.sensor.confirmed)
        self.image[:]=160
        for i in range(12,26):
            self.feed(i)
        self.assertFalse(self.sensor.confirmed)


class EncounterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        xml = Path(__file__).resolve().parents[1]/'maps/sketch_town_wide.xodr'
        cls.town = demo.carla.Map('map',xml.read_text())
        cls.roads = demo.vehicle_network(cls.town)[0]
        cls.layout = tuple(demo.placements(cls.town))

    def test_hangars_control_has_eight_fixed_models(self):
        hangars = dict(demo.named_hangars(self.layout))
        sim = demo.Traffic(hangars,42,'station',tuple(hangars),tour=True)
        for t in (0.,20.,80.):
            sim.update(None,t,np.zeros(2),0,10000,())
            self.assertEqual(len(sim.tracks),8)
            self.assertFalse(sim.announced or sim.events)
            for name,(path,start) in sim.tracks.items():
                self.assertIsNone(start)
                np.testing.assert_allclose(path[0],hangars[name])

    def test_replay_same_sensor_frames_without_scene(self):
        from sketch_trace import replay
        bay = np.array([145.,-91.])
        route = np.column_stack((np.linspace(185.,220.,100),np.full(100,-91.)))
        guard = demo.Yield(np.zeros(100),route,{'A2':bay},{'A2':bay-[22.,0.]})
        guard.perception.vision = demo.sketch_rgb.StandVision(guard.perception.bays,guard.perception.hangars)
        image = np.full((400,800,4),160,np.uint8)
        image[194:208,370:430,:3] = 0
        raw = np.zeros((24,4),np.float32)
        raw[:,0] = np.linspace(-43.,-33.3,len(raw))
        obs = SimpleNamespace(raw_data=raw.tobytes(),gyroscope=SimpleNamespace(z=0.),
                              accelerometer=SimpleNamespace(x=0.,y=0.))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'sensor.zip'
            trace = demo.SensorTrace(path,guard)
            for tick in range(12):
                obs.frame = tick
                images = {180:(tick-2,image)}
                guard.perception.vision.prepare(tick,(route[0],0.),images)
                result = guard.update(obs,route[0],0.,route[0],0.,0,0.,tick*.08)
                trace.record(guard,obs,obs,obs,images,route[0],0.,0,0.,0.,tick*.08,*result)
            trace.close()
            self.assertEqual(guard.perception.vision.confirmed,{'A2'})
            for row,copy,blocked in replay(path):
                self.assertEqual(blocked,row['blocked'])
                self.assertEqual(sorted(copy.perception.vision.confirmed),row['confirmed'])
            for row,copy,blocked in replay(path,views=(0,90)):
                self.assertFalse(copy.perception.vision.confirmed)

    def plan(self, codes, kind, mode='station', seed=42, section=None, history=None):
        labels = (dict(demo.named_hangars(self.layout)) if mode=='station'
                  else demo.parking_stops(self.layout))
        selected = [('알파 ' if k[0]=='A' else '델타 ')+k[1] for k in codes]
        sim = demo.Traffic(labels,seed,mode,selected,tour=True,requested=kind)
        mission = demo.sketch_routes.schedule(self.town,self.roads,codes,demo.resample,sim,
                                             section=section,history=history)
        baseline = demo.sketch_routes.build(self.town,self.roads,codes,demo.resample,mode=='landing')
        np.testing.assert_array_equal(mission[0],baseline[0])
        self.assertEqual(mission[4],baseline[4])
        return sim,mission

    def test_rotation_survives_restarts_and_replays_exactly(self):
        common = {'access','delayed','pause','consecutive','head-on'}
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(io.StringIO()):
            for mode,codes,expected in (
                    ('landing',['A2','A3'],common),
                    ('landing',['A2','D2','D4','A4'],common|{'delta-inbound'}),
                    ('station',['A2','A3'],common|{'overtake','crossing','simultaneous'})):
                path = Path(folder)/'-'.join(codes+[mode])
                last = None
                for cycle in range(2):
                    seen = set()
                    for seed in range(len(expected)):
                        history = demo.EncounterHistory(path)
                        sim,_ = self.plan(codes,'auto',mode,seed,history=history)
                        self.assertNotIn(sim.kind,seen)
                        self.assertNotEqual(sim.kind,last)
                        repeat,_ = self.plan(codes,sim.kind,mode,seed)
                        self.assertEqual(sim.scenario,repeat.scenario)
                        self.assertEqual(sim.movements,repeat.movements)
                        if 'D2' in codes:
                            self.assertEqual([x.leg for x in sim.crossings],[0])
                            self.assertEqual(sim.slow_leg,1)
                        before = path.read_bytes() if path.exists() else None
                        history.record(sim)
                        self.assertEqual(path.read_bytes() if path.exists() else None,before)
                        sim.actual.add(sim.scenario[0])
                        history.record(sim)
                        seen.add(sim.kind)
                        last = sim.kind
                        self.assertEqual(demo.EncounterHistory(path).seen,seen)
                    self.assertEqual(seen,expected)

    def test_rotation_carries_over_and_preserves_unrelated_types(self):
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(io.StringIO()):
            path = Path(folder)/'history.json'
            for kind in ('overtake','access','delayed','pause','consecutive','head-on'):
                demo.EncounterHistory(path).record(SimpleNamespace(kind=kind,actual={'gate'}))
            history = demo.EncounterHistory(path)
            # Only Delta inbound is still available on the mixed trip.
            sim,_ = self.plan(['A2','D2','D4','A4'],'auto','landing',7,history=history)
            self.assertEqual(sim.kind,'delta-inbound')
            # Cancel before dispatch, then try a route with no unplayed kinds.
            history.record(sim)
            history = demo.EncounterHistory(path)
            sim,_ = self.plan(['A2','A3'],'auto','landing',7,history=history)
            self.assertNotEqual(sim.kind,'head-on')
            self.assertEqual(demo.EncounterHistory(path).last,'head-on')
            sim.actual.add(sim.scenario[0])
            history.record(sim)
            self.assertEqual(demo.EncounterHistory(path).seen,{'overtake',sim.kind})

    def test_shaker_only_on_departure_during_creep(self):
        shaker = demo.SketchMarkings(self.town).shaker
        for mode in ('station','landing'):
            _,mission = self.plan(['A2','A3'],'auto',mode)
            route,inbound,_,private,_,turns = mission
            _,heading,_,limits,_,_ = demo.drive_profile(route,inbound,private,turns)
            bounce = np.array([shaker.bounce(p,h,1.) for p,h in zip(route,heading)])
            active = np.flatnonzero(abs(bounce)>.01)
            self.assertGreater(len(active),15)
            self.assertLess(active[-1],inbound)
            self.assertLessEqual(max(limits[active]),1.2)
            self.assertLessEqual(max(abs(bounce)),1.6)
            i = active[0]
            self.assertEqual(shaker.bounce(route[i],heading[i],0.),0.)

    def test_deer_requires_a_ring_and_crosses_past_both_shoulders(self):
        with self.assertRaisesRegex(ValueError,'outer road'):
            self.plan(['A1','A4'],'deer')
        for mode in ('station','landing'):
            for codes in (['D2'],['A3','D2'],['A1','D2']):
                for seed in (0,42):
                    sim,mission = self.plan(codes,'deer',mode,seed)
                    deer, = sim.crossings
                    self.assertIsNotNone(sim.scenario)
                    self.assertEqual(sim.slow_leg,1)
                    self.assertEqual((deer.road,deer.leg),('B',0))
                    a,b = mission[3][deer.leg]
                    self.assertTrue(a<deer.trigger<deer.crossing<b)
                    np.testing.assert_allclose(deer.origin,mission[0][deer.crossing],atol=.25)
                    deer.first = 10
                    offsets = np.array([deer.offset(i) for i in range(10,104)])
                    self.assertTrue(np.all(np.diff(offsets)>0))
                    self.assertLess(offsets[0],deer.entry-4.)
                    self.assertGreater(offsets[-1],deer.exit+25.)
                    for d in offsets:
                        if deer.entry-.5<d<deer.exit+.5:
                            continue
                        p = demo.carla.Location(*(deer.origin+d*deer.axis))
                        self.assertIsNone(self.town.get_waypoint(p,project_to_road=False,
                                                               lane_type=demo.carla.LaneType.Any))

    def test_one_crossing_per_north_leg_even_after_rerouting(self):
        codes = ['D2','A2','D4','A4']
        sim,mission = self.plan(codes,'auto','landing',seed=0)
        self.assertTrue(sim.scenario)
        self.assertEqual(len(mission[3]),4)
        self.assertEqual([d.leg for d in sim.crossings],[0,2])
        self.assertEqual(sim.slow_leg,3)
        deer = sim.crossings[1]
        first = deer.trigger
        route,_,_,spans,_ = demo.sketch_routes.build(
            self.town,self.roads,codes,demo.resample,True,edge_waits={0:None,2:None})
        deer.rebind(route,spans)
        self.assertNotEqual(first,deer.trigger)
        self.assertTrue(spans[2][0]<deer.trigger<spans[2][1])
        np.testing.assert_allclose(route[deer.crossing],deer.origin,atol=.25)
        world = Mock()
        deer.advance(world,1,deer.trigger-1)
        world.spawn_actor.assert_not_called()
        for i in range(130):
            deer.advance(world,i+2,deer.trigger+i)
        self.assertTrue(deer.finished)
        deer.rebind(mission[0],mission[3])
        deer.advance(world,200,len(route)-1)
        world.spawn_actor.assert_called_once()
        world.spawn_actor.return_value.destroy.assert_called_once()

    def test_mandatory_deer_independent_of_background_and_short_sections(self):
        for kind in ('auto','access','delayed','pause'):
            for seed in (0,42):
                sim,_ = self.plan(['D2'],kind,seed=seed)
                self.assertTrue(sim.scenario)
                self.assertEqual([d.leg for d in sim.crossings],[0])
                self.assertEqual(sim.slow_leg,1)
        for codes,section in [(['D2'],'delta-entry'),(['A1','A4'],None)]:
            sim,_ = self.plan(codes,'auto',section=section)
            self.assertFalse(sim.crossings)
            self.assertIsNone(sim.slow_leg)
        sim,_ = self.plan(['D2'],'deer',seed=0,section='deer')
        self.assertEqual([d.leg for d in sim.crossings],[0])
        self.assertIsNone(sim.slow_leg)
        self.assertFalse(sim.movements or sim.scenario)

    def test_full_deer_request_keeps_identical_apron_draw_and_outer_events(self):
        with redirect_stdout(io.StringIO()):
            for mode,codes in (('landing',['A2','D2','D4','A4']),
                               ('station',['D2','A2','A4']),
                               ('landing',['D1','A2','D4','D2'])):
                for seed in (0,2,42,2320911814):
                    auto,_ = self.plan(codes,'auto',mode,seed)
                    deer,_ = self.plan(codes,'deer',mode,seed)
                    self.assertIsNotNone(deer.scenario)
                    self.assertEqual(deer.kind,auto.kind)
                    self.assertEqual(deer.scenario,auto.scenario)
                    self.assertEqual(deer.movements,auto.movements)
                    self.assertEqual(deer.slow_leg,auto.slow_leg)
                    self.assertIsNotNone(deer.slow_leg)
                    self.assertEqual([(d.leg,d.crossing) for d in deer.crossings],
                                     [(d.leg,d.crossing) for d in auto.crossings])

    def test_route_and_outer_preview_assign_the_same_events(self):
        for mode in ('station','landing'):
            for seed in (42,0):
                codes = ['A3','D2','A1','D4']
                full,mission = self.plan(codes,'auto',mode,seed)
                part,_ = self.plan(codes,'auto',mode,seed,section='outer')
                for sim in (part,full):
                    self.assertEqual([(d.leg,d.road) for d in sim.crossings],[(0,'B'),(2,'B')])
                    self.assertIn(sim.slow_leg,(1,3))
                self.assertEqual(full.slow_leg,part.slow_leg)
                self.assertIsNotNone(full.scenario)
                self.assertIsNone(part.scenario)
                self.assertEqual(len(mission[3]),4)

    def test_one_car_per_mission_and_a_deer_on_every_north_leg(self):
        plan = demo.sketch_routes.outer_plan
        for n in (2,4,6,8):
            chosen=set()
            for seed in range(100):
                deer,car = plan(n,seed)
                self.assertEqual(deer,tuple(range(0,n,2)))
                self.assertIn(car,range(1,n,2))
                chosen.add(car)
                self.assertEqual(plan(n,seed,force_first=True)[1],1)
            self.assertEqual(chosen,set(range(1,n,2)))
        self.assertEqual(plan(2,42,section='pass-slow'),((),1))
        self.assertEqual(plan(2,0,section='deer'),((0,),None))

    def test_slow_car_rebinds_after_delta_wait_and_never_respawns(self):
        traffic,mission = self.plan(['D2'],'auto','landing',seed=42)
        route,_,_,spans,_,_ = mission
        def arc(path):
            return np.r_[0.,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
        car = demo.SlowCar(route,arc(route),spans,traffic.slow_leg)
        detector = demo.Passing(route,[demo.passing_link(self.town,route,span) for span in spans])
        self.assertEqual(car.leg,1)
        old = car.trigger
        location = route[old]
        changed,_,_,links,_ = demo.sketch_routes.build(
            self.town,self.roads,['D2'],demo.resample,True,edge_waits={0:None})
        car.rebind(changed,arc(changed),links)
        detector.rebind(changed,[demo.passing_link(self.town,changed,span) for span in links])
        self.assertNotEqual(car.trigger,old)
        np.testing.assert_allclose(changed[car.trigger],location,atol=.5)
        for leg,(a,b) in enumerate(links):
            i=(a+b)//2
            self.assertEqual(detector.update(np.empty((0,2)),i,changed[i],0.,10.,1.,True),
                             (float('inf'),False))
            self.assertEqual(detector.leg,leg)
            self.assertEqual(detector.state,'LANE')
        world=Mock()
        car.advance(world,10,car.trigger-1)
        world.spawn_actor.assert_not_called()
        car.advance(world,11,car.trigger)
        car.close()
        car.rebind(route,arc(route),spans)
        car.advance(world,12,len(route)-1)
        world.spawn_actor.assert_called_once()
        world.spawn_actor.return_value.destroy.assert_called_once()

    def test_five_metre_turn_signals_and_ring_bends(self):
        for codes,side in ((['D2'],'right'),(['A4'],'left')):
            _,mission = self.plan(codes,'auto')
            route,entry,end,spans,_,turns = mission
            _,h,s,_,ring,_ = demo.drive_profile(route,entry,spans,turns)
            windows = demo.turn_windows(h,s,entry,end,ring)
            self.assertEqual(windows[0][0],s[entry])
            for a,b,direction in windows[:2]:
                self.assertEqual(direction,side)
                self.assertEqual(demo.indicator_at(windows,a-5.01,False),'off')
                self.assertEqual(demo.indicator_at(windows,a-5.,False),side)
                self.assertEqual(demo.indicator_at(windows,a,True),'hazard')
                self.assertEqual(demo.indicator_at(windows,a+.1,False),side)
                self.assertEqual(demo.indicator_at(windows,b+.01,False),'off')
            for a,b in spans:
                for progress in s[a+5:b-15:10]:
                    self.assertEqual(demo.indicator_at(windows,progress,False),'off')

    def test_brake_and_indicator_lights(self):
        car = Mock()
        controls = demo.ShuttleControls(car)
        lamps = demo.carla.VehicleLightState
        for side,signal in [('off',lamps.NONE),('left',lamps.LeftBlinker),
                            ('hazard',lamps.LeftBlinker|lamps.RightBlinker),
                            ('right',lamps.RightBlinker),('off',lamps.NONE)]:
            for brake in (1.,.01,0.,.45):
                command = demo.carla.VehicleControl(brake=brake)
                controls.apply(command,side)
                car.apply_control.assert_called_with(command)
                expected = int(signal) | (int(lamps.Brake) if brake else 0)
                self.assertEqual(int(car.set_light_state.call_args.args[0]),expected)

    def test_brake_light_updates_only_on_transition(self):
        car = Mock()
        controls = demo.ShuttleControls(car)
        for pedal in (.45,.75,1.,0.,0.):
            controls.apply(demo.carla.VehicleControl(brake=pedal),'hazard')
        self.assertEqual(car.apply_control.call_count,5)
        self.assertEqual(car.set_light_state.call_count,2)

    def test_brake_display_tracks_delayed_camera_frames(self):
        controls = demo.ShuttleControls(Mock())
        for tick,pedal in [(20,0.),(21,.45),(22,.75),(23,0.)]:
            controls.apply(demo.carla.VehicleControl(brake=pedal),'left')
            controls.record_tick(tick)
        for frame in range(20,24):
            rgb = np.zeros((480,800,3),np.uint8)
            controls.show_brake_lights(rgb,frame)
            self.assertEqual(bool(rgb.any()),frame in (21,22))
            if rgb.any():
                self.assertTrue(rgb[364:369,368:379,0].any())
                self.assertTrue(rgb[364:369,421:432,0].any())
                self.assertFalse(rgb[:330].any())

    def test_earlier_slowdown_only_north_to_delta(self):
        s = np.arange(501.)
        u = np.clip(np.minimum(s,500.-s)/85.,0.,1.)
        baseline = 20+20*u*u*(3-2*u)
        for codes in (['A1','D2','D3'],['A4','D2','A2']):
            _,mission = self.plan(codes,'auto','landing')
            for i,(_,end) in enumerate(mission[3]):
                speed = demo.outer_speed_profile(s,mission[0][end])*3.6
                if i==0:
                    np.testing.assert_allclose(speed[:396],baseline[:396])
                    np.testing.assert_allclose(speed[395:481],baseline[415:])
                    np.testing.assert_allclose(speed[480:],20.)
                else:
                    np.testing.assert_allclose(speed,baseline)

    def test_delta_entry_profile_independent_of_background(self):
        profiles = []
        for kind in ('pause','access','delayed'):
            _,mission = self.plan(['D2','D3','D4','A2','A4'],kind,seed=1228615361)
            route,inbound,_,private,_,turns = mission
            _,_,arc,limits,_,_ = demo.drive_profile(route,inbound,private,turns)
            profiles.append(limits)
            a,b = private[0]
            line = demo.DELTA_ENTRY[1]-demo.DELTA_HALF_WIDTH-demo.SHUTTLE_RADIUS-demo.DELTA_BUFFER
            last = b+np.flatnonzero(route[b:,1]>=line)[0]
            first = np.searchsorted(arc,arc[b]-20.)
            self.assertGreater(last,b)
            self.assertTrue(np.all(limits[first:last+1]<=2.51))
            self.assertTrue(np.all(limits[a:last+1]>0))
            self.assertGreater(limits[np.searchsorted(arc,arc[b]-50.)],20./3.6)
            np.testing.assert_array_equal(profiles[0],limits)

    def test_delta_wait_off_all_inbound_paths(self):
        sim,_ = self.plan(['D3','A2','A4'],'pause','landing')
        for code in ('D1','D2','D3','D4'):
            waits = {0:None}
            route,a,b,private,visits = demo.sketch_routes.build(
                self.town,self.roads,[code,'A2','A4'],demo.resample,True,edge_waits=waits)
            _,h,_,limits,_,_ = demo.drive_profile(route,a,private,visits[:-1])
            i = waits[0]
            self.assertTrue(np.isfinite(limits).all())
            np.testing.assert_allclose(route[i],[-248.,-73. if code=='D1' else -52.5],atol=.5)
            self.assertGreater(np.sin(h[i]),.995)
            self.assertGreater(np.min(route[i-80:i,1]),-100.)
            self.assertLess(i,visits[0])
            self.assertAlmostEqual(route[visits[0],1],demo.sketch_routes.DELTA_ROW[code],delta=.6)
            sensor = demo.Yield(np.zeros(len(route)),route,{}).perception
            self.assertTrue(sensor.entering_row((-214.,-23.),(-6.,.1),i))
            for name,(path,_) in sim.tracks.items():
                if name.startswith('델타 '):
                    self.assertGreater(np.min(np.linalg.norm(path-route[i],axis=1)),13.)

    def test_demo_seed(self):
        sim,mission = self.plan(['D4','A2','A3'],'auto',seed=2652359219)
        # The old south-first index no longer belongs to this route.
        key,trigger,rate = sim.scenario
        self.assertEqual((key,rate),('알파 4',18))
        self.assertTrue(mission[4][1]<trigger<mission[4][2])
        self.assertEqual([d.leg for d in sim.crossings],[0])
        self.assertEqual(sim.slow_leg,1)
        self.assertIsNotNone(sim.crossing_gate)

    def test_served_bay_only_after_dropoff(self):
        sim,mission = self.plan(['A3','A4'],'rear')
        key,i,_ = sim.scenario
        self.assertEqual(key,'알파 3')
        sim.update(None,0.,mission[0][i],0.,i,())
        self.assertFalse(sim.announced)
        sim.update(None,1.,mission[0][i],0.,i,sim.selected)
        self.assertEqual(len(sim.announced),1)

    def test_rear_only_at_alpha(self):
        with self.assertRaisesRegex(ValueError,'rear unavailable'):
            self.plan(['D3','D4'],'rear')
        sim,_ = self.plan(['D3','D4'],'auto')
        self.assertIsNotNone(sim.scenario)
        self.assertNotEqual(sim.kind,'rear')
        sim,mission = self.plan(['D3','A4'],'rear')
        key,i,_ = sim.scenario
        self.assertEqual(key,'알파 3')
        self.assertGreater(i,mission[4][1])
        route = mission[0]
        self.assertLess((sim.tracks[key][0][0]-route[i])@(route[i+1]-route[i]),0)
        sim.update(None,0.,route[mission[4][0]],0.,mission[4][0],())
        self.assertFalse(sim.announced)
        sim.update(None,1.,route[i],0.,i,sim.selected)
        self.assertEqual(len(sim.announced),1)

    def test_merge_shoulder(self):
        for seed in (42,60556223):
            sim,mission = self.plan(['A1','A4','D1','D4'],'merge-shoulder','landing',seed)
            route = mission[0]
            _,i,_ = sim.scenario
            sim.update(None,1.,route[i],0.,i,())
            self.assertEqual(sim.announced,{'알파 1'})
            m = sim.movements['알파 1']
            path = sim.tracks[m.key][0]
            self.assertLess(path[m.gate+120,1],path[m.gate,1]-15)
            j = sim.movements['알파 4'].trigger
            self.assertGreater(j,i)
            sim.update(None,60.,route[j],0.,j,())
            self.assertEqual(sim.announced,{'알파 1','알파 4'})
        with self.assertRaises(ValueError):
            self.plan(['A1','A4'],'merge-shoulder','station')

    def test_auto_picks_special_and_regular_encounters(self):
        # Run the real scheduler with no explicit selection, including the
        # preparation of the arriving queue and the unchanged route.
        for mode,codes,expected in (
                ('station',['A2','A3'],{'overtake','head-on'}),
                ('landing',['A1','A4'],{'merge-shoulder'}),
                ('landing',['D1','D4'],{'delta-inbound'}),
                ('landing',['A2','D2','D4','A4'],{'delta-inbound'}),
                ('landing',['A1','A4','D1','D4'],{'delta-inbound','merge-shoulder'})):
            with self.subTest(mode=mode,codes=codes),redirect_stdout(io.StringIO()):
                kinds = set()
                for seed in range(16):
                    sim,mission = self.plan(codes,'auto',mode,seed)
                    kinds.add(sim.kind)
                    if sim.kind=='delta-inbound':
                        key,start,_ = sim.scenario
                        self.assertNotIn(key,sim.selected)
                        self.assertEqual(start,mission[3][0][1])
                        if 'D2' in codes:
                            self.assertEqual(key,'델타 3')
                        self.assertEqual([d.leg for d in sim.crossings],[0])
                        self.assertEqual(sim.slow_leg,1)
                self.assertTrue(expected<=kinds,kinds)
                self.assertTrue(kinds.intersection(KINDS),kinds)

    def test_auto_respects_occupied_bays_and_later_legs(self):
        with redirect_stdout(io.StringIO()):
            for codes,mode in ((['A2','A3','A1'],'station'),(['D1','D4','D2','D3'],'landing'),
                               (['D2','D3'],'landing'),(['A1','A4'],'station')):
                sim,_ = self.plan(codes,'auto',mode,0)
                self.assertEqual(sim.kind,'head-on')
                self.assertEqual(sim.scenario[0],sim.transit)
                self.assertNotIn(sim.transit,sim.selected)
            codes = ['D1','A2','D4','D2']
            a,mission = self.plan(codes,'auto','landing',0)
            b,_ = self.plan(codes,'auto','landing',0)
            self.assertEqual(a.movements,b.movements)
            self.assertEqual(a.kind,'delta-inbound')
            self.assertEqual(a.scenario[:2],('델타 3',mission[3][2][1]))
            self.assertEqual([d.leg for d in a.crossings],[0,2])
            self.assertIn(a.slow_leg,(1,3))
            self.assertEqual(self.plan(['A2','D2','D4','A4'],'auto','landing',2320911814)[0].kind,'pause')

    def test_pending_arrival_follows_later_north_exit_after_edge_wait(self):
        codes = ['D1','A2','D4','D2']
        with redirect_stdout(io.StringIO()):
            sim,mission = self.plan(codes,'auto','landing',0)
            route,_,_,outer,_ = demo.sketch_routes.build(
                self.town,self.roads,codes,demo.resample,True,edge_waits={0:None})
            exit_index = outer[2][1]
            self.assertNotEqual(exit_index,mission[3][2][1])
            sim.rebind(outer)
            self.assertEqual(sim.scenario[1],exit_index)
            sim.update(None,0.,route[exit_index-1],0.,exit_index-1)
            self.assertFalse(sim.announced)
            sim.update(None,.08,route[exit_index],0.,exit_index)
            self.assertEqual(sim.announced,{'델타 3'})
            sim.rebind(mission[3])
            self.assertEqual(sim.scenario[1],exit_index)

    def test_directional_routes(self):
        for kind in ('head-on','overtake'):
            sim,mission = self.plan(['A2','A3'],kind)
            key,i,_ = sim.scenario
            self.assertEqual(key,'알파 1')
            self.assertEqual(i>mission[4][0],kind=='overtake')
            self.assertNotIn(key,sim.selected)
        with self.assertRaises(ValueError):
            self.plan(['A2','A3','A1'],'overtake')

    def test_every_first_stop_has_an_automatic_opposing_pass(self):
        codes = demo.sketch_routes.CODES
        with redirect_stdout(io.StringIO()):
            for mode in ('station','landing'):
                for i,first in enumerate(codes):
                    for visits in ([first],codes[i:]+codes[:i]):
                        with self.subTest(mode=mode,visits=visits):
                            sim,mission = self.plan(visits,'auto',mode,2)
                            self.assertEqual(sim.kind,'head-on')
                            route,entry,_,outer,stops,turns = mission
                            key,trigger,_ = sim.scenario
                            self.assertNotIn(key,sim.selected)
                            self.assertLess(trigger,stops[0])
                            path = sim.tracks[key][0]
                            gate = sim.movements[key].gate
                            expected = 14 if first in ('A3','A4') else -56
                            np.testing.assert_allclose(path[gate],(203,expected),atol=.2)
                            _,h,*_ = demo.drive_profile(route,entry,outer,turns)
                            margins = demo.shoulders(self.town,route[:entry+190],h)
                            window = np.flatnonzero(margins[entry:]>3.5)+entry
                            j = window[0]
                            self.assertTrue((margins[j:j+70]>3.5).all())
                            self.assertLess((route[j+1]-route[j])@(path[gate+1]-path[gate]),0.)
                            if sim.transit:
                                self.assertEqual(sim.transit,key)
                                self.assertEqual(len(sim.tracks),9)
                                self.assertEqual(trigger,entry)
                                for k in sim.selected:
                                    self.assertEqual(sim.tracks[k][1] is None,mode=='station')
                            if outer:
                                self.assertEqual([d.leg for d in sim.crossings],list(range(0,len(outer),2)))
                                self.assertIn(sim.slow_leg,range(1,len(outer),2))

    def test_oncoming_scan_leaves_room_to_pull_on_both_straights(self):
        # Generate partial scans of a moving silhouette at the 72 m range
        # limit. Only the sensor frame and ego pose reach the yield logic.
        for code in ('A2','A3'):
            with self.subTest(code=code),redirect_stdout(io.StringIO()):
                sim,mission = self.plan([code],'auto','landing',7)
                route,entry,_,outer,_,turns = mission
                _,h,arc,limits,*_ = demo.drive_profile(route,entry,outer,turns)
                margins = demo.shoulders(self.town,route,h)
                key,start,_ = sim.scenario
                path = sim.tracks[key][0]
                for factor in (.78,1.,1.1):
                    guard = demo.Yield(margins,route,demo.parking_stops(self.layout),
                                       dict(demo.named_hangars(self.layout)))
                    s = arc[start]
                    for tick in range(210):
                        t = tick*.08
                        j = int(np.argmin(abs(arc-s)))
                        pos = route[j]
                        f = np.array([np.cos(h[j]),np.sin(h[j])])
                        centre = path[sim.movements[key].index(t)]
                        points = centre-pos+np.column_stack((np.linspace(-3.,3.,25),np.zeros(25)))
                        points = points[np.linalg.norm(points,axis=1)<demo.LIDAR_RANGE_M]
                        scan = np.zeros((len(points),4),np.float32)
                        scan[:,0],scan[:,1],scan[:,2] = points@f,points@[-f[1],f[0]],-.6
                        _,cap = guard.update(SimpleNamespace(raw_data=scan.tobytes()),pos,h[j],
                                             pos,h[j],j,limits[j]*factor,t)
                        if guard.state!='LANE':
                            break
                        s += min(limits[j]*factor,cap)*.08
                    self.assertEqual(guard.state,'PULL')

    def test_delta_inbound_selects_only_unvisited_bays(self):
        for last in ('D2','D3'):
            sim,_ = self.plan(['D1','D4',last],'delta-inbound','landing')
            self.assertEqual(sim.scenario[0],'델타 3' if last=='D2' else '델타 2')
        with self.assertRaises(ValueError):
            self.plan(['D1','D4','D2','D3'],'delta-inbound','landing')

    def test_delta_background_arrival(self):
        for kind in ('delta-inbound','delta-2','delta-3'):
            sim,mission = self.plan(['D1','D4'],kind,'landing')
            key,i,_ = sim.scenario
            self.assertNotIn(key,sim.selected)
            self.assertEqual(len(mission[4]),3)
            self.assertIn(key,('델타 2','델타 3'))
            move = sim.movements[key]
            path = sim.tracks[key][0]
            self.assertLess(abs(path[move.gate,0]+263),1.)
            self.assertLess(path[-1,0],-270)
            self.assertGreater(path[0,0],-10)
            self.assertEqual(path[0,1],-99)  # third in line, ahead of idle traffic
        with self.assertRaises(ValueError):
            self.plan(['D1','D4','D2'],'delta-2','landing')

    def test_motion(self):
        for kind in KINDS:
            with self.subTest(kind=kind),redirect_stdout(io.StringIO()):
                sim,mission = self.plan(['A4'] if kind=='rear' else ['A2'],kind)
                _,i,_ = sim.scenario
                where = mission[0][i]
                if kind=='rear':
                    self.assertEqual(sim.scenario[0],'알파 3')
                    self.assertGreater(i,mission[4][0])
                sim.update(None,0.,where,0.,i-1,())
                self.assertFalse(sim.announced)
                sim.update(None,1.,where,0.,i,())
                moves = list(sim.movements.values())
                self.assertEqual(len(moves),2 if kind in ('consecutive','simultaneous') else 1)
                self.assertEqual(len(sim.announced),len(moves))
                m = moves[0]
                if kind=='delayed':
                    self.assertEqual(m.index(4.9),0)
                    self.assertGreater(m.index(5.2),0)
                if kind=='pause':
                    at = m.gate/m.rate
                    self.assertEqual(m.index(at+5.9),m.gate)
                    self.assertGreater(m.index(at+6.2),m.gate)
                if len(moves)==2:
                    b = moves[1]
                    self.assertGreaterEqual(b.delay+b.gate/b.rate-m.gate/m.rate,8.99)
                    if kind=='simultaneous':
                        self.assertLess(b.delay,m.gate/m.rate)
                        u,v = [sim.tracks[o.key][0][o.gate]-sim.tracks[o.key][0][o.gate-60] for o in moves]
                        self.assertLess(u@v,0)
                    else:
                        self.assertGreater(b.delay,0)
                for t in np.arange(1,90,.2):
                    sim.update(None,t,where,0.,i,())
                self.assertEqual(sim.actual,set(sim.movements))
                self.assertFalse(sim.contacts)
                self.assertEqual(len(sim.announced),len(moves))

    def test_landing(self):
        for kind in ('access','pause','delayed','consecutive'):
            sim,_ = self.plan(['D2','D3'],kind,'landing')
            self.assertEqual(sim.kind,kind)
            self.assertTrue(set(sim.movements).issubset(sim.selected))


if __name__=='__main__':
    unittest.main()
