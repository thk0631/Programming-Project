# Codex 작업 지시문 — 1차 목표 F01~F06 현행판 정밀 확인 (개발 착수 전 Phase 0)

- 기준일: 2026-11-06 (KST)
- 프로젝트: CARLA 0.9.16 / ROS2 Humble / DDS / ScenarioRunner 통합 자율주행
- **이번 명령의 허용 범위: 실제 작업 저장소 조사, 코드·증거 대조, 읽기 중심 무결성 검사, 안전한 오프라인 단위·계약검사, 검증 보고서·후속 개발 작업설계.**
- **이번 명령으로 실제 CARLA 차량 기동·WSL/ROS2/DDS 통신 기동·새 센서 추론·실제시험·Git 변경·기능 코드 수정은 승인하지 않는다.** 오프라인 테스트가 외부 시스템에 접속할 가능성이 있다면 해당 테스트도 실행하지 말고 근거로만 분류한다.

## 0. 최우선 의사결정

1. **1차 개발 목표는 아래 여섯 기능을 최신 통합판의 단일 원격 Controller에서 완성하는 것이다.** 아직 성공하지 않은 경로를 과거의 다른 경로 성공으로 대체하지 않는다.
   - F01: **단일 보행자 센서 위험 관측 → 원격 정지(stop-only)**. 보행자 이탈/CLEAR/자동 재출발은 이번 F01 범위에 포함하지 않는다.
   - F02: **목적지 감속 → 정확한 정지 및 종료 판정**.
   - F03: **RGB 신호등 판독 → 적색 정지·서로 다른 신선한 녹색 관측 후 재출발**.
   - F04: **경로 추종 → 좌회전·우회전**, 곡률/차체/corridor 안전 제한 포함.
   - F05: **20km/h 정상 주행 목표속도·가감속·속도 유지**.
   - F06: **선행차 센서 인지 → 거리 유지·감속·정지·선행차 재출발 시 재가속**.
2. **사용자가 확정한 새 속도 정책(모든 신규 판단에서 구속)**:
   - 정상 자유 주행 목표속도 `20 km/h = 5.555555... m/s`.
   - `22.x km/h`의 일시 초과는 **그 자체로 실패도 과속 주의도 아님**. M3 기존 `22.040094 km/h` 단일 최고속도를 더 이상 '20km/h 절대상한 위반'으로 취급하지 않는다.
   - 실제 측정속도 **`>= 25 km/h`부터 SPEED_CAUTION/주의 및 원인 분석**. `25 km/h`가 즉시 FAIL이나 강제 ABORT 조건이라는 의미는 아니다. 안전 위반·허용 추종 품질·계속된 제어 이상은 별도 근거로 판단한다.
   - 위 기준은 **자유 주행의 전역 목표·주의 정책**이다. 신호·보행자·선행차·코너·종점·고장 대응의 **상황별 더 낮은 안전속도·제동 의무를 완화하지 않는다**.
   - 센서속도와 독립 평가용 GT속도를 모두 기록해 과속 주의 이벤트 및 지속시간을 구분한다. 현재 어떤 프레임을 어떻게 측정했는지, 시간창·ZOH/피크 정의를 보고할 것. GT를 인지·판단·Controller 입력으로 유입하지 말 것.
   - 기존 `m3_pi_straight_criteria.json`의 `21.0 km/h` 최고 평가기준은 **구판 성능 실험의 고정 기준**이며, 사용자의 새 정책을 대체하지 않는다. 과거 기준/과거 FAIL 원본을 변경하지 말고 **새 평가 정책을 버전 구분할 방법**만 제안하라. 지금 코드나 JSON을 고치지 말 것.
3. **R85 교차차량 인지·양보·재가속은 보류·보존한다.** 35km/h 확대 보류. 미커밋 R81~R85 소스, 이전 성공/실패 로그, 기존 프로필/설정은 일괄 삭제·체크아웃·롤백 금지.
4. **실제시험은 기능별·조건별 별도 명시적 승인 대상**. 과거 approval/receipt를 현재 승인으로 재활용하지 않는다. 안전 문제가 미확인인 상태에서 움직이는 Ego 실제시험 금지.
5. **재구현 금지**: person 생산기, v2 ConflictPacket/DDS codec, 단일 ScenarioCoreBridge/SensorFollowControl/Controller, M3 RGB 신호 인식기, 기존 GNSS/IMU·선행차·경로·종점 모듈, official ScenarioRunner/OSC, 종료·World 원복 프레임워크, 기존 오프라인 테스트기반은 확인 후 재사용한다. 새 Controller 또는 병행 tick owner를 만들지 않는다.

## 1. 먼저 읽을 인계 문서/자료

필수 ZIP들이 동일 폴더에 풀린 스냅샷이 있다면 **아래 순서로 읽는다**. 이미 실제 저장소에 인계 문서가 있으면 그것도 대조한다.

1. `00_START_HERE.md`, `01_NEXT_CHAT_HANDOFF.md`
2. `02_FEATURE_STATUS.md`, `VERSION_COMPARISON.md`, `VERSION_COMPARISON.json`
3. `03_ARCHITECTURE_AND_RUNBOOK.md`, `04_EVIDENCE_AND_GAPS.md`
4. `05_NEXT_CODEX_TASK_DRAFT.md`, `CODE_SYMBOLS.json`
5. `SOURCE_MANIFEST.json`, `GIT_SNAPSHOT.json`, `HANDOFF_CHECK.json`
6. `CURRENT/`의 해당 기능 소스/테스트, `EVIDENCE/`의 해당 실행 시점 결과/manifest 및 R75·R78 실행 스냅샷

**스냅샷과 실제 개발판을 분리**한다. 인계 당시 Git HEAD `e905c75dc44f44325c549273e84308286c946217`은 R80 체크포인트이고, `CURRENT/`는 이후의 미커밋 535개 소스 묶음이다. ZIP을 실제 저장소에 덮어쓰거나 HEAD만 체크아웃하여 '현판'으로 간주하지 않는다.

실제 작업 저장소는 현재 작업 디렉터리와 `pyproject.toml`/프로젝트 `AGENTS.md`/Git 루트 등으로 식별하라. **작업 저장소가 존재하지 않으면** `LIVE_WORKTREE_NOT_AVAILABLE`로 보고하고 이 스냅샷 수준의 정적 확인만 완료하라. Git 상태 확인은 읽기 명령만 사용한다. 현재 파일별 SHA-256을 인계 manifest와 비교하고 `UNCHANGED / POST_HANDOFF_EDIT / MISSING / NOT_IN_HANDOFF`로 분류하라. 인계 ZIP의 R85 선택 부록 108파일은 필수 ZIP에 의도적으로 포함되지 않았으므로 '현재 개발판 소스 108개 손실'로 오판하지 말 것.

## 2. 현황 비교의 출발 근거 (새 PASS가 아님)

| 기능 | 확인되어 있는 역사적 범위 | **현재 통합판에서 아직 입증되지 않은 것** | 먼저 추적할 소스 |
|---|---|---|---|
| F01 보행자 stop-only | R76 합성 person producer→v2 codec→core; R78은 **차량 RISK** 원격 정지 actual | walker 단일 배치·Actor 소유·sensor person 신규RISK→원격 적용·종료 전체 actual, 20km/h 움직이는 보행자 제동 | `adapters/conflict_observations.py`, `scenario_conflict.py`, `adapters/scenario_termination.py`, `scenario_runtime.py`, `scenario_actuation.py`, `scenario_session.py` |
| F02 목적지 정지 | `m3urban-20261010-endpoint-01`: 직접제어, 종점 오차 약 **0.249m**, 센서·GT 정지 1초 | 현재 SR/DDS 원격 종점 목표·stop/readback·termination, 일반 목적지, 반복 | `controller.py:endpoint_target`, `m3_urban_completion.py`, `adapters/m3_urban_ego.py`, `adapters/scenario_bridge.py`, `adapters/scenario_termination.py` |
| F03 신호등 | `m3signal-20260929-control-01` RED stop/GREEN restart, M3 endpoint A/B, R84 제한 녹색 | 원격 FOLLOW 경로의 신호 입력·ROI/source freshness·GREEN2·상황별 제동·해제 | `m3_signal.py`, `m3_signal_color.py`, `m3_signal_control.py`, `adapters/scenario_sensors.py`, `m3_follow.py`, `ros2_contract.py`, `adapters/scenario_bridge.py` |
| F04 경로/회전 | M1 Town02 약90m GT 추종 정상3/3; M3 endpoint 좌회전 약90° actual | 현재 원격 경로/정지/신호 통합, 실제 우회전, 곡선 시 센서 위치·corridor | `route.py`, `m3_urban.py`, `m3_urban_lateral.py`, `adapters/m3_urban_route.py`, `adapters/scenario_bridge.py`, `scenario_runtime.py` |
| F05 20km/h | M3 20 요청, 최고 GT **22.040094km/h**; M1 GT 20 요청; C1~C3 성능 FAIL은 과거 엄격 기준 | 최신 원격 20 자유주행, 제어 품질/추종, 25 주의 분류, 제동과 주행 안전성 | `controller.py`, `behavior.py`, `m3_pi_metrics.py`, `m3_pi_straight.py`, `adapters/scenario_bridge.py`, `config/m3_pi_straight_criteria.json` |
| F06 선행차 | R75 167 step/consume/apply/readback, 최고 **8.513km/h**, 정지선행차 1회; M3 직접 lead/signal 병행 | 최신 원격 20km/h 접근·움직이는 선행차/정지·출발·곡선·반복 | `m3_vehicle_detection.py`, `m3_radar_camera.py`, `m3_point_lane.py`, `m3_follow.py`, `behavior.py`, `adapters/scenario_actuation.py`, `adapters/scenario_session.py` |

과거 테스트의 실측 날짜/수치/판본 해시가 상충하면 원본 Run `result`/`assessment`/`source manifest`를 우선한다. **C(코드 존재), O(오프라인), S(저장재생), D(직접 CARLA actual), A(원격 CARLA/DDS actual), R(다조건 반복)**를 서로 다른 열로 기록하라.

## 3. 조사해야 할 구체적인 통합 공백

1. **F01 `person` 귀속**: `ConflictStopTermination.decision()`이 feature 구별 없이 신규 RISK frame을 세는지 확인; `ConflictStopConstraint` detail → DDS reply → actuation → 종료 평가에 person feature provenance가 보존되는지 확인. `prepare_xosc`·Actor lease·전용 profile 및 종료에서 다른 `crossing/car` 근거를 person PASS로 집계할 수 없는지 입증. R71 저장 센서의 person 후보 6은 보행자 actual 정답이 아님.
2. **F02 원격 endpoint**: `SensorFollowControl.step()`의 `endpoint_target()`은 이미 존재한다. 그러나 SR의 원격 `FollowTermination`과 M3 `EndpointCompletion`의 완료 조건이 연결돼 있는지, 종점 도달이 `window expiration`/마지막 강제 brake만으로 PASS되는지 추적. Route.progress 및 실제 센서·GT 독립 평가를 확인.
3. **F03 원격 RGB 신호**: `m3_follow.py:SensorFollowControl.step`은 현재 단일 선행차 기본 프로필에서 `TrafficSignalObservation(False, Signal.UNKNOWN, ...)`로 **신호를 의도적으로 비활성화**한다. 어떤 기존 프로필이 RGB 신호를 core까지 전달하는지(특히 R85 전용 분기에 의존하지 않고) 정확한 요청/응답 타입과 codec, 녹색 2회 provenance, signal relevancy를 추적. 병렬 Controller·GT 신호·가짜 GREEN으로 메우지 말 것.
4. **F04 원격 경로·회전**: 현 `Route`는 입력 폴리라인 투영·보간이지 범용 출발지/목적지 글로벌 플래너 검증이 아니다. M3 도시 경로/curve cap·차체 감독을 기존 M4 단일 core로 안전하게 연결할 수 있는 경계를 확인. 좌회전 actual이 우회전 actual을 대체할 수 없음을 적시.
5. **F05 새 속도 정책**: 구 `src/autonomy/m3_pi_metrics.py:validate_criteria()` 및 `config/m3_pi_straight_criteria.json`의 `peak_limit_kmh=21.0`와 `>20` 초과시간 계산을 찾아, `TARGET_20_V2` 신규 평가정책으로 **목표 추종 지표**와 **25 이상 주의 이벤트**를 분리하는 비파괴 변경안을 설계. `22.040`을 단독 FAIL로 결정하면 안 된다. 그러나 22km/h에서 계속 흔들리거나 제동 응답이 나쁘면 품질지표와 위험환경 제약은 평가해야 한다. 과거 C1~C4를 신규 기준으로 소급 PASS/실제검증으로 바꾸지 말 것. C4는 offline-only, 현재 기본은 Baseline.
6. **F06 moving lead와 재가속**: 센서 클래스/confidence·Radar support, frame/source/age, `LeadSelection`, TTC/간격, stop_required 조건, moving lead 이탈/가림, 오인식·stale에서 fail-safe를 추적. R75 정지선행차 저속 1회와 움직이는 선행차·20km/h 복합 통합을 구분하라.
7. **공통 안전 우선**: R85 c02에서 한 요청의 native tick/readback 구간 약 **1.231811초** 및 Abort 제동 `NOT_VERIFIED`. c03에서 계측/만료 후 RPC 차단이 추가된 사실과 **현판 actual 재검증 부재**를 구분. `.2s` CYCLE / `.2s` Abort / `.05s` independent guard / PREPARE 2s는 서로 다른 안전/시간 계약이다. **기능 우선이라고 임의 무제한으로 변경하거나 테스트를 우회하지 말 것.** 병목 원인/재현 가능성과 변경 시 제동·deadline·권한·정리 영향만 조사하고 개선안을 제시한다.
8. **판본 간 회귀 영향**: R75/M3 endpoint 당시 소스와 현판 diff; 특히 `scenario_sensors`/`scenario_runtime`/`scenario_session`/`scenario_bridge`/`scenario_actuation`/phase/authority에서 공유 변경이 다른 profile에 활성화되는지. R85 전용 코드가 호출 선택에 의해 격리되는 범위를 실제 if/loader/codec 경로로 증명.

## 4. 읽기 중심 오프라인 검사

- 실제 저장소의 기존 `tests/`를 활용하되, **CARLA/WSL/ROS2/DDS/모델을 실행하지 않는 것이 코드로 확인된 테스트**만 실행. 필요 없는 전체 자동검사·설치·경로 변경 금지. 테스트 이름, 명령, Python 버전, 실행 폴더, 성공/실패/환경차단, 입력파일 해시를 기록.
- 우선 선별: `test_m3_conflict_observations.py`, `test_scenario_conflict_stop.py`, `test_m3_urban_endpoint.py`, `test_m3_urban_lateral.py`, `test_m3_signal_control.py`, `test_m3_follow.py`, `test_m3_pi_metrics.py`, `test_scenario_remote_follow.py`, `test_scenario_deadline_admission.py`, 영향 범위가 명백하면 관련 contract/actuation 테스트도 소량 추가.
- 스냅샷 별도 확인에서는 위 9모듈 114개 중 **112개 성공, 2개는 동봉되지 않은 기존 대형실행 원본 부재로 ERROR**; 7모듈 94/94 PASS였음. 이 결과는 새 실제주행 PASS가 아니다. 누락된 원본 예시:
  - `results/m3/m3urban-20261002-ego-only-02/result.json` (기존 weather 계약이 조회)
  - `results/m4/m4sr-20261014-town02-clearnoon-follow-28/sensors/front-observations.jsonl` (163-frame 저장 회귀가 조회)
  Codex는 **실제 작업 저장소에서 해당 원본의 존재·해시를 확인**하고, 정상 위치에 있으면 다시 검사하되 원본을 합성/복사/변조하지 않는다. 없다면 `INPUT_MISSING`으로 별도 보류; 코드 FAIL로 기록하지 않음.
- 테스트에서 필요한 예외적인 파일 생성은 새 분석 출력/임시 디렉터리만 허용, 과거 Run 원본 덮어쓰기 금지. 새 수집/모델 추론 금지.

## 5. Codex가 제출할 산출물 — **검사 후 여기서 정지**

실제 프로젝트의 새 비파괴 보고서 폴더(예: `results/analysis/<새-고유라벨>-f01-f06-phase0/`, 기존 이름과 충돌 시 새 이름) 또는 사용자에게 바로 전달 가능한 Markdown으로 다음 4개를 작성한다. 소스 수정은 하지 않는다.

1. **`01_CURRENT_WORKTREE_AUDIT.md`**: 실제 저장소 위치/HEAD/브랜치/상태(staged/unstaged/untracked/관련 ignored), 인계 535개와의 파일별 해시 대조 요약, 실제 source 선택, `modified vs historical execution` 구분, 손대지 않은 데이터 목록.
2. **`02_F01_F06_EVIDENCE_MATRIX.md`**: F01~F06 각 목표별 `실제 엔트리→생산자→타입/transport→단일 core→actuation/readback→종료/평가`, 파일:함수:라인, 관련 config/profile, 근거 Run ID/실행당시 해시, 정적/오프라인/저장/직접actual/원격actual/반복의 판정, 재사용 대상, 부족한 정확한 연결 지점. 모호하면 `NOT_VERIFIED`로 표시.
3. **`03_SPEED_POLICY_20KMH_V2.md`**: 기존 21 기준이 걸린 코드/테스트/문서 목록, 원본보존 방식과 새 평가정책 설계. `20 target`, `22.x transient ≠ automatic fail`, `>=25 SPEED_CAUTION`, 품질지표와 위험상황 한계 분리, 기존 실험 판정의 영구 보존; 수정 없이 가상 사례(19/20/22.04/24.99/25.00/26km/h) 분류 예시. 25가 자동 FAIL이 아님을 명기.
4. **`04_PRIORITIZED_PATCH_PLAN.md`**: 후속 최소 변경 목록(파일·함수별), 기능별 누락·의존성/개발 순서/회귀 테스트/완료조건/실제 승인 전 게이트. `바로 구현 가능 / 추가 소스/환경 증거 필요 / 실제승인 필요`로 분리. P0는 공통 안전·판본 drift, P1은 여섯 기능의 연결. 마지막에 **다음 1개 Codex 구현 작업**을 실제 수정 가능한 단위로 선정하여 구체적으로 제안.

완료 요약에는 **`PHASE0_EVIDENCE_RECONCILED` 또는 `PHASE0_BLOCKED_WITH_GAPS`**, 그리고 `ACTUAL_NOT_RUN`, `ROS2_DDS_NOT_RUN`, `CARLA_NOT_RUN`, `GIT_NOT_CHANGED`를 정직하게 명시하라. 오프라인 검사 PASS와 전 기능 완료를 혼동하지 말 것.

**중지 조건**: 중요 경로·판본 출처 불명, 안전 감독기 차단, 입력 누락, R85 공유 변경의 불명확한 영향, 미승인 실기동 필요 시 해당 부분은 보류하고 다른 문서 조사만 마친다. 코드 수정·실제시험 승인·복원 실행·commit/push는 이 지시문 범위 밖이다.
