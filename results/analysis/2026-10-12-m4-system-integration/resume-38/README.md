# M4 재개38 — deadline 계산 진입 경계 오프라인 수정

재개37의 두 deadline 경쟁 FAIL을 운영 코드에서 해결하고, 만료 또는 Abort 확정 이후 신규 Controller 계산을 **승인하지 않음**을 오프라인에서 확인했다. 단, 이미 승인된 계산의 강제 취소나 실제 DDS/차량 안전을 검증한 결과는 아니다.

**OFFLINE_DEADLINE_FIXED / 관련 고유 107 PASS / 실제 B DDS·CARLA–ROS2 NOT_RUN.** 기존 B 실제 실행 차단을 유지했다. B 전용 감독/예상 timeout 평가 연결이 남아 있으므로 실제 실행 준비 상태는 NOT_READY다.

## 1. 수정 전 재현과 증거

`before.json` 및 `before/`는 작업 시작 시 HEAD, Git 상태, 핵심 소스 SHA256/바이트와 문서 원문을 보존한다. 재개37 테스트를 수정하지 않고 실행했다.

| 기존 테스트 | 수정 전 tests-01 | 최종 tests-07 |
|---|---|---|
| Decode 중 guard timeout latch | FAIL, 만료 뒤 step 1회 | PASS, step 0회 |
| 주기 guard 미실행 중 Decode가 deadline 통과 | FAIL, 만료 뒤 step 1회 | PASS, step 0회 |

시각: 입장100.199, deadline100.200, decode완료100.201초. 수정 전 exit1, 수정 후 exit0. `events-01.json`과 `events-07.json`에 호출시각·fault·reason·발행/소비 결과가 있다. 과거 재개37의 2 FAIL 원본은 그대로이며 재개38의 새 결과로 구분한다.

## 2. 실제 수정 범위

정확한 현재 함수·라인은 `source-locations.json`, 변경 전후는 `diffs/`에 있다.

| 파일 | 함수/경계 | 변경 이유 |
|---|---|---|
| `src/autonomy/adapters/scenario_backend.py` | `ScenarioCoreEndpoint.__init__`, `state/reason`, `_abort`, `handle`, `close` | DDS guard 공유, decode 후 outstanding 재검사, 코어로 admission 전달, 공유 latch를 무시하는 독립 정상 상태 방지 |
| `src/autonomy/adapters/scenario_dds.py` | `_CoreAdmission._enter/enter_core/enter_step`, `SteadyGuard.admission/begin/complete/close`, `ScenarioDdsCore.__init__` | 두 단계 진입과 Abort를 동일 짧은 잠금으로 순서화; 완료 때만 anchor 갱신; close와 latch도 한 잠금에서 확정 |
| 같은 DDS 파일 | `SteadyGuard._trip` | STREAM_TIMEOUT 진단 deadline을 실제 stream anchor+.2로 기록. 종전 pending 도착시각 기반 오기만 수정, 만료 판정은 불변 |
| `src/autonomy/adapters/scenario_bridge.py` | `ScenarioCoreBridge.observe`, `_observe_ready` | 코어 상태 변경 전 검사, admission 예외를 기존 `_stop`의 Controller 초기화로 숨기지 않음 |
| `src/autonomy/m3_follow.py` | `ControlAdmissionError`, `SensorFollowControl.step` | 실제 Controller 호출 직전 검사 연결만 추가. Behavior·SensorFollowControl 정책 및 계산 순서 불변 |
| `tests/test_scenario_dds.py` | 기존 long-core 시험의 `slow` 대역 | 선택형 keyword 인자를 원래 메서드에 전달하도록 **kwargs만 추가; 기존 assert 불변 |
| `tests/test_scenario_deadline_admission.py` | 신규 11개 검사 | 경계·상태·동시성·전체163개 연결 검사 |

핵심 두 파일만으로는 `core.observe` 내부 상태 갱신 후 `Controller.step`에 도달하기 전의 시간 경과를 검출할 수 없으므로, 추가 두 운영 파일의 선택형 검사 연결이 필수였다. 수정 전에 그 이유와 범위를 알렸다. `Controller`/Behavior 알고리즘·이득, 센서/인지, codec, 공식 SR/XOSC, actuation 정책, direct 기본 선택은 변경하지 않았다. 새로운 Controller 인스턴스·fallback은 없다.

## 3. 호출 흐름과 계산 시작 승인

변경 전:

```text
I/O guard → process_once guard/begin → decode → sequence.claim
→ core.observe(상태 갱신) → follow.step → Controller.step
→ 사후 guard → 응답 발행/소비
```

변경 후:

```text
I/O guard → process_once guard/begin → decode
→ 동일 guard.admission(유효 outstanding/현재 시각/latch)
→ sequence.claim → core.observe 입구 enter_core
→ 기존 센서·판단 계산 → Controller 호출 직전 enter_step
→ Controller.step → 사후 guard → I/O 발행 guard → peer 검증/consume guard
```

`_CoreAdmission._enter`의 **같은 guard.lock 안에서 마지막 `_check()`와 stage 시작 기록을 확정하는 구간**이 선형화 지점(경합하는 동작의 논리적 순서가 정해지는 지점)이다. `abort`, 주기 감시 `_check`, close latch가 같은 잠금을 사용한다. step 승인 전에 현재 수신측 monotonic 시각과 latch를 다시 검사한다. 토큰은 현재 pending 요청에만 유효하고 core→step 순서 및 각 단계 1회만 허용한다. 세션/World/Ego/Request/frame/time/source 유효성은 기존 codec와 RequestSequence에서 그대로 확인한다.

잠금 안에서는 상태 검사·고정된 시작 기록만 수행한다. Decode, 센서 검사, Behavior/Controller 계산, publish, callback, 응답 대기, join은 잠금 밖이다. `_step_lock`/`busy`는 기존 단일 호출 소유권용이며 guard는 이 잠금을 기다리지 않는다. 코드의 잠금 획득 경로에 guard→busy/step 역순은 없다. Event/Barrier 시험에서 guard가 계산 완료를 기다리지 않고 latch함을 확인했다.

## 4. 시간·중단 계약과 한계

- 기존 `now - anchor > .2` / `now - pending > .2`를 유지한다. `>=`나 임의 오차 허용을 추가하지 않았다. 정확히 .2인 대역 입력은 허용한다. 기존 부동소수점 차분 표현 자체는 그대로다.
- peer stream anchor는 유효 응답 consume 완료시각, core anchor는 정상 처리 후 `guard.complete()` 시각이다. 수신/decode 시작은 anchor를 갱신하지 않는다. receiver-local 시계만 사용하며 서로 다른 프로세스의 절대시각을 비교하지 않는다.
- RequestTracker는 peer 프로세스 소유이며 submit/receive/consume은 기존 poll/Abort/Closed 검사를 유지한다. core는 **자신의 outstanding와 guard**를 검사한다. 두 프로세스의 Python 객체를 공유한다고 주장하지 않는다. 원격 Abort의 순간적 전파는 보장하지 않으며 수신/graph/guard·최종 소비 경계가 차단한다. 새 취소 메시지나 계약 필드는 추가하지 않았다.
- 논리적 승인 직후 OS가 스레드를 정지시키면 함수 본문 실행은 늦어질 수 있다. 이 이미 승인된 계산을 만료 후 신규 승인과 구분한다. 일반 Python에서 검사와 모든 이후 명령의 실시간 원자성/강제 선점을 보장하지 않는다.
- 이미 middleware publish 안으로 들어간 호출은 되돌릴 수 없다. 기존 발행 전후/수신/consume 검사는 유지하며 늦은 정상 결과의 적용 권한을 주지 않는다. 이번 결정적 deadline 사례에서는 정상 응답 enqueue·publish·consume 모두0이었다.
- .05초 감시주기는 .2초 이내 중단 완료 보장이 아니다. 진단 로그는 deadline과 실제 감지시각을 분리한다.

| 상태/경합 | 신규 step 승인 | 남는 상태와 응답 |
|---|---|---|
| Decode 후 또는 observe 입구 전에 이미 만료 | 0 | core/Controller 전체 상태 불변, latch, 응답0 |
| observe 합법 시작 후 step 직전에 만료 | 0 | last_clock/seen/world 등 부분 상태 남음, Controller 불변, 응답0 |
| Abort가 step 승인보다 먼저 잠금에서 확정 | 0 | 재승인·자동 재개 차단 |
| step 승인 후 계산 중 만료 | 이미 승인한1회만 | Controller 상태 변경 보존, 정상 결과 발행/소비0 |
| 늦은 응답·새 요청·이미 쓴 admission | 0 | 최초 reason 유지, 재사용 거부 |
| owner close가 decode 중 발생 | 0 | 동시 core disposal 회피, 기존 NOT_CLOSED 기록 유지 |

마지막 경우 기존 `ScenarioDdsCore.close()`는 busy이면 `CORE_CALL_STILL_RUNNING/NOT_CLOSED`를 보존한다. 이를 core 정리 PASS로 위장하거나 동시 reset하지 않았다. 실제 worker 종료는 향후 승인 시험에서 확인해야 한다. 정상 오프라인 owner 정리와 B timeout 정리 대역은 PASS였다.

## 5. 검사 결과

| 범위 | 고유 결과 | 근거 |
|---|---:|---|
| 수정하지 않은 재개37 필수2개 | 2 PASS | tests-07 / events-07 |
| 기존 DDS/smoke/A 프로필 | 43 PASS | tests-03 |
| 기존 B 원본재생/입장 검사 | 12 PASS | tests-04 / events-04 |
| 신규 결정적 경합/상태/A163 | 11 PASS | tests-08 / admission-events-08 |
| 직접 Backend/Bridge/FOLLOW 정책 | 37 PASS | tests-06 |
| 기존 A 감독/child루프 API 대역 | 2 PASS | a163-driver-tests / a163-driver/ |
| 합계 | **107 PASS / FAIL·ERROR·SKIP0** | assessment.json |

별도 저장 원본 확인:163개 command/target 및 전체 direct Controller 상태 동일, v1 329표본 바이트 동일(`saved-regression.json`). DDS API 대역에서도163개 step/consume 각각1회, frame112727~112889, CRUISE40/FOLLOW123 및 원본 lineage 유지. 상태 기준은 direct 재계산이며 과거 raw의 미기록 상태를 실측으로 부르지 않는다.

A163 실제 child 루프의 기존 테스트는 **출력 폴더 문자열 2곳만 resume-38로 바꾼 사본**으로 실행했다. `a163-tests-artifact-only-adaptation.py`에 보존했다. 실제 rclpy 대신 명시적 API 대역과 로컬 스레드만 사용했다. 재개36 원본 테스트·결과는 변경하지 않았다. 과거 승인은 실행하지 않고 테스트 대역의 승인 검증만 수행했다.

실행 명령 출처(Windows Python, 모두 exit0; 수정 전 requirements만 exit1):

```powershell
& 'D:\CARLA\client-check\Scripts\python.exe' -X utf8 -B results/analysis/2026-10-12-m4-system-integration/resume-38/run_checks.py --requirements
# 같은 runner의 --regression, --admission, --direct 및 옵션 없음(B검사)
& 'D:\CARLA\client-check\Scripts\python.exe' -X utf8 -B results/analysis/2026-10-12-m4-system-integration/resume-38/check_compatibility.py
```

새 기록은 독점 생성이며 같은 보존 폴더에 무작정 재실행하지 않는다. Python3.10 문법 파싱도 통과했다. 이번 수정 과정에서 새 assertion FAIL/ERROR는 없었고, 수정 전 의도한2 FAIL만 남겼다. A 감독의 기존 step 계측이 step_counts를 호출 직전에 읽는 것을 확인하여, step 승인 시점에 기록하도록 연결했다. guard close의 closed/latch도 동일 잠금에 넣고 관련13검사를 다시 통과했다. 반복 결과를 고유 검사 수에 중복 가산하지 않았다.

## 6. B 원본 간격 회귀

원본163입력·162간격은 변경하지 않았다. 합21.335612213초, 최대.234596751초, >.2초9개, 첫 gap112782→112783=.202501455초.

대역은56개(frame112727~112782) 정상 prefix 뒤 index56(frame112783) 송신 전에 STREAM_TIMEOUT. suffix107개(frame112783~112889)는 차단, 추가 step/consume0. 마지막 consume107.075334212초, deadline107.275334212초, 감지107.276835667초(약1.501455ms 늦음). `b-replay-summary.json`, `events-04.json`에 기록했다. OS scheduling이나 실제 DDS 지연 재현은 아니다.

첫 발행간격 >.2가 항상 첫 timeout은 아니다. 예컨대 이전 완료가 발행 후.015초이면 .202501455초 발행간격에서도 anchor 경과는 .187501455초다. 기존 B 재생검사의 이 경계도 그대로 PASS다. 별도 지연대역의 재생 충실도 FAIL과 응답 누락대역 NOT_EVALUATED는 의도대로 유지했다.

## 7. 보존 및 다음 단계

`preservation-check.json`은 시작 시 파일 해시와 종료 시 파일을 대조한다. V1 바이트/SHA 유지, V2·보고서·상태문서는 옛 바이트 전체를 뒤에 보존하고 최신 결과를 앞에 추가, 개발일지·결정문은 뒤에 누적했다. 기존 미커밋 및 재개19 FAIL·28/35/36 actual PASS·33/37 실패 근거 보존. Git HEAD 변경 없음, commit/push0. 이번 운영 수정4개·기존 테스트 수정1개·신규 테스트1개 외 운영 변경은 없다.

**다음 하나: B 실제 시험 감독과 예상 timeout 판정의 최소 오프라인 준비를 별도 지시로 완료.** 현재 Python/PowerShell의 기존 B 차단은 남아 있다(오류 문자열은 과거 경쟁 결함 이름이지만, 현 결함 수정 결과와 구분). 실제 B branch·시간 예산/중단 prefix 평가·worker 종료 확인이 갖춰진 뒤 새 승인으로 단일 B 시험을 검토한다. 기존 core 사례상한20초와 원본 전체21.3356초도 다음 감독 설계에서 구별해야 하며, 이번에 상한을 변경하지 않았다.

이번 작업의 안전 경계 검사들은 PASS지만 이를 실제 B 실행 READY, 실제 차량 제동, CARLA–ROS2 통합 완료로 확대하지 않는다. WSL·실제ROS/DDS·CARLA·추론·UAC·설치·시스템변경·Git commit/push·Notion 모두0. M4 전체는 미완료다.
