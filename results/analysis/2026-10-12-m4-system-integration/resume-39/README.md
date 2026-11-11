# M4 재개39 Phase 1 — B 감독기·timeout 판정 오프라인 완료

2026-10-27. **OFFLINE_B_SUPERVISOR_PASS / READY_FOR_SEPARATE_ACTUAL_APPROVAL**.
재개28 원본 간격을 사용한 B 감독기와 판정기를 구현했고, 안전중단과 무중단 정상 처리·재생 실패·정리 미완료를 구분했다. 이번 실제 WSL/ROS2/DDS/CARLA/추론/UAC/설치/차량명령/commit/push/Notion은 모두0. 새로운 actual 승인·실행 영수증도 만들지 않았다.

## 1. 실제 수정 범위

| 파일 | 함수 및 변경 |
|---|---|
| `scripts/check_m4_scenario_dds.py` | `scope_for`, `source_manifest`, `validate_approval`, `run_child`, `verify_results`, `supervise`: 명시 B 계약·원본 hash·manifest를 확인한 뒤 B 전용 child/판정 분기. `_driver`는 기존 factory/codec/소유권 함수를 보조 모듈에 전달한다. |
| `scripts/m4_dds_entry.ps1` | `New-DdsEntryPlan`: WSL 이전 B 계약·162간격·고정 hash 검증. 기존 Bootstrap/실행 인자·단일 사용 검사 유지. |
| 신규 `scripts/m4_scenario_b.py` | `plan_for`, `validate_manifest`, `snapshot`, `instrument`, `timeline`, `replay`, `run_child`, `classify`, `verify`: B 일정·수동 진단값·기존 Adapter 호출·결과 분리. |
| `tests/test_scenario_dds_b_supervisor.py`, `tests/check_m4_b_entry.ps1` | B 승인/child/peer/증거 판정/정리 검사. 실제 ROS 대신 명시적 API 대역. |

수정 전 결정은 `IMPLEMENTATION_PLAN.md`, 정확한 줄은 `functions.json`, 전후 diff는 `diffs/`에 보존했다. 이번 운영 `src/` 변경0. 재개38 네 보호 파일, Controller/코덱/direct/WeatherGate/actuation/모델/공식 SR/XOSC 불변. 기존 wrapper·Bootstrap·환경 감독기도 변경하지 않았다.

## 2. 원본 입력과 일정

`original-input-integrity.json`: frame112727~112889, CRUISE40→FOLLOW123, 163입력/162간격. 재개37 원본 plan SHA256 `1f0ae6967f0043915bedd9a7866cea9ea9fb5f1f39abe3aa5754c51dd49b76b4` 및 실제 commands/front SHA를 다시 대조했다. 합21.335612213초, 최대0.234596751초, 0.2초초과9개. 첫 초과112782→112783=0.202501455초. 보간/평균/dt 대체0.

이 값은 **과거 lead 검증 시작 간격**이다. DDS RTT나 센서 생성 간격으로 표현하지 않는다. 과거 plan의 NOT_READY/20초 메타데이터도 수정하지 않고, 현재 승인 계약은 `resume39-b-v1`에 별도로 둔다.

원본 gap을 g_i, 최초 실제 publish를 p_0라 할 때 목표 T_i=p_0+Σg_i. 다음 호출은 max(T_i, p_(i−1)+g_i)까지 기존 Guard를 확인하며 대기한다. 기존 동기 observe 반환 이후 다음 요청을 보내므로 outstanding≤1. 지연을 압축해 따라잡기·burst·skip·자동재시도 없다. 실제 publish trace가 기준이며 request 생성/consume은 별도다.

사전 고정 **개별 간격 오차0~10ms**(숫자 표현 비교만1e−9), 누적 drift 별도 기록. 누적 drift가 개별 오차만큼 쌓일 수 있으므로 절대시각의 완전 재현을 주장하지 않는다. 재생 오차를 발견하면 `B_REPLAY_FIDELITY_FAIL`로 latch하고 다음 요청도 차단한다. B 활성 상한25초는 원본합21.3356초를 수용하기 위한 사례 예산이며, 부모33초 실행+3초 정리+4초 소유 프로세스 종료=최대40초. A/smoke 활성20초와 watchdog0.2초·주기0.05초·`>` 경계는 그대로다.

## 3. 기존 보호 경로와 시간 증거

새 ROS 전송 구현 없이 기존 ScenarioDdsPeer/Core → 실제 codec → 단일 ScenarioCoreBridge → Controller 경로를 호출한다. 공통 SteadyGuard, decode 뒤 admission, observe/step 진입 잠금, Abort latch를 우회하지 않는다. 관측 wrapper는 기존 호출에 들어온 인자와 반환값을 기록한다.

각 event는 role/PID/monotonic clock domain을 가진다. 요청 생성/publish 시작·반환, core receive/endpoint 진입·복귀, guard의 실제 core/step 승인시각, step횟수·command/target/direct state, reply publish/receive/consume, anchor/pending/deadline/latch, 종료를 저장한다. decode 내부 시작/종료는 보호 코드를 바꾸지 않고 관측할 수 없어 **NOT_VERIFIED**다. 지역시계 간 절댓값 차이를 RTT로 사용하지 않으며 RTT와 publish 간격은 peer의 동일 시계로만 계산한다.

발행간격과 정상응답 소비/core 완료 anchor는 다르다. deadline=해당 receiver-local anchor 또는 pending+0.2, 실제 latch 시각이 이를 `>` 초과했는지 검사한다. 최초0.2초초과gap을 timeout 위치로 하드코딩하지 않았다. guard 감지 지연은 별도로 남기며 0.05초주기를 0.2초내 강제 종료 보장이라고 표현하지 않는다.

## 4. 판정

| 결과 | 필요한 증거 |
|---|---|
| EXPECTED_FAIL_CLOSED | 실제 지역 deadline 초과/적합한 기존 사유, 정확한 정상 prefix, 만료 후 승인·발행·소비0, 명령재사용0, latch·재개차단, 재생충실도 및 정리 PASS |
| NO_TIMEOUT_VALID | 전체163개 정상·원본간격·명령/목표/direct상태·요청당 step/consume1회·무timeout·정리. 이것만으로 timeout검증 PASS를 만들지 않음 |
| SAFETY_CONTRACT_FAIL | 만료후 계산·응답/consume, 중복·재사용·세션/프레임 오류·자동재개 등 하나라도 확인 |
| REPLAY_FIDELITY_FAIL | 실제 발행간격/누적목표/순서가 재현계약과 불일치. timeout을 관측해도 재생 PASS로 바꾸지 않음 |
| NOT_VERIFIED / INFRASTRUCTURE_FAIL | 증거 부족·readiness/환경/예상외 종료 등. 단순 STOPPED/exit0를 PASS 근거로 쓰지 않음 |
| NOT_CLOSED / CLEANUP_NOT_VERIFIED | 시간계약과 독립. CORE_CALL_STILL_RUNNING·잔존·비정상/강제종료 등은 전체 FAIL |

parent가 생성한 두 Popen 핸들, manifest/owner/PID/binding 영수증만 정리한다. worker 정상 종료·core CLOSED·IO/guard 종료·잔존0 필요. 계산 중 NOT_CLOSED를 보존하며 다른 소유자의 프로세스를 종료하지 않는다.

## 5. 최종 관련 검사

고유 **93 PASS / FAIL·ERROR·SKIP0** = Python82 + PowerShell11. 반복 실행 횟수는 합산하지 않았다. 실행 명령/종료코드는 `run_checks.py`, `tests-08~13.json/txt`, `check_compatibility.py`, `a163-driver-tests.json/txt`, `ps-01/result.json`에 대응한다. Python `D:\CARLA\client-check\Scripts\python.exe -X utf8 -B`, 격리 임시폴더 `resume-39/tmp`. 외부 의존성 import 차단기 사용; API 대역임을 명시했다.

| 검사 | 최종 결과 |
|---|---|
| 새 B 감독기/실제 child 함수에 명시 API 대역/parent 소유권 | tests-13:12 PASS |
| 재개37 동일 안전 요구조건 | tests-08:2 PASS |
| 재개38 deadline 경쟁·계산중 timeout/종료 | tests-09:11 PASS |
| 기존 Scenario DDS·smoke10·A 승인/코덱 | tests-10:43 PASS |
| 기존 B 재생/진입 검사 | tests-11:12 PASS |
| 기존 A163 child 루프/parent 분기 | a163-driver-tests:2 PASS |
| Windows B entry/기존계약/차단 | ps-01:11 PASS, WSL 호출0 |
| 저장163 명령·목표/전체 direct Controller 상태 | saved-regression.json:163 일치, 원본차이0 |
| 기존 v1 직렬화 | 329표본 바이트 동일 |

`b-events-13.json`의 가상시계/기존 API 대역 결과:

- 원본 gap: 정상56개 후 STREAM_TIMEOUT, 나머지107개 미발행. 만료후step/abort후step/만료consume/abort후요청/만료후reply0, cleanup PASS.
- 별도의 명시적 **가변 큐 지연** 대역: 원본162간격 정확히 유지하면서163개 NO_TIMEOUT_VALID. 완료 간격=g_i+delay_i−delay_(i−1)이므로 publish gap만으로 timeout을 강제하지 않는지 검사했다. 새 차량/실제 DDS 성능 예측이 아니다. timeout 검증 항목은 NOT_VERIFIED.
- 일정 지연 대역: 두 번째 정상 처리 후 재생오차 검출·latch, 이후 신규 요청0. REPLAY_FIDELITY_FAIL. 독립 timeout 증거가 있어도 손상된 재생을 PASS 처리하지 않는 검사 포함.
- busy 정리 대역: 시간계약 EXPECTED_FAIL_CLOSED라도 cleanup NOT_CLOSED로 전체 FAIL.
- 실제 B child 함수를 로컬 스레드/API 대역에 연결한 결과도 별도 보존. 처리 prefix 길이는 Windows 스케줄링에 따라 달라지며 실제 DDS timeout 위치를 예측하지 않는다.

### 초기 오류·수정 기록 보존

`tests-01`(2 FAIL), `tests-03`(1 FAIL), `tests-04/05`(각1 FAIL)를 삭제하거나 성공으로 바꾸지 않았다.

1. 기존 IO가 직접 append한 publish_return의 clock tag 누락, timeline export의 role 중복키를 보완했다.
2. 신규 NO_TIMEOUT 검사에서 상수50ms지연이면 timeout을 피한다고 잘못 가정했다. 일정한 지연은 연속 완료간격에서 상쇄되므로 기대가 잘못됐다. 원본gap·guard/timeout을 그대로 두고, 별도의 명시적 가변지연 입력으로 무timeout 경계를 시험했다. 재개37/38 기존 fixture·시각·단언은 변경0.
3. 초기 Windows thread/API 대역의 Event.wait 양자화 때문에10ms 재생오차를 초과했다. 해당 REPLAY_FIDELITY_FAIL/cleanup PASS를 보존했다. 운영 timeout이나 허용오차를 바꾸지 않고 **새 테스트 대역만** 고해상도 monotonic(perf_counter)·bounded cooperative yield 스케줄링으로 분리했다. 이는 Linux 실제 DDS 타이밍 검증이 아니다.
4. 최종 검토에서 발견한 재생오차 이후 추가 발행 가능성을 감독기에서 차단하고 tests-13으로 재검증했다. 이전 실패는 모두 남아 있다.

## 6. 보존·상태

`before.json`의 기존684파일과 종료시점 SHA/크기를 대조한다(`preservation-check.json`). 허용 변경은 위 기존3파일과 문서6개; 새 helper/test·resume39 결과만 추가했다. V1 원문SHA·HEAD 불변, V2/M4/STATUS/NEXT는 기존바이트 앞에 새 구간만 추가, DEVELOPMENT_LOG/DECISIONS는 뒤에 누적. 기존 actual/실패/덤프/미커밋 파일을 삭제하지 않았다. 재개19 FAIL, 재개28/35/36 actual PASS, 재개37 최초2 FAIL, 재개38 보완 근거는 유지한다.

재개12 timeout·Unreal 충돌근본원인 등 OPEN, 속도제어 PAUSED/C1~3 FAIL/C4actual미검증, 환경B CLEAR/EXECUTE NOT_READY, M4전체미완료도 유지. 현재 actual B/C DDS 및 CARLA–ROS2 통합은 NOT_RUN이다.

## 7. 다음 승인 범위 — 이번 실행 아님

새 사용자 승인/Run·Session/일회용영수증/현재 source-manifest를 받은 뒤에만 기존 고정Bootstrap으로 Ubuntu-22.04 최대1회 기동, ROS2 자식2개, B DDS1세션, 원본입력≤163/간격≤162, 전체≤40초, 자동재시도0을 제안한다. `test_profile=b163_original`과 `b_contract`를 Windows와 Python 양쪽에서 검사한다. smoke10/A163 승인 재사용 불가.

현재 환경·cwd/Python/rclpy/FastDDS·양쪽 HELLO_READY를 확인한 뒤 진행하고, 최초 실패/안전중단/재생오차에서 추가발행을 중단한다. 해당 실행에서만 소유한 자식/WSL유지 프로세스를 정상 정리한다. 환경검사실패 시 설치·우회·재시도하지 않는다. CARLA/ScenarioRunneractual/추론/차량명령/UAC/방화벽/WER/설치/시스템변경0. 실제 B 결과를 받은 뒤에만 C 등 별도범위를 검토한다.
