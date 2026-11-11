"""RGB full-box envelope + finite-resolution current depth swept volume.

Consumes raw sensor measurements only. No CARLA actor, NPC state or map height
input. Reuses packed depth projection and measured ground fitting. A detector
box is a measured silhouette hypothesis, not an Actor identity; clipped,
ambiguous or insufficiently supported boxes cannot authorize restart.
"""
import hashlib,math
from dataclasses import replace
from .restart_depth import DepthCorridor,decode
from ..pedestrian_resume import PedestrianClearance,PersonPathEnvelope
from ..sensor_contract import MeasurementOrigin


def normalize_persons(detection):
    """Selected resume profile only. Collection proposals are not body claims.

    Use the existing .5 body-confidence requirement also for person risk.
    Low-confidence proposals remain UNKNOWN, never a free-space measurement;
    current Depth still bounds every commanded metre independent of labels.
    Only exact duplicate boxes merge. Overlapping independent silhouettes remain
    distinct; every accepted candidate needs its own path envelope. The 32 wire bound is unchanged.
    """
    persons=[];excluded=[];seen=set();selected=[];indices=[];raw=0
    for i,d in enumerate(detection.raw_detections):
        if d.raw_label!='person':selected.append(d);indices.append(i);continue
        raw+=1
        key=tuple(d.bbox_xyxy_px)
        if d.confidence<.5:excluded.append(dict(index=i,reason='BELOW_BODY_CONFIDENCE_UNKNOWN'))
        elif key in seen:excluded.append(dict(index=i,reason='EXACT_DUPLICATE_SILHOUETTE'))
        else:seen.add(key);persons.append(d);selected.append(d);indices.append(i)
    return replace(detection,raw_detections=tuple(selected)),dict(raw_person_count=raw,
        eligible_unique_count=len(persons),overflow=len(persons)>32,excluded=excluded,
        wire_to_raw_detection_index=indices,confidence_min=.5,identity_claim='NONE',absence='UNKNOWN_NOT_CLEAR')


def weak_path_regions(detection,camera,progress,route_length,prefix,calibrated,half_width):
    """Conservative horizontal silhouette cones vs the existing forward sweep.

    No low-confidence class is declared absent. No assumed object distance is
    used: intersect the whole positive-range cone with the swept lateral strip.
    Ignoring vertical position enlarges uncertainty. A cone extending beyond
    measured Depth remains UNKNOWN even when its nearer portion is observed.
    """
    from ..pedestrian_resume import WeakPathRegion4s
    f=640/math.tan(math.radians(camera.spec.horizontal_fov_deg/2))
    tx,ty,_=camera.mounting.translation_m
    result=[]
    for i,p in enumerate(detection.raw_detections):
        if p.raw_label!='person' or p.confidence>=.5:continue
        x0,y0,x1,y1=p.bbox_xyxy_px
        bounds=None;status='INVALID_BOX'
        if all(math.isfinite(v) for v in (x0,y0,x1,y1)) and 4<x0<x1<1276 and 4<y0<y1<716:
            # Include a two-pixel footprint; partial/unknown height cannot make
            # the candidate safer. All cone ranges remain possible.
            low=(x0-2-640)/f;high=(x1+2-640)/f
            a=max(.01,2.45-tx);b=max(a,route_length-progress+2.45-tx)
            for slope,limit in ((low,half_width-ty),(-high,half_width+ty)):
                if abs(slope)<1e-12:
                    if limit<0:b=-1.
                elif slope>0:b=min(b,limit/slope)
                else:a=max(a,limit/slope)
            if a>b:status='OUTSIDE_PATH_CONE'
            else:
                bounds=(progress+tx+a,progress+tx+b)
                status=('CURRENT_PATH_VOLUME_OBSERVED' if calibrated and half_width<=1.5 and bounds[1]<=progress+2.45+prefix
                        else 'UNOBSERVED_PATH_INTERSECTION')
        result.append(WeakPathRegion4s(i,p.confidence,tuple(p.bbox_xyxy_px),
            bounds[0] if bounds else None,bounds[1] if bounds else None,status))
    return tuple(result)


class ClearanceProducer:
    def __init__(self, prepared, binding, camera, geometry):
        self.prepared,self.binding,self.camera,self.geometry=prepared,binding,camera,geometry
        self.last=None;self.stable=0;self.plane=None;self.detail={}
        import numpy as np
        c=prepared.config
        # A conservative sampled envelope with 2cm depth margin. No floor
        # pixel-to-point equality: finite pixel footprint is accounted for.
        self.x=2.45+np.arange(1,176)*.2
        self.lateral=np.arange(-1.5,1.501,.15)
        # Own bounding box is calibration, not obstacle GT. Do not require an
        # arbitrary pedestrian-height box above a smaller vehicle to be empty.
        self.corners=np.asarray(geometry.calibration['ego_corners'],dtype=float)
        if self.corners.shape!=(8,3) or not np.isfinite(self.corners).all():
            raise ValueError('F01_CLEARANCE_BODY_CALIBRATION')
        if self.corners[:,2].max()-self.corners[:,2].min()<=0:
            raise ValueError('F01_CLEARANCE_BODY_HEIGHT')

    def path_xy(self, xy, ego):
        # Only the integrated curved route changes the query geometry. The
        # map supplies WHERE to query; every free/ground claim still requires
        # the current measured depth pixels, with unchanged uncertainty.
        from ..scenario_integrated import selected
        if not selected(self.prepared):return xy
        import numpy as np
        from ..m3_urban_ego import project_static
        route=self.prepared.route;s=project_static(route,ego.position).s
        stations=s+xy[:,0]
        axis=np.asarray(route.cumulative)
        pts=np.array([(p.x_m,p.y_m) for p in route.points])
        idx=np.clip(np.searchsorted(axis,stations,side='right')-1,0,len(axis)-2)
        tangent=(pts[idx+1]-pts[idx])/np.asarray(route.lengths)[idx,None]
        # End extrapolation is a query only, never proof of road/free space.
        center=pts[idx]+(stations-axis[idx])[:,None]*tangent
        world=center+xy[:,1,None]*np.column_stack((tangent[:,1],-tangent[:,0]))
        delta=world-[ego.position.x_m,ego.position.y_m]
        co,si=math.cos(ego.yaw_rad),math.sin(ego.yaw_rad)
        return np.column_stack((delta[:,0]*co+delta[:,1]*si,delta[:,0]*si-delta[:,1]*co))

    def observe(self, frame, rgb, detection, estimate, clock, packet):
        import numpy as np
        g=self.geometry;c=self.prepared.config;ego=estimate.ego
        if (not g.calibration.get('readback_verified') or frame.origin.sensor_id!=str(g.calibration['depth_id']) or
                frame.origin.stamp.frame!=clock.frame or frame.origin.stamp.timestamp_s!=clock.timestamp_s or
                rgb.stamp.frame!=clock.frame or rgb.stamp.timestamp_s!=clock.timestamp_s or
                ego.stamp.frame!=clock.frame or not ego.stamp.valid or estimate.status!='READY'):
            raise ValueError('F01_CLEARANCE_SENSOR_BINDING')
        if (frame.width,frame.height,frame.fov)!=(c['depth_width'],c['depth_height'],c['depth_fov']):raise ValueError('F01_CLEARANCE_INTRINSICS')
        d=decode(frame.payload,frame.width,frame.height)
        valid=np.isfinite(d)&(d>.01)&(d<999.)
        points=(g.rays*np.where(valid,d,0)[:,:,None])@g.R.T+g.t
        coef,model=g.ground(points,valid)
        continuous=self.last is None or (clock.frame==self.last.frame+1 and abs(clock.timestamp_s-self.last.timestamp_s-.05)<1e-7)
        self.last=clock
        stable=coef is not None and (self.plane is None or np.all(abs(coef-self.plane)<[.01,.01,.03]))
        self.stable=self.stable+1 if stable and continuous else 0
        self.plane=coef
        calibrated=self.stable>=3
        prefix=0.;visibility=dict(reason='GROUND_MODEL_NOT_STABLE',first_blocked_x_m=None)
        if calibrated:
            # Re-evaluate roof height above this frame's measured support plane.
            # .20m headroom is explicit selection metadata; depth margin and
            # all-points volume/floor checks remain independent and unchanged.
            top=float(np.max(self.corners[:,2]-self.corners[:,:2]@coef[:2]-coef[2])+c['depth_body_headroom_m'])
            z=np.append(np.arange(.15,top,.15),top)
            volume=np.stack(np.meshgrid(self.x,self.lateral,z,indexing='ij'),axis=-1).reshape(-1,3)
            volume[:,:2]=self.path_xy(volume[:,:2],ego)
            volume[:,2]+=volume[:,:2]@coef[:2]+coef[2]
            vc,vd,vg=g.sample(d,volume)
            # Adjacent depth pixel footprint plus conservative range margin.
            free=vg&(np.min(vd,axis=0)>vc[:,0]+c['depth_error_margin_m'])
            volume_ok=free.reshape(len(self.x),-1).all(axis=1)
            ok=volume_ok.copy()
            # Ground support per longitudinal row; pixel footprint distance
            # expands with range, bounded at 0.50m, never extrapolated from map.
            lateral=np.arange(-1.5,1.501,.15)
            xy=np.stack(np.meshgrid(self.x,lateral,indexing='ij'),axis=-1).reshape(-1,2)
            xy=self.path_xy(xy,ego)
            floor=np.column_stack((xy,xy@coef[:2]+coef[2]))
            cam,u,v,fov=g.project(floor);ui=np.clip(np.rint(u).astype(int),0,frame.width-1);vi=np.clip(np.rint(v).astype(int),0,frame.height-1)
            m=points[vi,ui];residual=abs(m[:,2]-m[:,:2]@coef[:2]-coef[2])
            # Ground projection has a longitudinal x²/(height*f) footprint,
            # unlike a fronto-parallel plane. Use that finite pixel footprint;
            # keep a hard 0.5m support bound and the independent volume test.
            height=max(.5,float(g.t[2]-coef[2]))
            footprint=np.minimum(.5,np.maximum(.04,1.5*np.hypot(cam[:,0]/g.f,cam[:,0]**2/(height*g.f))))
            supported=(fov&valid[vi,ui]&(residual<=.06)&(np.linalg.norm(m[:,:2]-xy,axis=1)<=footprint)).reshape(len(self.x),len(lateral)).all(axis=1)
            ok &= supported
            bad=np.flatnonzero(~ok);prefix=float((bad[0] if len(bad) else len(ok))*.2)
            own_min=np.asarray(g.calibration['ego_corners']).min(axis=0)
            own_max=np.asarray(g.calibration['ego_corners']).max(axis=0)
            own=((m>=own_min-.02)&(m<=own_max+.02)).all(axis=1)
            visibility=dict(reason='OBSERVED_PREFIX' if prefix else 'PREFIX_OCCLUDED_OR_UNSUPPORTED',
                first_blocked_x_m=float(self.x[bad[0]]) if len(bad) else None,
                own_body_floor_returns=int(own.sum()),ground_supported_rows=int(supported.sum()),
                visible_rows=int(ok.sum()),prefix_rows=int(prefix/.2),
                body_top_above_support_m=top,headroom_m=c['depth_body_headroom_m'],
                body_calibration_source='OWN_BOUNDING_BOX_NOT_OBSTACLE_GT',
                rows=[dict(x_m=float(x),volume_clear=bool(v),floor_supported=bool(s))
                      for x,v,s in zip(self.x,volume_ok,supported)],
                valid_depth_samples=int(valid.sum()),sample_count=int(len(volume)),
                first_rejected_samples=[])
            if len(bad):
                row=int(bad[0]);n=len(self.lateral)*len(z)
                for j in (row*n+np.flatnonzero(~free.reshape(len(self.x),-1)[row])[:4]):
                    visibility['first_rejected_samples'].append(dict(query_ego_m=volume[j].tolist(),
                        query_camera_depth_m=float(vc[j,0]),measured_depths_m=vd[:,j].tolist(),
                        valid_projection=bool(vg[j]),reason='DEPTH_OCCLUSION_OR_OCCUPANCY' if vg[j] else 'OUT_OF_VIEW_OR_INVALID'))
                for j in (row*len(lateral)+np.flatnonzero(~(fov&valid[vi,ui]&(residual<=.06)&(np.linalg.norm(m[:,:2]-xy,axis=1)<=footprint)).reshape(len(self.x),-1)[row])[:4]):
                    visibility['first_rejected_samples'].append(dict(query_ego_m=floor[j].tolist(),
                        measured_ego_m=m[j].tolist(),pixel=[int(ui[j]),int(vi[j])],
                        residual_m=float(residual[j]),reason='FLOOR_UNSUPPORTED'))
        body=None;reason='PERSON_NOT_OBSERVED';persons=[];ambiguous=False
        fresh=(detection is not None and detection.status=='SUCCESS' and detection.origin.stamp==rgb.stamp)
        normalization={}
        if fresh:
            selected,normalization=normalize_persons(detection)
            persons=[v for v in selected.raw_detections if v.raw_label=='person']
            ambiguous=not persons and normalization['raw_person_count']>0
        candidates=[];candidate_support=[]
        if calibrated and persons:
            # Shared projection; adding candidates does not repeat the full
            # depth-image transform. Extrinsics/intrinsics are unchanged.
            cam=points-np.asarray(self.camera.mounting.translation_m)
            f=rgb.width/2/math.tan(math.radians(self.camera.spec.horizontal_fov_deg/2))
            with np.errstate(divide='ignore',invalid='ignore'):
                u=rgb.width/2+f*cam[:,:,1]/cam[:,:,0];v=rgb.height/2-f*cam[:,:,2]/cam[:,:,0]
        # One independent full silhouette envelope per accepted person proposal.
        # No merging, nearest-person selection, actor identity or GT count.
        for index,person in enumerate(persons[:32]):
            body=None;along=None;reason='GROUND_MODEL_NOT_STABLE'
            support_detail=dict(index=index,bbox_xyxy_px=list(person.bbox_xyxy_px),confidence=person.confidence,
                depth_samples=0,foreground_samples=0,range_uncertainty_m=.65,projection_margin_m=c['rgb_extent_margin_m'])
            if calibrated:
                box=person.bbox_xyxy_px;x0,y0,x1,y1=box
                # Reject truncated silhouettes and aspect ratios compatible with
                # partial bodies. This is an explicit perceptual assumption, logged.
                if 4<x0<x1<rgb.width-4 and 4<y0<y1<rgb.height-4 and y1-y0>=18 and 1.5<=(y1-y0)/max(1.,x1-x0)<=5.5:
                    support=valid&(cam[:,:,0]>.5)&(u>=x0)&(u<=x1)&(v>=y0)&(v<=y1)
                    cloud=points[support];uv=np.column_stack((u[support],v[support]))
                    support_detail['depth_samples']=len(cloud)
                    if len(cloud)>=20:
                        # Nearest coherent depth band; no depth from a distant
                        # background can masquerade as the detected person's body.
                        near=float(np.quantile(cloud[:,0],.1));keep=abs(cloud[:,0]-near)<=.65
                        fg=cloud[keep];fuv=uv[keep]
                        support_detail.update(foreground_samples=len(fg),near_quantile_m=near,
                            foreground_vertical_m=float(np.ptp(fg[:,2])) if len(fg) else 0.,
                            bbox_support_fraction_uv=(np.ptp(fuv,axis=0)/[x1-x0,y1-y0]).tolist() if len(fg) else [0.,0.])
                        support_detail['failed_checks']=[name for name,ok in (
                            ('FOREGROUND_SAMPLES_GE20',len(fg)>=20),
                            ('VERTICAL_EXTENT_GE015M',len(fg)>0 and np.ptp(fg[:,2])>=.15),
                            ('RGB_VERTICAL_SUPPORT_GE70PCT',len(fg)>0 and np.ptp(fuv[:,1])>=(y1-y0)*.7),
                            ('RGB_HORIZONTAL_SUPPORT_GE70PCT',len(fg)>0 and np.ptp(fuv[:,0])>=(x1-x0)*.7)) if not ok]
                        # Position evidence, not an adult-human height test:
                        # require coherent, nonplanar vertical extent and depth
                        # support across BOTH axes of the full detected box.
                        # Full-box projection and .65m/.4m uncertainty remain.
                        if (len(fg)>=20 and np.ptp(fg[:,2])>=.15 and
                                np.ptp(fuv[:,1])>=(y1-y0)*.7 and np.ptp(fuv[:,0])>=(x1-x0)*.7):
                            distance=max(.1,near-self.camera.mounting.translation_m[0]-.65)
                            # Project both full RGB box sides at conservative near
                            # and far range, enclosing unseen silhouette interiors.
                            from ..scenario_integrated import selected
                            integrated=selected(self.prepared)
                            anchor=self.prepared.config['pedestrian_segment_start_m'] if integrated else 0.
                            center=self.prepared.route.at(anchor);heading=c.get('crossing_heading_rad',self.prepared.start['yaw_rad'])
                            lateral=[];longitudinal=[]
                            for px in (x0,x1):
                                for dx in (distance,distance+1.3):
                                    lx=dx+self.camera.mounting.translation_m[0]
                                    ly=-(px-rgb.width/2)/f*dx-self.camera.mounting.translation_m[1]
                                    wx=ego.position.x_m+lx*math.cos(ego.yaw_rad)-ly*math.sin(ego.yaw_rad)
                                    wy=ego.position.y_m+lx*math.sin(ego.yaw_rad)+ly*math.cos(ego.yaw_rad)
                                    lateral.append(-(wx-center.x_m)*math.sin(heading)+(wy-center.y_m)*math.cos(heading))
                                    longitudinal.append(anchor+(wx-center.x_m)*math.cos(heading)+(wy-center.y_m)*math.sin(heading))
                            body=(min(lateral)-c['rgb_extent_margin_m'],max(lateral)+c['rgb_extent_margin_m'])
                            along=(min(longitudinal)-c['rgb_extent_margin_m'],max(longitudinal)+c['rgb_extent_margin_m'])
                            reason='RGB_FULL_BOX_DEPTH_ENVELOPE'
                        else:reason='BODY_SUPPORT_FAILED:'+support_detail['failed_checks'][0]
                    else:reason='BODY_DEPTH_UNSUPPORTED'
                else:reason='BODY_CLIPPED_OR_PARTIAL'
            candidates.append(PersonPathEnvelope(index,along[0] if along else None,along[1] if along else None,
                body[0] if body else None,body[1] if body else None,body is not None,reason,tuple(person.bbox_xyxy_px)))
            support_detail['reason']=reason;candidate_support.append(support_detail)
        all_observed=bool(candidates) and all(v.observed for v in candidates)
        body=(min(v.lateral_min_m for v in candidates),max(v.lateral_max_m for v in candidates)) if all_observed else None
        reason=('ALL_PERSON_PATH_ENVELOPES_OBSERVED' if all_observed else
                'PERSON_PATH_POSITION_UNKNOWN' if persons else
                'PERSON_CLASSIFICATION_AMBIGUOUS' if ambiguous else 'PERSON_NOT_OBSERVED')
        if len(persons)>32:
            body=None;reason='PERSON_CAPACITY_UNKNOWN'
            candidates=[PersonPathEnvelope(i,None,None,None,None,False,reason,tuple(persons[i].bbox_xyxy_px)) for i in range(32)]
        half_width=max(1.5,float(np.max(np.abs(self.corners[:,1])))+.5)
        from ..m3_urban_ego import project_static
        progress=project_static(self.prepared.route,ego.position).s
        def world(x):
            q=self.path_xy(np.asarray([[x,0.]],dtype=float),ego)[0]
            return [ego.position.x_m+q[0]*math.cos(ego.yaw_rad)+q[1]*math.sin(ego.yaw_rad),
                    ego.position.y_m+q[0]*math.sin(ego.yaw_rad)-q[1]*math.cos(ego.yaw_rad)]
        visibility['query_region']=dict(coordinates='project_world_xy_m',origin='CURRENT_EGO_SENSOR_POSE',
            frame=clock.frame,progress_m=progress,crossing_distance_m=c['crossing_s_m']-progress,
            start_world_xy_m=world(float(self.x[0])),end_world_xy_m=world(float(self.x[-1])),
            first_blocked_world_xy_m=world(visibility['first_blocked_x_m']) if visibility['first_blocked_x_m'] is not None else None,
            ego_x_range_m=[float(self.x[0]),float(self.x[-1])],visible_origin='FRONT_ENVELOPE_X_2.45',
            crossing_region_role='PERSON_EXIT_ONLY_NOT_DEPTH_HORIZON')
        result=PedestrianClearance(self.binding.run_id,self.binding.session_id,self.binding.world_id,self.binding.ego_id,
            self.prepared.binding.route_sha256,frame.origin,MeasurementOrigin(rgb.sensor_id,rgb.stamp),
            hashlib.sha256(frame.payload).hexdigest(),hashlib.sha256(rgb.payload).hexdigest(),progress,prefix,
            min(32,len(persons)),body[0] if body else None,body[1] if body else None,body is not None,calibrated,reason,tuple(candidates),half_width)
        if c.get('resume_policy') in ('pedestrian_last_valid_4s_v1','pedestrian_one_shot_yield_v1'):
            from ..pedestrian_resume import LossEvidence4s,PersonMeasurement4s
            weak=weak_path_regions(detection,self.camera,progress,self.prepared.route.length,prefix,calibrated,half_width) if fresh else ()
            loss=LossEvidence4s(c['resume_policy'],clock.frame,clock.timestamp_s,fresh and len(weak)<=512,
                tuple(PersonMeasurement4s(i,p.confidence,candidate_support[i].get('near_quantile_m')) for i,p in enumerate(persons[:32])),weak[:512])
            result=replace(result,loss_4s=loss)
        self.detail=dict(ground=model,calibrated=calibrated,visible_distance_m=prefix,person_candidates=len(persons),
            person_normalization=normalization,visibility=visibility,
            candidates=[vars(v) for v in candidates],candidate_depth_support=candidate_support,path_half_width_m=half_width,
            body_lateral_interval_m=body,reason=reason,volume_spacing_m=[.2,.15,.15],depth_margin_m=.02,
            semantics='FINITE_SENSOR_RESOLUTION_WITH_ERROR_MARGIN; full silhouette hypothesis, not identity or GT',
            actual_accuracy='NOT_VALIDATED_BY_OFFLINE_TEST')
        if result.loss_4s is not None:
            from dataclasses import asdict
            self.detail['loss_4s']=asdict(result.loss_4s)
        return result
