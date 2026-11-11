# New preparation after a mistyped OBSERVE — 2026-11-10

Exact new user instruction:

> 미안. OOBSERVE로 입력했어. 다시 준비해줄래?

This authorizes preparing a fresh user-operated single-use entry for the completed F01 road19 path-risk source, not launching CARLA now. The previous entry m4sr-live3-0bbb32806c3544c499a38521fc2d43ed recorded READ_ONLY_GATES_PASS but has no operator-confirmation, published approval, claim, launcher execution receipt or actual run directory. The typed OOBSERVE is user-reported; no transcript of that input was saved. Preserve the old snapshot and draft, do not reuse them, and require a fresh read-only snapshot and correctly typed OBSERVE in this new entry.

Scope: Town02 road19/lane-1 s3 to s83,80m, crossing at44m; target20/caution25 km/h; existing RGB/Radar/Depth mounts and callbacks, independent ROS2 DDS core, one Controller, SR-only tick/apply, .2s normal/Abort and .05s guard. Per-candidate RGB/Depth path-risk envelopes, one-second stop, .5s continuous safe-space confirmation, unknown/lost candidates HOLD, reentry braking, automatic restart through destination one-second stop. No GT obstacle position or scenario person count in online clearance. Preserve all354 completed operating files byte-for-byte.

One new run, one actual trial, one server start, no automatic retry. Maximum60 simulation seconds. Do not stop merely because restart succeeds; observe destination arrival and one-second stop. Q/Ctrl+C requests owned braking and cleanup. Keep the console open through Restore. No static environment observation program, extra camera, extra tick, road0 fallback or altered rendering path.

Before OBSERVE, the user entry must perform fresh read-only Windows process/port/disk/WSL inventory/firewall/WER/file/import/hash checks. Failure stops entry. After OBSERVE, the existing official launcher verifies source/helper/ownership/WSL imports/network and scenario/sensor bindings before CARLA/SR/DDS. UAC Apply and Restore each require the operator's direct confirmation. Only existing scoped CARLA firewall rules and CARLA-only WER may be temporarily changed, backed up and independently restored. Server death must remain distinct from verified braking or restoration. No crash-free guarantee.

Previous approvals, consumption receipts and Windows snapshots are not authorization for this entry. Approval remains unpublished until the user types OBSERVE here. This Codex task performs file preparation and offline entry verification only; no CARLA/WSL/UAC/SR/DDS execution. Preserve old success/failure/crash evidence, latest uncommitted work and Git index; no reset/clean/add/commit/push.
