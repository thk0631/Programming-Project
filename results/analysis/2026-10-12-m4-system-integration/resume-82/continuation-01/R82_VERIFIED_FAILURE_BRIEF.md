# R82 원본 기반 실패 분석 요약 — R82 후속 재검증 참고

- 제공 ZIP SHA-256: `016d6ea82767c2d0065c5b20dc049ee00bee23dff4b7537fb990c6ebd74face4` (9,373,585 bytes, 1,818 files; ZIP CRC pass)
- Run: `m4sr-live3-914627acdbaf4fa69bcbd0190ef37497`, R82 실제 시험 1회·retry0.
- Town02 junction188; NPC road4/-1→connection199/-1→road5/-1; Ego road8/-1. 실제 교차로 Map API·XODR와 초기 full-bbox 합법배치 PASS.
- 최초 예외: frame115043, `LifecycleJournal.record()` receives duplicate `state` (`OBSERVED` positional + `proof['state']='Green'`). 예외가 NPC release before signal update occurred. NPC 이동0m, SR Action INVALID/NOT_STARTED, 정상 request/step/consume/apply/readback/ACK 각0.
- 실제 센서 GNSS/IMU/RGB/Radar 각3 callback, RGB 추론 최초1.5433s; ROS2 peer/core READY. 안전중단 다음 frame readback13.986218ms PASS, 정상 주기 0.2s NOT_RUN.
- **실행 후** `scenario_runtime.py` 622행에서 `**proof`→`signal=proof`로 수정. `tests/test_scenario_intersection.py`의 production callback+real LifecycleJournal 국소 회귀: 수정 전 TypeError 재현 FAIL, 수정 후 1 PASS. actual-after-repair NOT_RUN.
- 실제 소스와 수정 후 소스를 혼동 금지. 복구 기록: World/Actor/Windows/WSL PASS, runtime exit1 실패 근거 유지.
- 기하학적 참고: 정적 사전 geometry는 NPC가 초기에는 RGB 및 30도 Radar 중심 FOV 밖이며, 교차로 근처 진입 시 가시성 가능. 이것만으로 실제 인지 PASS를 주장할 수 없다.
- 분석 원본은 Codex 로컬 `results/analysis/2026-10-12-m4-system-integration/resume-82/`에 존재. 먼저 현재 로컬 소스와 patch가 반영됐는지 비교한다.
