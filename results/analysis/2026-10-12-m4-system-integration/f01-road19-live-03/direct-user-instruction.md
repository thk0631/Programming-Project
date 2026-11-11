# New preparation request — 2026-11-10

Exact user instruction:
미안. 내가 놓친것같네. 다른 일을 하고있었거든. 다시 실행할 수 있도록 준비해줘.

The preceding Run m4sr-live3-12dcf6ae6f864246b0584a21c967a485 is consumed and preserved. Its UAC Apply request was canceled before an administrator child PID was obtained; no CARLA session began. This new direct request authorizes preparation of a fresh single-use entry for the same completed road19 source and scope. It does not authorize launching now or reusing old approval/claim receipts. The new entry requires fresh current-state gates, typed OBSERVE, and explicit operator UAC Apply/Restore. No automatic retry. Source changes: zero.

The following is the unchanged trial scope description, not a reused approval:

# Current user scope summary — not a verbatim transcript

Prepare one new user-operated F01 20km/h actual driving trial on Town02 road19/lane-1, s3 to s83 (80m), crossing at s47 (44m from start). This preparation must not launch CARLA, WSL, SR, DDS, UAC or any sensors. Release only when the user types OBSERVE in the new entry; Apply/Restore UAC remain explicit operator actions. No prior approval or consumed run is reusable.

CARLA coordinates: start (55.659309,306.532379), crossing (99.659307,306.547302), destination (135.659302,306.559509), walker (99.658121,310.047302) to (99.662018,298.547303). Addresses are derived from saved Town02.xodr; exact runtime selection binds map/route/config/source hashes. No automatic road0 fallback. Road environment and continuous visibility are not verified. Current signal stop-waypoint inventory must bind before actor spawn and must not intersect the selected lane/body interval; painted stop lines remain unmeasured. Ground truth is geometry/supervision/evaluation only, never CLEAR evidence.

Spawn and trajectory heading for this resume selection are aligned with increasing project lateral, i.e. CARLA approximately -89.980583 degrees toward decreasing world y. Legacy permanent-stop/return trial heading is unchanged. The earlier unpublished road19-live-01 preparation was superseded before any user command was issued; only this final-source preparation may be released.

Reuse the completed source structure from m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361 without restoring over the current worktree. Keep RGB/Radar/Depth, sensor parenting/callbacks, ROS2 DDS peer/core, one Controller, SR-only tick/apply, target20/caution25, new pedestrian risk -> deceleration -> one-second stop -> full body exit plus .5s continuous valid space -> restart -> destination one-second stop, tracking spectator and Q stop. Normal/Abort .2s and guard .05s unchanged. No static-survey program, extra camera, extra tick or new render path. Native RenderThread crash recurrence cannot be excluded.

First acceleration and post-restart motion require the existing fresh, same-frame valid RGB/Radar/Depth and visibility/braking-distance constraints. Unobserved or invalid space is never CLEAR. Existing collision/lane/speed observation recording policy and actual safety braking remain distinct. Control/transport faults latch braking and do not restart. Server death is not verified physical braking or World restoration. Maximum60 simulation seconds, server1, driving attempt1, automatic retries0.

Before OBSERVE perform current user-side read-only Windows process/port/worker/disk/WSL-inventory/firewall/WER/file/import/hash checks. After OBSERVE the existing official launcher validates source/helper ownership, bounded WSL holder/network addresses, peer/core imports without participants, admin path and UAC Apply before CARLA/SR/DDS. On any failed gate stop and preserve original error. Existing Apply/Restore use only scoped existing CARLA firewall rules (172.29.80.1 <-> 172.29.86.81, ports2000-2002) and CARLA-only WER, then independent restoration readback. No unrelated process or WSL distribution termination. Keep the console open through cleanup and Restore. Preserve actual originals, observation crashes, current uncommitted sources and Git index; no Git reset/clean/commit/push.

