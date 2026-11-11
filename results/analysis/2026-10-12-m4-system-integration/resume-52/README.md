# M4 재개52 — PHASE_BRAKE_ONLY 기본 비활성 오프라인 연결

**OFFLINE_PHASE_BRAKE_ONLY_CONNECTED.** 실제 프로젝트 Session→phase/DDS Adapter→단일 Core→안전감독→최종 full brake→SR 소유 tick→다음 frame readback→END 및 terminal/Abort 종료를 외부 API 대역으로 연결했다. 실제 ROS2 DDS·CARLA·추론·차량 적용은 전부 NOT_RUN이며, 실제 진입점은 여전히 거부한다. 이것은 정상 FOLLOW 또는 물리적 안전 PASS가 아니다.

2026-10-28 / HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지. 요청 원문 `user-request.txt`; 수정 전 상태 `before.json`. 과거 실행 승인/Run ID를 재사용하지 않았다. 테스트의 `offline52-*`는 합성 세션 구분자이며 actual 승인/영수증이 아니다.

## 1. 구현 파일·실제 호출 경계

첫 수정은 `src/autonomy/adapters/scenario_session.py`. 재개51의 제안 문서에서 ScenarioProposalLoop라 부른 클래스의 **실제 이름은 ProposalLoop**다. 과거 문서는 소급 수정하지 않는다.

| 파일 | 수정 함수와 역할 |
|---|---|
| `scenario_session.py` | ScenarioSession.__init__, ProposalLoop.__init__/_start_sensors/step/_begin_stop: 별도 profile, 단일 remote backend, readiness 완료→새 frame, 정상 3 END 종료 |
| `scenario_actuation.py` | ScenarioActuation.__init__/step/_apply/confirm_previous/emergency_stop: 원본 proposal과 최종/API 명령 분리, 기존 안전감독 이후 고정 full brake, 정확한 다음 frame 및 모든 flag 검사 |
| `scenario_phase.py` | PhaseGuard._check, PhaseContract.startup_prepare/diagnostic_override/terminal_stop/before_apply/before_tick/readback: 현재 request에 고정 제동 허가 결합, 기한·단일 tick·정상 terminal과 Abort 분리 |
| `scenario_termination.py` | 새 BrakeDiagnosticTermination: FOLLOW 성능 판정 없이 END3+최종 제동 확인; SR stop 1회 |
| `scenario_diagnostic.py` (신규) | require_offline_profile/reject_actual_diagnostic: 명시적 외부 대역과 profile만 허용; actual 선택은 무조건 차단 |
| `scenario_phase_runtime.py` (신규) | OfflinePhaseRuntime.bind/session_options/close, InitializationClient/InitializationTicks: 현재 World/Ego/config binding, OwnedScenarioWorker 반환 handle 소유, 기존 phase factory 재사용, 초기 tick/cue 계수 및 단일 책임 |
| `scenario_runtime.py` | runner_type의 IntegratedRunner 생성/지도/Actor 준비/cleanup, PacedWorld.bind_diagnostic_phase/tick, validate_approval: 같은 phase를 Session/Actuation/World에 주입; 실제 execute 이전 거부 |
| `scenario_bridge.py`, `scenario_sensors.py` | load_stationary_lead_layout 및 BorrowedSensorLease route 로딩: 새 모드에서 사용하지 않는 로컬 Controller 생성을 피함. 코어 계산식 불변 |
| `scripts/invoke_m4_scenario_session.ps1` | Read-Approval에서 PHASE_BRAKE_ONLY 또는 해당 profile 필드가 있으면 actual dispatch 이전 거부 |
| 테스트 | `tests/test_scenario_phase_brake.py` 신규 통합·실패 대역; `tests/test_scenario_runtime.py`의 오래된 WeatherGate 미연결 fixture를 공식 메서드+실제 Gate로 보완 |

위 Python 이름은 `src/autonomy/adapters/` 기준이다. 정확한 함수·현재 줄은 `source-functions.json`, 작업 시작 바이트 기준 diff는 `implementation.diff`, 새 해시는 `source-manifest.json`에 있다. 기존 미커밋 변경과 이번 diff를 구분한다.

```mermaid
flowchart LR
  SR[SR owner + ScenarioSession] --> S[센서 lease / 4-origin / LeadSelection]
  S --> P[PhaseContract PARK / BEGIN]
  P --> D[기존 ScenarioDdsPeer / PhaseChannels]
  D --> C[원격 단일 ScenarioCoreBridge]
  C --> O[원본 proposal + target]
  O --> A[안전감독 + 고정 full brake override]
  A --> T[기존 PacedWorld 단일 SR tick]
  T --> R[다음 frame readback / END]
  R --> E[3주기 정상 terminal 또는 Abort 제동 / cleanup]
```

외부 World/ROS/sensor/worker만 대역이다. Session·Phase·DDS Adapter·Core·Actuation·종료 함수는 실제 프로젝트 코드다. 인지 출력은 명시적인 새 합성 입력이며 모델 추론을 실행하지 않았다. 공식 SR 실행·native RPC도 아니다.

## 2. 소유권·준비·시간 계약

| 대상 | 소유자 / 검증 |
|---|---|
| World/Actor/tick/final apply | SR main owner 한 곳. fresh World/ego handle·현재 snapshot 검증. 다른 World/Ego/frame 차단 |
| phase 허가 | SR PhaseContract. PARK는 remote 전이 ACK일 뿐 물리 정지 증거가 아님. 실제 tick port와 pending brake/readback을 함께 검사 |
| Controller 상태 | 원격 endpoint의 단일 ScenarioCoreBridge. SR에서 direct 재계산/fallback 없음. 후속 FOLLOW는 새 세션·새 상태 필요 |
| 원본 제안 | peer가 검증·consume한 immutable ControlCommand/target. 진단 허가는 epoch/request/clock/proposal/final 전체와 결합 |
| final/API/readback | throttle0/brake1/steer0 및 기존 VehicleControl flag 계약. 원본 제안과의 차이는 의도된 override; 비교 대상은 최종 명령 |
| 프로세스·IO | SR 부모가 OwnedScenarioWorker의 반환 handle/token만 소유. factory는 오프라인 주입이며 실제 OS 생성·실환경 manifest 검사는 아직 NOT_RUN. 등록 실패 시 조립된 child만 닫음 |
| cleanup | 입력 차단/제동 확인 결과 확정→core/IO 및 센서 종료→기존 인지/SR Actor/World 책임. UNKNOWN native 진행·NOT_CLOSED를 성공으로 합치지 않음 |

default direct, 기존 BRAKE_ONLY, legacy stream 및 기존 phase TestWorld profile은 그대로다. 새 profile은 `phase_brake_only_offline_v1`; 실제 Launcher/execute에서는 차단한다. 새 actual capability나 승인 영수증은 만들지 않았다.

초기 공식 SR world.tick / batch do_tick 호출은 InitializationClient 경계에서 기존 호출만 계수한다(최대8, 추가 tick 없음). phase boundary에 연결된 이후 외부 batch tick은 거부한다. ActorPreparation의 물리 조건·2 simulation초는 불변이며 신규 진단 bootstrap을 Actor 준비40 / 센서 준비40으로 구분·제한한다. 실제 공식 SR의 모든 숨은 native 호출을 대역만으로 실측했다고 주장하지 않는다.

DDS discovery는 기존 시작 절차와 분리한다. 센서 생성/준비 전에 PREPARE **한 번의 2초** 예산을 시작하고 첫 phase에서 갱신하지 않는다. INITIALIZING만으로 요청을 열지 않는다. 실제 형태의 READY·live inference frame/time·유효 lead 확인 후 full brake를 기록하고, 다음 SR frame readback 뒤 새 센서 frame을 첫 request로 쓴다. PREPARE 이후 future-frame 입력을 기다리며 임의 tick을 만들지 않는다.

BEGIN 이전부터 END ACK까지 .2초, 최초 local Abort부터 제동 확인 .2초, guard 주기 .05초 유지. apply/tick/readback마다 새 .2초를 부여하지 않는다. 정상 terminal은 별도의 stop 사건에 한 번만 .2초 확인 예산을 받으며 인위적 Abort로 만들지 않는다. 반복 호출로 예산/허가가 늘지 않는다. native tick 미반환은 NOT_VERIFIED; 두 번째 tick으로 맞추지 않는다. 이 수치는 실제 RPC 최악시간이나 물리적 정지시간 보장이 아니다.

## 3. 정상 3주기 원본과 최종값

`evidence-13-diagnostic-evidence.json` NORMAL3: 새 합성 sensor frame201~203, 과거 raw 조작/재현값 아님. core step3 / consume3 / normal diagnostic apply3 / tick3 / next-frame readback3 / END3 / phase ACK9. 로컬 참조 Core 생성0. 모두 같은 원격 Controller 상태를 유지했다.

| epoch / request | 입력 frame | CORE throttle / brake | 최종/API throttle / brake | readback frame | 판정 |
|---|---:|---|---|---:|---|
| 1 / request-1 | 201 | 1.000000 / 0.0 | 0 / 1 | 202 | PASS_OFFLINE |
| 2 / request-2 | 202 | 1.000000 / 0.0 | 0 / 1 | 203 | PASS_OFFLINE |
| 3 / request-3 | 203 | 1.000000 / 0.0 | 0 / 1 | 204 | PASS_OFFLINE |

각 행에 원본 command, target을 포함한 저장 Session 행, 해당 계산 후 원격 대역 Controller 상태, final/API flag, 정확한 next-frame readback을 별도 보존했다. Controller 상태는 이번 오프라인 계산 관측이며 과거 실측값이 아니다. 실제 전송·실차 readback으로 표시하지 않는다.

## 4. terminal / Abort / cleanup 사건

| 사건 | 결과·보존 근거 |
|---|---|
| 정상 3 END | DIAGNOSTIC_COMPLETE → terminal full brake(frame204) → 기존 SR tick 1회 → frame205 확인 → stop_scenario 1회. 종료 당시 fault 없음 / abort_s=None |
| 소비 후 apply 기한 초과 / apply 후 tick 초과 | 정상 허가 폐기, 더 이상 정상 적용·tick 없음; 최초 local Abort의 예산만 사용 |
| ACK/제어reply 소실·지연, core exit | remote ACK를 기다리지 않는 local brake. 늦은 reply consume0·재개0. step 발생과 소비 여부를 구분 |
| native tick timeout / 늦은 readback / 다른 World·Ego | 확인불가 또는 실패 유지. 진행불명 tick 재시도0, 과거 brake cache로 성공 처리하지 않음 |
| 정상 terminal 재호출 | 제동 요청/확인 tick/기한 갱신 없음; 완료 뒤 추가 tick 거부 |
| worker 종료 미확인 | DDS_CLEANUP_NOT_CONFIRMED 유지; 센서·기존 정리 책임은 계속 수행 |

각 관련 시험의 terminal/confirmation/cleanup/step/consume/제동 사건은 `test-12-diagnostic-evidence.json`; 마지막 정상 trace는 `evidence-13-diagnostic-evidence.json`. 정상 fixture의 준비3+진단3+terminal1은 총7 tick이며 승인된 actual 실행 횟수가 아니다. 모든 대역 API 적용에서 양의 throttle0. cleanup-only fixture 종료는 확인 tick을 추가하지 않아 NOT_PASSED/NOT_VERIFIED일 수 있으며, 이를 정상 3주기 PASS와 혼합하지 않는다.

## 5. 검사 결과와 최초 실패

최종 관련 Python **고유 250 PASS**, Windows extracted Read-Approval 거부4 PASS. `test-summary.json`에 테스트 ID 중복을 제거했다. test-11 175 / test-12 108 / test-10 단독1 / evidence-13 기록1은 중복 실행을 포함하므로 단순 합산하지 않는다. 현재 source에서 필수 검사 FAIL/ERROR/SKIP0. 전체 프로젝트 검사는 하지 않았다.

- 저장163 command/target/direct Controller 상태 동일, v1 직렬화329 바이트 동일: `saved-regression.json`. legacy 원본 간격은56개 후 STREAM_TIMEOUT으로 그대로: `legacy-B-comparison.json`.
- 기존 phase163 연결·원본 간격·END, 재개38 계산 admission,41 consume commit,47 recovery/tick, 기존 direct/BRAKE_ONLY/WeatherGate 집중 회귀 포함.
- 최초 오류 원본: test-01 기본 TEMP 접근 오류; test-02/03 외부 Bus 대역의 실시간 대기 때문에 진단 중단; test-04 합성 lead 진단필드 누락; test-06 오래된 Runtime fixture의 WeatherGate 누락 및 뒤따른 열린 파일 정리 오류; test-07 collision 대역 type_id 누락. 실제 정책 완화 없이 fixture와 프로젝트 내부 임시경로를 보완했다.
- **test-08의 Windows 스레드 기반 PHASE163은 135/163 뒤 PREPARE_DEADLINE으로 FAIL**. 동일 필수 기한을 유지한 변경 전 보존 소스(test-09-before)와 수정 후 소스(test-10)의 단독 대조는 각각163/163 PASS. 당시 기한39794.765 / 관측39794.781(16ms 늦음). 스케줄링·I/O 영향 가능성은 있으나 정확한 유발 원인은 UNKNOWN이다. 실패를 삭제하거나 임계값을 늘리지 않았다. 이는 실제 DDS 실패도, 타이밍 강건성 검증도 아니다.

검사 명령은 `D:\CARLA\client-check\Scripts\python.exe -X utf8 -B` + 이 폴더의 `check.py`, test label/module이며 결과 JSON에 실제 module/ID가 있다. 모든 최종 그룹 exit0; 최초 실패/중단 exit1 별도 보존. PowerShell은 Read-Approval 함수만 AST로 추출했고 supervisor 본문·UAC·WSL을 실행하지 않았다.

## 6. 변경 영향 C 시험과 다음 승인 범위

기존 재개51 `NEXT_TEST_SPEC.md`의 정확한 사례·순서·상한을 유지한다. **이번에는 7세션 모두 NOT_RUN**. 기존 C historical actual과 새 phase/무가속 대역 검사를 합산하지 않는다. `CHANGED_C_SCOPE.md` 참조.

다음 제안 하나: 새 phase/diagnostic child와 C 주입 연결을 고정·오프라인 검증한 뒤 별도 승인으로 C01→C05→C09 PREPARE→C09 REQUEST→C10→C11→C12, 7세션(동시1), ROS 자식 각2/총14, 정상prefix최대2+장애request최대1, 세션40초/배치600초/holder1200초, 재시도0. CARLA/추론/UAC/설치/실제 명령0. 기존 legacy C 실행기를 그대로 돌려 새 phase PASS로 부르면 안 된다.

CARLA 무가속 actual은 그 다음 별도 승인이다. C 새 경계 확인, 실환경 SR rclpy+core interpreter/argv/cwd/소유 child/READY, 현재 source manifest·World proof, 실제 callback·단일 SR tick 전체 추적, 설정 원복 준비가 선행한다. 현재 실제 factory 활성화와 Launcher 승인 capability는 **의도적으로 닫혀 있다**. 첫 실제 후보는 Town02/ClearNoon14필드/기존10km/h 코어 설정을 유지하되 최종적용 가속0·새 센서3주기·terminal 확인·전체 정리1회. native RPC·실제 물리정지·새 경로 World/Windows/WSL 복원은 미검증이다.

## 7. 보존·현재 상태

V1 원문, 과거 V2, 재개40~51 미커밋 및19 FAIL/28 PASS/50 actual 원본 보존. Controller·Behavior·센서 인지 알고리즘·codec·공식SR·원본XOSC·PI·임계값 변경 없음. 레이아웃 로딩/새 경계 외 기존 센서 정책은 불변. 시작439개 해시와 허용 변경을 대조하고, 선택한 actual manifest/assessment 및 공식 파일만 재확인했다. 전체 과거 raw를 다시 감사한 것은 아니다. `preservation.json`, `git-status-after.txt`, `historical-source-comparison.json` 참조.

**ACTUAL_PHASE_BRAKE_ONLY_DDS / ACTUAL_CARLA_BRAKE_ONLY / CARLA_ROS2_INTEGRATION = NOT_RUN, M4 = INCOMPLETE.** 과거 actual PASS/FAIL·RGB timeout/Unreal OPEN을 소급 변경하지 않는다. WSL/DDS/CARLA/RPC/SRactual/신규추론/실제apply/UAC/시스템변경/설치/commit/push/Notion0. 추가 실제시험 승인 발급0, 예산 소진0. 오프라인 구현·검증으로 종료한다.
