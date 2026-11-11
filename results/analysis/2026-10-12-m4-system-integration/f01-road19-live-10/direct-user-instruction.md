# New F01 live-09 follow-up preparation request

User requested the explicit pedestrian_one_shot_yield_v1 single-crossing CARLA experiment.
Preserve live-09 originals, current sources, tests, archives and Git index. No reset/clean/stash/revert/commit/push.
Town02 road19/lane-1,80m,Ego1/walker1,target20km/h,caution25km/h.
Before completion keep first pedestrian risk deceleration, physical stop>=1s, observed safe exit or existing4s absence branch, safe confirmation>=0.5s.
Latch pedestrian_yield_completed only after first safe RESUME application and next-frame readback, bound by existing END ACK contract.
After the latch disable ALL pedestrian-yield stop causes including re-entry, new people, confidence, tracking loss and inward trend. This is a no-return single-crossing scenario assumption, NOT general autonomous-driving safety.
Retain independent Depth obstacle/stopping-prefix control, freshness/frame/session, DDS/ACK/readback, Abort/guard, final/destination1s stop. Keep F01 diagnostic-only normal-cycle mode and bounded I/O protections.
Reprocess actual live09 and verify official synthetic80m, negative contracts and other selected policy behavior before READY.
Prepare a NEW single-use Run only; no CARLA/WSL/UAC execution by Codex. User must type OBSERVE and personally approve UAC Apply and Restore. Current read-only environment gates run before OBSERVE. Maximum60 simulation seconds, no retry. Preserve original evidence on failure and independently verify restoration.
