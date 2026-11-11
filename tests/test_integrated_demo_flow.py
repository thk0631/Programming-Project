"""Official operating path, synthetic pixels/plant/API/bus. No CARLA client.

The plant follows the saved polyline with commanded longitudinal acceleration;
this does not validate CARLA steering dynamics, perception or DDS performance.
"""
import json,math,os,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import numpy as np
import carla
import test_f01_resume20 as rawbase
import test_p1d_sensor_flow as flow
from test_m2_localization import measurements
from autonomy.scenario_integrated import load_plan
from autonomy.adapters.scenario_integrated_runtime import SignalEnvironment,create_session,NpcSchedule
from autonomy.types import Point,EgoState,Stamp,Source,Signal
from autonomy.sensor_contract import SimulationClock
from autonomy.m3_vehicle_detection import DetectionBatch,RawDetection
from autonomy.m3_urban_ego import project_static
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/analysis/2026-11-11-integrated-system'

class Light:
    is_alive=True
    def __init__(self,key):self.key=key;self.state=carla.TrafficLightState.Green;self.times=[10.,3.,2.]
    def get_opendrive_id(self):return self.key
    def get_stop_waypoints(self):
        r,l,s=SignalEnvironment.expected[self.key];return [NS(road_id=r,lane_id=l,s=s)]
    def is_frozen(self):return False
    def get_state(self):return self.state
    def set_state(self,v):self.state=v
    def get_green_time(self):return self.times[0]
    def get_yellow_time(self):return self.times[1]
    def get_red_time(self):return self.times[2]
    def set_green_time(self,v):self.times[0]=v
    def set_yellow_time(self,v):self.times[1]=v
    def set_red_time(self,v):self.times[2]=v

class Scene(rawbase.Scene):
    evidence_source='TEST_DOUBLE_NOT_CARLA'
    def __init__(self,plan,world_id=17,ego_id=112,base=117):
        super().__init__();self.id=world_id;self.turnplan=plan;self.plan=plan.prepared;self.route=self.plan.route
        self.position(0.);self.person_visible=False;self.walk(-3.5);self.ego.id=ego_id;self.base=base
        self.lead=rawbase.flow.act.Vehicle(self,113,0.,'integrated_lead');self.actors[self.lead.id]=self.lead
        self.lead.bounding_box=self.ego.bounding_box;self.lead_s=103.;self.lead.speed=0.;self.lead_visible=False
        self.lead.get_transform=lambda:self.pose(self.lead_s)
        self.lead.get_velocity=lambda:carla.Vector3D()
        self.lights={k:Light(k) for k in SignalEnvironment.expected};self.params={};self.color=Signal.RED
        self.ego.get_traffic_light=lambda:None;self.ego.is_at_traffic_light=lambda:False
        self.map=carla.Map('Town02',(ROOT/'results/analysis/2026-10-12-m4-system-integration/resume-82/package/_references/Town02.xodr').read_text())
        self.environment=SignalEnvironment(self,carla);self.environment.begin()
        self.tick()  # external initial world snapshot, before phase registration
    def get_traffic_light_from_opendrive_id(self,k):return self.lights.get(k)
    def pose(self,s):
        p=self.route.at(s);i=max(0,min(len(self.route.lengths)-1,np.searchsorted(self.route.cumulative,s)-1))
        a,b=self.route.points[i:i+2];yaw=math.atan2(b.y_m-a.y_m,b.x_m-a.x_m)
        return carla.Transform(carla.Location(x=p.x_m,y=-p.y_m),carla.Rotation(yaw=-math.degrees(yaw)))
    def get_map(self):
        return NS(name='Town02',get_waypoint=self.map.get_waypoint,to_opendrive=lambda:rawbase.flow.sensors.World().get_map().to_opendrive())
    def position(self,p):
        if not hasattr(self,'turnplan'):return super().position(p)
        self.synthetic_speed=abs(p-self.progress)/.05;self.progress=p;self.ego.speed=self.synthetic_speed
        t=self.pose(p);self.ego.x=t.location.x;self.ego.y=t.location.y;self.heading=-math.radians(t.rotation.yaw)
    def render(self):
        with np.errstate(divide='ignore',invalid='ignore'):ground=-self.mount[2]/self.rays[:,:,2]
        depth=np.where(ground>0,ground,1000.);self.detections=[]
        objects=[]
        if self.person_visible:
            dx=self.walker.x-self.ego.x;dy=-self.walker.y+self.ego.y
            x=dx*math.cos(self.heading)+dy*math.sin(self.heading);y=dx*math.sin(self.heading)-dy*math.cos(self.heading)
            objects.append((x,y,.25,.25,1.8,'person',0))
        if self.lead_visible:
            t=self.pose(self.lead_s);dx=t.location.x-self.ego.x;dy=-t.location.y+self.ego.y
            x=dx*math.cos(self.heading)+dy*math.sin(self.heading);y=dx*math.sin(self.heading)-dy*math.cos(self.heading)
            objects.append((x,y,2.45248,.91836,1.49,'car',2))
        for x,y,hx,hy,height,label,cls in objects:
            lo=np.array([x-hx,y-hy,0.]);hi=np.array([x+hx,y+hy,height])
            with np.errstate(divide='ignore',invalid='ignore'):
                a=(lo-self.mount)/self.rays;b=(hi-self.mount)/self.rays
                near=np.minimum(a,b).max(axis=2);far=np.maximum(a,b).min(axis=2)
            depth=np.minimum(depth,np.where((near>0)&(far>=near),near,1000.))
            corners=np.array([[a,b,z] for a in (x-hx,x+hx) for b in (y-hy,y+hy) for z in (0.,height)])-[1.5,0.,2.]
            if (corners[:,0]>.1).all():
                u=640+640*corners[:,1]/corners[:,0];v=360-640*corners[:,2]/corners[:,0]
                box=tuple(float(v) for v in (u.min(),v.min(),u.max(),v.max()))
                if 0<box[0]<box[2]<1280 and 0<box[1]<box[3]<720:self.detections.append(RawDetection(box,label,.99,cls))
        if self.depth_invalid:depth[:]=1000.
        value=np.rint(np.clip(depth,0,1000)/1000*16777215).astype(np.uint32)
        return np.stack(((value>>16)&255,(value>>8)&255,value&255,np.full_like(value,255)),axis=-1).astype(np.uint8).tobytes()
    def emit(self):
        c=SimulationClock(self.frame*.05,self.frame);p=self.route.at(self.progress)
        gn,im=measurements(c.frame,c.timestamp_s,p,self.heading);depth=self.render()
        payload=bytearray(1280*720*4);sp=self.turnplan.signal_plan
        e=EgoState(p,self.ego.speed,self.heading,Stamp(Source.DERIVED,c.timestamp_s,c.frame,True))
        front=sp.front(e).s;active=next((g for g in sp.geometry if g.activate_s<=front<=g.stop_s+.5),None)
        roi=sp.roi(active,e) if active else None
        if roi:
            color=self.lights['461'].get_state();pixel=b'\0\0\xff\xff' if color==carla.TrafficLightState.Red else b'\0\xff\0\xff'
            for y in range(roi[1],roi[3]):payload[(y*1280+roi[0])*4:(y*1280+roi[2])*4]=pixel*(roi[2]-roi[0])
        class Radar(list):pass
        radar=Radar();radar.frame=c.frame;radar.timestamp=c.timestamp_s
        if self.lead_visible:
            gap=self.lead_s-self.progress-2.439901828765869-2.45248
            radar.extend(NS(depth=max(.01,gap-.05+n*.001),azimuth=0.,altitude=0.,velocity=self.lead.speed-self.ego.speed) for n in range(8))
        if self.person_visible:
            x=self.plan.config['crossing_s_m']-self.progress-2.54;y=-self.walker_lateral
            if x>0 and abs(math.atan2(y,x))<math.radians(15):radar.append(NS(depth=math.hypot(x,y),azimuth=math.atan2(y,x),altitude=0.,velocity=-self.ego.speed))
        for s in self.sensors:
            if not s.is_alive or not hasattr(s,'callback') or s.type_id.endswith('collision'):continue
            if s.type_id.endswith('gnss'):v=NS(frame=c.frame,timestamp=c.timestamp_s,latitude=gn.latitude_deg,longitude=gn.longitude_deg,altitude=gn.altitude_m)
            elif s.type_id.endswith('imu'):v=NS(frame=c.frame,timestamp=c.timestamp_s,compass=im.compass_rad,accelerometer=NS(x=0.,y=0.,z=9.81),gyroscope=NS(x=0.,y=0.,z=0.))
            elif s.type_id.endswith('rgb'):v=NS(frame=c.frame,timestamp=c.timestamp_s,width=1280,height=720,fov=90.,raw_data=bytes(payload))
            elif s.type_id.endswith('depth'):v=NS(frame=c.frame,timestamp=c.timestamp_s,width=self.plan.config['depth_width'],height=self.plan.config['depth_height'],fov=self.plan.config['depth_fov'],raw_data=depth,transform=s.get_transform())
            else:v=radar
            s.callback(v)

class Backend(rawbase.Backend):
    scene=None
    def __init__(self):super().__init__(False)
    def detect(self,image,*,phase_wait=None):
        if phase_wait:phase_wait.check()
        return DetectionBatch('SUCCESS',image.origin,self.metadata,tuple(self.scene.detections),True)

class Rig(flow.Rig):
    def __init__(self,label):
        def scene(*a,**kw):
            obj=Scene(*a,**kw);Backend.scene=obj;return obj
        def factory(**kw):
            raw=kw['world'].world if hasattr(kw['world'],'world') else Backend.scene
            raw=Backend.scene
            self.environment=raw.environment
            schedule=NpcSchedule(kw['turn_plan'].prepared,lambda key,v:raw.params.__setitem__(key,v))
            return create_session(root=kw['root'],session_id=kw['session_id'],world=kw['world'],current_world=kw['current_world'],
                ego=raw.ego,lead=raw.lead,pedestrian=raw.walker,output=kw['output'],sensor_factory=kw['sensor_factory'],
                peer=kw['peer'],phase=kw['phase'],carla_api=carla,exclusive_writer_check=kw['exclusive_writer_check'],
                stop_scenario=kw['stop_scenario'],plan=kw['turn_plan'],environment=self.environment,npc_schedule=schedule)
        with patch.object(flow,'Scene',scene),patch.object(flow.common,'Backend',Backend),patch.object(flow.common,'API',carla),patch.object(flow,'create_prepared_endpoint_session',factory):
            super().__init__(session='offline-integrated-'+label,plan_wire='{}',plan_loader=lambda _:load_plan(ROOT,'offline-integrated-'+label))

class IntegrationTests(unittest.TestCase):
    def test_continuous_route(self):
        r=Rig('full');rows=[];v=0.;failure=None;summary={};calls=[]
        controller=r.core.endpoint.core.follow.controller;step=controller.step
        def traced(ego,target,dt):
            calls.append((ego.stamp.frame,target.speed_mps));return step(ego,target,dt)
        controller.step=traced
        try:
            for n in range(3600):
                raw=r.raw;params=raw.params
                stage=params.get('projectLeadStage',0)
                raw.lead.speed=(0.,2.,.5,0.,1.5)[stage]
                raw.lead_s+=raw.lead.speed*.05
                raw.lead_visible=85.<=raw.progress<=116.
                if params.get('projectLeadEnd'):
                    raw.lead.is_alive=False;raw.actors.pop(raw.lead.id,None);raw.lead_visible=False
                raw.person_visible=raw.progress>=154.
                if params.get('projectF01Start') and not params.get('projectF01End'):
                    raw.walk(min(8.,raw.walker_lateral+.05))
                applied=raw.ego.commands[-1]
                v=max(0.,v+(3*applied.throttle-5*applied.brake-.1*v)*.05)
                command=r.cycle(raw.progress+v*.05)
                owner=r.core.endpoint.core.pedestrian_owner
                row=dict(frame=raw.frame,progress=raw.progress,speed=v,command={k:getattr(command,k) for k in ('throttle','brake','steer')},
                    state=owner.detail.get('state') if owner else None,stage=stage,person_lateral=raw.walker_lateral,
                    one_shot=r.boundary.pedestrian_yield_completed,
                    detail=r.boundary.integrated_detail if hasattr(r.boundary,'integrated_detail') else None)
                rows.append(row)
                if n%50==0:
                    print('PROGRESS',n,round(raw.progress,3),round(v,3),row['state'],flush=True)
                    (OUT/'probe-latest.json').write_text(json.dumps(dict(row=row,clearance=r.loop.lease.clearance_producer.detail),default=str),encoding='utf8')
                if n>=int(os.environ.get('INTEGRATED_MAX_CYCLES','3600')):raise AssertionError('FOCUSED_PREFIX_LIMIT')
                if r.loop.termination.request:
                    r.loop.step()  # finalize the already confirmed brake; no additional tick or normal command
                    break
            self.assertGreater(r.raw.progress,236.,str(r.loop.termination.request))
            self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.loop.termination.result['status'],str(r.loop.termination.result))
            self.assertTrue(r.loop.termination.result['brake_confirmed'])
            # The normal candidate was consumed by automatic final braking;
            # phase is now terminal, so normal_stop_candidate() must be false.
            self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.loop.termination.request['reason'])
            self.assertTrue(r.boundary.endpoint_completion.last['complete'])
            self.assertEqual(r.boundary.normal_requests,r.boundary.normal_confirmations)
            self.assertEqual(len(calls)+1,r.boundary.normal_requests)  # first startup request precedes tracing
            self.assertFalse(r.boundary.abort_reason)
            self.assertEqual([],r.boundary.readback_errors)
            roads={v['detail']['prepared_turn']['road_id'] for v in rows if v['detail']}
            self.assertTrue({4,232,8,92,7,351,19}.issubset(roads))
            for road in (232,351):
                turn=[v for v in rows if v['detail']['prepared_turn']['road_id']==road]
                self.assertTrue(any(abs(v['command']['steer'])>.01 for v in turn))
                self.assertTrue(all(v['detail']['target']['speed_mps']<=v['detail']['prepared_turn']['curve_cap_mps']+1e-8 for v in turn))
            red=[v for v in rows if v['detail']['route_signal']['effective']['state']=='red' and v['speed']<=.2 and v['detail']['target']['speed_mps']==0]
            self.assertGreaterEqual((red[-1]['frame']-red[0]['frame'])*.05,1.)
            self.assertTrue(r.environment.green_requested)
            self.assertTrue(any(v['detail']['route_signal']['green_count']>=2 and v['command']['throttle']>0 for v in rows))
            stopped_lead=[v for v in rows if 90<=v['progress']<=116 and v['stage']==3 and v['speed']<=.2]
            self.assertGreaterEqual((stopped_lead[-1]['frame']-stopped_lead[0]['frame'])*.05,1.)
            self.assertTrue(any(v['stage']==4 and 90<=v['progress']<=116 and v['command']['throttle']>0 for v in rows))
            resumed=next(v for v in rows if v['state']=='RESUME')
            ped=resumed['detail']['pedestrian_stop']
            self.assertGreaterEqual(ped['clearance_since_s']-ped['stopped_since_s'],1.)
            self.assertGreaterEqual(resumed['detail']['target']['stamp']['timestamp_s']-ped['clearance_since_s'],.5-1e-8)
            self.assertEqual(0,sum(v['state']=='HOLD' for v in rows if v['one_shot']))
            summary=dict(normal_requests=r.boundary.normal_requests,readbacks=r.boundary.normal_confirmations,
                controller_calls=len(calls)+1,acks=len(r.phase.link.records),confirmed_integration_records=len(r.boundary.integration_rows),roads=sorted(roads),first_resume_frame=resumed['frame']-1,
                one_shot_frame=next(v['frame'] for v in rows if v['one_shot']),
                maximum_speed_kmh=max(v['speed'] for v in rows)*3.6,progress_m=r.raw.progress,
                endpoint=r.boundary.endpoint_completion.last,signal_environment=r.environment.rows,
                phase_stage=r.phase.stage,final_control={k:getattr(r.raw.ego.commands[-1],k) for k in ('throttle','brake')},
                limitations=['SYNTHETIC_WORLD_PIXELS_DETECTOR_BUS_LONGITUDINAL_PLANT','STEERING_DYNAMICS_NOT_VERIFIED','NOT_ACTUAL_CARLA_OR_DDS'])
            self.assertEqual({'throttle':0.,'brake':1.},summary['final_control'])
            self.assertTrue(r.boundary.pedestrian_yield_completed)
        except BaseException as exc:failure=repr(exc);raise
        finally:
            r.close()
            (OUT/'full-flow-latest.json').write_text(json.dumps(dict(rows=rows,summary=summary,cleanup=r.cleanup,termination=r.loop.termination.request,failure=failure),default=str),encoding='utf8')
        self.assertEqual('ENDPOINT_STOP_CANDIDATE',r.cleanup['follow_termination']['status'])
        self.assertEqual([],r.cleanup['core']['errors'])
        self.assertEqual(1,r.worker_stops)

    def test_startup(self):
        r=Rig('startup')
        try:
            self.assertIsNone(r.loop.termination.request,str(r.loop.termination.request))
            self.assertGreater(r.boundary.normal_requests,0)
            self.assertEqual(236.88846138645695,r.plan.route.length)
        finally:r.close()
