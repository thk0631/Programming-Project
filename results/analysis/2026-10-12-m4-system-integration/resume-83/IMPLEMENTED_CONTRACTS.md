# R83 최소 연결

- 새 profile/scope → scenario_live3_authority → Windows entry / 기존 bootstrap → ActualLive3Runtime; 기존scope불변.
- scenario_approach(config) → sensor EgoState 기반 접근 room → ApproachConstraint → 기존 M3FOLLOW/Behavior/BaselineController 1회 → v4 codec reply. NPC GT는 input 아님.
- 실제 센서 ConflictPacket/continuity는 기존 producer 재사용. freshRISK → remote stop target → proposal → independent scenario_approach_scene safety → phase permit → 기존 actor.apply_control → 다음 SR frame readback.
- 0.6m/s 목표는 승인 5km/h 아래 선택. UNKNOWN은 명시적 상류 접근조건에서만 제한허용하고 CLEAR로 변환하지 않음. 멈춘 후 자동재개 금지.
- stop-line actual readback은 Actor 생성 전에 반드시 PASS. 이번 실제는 여기서 실패했으므로 이후 제어는 NOT_RUN.
- ApproachTermination은 기존 NPC 전체이탈과 Ego 이동/직접RISK정지/hold 모두 요구. finalizer에서 원격 위험 제약과 cleanup을 합산.
- 공식 SR/XOSC 원본, Controller 알고리즘, 인지 모델·confidence·Radar association, phase기한 불변. 운영변경 상세는 implementation-preactual.diff.
- 사후는 실패 기록만 보강(implementation-postactual.diff). 실행판을 사후판으로 대체하지 않음.
