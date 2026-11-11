"""Explicit road19 experiment: last valid static hypothesis, never current GT.

The four seconds is an observation criterion, NOT proof of zero object motion.
The original reachable-set policy remains a separate unchanged selection.
"""
from math import isfinite,isclose
from .pedestrian_resume import PathDeparture,LossEvidence4s

POLICY='pedestrian_last_valid_4s_v1'
SETTINGS=dict(policy=POLICY,absence_s=4.,clear_confirmation_s=.5,
    visible_departure='CURRENT_OUTSIDE_NONCLOSING_WITH_LOST_TRACK_4S',
    released_departure='RETAIN_CLEARED_TRACKS_WHILE_CURRENT_PATH_OBSERVED',
    outside_reserve_m=2.,assumption='LAST_VALID_STATIC_POSITION_EXPERIMENT_NOT_OBSERVED_CURRENT_POSITION',
    weak_candidates='EXCLUDE_UNLINKED_BELOW_0_5_KEEP_LINKED_PATH_RISK',
    map='Town02',road_id=19,lane_id=-1,default_enabled=False)


def validate_evidence(c,clock):
    e=c.loss_4s
    if (type(e) is not LossEvidence4s or e.policy not in (POLICY,'pedestrian_one_shot_yield_v1') or e.frame!=clock.frame or
        e.timestamp_s!=clock.timestamp_s or type(e.detector_fresh) is not bool or
        len(e.measurements)!=c.person_count or len(e.weak_regions)>512):raise ValueError('F01_4S_EVIDENCE_BINDING')
    for i,m in enumerate(e.measurements):
        if (m.index!=i or not isfinite(m.confidence) or not .5<=m.confidence<=1 or
            (m.depth_distance_m is not None and (not isfinite(m.depth_distance_m) or m.depth_distance_m<=0)) or
            (c.candidates[i].observed and m.depth_distance_m is None)):raise ValueError('F01_4S_MEASUREMENT')
    for w in e.weak_regions:
        if (not isfinite(w.confidence) or not 0<=w.confidence<.5 or type(w.raw_index) is not int or w.raw_index<0 or
            len(w.bbox_xyxy_px)!=4 or not all(isfinite(x) for x in w.bbox_xyxy_px) or
            w.status not in ('OUTSIDE_PATH_CONE','CURRENT_PATH_VOLUME_OBSERVED','UNOBSERVED_PATH_INTERSECTION','INVALID_BOX')):
            raise ValueError('F01_4S_WEAK_REGION')
        pair=(w.start_s_m,w.end_s_m)
        if w.status in ('CURRENT_PATH_VOLUME_OBSERVED','UNOBSERVED_PATH_INTERSECTION'):
            if any(v is None or not isfinite(v) for v in pair) or pair[0]>pair[1]:raise ValueError('F01_4S_WEAK_INTERVAL')
        elif any(v is not None for v in pair):raise ValueError('F01_4S_WEAK_UNKNOWN')


class LastValid4s(PathDeparture):
    def __init__(self):
        super().__init__()
        self.loss_since=None;self.absence_elapsed=0.;self.weak_unresolved_end=None
        self.last_observation=None;self.current_weak=[];self.assumed=[]
        self.filtered_weak=[];self.linked_weak=[];self.linked_pending={};self.lost_wait=[]
        self.released_tracks=set()

    def set_release(self, released):
        # Called only by the state owner after physical hold + clearance.
        # No new hypothesis inherits another candidate's release permission.
        if not released:self.released_tracks.clear()
        elif not self.released_tracks:
            self.released_tracks={t['id'] for t in self.tracks if not t['blocking']}

    def observe(self,c,now,progress,route_length,*,horizon_s=.35):
        from types import SimpleNamespace
        validate_evidence(c,SimpleNamespace(frame=c.depth.stamp.frame,timestamp_s=now))
        if c.loss_4s is None:raise ValueError('F01_4S_SELECTED_EVIDENCE_REQUIRED')
        e=c.loss_4s
        continuous=self.memory_clock is None or isclose(now-self.memory_clock,.05,abs_tol=1e-7)
        super().observe_memory(c,now,progress)
        self.memory_clear=False;self.assumed=[]
        # Historical entries are never deleted by elapsed time. Valid updates
        # use the existing spatial/bbox association; aliases remain explicit.
        for t in self.tracks:
            if t['present'] and not t['unknown']:
                for v,m in zip(c.candidates,e.measurements):
                    if v.bbox_xyxy_px==t['bbox'] and v.observed:
                        t['last_valid_confidence']=m.confidence;t['last_valid_depth_m']=m.depth_distance_m
            t['position_semantics']='LAST_VALID_MEASUREMENT'
        valid_stream=continuous and e.detector_fresh and c.calibrated
        if not valid_stream or e.measurements:
            self.loss_since=None;self.absence_elapsed=0.
        elif self.loss_since is None:self.loss_since=now
        if self.loss_since is not None:self.absence_elapsed=now-self.loss_since
        self.last_observation=dict(frame=e.frame,timestamp_s=now,confident_person_count=len(e.measurements),
            detector_fresh=e.detector_fresh,depth_valid=c.calibrated)
        self.current_weak=[];self.filtered_weak=[];self.linked_weak=[];current_unresolved_ids=set()
        # Tracks are created only by the existing >= .5 person producer.
        # A possible association retains every plausible hypothesis; it never
        # overwrites the last valid measurement or asserts physical identity.
        for w in e.weak_regions:
            matches=[t['id'] for t in self.tracks if self.overlaps(w.bbox_xyxy_px,t['bbox']) or
                (t['last'] is not None and self.overlaps(w.bbox_xyxy_px,t['last'].bbox_xyxy_px))]
            record=dict(raw_index=w.raw_index,confidence=w.confidence,bbox_xyxy_px=list(w.bbox_xyxy_px),
                        identity='UNKNOWN',possible_hypotheses=matches)
            if not matches:
                self.filtered_weak.append(dict(record,reason='BELOW_0_5_UNLINKED_NEW_PERSON_NOT_ADOPTED'))
                continue
            self.linked_weak.append(dict(record,reason='POSSIBLY_LINKED_TRUSTED_PERSON_RETAINED'))
            if w.status in ('UNOBSERVED_PATH_INTERSECTION','INVALID_BOX'):
                self.current_weak.append(w)
                current_unresolved_ids.update(matches)
                end=route_length+2.45 if w.end_s_m is None else w.end_s_m
                for track_id in matches:self.linked_pending[track_id]=max(self.linked_pending.get(track_id,end),end)
        # Only unresolved regions belonging to a previously adopted person
        # persist. No confidence filter disables the independent Depth cap.
        covered_end=progress+2.45+c.visible_distance_m
        # Owner supplies .35 + speed/2 (existing braking model). Passing the
        # old person's position never proves the new forward corridor clear.
        speed=max(0.,2.*(horizon_s-.35))
        required_prefix=max(6.,2.+.35*speed+.25*speed*speed)
        released_space_ok=not self.released_tracks or c.visible_distance_m>=required_prefix
        if valid_stream and not self.current_weak:
            self.linked_pending={k:end for k,end in self.linked_pending.items() if covered_end<end}
        blockers=[];lost_wait=[]
        for t in self.tracks:
            v=t['last']
            outside=v is not None and (v.lateral_min_m>=c.path_half_width_m+2. or v.lateral_max_m<=-c.path_half_width_m-2.)
            accepted=(outside and t['nonclosing'] and t['samples']>=2 and valid_stream and released_space_ok and
                      v.s_max_m+2.<=covered_end and not (t['present'] and t['unknown']))
            t['static_position_assumption_eligible']=bool(accepted)
            t['reachable_policy_blocking']=t['blocking']
            t['blocking']=not accepted
            # A subsequently reacquired, measured and safely departed same
            # hypothesis supersedes its older weak-only localization gap.
            # Never clear an independent track or a current unresolved region.
            if accepted and t['present'] and not t['unknown'] and t['id'] not in current_unresolved_ids:
                self.linked_pending.pop(t['id'],None)
            if not accepted:blockers.append(t['id'])
            else:self.assumed.append(t['id'])
            # A visible safe person cannot erase another recently lost person.
            # Its absence is measured from the last reliable classification,
            # including a classification whose Depth localization was invalid.
            if not t['present'] and t['id'] not in self.released_tracks and now-t['last_seen_s']<4.-1e-7:
                lost_wait.append(t['id'])
        self.weak_unresolved_end=max(self.linked_pending.values(),default=None)
        if not self.tracks:reason='NO_LAST_VALID_PERSON_POSITION'
        elif not valid_stream:reason='CURRENT_SENSOR_STREAM_INVALID'
        elif not released_space_ok:reason='CURRENT_PATH_BRAKING_SPACE_UNPROVEN'
        elif blockers:reason='LAST_VALID_POSITION_OR_PATH_SPACE_UNPROVEN'
        elif self.weak_unresolved_end is not None:reason='LINKED_PERSON_PATH_REGION_UNPROVEN'
        elif self.unresolved_overflow:reason='HYPOTHESIS_CAPACITY_UNRESOLVED'
        elif e.measurements and lost_wait:reason='WAITING_LOST_TRACK_4S_WITH_VISIBLE_PERSON'
        elif e.measurements:reason='CURRENT_PERSONS_OUTSIDE_NONCLOSING_PATH_CONFIRMED'
        elif self.released_tracks and all(t['id'] in self.released_tracks for t in self.tracks):
            reason='RELEASED_TRACKS_LAST_SAFE_CURRENT_PATH_CONFIRMED'
        elif self.absence_elapsed<4.-1e-7:reason='WAITING_4S_SIMULATION_ABSENCE'
        else:reason='LAST_VALID_STATIC_4S_CURRENT_PATH_CONFIRMED'
        ready=reason in ('LAST_VALID_STATIC_4S_CURRENT_PATH_CONFIRMED',
                         'RELEASED_TRACKS_LAST_SAFE_CURRENT_PATH_CONFIRMED',
                         'CURRENT_PERSONS_OUTSIDE_NONCLOSING_PATH_CONFIRMED')
        self.lost_wait=lost_wait
        self.reason=reason;self.missing_blockers=blockers if not ready else []
        # Existing state owner must revoke a prior release for any new veto,
        # even if there is no high-confidence person on this frame.
        self.unresolved=() if ready else ((None,) if not blockers else ())
        self.memory_clear=ready
        return ready

    def diagnostics(self):
        from dataclasses import asdict
        d=super().diagnostics()
        d.update(policy=POLICY,assumption=SETTINGS['assumption'],loss_start_sim_s=self.loss_since,
            absence_elapsed_sim_s=self.absence_elapsed,required_absence_sim_s=4.,
            last_observation=self.last_observation,static_assumption_hypotheses=self.assumed,
            weak_unresolved_end_s_m=self.weak_unresolved_end,current_weak_blockers=[dict(asdict(w),bbox_xyxy_px=list(w.bbox_xyxy_px)) for w in self.current_weak],
            # Raw boxes already travel in clearance.loss_4s and are saved by
            # the producer. Do not duplicate them and per-row constant strings
            # in the bounded DDS reply. Every excluded confidence is retained.
            filtered_new_person_count=len(self.filtered_weak),
            filtered_new_person_reason='BELOW_0_5_UNLINKED_NEW_PERSON_NOT_ADOPTED',
            filtered_new_person_candidates=[{k:r[k] for k in ('raw_index','confidence')} for r in self.filtered_weak],
            candidate_identity='UNKNOWN_NOT_CLASSIFICATION_TRUTH',
            linked_low_confidence_candidates=[{k:r[k] for k in ('raw_index','confidence','possible_hypotheses')} for r in self.linked_weak],
            linked_pending_regions={str(k):v for k,v in self.linked_pending.items()},
            lost_track_absence_wait=self.lost_wait,
            released_track_ids=sorted(self.released_tracks),
            scope='EXPERIMENTAL_STATIC_LAST_VALID_POSITION_PLUS_CURRENT_PATH_SENSOR_EVIDENCE')
        return d
