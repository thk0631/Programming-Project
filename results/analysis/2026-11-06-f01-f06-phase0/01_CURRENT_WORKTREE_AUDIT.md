# F01–F06 현행판 Phase 0 감사 — 2026-11-06

판정: **PHASE0_BLOCKED_WITH_GAPS**. 실제 작업트리·판본 출처·필수 저장 입력 조사는 완료했고, 추가 호출 순서 확인에서 공통 tick 반환 경계의 결함을 확인했다. 이는 여섯 기능 완료나 실제시험 준비 완료 판정이 아니다. 움직이는 Ego 시험은 공통 tick/Abort 검증 때문에 계속 차단한다.

## 조사 범위와 현재판

- 실제 저장소: `C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex`. 프로젝트 AGENTS·pyproject·Git 루트 일치.
- HEAD `e905c75dc44f44325c549273e84308286c946217`, branch `main`. HEAD는 R80 체크포인트이며 이후 미커밋 소스가 이번 현재판이다.
- 시작 상태: staged 0, unstaged 40, untracked 45개. 관련 ignored 326개(기존 pycache 포함); 전체 이름은 [before.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/before.json>)의 git 필드. index.lock 없음. index SHA `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9`.
- Git 조회에 `GIT_OPTIONAL_LOCKS=0` 사용. add/commit/checkout/reset/push/fetch 없음.
- 인계 SOURCE 535개 대조: **UNCHANGED 535 / POST_HANDOFF_EDIT 0 / MISSING 0 / NOT_IN_HANDOFF 0**. 전체 경로·바이트·양쪽 SHA: [worktree-comparison.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/worktree-comparison.json>).
- 선택 부록 R85 108파일은 역사적 근거 선택 묶음이다. 현재 소스 108개 손실로 세지 않았다.
- 현재판을 ZIP으로 덮어쓰거나 HEAD로 되돌리지 않았다. 이전 인계 ZIP/metadata도 변경하지 않았다.

## 과거 실제판과 현재판

아래 수는 **현재 535개 집합을 각 역사 manifest에 대조**한 결과다. NOT_IN_MANIFEST는 당시 목록의 범위 밖이라는 뜻이며, 모두 새 코드/소실이라는 뜻이 아니다. 인계 시 계산한 비교를 현재 535개 불변·역사 manifest 해시 불변으로 확인해 재사용했다. 파일별 구/신 해시와 변경목록은 [historical-version-differences.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/historical-version-differences.json>), 전체 비교는 [results/handoff/2026-11-06-project/VERSION_COMPARISON.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/handoff/2026-11-06-project/VERSION_COMPARISON.json>).

|역사 기준|동일|상이|당시 목록 밖|역사 manifest SHA-256|
|---|---:|---:|---:|---|
|M3_ENDPOINT_20261010|278|7|250|`c9db550fb00a1275919a6624516113d66b2f8dd1420c4c13a09262ee28d06b6f`|
|M3_SIGNAL_20260929|180|14|341|`cb9ce257eb7b8b8e24fd12f1a2fe2e5b30129f236aea63e57bd50adb369e11d8`|
|M3_COMBINED_20260930|192|11|332|`48d0e745206eebe70af90dc30712a47ba667f2dca6566e19284005312eea49b9`|
|R75_REMOTE_FOLLOW|270|20|245|`596ccc165d3d424f5bb41217cc4e69f145c6ba026f75369495d51eb6ae98af13`|
|R78_RISK_STOP|272|20|243|`628d4420ede2ba0d73f72f62a3241c15fd3fde5dee816ae23c47253e4feaf8cb`|
|R85_C02_FAILED_ACTUAL|311|8|216|`468dca1147988f42a84124c40f7f15b7491427560f1b043c5fef1fb684445254`|
|R85_C06_OFFLINE_ONLY|320|0|215|`6dabe2ccdf8276092744c8dc189d08f9ca15d482734c8960d9357cd9f5930ba5`|

M3 endpoint 대비 7개 차이는 runner, Launcher, m1/m2 adapter, Controller, evaluation, m3_follow이다. R75/R78 대비 각 20개 차이는 shared runtime/session/bridge/actuation/phase/authority/codec 등이다. 역사 성공을 현재 통합판 actual PASS로 옮기지 않는다. R85 c06은 오프라인 후보이며 현재 일치 자체가 actual 근거가 아니다.

## 기존 9모듈의 안전한 집중 검사

**단일 실행 114/114 PASS, FAIL 0 / ERROR 0 / SKIP 0, 고유 114 / 중복 0.** unittest 본체 61.562초(총 계측; runner의 순수 test 시간은 원문 로그 참조). Python `3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]`. 실행 경로 `C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`, cwd 위 실제 저장소.

[test-invocation.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/test-invocation.json>)에 정확한 명령·exit0, [test-output.txt](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/test-output.txt>)에 원본 unittest 결과, [test-summary.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/test-summary.json>)에 테스트 ID·시간·읽은 입력/소스 해시를 기록했다. 테스트 소스는 수정하지 않았다. 새 runner는 이 분석 폴더 전용이며 운영 진입점이 아니다.

|기존 모듈|고유 검사|결과|
|---|---:|---|
|`test_m3_conflict_observations`|19|PASS|
|`test_scenario_conflict_stop`|15|PASS|
|`test_m3_urban_endpoint`|22|PASS|
|`test_m3_urban_lateral`|7|PASS|
|`test_m3_signal_control`|8|PASS|
|`test_m3_follow`|9|PASS|
|`test_m3_pi_metrics`|14|PASS|
|`test_scenario_remote_follow`|9|PASS|
|`test_scenario_deadline_admission`|11|PASS|

안전 확인: conflict/endpoint/remote-follow는 주입된 World/adapter/ROS API 대역, deadline은 로컬 Event/Thread와 메모리 Bus를 쓴다. `test_scenario_live3_execution` 등은 필요한 helper만 import했고, 그 모듈의 별도 PowerShell 검사까지 discovery하지 않았다. 프로젝트 바깥 쓰기·실제 subprocess·socket connect/bind·CARLA/rclpy/model import를 감사 runner에서 차단했으며 **시도 0**. 외부 연결 PASS가 아니라 시도가 없었다는 의미다. 임시 파일은 이 분석 폴더의 temporary-tests만 사용했다. 테스트 stdout의 SHADOW_START 등은 합성 adapter 출력이다.

`test_m3_urban_lateral` 7개는 측방 인지/추적 관련이며 실제 좌우회전 추종 검사로 세지 않는다. deadline 모듈의 163개 저장 요청 대역 검사는 command/target 및 direct 재계산 Controller 상태를 비교했다. 이는 163회의 actual DDS나 과거 raw에 없는 Controller 상태의 실측을 뜻하지 않는다. 상세 [test_scenario_deadline_admission-evidence.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/test_scenario_deadline_admission-evidence.json>).

## 이전 외부 스냅샷에서 빠졌던 입력

|실제 로컬 원본|상태|SHA-256|
|---|---|---|
|[results/m3/m3urban-20261002-ego-only-02/result.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/m3/m3urban-20261002-ego-only-02/result.json>)|PRESENT|`fbbd32bb495014150e1ecfb2463f1551efd0a9df90c04c43713ce4c5a5f572c9`|
|[results/m4/m4sr-20261014-town02-clearnoon-follow-28/sensors/front-observations.jsonl](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/m4/m4sr-20261014-town02-clearnoon-follow-28/sensors/front-observations.jsonl>)|PRESENT|`345325d5439f5485a5b0e40050df1d00f554fd17281982760a6d09ff3b0b5986`|
|[results/m4/m4sr-20261014-town02-clearnoon-follow-28/sensors/commands.jsonl](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/m4/m4sr-20261014-town02-clearnoon-follow-28/sensors/commands.jsonl>)|PRESENT|`37b258884b8def12b2958d7ef7459940d44f15ddf30d26365ed3d295214a096a`|
|[results/m4/m4sr-20261014-town02-clearnoon-follow-28/sensors/sensor-ownership.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/m4/m4sr-20261014-town02-clearnoon-follow-28/sensors/sensor-ownership.json>)|PRESENT|`82bc9d83070759e4948031913f8821b050b20874de2a178c248abcee479c8550`|

외부 스냅샷의 112 PASS+2 INPUT_MISSING ERROR를 현재 코드 실패로 보지 않았다. 이번에는 원래 위치의 파일이 있어 114 PASS다. 입력 합성/이동/복사로 테스트를 속이지 않았다. 새 RF-DETR 추론은 없다.

## 확인한 명칭 차이·공백

- 지시문의 `src/autonomy/m3_point_lane.py`는 현재 없음. 실제 경로 관련 선행차 선택은 `m3_sensor_lead.py:select_lead`, `m3_gap.py:estimate_gap`, `m3_urban_points.py`에 분산되어 있다. 문서 경로 차이를 기능 미구현으로 오판하지 않는다.
- 조사에서 추정한 `docs/M3_SIGNAL_CONTROL_ACTUAL_2026-09-29.md`는 없음. 실제 근거명은 `M3_SIGNAL_CONTROL_2026-09-29.md`와 `M3_SIGNAL_CONTROL_ASSESSMENT_2026-09-29.json`이다. [evidence-anchors.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/evidence-anchors.json>)의 MISSING 후보를 숨기지 않고 [evidence-anchors-additional.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/evidence-anchors-additional.json>)에 확인된 실제 파일을 구분했다.
- 현재판 actual 없음, 보행자/우회전/최신 원격20km/h 복합 완성 없음, 반복검증 없음은 기술적 미검증 범위다. 소스/필수 입력이 없어서 이번 정적 감사가 막힌 것은 아니다.


## 추가 P0 발견 — guard가 아직 표시하지 않은 만료 후 World 조회

이 공백 때문에 최종 판정은 **PHASE0_BLOCKED_WITH_GAPS**다. 자료 조사는 완료했으나, 현재 공통 안전 경계의 후속 수정이 우선이다. 운영 코드는 이번에 수정하지 않았다.

`scenario_phase.py:PhaseContract.tick_returned` L747은 NORMAL 반환 시 `guard.fault.is_set()`을 먼저 본다. fault가 이미 설정되어 Abort까지 만료했다면 추가 World 조회를 막는다. 그러나 CYCLE deadline은 지났어도 독립 guard가 아직 검사하지 않은 짧은 구간에는 `_world_clock()` L765를 먼저 호출하고, 그 뒤 L778에서야 `_check()`한다. `_world_clock` L564 → `ScenarioActuation._binding` L138 → `world.get_settings()`와 snapshot 등 RPC 가능 경계다.

기존 `test_r85_c03_boundaries.TickTests.test_late_normal_native_return_does_not_issue_expired_settings_rpc`는 native 대역 안에서 **먼저 `abort()`를 호출**한다. 따라서 fault가 아직 설정되지 않은 반환 순서는 그 검사의 보호 범위 밖이다. 독립 guard의 .05초 검사 주기는 이 경쟁을 논리적으로 없애지 않는다.

현재의 실제 `PhaseContract.tick_returned`와 `PhaseGuard`를 사용하고 World 조회만 대역으로 바꿔 네 경계를 한 번 확인했다. native tick/RPC/guard thread/ROS2 참여자 생성은 모두 0이다.

|local 시각 / 기한 .2|사전 fault|World 조회 대역 진입|그 뒤 결과|기대 안전 경계|
|---|---|---:|---|---|
|.199|없음|1|READBACK|PASS|
|.200|없음|1|READBACK, strict `>` 유지|PASS|
|.201|없음|**1**|그 뒤 CYCLE_DEADLINE·ABORT_RETURNED|**FAIL: 기한 확인보다 조회가 앞섬**|
|.401, Abort anchor .2|있음|0|BRAKE_CONFIRMATION_TIMEOUT/NOT_VERIFIED|PASS(차단 동작), 제동 성공 의미 아님|

기존 114개 PASS와 별도인 **호출 순서 확인 4사례: 기대 충족 3 / 안전 공백 1**이다. 118개 전체 PASS로 합치지 않는다. 분석 스크립트 exit0은 증거 기록 완료일 뿐 안전 계약 통과가 아니다. 원본 `tick-return-order-probe.json`과 `probe_tick_return_order.py`를 함께 보존한다.

**CONFIRMED**: 현재 코드에서 이미 지난 기한을 동기적으로 검사하기 전에 World 조회 가능 경계에 진입한다. **UNKNOWN**: 이것이 R85 c02의 1.231811초 지연을 발생시킨 원인인지는 확인되지 않았다. 대역은 실제 RPC 지연·제동·명령 적용을 재현하지 않았고, 만료한 정상 명령이 추가 적용됐다는 근거도 아니다. 실제 기한 내 Abort 제동 성공은 여전히 NOT_VERIFIED다.


원본: [tick-return-order-probe.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/tick-return-order-probe.json>) / [probe_tick_return_order.py](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/probe_tick_return_order.py>)

## 보존 및 종료

운영 소스·설정·테스트 수정 0. 기존 Git 변경 보존. 과거 V1, raw/판정, SOURCE/EVIDENCE ZIP과 handoff metadata 불변. 본 분석 출력과 최신 상태 문서의 누적 안내만 생성한다. 전후 확인은 [preservation.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/preservation.json>).

**ACTUAL_NOT_RUN / ROS2_DDS_NOT_RUN / CARLA_NOT_RUN / GIT_NOT_CHANGED**. GIT_NOT_CHANGED는 Git 이력·index·branch에 변경 명령을 수행하지 않았다는 뜻이며, 허용된 새 보고서/누적 문서는 별도로 명시한다. 이 상태는 실제시험 승인서가 아니다.
