# 후속 최소 변경 계획 — Phase 0 종료

최종 판정은 **PHASE0_BLOCKED_WITH_GAPS**다. 자료 출처와 기능별 연결 조사는 완료했고 기존 114개 검사는 통과했다. 이어 확인한 tick 반환 순서 4사례 중 1개에서 기한 확인보다 World 조회가 앞서는 P0 공백이 확인됐다. 다음 작업은 이 공통 경계의 최소 오프라인 수정이다. F01 보행자 출처 연결은 그 다음이다.

R85 교차차량·35km/h 확대는 보류한다. 새 자유주행 목표는20km/h, 주의 기준은≥25km/h이며 22.x 일시 초과 자체는 FAIL/주의가 아니다. 상황별 낮은 속도·정지 의무는 그대로다. 새 실제시험 승인은 없다.

## P0 — 먼저 수정할 공통 반환 경계

|경계|현재 확인|후속 최소 변경/판정|
|---|---|---|
|scenario_phase.py:PhaseContract.tick_returned L747|NORMAL 반환에서 fault가 없으면 현재 deadline 검사 전에 `_world_clock()` L765 진입|RPC 가능한 조회 **직전** local monotonic 기한을 동기적으로 확인. guard thread가 이미 fault를 표시했는지에 의존하지 않음. strict `>` 유지.|
|scenario_runtime.py:PacedWorld.tick L397|native START/RETURN/POST_VALIDATION 구분 계측 있음|기존 계측 재사용. native 반환 사실과 World snapshot/readback 검증 완료를 구분. 새 tick owner·추가 정상 tick 금지.|
|scenario_phase.py:abort_locked/tick_returned/before_readback|Abort .2초는 최초 local latch 기준, 회복 tick 최대1|NORMAL deadline을 발견하면 first-fault만 latch. 정상 응답/소비/적용을 다시 열지 않음. native 반환이 알려진 상태와 진행 불명을 혼동하지 않음. 정상 반환 frame만으로 제동 확인 PASS 금지.|
|scenario_session.py:ProposalLoop._phase_tick_failed/_finish_stop|SR owner가 오류를 회수하고 stop/정리를 소유|현재 소유자에게 제어가 돌아가는 경로 유지. 이미 만료한 Abort 후 새 blocking RPC로 증거를 만들지 않음. 제동 확인 불가는 NOT_VERIFIED로 남김.|
|source/authority/profile|현재535개 인계 동일; R75/R78 대비 공유20개 변경|새 수정 파일만 before/diff/hash. 전면 롤백 금지, 소진 approval 재사용 금지, 새 실제 Run/receipt 생성 금지.|

대역에서 World 조회 진입은 입증됐지만 실제 RPC 지연은 재현하지 않았다. R85 c02의 1.231811초(native+반환검증 합계) 근본 원인은 UNKNOWN이다. 이 수정만으로 물리 제동 기한 문제가 해결됐다고 선언할 수 없다. 현재 움직이는 Ego 실제시험은 계속 차단한다.

## 다음 Codex 구현 작업 하나

아래는 **후속 작업 초안**이며 이번에는 실행하지 않는다.

> 현재 미커밋 소스와 Phase 0의 `tick-return-order-probe.json`을 기준으로, `scenario_phase.py:PhaseContract.tick_returned`의 NORMAL 반환 후 기한 확인 순서를 최소 수정하라. `.201 > .2`인데 guard fault가 아직 설정되지 않은 경우 `_world_clock`/settings/snapshot 조회에 진입하는 현행 결함을 해결한다. RPC 가능한 경계 앞에서 동일 local monotonic clock과 기존 strict `>` 비교로 CYCLE 기한을 확인하고 최초 fault를 latch하라. 정상 흐름을 재개하지 말고, native 반환 여부·진행 불명·snapshot 미검증·Abort 제동 확인을 구분하라. 기존 `PacedWorld.tick` 계측, 단일 SR tick owner, 회복 tick 최대1, Abort .2초, guard .05초, 소유권·정리 순서를 유지한다. guard thread나 새로운 실행기를 추가하지 않는다. 기존 `.199/.2` 허용, `.201` 미latch 차단, 이미 latch된 Abort 만료 차단과 native 진행 불명, 요청 중복, terminal 정상제동을 직접 관련된 기존 대역에 연결해 검사하라. 114개 전체·threaded163·actual C7을 관성적으로 반복하지 않는다. source before/diff/hash 및 실패 원본을 보존하고, 실제 native 지연 원인은 계속 UNKNOWN, CARLA/WSL/DDS/UAC actual NOT_RUN으로 보고한다. 기능 코드 수정은 이 후속 요청에서만 시작하고 Git commit/push는 하지 않는다.

입력은 현재 `scenario_phase.py`, `scenario_runtime.py`, `scenario_session.py`, 기존 `tests/test_r85_c03_boundaries.py`, `tests/test_scenario_phase.py`, 이번 대역 원본이다. 부수 파일은 직접 영향이 있을 때만 수정한다. 첫 파일은 **scenario_phase.py**다.

완료 기준: guard 검사 주기 사이에 도착한 늦은 NORMAL 반환에서도 만료 판단 전 World 조회0; 정확한 .2 경계는 허용; 이미 발행된 native 요청을 취소했다고 거짓 기록하지 않음; 명령/제동의 API 반환·tick·readback·ACK 구분; first Abort deadline 갱신 금지; 실제 안전성 성공으로 확대하지 않음.

## P1 — 여섯 기능의 후속 연결

|순서/기능|정확한 수정 경계|재사용·필요 입력|집중 검사·완료 기준|
|---|---|---|---|
|1 F01 person 귀속|scenario_conflict.ConflictStopConstraint.bind → ros2_contract._scenario_reply/선택codec → scenario_actuation.step → ConflictStopTermination.proposed/decision → ProposalLoop.record|기존 person producer/v2 packet, bbox/support/frame/source; R78 차량 negative|pedestrian 새 RISK만 person 완료에 기여. car-only/UNKNOWN/stale/재사용/미확인 readback은 성공 불가. 기존 v2 정확필드 계약을 무단 변경하지 않는 선택/버전 경계, step1/consume1. walker actual 배치는 그 다음.|
|2 F05 정책 버전|m3_pi_metrics의 독립 policy 선택·새 결과, 새 criteria 후보; M5 평가 선택|구판 schema1/21 기준 영구 보존, TARGET_20_V2 설계|22.04 단독 FAIL/주의 금지, 25 주의≠자동 Abort; sensor/GT·종단표본·누락·episode 분리. 새 품질 기준 미합의는 NOT_EVALUATED. PI 튜닝 아님.|
|3 F03 RGB 신호 remote 입력|scenario_sensors.read/FrontPipeline → versioned request → scenario_backend/bridge → m3_follow.step|M3 SignalSample/observe_signal/RouteSignals, lane/ROI/정지선 binding; R84 v5는 제한 근거|RED stop, 서로 다른 fresh GREEN2만 해제; UNKNOWN/stale fail-closed; lead 동시 제약 최소속도; 단일 Controller. 기존 base FOLLOW disabled 명시 경로 보존.|
|4 F02 endpoint remote 종료|scenario_termination의 명시 Endpoint모드, scenario_session 선택, scenario_actuation 평가, bridge routebinding|endpoint_target/EndpointCompletion, M3 경로, 독립 sensor/GT 평가|정상 target→apply→다음 readback→양출처≤.2m/s 연속1초·위치오차≤.5m→정상 종료/정리. timeout·마지막 강제 brake는 PASS 아님.|
|5 F04 경로·회전|bridge prepared-route 선택, m3_follow target constraint, m3_urban.constrained_target, actuation body veto|M3 도시 폴리라인/곡률/신호, 별도 right 경로|좌표·투영·곡률 cap·차체/corridor·endpoint 일치. 좌회전/우회전 actual을 따로 검증. curved lead 미검증 guard 유지. 새 global planner 재작성 아님.|
|6 F06 moving lead 및 F05 실제20|센서→LeadSelection→동일 core/Behavior; SR owned lead action/profile·평가|R75 static actual, M3 저속 moving/signal, confidence.1/P10/상대속도 계약|이동→정지→fresh 재출발, stale/오분류/가림 latch. 과거 관측으로 자동 재개 금지. 20km/h/곡선/반복은 새 실제 근거 필요.|

F02는 신호를 명시적으로 제외한 경로에서 먼저 연결할 수 있으나 일반 도시 종료에는 F03/F04가 필요하다. F05 새 평가판본은 뒤의 실제시험 전에 고정한다. F01 stop-only에 보행자 CLEAR/자동 재출발·R85 crossing 기능을 묶지 않는다.

## 준비 상태 구분

- **바로 오프라인 구현 가능**: 위 P0 반환 경계. 실제 source·실패 대역·기존 tests가 로컬에 있어 추가 자료 수집이 선행조건이 아니다. 이어 F01 feature 귀속도 구현 자료가 있다.
- **추가 환경/실측 근거 필요**: native tick과 postvalidation의 지연 원인, 실제 Abort 제동 기한. c03 계측이 준비되어 있으나 actual 검증은 없다. 정적 수정만으로 READY 판정 금지.
- **실제 승인 필요**: WSL/ROS2/CARLA/UAC 환경 확인과 기능별 제한 시험. 소유 프로세스·Actor·World·Windows·WSL 원복, source 동결과 독립 readback 포함. 이번 분석 권한으로 실행하지 않는다.
- **별도 기능 입력 필요**: person 전용 Actor/profile·zone, 일반 신호 versioned request, endpoint 종료, 우회전 prepared route/감독, moving lead 20km/h 통합. 관련 코드가 존재하더라도 통합 실측이 없는 상태다.
- **다음 P0 작업과 무관한 미확인**: R85 공간관측/교차차량 및35 확장, 측후방 차선변경, 전체 반복시연. 이들이 미완료라고 현재 결함 수정을 미루지는 않는다.

## 이번 종료

보고서·누적 문서·분석 대역 증거만 생성했다. 운영 코드·설정·테스트 원문 수정0. 실제 실행/새 승인 요청/Run·receipt 생성0. ACTUAL_NOT_RUN / ROS2_DDS_NOT_RUN / CARLA_NOT_RUN / GIT_NOT_CHANGED. 다음 개발은 위 초안을 별도로 요청한 뒤 진행한다.
