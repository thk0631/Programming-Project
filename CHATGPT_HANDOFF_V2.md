## 2026-10-27 — 오늘 개발 종료: B 제한 실제검증·누적 Git/GitHub/Notion 동기화 확인

**B 단일시험 EXPECTED_FAIL_CLOSED·정리 PASS.** 정상4개(frame112727~112730), publish/step5·consume4. 5번은기한전계산됐으나peer STREAM_TIMEOUT으로미소비, 이후158개미발행. 원본163전체재생성공아님. 만료후신규계산/정상소비·자동재개0, WSL Stopped·소유잔존0. 추가B/C/CARLA실행·튜닝없음.

**누적 저장 확인:** 시작로컬/실제원격main `d5ee2cd3da9906111880d63cc96d5e5c07f30a13` → 기술체크포인트 `c8de74bd9f7a5b4c476eeb271dc80673decf73c0`, 선별115파일 정상commit/push·독립원격SHA/파일/V1blob확인PASS. 재개23~39를누적반영했고M3및재개22이전은기존포함내용과대조했다. 정확한시험기간은추정하지않고10/14·10/26·10/27실제기록을사용했다.

**Notion PASS:** 루트·01·04의10/12내용, 02·03의9/11상세/9/13후속내용을각각기준으로누적누락반영. 기존5페이지갱신+M4상세1페이지생성,6개재조회완료. 기존본문전체·참조33개·링크33개보존. 상세 https://app.notion.com/p/4055985bbc7d81ecbdd9c62ad4530565 . 기술링크는검증된c8de74b에고정하며,이번종료문서후속커밋의최종SHA는최종보고/로컬영수증으로분리해자기참조갱신을하지않는다.

raw/RGB/영상/dump/model/env/백업/실행승인영수증·Notion원문은LOCAL_ONLY. 원본유지·분류완료,미분류/검토필요/저장서비스차단0. 로컬raw없이GitHub clone만으로전체회귀/actual재현가능하다고표현하지않는다. OneDrive등외부백업완료미확인. V1바이트·과거V2·FAIL/actual원본보존.

**다음작업하나: 별도지시로 C장애주입시험의오프라인준비.** Cactual·CARLA–ROS2 NOT_RUN, M4전체미완료. 재개36A163은당시소스actual이고재개38보호수정actual로소급하지않는다. M3속도PAUSED/Baseline·C1~3FAIL/C4미검증·환경B CLEAR NOT_READY·Unreal/RGB/overshoot OPEN·35km/h/IN_ODD90%미달성목표유지. 오늘추가개발/실험/자동예약없이종료한다.

근거: `docs/GIT_CHECKPOINT_2026-10-27.md`, `docs/checkpoints/2026-10-27-m4-resume39/SYNC_STATUS.json`, CUMULATIVE_DELTA.md, 로컬 `results/analysis/2026-10-12-m4-system-integration/resume-39/sync/`(technical-github-receipt.json, notion/completion.json, final-receipt.json). 아래의PENDING/과거현재상태는각작성당시이력이다.

---

## 2026-10-27 — M4 재개39 Phase2: 실제 B 예상 안전중단 PASS / 누적 저장 진행

실제 Scenario DDS B를새승인으로1회수행했다. **정상응답4개(frame112727~112730), 요청publish5/step5/consume4, EXPECTED_FAIL_CLOSED·cleanup PASS.** 요청5는core-local기한전에계산·응답했으나peer STREAM_TIMEOUT으로정상소비차단. 이후158개미발행(미완료suffix159). 원본163전체재생PASS가아니며 정상prefix·발행간격4개만검증했다.

peer anchor12.414817305→deadline12.614817305→latch12.614851575초. 만료후신규계산/결과소비·자동재개0. RTT4개평균14.063071ms/최대14.585422ms, 발행간격오차최대5.129906ms≤10ms, 누적drift15.043474ms별도. 사례3.723212362초. 실제ROS2자식2개/core·peer exit0/강제종료0/소유잔존0, STOP LF정리와WSL Stopped원복확인. 운영소스변경0, CARLA/추론/차량명령/UAC/설치/시스템변경0.

이번새승인으로Git/GitHub/Notion누적저장을진행한다. 로컬main·실제원격main의시작SHA는둘다`d5ee2cd3da9906111880d63cc96d5e5c07f30a13`(재개22까지체크포인트). 소스·문서누적미반영은재개23~39중심. Notion은페이지내용별마지막반영점이달라9/13~10/12이후누락을각각확인한다. 현재이구간작성시점의commit/push/Notion쓰기완료는아직PENDING이며검증후종료구간에추가한다. 약2주시험기간은사용자설명이며시작·종료일/무변경을추정하지않는다.

**다음하나: C장애주입오프라인준비.** 별도지시전실행0. Cactual·CARLA–ROS2통합NOT_RUN, M4미완료. 재개19FAIL/28직접FOLLOW/35smoke/36A163당시소스PASS·37최초FAIL·38수정·기타OPEN유지. 기존35/36 actual에38보호코드검증을소급하지않는다. 환경B다차선과DDS B는별개다.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-39/phase2/README.md`, assessment/timing-summary/per-request-verification/execution-closed/preservation-check 및실제raw. 경량저장과최종동기화는 `docs/GIT_CHECKPOINT_2026-10-27.md`, `docs/checkpoints/2026-10-27-m4-resume39/` 참조. V1·과거본문·raw·미커밋원본보존.

---

## 2026-10-27 — M4 재개39 Phase1: B 감독기·예상 timeout 판정 오프라인 PASS

`b163_original`을 새 명시 승인계약으로만 연결했다. 원본163입력/162간격·SHA·순서 유지. 누적 목표와 실제 publish를 구분하며 outstanding1, no-catch-up/skip/retry0. 개별간격 허용오차0~10ms·누적drift 별도, 재생오차 시에도 이후 신규요청 차단. B 활성사례25초/전체40초, 기존 watchdog0.2초·주기0.05초·`>` 및 A/smoke 기본값은 불변이다.

기존 Scenario DDS/단일 Core/재개38 admission·Abort 경로를 호출한다. EXPECTED_FAIL_CLOSED / NO_TIMEOUT_VALID / SAFETY_CONTRACT_FAIL / REPLAY_FIDELITY_FAIL 및 cleanup NOT_CLOSED를 분리했다. 지역시계별 deadline·anchor·step/publish/consume 기록; decode 내부 시각은 NOT_VERIFIED. 이번 운영 src/Controller/codec/인지/안전보호 수정0.

관련 고유 **93 PASS(82 Python+11 PowerShell), 최종 FAIL·ERROR·SKIP0**. 원본 가상시계56개 정상 후 STREAM_TIMEOUT·107개 차단·추가step/consume0, 별도 가변지연 대역163개 NO_TIMEOUT_VALID. 저장명령·목표/direct전체상태163개 및 v1직렬화329표본 일치. 기존 재개37 동일2조건/재개38 경쟁11검사 PASS. 초기 새 테스트/trace 연결 오류와 Windows API대역 재생오차 FAIL은 보존했고 기존37/38 fixture는 바꾸지 않았다.

**READY_FOR_SEPARATE_ACTUAL_APPROVAL**: 다음 하나는 새 승인으로 B 원본간격 DDS1세션(WSL≤1, ROS자식2, 입력≤163/간격≤162, ≤40초, 재시도0). 이번 actual WSL/ROS2/DDS/CARLA/추론/UAC/설치/차량명령/commit/push/Notion0. B/C actual 및 CARLA–ROS2 통합 NOT_RUN, M4 미완료. 이전19 FAIL·28/35/36 PASS·37 최초2 FAIL·38보완·기타OPEN 유지.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-39/README.md`, VERDICTS.md, assessment.json, tests-08~13, b-events-13.json, saved-regression.json, source-manifest.json, diffs/, preservation-check.json. V1 원문·과거문서·actual·미커밋 보존.

---

## 2026-10-26 — M4 재개38: deadline 계산 진입 경계 수정 / 오프라인 PASS

재개37의 동일한 두 테스트를 수정 전 다시 실행해 **2 FAIL(exit1)**을 보존하고, 운영 코드 수정 후 **2 PASS(exit0)**를 확인했다. 이번 관련 고유 검사 **107 PASS / FAIL·ERROR·SKIP 0**. 실제 WSL/ROS2/DDS/CARLA/추론/UAC 실행0, commit/push/Notion0.

`ScenarioDdsCore`와 `ScenarioCoreEndpoint`가 동일 SteadyGuard를 사용한다. decode 이후 outstanding 요청을 확인하고, `ScenarioCoreBridge.observe`의 상태 변경 전과 `SensorFollowControl.step`의 Controller 호출 직전에서 짧은 동일 잠금으로 최신 deadline/Abort를 검사해 계산 진입을 확정한다. Controller·Behavior 계산식/direct 기본 경로·codec·.2초/.05초/`>` 비교는 유지. 추가 두 파일은 위 검사 연결만 변경했다. STREAM_TIMEOUT 기록 deadline이 pending 도착시각이 아닌 실제 stream anchor를 가리키도록 진단값도 바로잡았다.

입장 거부 요청은 코어/Controller 상태 불변. 이미 시작한 observe의 부분 상태, deadline 전에 승인된 step의 만료 후 상태 변화는 보존하며 응답 발행/소비는 차단한다. Python 스케줄러의 강제 선점·취소 보장은 아니다. 종료 경쟁에서 계산 중이면 기존 `CORE_CALL_STILL_RUNNING/NOT_CLOSED`를 유지하며 정리 PASS로 위장하지 않는다.

저장163개 명령·목표/전체 direct Controller 상태 및 v1 329표본 바이트 일치. A163 실제 child 루프도 명시적 ROS API 대역/로컬 스레드로 검증했다(actual 아님). B 원본162간격은56개 정상 prefix 후 STREAM_TIMEOUT, 나머지107개 차단·추가step/consume0. 발행간격과 응답 완료 anchor 기준 경과시간은 구별한다.

**안전 결함의 오프라인 수정 PASS / 실제 B 준비 NOT_READY**: 기존 B 실행 차단은 유지했으며 B 전용 감독 branch·예상 timeout 평가 연결은 아직 미완료다. 다음 하나는 별도 지시로 그 오프라인 준비를 완료하는 것. 그 뒤 새 실제시험 승인을 받아야 한다. B/C DDS 및 CARLA–ROS2 NOT_RUN, M4 미완료. 재개19 FAIL·28/35/36 actual PASS·기타 OPEN 유지.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-38/README.md`, assessment.json, tests-01/07, tests-03/04/06/08, admission-events-08.json, a163-driver/, saved-regression.json, b-replay-summary.json, diffs/, preservation-check.json. V1·과거 V2·actual·미커밋 원본 보존.

---

## 2026-10-26 — M4 재개37 Phase 1: B 원본간격 복원 / 계산진입 경쟁 결함 / NOT_READY

재개28 실제 lead 검증 시작시각163개에서 인접간격162개를 보간 없이 복원했다. 합21.335612213초/최대.234596751초/.2초초과9개. 첫 초과 gap56(index55), frame112782→112783, .202501455초; 원본 commands85→86행/front56→58행과 각 SHA 보존. DDS RTT나 센서생성간격이 아니다. 기존 stream anchor는 정상응답소비/core완료이므로 발행간격>.2만으로 첫 실제timeout 위치를 확정하지 않는다.

**중대한 오프라인 결함 CONFIRMED**: 요청이 deadline100.200 직전100.199에 수신돼 입장검사를 통과한 뒤 decode 도중100.201이 되면, guard가 이미 STREAM_TIMEOUT을 latch했든 주기검사를 아직 하지 않았든 `ScenarioCoreEndpoint.handle → core.observe → Controller.step`이1회 실행된다. 이후 사후검사는 reply발행/추가consume을 막는다. 실제 DDS에서 발생했다는 뜻은 아니지만 “timeout이후step0” 요구조건 **2 FAIL**로 유지. 실제차량적용0.

- 변경: `scripts/check_m4_scenario_dds.py`의 B전용 `b163_original` 준비 scope/load·original_timing_plan·replay_b_offline 및 실제 B 승인/child 차단, `scripts/m4_dds_entry.ps1`의 WSL 전 B차단. 신규테스트2개. 보호/Controller/codec/센서/WeatherGate/direct/Bootstrap 변경0, .2/.05초 불변.
- 최종 고유 **63 PASS / 2 FAIL**: 새 정상·차단12 + 기존DDS/A/smoke43 + PowerShell8 PASS, 별도 deadline요구2 FAIL(exit1). 저장163개 command/target/full direct state 및 v1 329표본 바이트 동일. 초기보조오류와 빈간격 NOT_EVALUATED 보완 근거 보존.
- 대역 원본재생은56개 정상처리 후57번째 송신 전 STREAM_TIMEOUT, 추가step/consume0·단일정리. 별도 지연대역은2개 후중단·재생충실도FAIL. 이 대역 prefix 중단 PASS로 경쟁조건2FAIL을 덮지 않는다.
- **B_REPLAY_OFFLINE PASS(대역준비), STREAM_TIMEOUT_INGRESS_GUARD FAIL, WATCHDOG_RACE_TEST FAIL, EXISTING_A_REGRESSION PASS, PHASE2_EXECUTION_READY NOT_READY.** 실제 B/C DDS 및 CARLA–ROS2 NOT_RUN. 실제 B감독 branch·기대timeout 평가 연결은 결함수정 후 완성할 범위다. 실제 승인/Run/Session 생성0, WSL/ROS/CARLA/UAC/추론/설치/시스템변경/commit/push/Notion0.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-37/README.md`, original-timing-schedule.json, timing-reconstruction.json, race-probe.json, tests-03/04/05, events-03/05, saved-regression.json, ps-01/result.json, diffs/final-*, assessment.json, preservation-check.json. V1·과거V2·미커밋·재개19/33 실패·28/35/36 actual PASS 모두 보존.

다음 하나: **새 승인 후 계산 진입 deadline 최종검사 최소 오프라인 보완**. 우선 `ScenarioCoreEndpoint.handle`의 decode 이후 코어상태변경 전 검사와 `ScenarioDdsCore.process_once`의 guard 전달/latch를 검토한다. 이번에는 구현하지 않았고 B 실제시험 승인을 요청하지 않는다. 코어 내부 step 직전의 만료 가능성까지 별도로 검사해 보장범위를 확정해야 하며, 단순2파일수정으로 모든 실시간 선점을 해결한다고 주장하지 않는다. M4미완료/다른OPEN 유지.

---

## 2026-10-26 — M4 재개36 Phase 2: 실제 Scenario DDS 전체 A163 PASS

새 직접 승인으로 Ubuntu22.04 신규기동1회·실제 ROS2 자식2개·DDS1세션에서 재개28 입력 **163/163(frame112727~112889, CRUISE40→FOLLOW123)**을 처리했다. 명령·목표=저장 원본/direct, Controller 전체상태=direct 재계산163개 모두 일치. 역사적 raw의 Controller 상태로 표현하지 않는다. 단일 DDS core의 step163회·consume163회(각 요청당1), ID/frame/time/source/validity·4-origin·LeadSelection 원문 일치, 중복/누락/역행/불일치0. 모든 응답은 미적용 proposal, 실제차량적용0.

- 실제 HELLO→READY PASS. 시스템Python3.10.12/ROS2 Humble/FastDDS, 기존 SR venv 제한 import PASS. 환경감독과 core/peer의 실제 `os.getcwd()` 모두 기대 프로젝트ROOT와 일치. 실행 중 운영 소스 변경0.
- 제출→소비 RTT 평균13.804824ms / p95 14.775594 / p99 15.153449 / 최대21.106045. 요청 시작간격 평균50.094888ms, **실제 DDS publish간격** 평균50.081539 / p95 53.155418 / p99 53.473890 / 최대60.073055ms. Core계산 평균2.638687ms. 사례9.772604449초/상한40초. RTT·간격 .2초초과0/guard fault0, .2/.05초 기준 유지. timeout 장애주입·실제 감지지연은 NOT_RUN/null.
- Core403/peer404/환경감독389/holder306 모두 정상종료 exit0, 강제종료0, Linux/Windows 소유잔존0. STOP LF 정상수신, WSL Stopped→Running→Stopped 독립 확인. 승인소진/재사용거부 PASS, 재시도0. CARLA/Client/RPC/SR actual/차량적용/새추론/UAC/설치/시스템변경/commit/push/Notion0.
- Phase1 소스·입력 manifest/기대값 일치, 기존66 PASS 코드 그대로 사용. 새 기록용 prepare.py의 반환 tuple 처리 실수1건은 실제실행 전에 해당 분석 보조파일만 수정·원본오류 보존. 실제진입/환경/DDS 실패·재시도0. 기존 V1·과거V2·Phase1·재개19 실패·28 성공·33 실패·35 결과·미커밋 보존.

새 Run `m4dds-resume33-b9e4c5334a064fdfa68b7046fc20dbb6`, Session `scenario-smoke-4deec59e61b7450a8a09deb281858d13`(접두어만 기존, UUID·승인 신규). 근거 **`results/analysis/2026-10-12-m4-system-integration/resume-36/phase2/README.md`**, actual-01/, per-request-verification.json, timing-summary.json, assessment.json, execution-closed.json, preservation-check.json. 기존 Phase1 파일은 덮어쓰지 않았다.

**A163만 PASS. B 실제관측간격/C 장애주입/CARLA–ROS2 통합 NOT_RUN, M4전체 미완료.** 다음 하나: B 시험의 별도 범위·승인 검토. 이번 단일 A시험 종료, 자동확대0. 기존 재개19/28 판정과 RGB timeout/Unreal근본원인 등 OPEN 유지.

---

## 2026-10-26 — M4 재개36 Phase 1: 전체163개 A 시험 오프라인 준비 PASS / actual NOT_RUN

기존 성공 감독기/Bootstrap 경로에 승인 파일의 명시적 `test_profile=a163`만 추가해 전체163개 A를 준비했다. 기본 SCOPE/smoke10은10 유지. A는 정확한163표본/범위·새 승인·단일사용·소스해시를 요구한다. 환경과 각 ROS자식은 다음 actual에서 `os.getcwd()`를 직접 기록·검사한다. WSL/실제ROS/DDS는 이번에 실행하지 않았다.

- 운영 수정3파일: `scripts/check_m4_scenario_dds.py`(A scope/load/manifest/매요청 상태 대조/완결 trace/분포), `scripts/m4_dds_entry.ps1`(A 승인 범위), `scripts/run_m4_scenario_dds_environment.py`(getcwd gate). 기존 launcher/Bash/src autonomy/codec/Controller/.2초watchdog/.05감시/센서/direct/actuation 변경0.
- **Python46 + PowerShell20 = 고유 관련66 PASS**, exit0. 로컬2thread/명시적API대역으로 실제 child 함수·기존 코어163개 연결, step/consume각1. 저장 command/target 및 직접 상태163개 일치, v1 직렬화329표본 바이트 동일. 추가 감독기 Popen 대역의 returncode 누락1FAIL을 대역만 수정; tests-02/03 원본 및 tests-04 PASS 보존.
- 원본 frame112727~112889, CRUISE40→FOLLOW123, Ego origins4개씩. lead stride 재사용81개 그대로. 재개35 actual 첫10개와 이번 입력/참조상태 동일. Controller 전체 내부 상태의 근거는 direct 재계산이며 과거 raw 상태로 표현하지 않는다.
- **A actual NOT_RUN / PHASE2_NEW_USER_APPROVAL_REQUIRED**. 소규모10개 actual PASS를163개로 확대하지 않는다. 원본 lead검증 시작간격 .2초초과9개/최대.234596751초는 DDS RTT가 아니며 B/C는 별도다. CARLA–ROS2 NOT_RUN/M4미완료 유지.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-36/README.md`, input-expectations.json, tests-01/04, ps-a-01/ps-regression-01, saved-evidence-01, phase1-assessment.json, preservation-check.json, diffs/. V1·과거V2·재개28/35 실제PASS·재개19/33 실패·기존미커밋 보존. commit/push/Notion0.

다음 하나: **별도 새 승인 후 A163 DDS1세션**(Ubuntu 신규기동≤1, ROS자식2, 입력163, 목표pacing.05초, 사례40초, 재시도0, CARLA/차량적용/UAC/설치/전역설정0). 현재는 승인 요청 후 종료하며 실제 실행은 하지 않는다.

---

## 2026-10-26 — M4 재개35: Scenario DDS 단일 actual 스모크 PASS

새 승인으로 재개34 `--exec`/고정 Bootstrap 진입점의 실제 정상 실행과 ROS2 Humble DDS 양방향 통신을 확인했다. Ubuntu22.04.5 신규기동1회, 실제 ROS자식2개, 세션1개, 재개28 저장정상입력10개(frame112727~112736), 재시도0. Python `/usr/bin/python3`3.10.12와 SR venv 모두 제한 import PASS; 실제 ROS참여자는 시스템Python 사용. **CARLA–ROS2 통합은 NOT_RUN, M4 전체 미완료**.

- 실제 HELLO→READY, request/reply10/10, binding/ID/frame/time/source/validity·송수신 원문 일치. 단일 Core의 Controller.step/peer consume 요청당1회. 명령·목표=원본/direct, 전체 Controller상태=direct. 모든 reply는 미적용 proposal, 차량적용0.
- RTT **9.061560~15.499441ms, 평균12.488140ms**. 요청 간격 평균50.091157ms, Core계산 평균3.081611ms, 사례1.791532초. .2초 위반0/guard fault0. timeout·소실 장애 주입/실제 감지지연은 NOT_RUN이며 정상10요청 PASS로 대체하지 않는다.
- Core405/peer406/환경감독/holder 모두 exit0, Linux/Windows 소유 잔존0, 강제정리0. STOP LF 정상수신. WSL Stopped→Running→Stopped 독립 확인. 기존 소스·정책·.2/.05초 기준 변경0, CARLA/추론/UAC/설치/시스템설정/commit/push/Notion0.
- 실제 Python 파일/argv/interpreter·절대root 계약 PASS. Linux getcwd 직접 기록은 없어 NOT_VERIFIED; 별도 기동/재실행 없음. SR venv import PASS를 SR/CARLA통합 PASS로 확대하지 않는다.

새 DDS Run `m4dds-resume33-4356c86dd98648e785ed1709e6a49286`, Session `scenario-smoke-252659e3a00249d39ad13bfe77f68813` (기존 감독기 접두어만 유지, UUID·승인 모두 신규). 승인 소진/재사용 차단. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-35/README.md`, actual-01/, timing-summary.json, assessment.json, execution-closed.json, preservation-check.json. V1·과거V2·재개33 실패·재개28 성공·기존 미커밋 보존, HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13.

다음 하나: **A 전체163개 저장 입력 DDS 검증의 별도 실행 범위·승인 검토**. B 실제 관측 간격/C 장애 주입은 후속 별도 범위. 이번1세션 종료, 자동확대0. 재개19 실패/재개28 직접FOLLOW PASS 및 다른 OPEN 상태 유지.

---

## 2026-10-26 — M4 재개34: Windows–WSL–Python 진입점 보완 / OFFLINE_ENTRY_FIXED

재개33의 중첩 셸 명령에서 추가 외부 셸이 `$1`을 먼저 빈 값으로 바꾸는 메커니즘을 Windows native argv 기록기와 로컬 Bash/Python 대역으로 재현했다. 빈 Python 파일 인자도 프로젝트 디렉터리 `__main__` 오류를 발생시킨다. **대역 재현 CONFIRMED / 재개33 실제 원인 LIKELY, 당시 정확한 B/C/D 변형 단계 UNKNOWN**. 과거 stderr만으로 디렉터리 문자열이 직접 argv로 전달됐다고 확정하지 않는다. 실제 WSL은 호출하지 않았다.

- 신규 진입점4파일: `m4_dds_entry.ps1`, `invoke_m4_scenario_dds.ps1`, `m4_scenario_dds_bootstrap.bash`, `run_m4_scenario_dds_environment.py` (모두 scripts/). `--exec` + 고정 Bash 파일 + 명시적 Python/스크립트/작업폴더/named 인자로 분리. file/path/order/EntrySession/새 승인·해시·예산·소진·중복을 검사한다. 기존 STOP LF/소유 정리/단일 호출 유지. 기존 DDS 감독기·코어·timeout 변경0.
- **오프라인 Python51 PASS(기존39+신규12), PowerShell14 PASS, exit0.** 저장163 명령·목표·전체 Controller 상태/step1/consume1 동일, v1 329표본 바이트 동일. 초기 대역 오류와 수정 원본도 보존. 로컬 MSYS Bash 대역이며 실제 Ubuntu/ROS setup/rclpy 검증이 아니다.
- **실제 WSL/ROS/DDS/CARLA/추론/UAC/설정변경0; Scenario DDS NOT_RUN.** 재개33 승인 소진 유지, 실제 새 승인 영수증 없음. 다음 새 승인 전 실행 금지. 재개28 직접FOLLOW PASS/재개19 실패/M4미완료 유지.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-34/README.md`, `NEXT_ACTUAL_PLAN.md`, tests-03, ps-03, saved-evidence-01, preservation-check.json, diffs/. V1·과거V2·재개33 실패원본·재개28 actual·기존미커밋 보존. HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13, commit/push/Notion0.

다음 하나: **새 승인 후 동일 상한 단일 DDS 스모크**(Ubuntu 신규기동≤1, ROS자식2, 1세션, 입력≤10, pacing .05초, 사례40초, 재시도0; CARLA/UAC/설치/시스템설정0). 현재는 오프라인 보완으로 종료하며 실제 환경은 다음 세션에서 확인한다.

---

## 2026-10-26 — M4 재개33 Phase 2 실행 진입점 차단 / DDS NOT_RUN

새 사용자 승인 후 Ubuntu-22.04 신규기동1회·Running 확인. Windows→WSL/bash/Python 전달 중 의도한 파일 대신 프로젝트 디렉터리가 Python에 전달돼 `__main__` 오류/exit1로 중단됐다. 정확한 인자 변형 단계 UNKNOWN. 실제 환경 import 검사·ROS 참여자식·DDS세션·요청 모두0/NOT_RUN. 재시도하지 않았다.

기존 foreground 유지 프로세스는 STOP LF를 정확히 수신해 exit0, 최종 WSL Stopped 및 소유 Windows PID24428/25816 잔존0. 운영 소스·시스템설정 변경0, CARLA/UAC/설치/commit/push/Notion0. 현재 승인 종료·재사용 차단. Phase1 고유39PASS/저장163재현/v1 329바이트 동일과 재개28 actual·재개19 실패 보존.

다음 하나: **Windows→WSL→bash/Python 인자 전달 경계 최소 수정·검증 계획**. 추가 WSL/DDS는 새 승인 대상. 실제 smoke PASS 전 A/B/C 확대 없음. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-33/PHASE2_RESULT.md`, `phase2-assessment.json`.

---

## 2026-10-26 — M4 재개33: 단일 Scenario DDS 감독기 Phase 1 PASS / Phase 2 승인 대기

CARLA 없는 단일 Scenario DDS 스모크 감독기를 구현했다. 신규 `scripts/check_m4_scenario_dds.py`는 새 Run/Session·source SHA·승인 단일사용 기록, 부모 소유 ROS 자식2개, 실제 request/reply HELLO→READY 준비 확인, 저장 정상입력 최대10개, 단일step/consume·Controller상태·원본명령/목표 대조, RTT/stream 간격 분리, 실패 latch·소유 정리·exit/잔존 판정을 제공한다. 실제 두 ROS 프로세스는 아직 실행하지 않았다.

- 기존 `scenario_dds.py`에는 optional startup hook(기본 None), 선택적 메모리 trace와 timeout deadline만 추가했다. Controller/ScenarioCoreBridge/codec/v1/direct/센서/WeatherGate/실제 적용 경로 불변. .2초 기준·.05초 감시 유지, 실제 감지 지연을 별도로 기록한다.
- 기존DDS24+최종신규15 = 고유 관련 **39 PASS**(tests-01 36PASS, tests-05 최종신규15PASS, exit0). child 진입점 대역 검사에서 timeline role 중복 TypeError 1FAIL을 발견해 dictionary 병합으로 수정했다. tests-03 실패 원본 보존; tests-04/05 신규15PASS. 대역 child 연결은 같은 프로세스의 thread2개이며 실제 DDS가 아니다.
- 저장163입력: command/target/Controller상태 및 당시원본 일치, step/consume각1, v1 직렬화329표본 바이트 동일. 실제 새 차량 궤적/성능 결과 아님.
- **PHASE2_USER_APPROVAL_REQUIRED / ACTUAL_SCENARIO_DDS_NOT_RUN**. 현재 WSL·SR venv import는 NOT_VERIFIED. 승인 후 기존 시스템Python/SRvenv를 읽기 위주로 확인하고 설치 없이 검증 가능한 ROS 전용 프로세스를 선택한다. SR venv 불가를 CARLA 통합 PASS로 바꾸지 않는다.
- 요청할 새 범위: Ubuntu-22.04 신규기동≤1, ROS자식2, DDS1세션, 연속저장입력≤10, pacing .05초, 사례40초, 재시도0. CARLA/UAC/설치/시스템설정/차량적용0. A/B/C 전체 계획으로 자동 확대하지 않는다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-33/README.md`, `PLAN.md`, tests-01~05, `saved-evidence-01.json`, `phase1-assessment.json`, `preservation-check.json`, `diffs/`. V1·과거V2·재개28actual·재개30체크포인트·기존미커밋 보존. HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13, commit/push/Notion0. 재개19 NOT_PASSED/재개28 직접FOLLOW PASS·163readback/timeout·Unreal OPEN/M4미완료 유지.

다음 하나: **새 Phase 2 승인을 받은 뒤에만 WSL 환경 확인과 단일 Scenario DDS 스모크 시험**. 승인 전 WSL/실제ROS2/DDS/CARLA/추론/UAC0.

---

## 2026-10-26 — M4 재개32: Scenario rclpy Adapter 오프라인 준비 / 실제 DDS NOT_RUN

기존 Scenario codec·RequestTracker·단일 ScenarioCoreEndpoint를 rclpy/Humble의 std_msgs/String 전송 경계에 연결할 최소 Adapter를 구현했다. 신규 `scenario_dds.py`(SteadyGuard/ScenarioRosIO/ScenarioDdsPeer/ScenarioDdsCore), `scenario_ros2_node.py`(create_scenario_io/load_scenario_dds_core), 신규 검사. 기존 `scenario_session.py`는 새 peer의 **명시적 API 대역만** offline_remote로 허용하며 실제 peer는 거부한다. direct/runtime/launcher·기존 코어/센서/Weather/codec 변경0.

- QoS RELIABLE/KEEP_LAST1/VOLATILE, binding SHA namespace, 앱 TX/RX 각각1개. callback은 enqueue만 하며 core 계산·응답 대기를 실행하지 않는다. single core/consume1, fallback0. 실제 publish를 전용 I/O thread에 격리하고 ROS clock/Executor와 독립인 monotonic guard가 .05초 주기로 기존 **.2초** 기준을 감시한다.
- 첫 통합 **106 PASS/exit0**(기존85+신규21). 측정 시작점에 codec 시간을 포함하고 worker 종료 요청을 peer node 파괴보다 앞에 둔 후, 신규3개 포함 **최종 신규24 PASS/FAIL0/ERROR0/SKIP0/exit0**. 고유 관련85+24=109개이며 전체 프로젝트 회귀 아님. 콜백/publish 점유 중 독립 guard가 최종 대역에서 .25초에 timeout을 기록했다. .2초 내 차량 제동 보장 아님.
- 새 ROS API 대역 경유 저장163입력 재계산: 각 observe/Controller.step/consume1, direct/당시 command·target 및 direct/remote 전체 Controller 상태 동일. selection82+재사용81, Scenario 왕복163, v1 직렬화329표본 바이트 동일. 모의 RTT를 실제 DDS 성능으로 사용하지 않는다.
- WSL 기동0·실제 rclpy/DDS0. 저장 설치기록상 Humble rclpy3.3.22/FastDDS2.6.12/UbuntuPython3.10.12, 이번 Windows검사3.12.14 및 Python3.10 구문 검사만 수행. 현재 WSL·SR venv rclpy import는 NOT_VERIFIED/NOT_RUN. 새 설치0, interface package 추가 불필요(std_msgs 재사용).
- 실제 A 정상163/B 과거162간격/C13장애 계획 확정: 최대15세션/30 ROS자식, 동시2,40초/사례, 자동재시도0, WSL유지20분 상한, 소유 프로세스만 정리. **계획은 새 실행 승인이 아니다.** 다음 승인에서 환경 사전확인 및 작은 A/B/C 감독 드라이버 연결 후 실제 DDS를 검증한다. 기존 일반ThinCore용 check_m4_dds.py를 Scenario 시험으로 그대로 실행하지 않는다.

판정: **OFFLINE_ADAPTER_READY / DDS_PLAN_READY / ACTUAL_DDS_NOT_RUN / CARLA_INTEGRATION_BLOCKED**. 실제 SR의 최종 actuation 직전 guard 확인/감시→제동 전달시간, .2초 stream과 과거 .234596751초 간격 충돌, 프로세스/SDK scheduling은 미검증이다. 정상 pacing 통신 PASS만으로 차량시험 준비 PASS를 선언하지 않는다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-32/README.md`, `DDS_TEST_PLAN.md`, `environment-evidence.json`, `tests-01/02.json/txt`, `fault-evidence-02.json`, `saved-evidence-02.json`, `preservation-check.json`, source diffs. 변경 전27파일·기존미커밋20개 보존, V1/과거V2/재개28·31·과거DDS290개 근거 및 재개30 주요4SHA 대조, 전체백업 재복사0. HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 유지.

CARLA/Client/RPC/SR actual/WSL·실제ROS2·DDS/모델추론/차량적용/UAC/설치·시스템변경/commit/push/Notion0. 재개19 NOT_PASSED, 재개28 직접FOLLOW PASS/163readback, 과거 timeout/Unreal OPEN 및 M4전체미완료 유지. 다음 하나: **별도 승인 범위의 CARLA 없는 실제 Scenario DDS 시험 환경·감독기 확인과 A/B/C 통신검증**.

---

## 2026-10-26 — M4 재개31: 단일 Scenario backend·실패제동 오프라인 PASS

기존 `ScenarioCoreBridge` 한 개를 사용하는 **명시적 offline_remote backend**를 구현했다. 기본 direct 경로는 유지하며 실제 runtime/launcher에 remote 실행 옵션을 열지 않았다. RequestTracker가 Run/Session/World/Ego/config/Request ID·frame/time·상태를 확인하고 미결1개/단일 소비/오류 latch를 유지한다. 일반 ThinCore 사용0, 자동 direct fallback/재개0.

- 신규 `scenario_backend.py`(RequestTracker/ScenarioCoreEndpoint/OfflineScenarioBackend), `scenario_worker.py`(OwnedScenarioWorker), 신규 `test_scenario_backend.py`. 기존 `scenario_session.py`의 선택·실패제동·정리 연결만 수정. codec/Controller/Actuation/Weather/인지·센서·runtime/설정 변경0.
- **최종85 PASS/FAIL0/ERROR0/SKIP0/exit0**: 신규43+관련42. 발행/응답 소실·중복·역행·오식별·ABORTED·worker 종료·timeout, 단일 step/apply·원복 책임 확인. 실제 기존 ProposalLoop/Actuation의 명시적 대역에서 frame29 제동 요청과 frame30 readback을 분리 검증. 오류 후 정상 재가속0.
- 재개28 저장163입력을 실제 코어에서 재계산: direct/remote command·target·Controller 상태 및 당시 command/target 동일. 각 요청 observe1/Controller.step1/consume1. 새 selection82+원본 재사용81, Scenario 왕복163 및 v1 직렬화329표본의 바이트 동일. 최초 비교검사의 tuple/list 표현 오류는 기록 보존 후 정규화 비교로 수정했으며 코어/평가 기준 변경0.
- 요청대기·stream 감시는 receiver-local monotonic **.2초**. simulation 정지 중 .200001초 timeout 대역 확인, 유한 대기·no auto resume. 저장 .234596751초 간격은 STREAM_TIMEOUT. 163재계산의 wall 간격은 합성 .05초이며 실제 DDS 지연 PASS가 아니다.
- 소유 worker 핸들·세션·readiness·exit0/비영/timeout·중복 정리·타소유 보존을 대역 확인. 실제 프로세스·DDS·steady timer 연결/지연 예산은 **NOT_RUN/미검증**. 기존 일반 ROS Node의 clock 미지정 timer는 미수정이며 새 Scenario 연결에 그대로 재사용하지 않는다.

판정: SCENARIO_BACKEND_OFFLINE / SINGLE_CORE_STEP / REQUEST_REPLY_CORRELATION / FAIL_BRAKE_OFFLINE / STEADY_WATCHDOG_OFFLINE / WORKER_LIFECYCLE_OFFLINE / DIRECT_PATH_REGRESSION = **PASS(오프라인)**. ACTUAL_DDS / ACTUAL_CARLA_INTEGRATION = **NOT_RUN**.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-31/README.md`, `PLAN.md`, `before.json`, `tests-03.json/txt`, `fault-evidence-03.json`, `saved-evidence-01/02/03.json`, `preservation-check.json`. V1/과거V2/미커밋/재개30 체크포인트970파일/기존evidence802개 보존 대조. HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 유지.

CARLA/Client/RPC/SR actual/WSL·ROS2·DDS/실제worker/추론/UAC/시스템변경/차량적용/commit/push/Notion0. 실제 Run ID·승인 생성0. 재개28 직접 FOLLOW/163readback 실제PASS와 재개19 NOT_PASSED, 과거 timeout/Unreal OPEN, M4전체미완료 유지.

다음 하나: **실제 DDS 프로세스·환경 및 지연 예산 검증 범위 결정**. steady timer/통신 hook의 유한성, SR venv/rclpy, 단일 endpoint 설정, .2초 stream/왕복 지연, worker 준비·종료 예산을 먼저 정한다. 실제 실행은 새로운 별도 승인 이후 진행한다.

---

## 2026-10-26 — M4 재개30: 독립 로컬 체크포인트 PASS / Scenario codec 오프라인 구현

기존 성공 경로를 수정하기 전에 **970파일·332,441,379bytes**를 `results/analysis/2026-10-12-m4-system-integration/resume-30/checkpoint/files/`에 실제 일반 파일로 복사하고 SHA256 전수 대조·복원용 사본 읽기를 확인했다. 기존 미반영14개 및 Git 제외802개(328,929,167bytes)를 포함하며 이전802목록 대비 추가/누락/크기차이0. V1 519,340bytes/SHA fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94 보존. 같은 로컬 저장장치의 사본이며 GitHub/외부 백업은 아니다.

- 운영 수정은 **src/autonomy/ros2_contract.py 하나**. 기존v1을 유지하고 `autonomy.scenario.v1`의 ScenarioBinding/Request/Reply와 encode/decode, `scenario_reply_from_core`를 추가. Run/Session/World/Ego/config/request ID·clock, EgoEstimate4 origins·전체 LeadSelection, 기존 core command/detail을 검증·보존한다. 응답은 항상 applied=false/actuation_enabled=false/command_is_proposal=true다.
- 현재 계약은 READY+유효 on-route sensed lead의 요청만 허용한다. INVALID/STALE/누락/absence를 정상 요청으로 만들지 않는다. 거부 시 실제 제동 연결은 아직 없다. 응답 RUNNING/ABORTED와 validity·사유·명령을 구별한다. source/frame/time·NaN/Infinity·누락/추가필드·타입·식별/상관관계·명령 범위/정지모순을 검사한다.
- 신규15+기존v1/Thin16+direct core관련3 = **최종34 PASS/FAIL0/ERROR0/SKIP0/exit0**. 첫33검사는19PASS/14ERROR였으며 기존 asdict의 Enum/tuple 표현을 코덱에서 JSON으로 정규화해 해결했다. 원본 실패·수정 로그 보존. 기존 core/Controller/안전 기준 변경0.
- 재개28 저장163개 요청·응답 전체 왕복 동일. producer selection82+stride2 원본재사용81의 모든근거 보존. direct와 codec 경유 기존코어의 명령/target/PI 동일, 당시 저장 command/target163개와도 차이0. **저장입력 재계산이지 새 actual이 아니다.** v1 329표본의 직렬화 바이트가 변경 전 사본과 동일.
- 중복/역행/late reply 추적·단일remote backend·SR 응답 감시/실패제동·steady-clock watchdog·ROS worker cleanup은 **NEXT_STEP 미구현**. 코덱의 correlation 검사는 현재 요청 대조이며 replay 방지가 아니다. .2초 watchdog/2초 추론 제한 및 timer clock 위험을 그대로 유지한다.

근거·필드표·매핑·diff·검사·보존: `results/analysis/2026-10-12-m4-system-integration/resume-30/README.md`, `checkpoint-manifest.json`, `tests-01/02/03.json/txt`, `saved-evidence-02.json`, `preservation-check.json`. 운영 변경파일 외에 신규 테스트 `tests/test_ros2_scenario_contract.py` 및 문서/분석만 추가했다. 기존14개 미커밋 및 V1/과거V2/actual 보존, HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13` 유지, commit/push/Notion0.

CARLA/Client/RPC/SR actual/WSL기동/실제ROS2·DDS/새추론/UAC/시스템변경/차량명령적용0. 재개28 직접FOLLOW163/163 PASS와 재개19 NOT_PASSED, 과거timeout/Unreal OPEN 및 M4전체미완료 유지. 다음 별도 승인 작업 하나: **기존 ScenarioCoreBridge 단일 backend + SR 요청추적·응답감시·로컬 실패제동·worker 정리의 오프라인 연결**. 실제 통합시험 승인 아님.

---

## 2026-10-26 — M4 재개29 설계 재검토: 자체 ROS2 단일 코어 / 실제 통합 NOT_READY

기존 SR tick·센서·최종 ScenarioActuation을 유지하고 DDS를 통해 기존 ScenarioCoreBridge 한 개만 호출하는 최소안을 확정했다. 일반 ThinCore의 기본20km/h·차량기하·입력계약은 재개28과 달라 직접 대체하지 않는다. 새 scenario request/reply codec, 단일 backend 선택, SR 응답 감시·실패제동, 소유 ROS worker 정리가 필요한 **향후 구현**이다. 첫 수정 파일은 `src/autonomy/ros2_contract.py`.

- 공식 CARLA ROS Bridge의 passive/synchronous_mode/wait-for-control은 우리 자체 Node에서 읽지 않는다. passive는 tick을 맡지 않는 설정이지 apply_control 금지가 아니다. 공식 Bridge 추가 대신 자체 rclpy 경계를 선택. 프로젝트/저장 패키지 근거에서 공식 Bridge 사용은 발견되지 않았으나 현재 WSL 설치·실행은 NOT_VERIFIED(WSL 미기동, Windows CIM 조회 접근불가를 부재로 해석하지 않음).
- `use_sim_time`은 일반 rclpy Node에도 적용된다. 현재 watchdog create_timer는 clock 미지정이라 /clock 정지 시 callback이 멈출 조건부 위험이 있다. **steady clock 감시 분리**가 다음 구현 선행조건이며 이번 미수정. 자체 JSON SimulationClock은 ROS /clock과 다르다. .2초 감시/.05초 timer·센서 freshness·추론2초는 완화하지 않음.
- 저장 SR 처리간격 .2초 초과9개/최대.234596751s는 기존 제약으로 유지. DDS 지연 실측이 아니며, 새 경로의 실제 예산 검증 전 차량시험은 차단. 감지시각과 실제 제동/readback 시각을 구분한다.
- 이번 집중 **7 PASS / FAIL0 / ERROR0 / SKIP0 / exit0**(기존계약4+특성3). clock 미지정 확인은 위험 식별이지 해결 PASS가 아니다. 기존29의30PASS와 DDS5사례/출력32개는 과거 근거 그대로 보존. 새 통합·DDS actual은 NOT_RUN.
- 체크포인트: 시작 시 미반영14파일(코드/테스트8+문서6). 재개23~28 분석/raw 목록 **802파일·328,929,167bytes, tracked0/ignored802**. 대용량 raw와 Git 문서/소스 대상을 분리한 목록만 작성했으며 백업/commit/push 없음.

상세 코드 호출도·소유권/메시지/시간 계약·공식 출처·검증계획: `results/analysis/2026-10-12-m4-system-integration/resume-29/review-2026-10-26/README.md`. 체크포인트: 같은 폴더 `CHECKPOINT_TARGETS.md`, 파일별 metadata `checkpoint-inventory.json`. 재개28 직접 FOLLOW163/163 및 전체원복 PASS, 재개19 NOT_PASSED/64readbackPASS, 과거분류원인/timeout/Unreal OPEN, M4전체미완료 유지.

운영소스/설정/기존테스트 변경0. CARLA/RPC/SR actual/WSL·ROS2기동/새추론/UAC/시스템변경/commit/push/Notion0. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`·V1·과거V2/기존29/actual/미커밋 보존. 다음 별도 승인 작업은 **scenario codec과 단일 코어·로컬 통신실패제동의 오프라인 구현**이며 실제 실행 승인이 아니다.

---

## 2026-10-14 — M4 재개29: ROS2–SR 소유권 사전검토 완료 / 통합 actual NOT_READY

이번은 오프라인 설계 검토만 수행했다. **B안(센서 입력 DDS 왕복 → 단일 기존 ScenarioCoreBridge → 기존 ScenarioActuation)을 다음 구현 대상으로 선택**했다. 운영 통합 코드는 아직 구현하지 않았다. 재개28 직접 센서 FOLLOW 단일 actual PASS(정상163/163 readback)와 기존 합성입력 DDS5사례 PASS(정상24/24·출력32개)는 서로 다른 근거이며 ROS2–CARLA 통합 PASS가 아니다.

- 현재 thin과 SR은 별도의 Controller를 소유한다. thin 기본 요청20km/h·기하2.85m/.70rad와 재개28 요청10km/h·MKZ2.86046875m/1.2217303432379762rad가 다르고, thin에는 기존 SensorFollowControl 경로/종점·LeadSelection 근거가 없다. 기존 thin을 그대로 차량에 연결하지 않는다.
- v1 메시지에는 session/frame/time/source/validity와 WorldState/target/command가 있지만 World·ego 식별, 원격요청 correlation, EgoEstimate4 origins·LeadSelection evidence 및 원자적 reply가 없다. SR 측 DDS 응답 watchdog·단일 remote backend·소유 worker 정리도 MISSING. 기존 v1과 직접 경로는 보존하고 scenario 전용 경계를 제안했다.
- **시간 제약 확인:** 재개28 저장 정상163개에서 연속 lead 검증 시작 간격 최대0.234596751s, .2초 초과9개(162구간). simulation 간격은 .05s다. 이는 DDS 실측이 아니다. 해당 저장 간격을 기존 MessageBridge의 wall-time 입력에 넣으면 .2초 watchdog이 MISSING_OR_TIMEOUT으로 정지 고정됨을 대역 확인했다. 감시기·센서 freshness·추론2초를 완화하지 않는다. 새 통신경로의 지연예산 실증 전 actual은 차단한다.
- 기존 관련27 + 이번 계약/설정/지연 특성확인3 = **30 PASS, FAIL0/ERROR0/SKIP0/exit0**. CARLA·실제 ROS2 import를 금지한 Windows 순수 Python/명시적 대역 검사다. 통합 코드 검증이나 새 DDS actual이 아니다.
- 운영 소스/설정/기존 테스트 변경0. CARLA/Client/RPC/WSL/ROS2/DDS/SR/새 추론/UAC/시스템변경/commit/push/Notion0. V1·과거V2·실제 원본·미커밋 보존. HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 유지.

다음 하나: 별도 승인 후 **B안의 CARLA 비의존 request/reply·단일 코어 backend와 SR 로컬 실패제동 연결을 오프라인 구현**한다. 저장163명령 보존·중복step/apply 차단·0.2초 초과중단·no-auto-resume·cleanup을 확인한 다음에만 별도 DDS/실제시험을 검토한다. SR venv의 rclpy 결합과 실제 전체 처리주기 예산은 NOT_VERIFIED다. 신규 actual 승인/Run ID 생성 없음.

상세 소유권표·message gap·timeout·장애표·파일별 변경안·검사계획: `results/analysis/2026-10-12-m4-system-integration/resume-29/README.md`. 근거 `source-symbols.json`, `timing-evidence.json`, `offline-checks.json/txt`, `preservation-check.json`.

재개19 NOT_PASSED/64readbackPASS, 재개20 분류소실CONFIRMED·원인UNKNOWN, 재개21 날씨UNKNOWN, 재개28단일PASS·18초만료actual미실시, RGBtimeout/Unreal근본원인OPEN·M4전체미완료 유지.

---

## 2026-10-14 — M4 재개28: ClearNoon 정상 FOLLOW 단일 actual PASS / 전체 원복 PASS

새 승인 **m4-resume28**, Run **m4sr-20261014-town02-clearnoon-follow-28**에서 정상 FOLLOW1회, 서버1회, WSL기동1회, UAC Apply1/Restore1, 자동재시도0을 수행했다. 관찰 준비 답변과 자동검토 차단 후 직접 실행 승인 답변을 새로 받았으며 과거 승인/예산을 재사용하지 않았다. 최초 자동검토 거절은 프로세스 시작 전이므로 실제 실행0회였다.

- 승인/dispatch 최소 수정: scenario_runtime의 등록ID/새Run/동일World/FOLLOW 고정조건, invoke_m4_scenario_session의 전용예산·단일서버·단일runtime 연결. 미등록ID legacy fallback 차단. 기존 등록경로/BRAKE_ONLY·코어/모델/센서/기준 유지. Python 최종 **60 PASS/FAIL0/ERROR0/SKIP0/exit0**, PS14금지변경거부·예산2가드·파서5·원복finally·자식종료4대역PASS. 초기PS 테스트 오류2건/수정 로그 보존.
- Network Plan PASS: Windows172.29.80.1/20↔Ubuntu172.29.86.81/20 NAT·경로일치. 초기Town02, A~E World **17474855519469859596** 동일, load/reload0. M3 ClearNoon14필드 적용1회·목표readback355회·초기복원1회PASS. 공식SR환경 완료 후 센서/FOLLOW/정상명령 전 gate 유지.
- ActorPreparation 총1.300000019s/안정1.000000015s PASS. GNSS/IMU/RGB/Radar 각166callback, 실제추론82회·첫/최대1.453432720s≤2s, 저장RGB warmup0.
- 정상 명령 **163/163 readback PASS = CRUISE40+FOLLOW123**, 정상센서origin4/유효lead 유지163개. 기존 stride2의 새추론82+원본재사용81이며 새추론으로 합산하지 않음. 최대age .050000001s. 선택label car161/truck2, 최저선택confidence .164205536, 최소Radar지원29점. raw suitcase26개(선택bbox IoU≥.5인22개/20추론frame, 최고 .129106134)는 남아있었으므로 오분류 해결/조명 인과를 주장하지 않음.
- FOLLOW_ACTIVE112727/sim265.169831→정상정지후보112890/sim273.319831, **8.150000121s**, 최종제동readback112891. 초기GTgap9.997270927m, 정상접근 **6.841645968m**, 마지막 정상GTgap **3.155048609m**, 최종제동확인GTgap **3.150138807m**. GT/센서최고8.736362624/8.704470566km/h.
- 정지21표본 **1.000000015s** 연속유지, 그 구간 센서/GT최대 .177311354/.184770796m/s≤.2, 마지막 정상 .078130333/.076833831m/s. 최종제동후GT .000736416m/s. 충돌0/GT veto0/abort0/readback오류0. 정상정지이지18초만료가 아니며 **18초만료actual은 NOT_EXERCISED** 유지.
- 프로젝트센서/worker→SR→등록friction단일destroy, 신규잔존0·초기/최종Actor111개 ID/type일치. settings/초기weather/view복원PASS, view오차0. worker/runtime/서버/감독exit0·강제종료0·프로세스/포트0. 서버PID3744, worker484, runtime456.
- ApplyPID14564 exit0, RestorePID22760 exit0, 독립 readback에서 기존2규칙 Active/Persistent4건 before일치·앱WER없음. WSL유지PID408/Linux306 LF STOP/exit0, 즉시Running기록 보존 후05:25:13UTC 목록에서Stopped·유지프로세스잔존0 확인. 추가UAC/WSL기동/시험 없음.

독립 종료 증거를 기존 finalize_result에 결합한 새 raw/final-result.json과 분석/final-assessment.json **PASS**. runtime의 당시 pending_evaluation 원본은 외부종료미확인 값 그대로 보존했다. **단일 정지선행차 SR–센서–코어 FOLLOW 기능 PASS이며 ROS2는 이번 제어경로에 없고 M4전체 미완료**다. 재개19 NOT_PASSED/64readbackPASS, 과거날씨UNKNOWN·분류소실CONFIRMED/근본원인UNKNOWN·timeout/Unreal OPEN·재개26최초Restore실패/후속복구PASS를 소급변경하지 않음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-28/README.md`, `final-assessment.json`, `actual-assessment.json`, `weather-comparison.json`, `recognition-continuity.json`, `actual-evidence-sha256.json`, `preservation-check.json`; 새raw `results/m4/m4sr-20261014-town02-clearnoon-follow-28/`와 -checks/-server. V1원문·과거V2·실제원본/덤프·기존미커밋/HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 보존, commit/push/Notion0.

다음 하나: 이번 제한된 PASS를 기준으로 **ROS2 thin wrapper와 SR 사이의 입력/명령·tick·timeout 소유권 사전검토**를 제안한다. 이번에는 추가구현/실행 없이 종료하며 별도 지시를 기다린다.

---

## 2026-10-14 — M4 재개27: ClearNoon 정상 FOLLOW 오프라인 사전검토 / BLOCKED

**현재 코드로 새 승인 ID의 정상 FOLLOW를 바로 실행할 준비는 미완료다.** 핵심 WeatherGate·센서·안전제동·명령 readback·FOLLOW_ACTIVE 기준18초 경계는 집중 오프라인 **45 PASS / FAIL0 / ERROR0 / SKIP0 / exit0**, PowerShell 순수 dispatch 선택2건 확인(exit0). 운영 소스·설정 변경0.

- 차단 원인: `scenario_runtime.same_world_session/validate_approval` 및 `invoke_m4_scenario_session.ps1`에서 새 FOLLOW 승인 ID가 동일 World·저장 RGB warmup0·서버1회 전용 예산에 연결되지 않았다. 메모리 대역의 미등록 ID는 일반 검증 후 legacy warmup10 분기/공용 예산을 선택한다. 실제 execute는 호출하지 않았다. 기존 영수증·준비·경로 보호가 모두 우회된다는 뜻은 아니다.
- 재개19 ID/예산 재사용 또는 재개23/26 BRAKE_ONLY를 FOLLOW로 바꾸지 않는다. 다음 새 승인 후 새 ID/Run ID의 엄격한 FOLLOW 조건·전용 예산 및 상위 준비/복원 호출을 최소 연결하고 오프라인 검증해야 한다. 이번에 실제 Run ID/승인 영수증 생성0.
- 재개19 정상 명령 **CRUISE40+FOLLOW24=64/64 readback PASS**, 최종 제동 PASS, 3.20초 인지 소실/전체 FOLLOW NOT_PASSED 유지. 재개26 ClearNoon14·BRAKE_ONLY·Actor/동일 World·서버·WSL PASS와 별도 승인 Windows 복구 PASS는 정상 FOLLOW/오분류 해결을 증명하지 않는다. 18초 종료 actual은 미검증.
- 기존 Restore 유지: 해당 실행 before.json/소유 변경만 원복, 검증된 독립 `-File` 자식의 Process.ExitCode 수집, UAC 실패 시 자동재요청 없음, 독립 readback 필수. 재개26 최초 UAC 취소/Restore FAIL 원본과 별도 복구 성공을 분리 보존. 다음 새 전체 실행 호출에 이 반환값 수집 패턴을 연결한다.
- 읽기 조회: Ubuntu Stopped(exit0), CARLA 프로세스/관련 TCP 연결0, 앱별 WER 키 없음, 기존 TCP/UDP Active/Persistent4건의 원복 상태 유지. WSL 기동 금지로 현재 Ubuntu IP/Plan은 재실행하지 않았으며 다음 승인 후 다시 확인한다. 처음 제한 환경의 조회 접근거부와 이후 호스트 읽기 조회 성공을 모두 보존했다.
- 이번 CARLA·Client/RPC·WSL기동·UAC·SR실행·새추론·주행·시스템변경·Git commit/push·Notion 모두0. V1·과거V2·실제 원본·기존 미커밋 운영 변경·HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 유지.

다음 하나: 별도 승인에서 새 FOLLOW dispatch 최소 연결 및 검사 후 **서버1/주행1/재시도0** 단일 시험. Town02/동일World/load·reload0/dt.05/ClearNoon14/warmup0, 초기gap10±.5m·요청10km/h·목표gap3m·접근≥1m·최종GT2.5–4.5m·gap<2m 중단·센서/GT≤.2m/s 연속1초·lead준비2초·FOLLOW_ACTIVE18초를 유지한다. 정상정지·안전중단·timeout과 모든 정리/원복을 별도 판정한다. 실제 실행 승인은 아직 없다.

근거/상세: `results/analysis/2026-10-12-m4-system-integration/resume-27/README.md`, `assessment.json`, `python-tests.log`, `python-dispatch-finding.json`, `powershell-dispatch-finding.json`, `current-readonly-state-host.json`, `preservation-check.json`. 재개20 분류소실 원인 미확정, 재개21 과거 주행날씨 UNKNOWN, timeout/Unreal 근본원인 OPEN, M4 전체 미완료 유지.

---

## 2026-10-14 — M4 재개26 후속: 별도 승인 Windows 원복 완료 / 최신 종료 상태 PASS

사용자의 새 답변 **“원복 전용 UAC 1회 승인”**에 따라 기존 백업으로 원복만 수행했다. 원복 프로세스 PID18240, 시작 **13:51:53 KST**→종료 **13:52:10 KST**, UAC 승인/실제 자식 **exit0**. 13:52:34 KST 독립 readback에서 **Windows 원복 PASS**를 확인했다.

- 기존 scripts/prepare_m4_diagnostics.ps1의 Restore와 재개26 diagnostics-settings/before.json을 그대로 사용. 새 승인ID resume26-restore-recovery-01, 새 UAC 요청1회, 자동재시도0. 기존 실패 영수증을 덮어쓰지 않고 restore-recovery-01/에 요청·PID·종료코드를 분리 기록.
- TCP/UDP 기존2규칙 각각 **PersistentStore/ActiveStore 총4건 모두 초기 백업과 일치**. 주소·포트 Any, EdgeTraversalPolicy DeferToUser 및 기존 Enabled/Public/Inbound/Allow/실행파일·프로토콜 보존. 앱별 LocalDumps/CarlaUE4-Win64-Shipping.exe WER 키 없음. 덤프 폴더·기존 원본 보존.
- 이번 추가 작업에서 CARLA서버·Client/RPC·WSL기동·Plan·시나리오·추론·주행·Apply **모두0회**. WSL은 목록만 조회했고 Ubuntu Stopped. CARLA 프로세스0·관련포트0·원복 자식 잔존0.
- 재개26 당시 WINDOWS_RESTORE FAIL / OVERALL_RESULT FAIL 및 UAC_OR_LAUNCH_FAILED 원본은 그대로 유지한다. **이번 별도 승인 복구 이후 최신 WINDOWS_RESTORE PASS / OVERALL_RESULT PASS**는 기존 ClearNoon BRAKE_ONLY 실제 결과와 이번 원복 완료를 결합한 제한된 종료 판정이다. 이전 취소를 성공으로 소급 변경하지 않는다. 누적 Restore 요청은 취소1 + 새승인성공1 =2회이며 서버/시나리오는 기존1회 그대로다.
- 운영 코드·설정·안전기준 변경0, V1/과거V2/실제 원본·기존 미커밋·HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 보존, commit/push/Notion0. 문서 상단에 이번 결과만 추가. 기존 원복 스크립트를 독립 프로세스로 실행해 Process.ExitCode를 직접 수집했으며 미정의 LASTEXITCODE에 의존하지 않았다.

**현재 남은 Windows 원복 작업 없음.** 다음 하나는 사용자 별도 승인 이후 ClearNoon 정상 FOLLOW 단일 시험 검토다. 이번에는 추가 실행하지 않는다. 정상 FOLLOW NOT_RUN(이번 진단)/재개19 NOT_PASSED, 재개20 분류소실·재개21 과거 주행날씨UNKNOWN·RGB timeout/Unreal 근본원인OPEN 및 M4 전체 미완료는 유지한다.

근거: results/analysis/2026-10-12-m4-system-integration/resume-26/restore-recovery-01/final-assessment.json, 같은 폴더 authorization.json, uac-request-consumed.json, admin-restore-result.json, final-readonly-state.json, preservation-check.json; 원복 영수증 resume-26/diagnostics-settings/restored.json, 독립 조회 resume-26/restored-readback.json. 아래 기록은 이번 원복 이전의 당시 결과이며 원문을 보존한다.

---

## 2026-10-14 — M4 재개26: ClearNoon BRAKE_ONLY actual PASS / Windows 원복 UAC 취소로 전체 FAIL

**WSL 보조 프로세스의 LF STOP 실제 exit0을 확인한 뒤 CARLA에서 ClearNoon 14필드 적용·유지 및 초기 날씨 복원을 확인했다. 무가속 실제 진단은 PASS이나, 종료 후 Windows Restore UAC 요청에 OS가 취소 오류를 반환하여 방화벽·WER가 남아 있다. 전체 절차는 FAIL이며 원복 완료로 표시하지 않는다.**

Run ID: `m4sr-20261014-town02-clearnoon-brake-only-26`, 승인 ID `m4-resume26`. 새 사용자 지시 SHA256 `1ec6288e2a04b32ade50a7753048f51ec6ddfe4690b04c22213a0693cfb11b22` 및 이번 화면 관찰 준비 응답으로 연결. 과거 승인/영수증 재사용0.

| 판정 | 결과 |
|---|---|
| NETWORK_PREFLIGHT | PASS |
| WSL_STOP_PROTOCOL | PASS |
| WINDOWS_APPLY | PASS |
| ACTUAL_CLEARNOON_READBACK | PASS |
| WEATHER_MAINTAINED | PASS |
| BRAKE_ONLY_SAFETY | PASS |
| SENSOR_READINESS | PASS |
| INITIAL_WEATHER_RESTORED | PASS |
| SAME_WORLD_RESTORED | PASS |
| ACTOR_CLEANUP | PASS |
| SERVER_EXIT | PASS |
| WSL_FINAL_EXIT | PASS |
| WINDOWS_RESTORE | FAIL |
| OVERALL_RESULT | FAIL |

네트워크/Plan1회PASS. LF 보조exit0/잔존0 후 실제서버1회·BRAKE_ONLY1회·워밍업0·FOLLOW0·양의throttle0. ClearNoon 공식 적용1회, 30회×14필드 readback 오차≤1e-5; 초기14필드 복원PASS. A~E World ID11001979865648624068, Town02 유지/load·reload0. 안정화1.30초/연속1초, GNSS·IMU·RGB·Radar 각각2callback, 첫실제추론1.384219492초. fullbrake readback29/29, 충돌0. 신규Actor잔존0/초기111개보존/friction1회destroy, worker·서버exit0. 본WSL유지프로세스 LF STOPexit0/최종UbuntuStopped/잔존0.

**미해결 원복:** Apply1회exit0/실제적용PASS 후 Restore1회는 OS 취소오류(UAC_OR_LAUNCH_FAILED, 자식exit미관측/상위1). 사용자의 직접취소·표시여부는 미확정. 현재 기존CARLA두규칙은 주소172.29.80.1↔172.29.86.81/ports2000–2002/EdgeBlock, 앱WER DumpType1/Count2가 남음. 자동재요청0. 원복 전용 추가UAC 승인 질문은 대기 중이며, 시험재실행 없이 기존 `resume-26/diagnostics-settings/before.json`으로 복원해야 한다. 전체절차FAIL은 날씨·센서·네트워크FAIL이 아니다.


### 수정·검사·보존·다음 하나

운영 변경은 `scenario_runtime.py`의 `validate_approval`/`same_world_session` 및 `invoke_m4_scenario_session.ps1` 승인·예산 분기에 이번 승인ID/정확한 Run ID를 추가한 것뿐. 새 `tests/test_scenario_resume26.py`3개 + 기존 재개24 4개 + 재개22 15개 = **Python22 PASS/exit0**. PowerShell 실제 분기의 오프라인 대역은 잘못된22입력 거부·두 번째 서버 차단·M4Town02 INI 선택 PASS. 실행 중 소스·계수·센서·모델·WeatherGate·공식SR·원본XOSC 변경0.

V1 519,340bytes/SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94`, 재개19 actual194파일·기존 충돌 원본/사본6쌍 유지. 과거V2/상태/보고서 본문은 바이트 그대로 뒤에 보존. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`, 기존 미커밋 변경 유지, commit/push/Notion0.

재개25 실제exit4, 재개19 FOLLOW NOT_PASSED/readback64/64 PASS, 재개20 분류소실 CONFIRMED/원인UNKNOWN, 재개21 과거주행날씨UNKNOWN, 재개22 offline63 PASS 및 재개23~25 원본 유지. RGB timeout·Unreal 근본원인OPEN, 정상 FOLLOW/18초 만료 actual 미검증, M4 전체 미완료. M3 속도제어PAUSED/C1~3FAIL/C4 actual미검증·환경B CLEAR NOT_READY 불변.

**지금 다음 하나는 Windows 원복만 완료하는 것**이다. 새 원복 전용 UAC 승인 또는 사용자의 대화형 관리자 PowerShell 실행이 필요하며, CARLA/WSL/Plan/추론/시험을 다시 시작하지 않는다. 원복 후에만 별도 승인하에 ClearNoon 정상 FOLLOW 단일 시험을 검토한다. 이번 actual 실행 예산은 종료됨.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-26/`의 `final-assessment.json`, `actual-assessment.json`, `weather-comparison.json`, `admin-apply-result.json`, `admin-restore-result.json`, `applied-readback.json`, `firewall-after.json`, `execution-closed.json`, `linux-exit.json`, `stop-request.json`, `final-readonly-state-corrected.json`. 실제 원본은 `results/m4/m4sr-20261014-town02-clearnoon-brake-only-26/` 및 같은 이름의 `-checks/`, `-server/`.

---

## 2026-10-14 — M4 재개25: 양쪽 주소·라우팅/읽기 전용 Plan PASS, 유지 프로세스 종료코드4 보존

**WSL 단일 기동 세션에서 Ubuntu 주소·라우팅을 확보하고 Windows와 대조했으며, 기존 읽기 전용 Plan 1회도 exit0/PASS했다. 네트워크 사전검사 PASS. 다만 유지 프로세스의 종료 요청 처리 오류(exit4)가 있어 전체 절차의 정상 종료를 PASS로 기록하지 않는다(절차 PARTIAL).**

### 실측 네트워크 및 Plan

- 시작 직전 Ubuntu-22.04 Stopped. 최초 WSL 호출에서 `python3 -u -B hold_session.py`가 Linux 조회 후 foreground(명령이 끝나지 않고 유지되는 실행)로 대기했다. 배포판 기동1회/유지 프로세스1개, 최대수명180초. 주소 수집 후·Plan 직전·직후 모두 Running, Windows 프로세스도 생존하여 Plan 내부의 WSL 명령이 실행 중인 배포판을 재사용했다. 자동재시도0.
- Windows: `vEthernet (WSL (Hyper-V firewall))`, ifIndex33, Up, **172.29.80.1/20**, 연결 경로 `172.29.80.0/20`, next hop `0.0.0.0`.
- Ubuntu: **eth0/UP, 172.29.86.81/20**. default via `172.29.80.1 dev eth0`; 직접 연결 경로 `172.29.80.0/20 dev eth0 src 172.29.86.81`; Windows 대상 route get도 `172.29.80.1 dev eth0 src 172.29.86.81`. 두 주소는 같은 /20 네트워크이며 과거 주소와 일치 CONFIRMED. 현재 주소 변경 없음 확인. 재개23·24 당시 미확인 기록을 소급 변경하지 않는다.
- `wslinfo --networking-mode` 실제값 **nat**. `ip -j -4 address show`, `ip -j -4 route show`, `ip -j -4 route get <실제 default gateway>` 및 mode 명령 모두 exit0. DNS 주소는 사용하지 않음.
- 기존 `prepare_m4_diagnostics.ps1 -Action Plan` **1회/PASS/exit0**, stderr 비어 있음. 실행 전체 인자는 `plan-invocation.json`, 반환 원문은 `plan.stdout.json`. 기존 예정 재개23 Run ID는 Plan의 출력 경로 표시에만 사용했고 새 actual 승인·관리자 준비 영수증을 생성하지 않았다.
- 기존 TCP/UDP 두 규칙: ActiveStore/PersistentStore 일치, Enabled/Public/Inbound/Allow, 주소·포트 Any/Edge DeferToUser인 원복 상태. 조회 전후 동일, 앱별 WER 키 없음. Plan의 `RulesAfter`는 **향후 변경안**이며 이번 적용 결과가 아니다. Assert-Network/IP 상수/방화벽 범위 변경0.

### 유지 프로세스 종료 결과와 최소 보완

- Windows WSL PID15596, 시작 `2026-10-14T04:10:48.8076940Z`; Linux PID304, 시작 `2026-10-14T04:10:52.105678+00:00`, 실제 유지 약7.2896초. Plan 종료 이후 부모가 STOP 요청을 보냈고 자식은 `UNEXPECTED_OWNER_MESSAGE`/**exit4**로 스스로 종료했다. 강제 kill·WSL shutdown0.
- 원인: 이번 분석용 PowerShell `WriteLine('STOP')`는 CRLF(13,10)를 보내지만 Linux는 정확한 `STOP\n`만 허용했다. 동일 송신 API를 사용한 Windows 오프라인 파이프 검사에서 `[83,84,79,80,13,10]` 재현. 원래 수신 바이트 자체는 미기록이나 exit4 분기와 송신 규약 불일치가 확인된다. WSL 충돌/주소 문제로 해석하지 않는다.
- 이번에 작성한 분석용 `check_network_once.ps1`만 `Write("STOP`n")`으로 최소 보완. 수정 전 실행 스크립트는 `check_network_once.executed.ps1`, `hold_session.executed.py`로 보존. 수정 후 파이프 검사 `[83,84,79,80,10]`/exit0. **수정 후 실제 WSL 재실행0/NOT_RUN**, 이번 실제 exit4는 PASS로 바꾸지 않음.
- 독립 최종 목록: Windows PID15596 없음, Ubuntu Stopped. 따라서 이번 Linux 유지 프로세스/Windows 래퍼 잔존 없음. 배포판 강제 종료 없음. 정상 종료코드 PASS와 잔존0을 구분한다.
- 원본 `network-result.json`의 자동 종합값 NETWORK_NOT_VERIFIED는 종료코드4 때문에 발생했다. 원문 보존 후 `final-assessment.json`에서 **주소/라우팅/Plan PASS**와 **유지 프로세스 정상 종료 FAIL**을 분리했다. 전체 정상 준비를 무조건 PASS로 표시하지 않는다.

### 실행 연결·보존·다음 단계

재개24 신규 승인 검증4개만 재실행하여 **4 PASS**, PowerShell 정확한 BRAKE_ONLY 분기/잘못된 입력22개 거부/두 번째 서버 차단/INI PASS. 기존23 PASS 근거 보존. BRAKE_ONLY/M4Town02/동일World/WeatherGate/저장RGB워밍업0/서버1/양의throttle0/FOLLOW0 연결 유지. 운영 소스·설정·기존 테스트 변경0.

CARLA 서버·Client/RPC·ScenarioRunner·추론·센서/Actor·tick·실제 주행·UAC Apply/Restore0, 네트워크·방화벽·WER 설정 변경0, commit/push/Notion0. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`와 기존 미커밋 작업 유지. V1·과거 V2·재개23/24 원본 해시 보존; 재개19~22 및 기존 actual 원본을 수정하지 않음. 대용량 원본 전체 재감사는 반복하지 않음.

**다음 하나:** 별도의 새 승인으로 ClearNoon 단일 actual 준비를 진행할 수 있는 네트워크·dispatch 근거는 확보됐다. 실행 당시 주소를 다시 확인하고, 지속 WSL 세션 및 LF 종료 보완을 사용한다. 유지 프로세스 수정의 실제 정상 종료는 아직 미검증이라는 제한을 이월한다. 이번에는 추가 환경 기동/Plan/actual을 하지 않는다. 실제 승인·Run ID/영수증 연결은 다음 새 승인 범위에서 확정하며 기존 재개23 승인으로 실행하지 않는다.

상세 근거: `results/analysis/2026-10-12-m4-system-integration/resume-25/`의 `linux-network.json`, `windows-network.json`, `address-comparison.json`, `state-*.json`, `plan-invocation.json`, `plan.stdout.json`, `plan-exit.json`, `linux-exit.json`, `holder-exit.json`, `final-readonly-state.json`, `stop-protocol-*.json`, `final-assessment.json`, `preservation-check.json`.

재개19 FOLLOW NOT_PASSED/readback64 PASS, 재개20 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN, 재개22 WeatherGate offline PASS/actual NOT_RUN, 재개23·24 당시 차단 기록 및 RGB timeout/Unreal 원인 OPEN 유지.

---

## 2026-10-14 — M4 재개24: WSL 1회 기동·Windows 주소 일치 / NETWORK_NOT_VERIFIED

**Ubuntu-22.04 기동은 exit0/즉시 Running까지 확인했으나, 주소 조회 전에 다시 Stopped여서 전체 PREFLIGHT_BLOCKED이다. 실행 분기는 오프라인 보완 완료이며 CARLA actual은 NOT_RUN.**

- 기동 명령 `wsl.exe -d Ubuntu-22.04 -- /bin/true` 1회. 짧은 명령 종료 후 별도 주소 조회 전에 실행 상태 게이트가 `WSL_NOT_RUNNING_NO_RESTART`로 차단했다. 최초 기동에서 Linux 주소 수집과 세션 유지를 묶지 못한 준비 절차의 한계이며, WSL 고장·비정상 종료로 단정하지 않는다. 종료 원인·정확한 시각은 NOT_VERIFIED. 재기동0.
- Windows `vEthernet (WSL (Hyper-V firewall))`, ifIndex33, Up, `172.29.80.1/20`, 연결 경로 `172.29.80.0/20`/next hop `0.0.0.0`: 과거 Windows 주소와 일치 CONFIRMED. Ubuntu 현재 주소/prefix/기본경로/Windows 경로 및 실제 networking mode는 NOT_VERIFIED. 과거 peer `172.29.86.81`을 현재값으로 사용하지 않음. 전체 주소 변경 NOT_VERIFIED.
- 기존 TCP/UDP 규칙은 PersistentStore/ActiveStore 일치: Enabled/Public/Inbound/Allow, EdgeTraversalPolicy=DeferToUser, 주소·포트 Any인 **원복 상태**. 다음 실행용 제한 `172.29.80.1 ↔ 172.29.86.81`, 2000–2002/Edge Block은 아직 적용되지 않았다. WER 앱별 키 없음. 주소·방화벽·WER 및 Assert-Network 변경0. Plan은 내부 WSL 명령으로 두 번째 기동을 유발할 수 있어 **NOT_RUN**(새 실패 실행 아님).
- 준비 코드: `invoke_m4_scenario_session.ps1`의 승인 분기/예산 경로와 `scenario_runtime.py`의 `validate_approval`/`same_world_session`에 기존 예정 재개23만 연결. BRAKE_ONLY·M4Town02·warmup0·서버1·주행0·양의throttle0을 엄격 검사. WeatherGate/동일World/정상 승인·관리자준비·supervisor 영수증 검사 유지. 이 변경은 과거 승인의 부활이 아니며 새 actual 지시가 필요하다. 새 actual Run ID·승인 파일·관리자 영수증·실제 dispatch 생성0.
- 검증: Python **23 PASS**(신규4 + 기존 재개19 4 + 재개22 15), exit0. PowerShell 실제 검증 구간만 메모리 합성 자료로 검사해 잘못된 필드22개 거부, 두 번째 서버 시작 차단, Town02 INI 선택 PASS. 대역 WeatherGate/BRAKE_ONLY PASS이며 실제 날씨 적용 PASS가 아니다.
- UAC/서버/Client·RPC/ScenarioRunner/추론/센서·Actor/tick/주행 모두0. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13` 유지, 기존 미커밋 문서5개와 V1·V2 과거 원문·재개23 증거 보존. Controller/센서/모델/원본XOSC/공식SR/평가기준 변경0, commit/push/Notion0. 전체 대용량 원본 재감사는 반복하지 않음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-24/`의 `wsl-before.json`, `wsl-start-attempt.json`, `wsl-start-result.json`, `wsl-after-start.json`, `network-readonly.json`, `preflight-assessment.json`, 검사 로그 및 `preservation-check.json`.

**다음 하나:** 별도 환경 준비 승인 아래 최초 WSL 기동 명령 안에서 Linux 주소·라우팅·mode를 즉시 수집하고, Windows 독립 조회와 읽기 전용 Plan까지 같은 실행 세션을 유지한다. 새 기동 횟수는 별도로 승인받아야 하며 이번에는 종료한다. 주소 변경이 실제 확인되면 적용 범위를 별도 보고하고 제한을 넓히지 않는다. 네트워크 확인 후에만 새 actual 승인/ID 연결을 확정한다. 현재는 READY_FOR_SEPARATE_ACTUAL_APPROVAL이 아니다.

재개19 FOLLOW NOT_PASSED/readback64 PASS, 재개20 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN, 재개22 offline PASS/actual NOT_RUN, 재개23 PREFLIGHT_BLOCKED 및 RGB timeout/Unreal 원인 OPEN 유지.

---

## 2026-10-14 — M4 재개23: WSL 미기동 상태에서 환경 사전검사 차단 / actual NOT_RUN

**ClearNoon 실제 적용·유지·초기 날씨 복원은 아직 확인하지 못했다.** 기존 Windows 진단 도구의 읽기 전용 Plan이 `WINDOWS_WSL_ADDRESS_CHANGED` / exit1로 중단됐다. `Assert-Network`가 기대하는 Windows WSL `172.29.80.1/20` 인터페이스를 찾지 못했으며, 추가 읽기 관측에서 Ubuntu-22.04는 **Stopped**, Windows WSL IPv4 인터페이스0이었다. 오류 이름만으로 실제 주소 변경을 확정하지 않는다(주소 변경 NOT_VERIFIED). 필수 검사 첫 실패 시 진행하지 않는 이번 지시에 따라 재시도·WSL 기동·주소 변경·보호검사 완화 없이 종료했다.

- 새 예정 Run ID `m4sr-20261014-town02-clearnoon-brake-only-23`. 이번 사용자 관찰 준비 답변 확인. 새 기록만 생성, 과거 승인/영수증 재사용0. UAC Apply/Restore0, 서버0, Client/RPC0, 시나리오0, 센서/추론0, FOLLOW0, 양의throttle0, 자동재시도0. 기존 CARLA 관련 프로세스·TCP 연결0. Windows 설정 변경0이므로 원복은 불필요하며 원복 actual PASS로 세지 않는다.
- 직전 백업 확인: 로컬 및 이번 실제 GitHub main 조회 모두 `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`, tree5,961개에 선별 코드·문서와 완료영수증 포함. 시작 작업트리 clean, BLOCKED 파일0. raw 외부백업 NOT_VERIFIED는 기존 의도적 제외 범위이며 코드 백업 미완료가 아니다.
- 재개22 최종7파일 SHA256 일치, 과거63PASS(신규15+관련48)·공식 환경 완료 대역 기록 확인. 이번 기능 회귀검사는 재실행하지 않음. 전체14필드와 M3 두 원본 hash 유지. V1 519,340bytes/`fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94` 일치, 재개19 원본194개 및 재개06/08 충돌6개 원본·사본 해시 일치.
- 실제 날씨 적용 출처/횟수/14필드 readback, 센서생성전·readiness 중 날씨 유지, ActorPreparation·센서·실시간 추론, friction/전체Actor 정리, 동일World/settings/weather/view 복원, 서버종료: 모두 **NOT_RUN**. 이 결과는 환경 준비 차단이며 날씨 적용 실패 또는 센서/성능 FAIL이 아니다.
- 실행기가 현재 이전 승인ID만 허용한다는 점을 확인했지만 첫 필수 환경검사 차단으로 재개23 dispatch 보완·UAC는 미착수. 운영 코드·설정·공식 SR·원본XOSC·Controller·센서·모델 변경0, commit/push/Notion0. 과거 V2 기록은 아래에 그대로 유지한다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-23/preflight-assessment.json`, `network-readonly.json`, `preservation-check.json`, `execution-closed.json`. `diagnostics-plan.json`은 실패로 내용이 비어 있으며 정상 Plan 영수증이 아니다.

**다음 하나:** 기존 WSL을 기동한 뒤 현재 Windows↔WSL 주소와 승인·dispatch 연결을 확인하는 사전 준비. 실제 주소가 다르면 기존 주소 제한을 임의로 바꾸지 않고 적용 범위를 먼저 확정한다. 후속 actual은 새 지시/승인 이후 단일 진단으로 진행한다. 재개16 제한PASS, 재개19 FOLLOW NOT_PASSED/readback64PASS, 재개20 분류소실, 재개21 주행날씨UNKNOWN, 재개22 offlinePASS/actualNOT_RUN 및 RGBtimeout/Unreal 원인OPEN 유지.

---

## 2026-10-14 — GitHub 누적 코드·문서 저장 확인 / raw 원격백업 미확인

통합 커밋 `13979d9020ab876ad9f46b040a1918740ea104aa` (`checkpoint: preserve M3/M4 integration through resume22`)을 기존 GitHub main에 정상 fast-forward push했다(exit0). 독립 ls-remote 및 fetch 결과 같은 SHA, 원격 tree5,958파일=선별 집합, 신규5,347/변경15=5,362파일 확인. V1 519,340bytes/SHA256 유지, 기존 V2 원문·작업 원본 보존, 재개19 194개 및 재개06/08 덤프 대조 일치. 미분류0. Git 제외 원본은 삭제하지 않았으며, 프로젝트 LOCAL_ONLY_EVIDENCE **16,309파일/9,053,374,225bytes**(이번 백업 작업의 원본·기록29개 포함). 외부 환경/모델은 별도 목록이고 원격백업 NOT_VERIFIED.

**코드·문서 체크포인트와 GitHub 반영 PASS / 전체 데이터 백업 PARTIAL**이다. 세부 파일 목록·그룹별 수·보존 근거: `docs/GIT_CHECKPOINT_2026-10-14.md`, `docs/checkpoints/2026-10-14/completion-source.json`. 이 완료 기록은 별도 문서 커밋으로 보존하며 최종 ref는 push 후 다시 확인한다. 기능 테스트/실제 실행/추론/UAC/설치/Notion0, 과거 성능 FAIL·NOT_RUN 및 재개22 offline63PASS/actual NOT_RUN 상태 불변.

다음은 **별도 새 승인 이후 M4 재개23 ClearNoon 단계별 readback·초기날씨 복원 단일 actual 검증**. 이번 백업 승인으로 실행하지 않는다.

---

## 2026-10-14 개발 종료 — 재개22까지 누적 Git 체크포인트

마지막 공통 main `1a41596742b8e3f911b3768eb3d0894581fc3fce` 이후 M3 환경B·M4 ROS2/SR·공통 실행도구와 전체 문서·작은 재현 근거를 조사해 저장한다. 상세 분류·원본 보존·복원 조건은 `docs/GIT_CHECKPOINT_2026-10-14.md`와 `docs/checkpoints/2026-10-14/` 참조. push 결과는 후속 영수증으로 별도 확인하며, raw/모델/설치본은 LOCAL_ONLY 또는 EXTERNAL_DEPENDENCY/원격백업 NOT_VERIFIED이다. 과거 문서·실험 원본·V1 그대로 보존, 새 기능·실험·추론·시스템 변경 없음.

최신 개발 상태: 재개22 WeatherGate **오프라인63 PASS / 실제 ClearNoon NOT_RUN**. 재개19 readback64/64 PASS·전체 FOLLOW NOT_PASSED, 재개20 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN, RGB timeout·Unreal 근본원인 OPEN. ROS2 DDS 제한 PASS/CARLA–ROS2 통합 미완료, M3 부분완료·속도제어PAUSED/C1~3 FAIL/C4 actual NOT_VERIFIED·환경B NOT_READY 유지. 기본Baseline과 최종A/B·35km/h·90% 목표 불변.

다음 하나: **M4 재개23 — ClearNoon 적용 후 단계별 readback과 초기 날씨 복원을 단일 실제시험으로 검증**. 새 승인 이후에만 진행하며 이번에는 실행하지 않는다.

---

## 2026-10-14 — M4 재개22: M3 실제 ClearNoon 고정·SR 적용 후 게이트 / OFFLINE PASS

**공식 SR의 초기 환경 완료 및 실제 날씨 readback을 확인한 뒤 센서 준비·FOLLOW를 허용하는 경계를 구현했다. 오프라인 PASS이며 실제 CARLA 적용·주행은 NOT_RUN이다.**

기준은 M3 Urban `m3urban-20261002-ego-only-02`와 정지선행차 `m3d2-20260927-stopped-lead-04`의 동일한 14필드 실제값이다. `config/scenarios/m4_m3_clear_noon.json`에 전체값·두 원본 경로/SHA256 저장. 공식 SR 파서는 fog_distance0.75→fog_density100, wind30을 만들므로 XOSC만으로는 정확한 M3 날씨를 표현할 수 없다. **실행 사본에 명시적 환경을 넣고, `PacedWorld.set_weather`에서 검증된 공식 OSCWeatherBehavior의 최초 호출 하나만 완전한 M3 값으로 변환한다. 별도 사전 set_weather는 없다.** 이 실행 사본을 Adapter 없이 단독 SR에 넘겨 동일 환경이라고 가정하면 안 된다.

`WeatherGate`: InitialWeather/InitialEnvironmentSettings 완료 플래그, 공식 호출 코드·클래스·경로, animation=false, 동일 World를 확인하고 적용 직후 14필드 readback을 비교한다(절대오차1e-5, float32 반올림만 허용). 초기→SR 적용 후→센서 생성 직전→매 readiness/FOLLOW 직전→정상 명령 직전→복원 후 기록. 누락/비유한값/예외/후속 날씨 호출/값 불일치는 WEATHER_NOT_VERIFIED로 고정하고 가속 차단·기존 안전제동/정리로 연결한다. 환경 사전검사 실패로 분류한다. 종료 시 기존 lifecycle이 **해당 실행의 초기 날씨**를 복원하며, 추가 readback으로 확인한다.

검증: 신규15 + 관련48 = **서로 다른 unittest63개 PASS**(중복 실행 합산 아님). 공식 XSD·실제 공식 환경 parser/InitialEnvironmentSettings→ChangeWeather→OSCWeatherBehavior와 대역 World 연결 PASS. 최초 검사58개 중 기존 마찰 테스트의 새 필수 게이트 누락으로 ERROR2(본문+해제 오류)가 발생했으며 로그를 보존하고 fixture 연결을 보완했다. 공식 전체 runtime parser/서버/실제 센서·추론·UAC는 NOT_RUN. 설치된 CARLA API ClearNoon과 M3 값은 float32 범위에서 일치한다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-22/verification-summary.json`, `official-completion/result.json`, `weather-readbacks.jsonl`(해당 official-completion 폴더), 검사 로그. 상세: `docs/M4_SYSTEM_INTEGRATION_2026-10-12.md` 최상단. V1·기존 V2 이력·원본 XOSC·공식 SR·기존 코어와 미커밋 M3/M4 작업 보존. HEAD 유지, commit/push/Notion0.

**기존 판정 유지:** 재개19 FOLLOW NOT_PASSED / 명령 readback64/64 PASS / 18초 만료 actual 미검증, 재개20 차량→suitcase 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN·새 추론 NOT_RUN. 날씨와 오분류 인과 UNKNOWN, 재개12 timeout·재개06/08 Unreal 원인 OPEN. M4 미완료.

**다음 하나:** 새 실행 승인·새 Run ID로 기존 M4Town02 단일 시험에서 모든 날씨 단계와 초기값 복원을 실측한다. 승인 범위에 따라 BRAKE_ONLY/FOLLOW를 구분하고, 최초 gate 불일치 시 가속 없이 종료한다. 이번 작업은 여기서 종료하며 과거 승인 재사용·자동 재실행 없음.

---

## 2026-10-14 — M4 재개21: 날씨 지정·실측 공백 / 조건부 RGB 재추론 NOT_RUN

**재개19 실제 FOLLOW가 ClearNoon/합의된 맑은 주간이었다는 근거는 NOT_VERIFIED.** 초기·Actor생성전·종료복원은 sun altitude30°, azimuth250°, cloud10/fog10/비0으로 동일하나, M3 실제ClearNoon의45°/−1°/cloud5/fog2와 다르다. **주행 중 weather readback은 미기록(UNKNOWN)**이며 초기·복원값을 주행값으로 사용하지 않는다. 사진만으로 야간이라고 판정하지 않는다.

원본·실행XOSC 모두 EnvironmentAction0. 공식SR의 `get_weather_from_env_action`은 날씨 지정이 없으면 `Weather(carla.WeatherParameters())`를 반환하고, InitialEnvironmentSettings→ChangeWeather→OSCWeatherBehavior의set_weather 경로가 있다(CONFIRMED). 따라서 초기 날씨를 기본값으로 덮어썼을 가능성은LIKELY, 실제 적용 수치/시점·분류변화의 인과관계는UNKNOWN. **World날씨복원PASS는 ClearNoon적용PASS가 아니다.**

맑은주간 일치 조건 미충족으로 저장RGB216/218/219/220 **새추론0/NOT_RUN**. 모델·안전기준·소스/config변경0. 저장 JSON/XML 정합성검사exit0, M3 두실행14필드일치·M4초기/Actor생성전/복원일치 확인. 다음 하나: 새승인 후 **SR초기환경 처리 이후 명시적ClearNoon 적용·readback 및 센서/FOLLOW 차단 게이트 최소 보완**. 이번 구현/actual/UAC0, commit/push/Notion0. 재개19NOT_PASSED/readback64PASS·재개20분류소실분석·과거원본/V1/미커밋 보존, 원인OPEN 유지.

근거: [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-21/weather-evidence.json`. 재개20의 재추론 권장은 이번 조건부 승인 게이트로 보류됐다.

---

## 2026-10-14 — M4 재개20: RGB 차량 영역 분류 변화·연결 소실 오프라인 확인

**CONFIRMED:** 114220 큰 차량 영역 bbox는 `suitcase` class33/0.556560(IoU218상자와0.963236)로 저장되어 차량 클래스 필터에서 제외됐다. 나머지 차량10개도 모두0.1미만이라 RGB–Radar 연결입력0→LeadSelection exists=false→READINESS_LOST_AFTER_START. 최대차량0.071740은 선행차 전체가 아닌 다른 작은 상자; 차체상단 car는0.060903이다. .05 출력 자체가 빈 것은 아니며 83개 중 클래스제외73/차량10/연결0.

- 원본218/219/220에 차량은 계속 보이고 잘림 없음. 219는 RGB원본은 있으나 stride2로 새추론없음/218관측age.05s. 216 car0.835795→218 0.582010→220 차량클래스약화·큰상자suitcase. 왜 모델분류가 바뀌었는지는UNKNOWN; 어두운영상·작은픽셀변화·학습환경 차이 가설을 사실로 단정하지 않는다.
- 220 Radar70점 raw/frame/time/startup/투영 정상, 실제연결0. 제외된 큰상자 안54점/깊이4.897~5.655m는 독립기하참고이며 lead로 재채택하지 않았다. 영상·근거리점이 선행차에 대응한다는 근거는LIKELY, 각점actor identity는미확정. GT는독립투영참고만 사용,220 GT상세 미기록·보간0.
- 저장출력5프레임으로 기존필터/연결 재현, 집중7PASS/exit0. 실제모델추론·CARLA·Client/RPC·UAC0. 실행소스/설정/임계값수정0. 분석스크립트의 Linux/Windows 삼각함수 최하위 반올림 차이(최대1.137e−13)만 구분하고 운영판정은불변. 원본194해시/관련소스11개 actual manifest일치, V1·과거V2·미커밋보존.
- 재개19 정상명령64(CRUISE40/FOLLOW24)readback64/64·안전제동·정리PASS 유지, 정상정지/전체FOLLOW NOT_PASSED·18초만료actual미검증·M4미완료. 재개12timeout/06·08Unreal 원인OPEN 유지.

다음 하나: **별도 승인 후 저장 RGB4개(216/218/219/220)의 고정 조건 검출 재현 검사**로 원본tensor·클래스 점수를 확인하고 인지개선 방향 결정. 이번에는새추론/actual없음. 임계값완화·suitcase차량허용·이전lead임의유지·Radar단독/GT판단 금지. 상세 [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-20/analysis.json` 및 `images/`. commit/push/Notion0.

---

## 2026-10-13 — M4 재개19: 정상 명령 readback 실제 PASS / 선행차 소실로 FOLLOW NOT_PASSED

새 Run `m4sr-20261013-town02-follow-19`, 승인·dispatch 사전검사12Python PASS + PowerShell/공식parser PASS 후 서버1/FOLLOW1, Apply1/Restore1 각exit0. M4Town02·동일World·warmup0을 새FOLLOW ID에 연결한 최소 선택 수정만 했다. Controller/센서/안전/공식SR·원본XOSC 불변, 추가실행0.

- 정상 센서 명령64개(유효lead CRUISE40/FOLLOW24), 양의throttle64, 다음 SR frame readback64/64 PASS. 요청114156~114219→확인114157~114220, 불일치0·확인 전 다음 명령0. 불일치 안전중단 actual은 미발생·미검증.
- FOLLOW_ACTIVE frame114156/270.168692s → frame114220/273.368692s, **3.20s에서 `READINESS_LOST_AFTER_START` 안전중단**. 다음frame114221 마지막 fullbrake readback 확인 후 정상정지 아닌 NOT_PASSED로 종료. FOLLOW시계 원점·중단연결은 확인, 18초 만료·정상완료 actual은 미도달. XOSC 세 hold조건 parserPASS/레거시 조기종료 관측없음.
- 중단 frame114220: 추론SUCCESS/0.079336s, 최대 차량confidence0.071740<기존연결0.1, 후보0·Radar70점·유효한 `exists=false`. 직전114218 confidence0.582010. callback/측위오류·STALE·timeout으로 단정하지 않는다. 신뢰도 급락 원인OPEN. 실제추론33회/첫1.521784s, 저장warmup0.
- 초기gap9.997271m, 마지막 정상전진4.954606m/제동확인 시5.024568m. FOLLOW GT최고8.736363km/h·센서8.704471km/h. 최종/최소관측GTgap4.966257m로 허용2.5~4.5 밖, 정상연속정지0s. 제동확인 GT0.019453m/s이지만 센서속도·1s유지 미검증. 충돌0/GTgap<2m0/GTveto0. **정상FOLLOW·전체시험 NOT_PASSED**, runtime·상위exit1.
- Actor안정화1.30s PASS, 4종callback 각67. worker426 EOF/exit0·kill0. friction116 단일destroytrue→부재, 초기111=최종111 ID/type동일/신규0·누락0. A~E World`7627392895731390231`/Town02 동일, load/reload0, settings/weather/view복원PASS. 서버PID21872/exit0·강제종료false·프로세스/포트0·새충돌관측없음. 방화벽2규칙·WER 독립원복PASS.

다음 하나: **저장 frame114218→114220의 RGB 검출 신뢰도·Radar 연결·선행차 소실 경계를 오프라인 분석**. 이번 추가구현·추론·재실행 없음. 다음 작업은 사용자 지시 후. M4전체/ROS2–CARLA 통합 미완료, 재개12RGBtimeout·06/08Unreal 근본원인OPEN 및 속도제어PAUSED 유지.

근거: [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-19/actual-assessment-final.json`, raw `results/m4/m4sr-20261013-town02-follow-19/`와 `-checks/`, `-server/`. 첫 파생집계의FOLLOW24는 CRUISE40 누락이므로 최종64집계를 사용한다. 원본194파일 SHA256과 첫집계 모두보존. V1·과거V2·실제원본·미커밋보존, commit/push/Notion0.

---

## 2026-10-13 — M4 재개18: FOLLOW 실행경계 오프라인 PASS / actual NOT_RUN

정상명령을 다음 기존 SR frame에서 readback(throttle/brake/steer·flag) 확인한 뒤에만 다음가속/평가를 허용하도록 보완했다. 불일치·예외·stale frame은 즉시제동, 다음tick 제동미확인은 PASS차단. FOLLOW_ACTIVE에서 한 번 시작하는18초 단일 종료owner와 조기정지후보/timeout/abort 분리, 실행XOSC사본의 레거시18초3경로 제거를 구현했다. 신규24+관련60=84PASS/exit0; 공식schema/parser/Act·Event·Story트리 및 manager종료/cleanup 대역PASS. 실제CARLA/Client/RPC/추론/UAC0.

재개16 BRAKE_ONLY actualPASS·재개17 PREFLIGHT_BLOCKED·V1/과거V2·실제원본 유지. 다음은 새승인 후 M4Town02/warmup0/동일World 경로를 새정상FOLLOW ID에 연결하는 사전검사와 단일actual 검토. 기존승인ID별분기 때문에 Legacy 경로로 자동진입하지 않도록 확인 필요. 정상FOLLOW NOT_RUN/M4미완료, RGBtimeout/Unreal근본원인OPEN. 상세 [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-18/`.

---

## 2026-10-13 — M4 재개17: FOLLOW 사전조건 미충족으로 실제 실행 차단

**ScenarioRunner 센서 기반 FOLLOW의 정상 접근·정지는 이번에 확인하지 못했다. 실제 실패 주행이 아니라 PREFLIGHT_BLOCKED / 실제 FOLLOW NOT_RUN이다.** 새 사용자 지시의 필수조건 중 정상 명령 readback·불일치 중단과 FOLLOW 활성화 기준 관측창 연결이 현재 코드에서 충족되지 않아, 지시7절의 사전검사 실패 시 주행 금지 조건을 적용했다. UAC/서버/Client·RPC/추론/Actor/실제throttle/정상주행 모두0회, Windows 변경·원복 작업0회다.

- 예정 Run `m4sr-20261013-town02-follow-17`과 이번 지시 해시를 `resume-17/request-scope.json`에 새로 기록했다. 실행허가·준비완료 영수증을 허위로 생성하거나 이전 실행예산을 재사용하지 않았다. 실제dispatch는 하지 않았다.
- **명령확인 조건 FAIL:** `ScenarioActuation.step()`의 `get_control()`과 불일치 중단은 `brake_only` 분기 안에만 있다. 기존 정상경로 대역에 유효센서 입력과 요청 throttle0.2/steer0.1, 불일치 readback throttle0.9/steer0.8을 준비해도 get_control 호출0, 정상명령적용 반환true, abort_reason=null이었다. 실제 CARLA 명령이 어긋났다는 증거가 아니라 확인·중단 경계가 없다는 오프라인 근거다.
- **관측창 원점 조건 FAIL:** 기존 XOSC Act/Storyboard StopTrigger는 각 SimulationTimeCondition(18,greaterThan)이며 공식 timer는 initialise의 GameTime을 기준으로 한다. `ProposalLoop.normal_start`는 최초ready에서 저장될 뿐 종료조건에 사용되지 않는다. 공식 timer 클래스만 실행한 합성 예: timer0초/FOLLOW1.4초→timer18.05초에서 종료조건SUCCESS지만 FOLLOW경과16.65초. 실제 재개17 주행시간 측정값은 아니다. 무조건18초를 더하거나 공식시계를 초기화하지 않았다.
- 이번 실행용 코어/Controller/안전감독/센서/모델/공식SR/XOSC/런타임 소스 변경0. 기존 테스트 대역과 고정 공식timer를 사용한 작은 재현 스크립트만 작성했다. 재현절차 exit0은 두 필수조건 PASS를 뜻하지 않는다. 전체회귀/실제재시도0.

다음 하나는 **FOLLOW 실행경계의 최소 오프라인 보완**이다: 정상 명령의 요청·적용·readback 일치 검사/불일치 즉시기존안전정지, 명시적 FOLLOW_ACTIVE 전이와 해당시각 기준18초 종료 연결을 한 범위로 정리한다. 기존XOSC원본의 독립18초 트리거와 새시계가 중복 종료하지 않도록 실행사본/Adapter의 정확한 수정범위를 먼저 확정해야 한다. 기준완화·PI튜닝·무조건시간연장·GameTime조작은 제안하지 않는다. 이번에는 해당보완과 실제시험을 수행하지 않았다.

재개16 BRAKE_ONLY 제한actualPASS와 과거06/08/12/14 NOT_PASSED 그대로 유지. 정상FOLLOW NOT_RUN/M4미완료/재개12RGBtimeout·Unreal근본원인OPEN. V1·과거V2/문서·미커밋 및 실제원본 보존, commit/push/Notion0. 근거: [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-17/preflight-result.json` 및 `preflight-check.log`.

---

## 2026-10-13 — M4 재개16: 마찰 Actor 단일 정리·전체 World 복원 실제 PASS

**예. 실제 CARLA에서 공식 마찰 Actor를 정확히 한 번 제거했고 전체 신규 Actor 잔존 0, 실제 센서 준비, 동일 World 복원, 서버 정상 종료를 모두 확인했다. 이번 PASS는 BRAKE_ONLY 단일 진단에 한정한다. 정상 FOLLOW는 NOT_RUN이며 M4 전체는 미완료다.**

- 새 Run `m4sr-20261013-town02-brake-only-16`, 서버1회/PID19856, 무가속 시나리오1회. Apply1/Restore1 각 exit0, runtime·supervisor·최상위 exit0. 추가 실행/재시도0.
- 공식 `ChangeRoadFriction.update()`(고정 SR atomic_behaviors.py:309)가 반환한 `static.trigger.friction` Actor116, World`2958089363121415066`를 이번 세션 소유로 등록했다. 초기111개 및 Provider pool112/113에 미포함임을 확인했다. ID는 이번 실제 반환값이며 재개14/12와 같은 객체라는 뜻이 아니다.
- manager START→RETURN→등록 핸들 destroy START 1회→RETURN true→최종 World readback ABSENT. 초기111개→최종111개, 초기 ID/type 집합 일치, 신규잔존0/초기누락0; 차량·보행자·센서도 각각0. 중간120개/PENDING_FINAL_READBACK은 보존하며 최종111개와 구분한다.
- 두 차량 안정화1.30 simulation초/연속1.00초 PASS. GNSS/IMU/RGB/Radar 각2 callback(frames118145/118146), 4-origin·front readiness PASS, Radar60/67점. 실제 RGB 요청1 왕복1.403661279초<2초, predict1.343494804초. warmup0, worker421 EOF→wait→exit0/kill0. 센서 물리값 전부나 정상 FOLLOW 인지성능 검증은 아니다.
- 양의 throttle0: full brake API31회·실제 제어 readback29회 모두 throttle0/brake1. FOLLOW0. 초기 Town02, A~E World`2958089363121415066` 동일, 제공된 프로젝트/SR Client의 load/reload 시도·전달0, 복원load0. settings/weather 일치·view오차0, 서버 종료 전 RPC 확인 PASS.
- 서버 exit0/강제종료false, 관련 프로세스·포트0. 해당 구간 Application Error/WER 기록0, 앱별 새 덤프0으로 이번 충돌 관측 없음. 방화벽2개 ActiveStore/PersistentStore와 WER 독립 원복 확인 PASS.

이번 소스 변경은 새 `m4-resume16`/Run ID/예산 연결(`scenario_runtime.py`, `invoke_m4_scenario_session.ps1`)뿐이다. 재개15 PacedWorld 구현 불변 및 기존25 PASS를 재사용하고 새 Python 승인경계·PowerShell dispatch/parse 검사만 통과했다. 공식SR/XOSC/코어/PI/센서/2초/ActorPreparation 불변. 실제 `result.json`의 외부정리 대기 상태 원문은 그대로 두고 후속 종료영수증을 합친 별도 `actual-assessment.json`으로 제한 PASS를 판정했다.

다음 하나: **새 사용자 승인 후 동일 Town02에서 정지 선행차에 센서 기반 FOLLOW 단일 시험을 검토**한다. 요청상한10km/h(기존 FOLLOW가 추가 제한), 초기gap10±0.5m, 정상접근≥1m, 목표gap3m/최종GT2.5~4.5m, GTgap<2m 안전중단, 센서·GT≤0.2m/s 연속1초, lead준비2초/관측18초, 안전감독 개입은 정상 성공 제외. 이번에는 실행하지 않는다.

재개06·08·12·14 NOT_PASSED 유지. 재개12 RGB timeout 및 재개06·08 Unreal 근본원인 OPEN. V1/과거V2/실행원본·덤프/기존미커밋 보존, commit/push/Notion0. 근거: [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-16/actual-assessment.json`, `results/m4/m4sr-20261013-town02-brake-only-16/`와 `-checks/`, `-server/`.

---

## 2026-10-13 — M4 재개15: 확인된 마찰 Actor 소유권·단일 정리 오프라인 보완

**공식 ChangeRoadFriction이 현재 세션에서 생성한 반환 핸들만 별도 등록하고 manager 정리 시도 이후 한 번 정리하도록 수정했다. 기존 소유권 및 최종 전체 신규Actor 검사는 유지했다. 오프라인25 PASS/exit0, 실제 CARLA 적용은 NOT_RUN이다.** 재개14 actual 전체NOT_PASSED를 소급 변경하지 않는다.

- 변경은 `src/autonomy/adapters/scenario_runtime.py`와 신규 `tests/test_scenario_resume15.py`. `bind_friction_owner`는 고정 공식클래스/소스경로·세션/World·초기Actor목록을 묶는다. `spawn_actor`는 실제 caller code와 인스턴스 클래스가 공식 update와 일치하고 현재세션/World/Actor World 및 Provider 미등록을 확인한 뒤 실제핸들을 `_owned_friction`에 저장한다. ID116/type만으로 소유권을 추정하지 않는다.
- `cleanup_manager_once`는 정리 직전 Provider ID를 보존하고 공식 manager cleanup의 `finally`에서 `cleanup_friction_once`를 호출한다. 정상·일반예외 모두 단일정리를 시도하며 manager timeout이면 추가 Actor RPC를 차단하고 실패를 남긴다. cleanup시 세션/World를 재확인하고 Provider 소유권이 겹치거나 불명확하면 삭제하지 않는다.
- 기존 manager guard + 별도 friction cleanup guard로 재호출/오류 후 재삭제0. 이미 제거된 핸들은 ALREADY_REMOVED, destroy false/예외/소유권불명은 실패. destroy 반환 true도 최종World readback까지 성공으로 세지 않는다. `scenario_lifecycle.py`와 전체신규Actor잔존 gate는 원문불변이다. 새tick/sleep/광범위삭제/공식SR수정0.
- 최종 신규18+관련7=25PASS. 공식 update 메서드만 실제 소스에서 추출해 비활성 대역에 연결했으며 CARLA/SR 전체실행이 아니다. 정상/예외/timeout정리, 초기·타소유Actor보존, 세션/World불일치, API성공후잔존FAIL, 중복destroy방지 및 Runner의 실제 연결 경계를 검사했다. 최초 대역좌표누락·검사선택명오류는 수정하고 실패로그도 보존했다.

다음 하나는 **새 사용자 실행 승인 후 M4Town02 동일World·BRAKE_ONLY 단일 실제진단에서 등록→manager정리→해당핸들destroy 1회→최종전체신규Actor0을 실측**하는 것이다. 새Run/승인·정식Windows준비/원복·기존사전검사 필요. 이번에는 실행승인분기를 추가하지 않았고 서버/Client/RPC/시나리오/추론/UAC/주행0, 정상FOLLOWNOT_RUN/M4미완료다. 첫RGB2초·warmup0·worker종료·ActorPreparation·PI/코어/센서/안전 불변. 재개12timeout과 재개06/08UE원인OPEN, 과거실패원본/V1/과거V2/미커밋보존, commit/push/Notion0.

근거: [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-15/`의 tests-final.log/runtime-change.diff/preservation-check.json.

---

## 2026-10-13 — M4 재개14: 첫 live RGB 성공 / 마찰 Actor 정리 누락 실측 확인

**첫 실제 RGB는 warmup0에서 요청1/frame119734의 predict·응답·부모 검증까지 성공했다(왕복1.385971495s<2s). 이번 timeout은 재현되지 않았으므로 재개12의 초과 단계·원인은 UNKNOWN이다.** **이번 최종 신규잔존 Actor116은 실제 `static.trigger.friction`이며 공식 `ChangeRoadFriction.update()` 직접 생성→Provider 미등록→cleanup 후 잔존을 같은 Run에서 확인했다.** 과거 재개12의 숫자116 정체를 소급 확정하지 않는다.

- 새 `m4sr-20261013-town02-brake-only-14`, 서버1회 PID15728, warmup0/live1/재시도0/FOLLOW0/양의throttle0. Runtime·상위exit1/전체NOT_PASSED는 `ALL_NEW_ACTOR_CLEANUP_NOT_PASSED`이며 추론 실패가 아니다.
- worker420: 모델 import7.435671s/load3.325191s 후 READY(predict0). 첫 live predict1.325228s, 계측 inference구간1.341660s, worker 응답 elapsed1.344163s, 부모1.385971s. 모두 해당 프로세스 monotonic 차이이며 순수 GPU 시간이나 이전 timeout의 소요시간이 아니다. READY→부모 첫요청2.189703s에는 시나리오/Actor 준비가 포함된다.
- GNSS/IMU/RGB/Radar 각각2 callback, frames119733/119734, Radar60/67점, 기존4-origin·front readiness PASS. Actor 안정화1.30s/연속1.00s PASS. 명령경계31회 fullbrake API반환, 실제29회 throttle0/brake1 readback. 정상FOLLOW/센서물리값 전체검증 아님.
- worker는 EOF→wait→exit0/forced=false로 정상종료. kill0. 프로젝트센서6개 및 SR차량2개 최종제거, 초기111개→최종112개(신규116 하나). 생성 직후/정리 직전 SR pool은 [112,113]뿐. 미확인Actor임의삭제0. settings/weather/view PASS와 전체Actor복원 FAIL을 분리한다.
- 초기 Town02, A~E World ID `343718626765867280` 동일, 공급한 프로젝트/SR Client 지도API시도·전달0/복원load0. settings/weather 일치·view오차0. 서버exit0/강제종료false/프로세스·포트0, 이번충돌관측없음/WER덤프0. Apply1/Restore1 각각exit0, 방화벽 Active/Persistent·WER 독립원복PASS.
- 실행 전 최소 보완은 새 승인/Run/예산 연결, 부모 session_id, spawn반환후 frame/time·Provider목록 및 cleanup직전 typed pool 기록/기록실패시cleanup유지다. 관련5검사+추가2대역PASS 및 Python/PowerShell 승인경계PASS; 전체회귀·모델워밍업0. 코어/PI/센서·2초·ActorPreparation·공식SR/XOSC 불변.

다음 하나: **새 지시 후 `scenario_runtime.py`의 `PacedWorld.spawn_actor`/`cleanup_manager_once` 경계에서 확인된 ChangeRoadFriction 생성 핸들의 소유권 등록·한 번 정리만 보완**. 광범위 static삭제/하드코딩116/공식SR수정 금지. 첫 RGB timeout은 미재현·원인OPEN으로 보존하고 이번에 warmup/timeout/정리정책을 변경하지 않는다. 정상FOLLOW NOT_RUN/M4미완료/재개06·08·12 NOT_PASSED/Unreal원인OPEN 유지.

실제 원본 `results/m4/m4sr-20261013-town02-brake-only-14/` 및 `-checks/`, `-server/`; 분석·영수증 `results/analysis/2026-10-12-m4-system-integration/resume-14/actual-assessment.json`. 상세 [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md). V1·과거V2·원본/덤프·기존미커밋 보존, commit/push/Notion0. 승인된 단일진단 종료, 추가실행 없음.

---

## 2026-10-13 — M4 재개13: RGB timeout·Actor116 원인 구분 및 최소 계측

**오프라인 분석/최소 수정 완료. 첫 실제 RGB 지연의 내부 원인 UNKNOWN, 부모 failure→즉시 kill에 따른 worker-9 CONFIRMED, Actor116 실제 타입·생성자·정리 책임 UNKNOWN.** CARLA 서버/Client/RPC/추론/주행/UAC/시스템변경0. 정상 FOLLOW NOT_RUN/M4 미완료/Unreal 원인 OPEN 유지.

- READY는 모델 로딩·CUDA sync 완료지만 predict0회. 재개08 저장 warmup10회 합계3.088666s 후 live37.66ms/왕복66.81ms, 재개12 warmup0/첫live frame118851 응답2초 timeout. 개별 단계 시각 부재로 warmup 생략의 인과는 미확정. callback→최초센서정리2.298965934s는 순수추론시간이 아니다.
- 기존 실패분기는 협조적 EOF 이전에 즉시 kill한다. 정상 종료는 EOF/최대3초/fallback kill. 이 동작·실시간2초 기준을 유지하고 실제 EOF/wait/kill 이유와 시각을 기록한다. 강제종료를 정상PASS로 세지 않는다.
- 공식SR은 이 XOSC에 명시 EnvironmentAction이 없어도 기본friction1.0 Actor를 생성하며 pool에 미등록한다(코드/대역 확인). 역사적116과의 직접 대응은 LIKELY 가설. 임의destroy 없이 생성호출부·타입/ID와 최종 전체Actor목록을 기록하고 신규잔존/증거누락을 전체성공 차단에 반영했다. settings/weather/view 복원은 별도 판정.
- 변경: scenario_detector_process/worker의 단계 sidecar·READY 의미, scenario_lifecycle의 typed inventory, scenario_runtime의 spawn 계측·전체Actor gate. 코어/PI·센서·ActorPreparation·World/tick·모델·공식SR/XOSC 불변. warmup 자동추가0, 2초완화0.
- 최종 **44 PASS(신규10+관련34), exit0**, CARLA/ML 없는 IPC/대역 검사. 첫 기록 pid 충돌(errors18)과 수정,42PASS,추가IO보호후44PASS 로그를 모두 보존했다. 오프라인PASS가 actual 장애 해결은 아니다.

다음 하나는 **새 지시에 따른 동일World 무가속 계측 진단**이다. 첫 추론 단계와 실제 마찰Actor 생성/정리 책임을 식별하며, 전체 정리 문제가 해결됐다고 가정하지 않는다. 새 Run/정식 환경준비·기존 안전게이트 필요, FOLLOW는 차단한다. 이번에는 추가 실행하지 않는다.

재개12의 초기Town02/동일World/안정화/settings-weather-view/서버exit0/Windows원복 PASS와 전체NOT_PASSED, 재개06/08 실패 원본을 그대로 유지한다. V1 원문·과거V2·미커밋·actual/덤프 보존, Git HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. 상세: [기존 M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-13/`.

---

## 2026-10-13 — M4 재개12: 종료코드 수정·동일 Town02 World 복원 PASS / 센서 준비·전체 Actor 정리 미완료

**PowerShell 반환 오류는 실제 경로에서 해결됐다. 초기 Town02와 A~E 동일 World, 차량 안정화, settings/weather/view 복원, 서버 정상 종료 및 Windows 원복은 PASS. 실제 센서 준비와 전체 신규 Actor 정리는 미완료여서 전체 NOT_PASSED다.** 정상 FOLLOW NOT_RUN/M4 미완료 유지.

새 `m4sr-20261013-town02-brake-only-12`, Apply1/Restore1 각각exit0·독립readback PASS, 서버1회 PID24488/exit0·supervisor0·프로세스/포트0. Runtime1/상위1은 실제 `DETECTOR:BACKEND_TIMEOUT` 실패 전달이며 이전 미정의 `$LASTEXITCODE` 오류가 아니다. 재시도·양의throttle·정상주행0. 실제map `Carla/Maps/Town02`, A~E 모두 World ID `10247883297819353136`, 프로젝트/SR Client map API 시도·전달0/복원load0.

ActorPreparation1.30s/안정연속1.00s PASS·수평변위0. GNSS/IMU/RGB/Radar 각각2 callback(frame118850/118851), Radar60/67점. 첫 실제RGB 추론이 기존2s 응답제한을 초과해 센서readiness FAIL/4-origin 최종readiness 미확인, 저장RGB warmup0. 워커420은 종료-9/forced_kill, alive=false로 종료됐지만 정상정리FAIL. 센서·명시소유 차량/충돌센서8개는 제거, vehicle/walker/sensor 최종0. 다만 초기없던 **Actor116이 최종목록에 남아 전체 신규Actor잔존0 FAIL**. 타입·소유권 실측 미기록이며 공식 ChangeRoadFriction이 static.trigger.friction을 직접 spawn하는 코드와 관련 가능성만 있다(가설).

중간목록 차량2/센서6은 PENDING으로 보존하고 뒤 최종범주0과 구분했다. settings/weather 일치·view 위치/각오차0·같은World RPC readback은 PASS지만 모든 환경Actor 복원 완료로 확대하지 않는다. 이번 서버 충돌 관측없음·WER덤프0, 재개06/08 NOT_PASSED 및 Unreal 근본원인OPEN 유지.

실제 `resume-12/invoke-admin.ps1` 성공시exit0/실패자식code보존, `run-once.ps1`은 별도 PowerShell 자식의code를 직접수집. 실제helper/parent 대역8PASS 및 새승인분기PASS; 전체회귀·저장RGB재추론0. runtime/supervisor는 새승인·Run/예산 바인딩만 추가, 코어·PI·센서·Launcher기본/공식SR/XOSC/렌더/수치 불변. V1·과거V2·actual/덤프·미커밋 보존, commit/push/Notion0.

다음 하나: **저장 근거로 첫 실제RGB 응답 timeout과 추가Actor116의 생성·정리 소유권을 오프라인 점검**. 한 번 더 실행하거나 timeout/센서기준을 완화하지 않는다. 정상FOLLOW 재개는 아직 보류. raw `results/m4/m4sr-20261013-town02-brake-only-12/` 및 `-checks/`, `-server/`; 파생판정/검사/Windows영수증/보존대조 `results/analysis/2026-10-12-m4-system-integration/resume-12/`. 상세는 기존 M4 시스템통합 보고서 상단.

---

## 2026-10-13 — M4 재개11: UAC Apply·Restore PASS / 실행 보조 종료코드 전달 오류 / CARLA NOT_RUN

**이번에는 UAC를 통과했지만 실제 초기 Town02·동일 World 유지·Actor 정리·World 설정복원·서버 정상종료는 확인하지 못했다(NOT_RUN).** 새 `m4sr-20261013-town02-brake-only-11`의 Apply 관리자 프로세스 exit0/설정 적용·내부 readback PASS 후, 상위 스크립트가 미정의 `$LASTEXITCODE`를 읽다가 중단했다. 관리자 작업 실패가 아니라 성공 반환 전달 오류다. 정식 Restore도1회/exit0으로 완료하고 별도 독립 readback PASS를 확인했다. 서버·Client/RPC·Actor·센서·추론·양의throttle·정상FOLLOW·자동재시도0.

새 승인ID/Run/예산 연결만 runtime·supervisor에 추가; 재개10의 World/센서/안정화/제동 로직 및 Launcher 기본값 그대로. 새 승인 분기와 금지 범위 검사 PASS, 기존5PASS는 재실행 없이 재사용. 성공 helper의 명시적 `exit 0` 누락→StrictMode 오류를 작은 별도 PowerShell 대역으로 재현하고 `exit 0` 추가 시 반환 성공을 확인했다. 실제 호출 원본은 보존했으며 수정 대역으로 UAC/서버를 다시 호출하지 않았다.

방화벽 두 규칙은 양 저장소에서 원래 Any·DeferToUser 등 모든 필드 복원, 앱별 WER 키 제거, 관련 프로세스·포트0 독립확인. 새 덤프폴더의 쓰기 확인 파일은 보존. 상위 `execution-closed.json`의 ApplyExit/RestoreExit null은 전달 오류이며 실제 관리자 자식 exit0과 구분한다. 준비 완료 approval·서버 예산·runtime 원본은 생성되지 않았다.

다음 하나: **다음 실행 보조 스크립트에 성공반환 `exit 0`을 적용한 뒤 새 승인·새 기록으로 동일 무가속 진단**. 이번에는 추가 UAC/서버 재시도 없이 종료. 재개06/08 NOT_PASSED·Unreal 원인 OPEN·정상FOLLOW NOT_RUN/M4미완료 유지. V1·과거V2·raw/덤프·미커밋 보존, commit/push/Notion0. 재개10의 OS 취소 메시지는 직접 취소자나 창 표시 여부의 증거가 아니며, 사용자가 창을 놓쳤을 가능성도 미확정이다. 이번 UAC 통과를 모든 원격접속 방식의 호환성 증명으로 해석하지 않는다. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-11/`, 상세 보고서 상단.

---

## 2026-10-13 — M4 재개10: UAC 취소로 실제 진단 NOT_RUN

**실제 초기 Town02·동일 World·센서 준비·정리·설정 복원·서버 종료는 이번에 확인하지 못했다.** Windows 권한 요청이 `사용자가 작업을 취소했습니다`로 종료되어 설정 적용 전 차단됐다. 새 계획 Run `m4sr-20261013-town02-brake-only-10`, UAC Apply 요청1회, 상위 실행 exit1/`DIAGNOSTICS_APPLY_FAILED`; 서버·Client/RPC·Actor·센서·추론·정상주행·양의 throttle·자동 재시도 모두0. 서버 exit은 없음(NOT_RUN).

사후 독립 readback PASS: 방화벽 두 규칙의 PersistentStore/ActiveStore 모두 원래 Any·DeferToUser와 일치, CARLA WER 키·이번 덤프폴더 없음, 관련 프로세스·TCP/UDP 포트0. 설정을 적용하지 않았으므로 원복 호출도 NOT_RUN이며, 이를 실제 원복시험 PASS로 부르지 않는다.

실행 전 최소 보완: A~E의 서버 World.id·지도·frame·simulation time 기록과 동일성 검사, 공급한 SR/프로젝트 Client의 지도 변경 API 시도 기록·호출 전 차단, 재개10 저장 RGB 워밍업 생략, 새 승인·Run ID·서버1회 예산 분리. 관련 Python5PASS/exit0 및 PowerShell 구문·승인 분기 PASS. 코어·ActorPreparation·BRAKE_ONLY 최종 경계·센서 기준·Launcher 기본값 불변. 실제 적용효과는 미검증이다.

다음 하나: **새 재개 지시가 있을 때 정식 UAC부터 같은 무가속 M4Town02 진단을 새 기록으로 수행**. 현재 권한창 반복 요청·서버 실행0, 정상 FOLLOW 준비완료 판정 불가. 재개06/08 NOT_PASSED·World복원 NOT_VERIFIED, Unreal 원인 OPEN, M4미완료 유지. V1·과거V2·실제 원본·기존 미커밋 보존, commit/push/Notion0. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-10/`의 `preparation-assessment.json`, `admin-apply-result.json`, `execution-closed.json`, `post-cancel-readback.json`, `boundary-tests.log`, `preservation-check.json`.

---

## 2026-10-13 — M4 재개09: Town02 초기 실행 구조 준비 / native 충돌 원인 OPEN

**A안 준비: 실제 초기 Town02 → 공식 SR 같은 World → Actor·센서 정리 → 지도 재로딩 없이 초기 settings/weather/view 복원. 적용/crash회피 NOT_RUN, 근본원인 OPEN.** 기존 Legacy 기본값과 복원 판정 유지. 새 M4Town02 명시 profile은 run별 Engine INI 사본의 두 기본 map key만 변경하여 UE4 EngineIni 인자로 전달하고, 첫 실제 지도 Town02 및 초기/시나리오/종료 World ID를 엄격히 확인한다. 다르면 시나리오 차단·fallback load 없음. 설치 파일/렌더/코어/PI/센서 기준 수정0.

재개06/08 동일PDB·offset0x2331d26·지형렌더링함수/PCallStack, 접근주소는 다름. 복원 START 뒤 RETURN없음은08 직접근거이고06 실패API는 미확정. Ego135 즉시경고와 약55.9ms뒤 최종목록0 모두 보존. 개별destroy/조회frame/is_alive는 과거NOT_RECORDED. 새 코드는 중간PENDING와 최종잔존을 분리하고 map/WorldID/조회 전후frame/is_alive 기록; 최종잔존·서버소실은 계속 차단/NOT_VERIFIED. 추가tick/sleep/destroy0.

최종 scoped Python17PASS(신규9+기존8), PS신규13/Legacy26 assertions PASS, exit0. 최초기존대역 manager누락·XML UTF16 분석오류와 수정 로그 보존. 실제CARLA/RPC/추론/UAC/시스템변경0. V1 SHA256 fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94/519340bytes·과거V2·raw/덤프·미커밋 보존. HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0.

다음 하나: **새 승인 후 M4Town02 초기 지도 적용·무가속 정리/설정복원 단일진단**. 초기map불일치면중단, 기존08승인/예산재사용금지. B기존두전환은Legacy유지/비권고, C서버종료대체는계약변경이므로미구현·별도승인필요. 재개06/08 NOT_PASSED/World복원NOT_VERIFIED·정상FOLLOW NOT_RUN/M4미완료 유지. DDS기존PASS·속도제어PAUSED/C1–C3FAIL/C4actual미검증·환경B CLEAR/EXECUTE NOT_READY 유지. [상세](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md) 상단, 근거 `results/analysis/2026-10-12-m4-system-integration/resume-09/`.

---

## 2026-10-13 최신 — M4 재개08 무가속 안정화·실제 센서 PASS / 초기지도 복원 중 재충돌

**전체 NOT_PASSED. Actor 안정화 PASS, 실제 센서 준비 PASS. 프로젝트 센서·워커 정리 PASS/지도복원 직전 Actor목록0 확인. World복원 NOT_VERIFIED·정상서버종료 FAIL. 정상 FOLLOW NOT_RUN/M4 미완료.**

새 `m4sr-20261013-brake-only-08`, 서버1회/PID22756, 정상주행0·throttle양수0·재시도0. 명시적 BRAKE_ONLY로 기존 코어 미시작, 최종 적용0/1·실제명령29회 readback 확인, fullbrake32회 API반환(생성시1+경계31). 원래ActorPreparation 그대로: frame55090/t4.082524→55116/t5.382524, 준비1.30s에두차량3D≤.2m/s연속1s 달성. 안정구간시작55096/t4.382524, 수평변위둘다0. 이후 GNSS140/IMU141/RGB142/Radar143 각2/2(frame55117/55118), 4-origin READY, Radar반사점60/67. 실제RGB RF-DETR1회 SUCCESS(37.66ms/왕복66.81ms), 저장RGB warmup10회와분리. 기존lead선택 gap10.01816m·지원점37·ambiguity_present=true. 정상FOLLOW 성능 검증은 아님.

프로젝트센서6개 stop/destroy 오류0·worker408 exit0. SR cleanup 직후 Ego135잔존 readback 경고는 유지하고, 뒤 최종vehicle/walker/sensor0을 별도 확인. 멱등close재호출≠중복Actor삭제. 초기 `Carla/Maps/Town10HD_Opt`/settings/weather/view/Actor원값 저장 후 Town02공식 로딩. `RESTORE_LOAD_INITIAL_MAP` UTC10:39:10.590 START 뒤 RETURN없음, runtime139/서버3. 초기지도·설정복원RPC readback NOT_RUN → NOT_VERIFIED; 프로세스·포트0으로 대체PASS금지.

새 Unreal CrashGUID27A4880443DC2E1100E73EB5D366F448_0000, PID22756/TID24304, 0xC0000005 read0xffffffffffffffff. 재개06과같은PDB/offset0x2331d26 → FLandscapeRenderSystem::FGetSectionLODBiasesTask::AnyThreadTask+0x76. 근본원인OPEN; 이번Clienttimeout기록없음/native139, 충돌선후정밀시각미확정. 새600062byte덤프·CrashContext별도해시보존. WER덤프0/Application이벤트0과구별. Windows Apply/Restore각UAC1회exit0, 양방화벽저장소 원래Any/DeferToUser·WER키제거 독립PASS, 프로세스/포트0.

관련오프라인20PASS, 최초fixture/사후분석RGB채널hash오류보존. 변경: scenario_actuation/session/sensors/runtime·invoke_m4_scenario_session·test_scenario_resume08(무가속진단/기록/서버1회경계만). 코어·PI·기존센서/안전기준·XOSC불변. 상세 [M4_SYSTEM_INTEGRATION_2026-10-12.md](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md) 상단. 실제raw `results/m4/m4sr-20261013-brake-only-08/` 및-checks/-server, 파생assessment/새crash/검사/원복/보존대조는 `results/analysis/2026-10-12-m4-system-integration/resume-08/`.

다음하나: **새 충돌원본으로 World지도복원 native crash 및 즉시Actor readback 경고를 오프라인 검토**. 지금추가실행금지/정상FOLLOW재개보류. 재개06NOT_PASSED·M4미완료·DDS기존PASS/실제경로미경유·속도제어PAUSED/C1–C3FAIL/C4actual미검증·환경B CLEAR/EXECUTE NOT_READY유지. V1원문·과거V2·기존미커밋·actual원본보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce/commit·push·Notion0.

---

## 2026-10-13 최신 — M4 재개07 오프라인 수정 / 지형 렌더링 충돌 유발 원인 OPEN

**새 서버/Client·RPC/tick/센서·주행/UAC/시스템변경0. 재개06 NOT_PASSED, 정상 FOLLOW NOT_RUN, Actor전체정리·World복원 NOT_CONFIRMED 유지.**

확인된 준비문제: 공식 z0.5+0.2 spawn 후 `ProposalLoop.step(WAITING_FOR_FIRST_TICK)→record→ScenarioActuation.step/_supervise`가 안착확인 없이 lead3D속도1.47m/s를 정지위반으로 차단했다. t_sim4.20s는 Actor나이가 아니다. M4 actual Runner에 ActorPreparation을 필수연결: fullbrake 중 두차량3D≤0.2m/s 연속1s/제한2s, 기존배치·도로범위/수평이동·유한값 검사, 이후 센서생성→기존ReadinessGate→lead준비→core. SR tick 단일소유/추가tick0, GT는 준비감독만. 정상 STATIONARY_LEAD_MOVED·FOLLOW/Baseline/센서·평가기준 불변.

새 덤프분석: 로컬 PDB GUID/Age가 덤프와 일치. 0xC0000005 read0x1000002e0, exe+0x2331d26 = **FLandscapeRenderSystem::FGetSectionLODBiasesTask::AnyThreadTask+0x76**, thread16828 TaskGraphThreadNP4/PID15136. 저장된 RenderThread도 지형 렌더링 경로. 발생함수는 확정, 최초 잘못된 참조를 만든 원인은 OPEN. cleanup/World전환 인과·OOM/GPU오류 미확정, 이전0xC0000409와 별개. 새설치/심볼다운로드/덤프외부전송 없음.

정리수정: SR manager/provider1회, Provider가두차량삭제 단일소유, cached Ego2차삭제 차단 및 Actor재조회. 프로젝트는 센서/워커만 정리. World최종복원 runtime단일소유/지도로드뒤World재취득/기존비교필수. 각호출 UTC·monotonic·PID·thread START/RETURN/FAIL 기록. 서버응답소실은 RESTORE_NOT_VERIFIED_SERVER_UNAVAILABLE, native abort result부재는 INCOMPLETE_NO_RESULT로 별도 기록(과거raw수정0). 프로세스/포트0≠World복원PASS.

최종 **Python17PASS + PowerShell복원판정3/3PASS·구문PASS**, 명시적 대역/새actual검증아님. 최초fixture오류도 보존, 전체76반복0. 수정: scenario_preparation/lifecycle 신규, scenario_actuation/session/runtime, invoke_m4_scenario_session, 관련tests. 보고서 [M4_SYSTEM_INTEGRATION_2026-10-12.md](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md) 상단. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-07/`의 dump-analysis.json/inspect_dump.py/tests-final-17.log/supervisor-tests.log/보존대조. 실제원본은 resume06/동일Run의-checks/-server 및 unreal-crash 그대로.

다음 하나: **새 승인 전 무가속 Actor안정화→센서준비→정리·World복원 단일진단 범위 검토**. crash해결/정상FOLLOW재개가능으로 선언하지 않음. 이번지시로추가실행금지. V1 SHA256 fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94/519340bytes, 과거V2·기존미커밋·raw/FAIL 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce/commit·push·Notion0. DDS기존PASS·실제경로미경유/M4미완료·속도제어PAUSED/C1–C3FAIL/C4actual미검증/환경B CLEAR·EXECUTE NOT_READY 유지.

---

## 2026-10-12 최신 — M4 재개06: Town02 진입 / 준비중단·서버충돌 / World복원 미확인

**전체통합 NOT_PASSED. 공식 Town02 지도·Actor/센서 생성까지 실행했지만 정상 센서 FOLLOW 주행은 NOT_RUN.** 새 `m4sr-20261012-stopped-lead-06`, 서버1회(PID15136), 양의throttle 적용에 따른 주행시도0, 추가실행0. 실제관찰 NOT_CONFIRMED. 초기raw `Carla/Maps/Town10HD_Opt`→공식 XOSC 로딩후 `Carla/Maps/Town02`, 양쪽버전0.9.16/검사PASS. 초기 World 원값은 이번세션에서 저장했다.

Ego135/lead136·GNSS139/IMU140/RGB141/Radar142·collision137/138 생성. 초기gap9.9972709269m. frame54625/t4.2025186755s `WAITING_FOR_FIRST_TICK`에서 lead속도 `[0,0,-1.4700001478]m/s`로 기존 `STATIONARY_LEAD_MOVED` 안전중단. Ego도 `[0,0,-2.4500002861]`로 수직낙하 중이었다. 수평속도0이며 정상주행이 아니다. 준비 안정화 전 감독 진입 문제, 기준 완화0. fullbrake4회 API반환, throttle양수0. GNSS/IMU callback0·전방관측0행, 워커는 저장RGB warmup만PASS/실시간인지·LeadSelection·정상Behavior/Controller NOT_RUN. 접근·최종gap·정지속도/시간은 미측정, INVALID/STALE 미평가.

프로젝트센서cleanup 오류없음·worker PID402 exit0. 이후 정리/복원구간에서 같은 서버PID의 Unreal ACCESS_VIOLATION(23:28:39)과 Client TimeoutException/native exit134(23:28:47), 서버exit3 발생. 충돌유발함수는 미확정. `world-after`/복원비교/runtime result 미생성: Actor전체정리·초기World복원 NOT_CONFIRMED, 정상서버종료 FAIL. 사후프로세스/포트0. Windows Apply/Restore 각UAC1회·exit0 및 양쪽저장소/원래주소·포트·DeferToUser/WER제거 독립PASS. **재개04 World복원 미확인 유지.**

WER덤프0이나 Unreal 자체미니덤프595343bytes+CrashContext75102bytes+ini를 동일PID/시간으로 확인하고 해시대조 복사보존했다. `resume-06/unreal-crash/`. 원인 미확정 충돌/World복원 미확인이므로 2번째서버 금지조건에 따라 중단했다. runtime파일 부재를 가짜result로 채우지 않고 `partial-actual-assessment.json`에 부분근거 NOT_PASSED를 별도 기록. supervisor의 기본runtime_status NOT_RUN은 파일부재 표시이며 실제 지도/Actor생성을 부정하지 않는다.

실행전 수정: 새 승인 예산 분리, worker종료를 공식Actor정리/World복원 앞으로 이동. 관련2PASS/승인·예산구문PASS; 기존76/10/저장RGB근거 재사용. 실행후 기준·제어코드 수정0. 다음 하나는 **저장로그·덤프로 초기 Actor 안정화와 정리/복원 장애 오프라인 분석**이며 추가 실행은 새 지시를 기다린다. [보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), raw `results/m4/m4sr-20261012-stopped-lead-06/` 및 -checks/-server, 분석 `results/analysis/2026-10-12-m4-system-integration/resume-06/`. V1·과거V2·기존미커밋·actual/FAIL 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. DDS미경유/M4미완료/속도제어보류·환경B차단 유지.

---

## 2026-10-12 최신 — M4 재개05: 지도 로딩 전 Town02 검사 오류 재현·최소 수정

새 승인 읽기진단1회 `m4sr-20261012-session-diagnostic-05`: 실제 client/server 모두 `0.9.16`, raw map `Carla/Maps/Town10HD_Opt`, 기대 Town02. **MAP_MISMATCH 재현; 공식 XOSC의 지도 로딩 전 Town02를 검사한 순서 문제 확인.** 버전 불일치/표기만의 차이 아님. 재개04 자체 원값은 유실 상태로 유지하며 이번 값으로 소급 채우지 않는다. Launcher의 Town02 인자가 초기 지도를 선택하지 못한 내부 원인은 미확정/Launcher 변경0.

원값·모듈·인터프리터·기대값·phase·Run/session·시각·수집오류를 검사 전 저장. 초기 World는 기존 버전/빈Actor/설정 검사를 유지하며 복원 기준으로 보존하고, 공식 XOSC 지도 로딩 후 Actor·base settings/tick 전에 Town02를 엄격히 검사하도록 M4 경계만 수정했다. 공통 validate_snapshot/PI/센서/평가기준 불변. 최종 관련10 PASS/exit0; 최초 fixture 예상 오류1건·수정내용 보존. 수정후 실제 지도 로딩/주행/복원 NOT_RUN.

서버1회 PID10396·diagnostic/runtime/server/supervisor exit0, 강제종료0·프로세스/포트0. 실제 Client/RPC 조회만 수행; load_world/World쓰기/tick/Actor·센서/추론/명령/주행0. Apply/Restore 각UAC1회·exit0, 두 규칙 양쪽저장소/주소·포트·DeferToUser 및 WER제거 독립확인 PASS. 미복원0, 덤프/해당Windows오류0. 사용자관찰 NOT_CONFIRMED. **재개04 World복원 미확인은 그대로 유지**하며 이번 읽기진단을 복원PASS로 바꾸지 않는다.

다음 작업 하나: 새 승인 후 초기 World 복원근거→공식 Town02 로딩→최종 지도/버전 검사→기존 정지lead 단일시험→Actor/World/서버/Windows 원복 실검증. 자동 추가실행 없음. [상세](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), raw `results/m4/m4sr-20261012-session-diagnostic-05/`, `-checks/`·`-server/`, 분석 `results/analysis/2026-10-12-m4-system-integration/resume-05/`. V1·기존미커밋·actual/FAIL 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. M4 실제통합 NOT_RUN/DDS미경유/전체미완료.

---

## 2026-10-12 최신 — M4 재개04 방화벽 준비/원복 PASS, 실제 주행 전 버전·지도 검사 차단

**사용자 승인 범위 안의 실행에 대해 대화상 준비·관찰 여부를 재질문하지 않는다. 시작 전 알림 후 기술적 준비 조건과 정식 OS·도구 권한 절차에 따라 진행한다. 실제 사용자 관찰 여부는 확인하지 않은 사실로 남긴다.**

새 `m4sr-20261012-stopped-lead-04`: 승인된 기존CARLA 두 규칙을 Block→주소/포트 제한으로 적용하고 양쪽 저장소/앱WER/쓰기권한 readback PASS. 기존 서버 준비 게이트와 창 표시 PASS. **서버1회/주행시도0.** 실제 WSL RPC의 SessionObserver가 반환한 초기 상태를 기존 validate_snapshot으로 검사하던 중 `Session version/map mismatch`로 중단했다. 당시 초기 상태를 검증 뒤에 저장하도록 되어 있어 client_version/server_version/map 중 무엇이 달랐는지는 **미확정**이다. Town02 불일치라고 단정하거나 검사를 완화하지 않는다.

공식 ScenarioRunner 객체 생성과 별도 RF-DETR worker READY·저장RGB 워밍업은 실행됐다. 공식 XOSC 런타임 파서/시나리오Actor/실제센서/LeadSelection/차량명령/정상접근·정지는 NOT_RUN. 저장RGB 워밍업은 새 실시간 센서 인지가 아니다. 서버 PID6600 exit0, worker PID409 exit0, runtime exit1; 남은 차량·보행자·센서 목록 및 관련 프로세스·포트0. World 복원 실증은 false/미확인으로 유지한다.

종료 후 주소/포트→DeferToUser→앱WER 제거 순서 Restore exit0, 독립 Active/Persistent 백업 대조 PASS. 미복원 설정 없음, 덤프 폴더 보존/덤프0. 종료 집계 중 `supervisor-exit.json` 파일명 충돌도 발생해 원본 집계의 supervisor_exit_code는 null이고 finalize **NOT_PASSED/exit1**이다. 이는 주행 성능 FAIL이 아니다. 서버 exit0 원본과 집계 오류를 구분한다.

실행 종료 후 원본을 보존하고 기록 경계만 수정: 초기 snapshot은 검증 전에 저장(기존검사 유지), 부모의 supervisor 종료파일은 supervisor-process-exit.json으로 분리. 각각 오프라인1검사 PASS. 방화벽 순서/부분실패/동시변경5사례 대역PASS, 기존76 PASS·저장RGB2장 실제추론 근거 재사용. 두 번째 서버는 원인 미확정/World 복원 미확인 상태에서 시작하지 않았다. 소스 수정 후 재실행0.

다음 작업 하나: 실제 초기 client/server 버전·지도값을 먼저 보존하는 제한된 연결 진단으로 불일치 항목을 확인하고 동일 Town02 준비 경로의 최소 수정 여부를 결정한다. 새 실행은 해당 범위의 사용자 지시가 필요하며 일반적인 준비 질문은 하지 않는다. [보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), raw `results/m4/m4sr-20261012-stopped-lead-04/`, Windows `...-checks/`·`...-server/`, 준비/원복 `results/analysis/2026-10-12-m4-system-integration/resume-04/`. V1·기존미커밋·actual/FAIL 보존. DDS 미경유/M4 미완료, commit/push/Notion0. 아래 과거 원문 보존.

---

## 2026-10-12 최신 운영 지침 및 M4 재개03 결과

**사용자 승인 범위 안의 실행에 대해 대화상 준비·관찰 여부를 재질문하지 않는다. 시작 전 알림 후 기술적 준비 조건과 정식 OS·도구 권한 절차에 따라 진행한다. 실제 사용자 관찰 여부는 확인하지 않은 사실로 남긴다.** 이번 사용자는 이전 원격 접속 중 다른 작업을 하느라 관리자 창을 확인하지 못했다고 설명했다. 과거 취소 반환을 의도적인 취소나 창 미표시 증거로 해석하지 않는다. 아래 과거 관찰 재질문 방침은 최신 지시로 대체됐다.

새 `m4sr-20261012-stopped-lead-03` 승인으로 준비 적용 UAC1회가 허용되어 스크립트가 실제 실행됐다. 그러나 기존 CARLA 두 방화벽 규칙의 `EdgeTraversalPolicy=DeferToUser`와 추가 주소/포트 조건의 제약으로 첫 주소 변경이 거부됐다. Apply exit1, WER 앱별 키/덤프 폴더만 부분 생성. **기술적 준비 차단 / CARLA·RPC·주행0 / actual NOT_RUN.** 관리자 준비 검사가 EdgeTraversalPolicy를 사전에 확인하지 못한 누락이며 자율주행 성능 실패가 아니다.

승인된 Restore를 별도 정식 UAC로 실행(exit0)하고 독립 읽기로 검증했다. WER 앱별 키 없음, 두 규칙 Active/Persistent 값 원래 Any와 DeferToUser 유지, 관련 프로세스·포트0. 덤프 폴더에는 41byte 쓰기검사 파일만 보존; 충돌 덤프 없음. 미복원 설정 없음. 적용 재요청0, 서버0/주행0이라 runtime/finalize 미실행이다.

실제 관찰 확인을 위조하지 않도록 Python/PowerShell 승인 경계에 같은 Run ID·사용자 지시 해시를 가진 명시적 면제만 추가했다. `observation_ready:false`, `observation_status:NOT_CONFIRMED`; 실행·수치·진단·세션·센서·안전 게이트 유지. 기존76 PASS/저장RGB2장 추론 재사용. 변경 경계 Python2검사 및 PowerShell14사례 PASS/exit0, 코어·센서·모델·평가기 불변.

다음 작업 하나: 기존 정확한 CARLA TCP/UDP 두 규칙만 `EdgeTraversalPolicy`를 시험 중 `Block`으로 변경하고 종료 시 원래 `DeferToUser`까지 복원하는 추가 범위를 확정한 뒤, 준비 스크립트의 사전검사/백업/원복을 함께 수정한다. 이번에는 해당 속성 변경을 적용하지 않았고 동일 Apply를 반복하지 않는다. 주소172.29.80.1↔172.29.86.81·로컬2000–2002/기존 시험수치는 유지한다. 현재 스크립트를 그대로 반복 실행하지 않는다.

[보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-system-integration/resume-03/`: `admin-apply-result.json`, `diagnostics-settings/apply-error.json`, `partial-apply-readback.json`, `admin-restore-result.json`, `post-restore-readonly.json`, `execution-closed.json`. V1·기존 M3/M4·actual 원본·FAIL 보존, commit/push/Notion0. DDS 미경유/M4 전체 미완료. 아래 기록은 과거 원문이다.

---

## 2026-10-12 21:20 KST 최신 — M4 재개 준비 / Windows 관리자 취소 반환, actual NOT_RUN

새 재개 지시와 현재 관찰·WER/방화벽 변경·원복 승인을 받았으나, 정식 Windows 관리자 확인 1회가 21:19:25 KST에 “사용자가 작업을 취소했습니다”를 반환했다. 이것은 Windows 반환값이며 사용자가 창을 직접 취소했는지 또는 다른 이유인지는 확인하지 않았다. 같은 창 재요청·우회 없이 이번 실행을 종료한다. **서버0/Client·RPC0/센서·추론·명령 적용0/주행 시도0. 실제 통합은 NOT_RUN이며 자율주행 성능 FAIL이 아니다.**

새 Run ID `m4sr-20261012-stopped-lead-02`. 보류 이후 실행 코드·설정 변화가 없어 기존 핵심76 PASS와 저장RGB2장 실제 추론을 재사용했다. 이번 코드 변경은 `scripts/prepare_m4_diagnostics.ps1`의 명시적 RunId 인자·해당 덤프 경로 분리뿐이며 구문/읽기 Plan PASS. 관리자 실행은 시작되지 않았다. 취소 후 재확인: 앱별 WER 키 없음, 기존 두 규칙의 Active/Persistent 값 유지, 새 덤프/설정영수증/실행 폴더 없음, 관련 프로세스·포트0. **원복 불필요(적용0)를 읽기로 확인했으며 실제 Restore 실행 PASS로 기록하지 않는다.**

[상세 보고](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), 근거 `results/analysis/2026-10-12-m4-system-integration/resume-02/`의 `admin-apply-result.json`, `post-uac-readonly.json`, `execution-closed.json`. 원본 runtime/result가 없으므로 finalize는 미실행. 다음은 사용자 재지시 후 Windows 관리자 확인 완료 가능 여부를 확인하고 같은 단일시험을 재개하는 것이다. 이번 승인파일·관찰 답변을 무인 후속 실행에 재사용하지 않는다. 기존 V1·M3/M4·actual 원본·이전 보류/UAC 기록·FAIL 보존, commit/push/Notion0. DDS 미경유이며 M4 전체 완료 아님.

---

## 2026-10-12 최신 결정 — 사용자 요청으로 실제 실행 보류

사용자가 **“이번에는 실행 보류·현재 결과 저장”**을 선택했다. 관리자 권한 확인창을 다시 열지 않고 CARLA 서버·Client/RPC·주행을 수행하지 않는다. 기존 승인·관찰 준비 답변은 보류 이후의 새 실행에 재사용하지 않는다. 추후 실제 실행은 새 재개 지시와 관찰 준비 확인 이후에 검토한다.

완료된 코드·핵심76 PASS·저장RGB2장 실제 추론 결과를 보존한다. 실제 CARLA 통합/정상 정지는 NOT_RUN이다. 직전 읽기 확인에서 WER/방화벽 변경 없음, 서버·관련포트0이며 이번 답변 이후 설정·코드 변경과 추가 시험도 없다. 아래의 권한창 재요청 대기 문구는 과거 상태다.

---

## 2026-10-12 최신 — M4 실행 경로 구현·실제 저장 RGB 추론 완료 / Windows 관리자 확인 차단

센서→별도 실제 인지 worker→기존 FOLLOW/Behavior/Baseline→독립 안전감독→단일 actuation→평가·정리·World 복원·소유 서버 종료를 코드로 연결했다. 기본 actuation은 비활성이고 새 상위 진입점/같은 session/승인 및 Windows 준비 영수증이 있어야 켜진다. 기존 XOSC/성공 설정은 유지한다. 실제 SR 주행에 DDS는 포함하지 않는다.

- 기존/신규 핵심 **76 PASS/exit0**, 공식 XSD/ActorControl hook PASS(명시적 대역). 실제 SR import와 기본 비실행 Plan PASS. **전체 runtime parser·실제 CARLA 센서/명령 적용/정상 정지 NOT_RUN**.
- 별도 M3 환경에서 기존 D2 RGB2장 실제 RF-DETR 추론·반환2/2 PASS. 원본 frame/time/센서/해시와 좌표 보존, worker exit0. 실제 주행 근거로 해석하지 않는다.
- 사용자에게 요청10km/h, 초기gap10±0.5m, 정상접근≥1m, 목표gap3m/최종GT2.5–4.5m, 최소GT2m중단, 양쪽속도≤.2m/s·1초, lead준비2초/관측창18초와 관찰준비를 **이번 답변으로 확인**했다. 기존 기본20km/h·PI/감속/센서 기준은 유지한다.
- CARLA 전용 WER+기존방화벽2개 제한 및 종료후원복도 승인받았다. 그러나 Windows UAC가 취소를 반환해 **설정 적용0·서버0·Client/RPC0·주행0**. `diagnostics_ready:false`. 동일 권한 확인 창을 다시 열지 사용자 답변을 기다린다. 과거 승인이나 취소를 우회하지 않는다. 읽기 재확인에서 앱별키 없음/기존규칙 그대로/프로세스·포트0 확인.
- 단독 CLI의 준비 게이트 우회, 오래된 결과, 준비중INVALID/STALE 숨김, 종료후 callback 유입을 차단했다. GT는 독립 평가/veto만. 초기정지·준비/예외/안전제동은 정상 FOLLOW 성공이 아니다.

보고서 [M4_SYSTEM_INTEGRATION_2026-10-12.md](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), 근거 `results/analysis/2026-10-12-m4-system-integration/`. 진입점 `scripts/invoke_m4_scenario_session.ps1`, `scripts/run_m4_scenario.py`; 종료후 `scripts/finalize_m4_scenario.py`로 원본을 바꾸지 않고 판정 병합. 서버최대2/정상주행1 예산은 아직 소비0. 다음은 **취소된 Windows 관리자 확인을 재시도할지 사용자 응답**이며 임의 추가 실행은 하지 않는다.

V1·M3/M4 원본·미커밋 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. 속도제어PAUSED/C1–C3 FAIL/C4 actual 미검증/overshoot OPEN/환경B CLEAR·EXECUTE NOT_READY 유지. 설치·commit/push·Notion0. 아래 기록은 과거 상태이며 소급 수정하지 않는다.

---

## 2026-10-12 최신 — M4 격리 SR 환경·공식 Ego hook 오프라인 연결

**새 WSL Python3.10 환경 준비, 핵심50 PASS/exit0, 공식 controller hook·XSD PASS. 실제 SR runtime parser/센서/추론/주행은 NOT_RUN이며 현재 실제 주행 진입점은 NOT_READY다.**

`/home/taeho/.venvs/m4-scenario-runner-0916`에 공식 v0.9.16 요구와 Linux CARLA0.9.16을 격리 설치했다. numpy1.24.4, py-trees0.8.3, xmlschema1.0.18 및 pip check/import PASS. 기존 Windows Python·WSL ROS2·M3 인지 환경 변경 없음. 새 venv 파일합계577,157,888bytes. 공식 SR 소스94ff3b8a 유지.

같은 Town02 정지lead XOSC의 AssignControllerAction→공식 ActorControl→프로젝트 ScenarioController→ScenarioSession/센서 lease→기존 SensorFollowControl/Behavior/Baseline Controller를 연결했다. World/Actor/센서/모델 대역으로 공식 등록·호출·reset을 검사했다. Client/RPC/tick/apply_control0, borrowed Ego 제거0, 소유센서4개 정리. 명령은 applied:false로 계산·기록만 한다. SR은 World/차량/tick을 소유하고 프로젝트는 GNSS/IMU/RGB/Radar만 부착·정리한다.

실제 SensorEgoProvider가 이전·현재 GNSS/IMU의 origin4개를 만드는 것과 기존 bridge의2개 가정이 다른 점을 수정했다. 이전39 PASS를 실제 연결 PASS로 소급하지 않는다. READY 전 가속 차단, GT/INVALID/STALE/중복tick/중복제어 차단과 중간실패 정리를 검증했다. 정지 평가기는 실제 전진·접근, 센서/GT≤.2m/s 연속1초, 충돌/차체/명령/정리 증거를 요구한다. 접근1m·최종GT간격3m는 새 제안이며 승인false가 기본이다. 초기정지/시간종료는 성공이 아니다.

**남은 조건:** M3 numpy2.2.6 인지 스택과 새 SR 환경의 최소 추론 worker 전달(현재 Backend 주입 계약만 구현), 같은 프로세스의 명시적 session 등록 supervisor, 실제 파서·센서 검증, 독립 안전감독/명령적용 및 GT 평가 수집·World 복원 연결. 모델 worker/actuation/복원을 완료한 것으로 읽지 않는다. 원본 RGB 저장과 NO_CATCH_UP wall pacing도 실제 경계에서 확인해야 한다. 단독 CLI는 UNREGISTERED로 차단된다.

다음은 새 시나리오/추가 정책 대신 서버 덤프 준비·보호 검사와 위 잔여 연결을 포함한 **동일 단일 정지lead 실제시험 준비**를 별도 승인 범위로 진행하는 것이다. 준비 게이트와 새 관찰 확인 전 주행 금지. 이번 CARLA/Client/RPC/추론/주행/commit/push/Notion0. V1·기존 M3/M4 미커밋·actual 원본 보존. DDS5사례PASS, 환경B CLEAR/EXECUTE NOT_READY, Radar 인프라실패/검출미평가, 속도제어PAUSED·C1~C3FAIL·C4actual미검증·overshootOPEN 유지.

[구현·검사·남은 실제시험 조건](docs/M4_SCENARIO_HOOK_OFFLINE_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-scenario-hook/`. 아래는 당시 상태를 보존한 과거 기록이다.

---

## 2026-10-12 최신 — M4 ScenarioRunner 최소 오프라인 인터페이스

**신규·관련39검사 PASS/exit0 + 공식 OpenSCENARIO1.0 XSD PASS. 실제 ScenarioRunner/CARLA 실행은 NOT_RUN이다.** 공식 `v0.9.16` 태그/커밋 `94ff3b8af752bad2b9d464ad5105868906aa34c0`을 `results/dependencies/scenario_runner-v0.9.16/`에 분리 확보했다. 해당 이름 브랜치는 없으므로 릴리스 태그로 고정했다. 패키지 설치0. 기존 M3 인지 환경 numpy2.2.6과 SR 요구1.24.4가 달라 격리환경이 필요하며 runtime import 호환성은 미검증이다.

Town02 road12/lane−1, MKZ2020 두 대와 기존90m 경로를 재사용한 `config/scenarios/m4_town02_stationary_lead.xosc`/JSON을 추가했다. 실제 D2 run04 frame5455의 x/y/yaw·범퍼간격9.99727m를 근거로 삼았고, 새 시험은 **처음부터 정지한 lead**라 과거 감속 lead PASS와 다르다.18초 종료는 성공 판정이 아니다.

`adapters/scenario_bridge.py`는 센서 READY EgoEstimate/LeadSelection→기존 SensorFollowControl/Behavior/Baseline Controller→명령 proposal을 구현했다. GT·stale·invalid·누락·비연속tick 실패와 자동재개 차단, 소유센서 정리 계약을 검사했다. World/차량/tick은 SR 단독 소유, 명령 `applied=False`. **이 버전은 --agent와 --openscenario 병용 불가**: external_control 경계를 사용하며 실제 OSC callback/borrowed-Ego 센서 lease/안전감독·복원 연결은 NOT_READY다. 기존 M3 runner와 SR을 동시에 시작하면 안 된다.

공식XSD를 기존 WSL lxml로 검사했으며 Client/World를 요구하는 공식 runtime 파서는 미실행이다. 최초 테스트 모듈명 오류와 Windows/WSL 줄바꿈 검사의 차단은 기록을 남기고 검사 호출만 수정했다. [상세 결과/다음 실제시험 조건](docs/M4_SCENARIO_INTERFACE_OFFLINE_2026-10-12.md), 원본 `results/analysis/2026-10-12-m4-scenario-offline/`.

다음 작업은 별도 지시에 따른 격리 SR 환경 및 센서/OSC hook·안전/정리 연결이다. 이후 서버 정상화·새 실행승인과 관찰준비를 받은 단일 정지lead 시험을 제안한다. 이번 CARLA/Client/RPC/센서생성/추론/주행/설치/commit/push/Notion0. 기존 DDS5사례PASS, M3 환경B 미커밋, Radar 인프라실패/검출미평가, CLEAR/EXECUTE NOT_READY, 속도제어PAUSED·C1~C3FAIL·C4미검증·overshootOPEN 유지. V1과 아래 과거 기록을 보존한다.

---

## 2026-10-12 최신 — M4 Humble 설치 및 실제 DDS 통신 PASS

**실제 통신 계층 검증 완료. M4 전체/CARLA 통합은 미완료다.** 승인된 WSL Ubuntu22.04.5에 공식 ros2-apt-source와 Humble ros-base/rclpy/std_msgs/Fast DDS 및 의존성을 설치했다. 저장소 포함 신규301개·기존4개(libc6/libssl3/libexpat1/libsqlite3-0) 최소 업데이트·삭제0, systemd/udev 변경0. ROS 패키지 다운로드70,911,610bytes+저장소4,538bytes+apt 목록31.7MB(반올림), 패키지 설치 순증309,515,264bytes(dpkg 기준)로 승인 상한 이내. Windows/다른 WSL/쉘 시작 파일 변경0.

**실제 DDS:** 사례마다 독립 프로세스2개·새 session/Controller, 정상24개와 오류 준비8개를 합해 32개 명령이 기존 direct Baseline과 완전 일치했다. 합성 GNSS/IMU→SensorEgoProvider→실제 rclpy/Fast DDS→기존 Behavior/Controller→실제 DDS 결과 수신이다. World38/38·Clock37/37 원문/순서 보존. INVALID·STALE·Clock 누락·Publisher 종료 모두 기대한 정지 판정. 누락 후 정상 자료를 재전송해도 자동 재개하지 않았다. Publisher 종료 사례의 마지막 정상 출력→timeout0.244159699초, 이후 가속0/전제동/invalid·적분0 유지. 단일 실측이며 최대 지연/차량 안전 보장은 아니다.

모든 소유 프로세스10개 exit0, 사후 PID/관련 UDP listener0. 첫 ROS 경로 덮어쓰기 오류는 호출 수정으로 해결하고 원본 보존(재설치0). 첫 출력이 step 전 적분0이라는 사후검사의 잘못된 가정도 새 Baseline 재계산 대조로 바로잡고 최초 실패를 보존했다. 실제 DDS suite는1회,5사례PASS. 기존 Node 관련 오프라인16PASS/exit0.

**코드:** `scripts/check_m4_dds.py` 추가, `ros2_node.py`에 선택적 수신/출력 event_sink 로깅만 연결. 기존 코어/ros2_thin/ros2_contract·M3·기본 Baseline·watchdog 임계값 불변. 실제 actuator 경로 없음, M3 신호/곡률/종점/안전감독의 ROS 통합은 아직 미완료다.

**다음:** 별도 지시로 ScenarioRunner/OpenSCENARIO 최소 실행 구조 확인→CARLA 비의존 코어/시나리오 인터페이스→서버 안정성 확보와 별도 승인 실제 통합→환경A/B 잔여 기능. 이번 추가 기능/실험은 하지 않는다. CARLA 서버/Client/RPC·Radar·주행0, commit/push/Notion0. V1·기존 미커밋·actual 원본 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. 속도제어PAUSED/C1~C3FAIL/C4actual미검증/overshootOPEN, 최종A/B·35km/h·90% 유지.

[실제 설치·DDS 결과](docs/M4_ROS2_DDS_ACTUAL_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-dds-actual/`. 아래는 과거 시점의 대기/NOT_RUN 기록이며 삭제하거나 소급 수정하지 않는다.

---

## 2026-10-12 최신 — M4 Humble 환경 점검 완료 / 설치 승인 대기

실제 WSL Ubuntu22.04.5 LTS·amd64·Python3.10.12를 확인했다. /opt/ros·ros2·rclpy·설치 ROS 패키지와 ROS apt 저장소는 없다. Ubuntu universe 및 UTF-8는 이미 준비돼 있고 dpkg audit/hold 이상은 없었다. systemd/udev 설치3.17과 캐시 후보3.22 차이는 설치 전 모의 의존성 검사 대상으로 남긴다. WSL 저장 위치 D:/WSL/Ubuntu-22.04, 호스트 D: 여유 약181.6GiB.

**호환성:** 동일 핵심30개를 WSL Python3.10에서 새로 실행해 30PASS/FAIL·ERROR·SKIP0/exit0. ROS/DDS 실제 시험은 NOT_RUN이며 이전 오프라인 코드를 실제 통신 PASS로 승격하지 않는다. 소스·테스트 변경0.

**다음은 사용자 설치 승인이다.** WSL 안의 공식 ros2-apt-source 등록, apt 목록 갱신, ros-humble-ros-base/rclpy/std_msgs/Fast DDS 및 필수 의존성 설치·최소 버전 정합 업데이트를 요청한다. 모의 계산에서 삭제·무관한 변경·대규모 충돌이면 중단한다. 다운로드1GiB/추가설치3GiB는 제안 상한이며 정확한 크기는 승인 후 메타데이터 확인 때 산정한다. 전체 upgrade/Desktop/Windows 변경은 하지 않는다.

승인되면 같은 작업에서 두 독립 프로세스의 정상20개 이상·INVALID/STALE/누락·publisher 종료·timeout·자동 재개 방지를 실제 rclpy/DDS로 확인한다. 기존 monotonic watchdog과 simulation freshness를 구분하고 실제 actuator는 연결하지 않는다. 이번 sudo/설치/저장소 등록/apt update/CARLA·DDS 실행0, commit/push/Notion0. V1·기존 M3/M4·과거 결과 보존. 설치 문제 반복 시 OPEN으로 남기고 다음 CARLA 비의존 ScenarioRunner 인터페이스 작업을 제안한다.

[설치 승인 범위와 DDS 시험 계획](docs/M4_ROS2_ENVIRONMENT_PLAN_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-ros2-environment/`. 아래는 과거 기록이며 새 설치 승인으로 재사용하지 않는다.

---

## 2026-10-12 최신 — M4 ROS2 Thin Wrapper 최소 구현 / 실제 ROS 실행 대기

**우선순위 전환:** CARLA 장애는 덤프 수집 준비로 한정하고 M4 통신 계층을 구현했다. Windows 작업 Python과 WSL Ubuntu22.04에서 사용 가능한 ROS2를 찾지 못했다. 설치·레지스트리 변경·CARLA 서버/Client/RPC는 수행하지 않았다.

`ros2_contract.py`의 엄격한 변환, `adapters/ros2_thin.py`의 frame/time 결합·통신 소실 정지, `adapters/ros2_node.py`의 선택적 publish/subscribe 노드를 추가했다. EgoState를 기존 WorldState 관측·경로와 함께 전달하고 기존 decide/Baseline Controller.step을 호출한다. GT·기본 MOCK 거부, synthetic 세션 분리, 오류는 invalid/full brake와 원인을 유지하며 자동 재개하지 않는다. 관측 부재를 CLEAR로 채우지 않는다.

**검증:** 신규16+기존 Behavior11+Controller 핵심3=30 PASS, FAIL/ERROR/SKIP0, exit0. 합성 GNSS/IMU→기존 SensorEgoProvider→메시지 변환→기존 코어 출력과 Node callback/publish 대역 연결 확인. 실제 ROS2/DDS 왕복 NOT_RUN, CARLA–ROS2 통합 NOT_RUN, M4 전체 미완료다. M3 신호 GREEN2·안전감독·곡률/종점 cap은 이 최소 Node에 이식하지 않았으며 실제 차량 적용 경로는 열지 않았다. 이후 연결 시 기존 감독/속도제약과 수신측 watchdog을 유지해야 한다.

**CARLA:** 호출스택용 앱별 WER LocalDumps 설정안을 작성했다. ProcDump는 확인한 경로에 없고 WER 적용도 별도 권한 승인 전이다. 수집 설정/덤프 획득 NOT_RUN, 추가 PID 역할/충돌 유발 원인 UNKNOWN 및 보호 차단 유지. Radar 실패로 해석하지 않는다.

**다음 우선순위:** ROS2 최소 환경 범위 승인·준비 → CARLA 없는 실제 합성 메시지 왕복/오류 정지 → ScenarioRunner/OpenSCENARIO 연결 준비. 서버 수집 준비 정상화 후 별도 승인 정지 Radar, 실제 관측/안전 근거 이후 환경 B 차선변경. 이번 작업은 여기서 종료하며 추가 설치·실험을 시작하지 않는다.

[M4 구현·검증·재개 절차](docs/M4_ROS2_THIN_WRAPPER_2026-10-12.md), [덤프 수집 준비](docs/CARLA_CRASH_CAPTURE_PREPARATION_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-ros2-thin-wrapper/`. V1 원문·기존 미커밋 M3·actual 원본 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. 속도제어 PAUSED/C1~C3 FAIL/C4 actual 미검증/overshootOPEN, A/B·35km/h·90% 목표 불변. 아래는 이전 시점 기록이며 과거 승인을 재사용하지 않는다.

---

## 2026-10-12 최신 — 환경 B 서버 종료 진단 / 재실행 보류

**추가PID12804 역할미확정,서버PID12884의fatal app exit확인,근본원인UNKNOWN.** Windows Application Error1000/WER1001에서같은서버PID·생성시각·경로/Report ID,오류모듈ucrtbase.dll10.0.26100.9444/offset0xa527e,예외c0000409·데이터7을확인했다. 코드7은FAST_FAIL_FATAL_APP_EXIT분류와일치하지만호출스택이없어유발CARLA함수·GPU/메모리/네트워크원인은미확정이다. WER Report.wer는확보,이벤트의임시덤프/메타데이터는조회시없었다.

추가PID는부모12884/생성16:51:41.082만확인,경로null/명령줄미기록. 정상자식오탐으로확인되지않아기존UNEXPECTED_RELATED_PROCESS차단유지. 원서버Application Error기록16:51:41.162는차단관찰16:51:41.600보다앞선다. observer는종료를호출하지않으므로검사가서버를죽였다는근거없음. 비로컬TCP소유PID12884/연결1건은확인됐으나원인·위협여부미확정.

최근정상3세션과executable경로/작업폴더/서버인자(실행별로그경로제외)동일. Launcher/준비도구도실패당시동일. 별도Unreal.log부재는정상세션에도있었음. 이번은observer의CARLA명령줄·null조회상태기록만추가,판정/차단조건불변. 관련기존66+신규2=**68PASS,exit0**,저장실패6표본차단재현.

**정지Radar 즉시재개NOT_READY.** 예외직전로그/호출스택확보방법·접속범위와새실행범위를먼저확정해야한다. 기존승인은종료됐고새승인/관찰준비/Run ID/manifest필수. 기존4장면위치·Radar배치·판정기준불변. 이번서버/Client/RPC/Actor/주행0,방화벽/드라이버/전역변경0,commit/push/Notion0.

[진단과다음실행조건](docs/M3_LANE_SERVER_DIAGNOSIS_2026-10-12.md). 근거 `results/analysis/2026-10-12-lane-server-diagnosis/`. V1·과거actual·미커밋보존,HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. Baseline/속도제어PAUSED/C1~C3FAIL/C4미검증/overshootOPEN유지. 아래는과거기록이다.

---

## 2026-10-12 최신 — 환경 B 정지 Radar actual 시도 / 준비 중 서버 비정상 종료

**BLOCKED_PRECHECK(인프라 실패), Radar 관측 NOT_RUN.** 이번 사용자 준비 답변 후 서버1회 시작(PID12884,16:49:58 KST), 약103초 관찰에 추가 동명 프로세스PID12804가 나타나 `UNEXPECTED_RELATED_PROCESS` 차단. 서버는16:51:45경 exit−1073740791(0xC0000409), supervisor/preparation exit1로 종료됐다. 추가프로세스의역할·비로컬TCP연결1건과종료의인과관계는미확정이다.

우리Client/RPC·Town06전환·Runner·Actor/Radar생성·주행·차선변경0, 재시작0. A빈공간/B전방/C측면/D후방모두NOT_RUN, 수신률N/A, RISK/UNKNOWN/검출판정NOT_EVALUATED. 센서실패나성공으로판정하지않는다. 화면Show단계도도달하지않았다.

사후관련프로세스0/포트0, Actor미생성으로cleanup/World복원NOT_EXERCISED. **포트해제확인과정상서버종료는별개이며정상종료PASS아니다.** 원본로그·실패보존,226개실행소스hash변경0. 기존핵심오프라인29PASS/과거PIhash검사1FAIL도보존한다.

**다음:** 저장된시작·OS·종료근거의좁은진단과로컬접속범위/서버안정성확인계획. 이번에는추가실행·네트워크설정변경없이종료. 새정지관측은별도승인대상이고실제차선변경/CLEAR허용은NOT_READY유지.

[실제 시도 결과 및 준비 기록](docs/M3_LANE_RADAR_STATIC_ACTUAL_2026-10-12.md), 근거 `results/m3/m3lane-20261012-radar-static-01-checks/final-assessment.json`. V1/과거actual/기존미커밋보존,HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce,commit/push/Notion0. 속도제어PAUSED,C1~C3성능FAIL,C4actual미검증,overshootOPEN. 아래는과거시점기록이다.

---

## 2026-10-12 최신 — 환경 B 실제 Radar 정지 관측시험 준비 / 이번 관찰 준비 답변 대기

**PREPARED, actual NOT_RUN.** 사용자가 정지관측1세션을 승인했고, 새 화면 관찰 준비 답변 이후에만 서버 시작하도록 조건을 정했다. 이번 답변은 아직 확인되지 않아 서버/Client/RPC/주행/차선변경0이다. 과거 준비 답변을 재사용하지 않았다.

한 Ego/full brake와 Radar2개를 유지하고 A빈공간→B전방s80→C측면s60→D후방s40 표적을 하나씩 관측하는 얇은 실행 진입점·소유 표적 Adapter를 추가했다. 장면당 준비20+관측60frame, 총320frame; GT는 독립평가·정지감독 전용이다. 기존 session/launcher/창표시/cleanup을 별도 정지 scope로 재사용하며 서버/Runner각1회 한도다. CLEAR와 실제 차선변경 허용은 계속NOT_READY.

핵심최종29 PASS/exit0. 기존session 포함 초기47검사는46PASS/1FAIL/exit1: 실패는10/11 과거PI소스hash와 현재4파일의불일치이며 이번시작대비4파일변경0을확인했다. 원검사·FAIL보존, 전체PASS로표현하지않는다. 실제data/수신률/FRONT·SIDE·REAR검출/정리·서버종료는모두NOT_RUN.

예정Run `m3lane-20261012-radar-static-01`, checks에226실행파일manifest·UserReady=false 준비서식 저장. 실제시작예산0, raw/server미생성. **다음은이번관찰준비답변→기존사전검사→정지1세션→정리/서버종료확인**이다. 새주행·반복시험·튜닝은하지않는다.

상세: [정지시험 준비·검사·남은 조건](docs/M3_LANE_RADAR_STATIC_ACTUAL_2026-10-12.md). V1/과거actual/기존미커밋보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. commit/push/Notion0, 속도제어PAUSED·C1~C3 FAIL·C4 actual미검증·overshootOPEN 유지. 아래는과거시점기록이다.

---

## 2026-10-12 최신 — 환경 B 센서 위험 관측·Adapter 오프라인 연결

**구현 완료 범위:** 실제 CARLA Radar 측정 형식의 callback→수집→관측 생성→차선변경 차단→기존 Behavior/Baseline Controller 연결. 합성/대역 검증 **80 PASS, FAIL/ERROR/SKIP0, exit0**. 신규12+기존 차선변경12+직접 관련56. 실제 센서 생성/수신·CARLA 서버/Client/RPC/주행은 NOT_RUN이다.

- Town06 road40/lane−3→−4는 **차량 기준 오른쪽3.5m**다. 기존 전방30° Radar 및 과거 좌측−45° 배치로 측후방을 충족하지 못한다. 새 설정은 오른쪽 차체 밖(0,1.018360,.8)m에 yaw+45°/+135°, 수평120°/수직10°/range60m Radar2개. 기존 정적 차체 설정 사용, 이번 실제 재측정/센서 설치 없음. 초기27개 점의 명목 시야는27/27이나 실제 가시성·점밀도·가림 보증이 아니다.
- `lane_change_sensors.py`가 raw sensor identity/frame/time·고정 mount·동일 frame 센서 EgoState·age를 보존하고 FRONT/SIDE/REAR의 목표차선 반사체 위험을 생성한다. source/ID/시간/FOV 위반은INVALID, age>.1초는STALE, 빈 검출/누락/가림/다른차선/불명확함은UNKNOWN. 반사체를 차량으로 확정하지 않으며 **CLEAR는 생성하지 않는다**.
- 원시 radial velocity를 차선방향 속도로 바꾸지 않는다. 차량 `longitudinal_relative_speed_mps`/`ttc_s`는None. 3개 연속 단일반사점의 변화율·점 도달시간은 불확실한 진단값으로 별도 기록하고 위험/허용 판단에는 사용하지 않는다. 후방 반사체 자체가 RISK이므로 속도 추정이 없어도 차단한다.
- `LaneChangeSensorAdapter`는 기존 M2ControlAdapter의 GNSS/IMU·단일tick·cleanup을 재사용한다. 실제 구성은 RISK_ONLY_COLLECTION, MOCK 입력 거부, full brake 전용이다. 기존 `assess_safety`에 SENSOR_RISK_ONLY 차단 연결만 추가했으며 실제 CLEAR/EXECUTE 허용은 계속 **NOT_READY**다. 이동 중 위험의 경로방향 유지 제동은 보존했고 실제 안전성은 미검증이다.
- 첫 검사 fixture의 .15 vs3*.05 시각 차이로1FAIL, import된 기존 테스트12개 중복 수집이 있었다. fixture/수집만 수정, freshness 완화 없음. 초기 로그와 수정 결과 모두 보존했다.

**다음:** 별도 승인 후 ego road40/lane−3/s60 정지 상태에서 센서 수신→lane−4 앞s80/옆s60/뒤s40 표적을 각각 관측한다. 빈 공간UNKNOWN, 지정 표적RISK, 누락/가림차단을 먼저 확인한다. 후방 접근의 차량속도/TTC와 자유공간·이동 중 전체시야는 추가 근거가 필요하다. 정지 수집용 설정/Adapter API는 준비됐지만 session/launcher에 연결하는 얇은 실행 진입점과 실제 종료 검증이 남아 있다. 센서 검증만으로10km/h 차선변경을 허용하지 않는다.

기존 경로·설정·Baseline/신호/Urban/종점 소스·V1·실제 원본과 미커밋 작업 보존. HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, 이번commit/push/Notion수정 없음. 속도제어PAUSED, C1~C3 actualFAIL/C4 actualNOT_VERIFIED, overshoot/anti-windupOPEN, 최종A/B·35km/h·90% 목표 유지.

상세: [센서 관측 및 Adapter 구현·검증·정지 시험계획](docs/M3_LANE_SENSOR_ADAPTER_OFFLINE_2026-10-12.md). 근거 `results/analysis/2026-10-12-lane-sensors-offline/`. 아래는 과거 시점 기록이며 실행 승인으로 재사용하지 않는다.

---

## 2026-10-12 최신 — M3 체크포인트 저장 완료 / 환경 B 첫 오프라인 구현

**저장 완료:** 코드 `e99788835ff2b39ba2391293acfcf555d6285eb7`, 문서 `3fab800880613b4078c5a4f3629f2e76c90996cc`, V1 바이트 보존 보완 `1a41596742b8e3f911b3768eb3d0894581fc3fce`. 기존 GitHub main에 일반 push 완료, 실제 원격 main과 마지막 HEAD 일치 확인. Notion 기존 프로젝트 루트·목표·다음 단계 3페이지 최신화 및 재조회 확인. raw/영상/weights/환경/임시물과 무관한 이력은 로컬 보존이며 GitHub 백업 범위가 아니다. V1 519340bytes/SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94` 유지, 최종 Git blob도 원문 동일.

**환경 B 새 작업:** Town06 road40 / section0 / lane−3→−4, 같은 방향 점선 허용 구간 s40→170m. 5차 연결 경로(횡이동70→120, 안정화120→145), 초기 목표10km/h. Route·Behavior·Baseline Controller와 SensorEgoProvider 출력 계약을 재사용했다. 로컬 OpenDRIVE/Map 대조10점 통과, 좌표 최대오차0.000016002m. 새 기능12+기존 관련50=62 오프라인 PASS/exit0. 기본 임시폴더27ERROR는 원본 보존 후 프로젝트 내부 경로에서 동일 검사를 통과했다. 기하/합성 입력 결과이며 실제 폐루프 주행 성공이 아니다.

**아직 NOT_READY:** 목표차선 앞/옆/뒤의 검증된 센서 여유 판정 producer가 없어 실제 차선변경은 기본 차단된다. 명시적 MOCK 안전 입력만 오프라인 실행 허용. UNKNOWN/INVALID/STALE/위험은 차단하고 이동 중 위험은 경로 방향을 유지하며 제동·중단한다. 자동 복귀 없음. 현재 COMPLETE는 차선 안정화이며 실제 종점/cleanup 성공을 뜻하지 않는다. actual Adapter·센서 범위/가림·접근속도/시간범위·실제 추종과 긴급제동 검증이 다음 최소 작업이다.

**속도제어 PAUSED 유지:** C1/C2/C3 actual 성능 FAIL, C4 offline 완료·actual NOT_VERIFIED, overshoot 및 anti-windup OPEN, 기본 Baseline. M0/M1/M2 정의된 범위 완료, M3 부분 완료, M4/M5 미완료. 기존 Urban/Endpoint actual PASS 보존. 최종 환경A/B·35km/h·정상 IN_ODD90% 목표 유지.

새 다차선 코드와 이 최종 기록은 위 체크포인트 이후 **미커밋 작업으로 분리**했다. 이번 서버·Client·RPC·실제 주행·센서 배치·튜닝은 실행하지 않았다. 다음 실제 실행은 별도 승인과 센서/Adapter 선행조건 확인 뒤 계획한다.

상세: [다차선 구현·계약·검증·다음 계획](docs/M3_LANE_CHANGE_OFFLINE_2026-10-12.md), [저장 체크포인트](docs/M3_CHECKPOINT_2026-10-12.md). 아래는 과거 시점 기록이며 실행 승인으로 재사용하지 않는다.

---

## 2026-10-12 최신 — 속도제어 보류 / 환경 B 개발로 우선순위 전환

사용자 결정: C4 actual 비교와 추가 속도제어 개발은 **PAUSED**, 완료가 아니다. C1/C2/C3 실제 성능FAIL, C4 오프라인92PASS·actual NOT_VERIFIED, overshoot OPEN, 기본Baseline 유지. 최종35km/h·대표환경A/B·정상IN_ODD 성공률90% 목표 유지. M0/M1/M2는 정의된 범위 완료, M3부분완료, M4 ROS2/ScenarioRunner·M5반복평가 미완료다.

기존 Urban ego-only 신호/회전 및10/10 Endpoint 실제PASS를 보존한다. 다음은 **환경B 인접 같은방향 차선변경 경로·측후방 관측 유효성 기반 허용/거부의 최소 오프라인 구현**이다. 측후방 관측 미구현이면 NOT_READY로 actual 차선변경을 차단한다. 이번CARLA 서버/Client/RPC/실제주행·센서실배치·튜닝은 승인되지 않았다.

코드 체크포인트 `e99788835ff2b39ba2391293acfcf555d6285eb7`: 관련56개 소스/설정/테스트 선별커밋. HEAD 아카이브와 선별파일로 만든 별도 복원 작업사본에서 핵심62PASS/exit0, 커밋 내용과 검사사본 일치 확인. C4를 정식 성능PASS로 승격하지 않았다. 경량근거 `docs/checkpoints/M3_CHECKPOINT_2026-10-12.json`. GitHub main 사전조회는 기존HEAD8f9914a와일치했으며 아래 문서커밋 후 정상push 결과를 별도 기록한다. raw/영상/모델/환경/임시물은 로컬보존이며GitHub백업범위가 아니다. 새다차선코드는 이체크포인트와분리한다.

아래는 이전시점의계획·상태이며C4 actual 실행승인으로재사용하지않는다.

---

## 2026-10-12 최신 — Candidate 4 출력 감쇠 구현·오프라인 검증 완료

**M3 부분 완료. Candidate4 `near_target_rise_throttle`는 명시적 출력 정책으로 구현·오프라인 PASS, actual NOT_RUN/성능 NOT_VERIFIED. 기본 Baseline과 C1/C2/C3 실제 성능 FAIL 유지.**

- Baseline 적분/P/I 이후 T=T0×(1−w), brake 그대로. q=clip(1−e/.5,0,1), g=q²(3−2q), r=max(필터 상승률,0), w=.5×g×r/(r+2). timestamp 기반 필터τ=.1초. 초기 계수 한 세트이며 감쇠는 최대50%, 목표에서 먼 구간0. 기존 적분정책과 조합하지 않음.
- 신규10+관련82=92 PASS, FAIL/ERROR/SKIP0, exit0. 저장6개 주행의3,339명령/stamp/기존 내부상태와 metrics 정확 재현. 실제 Runner 생성/step/기록/평가 및 session 게이트는 합성 입력·프로세스 대역으로만 확인.
- C3 입력 고정 재계산:4.50초 Baseline throttle .462183→C4 .404793(원본C3 .442325);8.50초 Baseline .055438→C4 .039175. 원본C3는 brake .046707이므로 정책간 적분 차이를 구분해야 한다. C4 brake는 동일 입력 Baseline과559행 모두 동일. 새 차량 궤적/최고속도/도달/MAE 예측 아님.
- **미해결 위험:** 감쇠 후 출력은 기존 anti-windup에 반영되지 않는다. 감쇠 중 적분 증가19행/15초와 합성 장기 입력I상한2 도달 확인. 수치 경계·기존 저장 계약은 유지했으나 실제 효과 상쇄·회복 후 초과 위험은 미검증. 새로운 적분 정책·Kp/Ki 수정 없음.
- 초기 잡음 테스트의 큰 속도 점프 혼입1FAIL은 입력 분리로 수정. 이후 기존 테스트 cp949 디코딩10ERROR는 실행 프로세스 `-X utf8`로 동일92개 재검사 통과. 과거 로그·오류·기준을 보존했고 테스트 제외/전역설정 변경 없음.
- 다음: 새 승인·관찰 준비 후 기존 도구로20km/h 새Baseline1회→게이트→C4 1회. 설정/Runner/평가 연결 준비됐으나 실제 승인 미부여. 최고≤21·초과≤1초·도달≤5초·추종8개/진동/안전/종점 기준 유지. 최종35 목표,25→30→35 미검증.

상세: [Candidate4 구현·검증·실행 준비](docs/M3_PI_CANDIDATE4_OFFLINE_2026-10-12.md), 근거 `results/analysis/2026-10-12-pi-candidate4-offline/`. V1 원문·아래 V2 과거 기록·기존 미커밋/actual 원본 보존. HEAD8f9914a86d1f831563b457260b7f434609dbcb03,원격main NOT_VERIFIED. CARLA 서버/Client/RPC·튜닝·추가구현·commit/push 없이 이번 작업 종료. 아래는 이전 시점 기록이다.

---

## 2026-10-12 최신 — PI 이득·출력·차량 응답 통합 진단 완료 / 오늘 작업 종료

**M3 부분 완료, Baseline 기본값 및 C1/C2/C3 실제 성능 FAIL 유지. 이번은 저장 로그 분석만 수행했으며 Candidate4 구현·이득/설정/평가기준 변경·CARLA 서버/Client/RPC·추가 실험·튜닝·commit/push 없음.**

- 3개 비교 쌍의6개 주행을 첫 정상 throttle simulation time으로 정렬. 3,339개 명령/stamp와 C2/C3 기록 trace 정확 재현. 분석 정합성 확인이며 새 actual PASS가 아니다.
- C3 첫GT20 도달4.50초: 센서19.122803/GT20.015473km/h, P+.134016+I항.308309=throttle.442325. I상태1.712827, 다음50ms GT가속+5.936889m/s². 8.50초 최고21.954086에서 I1.363088, P−.292063+I항.245356=brake.046707; 이 명령은 최고속도 관측 뒤 적용된다.
- Baseline은15초 brake0인데도 반복 진동한다. 도달 후 출력포화는모두0이며 출력0경계는 코드상 연속. 양의 적분잔량·관측의 구간 평균 성격·비균일한 차량응답을 함께 고려해야 한다. 변속/엔진 상태의 실제 원인과 순수 지연시간은 미확정.
- **다음 개선 방향 하나: 센서 상승률에 따른 제한된 양의 출력 감쇠.** PI 계산 후 throttle을 직접·일시적으로 줄이고 적분은 보존하는 최소 설계다. 아직 구현/계수선정/성능검증 전. 초기 먼 구간·감속 회복에서는 부드럽게 해제하고, 적분 제한과의 정합성·잡음·도달지연 부작용을 확인해야 한다. 관측 전 급가속은 예측하지 못하므로21상한 개선도 가설이다.
- 다음 승인 시 위 방향의 최소 오프라인 구현→별도 승인 후 기존20km/h 기준 그대로 새 비교시험. 또 다른 적분정책을 자동 추가하지 않는다. 최종35km/h 목표 유지,25→30→35 확장은 미검증/보류.

상세: [통합 진단 및 한 가지 개선안](docs/M3_PI_INTEGRATED_RESPONSE_DIAGNOSIS_2026-10-12.md), 근거 `results/analysis/2026-10-12-pi-integrated-response/`. V1 원문·과거 실행원본·기존 미커밋 변경 보존. HEAD8f9914a86d1f831563b457260b7f434609dbcb03, 원격main NOT_VERIFIED. **오늘은 이 보고서와 상태 저장으로 종료하며 추가 구현·실행 없음.** 아래는 이전 시점의 기록이다.

---

## 2026-10-12 최신 — Candidate 3 실제 비교 완료 / 성능 FAIL

**M3 부분 완료 유지. 새 Baseline1회→게이트PASS→새C3 1회: 비교 유효성PASS, 두주행 기능·안전·종점·정리PASS, C3제어성능FAIL.** Run ID `m3pi-20261012-candidate3-baseline-01` / `m3pi-20261012-candidate3-candidate-01`, 서버2회·재시도0·실행중코드/계수/기준수정0.

- 시간창GT최고22.165569→21.954086km/h,센서22.120976→21.933110:21상한FAIL. GT초과3.50→3.05초:1초FAIL. GT도달4.50→4.50초(센서4.55):5초PASS.
- 추종8개모두악화. 시간창GT MAE/RMSE1.454916/1.554276→1.632211/1.753673km/h,후기창도악화. 직접가속/제동0→8회(1초최대2로해당기준PASS),센서경계통과13→12회(≤2 FAIL),불필요제동0.
- 첫억제1.40초·센서18.454836km/h,w=.054456. 첫GT초과4.50초I1.712827/throttle.442325,센서초과4.55초I1.590135/throttle.142454. GT최고8.50초I1.363088/brake.046707. 도달후미달7.00→7.45초,1초정착미확인.
- collision/INVALID/ABORT/SAFETY_STOP0,종점거리약.248262/.249044m·양속도0·21관측1초이상정지,cleanup·복원·Runner/서버exit0·포트해제PASS. 새실제명령549+559=1108개정확재현(C3 trace실제기록,Baseline I재구성). 과거82오프라인PASS/1682재현과별도결과다.
- **다음결정: 적분정책추가중단, PI이득·출력변환·차량동역학응답종합분석으로전환.** 새Candidate4·튜닝·추가실행없음. C3미채택,기본Baseline,과거C1/C2 FAIL유지.25→30→35확장보류·미검증. 이번승인실행은완료됐고다음실행은새승인필요.

상세: [실제 비교 결과](docs/M3_PI_CANDIDATE3_ACTUAL_2026-10-12.md), `results/m3/m3pi-20261012-candidate3-pair-01-checks/comparison.json` 및final-assessment/preservation-after.json. V1원문·기존미커밋·과거원본보존,316소스/설정/테스트불변,HEAD8f9914a86d1f831563b457260b7f434609dbcb03유지,원격main NOT_VERIFIED,commit/push없음. 아래는이전시점기록이다.

---

## 2026-10-12 최신 — Candidate 3 최소 구현·핵심 오프라인 검증 완료

**현재 M3 부분 완료. Candidate 3 `near_target_approach_rise`는 구현·오프라인 PASS, actual NOT_RUN/성능 NOT_VERIFIED. 기본정책은 Baseline이며 C1/C2 과거 실제 성능 FAIL을 유지한다.**

- C2 초기5초 양의 유입 억제 .308173m, 잔량/trial 감소 .378197m. 고정 입력에서 먼 구간 억제만 제거하면 명령 차이 적분 +.152517초이며 전체 억제 제거 차이의65.53%다. 실제 도달 지연의 인과 비율은 아니다. GT 차분도 초기 높은 상승률을 보였다.
- C3는 `q=clip(1-e/delta,0,1)`, `g=q*q*(3-2*q)`, `w3=g*w2`. 기존 δ=.5m/s/Tp=.2s/τa=.1s/τI=.75s 유지, 추가 상태·튜닝계수 없음. 20목표에서18.2 이하 억제0,18.2~20 연속 활성화. 초기 회복을 돕는 대신 최고속도 초과를 악화시킬 위험도 남는다.
- Controller·직선 plan/후보 평가 식별·session candidate3 선택 연결, 별도 `config/m3_pi_straight_candidate3.json`. Kp/Ki·안전·신호·센서·종료·평가기준과 기존3정책 보존.
- 핵심82 PASS(신규8+관련74), FAIL/ERROR/SKIP0, exit0. 최초 신규 session 테스트대역 파일 누락으로1FAIL 후 대역을 보완했으며 원본로그 보존. 실제 CARLA 실행 없음.
- 새 Baseline549+C2563=1112명령 우선 재현, C1570 포함 총1682개 명령·timestamp·I·trace 정확 일치. 원본metric3개와 최신comparison도 동일. 저장 입력 C3 명령 재계산은 실제 성능 예측이 아니다.
- 다음: 새 승인 후 fresh Baseline1회와 조건부C3 1회의20km/h 비교. 21상한/1초초과/5초도달/8추종/진동/안전 기준 유지. 결과가 같은 문제를 보이면 적분 변형 반복보다 PI이득·출력변환·차량응답을 함께 검토한다.25→30→35는 미검증, 단계별 기준·승인 필요.

상세: [집중 분석·구현·검증 및 다음 실행계획](docs/M3_PI_CANDIDATE3_OFFLINE_2026-10-12.md). 근거 `results/analysis/2026-10-12-pi-candidate3-offline/`. V1 원문, 기존 미커밋 내용·과거 실제 원본 보존. HEAD8f9914a86d1f831563b457260b7f434609dbcb03, 원격main NOT_VERIFIED, commit/push 없음. 아래는 이전 시점 기록이다.

---

# CHATGPT HANDOFF V2 — 최신 활성 인계

## 최신 결과 — 2026-10-12 기록 / 2026-10-11 Candidate 2 actual

**현재 M3 부분 완료. 새 Baseline 1회 + Candidate 2 1회 실제 비교 완료: 비교 유효성 PASS, 두 주행 기능·안전·종점·정리 PASS, Candidate 2 제어성능 FAIL.**

- Run ID: `m3pi-20261011-candidate2-baseline-01` / `m3pi-20261011-candidate2-candidate-01`. 각 새 세션, 서버 총2회, 재시도0. 사용자 이번 관찰 준비 답변을 확인해 실행했으며 과거 승인을 재사용하지 않았다.
- 시간창0~15초 GT 최고22.165569→21.736745km/h, 센서22.120976→21.691411km/h:21상한 FAIL. GT 초과3.50→1.00초는 Candidate 2 PASS(원값1.0000000149초, 기존1e-6초 허용오차).
- GT 도달4.50→7.15초, 센서4.50→7.20초:5초 기준 FAIL. GT 추종 MAE/RMSE1.454916/1.554276→1.478942/1.596559km/h. 거리·시간×센서·GT×MAE·RMSE 총8비교 모두 악화. 후기10~15초 오차도 악화.
- 첫 억제1.15초/센서14.11km/h. 목표 통과 순간 적분0 초기화는 없지만 조기 억제·도달 지연과 잔량·재가속이 공존. 원인 기여는 가설이며 개별 인과 입증 아님. 시간창 직접전환0→4회(1초 최대2, 해당기준 PASS), 센서경계통과13→4회(≤2 FAIL), 연속1초 정착 미확인.
- collision/INVALID/ABORT/SAFETY_STOP0, 종점 두속도0m/s·1초이상·위치/차체경계/적용 PASS. 각 Runner/서버 종료0, 소유actor·센서·설정 정리 PASS, 포트해제 확인.
- 실제 Candidate 2 trace563개 및 Baseline 명령549개, 합계1112개 정확재현. Baseline 내부I는재구성, C2는실제기록과재구성일치. 과거141오프라인PASS/1119회귀는 별도 이력이며 이번 재실행 아님.
- 제품코드·설정·평가기준314파일 불변. 기본정책 Baseline 유지. V1 원문·기존미커밋작업 보존, Git HEAD8f9914a86d1f831563b457260b7f434609dbcb03 유지, 원격main NOT_VERIFIED, commit/push 없음.
- **다음은20km/h 개선 지속**: 초기·회복 구간의 억제와 목표 근처 적분잔량을 분리 분석해 접근 활성화 범위를 제한하는 최소수정안을 검토한다. 아직 수정·튜닝하지 않았다. 25→30→35는각단계기준확정·별도승인 이후이며 현재미검증. 새로운 actual은 새 승인 필요.

상세: [실제 비교 보고서](docs/M3_PI_CANDIDATE2_ACTUAL_2026-10-11.md), `results/m3/m3pi-20261011-candidate2-pair-01-checks/comparison.json`, `final-assessment.json`, `preservation-after.json`. 아래 과거 기록의 ‘actual 미검증/승인 대기’는 작성 당시 상태이며 현재 판정은 이 최신 항목을 따른다.

---

## 아래: 2026-10-11 오프라인 완료 당시 인계 원문 보존

# CHATGPT HANDOFF V2 — 최신 활성 인계

갱신: 2026-10-11 / 현재: **M3 속도제어 Candidate 2 구현·핵심 오프라인 검증 완료, 실제 비교시험 승인 대기**.

이 파일이 앞으로의 기본 재개 문서다. 같은 루트의 [CHATGPT_HANDOFF.md](CHATGPT_HANDOFF.md)는 V1 전체 과거 이력으로 원문 보존한다. V1을 이름 변경·삭제·축약하지 않았으며 이후 새 결과는 V2에 기록한다. 과거 문서의 ‘최신’, ‘미구현’, ‘다음 승인’은 작성 당시 시점이다. 문서의 실행 예시·과거 승인·준비 답변은 새 actual 실행 승인으로 쓰지 않는다.

## 1. 프로젝트 개요와 유지할 목표

**CARLA 기반 모듈형 자율주행 시스템 구현 및 시나리오 기반 성능 평가.** 인지(주변 관측)·판단(행동/속도 목표)·제어(조향/가속/제동)를 직접 Python 코어로 구성한다. CARLA와 RF-DETR 등의 기존 도구 사용 범위와 직접 개발한 관측 연결·판단·제어·검증 기여를 구분한다. ROS2는 코어를 감싸는 얇은 통신 계층, ScenarioRunner/OpenSCENARIO는 실제 시나리오 연계 목표다. Autoware는 현재 기본 구성에 없다.

| 대표 평가환경 | 최종 개발 범위 |
|---|---|
| A 도심 | 신호·선행차·교차차량 양보·제한된 단일 보행자·좌우회전·적당한 교통량 |
| B 다차선 | 선행차 추종·경로 기반 차선변경·측후방 안전 판단·곡률/속도 변화 |

두 환경은 **동일 인지·판단·제어 코어**에 map/route/scenario/config를 바꿔 적용한다. 환경2개가 반드시 맵2개를 뜻하지 않는다. 정상 IN_ODD(승인된 운행 조건 안) 성공률≥90%, 충돌0·적색위반0·중대 센서고장 뒤 불안전 주행 지속0을 별도 목표로 둔다. 반복 수는 파일럿 실행시간·분산 확인 후 본 평가 전에 확정한다. 과거3환경/99%/100회 문구는 현재 확정 기준이 아니다.

**최종 clear 조건 목표속도35km/h는 미달성 목표. 현재20km/h는 속도제어 중간 검증 단계**다. 20 통과 후25→30→35로 확대하되 단계별 최고속도·도달시간·정지거리·안전·반복 기준은 실행 전에 별도로 정의한다. 내부 완성 목표12월10일에 맞춰 기존 약속을 구현·증명하는 데 집중한다.

Core: 출발지/목적지 경로 생성·추종, 선행차 감속/정지, 신호 정지/재출발, 경로 기반 차선변경과 측후방 확인, 교차차량 양보, 비신호 횡단보도 단일 보행자의 충돌위험 시 감속/정지 및 이탈 확인 후 재출발, 목적지 정지, ODD/fault 대응, ROS2 thin wrapper, ScenarioRunner/OpenSCENARIO 최소 실제 실행, 재현 가능한 반복평가·실패 분석. 동적 재탐색·악천후 확대·공격적 gap acceptance는 확장 후보이며 LiDAR는 Core 제외. 정확한 최종 센서 수·배치, Town15 도입은 미확정이다.

10/8 발표 뒤 신규 기능·Core·정량 목표 변경은 없다는 사용자 지침을 유지한다. 구현량·실제 실행·팀원별 이해·검증 증거가 중요하다는 피드백이며 특정 화자 귀속이나 공식 신규 요구로 확대하지 않는다. 상세 [개발 재개 점검](docs/DEVELOPMENT_RESUME_2026-10-10.md).

## 2. 실제 개발 상태 — M0~M5

| 단계 | 상태 및 제한 |
|---|---|
| M0 | 완료 이력 보존. 재초기화 대상 아님 |
| M1 | GT(Ground Truth, 시뮬레이터 정답) 기반 경로·제어 폐루프의 정의된 범위 완료. 센서 인지 완료로 부르지 않음 |
| M2 | GNSS/IMU EgoState를 실제 제어에 쓰는 센서 폐루프 완료(정의된 범위). Town02 약90m/20km/h N0정상3/3·편차2/2·N1세seed3/3 및 GNSS availability loss 안전중단. [공식 범위](docs/M2_COMPLETE_2026-09-21.md). Town04 완만곡선 별도 제한 검증 이력은 V1 참조 |
| M3 | **전체 미완료**. 제한된 직선 lead·signal·Combined·Urban ego-only 및 목적지 정지 actual 존재. 최고속도/추종 개선과 Urban lead 통합, 나머지 Core 미완료 |
| M4 | ROS2 thin wrapper 및 ScenarioRunner/OpenSCENARIO 실제 코어 통합 미검증. 설치 가능성만으로 통합 완료 처리 금지 |
| M5 | 두 대표환경의 Baseline/Ablation/Proposed 비교·최종 반복평가 미완료 |

인지·통합의 검증 경계:

- 선행차: 전방 RGB/Radar 기반 센서 관측, 제한된 직선 FOLLOW 및 정지 선행차 대응. [9/27 정지차 PASS](docs/M3_D2_NO_CATCH_UP_2026-09-27.md)는 `m3d2-20260927-stopped-lead-04` 한 번의 제한 통합이다. 9/23 원본·corrected·retry03 세 FAIL을 소급 변경하지 않는다. 일반 차량 추종·곡선 앞차 완료가 아니다.
- 신호: RGB ROI(영상 영역)/HSV(색상·채도·명도) 분류, static/session 신호 연결, source/frame/timestamp/freshness 및 서로 다른 fresh GREEN2 검증. 지정된 지도·신호·조건의 실제 검증이며 범용 조도/가림 인식 완료가 아니다. [신호 실제 검증](docs/M3_SIGNAL_CONTROL_2026-09-29.md).
- Combined: [GREEN+정지 앞차/재출발](docs/M3_COMBINED_CORRECTED_2026-09-30.md), [RED+움직이는 앞차의 신호 제한](docs/M3_COMBINED_RED_512_2026-09-30.md) actual. detector384/명시적512 등의 조건을 구분한다. 직선 전제의 결과를 Urban 곡선 lead로 확대하지 않는다.
- **곡선 lead는 RESEARCH/PAUSED**. Urban 성공 run은 lead OFF. 측후방 계약의 오프라인 존재가 실제 차선변경 완료를 뜻하지 않는다. 범용 출발지/목적지 planner, route-driven 차선변경/측후방, 교차차량, 제한 보행자, 통합 ODD/fault 상태관리가 남아 있다.

## 3. Urban 실제 근거와 Endpoint

| 실제 실행 | 판정과 정확한 범위 |
|---|---|
| `m3urban-20261002-ego-only-02` | LIMITED ACTUAL PASS. A RED→GREEN2→약90.37° 좌회전→B RED 정지. lead OFF, endpoint 당시 NOT_EXERCISED, GTmax22.040094km/h, B UNKNOWN8cycle. collision/INVALID/ABORT0. [보고서](docs/M3_URBAN_EGO_ONLY_CORRECTED_ACTUAL_2026-10-02.md) |
| 10/3 시연 | DEMO/VIDEO_CAPTURE_REPRODUCTION. 10/2 정량 검증 대체 아님. 최종 OBS 파일/화질은 별도 미확인 |
| `m3urban-20261010-endpoint-01` | **Baseline ego-only Endpoint actual PASS**. A RED20.90s→GREEN2→좌회전90.04°→B RED26.50s→GREEN2/B 통과→종점 정지. [보고서](docs/M3_URBAN_ENDPOINT_ACTUAL_2026-10-10.md) |
| `m3urban-20261010-endpoint-pi-release-01` | C1 **주행 기능 PASS / PI 성능 NOT_EVALUATED·NOT_COMPARABLE / 종합 D**. 초기 A 신호 안전정지로 고정 CRUISE 비교창 불충족. 전체 관측 GTmax21.668653km/h지만 공식 성능 개선 PASS 아님. [보고서](docs/M3_URBAN_PI_INTEGRAL_RELEASE_ACTUAL_2026-10-10.md) |

10/10 Baseline Endpoint: 센서/GT 종점거리 각0.249176m, 최종속도0/0m/s,21표본1.000000015s 정지. collision/INVALID/ABORT/관측적색위반0, 명령1691/1691/1691, 차체 최소여유+0.443895m, cleanup/복원/runner·server exit0. **센서 최고22.019349 / GT22.040094km/h overshoot는 OPEN**. SAFETY_STOP24=A UNKNOWN2+B UNKNOWN19+GREEN1대기3이며 원관측 invalid도 별도 존재한다. ROI/가림·HSV의 독립 원인은 미확정이다. fault 주입을 모두 검증했다는 뜻이 아니다.

종료모드: 기존 `config/m3_urban_ego_only.json`은 B-stop을 보존한다. 별도 `config/m3_urban_ego_endpoint.json`은 B RED에서 완료하지 않고 GREEN2→B통과→목적지 정지까지 요구한다. `EndpointCompletion.observe`는 두 속도≤.2m/s 연속≥1s, 센서/GT 평면거리 및 경로잔여≤.5m, 승인 차체 경계, 명령 실제 적용, 정상 endpoint 상태를 검사하고 cleanup/복원/server exit를 별도로 확인한다. 원본 `PASS_PENDING_SERVER_EXIT`는 수정하지 않고 별도 assessment를 읽는다.

원본: [Baseline Endpoint raw](results/m3/m3urban-20261010-endpoint-01/), [최종 checks](results/m3/m3urban-20261010-endpoint-01-checks/), [Urban C1 checks](results/m3/m3urban-20261010-endpoint-pi-release-01-checks/).

## 4. PI 제어 개발 — 기본값과 실제 FAIL 보존

Controller는 bounded PI(적분값을 제한하는 비례·적분 제어)이며 PID가 아니다. Kp=.55, Ki=.18, 적분±2, 기존 포화 시 저장 규칙·출력상한·조향을 유지한다.

| 정책 | 선택 이름 / 상태 |
|---|---|
| Baseline | `baseline` — **Controller 기본값 유지**, 기존 PI |
| Candidate 1 | `release_positive_on_target` — 목표 통과 시 양의 적분을 즉시 해제. 별도 보존, 직선 실제 성능 FAIL, 미채택 |
| Candidate 2 | `approach_rise_continuous` — 목표 접근·상승 추세에 따른 연속 양의 적분 억제. **이번 구현·오프라인 검증 완료, 실제 성능 NOT_VERIFIED** |

유효 actual 비교는 10/11 `m3pi-20261011-straight-baseline-05`와 `m3pi-20261011-straight-candidate-05`다. 둘 다 기능 PASS, 비교조건 유효, 서버 정상 종료. Candidate 1 성능 FAIL이며 Baseline 역시 아래 후보 성능목표를 충족한 것이 아니다.

| 기존 actual 15초창 | Baseline | Candidate 1 |
|---|---:|---:|
| GT 최고속도 km/h | 22.165569 | 21.827316 |
| GT>20km/h 시간 s | 3.500000 | 1.450000 |
| 최초 GT 목표도달 s | 4.500000 | 4.500000 |
| 도달후 GT MAE km/h | 1.454916 | 1.895795 |
| 도달후 GT RMSE km/h | 1.554276 | 2.096513 |
| 유의미 가속↔제동 전환 | 0 | 5 |

MAE는 평균 절대오차, RMSE는 제곱오차 평균의 제곱근이다. 공간/시간×센서/GT×두 오차지표의 **8개 비교 모두 C1 악화**. 목표 경계통과13→6이며 후보 기준2회를 넘는다. collision/INVALID/ABORT/SAFETY_STOP 각0, 명령549/570개, 각 종점속도0/0·1초 유지. 이 한 쌍으로 강건성·성공률을 주장하지 않는다.

확인된 계산 원인: 첫 적분 해제4.50초에는 GT21.278332km/h로 이미21을 초과했다. 양의 I1.800760을 없애면서 동일 입력의 throttle .195756 대신 brake .128381이 생겼다. 이후8.65/12.60초 해제가 반복됐다. 목표미달 체류7.00→9.05초와 오차 기여 악화를 재구성했다. 차량 엔진/기어·액추에이터 지연의 독립 원인은 미확정이며 ‘모든 진동이 변속 때문’이라고 단정하지 않는다. GNSS 차분속도의 구간평균 성격은 stale 증거와 다르다. [원인 분석·당시 수식 설계](docs/M3_PI_TRACKING_CAUSE_AND_NEXT_POLICY_2026-10-11.md).

actual 원본 [Baseline](results/m3/m3pi-20261011-straight-baseline-05/), [C1](results/m3/m3pi-20261011-straight-candidate-05/), [pair checks](results/m3/m3pi-20261011-straight-pair-04-checks/), [실행 보고서](docs/M3_PI_STRAIGHT_SESSION_REPAIR_ACTUAL_2026-10-11.md). pair 폴더명은04이지만 유효 주행은05다. 그 이전 RPC/관찰기/인자/UTC 창 검사 차단·실패도 원본대로 보존하며 성능 FAIL과 구분한다.

## 5. Candidate 2 이번 구현과 검증

현재·직전 센서속도와 실제 timestamp 차이 h로 부호 있는 상승률을 지수 필터링하고 양의 부분 a+만 사용한다. `e=목표−센서속도`, `w=clip((δ+Tp*a+−e)/δ,0,1)*clip(Tp*a+/δ,0,1)`. 양의 적분 유입을 `(1-w)`배로 줄이고 `w*(1-exp(-h/τI))` 비율로 양의 trial 잔량을 줄인다. 목표 통과 자체로 I를0으로 만들지 않는다. 상승이 약해지거나 하강하면 w가 줄어 정상 적분이 회복을 담당한다. P와 출력 산술은 유지하며 GT/미래입력은 없다.

고정 초기값: δ=.5m/s, Tp=.2s, 필터τa=.1s, 감소τI=.75s. 한 세트만 선택, 파라미터 탐색 없음. 정상dt.05에서 최대 잔량감소 약6.45%/cycle. dt·연속frame·시간일치·유한성 검증, stop/invalid/목표없음 및 목표변경의 새 상태 초기화가 있다. 기존 목표하향 시 I 처리와 모든 안전 우선권을 유지한다. 빠른 상승에서는 고정 폭보다 멀리서 억제될 수 있어 도달 지연 위험이 남는다.

**최종 오프라인 141 PASS, FAIL/ERROR/SKIP0, exit0**(신규15+관련126). 기본 PI/C1/Urban 신호·Endpoint/직선 Runner/평가기/예외·정리 회귀 포함. 기존1,119명령·timestamp·내부적분과 과거 metric/pair JSON 완전 동일. 최초 신규 부동소수 비교 FAIL1과 cp949 읽기 ERROR10은 로그를 남기고 신규 테스트 허용오차 및 프로세스 UTF-8 옵션으로 해결했다. 기존 테스트나 평가 기준을 완화하지 않았다.

저장 과거 입력에서 C2 명령을 재계산한 진단도 저장했다. 첫 통과에서 I1.215319가 남고 throttle .092443/brake0이 계산됐다. **과거 차량 궤적에 대한 명령 재계산일 뿐 C2 최고속도·MAE 개선 실측이 아니다**. 새 차량 모델·성능 예측 PASS 없음. 실제 C2/35km/h 모두 NOT_RUN·NOT_VERIFIED.

설정: [m3_pi_straight_candidate2.json](config/m3_pi_straight_candidate2.json), [핵심 테스트](tests/test_controller_approach_integral.py), [구현·수식·검사·actual 계획](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md), [이번 전체 오프라인 근거](results/analysis/2026-10-11-pi-candidate2-offline/).

## 6. 핵심 코드·데이터 흐름

```text
CARLA sensors → Adapter/collector → SensorEgoProvider(GNSS/IMU) → EgoState
RGB/Radar → 신호·lead 관측(source/frame/time/validity) → WorldState
Route + WorldState → 행동/신호·lead·곡률·endpoint 속도제약 → MotionTarget
Controller.step → ControlCommand → Adapter.apply_control → 다음 sensor tick
GT → 별도 평가·로그·차체 안전감독·종료 검사 (정상 제어 입력 대체 금지)
```

| 실제 파일 | 역할/주요 경계 |
|---|---|
| `src/autonomy/types.py`, `sensor_contract.py` | 내부 단위 m/m·s⁻¹/s/rad, Stamp/source/time/frame/validity와 데이터 계약 |
| `src/autonomy/localization.py` | `SensorEgoProvider.update` GNSS/IMU 자기상태·차분속도 |
| `src/autonomy/route.py` | `Route.project/at` 경로 투영·추종점. 범용 목적지 planner와 구별 |
| `src/autonomy/behavior.py`, `m3_urban.py` | `decide`, `constrained_target` 제약 합성·MotionTarget |
| `src/autonomy/m3_urban_ego.py` | `UrbanEgoControl.step`, 신호 cache/binding·경로/센서 상태 결합 |
| `src/autonomy/controller.py` | PI 세 정책, 조향, endpoint 속도 함수. C2는 명시적 파라미터 필수 |
| `src/autonomy/m3_urban_completion.py` | `termination_mode`, `EndpointCompletion` 평가용 완료·실패 원인 |
| `src/autonomy/adapters/m3_urban_ego.py`, `pi_straight_adapter.py` | Urban/직선 CARLA 경계. 객체를 코어 밖에서 변환 |
| `src/autonomy/m3_pi_straight.py`, `m3_pi_metrics.py`, `pi_trial_io.py` | 계획 비교/Controller 생성, 고정 지표·판정, 독점 생성 파일/partial 보존 |
| `scripts/run_m3_urban_ego.py`, `run_m3_pi_straight.py` | 실행 생명주기, 명령 시도/반환/완료 기록, finally 제동/cleanup/복원 |
| `scripts/evaluate_m3_pi_straight.py` | 저장된 새 두 run의 오프라인 비교. 프로세스 exit0만으로 성능 PASS 판단 금지 |

신호 관련성/사전관측 경계·fresh GREEN2·신호 누락/stale/UNKNOWN 정책은 유지한다. 앞차 대상 없음과 관측 실패를 구분한다. 기존 `MotionTarget`·bounded PI·gain/감속/분류 threshold·freshness·안전 감독은 이번 C2 작업에서 바꾸지 않았다. 직선 시험은 신호를 가짜 GREEN으로 만들지 않고 승인 경로의 정적 부재+live 중단 감독을 쓴다.

실행 도구: `scripts/start_m1_town02.ps1` launcher, `invoke_m3_pi_session.ps1` session, `m3_pi_session.py` precheck/run/assess, `invoke_m3_pi_preparation.ps1` 독립 PowerShell caller, `observe_m3_pi_preparation.ps1` 준비 관찰, `m3_pi_window.ps1` 소유 창 표시/종료. `Policy=baseline/candidate/candidate2`가 각 직선 JSON으로 연결된다. C2도 새 Baseline gate 없이는 시작 금지다.

중요 설정: `config/m3_pi_straight_baseline.json`, `m3_pi_straight_candidate.json`(C1), `m3_pi_straight_candidate2.json`, `m3_pi_straight_route.json`, `m3_pi_straight_criteria.json`. Urban은 `config/m3_urban_ego_only.json`, `m3_urban_ego_endpoint.json`, `m3_urban_ego_endpoint_pi_release.json`을 구분한다.

## 7. 다음 작업과 완료 기준

**다음 한 가지: 별도 승인 후 동일 현 소스의 fresh Baseline–Candidate 2 20km/h 직선 실제 비교 한 쌍.** 과거 baseline-05는 원인 참고용이며 새 소스와 공식 pair로 쓰지 않는다. 이번 승인 범위는 오프라인 구현·검증 및 V2 작성으로 소진했으며 실제 실행은 시작하지 않았다.

기존20 기준 유지: 40.1m/15초 두 창에서 GT·센서최고≤21km/h, GT>20≤1s, GT도달≤5s, GT도달 후 공간/시간×GT/센서×MAE/RMSE8개 모두 Baseline 이하. 불필요 제동(max(sensor,GT)≤19.5km/h에서 brake>0)0, 유의미 throttle↔brake(≥.01) 전환은 반개구간1초당4회 미만, 센서 목표 경계통과≤2. ±.5km/h1초 정착은 진단이며 필수 gate로 바꾸지 않는다. 유효조건·안전·명령·종점·정리·server exit도 필수다.

Baseline 기능/비교조건 실패면 Candidate를 실행하지 않는다. Candidate가 유효창에서 기준을 못 맞추면 성능 FAIL, 조건·주행 실패면 그 원인대로 별도 기록한다. 문턱 변경/표본 삭제/창 이동/자동 튜닝 재시도로 PASS를 만들지 않는다. 실행 계획/정확한 인자는 [이번 구현 보고서 5절](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md)에 있다.

이후20 통과·반복성 확인→Urban 신호/곡률/endpoint 회귀→25/30/35 단계별 기준 확정·실행. Urban lead는 곡선 거리/속도 인지 검증에 의존한다. ROS2 통신·ScenarioRunner/OpenSCENARIO 최소 실행 가능성은 이 작업들과 조기에 별도 점검하되 설치와 통합 완료를 구별한다. 남은 lane change/측후방·yield/pedestrian·ODD 및 두 환경 M5가 일정의 큰 위험이다. 팀원별 코드 이해·독립 재현·다른 사람 검토를 갖추되 이름/인원을 추정해 배정하지 않는다.

## 8. 개발 환경과 재개 방법

- 프로젝트: `C:/Users/thk0631/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex`. ZIP의 project/는 과거 사본이므로 현재 트리에 덮어쓰지 않는다.
- Windows CARLA 설치 `D:/CARLA/0.9.16`, 기존 서버 exe `D:/CARLA/0.9.16/CarlaUE4/Binaries/Win64/CarlaUE4-Win64-Shipping.exe`. Python `D:/CARLA/client-check/Scripts/python.exe`(3.12.14), 기존 client/server0.9.16. 이번에는 CARLA 모듈 import/Client/RPC로 다시 확인하지 않았다.
- 오프라인 검사에는 `-B -X utf8`, 프로젝트 내부 새 격리 TEMP/TMP를 사용한다. 기존 Windows 권한·전역 환경·OneDrive 설정 변경 없음. 핵심 import/테스트는 CARLA/ROS2 없이 동작해야 한다.
- 이전 lead/Combined 추론은 WSL 환경을 쓴 이력이 있으나 이번 직선 PI는 Windows·lead/추론 OFF다. 과거 gateway/weights/배포판 경로를 새 승인 없이 실행하지 않는다. 관련 정확한 버전·명령은 각 actual 보고서 참조.
- HEAD/main `8f9914a86d1f831563b457260b7f434609dbcb03`. **GitHub 실제 main NOT_VERIFIED**. 로컬 origin/main과 실제 원격이 같다고 가정하지 않는다. 이번 commit/push/stage/설치 없음.
- 작업 시작 tracked modified12/untracked138, Git 가시657파일. 기존 미커밋 작업을 보존하면서 이번 C2 관련 변경을 추가했다. 새 대화에서는 `git status`와 미커밋 차이·lock부터 다시 읽는다. 최종 변경/해시 목록은 [preservation-after.json](results/analysis/2026-10-11-pi-candidate2-offline/preservation-after.json)을 기준으로 확인한다.
- actual마다 fresh session, tick 주체 하나, dt.05/NO_CATCH_UP, 실제 창/콘솔·PID/exe/생성시각·포트 소유권, 지도·actor0·원본 설정을 확인한다. 자신이 만든 actor만 정리하고 설정/날씨/관찰자/지도 복원과 서버 정상 종료를 독립 확인한다. 과거 준비 게이트·PID·인자·서버 receipt 재사용 금지. Source manifest 변경 시 새 비교 기준점을 준비한다.

읽기 순서: **AGENTS.md → 이 V2 → PROJECT.md/STATUS.md/NEXT_ACTIONS.md → 이번 구현 보고서 → 필요한 실제 원본·V1**. STATUS 등의 상단이 현재이고 아래는 누적 과거다. 과거 자동화/실행 승인은 현 작업 권한이 아니다. 사용자 지시에서 새 범위를 확인하고 최소 작업부터 이어간다.

안전한 설정 확인 명령(시뮬레이터 호출 없음):

```powershell
& 'D:/CARLA/client-check/Scripts/python.exe' -B -X utf8 scripts/run_m3_pi_straight.py --config config/m3_pi_straight_candidate2.json
```

이번 테스트의 정확한141개 명령·1,119 재생 스크립트 및 결과는 [구현 보고서 3절](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md)에 있다. 산출물을 덮어쓰지 않도록 재검사에는 새 출력 경로를 쓴다.

## 9. V1·원본 보존과 운영

V1 [CHATGPT_HANDOFF.md](CHATGPT_HANDOFF.md)는 **519,340bytes / SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94`**를 유지한다. 상세 의사결정·실패·코드 수정·실험 이력이 필요할 때 V1과 원본 보고서를 함께 읽는다. V2에 요약했어도 원문은 삭제되지 않았다. 앞으로 V1에 새 결과를 계속 누적하지 않는다.

과거 성공/실패 result·config·tests를 성공으로 소급 수정하지 않는다. 원격 Git은 로컬 대용량 results의 전체 백업이 아니며 OneDrive 경로만으로 동기화 완료를 주장하지 않는다. [DEVELOPMENT_LOG](docs/DEVELOPMENT_LOG.md), [DECISIONS](docs/DECISIONS.md)는 누적 기록이며 발표 자료는 [PRESENTATION_EVIDENCE_PLAN](docs/PRESENTATION_EVIDENCE_PLAN.md)에 따라 구현·검증 수준을 구분한다. 새 기능은 모의 입력 PASS만으로 actual 완료로 부르지 않는다.
