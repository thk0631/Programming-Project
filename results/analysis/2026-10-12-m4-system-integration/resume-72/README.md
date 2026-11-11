# 재개72 최종 결과 — 준비 알림 형식 오류 / 실제 0/3 / M3 별도 기능 연결

## 최우선 실제 결과

1. 정상 **0/3주기**.
2. 실제 원격 Controller.step **0회**.
3. 정상 consume/apply/readback **각0**, phase ACK **0**, 양의 최종 throttle **0**.
4. FUNCTIONAL_DIAGNOSTIC 및 STRICT_CYCLE 모두 **NOT_RUN**. CYCLE_DEADLINE 재발 여부와 R67 해시 이동 효과 **NOT_VERIFIED**.
5. 다음 M4 핵심은 **수정된 공식 알림 writer를 사용하여 센서→원격 Controller→차량 readback 3주기를 실제로 확인하는 것**. 새 승인 필요. M3는 실제 footprint/불확실성 및 독립 자유공간 생산자가 남았다.

Run `m4sr-live3-dd03a5daaec64769be063d3f3065bc54`. 전체 **LIVE3_PREFLIGHT_BLOCKED**. 이번 시도의 실패를 UAC 취소, CARLA 또는 DDS 실패로 분류하지 않는다.

## 실제 실행과 최초 차단 (CONFIRMED)

Windows 공식 진입점 `invoke_m4_live3_preparation.ps1 -Execute`를 새 Run/승인으로 1회 호출했다. WSL 신규1, holder1, readonly Plan1, peer/core **import 전용** 프로세스2개가 성공했다. Ubuntu 주소172.29.86.81/20, Windows172.29.80.1/20, NAT 일치. peer SR venv와 core `/usr/bin/python3`에서 rclpy/Humble/Fast DDS/Clock import PASS. ROS Context·DDS participant0이다.

14:43:07 KST `ALL_PREFLIGHT_GATES_PASS` 이후 Codex가 UAC 사전 알림을 사용자에게 전달하고 작성한 `uac-notification-delivered.json`은 **`RunId`** 키를 사용했다. 공식 consumer는 **`$message.run_id`**를 요구하므로 StrictMode가 "The property 'run_id' cannot be found..." 예외를 냈다. underscore 차이가 직접 원인이며, 사용자 조작이나 OS 확인창 문제가 아니다. **제가 작성한 전달 파일 오류**다. 이 원본은 수정하지 않았다.

`Require-Live before-actual`·`actual-wrapper-invocation`보다 앞에서 중단됐다. UAC Apply/Restore0, CARLA0, RPC0, SR0, ROS2 peer/core0, 인지0, 센서0, 차량명령0이다. 실행기 exit1, `ActualWrapperExitCode=null`. 준비는 NETWORK_PREFLIGHT_PASS였지만 전체 actual 준비는 FAIL이다. 기존 R71 RPC PASS를 이번 RPC 결과로 사용하지 않는다.

## 종료·보존

- holder WindowsPID14396 / LinuxPID304, OWNER_STOP LF, exit0. import WindowsPID10576/22640 각각 exit0, Context0.
- 소유PID3개 독립 조회 잔존0. 강제종료0, 타 소유 프로세스 종료0.
- 초기Ubuntu Stopped → holder 종료 직후Running → **14:43:57 KST 독립 `wsl --list --verbose`: Stopped**.
- 방화벽 before/after 동일, 앱 WER 키 이전·이후없음. 적용0이므로 **UNCHANGED**, Restore PASS라고 표현하지 않는다.
- CARLA프로세스/연결0. 서버exit·Actor/World복원·차량제동은 **NOT_RUN**.
- WSL1회 예산 소진, 같은Run/승인 재사용금지. 자동재시도0. 실제 서버 예산 미사용을 이유로 WSL을 다시 기동하지 않았다.
- 실행 소스290·helper6은 종료 후 불변 확인. 이후 변경은 별도 구간으로 기록했다. 실제 폴더51개 파일 SHA를 보존했다.

## 실행 전 운영 구현: functional_v2 (오프라인 검증만)

기존 v1/default/direct/FOLLOW/C7 계약은 유지했다. 새 `phase_brake_only_live3_functional_v2`를 명시적으로 승인·선택한 경우만 정상 CYCLE/요청 상한10초를 적용한다. 기본0.2초는 그대로이며, 결과에서는 strict0.2초와 기능진단을 분리한다.

| 경계 | 변경·유지 |
|---|---|
| `scenario_live3_authority.py` | v2 별도 허용목록; 동일 PHASE_BRAKE_ONLY·3주기·가속0·600/20초 권한 |
| `scenario_phase.py: PhaseGuard` | sealed actual authority 또는 명시적 offline profile로 생성 전 budget 확정. peer/core CYCLE와 pending timeout10초, 기본.2초 |
| `RemotePhase.receive`, `PhaseContract.begin_request` | BEGIN 이전부터 END ACK 각 책임 완료까지 고정 budget; 주기 중 갱신 없음 |
| `scenario_dds.py: SteadyGuard.commit_consume`, `ScenarioDdsPeer.observe` | 소비 확정 직전 독립 reply timeout도 동일 budget; 유한 poll상한 조정. legacy .2초 유지, strict deadline 별도 기록 |
| `scenario_live3_runtime.py` | offline/actual peer와 core 조립 연결, 기존 기능형 startup 진단 유지 |
| `scenario_diagnostic.py`, `scenario_runtime.py`, `run_m4_scenario.py`, `invoke_m4_scenario_session.ps1`, `m4_live3_delivery.py` | 동일 명시적 v2 선택 연결, 다른 권한/manifest 검사 유지 |

Abort확인.2초, guard.05초, PREPARE2초(기존 최초startup 진단 예외 제외), strict `>` 비교, source/frame/time/World, 센서 simulation freshness, outstanding/consume/step1회, 단일SRtick, full-brake override, 고정600초·정리20초 유지. v2로 실제 성능이 개선됐다는 근거는 아직 없다.

RPC PASS→Show→SR의 모든 기존 차단 경계를 읽었다: gate status/Run/PID → Show 공식receipt/PID/exe/생성시각/endpoint/World/300초창 → 실제가시성 → diagnostics independentreadback → 현재 소유snapshot/foreignPID/fatal → authority/manifest/approvalSHA → dispatch RPC WorldID → Runtime 초기World 비교. Live3 Show에만 공식RPC증거를 전달하며 legacy Listen 기준으로 되돌아가는 추가 조건은 없었다. 원본 R71 RPC/enum/null 자료와 실제PS/native대역13 검사 PASS. R72에서는 해당 actual 단계까지 도달하지 않았다.

## 종료 후 최소 전달 수정

`scripts/m4_live3_delivery.py: write_uac_notification` 및 CLI `--notify-uac`를 추가했다. 새로운 준비체계가 아니라 기존 알림 파일의 정확한 `run_id` writer이다. 현재 delivery·readiness 확인, 이미 종료/진입한Run 거부, 단일쓰기·readback을 수행한다. 이 함수는 사용자 알림 이후에만 호출하며 UAC 승인이나 실행권한을 만들어 내지 않는다. 실제 실패 파일을 수정하거나 이번Run을 다시 release하지 않았다.

최초 오류 파일을 실제 PowerShell consumer문장에 넣어 동일 오류를 재현했다. 새 writer 결과는 같은문장을 통과한다. UAC/WSL없는 대역2개+Python3개 PASS. 종료 후 운영변경은 이 파일1개이며 `post-execution-implementation.diff`와 새 manifest로 구분했다.

## 종료 후 M3 기능 (별도 영역)

`experiments/m3_conflict_tracking/producer.py`와 관련 검사/README를 추가했다. 운영 M4 frozen소스, Controller, RF-DETR, 센서기준을 변경하지 않았다.

- R71 현재 RGB/Radar/4-origin 자료형을 재사용하여 class·bbox겹침·world표면점의 유일대응으로 **잠정 센서 후보ID**를 유지한다. 프레임단절·모호성·클래스변화·관측소실을 ID증거로 삼지 않는다.
- 표면점 평균은 연결용이며 객체중심/속도가 아니다. 독립 footprint producer의 현재measurement ID·센서출처·완전한크기·오차·좌표계 근거가 있어야 두연속 중심에서 Cartesian 이동을 구한다. radial velocity 대입0.
- 같은 위험ID의 완전한footprint+오차가 밖에서 관측돼야 이탈을 표시한다. 미해결ID는 계속 보존하여 소실을 이탈로 바꾸지 않는다.
- 독립 `FreeSpace` packet의 현재frame/time·명시적구역전체coverage·가림·horizon·근거ID를 검증하여 기존 판단코어에 연결했다. 누락은 UNKNOWN정지, stale/GT/잘못된producer/범위부족은INVALID. 빈검출 자체로 CLEAR0.
- 기존 ConflictCore→Behavior제약→Baseline Controller로 UNKNOWN정지, 명시적이탈+독립자유공간 이후clear hold/해제의 데이터흐름을 합성packet으로 확인했다. 실제 인지/자유공간 검증이 아니다.
- 실제 footprint/free-space producer는 미구현이며 후보ID실제정확도도 미검증. `actual_ready=False`, `require_actual_ready()` 차단, 실제Runner등록0.

## 검사 범위

고유80개 최종PASS, 검사 실행89건/중복9건. 최초Python39건 중3건은 새테스트의 Controller경로와 brake필드 참조 오류였고 원본보존 후 test만수정했다. finalPython고유65 PASS, PS15 PASS. 새v2 10개, 기존기능형13개, 첫호출에 수집된 직접관련phase30개, M3별도9개, 알림Python3개, 창PS13개, 알림consumerPS2개다. 오프라인수치는 actual3주기 달성으로 계산하지 않는다. R70전체136/C7/threaded163/신규추론 재실행0.

M5 기존평가기에 이번 원본을 A/정지선행차/BRAKE_ONLY_DIAGNOSTIC로 전달했다: PREFLIGHT_BLOCKED, eligible=false, 정상주행성공률 분모/분자0, rate=null. 기존 평가기 변경0.

## 다음 단일 작업

새 승인으로 현재최종manifest·공식알림writer를 사용한 무가속 actual3주기1회. 소스·helper 검증 후 사용자알림을 전달하고 **공식 `--notify-uac`**로만 release파일을 작성한다. 이미검증한창/RPC/전체회귀를 다시 만드는 작업은 필요없다. 성공시 기능/strict성능과 full-brake/원격정상출력적용을 분리한 뒤 제한FOLLOW를 별도 승인 대상으로 검토한다.

실제영상·새CARLA수치 없음. V1·과거V2·R19실패/R28성공/R56C7PASS·R62/65/66/67/68/69/70/71실패는 변경하지 않는다. M4전체 INCOMPLETE, M3실제양보/보행자출발 NOT_READY, M5반복평가미완료,80% 달성률은 산정하지 않는다. Git commit/push·Notion·설치·시스템설정변경0.
