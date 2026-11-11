"""Opt-in single-crossing CARLA experiment; not a general pedestrian policy.

END is sent only after SR applies the proposal and verifies next-frame readback.
The core latches completion after publishing its matching END ACK. A new session
always creates a fresh owner. Person re-entry after this latch is intentionally
not protected by pedestrian yield; independent Depth/contract brakes remain.
"""
from dataclasses import asdict
from .pedestrian_resume import PedestrianObservedResume, PROFILE

POLICY = 'pedestrian_one_shot_yield_v1'
SETTINGS = dict(policy=POLICY, base_policy='pedestrian_last_valid_4s_v1',
    completion='FIRST_SAFE_RESUME_APPLIED_NEXT_FRAME_READBACK_END_ACK',
    after_completion='DISABLE_PERSON_YIELD_KEEP_DEPTH_AND_CONTRACT_PROTECTION',
    scope='CARLA_SINGLE_CROSSING_NO_RETURN_EXPERIMENT',
    map='Town02', road_id=19, lane_id=-1, default_enabled=False)


class OneShotYield(PedestrianObservedResume):
    def __init__(self, prepared, binding):
        if (prepared.binding.profile != PROFILE or prepared.config.get('resume_policy') != POLICY
                or any(prepared.config.get(k) != v for k,v in
                       dict(map='Town02',road_id=19,lane_id=-1).items())):
            raise ValueError('F01_ONE_SHOT_SCOPE')
        super().__init__(prepared,binding)
        self.pedestrian_yield_completed=False
        self.completion=None

    def confirm_resume_end(self, record, request, reply):
        if self.pedestrian_yield_completed:return
        if (record.binding != asdict(request.binding) or record.request_id != request.request_id
                or record.frame != request.clock.frame or record.stage != 'ACK_END'
                or record.sender != 'core' or request.binding.run_id != self.binding.run_id
                or request.binding.session_id != self.binding.session_id):
            raise ValueError('F01_ONE_SHOT_END_BINDING')
        d=self.detail
        if (d and d['state']=='RESUME' and d['released'] and not d['held'] and not d['fault']
                and self.risk_seen and self.last==request.clock and self.stopped_since is not None
                and request.clock.timestamp_s-self.stopped_since>=1.-1e-7
                and self.clear_since is not None and request.clock.timestamp_s-self.clear_since>=.5-1e-7
                and reply.valid and reply.detail['target']['speed_mps']>0 and reply.command.brake<1.):
            self.pedestrian_yield_completed=True
            self.completion=dict(request_id=request.request_id,request_frame=record.frame,
                readback_frame=record.frame+1,epoch=record.epoch,
                evidence='SR_APPLY_NEXT_FRAME_READBACK_THEN_MATCHING_END_ACK',
                run_id=self.binding.run_id,session_id=self.binding.session_id,ego_id=self.binding.ego_id)

    def constrain(self,*args,**kwargs):
        result=super().constrain(*args,**kwargs)
        self.detail['path_departure']['one_shot']=dict(policy=POLICY,
            pedestrian_yield_completed=self.pedestrian_yield_completed,completion=self.completion,
            limitation='PERSON_REENTRY_YIELD_DISABLED_AFTER_FIRST_CONFIRMED_RESUME')
        return result
