# M4 재개37 Phase 1 — B 스케줄 복원 / 계산 진입 경쟁 결함 / NOT_READY

**재개28의 원본 간격162개는 손실 없이 복원했다. 그러나 deadline 만료 후 Controller 계산 0회 조건은 충족하지 못했다. B 실제 실행은 NOT_READY다.** 실제 WSL/ROS2/DDS/CARLA/UAC/추론은 모두0회다. 과거 A163 actual PASS는 보존하며 이번 오프라인 실패로 소급 변경하지 않는다.

## 판정

| 항목 | 결과 |
|---|---|
| ORIGINAL_TIMING_RECONSTRUCTION | PASS — 원본163행/162간격/9초과, source SHA·행 위치 보존 |
| B_REPLAY_OFFLINE | PASS — 명시적 전송·시계 대역의 스케줄/정상 prefix/중단/측정 준비. 실제 B 감독 실행 연결은 차단 |
| STREAM_TIMEOUT_INGRESS_GUARD | **FAIL** — 최초 receive/poll 검사 이후 decode 중 기한 만료 시 step1회 가능 |
| WATCHDOG_RACE_TEST | **FAIL 2건** — 감시가 이미 latch한 경우와 감시 callback 전 모두 재현 |
| EXISTING_A_REGRESSION | PASS — 기존 관련43검사, 저장163개 command/target/full state, v1 329바이트 동일 |
| PHASE2_EXECUTION_READY | **NOT_READY** — `B_NOT_READY_INGRESS_DEADLINE_RACE` |
| ACTUAL_B_DDS / ACTUAL_CARLA_INTEGRATION | NOT_RUN / NOT_RUN |

최종 고유 검사 **63 PASS / 2 FAIL**(Python 정상12+기존43, PowerShell8; 별도 필수 안전조건2 FAIL). `tests-03.json/txt`의 exit1을 보존하며 expectedFailure/skip으로 숨기지 않는다. 원본재현 검사329/163은 이 테스트 수와 별도다. B 실행 승인 파일·실제 Run/Session·영수증은 생성하지 않았다. 테스트의 OFFLINE/TEST ONLY 식별자는 실제 승인이 아니다.

## 원본 시간과 근거

`src/autonomy/m3_follow.py:SensorFollowControl.step`이 `lead_input_error` 호출 직전에 `monotonic()`으로 기록한 `detail.observation_validation_started_monotonic_s`다. 단위는 초이며 동일 원본 프로세스 내 차분만 취한다. **센서 생성 간격, simulation dt, DDS RTT가 아니다.**

- 정상명령 frame112727~112889, CRUISE40→FOLLOW123, simulation timestamp 원문 유지.
- 간격162개 합계 **21.33561221299999초**, 최댓값 **0.23459675100002642초**, .2초 초과9개. 평균값/보간/누락 대체0.
- 첫 초과: gap ordinal56(0-based index55), source index55→56, frame112782→112783, **.20250145500000372초**. 명령 JSONL85→86행, 선행차근거56→58행. 최초 기준 상대시각7.074334212→7.276835667초.
- 원본을 직접 다시 읽은 뒤 재개29 `core_validation_gaps`162개와 정확히 일치함을 대조했다. 과거 집계만 재사용하지 않았다.
- `original-timing-schedule.json`:163개 frame/time/ego4-origin/lead/RGB 근거와162개 대응표, 각 commands/front 행 번호·행 SHA256. `timing-reconstruction.json`: 전체파일 및 스케줄 SHA256. 행 해시는 개행을 제외한 원문 UTF-8이며 파일 SHA는 전체바이트다.

| gap 순번 | frame 전→후 | 초 |
|---:|---|---:|
|56|112782→112783|0.202501455|
|84|112810→112811|0.213832229|
|100|112826→112827|0.202941271|
|114|112840→112841|0.206432156|
|122|112848→112849|0.234596751|
|134|112860→112861|0.215871641|
|154|112880→112881|0.215183297|
|156|112882→112883|0.201006859|
|158|112884→112885|0.208383920|

원본 전체합21.336초는 사례40초 안이지만 기존 Core 활성20초보다 길다. 첫 실제 timeout에 종료해야 하는 시험이며 전체163완주를 성공으로 요구하지 않는다. timeout 없이20초에 도달하면 기존 `CORE_CASE_DEADLINE`을 별도 예산 중단으로 남겨야 하고 stream 검증 PASS로 바꾸면 안 된다. 기존20/33/40초 예산은 변경하지 않았다.

## guard의 실제 기준과 호출 경로

```text
독립 thread: SteadyGuard.start → 0.05초 주기 check → _check
request 수신: ScenarioRosIO.receive → guard.check → rx queue
core owner: ScenarioDdsCore.process_once → guard.check → io.take/check
  → guard.begin(received)/check → ScenarioCoreEndpoint.handle
  → decode_scenario_request → sequence.claim → core.observe → Controller.step
  → guard.check → send → guard.complete
peer: ScenarioDdsPeer.observe/poll → RequestTracker.submit/poll
  → guard.begin → 실제/대역 송수신 → receive/poll → consume/poll → guard.complete
```

`SteadyGuard._check`는 pending 시작+.2초(`REPLY_TIMEOUT`)를 먼저 검사하고, 완료 anchor+.2초(`STREAM_TIMEOUT`)도 검사한다. `RequestTracker`는 정상 응답 consume 시 anchor 갱신, Core guard는 계산·reply enqueue 완료 시 anchor 갱신한다. `ScenarioRosIO.receive`는 체크만 하고 늦은 입력으로 anchor를 갱신하지 않는다. 모든 검사와 감지시각은 monotonic이며 simulation time을 섞지 않는다.

따라서 **발행 간격>.2초 자체가 항상 기존 계약상 timeout인 것은 아니다.** 예를 들어 직전 요청 발행0초/완료.015초/다음 발행.202501455초이면 완료 이후 age는.187501455초다. 이 사례는 정상일 수 있으며 임계값 완화가 아니다. 재개32 계획도 이 차이를 명시했다. 실제 B 최초 중단 위치는 각 프로세스의 완료 anchor·요청처리·OS 스케줄링에 따라 결정해야 한다.

## CONFIRMED 오프라인 경쟁 결함

`race-probe.json`, `tests-03.txt`, `events-03.json`:

1. 정상 요청1개 처리 후 core stream deadline100.200초.
2. 다음 요청을100.199초에 받아 callback 및 process_once의 입장검사 통과.
3. **실제 decoder 함수가 반환하기 직전** fake clock을100.201초로 이동해 OS 선점/처리 지연을 모사.
4. 경우A: 독립 guard 검사를 호출하여 `STREAM_TIMEOUT`, fault=true가 이미 latch됨. 경우B: 주기 callback을 아직 호출하지 않음.
5. 양쪽 모두 `ScenarioCoreEndpoint.handle`에는 decode 이후 시간이 다시 확인되는 경계가 없어 기존 `core.observe → Controller.step`이100.201초에 **1회** 실행됨.
6. `process_once`의 사후 guard 검사에서 예외가 발생해 reply enqueue/publish0, peer 추가 consume0. 그 뒤 새 요청 및 정상 계산은 차단되고 worker 단일 정리됨.

즉 **명령 재사용이나 실제 차량 가속을 관측한 것은 아니다.** 하지만 이미 만료한 입력이 코어 상태를 한 번 변경하므로 요구된 “timeout 이후 Controller.step0”에 FAIL이다. 실제 ROS2에서 해당 interleaving이 발생했는지는 NOT_RUN. 단순히 .201초에 새 callback이 들어오는 경우, queue 대기 중 .2초가 지난 뒤 owner가 처리하는 경우, peer가 늦게 submit하는 경우는 기존 검사로 정상 차단됐다.

두 FAIL은 현재 소스 그대로 재현한 요구조건 테스트다. Controller·guard·tracker·codec·scenario bridge·actuation은 이번에 수정하지 않았다. 이미 시작된 계산의 강제 선점까지 Python이 보장한다고 주장하지 않는다.

## 이번 최소 준비 변경

| 파일/함수 | 변경 |
|---|---|
| `scripts/check_m4_scenario_dds.py:scope_for/load_samples` | 준비용 명시 profile `b163_original`, 원본163개만 로드. smoke10/A163 불변 |
| 같은 파일 `original_timing_plan` | 원본 재추출·순서·유한성·근거 행 연결·해시·162간격 복원 |
| 같은 파일 `replay_b_offline` | 기존 ScenarioDdsPeer와 명시적 대역을 쓰는 단일 재생 준비 함수. 프로세스 생성 없음 |
| 같은 파일 `validate_approval/run_child` | B actual은 Python 환경·자식 진입 전에 구체적 NOT_READY 오류로 차단 |
| `scripts/m4_dds_entry.ps1:New-DdsEntryPlan` | B를 알아보되 동일 오류로 WSL 기동 이전 차단 |
| `tests/test_scenario_dds_b_replay.py` | 원본·대역 replay·시간 경계·실제 결함 요구조건2개 |
| `tests/check_m4_b_entry.ps1` | B 차단, 소진 승인·잘못된 profile/범위/해시 거부, A/default 유지8검사 |

Bootstrap/환경감독·운영 autonomy source·기본 direct·메시지 계약·watchdog.2/감시.05·센서·WeatherGate·Controller·공식SR/XOSC 수정0. 함수/행은 `source-symbols-final.json`, 최종 diff는 `diffs/final-*` 참조.

실제 B 실행기는 아직 열지 않았다. 현재 성공한 A 감독기의 전용 branch와 기대-timeout 평가·프로세스 정리 연결은 **확인된 결함 보완 후** 완성·검증해야 한다. 이번 helper만으로 실제 B 감독기 완료라고 표현하지 않는다. 미래에는 정상 command/target/state가 같은 prefix에 한해 정확히 검증되고, stream timeout/deadline·latch·미재사용·step·정리를 각각 판정해야 한다.

## 재생 준비의 측정과 검사

다음 요청 due=직전 실제 publish 시작+원본 간격. 이전 요청 consume 완료 뒤만 다음을 진행한다. 늦으면 한꺼번에 따라잡지 않고 실제 publish 차이와 원본누적 계획 차이를 구분한다. 현재 helper는 각 요청의 목표간격/due/publish/consume/error, 마지막reply callback/consume anchor, guard deadline/detected/lateness를 남긴다. 미래 actual에서는 core 자체 계산·수신시각·worker 종료시각도 현재 로그와 함께 독립 기록해야 한다. 프로세스간 절대시각 차감 없음.

재생 충실도 허용오차는 사전 고정 **10ms**(기존50ms cadence의20%)이며 안전시간 연장이 아니다. A163 실제 publish간격의 최대 편차10.073055ms가 이를 이미 조금 넘었으므로 실제 B 충실도 PASS를 보장하지 않는다. 사후 완화 금지. 측정 가능한 간격이0개면 NOT_EVALUATED다. OS 지연 대역은 실제 재생 충실도 FAIL로 별도 기록하고 timeout 발생만으로 PASS 처리하지 않았다.

- 정상 fake-clock/전송대역: 첫56개(frame112727~112782)의 command/target/direct state 정확히 동일. 다음57번째 송신 전에 `STREAM_TIMEOUT`; fake 상대7.276835667초. peer deadline107.275334212→감지107.276835667, 지연1.501455ms. 추가step/consume0, 자동재개/재시도차단, cleanup1회. 이는 **계산 시간0을 가정한 시계 대역** 결과이며 실제 B 최초중단 예상값으로 확정하지 않는다.
- 지연 대역: 2개 정상 뒤 원본 첫 초과보다 먼저 중단, 재생 충실도 FAIL. 원본 특정 gap 재현으로 세지 않는다.
- 응답소실: `REPLY_TIMEOUT`, consume0, 간격충실도 NOT_EVALUATED. stream 지연과 사유를 구분한다.
- callback/owner/peer에 이미 늦은 입력은 주기 guard가 한 번도 호출되지 않아도 거부. 별도 주기검사 예에서는1.2초 deadline→1.25초 감지로50ms 늦음을 그대로 기록했다. 이를 정상명령 허용기간으로 계산하지 않는다.
- 기존 worker 단일정리·타 namespace/node 보존, 안전제동/readback 대역, A/smoke 기존43검사 통과. 새로운 실제 차량 제동 검증은 아니다.
- `saved-regression.json`: 저장163개 full request/reply/명령/목표/상태·1step/1consume, v1 329표본 바이트 동일. `A163-reference-preserved.json`: 재개36 actual manifest 입력·기대 상태와 동일.

초기 보조오류는 `initial-errors.txt`와 tests-01에 보존했다. 새 plan 함수의 WATCHDOG_S import 누락을 기존 상수 import로 수정했고, 검사 로그 파일명 충돌은 배타적 생성으로 덮어쓰기를 막은 뒤 실행기 번호 선택을 보완했다. 이후 테스트에서 빈 구간 충실도를 PASS로 표시하지 않도록 NOT_EVALUATED를 명시했다. 안전조건2FAIL은 수정하지 않았다.

## 다음 최소 수정 제안 — 이번에는 미구현

우선 대상은 **`src/autonomy/adapters/scenario_backend.py:ScenarioCoreEndpoint.handle`**이다. `decode_scenario_request`와 입력검증을 마친 뒤 sequence claim/코어상태 변경 전에 DDS 경계의 deadline/latch 검사를 다시 수행할 수 있는 작은 주입 경계를 제안한다. `scenario_dds.py:ScenarioDdsCore.process_once`가 해당 guard 검사를 전달하고, 실패하면 endpoint도 ABORTED로 latch한다. direct 기본 경로는 유지하고 .2/.05초·Controller 계산은 변경하지 않는다.

이 2파일 최소안은 **이번에 확인한 decode→observe 간 틈을 막기 위한 후보**다. 이후 observe 내부/실제 step 진입까지의 선점 가능성도 검사해 입장 보장의 정확한 범위를 확정해야 한다. 필요한 추가 경계가 있으면 승인 범위와 함께 보고하며, 이 수정만으로 모든 실시간 선점 문제가 해결된다고 단정하지 않는다.

필수 회귀: 현재2FAIL을 그대로 재실행, callback/queue/peer/응답 대기·decode 후 만료, guard 이미 latch/미실행, 추가step·consume0, 원본prefix·A163·v1329, 단일 worker 정리. 확인 후에만 B actual branch의 기대-timeout 판정 및 trace 완결성을 연결한다.

**지금은 실제 B Phase2 승인을 요청할 준비가 안 됐다.** 다음 사용자 확인 대상은 위 계산 진입 경계의 최소 오프라인 보완이다. 결함 보완·회귀 후 새 실행 승인을 받는다면 제안 상한은 기존대로 Ubuntu신규기동≤1/ROS자식2/세션1/최대163입력·162간격/첫timeout중단/40초/재시도0/CARLA·UAC·설치·시스템변경0이다. 과거 A승인과 영수증은 재사용하지 않는다.

## 보존

V1, 과거 V2, 재개19/28/33/35/36 원본 및 기존 미커밋 보존. HEAD·시작/종료 상태·539개 시작파일 대조는 `before.json`, `preservation-check.json` 참조. 소스2개와 신규테스트2개 외 운영 변경0. 보고서/V2/상태는 상단 추가, 개발일지/설계결정은 누적. 실제환경 실행·패키지설치·UAC·commit/push·Notion0. 이번 작업은 PARTIAL / B NOT_READY로 종료한다.
