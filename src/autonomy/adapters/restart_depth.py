"""R84 packed depth -> bounded observed local volume; no occupancy GT.

UE pinhole forward-axis depth, not unit-ray distance. 10cm cells are checked
at 2.5cm floor spacing and 5cm volume spacing. Missing/occluded cells stay 0.
This is a finite-resolution simulator observation, not continuous-space proof.
"""
from dataclasses import dataclass, asdict
import hashlib,json,math
from ..types import Stamp,Source
from ..sensor_contract import MeasurementOrigin
from ..scenario_local_restart import LocalPermission

@dataclass(frozen=True)
class DepthFrame:
    origin: MeasurementOrigin
    width: int
    height: int
    fov: float
    payload: bytes
    transform: tuple[float,...]

def decode(payload,width=640,height=480):
    import numpy as np
    if type(payload) is not bytes or len(payload)!=width*height*4:raise ValueError('DEPTH_BYTES')
    a=np.frombuffer(payload,dtype=np.uint8).reshape(height,width,4).astype(np.uint32)
    return (a[:,:,2]+256*a[:,:,1]+65536*a[:,:,0]).astype(np.float64)*(1000./16777215.)

def rotation(pitch,yaw,roll):
    import numpy as np
    p,y,r=map(math.radians,(pitch,yaw,roll));cp,sp,cy,sy,cr,sr=math.cos(p),math.sin(p),math.cos(y),math.sin(y),math.cos(r),math.sin(r)
    return np.array([[cp*cy,cy*sp*sr-sy*cr,-cy*sp*cr-sy*sr],
                     [cp*sy,sy*sp*sr+cy*cr,-sy*sp*cr+cy*sr],[sp,-cp*sr,cp*cr]])

class DepthCorridor:
    def __init__(self,config,calibration):
        import numpy as np
        self.c=config;self.calibration=calibration
        self.digest=hashlib.sha256(json.dumps(calibration,sort_keys=True).encode()).hexdigest()
        self.R=rotation(*config['depth_rotation']);self.t=np.array(config['depth_xyz'])
        self.f=config['depth_width']/(2*math.tan(math.radians(config['depth_fov']/2)))
        self.calibrated=False;self.calibration_frames=[];self.last_frame=None
        self.bad_frames=0;self.rejected=False;self.last_plane=None;self.last_detail={};self.acquisition_frames=0
        # Four-by-four interior floor samples per 10cm cell.
        x=2.45+(np.arange(80)+.5)*.025;y=-1.5+(np.arange(120)+.5)*.025
        self.xy=np.stack(np.meshgrid(x,y,indexing='ij'),axis=-1).reshape(-1,2)
        # Whole swept 2m x 3m volume, incl .5m move + 1.5m local reserve.
        # Independent 6.3m boundary budget remains in remote constraint.
        xx=2.45+(np.arange(40)+.5)*.05;yy=-1.5+(np.arange(60)+.5)*.05
        zz=np.arange(.10,2.151,.05)
        self.volume=np.stack(np.meshgrid(xx,yy,zz,indexing='ij'),axis=-1).reshape(-1,3)
        v,u=np.indices((config['depth_height'],config['depth_width']))
        self.rays=np.stack((np.ones_like(u),(u-config['depth_width']/2)/self.f,
                           -(v-config['depth_height']/2)/self.f),axis=-1)

    def project(self,points):
        import numpy as np
        cam=(points-self.t)@self.R
        u=self.c['depth_width']/2+self.f*cam[:,1]/cam[:,0]
        v=self.c['depth_height']/2-self.f*cam[:,2]/cam[:,0]
        valid=(cam[:,0]>.01)&np.isfinite(u)&np.isfinite(v)&(u>=1)&(v>=1)&(u<self.c['depth_width']-2)&(v<self.c['depth_height']-2)
        return cam,u,v,valid

    def sample(self,depth,points):
        import numpy as np
        cam,u,v,valid=self.project(points)
        ui=np.clip(np.floor(u).astype(int),1,self.c['depth_width']-3)
        vi=np.clip(np.floor(v).astype(int),1,self.c['depth_height']-3)
        ds=np.stack([depth[vi+dv,ui+du] for du,dv in ((0,0),(1,0),(0,1),(1,1))])
        valid &= np.all(np.isfinite(ds)&(ds>.01)&(ds<999.),axis=0)
        return cam,ds,valid

    def ground(self,points,valid):
        """Measured support candidate, constrained by own body and route corridor.

        A fit alone does not identify a road. Require low support-height, limited
        slope and spatially distributed connected support. No map height/GT.
        Separate visibility of the entire swept space is still required.
        """
        import numpy as np
        corners=np.asarray(self.calibration.get('ego_corners',[[-2.44,-1.,0.],[2.44,1.,1.5]]))
        bottom=float(corners[:,2].min())
        p=points[::4,::4];v=valid[::4,::4]
        tilt_envelope=math.tan(math.radians(8))*np.linalg.norm(p[:,:,:2],axis=2)
        mask=v&(p[:,:,0]>=2.6)&(p[:,:,0]<=4.4)&(abs(p[:,:,1])<=1.45)&(p[:,:,2]>=bottom-.35-tilt_envelope)&(p[:,:,2]<=bottom+.03+tilt_envelope)
        p=p[mask]
        if len(p)<120:return None,dict(reason='INSUFFICIENT_LOW_SUPPORT',samples=len(p))
        A=np.column_stack((p[:,:2],np.ones(len(p))))
        # Median-seeded, deterministic robust fit; retain residual evidence.
        keep=abs(p[:,2]-np.median(p[:,2]))<=.06
        for _ in range(3):
            if keep.sum()<120:return None,dict(reason='INSUFFICIENT_PLANE_INLIERS',samples=len(p))
            coef=np.linalg.lstsq(A[keep],p[keep,2],rcond=None)[0]
            residual=abs(p[:,2]-A@coef);keep=residual<=.015
        ix=np.clip(((p[:,0]-2.6)/1.8*6).astype(int),0,5)
        iy=np.clip(((p[:,1]+1.45)/2.9*4).astype(int),0,3)
        bins=np.bincount((ix[keep]*4+iy[keep]),minlength=24).reshape(6,4)>=5
        detail=dict(coefficients_ego_z_ax_by_c=coef.tolist(),samples=len(p),inliers=int(keep.sum()),
            residual_p50_m=float(np.median(residual[keep])),residual_p95_m=float(np.quantile(residual[keep],.95)),
            residual_max_inlier_m=float(residual[keep].max()),support_tiles=bins.astype(int).tolist(),
            support_height_body_bottom_m=bottom,meaning='LOW_CONTINUOUS_SUPPORT_CANDIDATE_NOT_SEMANTIC_ROAD_CLASS')
        if (np.linalg.norm(coef[:2])>math.tan(math.radians(8)) or not bottom-.35<=coef[2]<=bottom+.03 or
            bins.sum()<12 or not bins[0].any() or not bins[-1].any() or not bins[:,0].any() or not bins[:,-1].any()):
            return None,dict(detail,reason='SUPPORT_GEOMETRY_OR_DISTRIBUTION_REJECTED')
        return coef,dict(detail,reason='MEASURED_SUPPORT_MODEL_VALID')

    def measure(self,d):
        """No time state; used unchanged by saved-data replay and live producer."""
        import numpy as np
        valid=np.isfinite(d)&(d>.01)&(d<999.)
        points=(self.rays*np.where(valid,d,0)[:,:,None])@self.R.T+self.t
        coef,model=self.ground(points,valid)
        if coef is None:
            return np.zeros((20,30),bool),np.zeros((20,30),bool),dict(model=model,model_valid=False,
                floor_max_error_m=0.,obstacle_pixels=0,space_status='SPACE_UNKNOWN')
        fp=np.column_stack((self.xy,self.xy@coef[:2]+coef[2]))
        cam,u,v,fov=self.project(fp)
        # Use the pixel footprint containing the projected point. Compare its
        # measured 3-D return to the fitted plane, not to another pixel's ray.
        ui=np.clip(np.rint(u).astype(int),0,self.c['depth_width']-1)
        vi=np.clip(np.rint(v).astype(int),0,self.c['depth_height']-1)
        measured=points[vi,ui];depth_valid=valid[vi,ui]
        residual=abs(measured[:,2]-measured[:,:2]@coef[:2]-coef[2])/math.sqrt(1.+float(coef[:2]@coef[:2]))
        corners=np.asarray(self.calibration.get('ego_corners',[[-2.44,-1.,0.],[2.44,1.,1.5]]))
        own=((measured>=corners.min(axis=0)-.002)&(measured<=corners.max(axis=0)+.002)).all(axis=1)
        # Finite pixel-footprint support only; distant/mixed returns cannot fill a hole.
        separation=np.linalg.norm(measured[:,:2]-self.xy,axis=1)
        support=fov&depth_valid&~own&(residual<=.02)&(separation<=.025)
        cells=support.reshape(20,4,30,4).all(axis=(1,3))
        floor_reason=np.full(len(fp),'VALID_GROUND',dtype=object)
        floor_reason[residual>.02]='OTHER_SURFACE';floor_reason[separation>.025]='OCCLUDED_OR_MIXED'
        floor_reason[own]='SELF_BODY';floor_reason[~depth_valid]='INVALID_DEPTH';floor_reason[~fov]='OUT_OF_VIEW'
        vp=self.volume.copy();vp[:,2]+=vp[:,:2]@coef[:2]+coef[2]
        vc,vd,vg=self.sample(d,vp)
        free=vg&(np.min(vd,axis=0)>vc[:,0]+.02)
        volumes=free.reshape(20,2,30,2,-1).all(axis=(1,3,4))
        elevation=points[:,:,2]-(points[:,:,:2]@coef[:2]+coef[2])
        hit=valid&(points[:,:,0]>=2.45)&(points[:,:,0]<=4.45)&(abs(points[:,:,1])<=1.5)&(elevation>.10)&(elevation<2.2)
        obstacle=int(hit.sum())
        status='SPACE_OCCUPIED' if obstacle else 'SPACE_CLEAR' if cells.all() and volumes.all() else 'SPACE_UNKNOWN'
        # Full cell classification is preserved, no percentage acceptance.
        fr=floor_reason.reshape(20,4,30,4).transpose(0,2,1,3).reshape(600,16)
        cell_reasons=['VALID_GROUND' if cells.flat[i] else '|'.join(sorted(set(r)-{'VALID_GROUND'})) or 'UNSUPPORTED' for i,r in enumerate(fr)]
        volume_fov=vg.reshape(20,2,30,2,-1).all(axis=(1,3,4))
        volume_reasons=np.where(volumes,'OBSERVED_FREE',np.where(volume_fov,'OCCLUDED_OR_OCCUPIED','OUT_OF_VIEW_OR_INVALID'))
        return cells,volumes,dict(model=model,model_valid=True,space_status=status,obstacle_pixels=obstacle,
            floor_max_error_m=float(residual[support].max()) if support.any() else 0.,
            floor_cell_reasons=cell_reasons,volume_cell_reasons=volume_reasons.reshape(-1).tolist(),
            rejected_floor_samples=[dict(index=int(i),reason=str(floor_reason[i]),pixel=[int(ui[i]),int(vi[i])],
                measured_ego=measured[i].tolist(),query_ego=fp[i].tolist(),residual_m=float(residual[i]),separation_m=float(separation[i]))
                for i in np.flatnonzero(~support)],
            volume_out_of_view_indices=np.flatnonzero(~self.project(vp)[3]).tolist())

    def observe(self,frame,rgb,radar,estimate,clock,signal):
        import numpy as np
        if (frame.origin.stamp.frame!=clock.frame or frame.origin.stamp.timestamp_s!=clock.timestamp_s or
            not frame.origin.stamp.valid or frame.origin.stamp.source is not Source.SENSOR or
            (frame.width,frame.height,frame.fov)!=(self.c['depth_width'],self.c['depth_height'],self.c['depth_fov']) or
            rgb.stamp.frame!=clock.frame or radar.stamp.frame!=clock.frame or
            rgb.stamp.timestamp_s!=clock.timestamp_s or radar.stamp.timestamp_s!=clock.timestamp_s or
            not rgb.stamp.valid or not radar.stamp.valid):raise ValueError('DEPTH_SYNC_CALIBRATION')
        if self.rejected:raise RuntimeError('DEPTH_CALIBRATION_REJECTED_LATCHED')
        if self.last_frame is not None and clock.frame!=self.last_frame+1:raise ValueError('DEPTH_FRAME_SEQUENCE')
        self.last_frame=clock.frame
        self.acquisition_frames+=1
        d=decode(frame.payload,frame.width,frame.height)
        cells,volumes,metrics=self.measure(d)
        model_valid=metrics['model_valid'] and self.calibration.get('readback_verified') is True
        if model_valid:
            coef=np.asarray(metrics['model']['coefficients_ego_z_ax_by_c'])
            stable=self.last_plane is None or (abs(coef-self.last_plane)<=np.array([.01,.01,.015])).all()
            self.bad_frames=0
            if not self.calibrated and estimate.ego.speed_mps<=.05:
                self.calibration_frames=(self.calibration_frames+[clock.frame])[-3:] if stable else [clock.frame]
                if len(self.calibration_frames)==3:self.calibrated=True
            self.last_plane=coef
        else:
            self.bad_frames+=1;self.calibration_frames=[]
            if self.calibration.get('readback_verified') is not True:
                metrics['model']['reason']='SAME_FRAME_POSE_NOT_VERIFIED'
            if self.bad_frames>=3:self.rejected=True
        if not self.calibrated and self.acquisition_frames>=20:
            self.rejected=True;metrics['model']['reason']='CALIBRATION_NEW_FRAME_BUDGET_EXHAUSTED'
        state='CALIBRATION_REJECTED' if self.rejected else 'CALIBRATED' if self.calibrated and model_valid else 'CALIBRATING'
        self.last_detail=dict(metrics,calibration_state=state,bad_frames=self.bad_frames,
            calibration_frames=list(self.calibration_frames),calibrated=self.calibrated and model_valid)
        if self.rejected:raise RuntimeError('DEPTH_CALIBRATION_REJECTED:'+metrics['model']['reason'])
        obstacle=metrics['obstacle_pixels']
        color=signal.observation.state.value.upper() if signal.observation.stamp.valid else 'UNKNOWN'
        if color not in ('RED','YELLOW','GREEN'):color='UNKNOWN'
        proof=LocalPermission(Stamp(Source.DERIVED,clock.timestamp_s,clock.frame,True),frame.origin,
            MeasurementOrigin(rgb.sensor_id,rgb.stamp),MeasurementOrigin(radar.sensor_id,radar.stamp),
            hashlib.sha256(frame.payload).hexdigest(),hashlib.sha256(rgb.payload).hexdigest(),self.digest,
            'ego-front-x2.45:4.45-y-1.5:1.5',''.join('1' if b else '0' for b in cells.flat),
            ''.join('1' if b else '0' for b in volumes.flat),self.calibrated and model_valid,color,
            'opendrive:466/road:8/lane:-1',metrics['floor_max_error_m'],obstacle,clock.timestamp_s+.1)
        return proof,dict(self.last_detail,floor_cells=int(cells.sum()),volume_cells=int(volumes.sum()),cells=600,
            depth_semantics='FORWARD_AXIS_Z_BUFFER',
            floor_sample_spacing_m=.025,volume_sample_spacing_m=.05,minimum_obstacle_height_m=.10,
            uncertainty='Sub-resolution and unsampled geometry not certified; UNKNOWN outside corridor',
            proof=asdict(proof))
