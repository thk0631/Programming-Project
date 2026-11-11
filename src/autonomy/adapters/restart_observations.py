"""R84 sensor producer: measured corridor visibility, positive obstacles, RGB lamp.

Frustum coverage is NOT unoccluded free space. Sparse radar hit rays and RGB
boxes cannot certify the unmeasured cells between rays. No CARLA state input.
"""
from dataclasses import asdict, replace
from math import atan2, hypot, radians
from ..m3_raw import SensorMount, raw_packet_error
from ..m3_radar_camera import radar_to_camera, polar_to_local, project_camera
from ..m3_signal import observe_signal, SignalRegion, projected_roi
from ..m3_signal_shadow import camera_points
from ..sensor_contract import MeasurementOrigin
from ..types import Source, finite
from ..scenario_restart import CorridorEvidence

ZERO = SensorMount((0.,0.,0.),(0.,0.,0.))


def generic_lamp_roi(vertices,ego,camera):
    """Color-independent interior rectangle for differently oriented housings.

    Intersect opposite broad-face projections. No pixels outside either face
    may enter the HSV reader. Small/clipped lamps remain UNKNOWN.
    """
    from math import ceil,floor
    uv=[project_camera(p,camera.spec) for p in camera_points(vertices,ego,camera.mounting.translation_m)]
    if any(p is None for p in uv):return None
    def hull(points):
        points=sorted(set(points))
        def cross(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
        lower=[];upper=[]
        for p in points:
            while len(lower)>1 and cross(lower[-2],lower[-1],p)<=0:lower.pop()
            lower.append(p)
        for p in reversed(points):
            while len(upper)>1 and cross(upper[-2],upper[-1],p)<=0:upper.pop()
            upper.append(p)
        return lower[:-1]+upper[:-1]
    def inside(p,poly):
        return len(poly)>=3 and all((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])>=0
            for a,b in zip(poly,poly[1:]+poly[:1]))
    results=[]
    for faces in (((0,1,4,5),(2,3,6,7)),((0,1,2,3),(4,5,6,7))):
        polygons=[hull([uv[i] for i in face]) for face in faces]
        left=max(min(p[0] for p in poly) for poly in polygons);right=min(max(p[0] for p in poly) for poly in polygons)
        top=max(min(p[1] for p in poly) for poly in polygons);bottom=min(max(p[1] for p in poly) for poly in polygons)
        if right<=left or bottom<=top:continue
        cx=(left+right)/2;cy=(top+bottom)/2
        for factor in (1.,.9,.8,.7,.6,.5,.4,.3):
            x0=ceil(cx-(right-left)*factor/2);x1=floor(cx+(right-left)*factor/2)
            y0=ceil(cy-(bottom-top)*factor/2);y1=floor(cy+(bottom-top)*factor/2)
            if (0<=x0<x1<=camera.spec.width and 0<=y0<y1<=camera.spec.height and
                all(inside(p,poly) for poly in polygons for p in ((x0,y0),(x0,y1),(x1,y0),(x1,y1)))):
                results.append((x0,y0,x1,y1));break
    return max(results,key=lambda b:(b[2]-b[0])*(b[3]-b[1])) if results else None


def lamp_interior_roi(vertices, ego, camera):
    """Road8/466 vertical housing: common projection of its two broad faces.

    The enclosing 3-D box's silhouette rectangle also contains background at
    its lower side corners. Only pixels wholly inside BOTH projected faces
    are eligible lamp samples. No temporal reuse or color-dependent cropping.
    CARLA BoundingBox vertex ordering is preserved by the producer calibration.
    Empty/clipped geometry remains UNKNOWN via the existing signal reader.
    """
    from math import ceil, floor
    points=camera_points(vertices,ego,camera.mounting.translation_m)
    uv=[project_camera(p,camera.spec) for p in points]
    if any(p is None for p in uv):return None
    faces=[]
    for indices in ((0,1,4,5),(2,3,6,7)):
        # The common vertical strip excludes perspective side/background pixels.
        left=[uv[i][0] for i in indices[:2]];right=[uv[i][0] for i in indices[2:]]
        if max(left)>=min(right):return None
        faces.append((max(left),max(uv[i][1] for i in (indices[1],indices[3])),
                      min(right),min(uv[i][1] for i in (indices[0],indices[2]))))
    box=(ceil(max(v[0] for v in faces)),ceil(max(v[1] for v in faces)),
         floor(min(v[2] for v in faces)),floor(min(v[3] for v in faces)))
    x0,y0,x1,y1=box
    return box if 0<=x0<x1<=camera.spec.width and 0<=y0<y1<=camera.spec.height else None


class RestartObservationProducer:
    """Own no sensors; optional consumer of the existing same-frame pipeline.

Static floor/lamp geometry is map calibration, never dynamic occupancy truth.
The supplied lamp association must have a recorded road/lane reference; live
readback of that static geometry remains a separate precondition for actuation.
"""
    def __init__(self, camera, radar, *, lamp_vertices, lamp_reference,
                 color_policy, ground_z_m, stop_xy, zone_id='road8-upstream',
                 front_m=2.45, length_m=2., half_width_m=1.25,generic_lamp=False):
        if (camera.parent_ego_reference != radar.parent_ego_reference or
                camera.mounting.rotation_deg != (0.,0.,0.) or
                not lamp_reference or len(lamp_vertices)!=8 or
                not all(finite(v) for p in lamp_vertices for v in p) or
                not finite(ground_z_m) or not all(finite(v) and v>0 for v in
                    (front_m,length_m,half_width_m))):
            raise ValueError('EXPLICIT_RESTART_SENSOR_GEOMETRY_REQUIRED')
        self.camera,self.radar=camera,radar
        self.vertices=tuple(lamp_vertices);self.lamp_reference=lamp_reference
        self.policy=color_policy;self.ground=ground_z_m;self.stop_xy=stop_xy
        self.zone=zone_id;self.front=front_m;self.length=length_m;self.half=half_width_m
        self.generic_lamp=generic_lamp

    def observe(self, rgb, radar, estimate, clock, detection=None):
        errors=[]
        for packet,config in ((rgb,self.camera),(radar,self.radar)):
            e=raw_packet_error(packet,config,clock,max_image_bytes=1280*720*4,max_radar_detections=256)
            if e:errors.append(str(e))
            if (packet.stamp.frame!=clock.frame or packet.stamp.timestamp_s!=clock.timestamp_s or
                    not packet.stamp.fresh(clock.timestamp_s,.1,clock.frame)):
                errors.append('SAME_FRESH_FRAME_REQUIRED')
        ego=estimate.ego
        if (estimate.status!='READY' or not ego.position.valid() or not finite(ego.yaw_rad) or
                ego.stamp.source not in (Source.DERIVED,Source.SENSOR) or
                ego.stamp.frame!=clock.frame or ego.stamp.timestamp_s!=clock.timestamp_s or
                not ego.stamp.valid or len(estimate.origins)!=4):
            errors.append('SENSOR_EGO_NOT_READY')
        origins=estimate.origins
        if (len(origins)!=4 or any(type(o) is not MeasurementOrigin or
                o.stamp.source is not Source.SENSOR or not o.sensor_id or
                not o.stamp.fresh(clock.timestamp_s,.1+1e-9,clock.frame) for o in origins)):
            errors.append('FOUR_SENSOR_ORIGINS_REQUIRED')
        elif (origins[0].stamp!=origins[1].stamp or origins[2].stamp!=origins[3].stamp or
              origins[0].stamp.frame!=clock.frame-1 or origins[2].stamp.frame!=clock.frame or
              origins[2].stamp.timestamp_s!=clock.timestamp_s or
              origins[0].sensor_id!=origins[2].sensor_id or origins[1].sensor_id!=origins[3].sensor_id or
              origins[0].sensor_id==origins[1].sensor_id):
            errors.append('FOUR_SENSOR_ORIGINS_MISMATCH')
        if errors:raise ValueError(';'.join(errors))
        # Road8 is level in the stored XODR; retain this assumption explicitly.
        floor_z=self.ground-ego.position.z_m
        points=[(self.front+self.length*i/8,self.half*j/4,floor_z)
                for i in range(9) for j in range(-4,5)]
        returns=[radar_to_camera(polar_to_local(p),self.radar.mounting,ZERO) for p in radar.detections]
        fresh_detection=(detection is not None and detection.status=='SUCCESS' and
                         detection.origin.stamp==rgb.stamp)
        boxes=tuple(d.bbox_xyxy_px for d in detection.raw_detections if d.confidence>=.1) if fresh_detection else ()
        cells=[]
        for point in points:
            cp=radar_to_camera(point,ZERO,self.camera.mounting);uv=project_camera(cp,self.camera.spec)
            in_rgb=uv is not None and 0<=uv[0]<rgb.width and 0<=uv[1]<rgb.height
            rp=radar_to_camera(point,ZERO,self.radar.mounting)
            in_radar=(rp[0]>0 and abs(atan2(rp[1],rp[0]))<=radians(self.radar.spec.horizontal_fov_deg/2)
                and abs(atan2(rp[2],hypot(rp[0],rp[1])))<=radians(self.radar.spec.vertical_fov_deg/2)
                and rp[0]<=self.radar.spec.range_m)
            overlaps=tuple(k for k,b in enumerate(boxes) if in_rgb and b[0]<=uv[0]<b[2] and b[1]<=uv[1]<b[3])
            pixel=None
            if in_rgb and rgb.payload is not None:
                index=4*(int(uv[1])*rgb.width+int(uv[0]));pixel=tuple(rgb.payload[index:index+3])
            cells.append(dict(ego_local_floor_xyz=point,pixel_uv=uv,in_rgb_frustum=in_rgb,
                in_radar_frustum=in_radar,pixel_bgr=pixel,detected_bbox_overlap=overlaps,
                occupancy='UNKNOWN',reason='OUT_OF_RGB_VIEW' if not in_rgb else
                    'POSSIBLE_OCCLUSION' if overlaps else 'NO_POSITIVE_DEPTH_OR_ROAD_SURFACE_PROOF'))
        obstacles=tuple(i for i,p in enumerate(returns) if self.front<=p[0]<=self.front+self.length
                        and abs(p[1])<=self.half and floor_z+.1<=p[2]<=floor_z+2.)
        envelope=projected_roi(camera_points(self.vertices,ego,self.camera.mounting.translation_m),self.camera.spec)
        roi=(generic_lamp_roi if self.generic_lamp else lamp_interior_roi)(self.vertices,ego,self.camera)
        from math import cos,sin
        # Project static CARLA stop point into sensor-derived forward direction.
        gap=(self.stop_xy[0]-ego.position.x_m)*cos(ego.yaw_rad)+(-self.stop_xy[1]-ego.position.y_m)*sin(ego.yaw_rad)-self.front
        signal=observe_signal(rgb,self.camera,SignalRegion(True,True,roi,gap,clock.frame,clock.timestamp_s),clock,self.policy,max_age_s=.1)
        origin=MeasurementOrigin(rgb.sensor_id,rgb.stamp);ro=MeasurementOrigin(radar.sensor_id,radar.stamp)
        corridor=CorridorEvidence(self.zone,replace(rgb.stamp,source=Source.DERIVED),origin,ro,
            False, bool(obstacles or any(c['detected_bbox_overlap'] for c in cells)),False,False,
            'R84_RGB_RADAR_VISIBILITY_V1',clock.timestamp_s+.1)
        return dict(corridor=corridor,signal=signal,details=dict(
            frame=clock.frame,timestamp_s=clock.timestamp_s,source='sensor',
            rgb_frustum_count=sum(c['in_rgb_frustum'] for c in cells),
            radar_frustum_count=sum(c['in_radar_frustum'] for c in cells),sample_count=len(cells),
            cells=cells,obstacle_return_indices=obstacles,radar_return_count=len(returns),
            status='RISK' if obstacles else 'UNKNOWN',free_space=False,
            occlusion_status='POSSIBLE_OCCLUSION' if corridor.occluded else 'UNKNOWN',
            risk_resolved=False,lamp_roi=roi,lamp_envelope_roi=envelope,
            lamp_roi_policy='COMMON_BROAD_FACE_INTERIOR_ROAD8_466',lamp_reference=self.lamp_reference,
            signal=asdict(signal),detection_same_frame=fresh_detection,
            limitation='POSITIVE_OBSTACLES_AND_FRUSTUM_ONLY; UNMEASURED_VOLUME_NOT_CLEAR'))
