# New F01 road19 path-risk preparation request — 2026-11-10

Current direct user request, quoted in part:

> 현재 `MULTIPLE_PERSON_BOXES_AMBIGUOUS`로 정지 상태가 유지되는 문제를 수정한다.
> 모든 관련 후보가 충분한 여유를 두고 주행 경로 밖에 있다는 사실이 센서로 입증되면 재출발을 허가할 수 있다.
> 이번 Codex 작업 중에는 CARLA를 자동 실행하지 않는다. 기존 시험 승인과 소진된 명령은 재사용하지 않는다.
> 준비 완료 후 별도의 사용자 실행 승인과 OBSERVE/UAC 확인을 거쳐 실제 주행시험 1회만 수행한다.

The following is a scope summary of this NEW request, not a reused approval or a verbatim transcript.

Use the latest uncommitted operating source from actual Run m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e. Replace the single-person restart veto with sensor-only per-candidate RGB/Depth path envelopes and uncertainty, full own-body width plus the existing reserve, continuous outward/nonapproaching evidence, all relevant candidates outside, one-second stop and .5-second continuous safety confirmation. Unknown, missing, clipped, stale, invalid or ambiguous position is not CLEAR. Reentry stops the vehicle again. No obstacle GT position or scenario person count in online clearance. Preserve raw successful/failed runs and Git index.

Keep Town02 road19/lane-1 s3 to s83 (80m), crossing at s47, target20 km/h/caution25 km/h, existing RGB/Radar/Depth mounts and callback/factory, DDS remote independent core, one Controller, SR-only tick and vehicle apply, normal/Abort .2s and guard .05s, Depth visibility/braking bound before acceleration and after restart, destination one-second stop, tracking spectator, Q/Ctrl+C cleanup, scoped Windows restoration. No road0 fallback, temporary camera, separate World tick, static survey or new rendering path.

After focused offline verification, prepare one fresh single-use run bound to the final source manifest and six generated official helpers. No actual resources or approval publication during preparation. The user must execute the new PowerShell entry, pass fresh read-only Windows process/port/disk/WSL-inventory/firewall/WER/file/import/hash checks BEFORE OBSERVE, then type OBSERVE to publish the new approval. Existing official preparation checks WSL imports/network and all source/helper/session/scenario/sensor bindings before CARLA/SR/DDS. UAC Apply and Restore require separate direct user confirmation. One trial, one server start, no automatic retry; a consumed entry is never reused.

Observe at most 60 simulation seconds. Do not stop simply because restart succeeded: observe destination arrival and one-second stop. Existing diagnostic violation recording is distinct from real safety braking. Control/communication faults latch braking and never reacquire acceleration. Server death means braking/world restoration may be unverified; preserve original crash/error evidence separately from restoration verification. Reusing the previously successful sensor path cannot guarantee absence of another RenderThread crash.

Apply/Restore scopes remain existing CARLA-only firewall rules (172.29.80.1 <-> 172.29.86.81, ports2000-2002, EdgeTraversal Block) and CARLA-only WER small dumps (DumpType1/DumpCount2), backed up and independently verified after restoration. No unrelated process or distribution termination. Keep the user console open through Restore. No Git reset/clean/add/commit/push.

Continuous real visibility, current Windows state, real DDS timing and the modified controller trajectory remain actual-test observations, not offline PASS claims. Approval is not inferred from this file: the generated authorization draft remains unpublished until this new entry receives OBSERVE.
