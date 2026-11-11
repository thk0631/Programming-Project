# R83 continuation — direct user instruction in current conversation

The user directly approves R83 continuation implementation, focused validation and one conditional new actual trial. Prior R83 Run/approval are consumed and must not be reused.

Town02 junction188/ClearNoon, Ego max5km/h (chosen target2.16km/h), NPC max10km/h; preserve R75/R78/R82 successful paths. Establish road8/lane-1, traffic light466 stop-waypoint and no-go geometry, full bumper/braking margin, enforce actual current readback before Actors. No safety gate removal, fake coordinates or red-signal violation. Ego approach -> actual sensor RISK -> remote target reduction/brake -> normal apply/next-frame readback; no restart or junction entry.

WSL/CARLA/ScenarioRunner each max1, ROS2 peer/core/inferenceworker each1, official UAC Apply/Restore each max1 with the existing two CARLA TCP/UDP rules (Windows172.29.80.1, WSL172.29.86.81, ports2000–2002, EdgeTraversal Block) and app-specific WER Type1/Count2, followed by restoration/readback. Normal600requests, NPC40simulation seconds, runtime600s/cleanup20s as preserved R83 scope; cycle/Abort0.2s guard0.05s unchanged. Actual retry0. Observation reconfirmation explicitly waived; observation_ready=false/NOT_CONFIRMED, never reused previous confirmation.

If physical safety fails, no vehicle start. Preserve originals/source/config/helpers/raw logs/diffs/cleanup and HANDOFF in one integrity-verified ZIP even on failure. No Git commit/push, Notion, installs, system-wide changes or R84.

Source: direct user message “R83 후속 작업 — 교차로 접근 경계 수정 및 실제 양보 정지 검증”, this conversation, 2026-11-03. This record describes the new direct approval; actual execution is permitted only after the production gates and official OS permissions succeed.
