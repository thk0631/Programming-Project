"""R85 measured path prefix using R84 depth decoding/projection/ground fit.

This producer never extends the local plane merely because a ray is in view.
Every queried floor/volume sample needs a current depth measurement. No map GT
height, object absence or percentage acceptance substitutes for observed space.
"""
import hashlib
from math import cos, sin
from ..intersection_driving import ObservedPath
from ..types import Source
from .restart_depth import DepthCorridor


class _PixelGrid:
    """Array-like indexed read for the unchanged ground/sample functions."""
    def __init__(self, read):self.read=read
    def __getitem__(self, index):return self.read(index)


class _PackedDepth:
    """Decode only requested pixels; no interpolation or observation reuse."""
    def __init__(self, payload, width, height, geometry):
        import numpy as np
        if type(payload) is not bytes or len(payload)!=width*height*4:raise ValueError('DEPTH_BYTES')
        self.raw=np.frombuffer(payload,dtype=np.uint8).reshape(height,width,4)
        self.geometry=geometry
        self.valid=_PixelGrid(self._valid)
        self.points=_PixelGrid(self._points)

    def __getitem__(self,index):
        import numpy as np
        a=self.raw[index].astype(np.uint32)
        return (a[...,2]+256*a[...,1]+65536*a[...,0]).astype(np.float64)*(1000./16777215.)

    def _valid(self,index):
        import numpy as np
        d=self[index];return np.isfinite(d)&(d>.01)&(d<999.)

    def _points(self,index):
        import numpy as np
        d=self[index];valid=np.isfinite(d)&(d>.01)&(d<999.)
        return (self.geometry.rays[index]*np.where(valid,d,0)[...,None])@self.geometry.R.T+self.geometry.t


class RouteDepthProducer:
    def __init__(self, route, route_sha256, config, calibration, *, front_m=2.45, half_width_m=1.5):
        self.route=route;self.digest=route_sha256
        self.depth=DepthCorridor(config,calibration)
        self.front=front_m;self.half=half_width_m;self.hint=0
        self.calibration_frames=[];self.previous_plane=None;self.last_clock=None;self.calibrated=False
        if front_m<=0 or not 0<half_width_m<=2:raise ValueError('ROUTE_BODY')

    def observe(self, frame, estimate, clock, *, requested_distance_m, pose_verified=False,
                inspect_full_range=False):
        import numpy as np
        if type(inspect_full_range) is not bool:raise ValueError('DIAGNOSTIC_MODE_BOOL')
        if not np.isfinite(requested_distance_m) or not 0<requested_distance_m<=60:
            raise ValueError('FINITE_ROUTE_LOOKAHEAD')
        ego=estimate.ego;c=self.depth.c
        if (estimate.status!='READY' or not ego.position.valid() or
                ego.stamp.source not in (Source.DERIVED,Source.SENSOR) or
                not ego.stamp.valid or ego.stamp.frame!=clock.frame or ego.stamp.timestamp_s!=clock.timestamp_s or
                frame.origin.stamp.source is not Source.SENSOR or not frame.origin.stamp.valid or
                frame.origin.stamp.frame!=clock.frame or frame.origin.stamp.timestamp_s!=clock.timestamp_s or
                (frame.width,frame.height,frame.fov)!=(c['depth_width'],c['depth_height'],c['depth_fov'])):
            raise ValueError('CURRENT_SENSOR_PATH_BINDING')
        # Full sensor-Ego lineage is checked again by ScenarioCoreBridge.
        if len(estimate.origins)!=4 or any(o.stamp.source is not Source.SENSOR or not o.stamp.valid for o in estimate.origins):
            raise ValueError('PATH_EGO_ORIGINS')
        if self.last_clock is not None and (clock.frame!=self.last_clock.frame+1 or
                abs(clock.timestamp_s-self.last_clock.timestamp_s-.05)>1e-7):
            self.calibrated=False;self.calibration_frames=[]
        self.last_clock=clock
        projection=self.route.project(ego.position,self.hint);self.hint=projection.segment
        # ground() reads the same [::4,::4] pixels; floor/sample read only their
        # actual projected pixels. Keep decoding/transform arithmetic unchanged.
        d=_PackedDepth(frame.payload,frame.width,frame.height,self.depth)
        valid=d.valid;points=d.points
        coef,model=self.depth.ground(points,valid)
        model_ok=self.depth.calibration.get('readback_verified') is True and coef is not None and pose_verified is True
        if model_ok:
            stable=self.previous_plane is None or bool((abs(coef-self.previous_plane)<=np.array([.01,.01,.015])).all())
            if not stable:self.calibrated=False;self.calibration_frames=[]
            if not self.calibrated and estimate.ego.speed_mps<=.05:
                self.calibration_frames=(self.calibration_frames+[clock.frame])[-3:]
                self.calibrated=len(self.calibration_frames)==3
            self.previous_plane=coef
        else:self.calibrated=False;self.calibration_frames=[]
        verified=model_ok and self.calibrated
        prefix=0.;details=[];prefix_open=True
        if verified:
            cs,ss=cos(ego.yaw_rad),sin(ego.yaw_rad)
            # No positive claim beyond the known route or across the first unknown.
            room=min(requested_distance_m,max(0.,self.route.length-projection.s-self.front))
            def coordinates(stations,lateral):
                xy=[]
                for station in stations:
                    p=self.route.at(float(station));a=self.route.at(float(station-.01));b=self.route.at(float(station+.01))
                    tangent=np.array([b.x_m-a.x_m,b.y_m-a.y_m]);tangent/=np.linalg.norm(tangent)
                    wx=p.x_m-tangent[1]*lateral-ego.position.x_m
                    wy=p.y_m+tangent[0]*lateral-ego.position.y_m
                    xy.append(np.column_stack((cs*wx+ss*wy,ss*wx-cs*wy)))
                return np.concatenate(xy,axis=0)
            for k in range(int((room+1e-9)/.1)):
                offset=k*.1
                stations=projection.s+self.front+offset+(np.arange(4)+.5)*.025
                lateral=np.arange(-self.half+.0125,self.half,.025)
                xy=coordinates(stations,lateral);floor=np.column_stack((xy,xy@coef[:2]+coef[2]))
                _,u,v,fov=self.depth.project(floor)
                ui=np.clip(np.rint(u).astype(int),0,frame.width-1);vi=np.clip(np.rint(v).astype(int),0,frame.height-1)
                measured=points[vi,ui]
                residual=abs(measured[:,2]-measured[:,:2]@coef[:2]-coef[2])/np.sqrt(1+coef[:2]@coef[:2])
                support=fov&valid[vi,ui]&(residual<=.02)&(np.linalg.norm(measured[:,:2]-xy,axis=1)<=.025)
                # Reuse R84 5 cm volume lattice above the observed floor.
                # Fail at first unsupported floor slice, avoiding pointless distant work.
                volume_free=False;volume_fov=False
                diagnostics={}
                if support.all() or inspect_full_range:
                    vxy=coordinates(projection.s+self.front+offset+(np.arange(2)+.5)*.05,
                                    np.arange(-self.half+.025,self.half,.05))
                    base=np.column_stack((vxy,vxy@coef[:2]+coef[2]))
                    volume=np.repeat(base,42,axis=0);volume[:,2]+=np.tile(.1+np.arange(42)*.05,len(base))
                    vc,vd,vg=self.depth.sample(d,volume)
                    volume_fov=bool(vg.all());volume_free=bool((vg&(np.min(vd,axis=0)>vc[:,0]+.02)).all())
                    if inspect_full_range:
                        _,vu,vv,geometric=self.depth.project(volume)
                        sample_valid=np.all(np.isfinite(vd)&(vd>.01)&(vd<999.),axis=0)
                        diagnostics=dict(volume_samples=len(volume),
                            volume_geometric_visible=int(geometric.sum()),
                            volume_invalid_in_view=int((geometric&~sample_valid).sum()),
                            volume_blocked_or_mixed=int((vg&(np.min(vd,axis=0)<=vc[:,0]+.02)).sum()),
                            volume_uv_range=[float(vu.min()),float(vu.max()),float(vv.min()),float(vv.max())],
                            floor_invalid_in_view=int((fov&~valid[vi,ui]).sum()),
                            floor_off_plane=int((fov&valid[vi,ui]&(residual>.02)).sum()),
                            floor_pixel_support_miss=int((fov&valid[vi,ui]&(np.linalg.norm(measured[:,:2]-xy,axis=1)>.025)).sum()))
                passed=bool(support.all() and volume_free)
                details.append(dict(offset_m=offset,floor_samples=len(support),floor_valid=int(support.sum()),
                    floor_in_view=int(fov.sum()),volume_free=volume_free,volume_in_view=volume_fov,
                    status='OBSERVED_FREE' if passed else 'UNKNOWN',**diagnostics))
                if not passed:
                    prefix_open=False
                    if not inspect_full_range:break
                if prefix_open:prefix=(k+1)*.1
        proof=ObservedPath(frame.origin,self.digest,hashlib.sha256(frame.payload).hexdigest(),
            projection.s,prefix,requested_distance_m,verified)
        return proof,dict(model=model,prefix_m=prefix,slices=details,
            meaning='FINITE_RESOLUTION_CURRENT_PATH_PREFIX',
            floor_spacing_m=.025,volume_spacing_m=.05,
            calibration_frames=list(self.calibration_frames),calibrated=verified)
