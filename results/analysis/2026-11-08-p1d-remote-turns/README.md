# P1D 좌·우회전 원격 통합 — 2026-11-08

**P1D_REMOTE_TURNS_OFFLINE_CONNECTED. P1C / P1D actual NOT_RUN.**

현재 미커밋 P1A/P1C 구현 위에 좌·우회전 선택, 기존 M3 곡률 감속, 경로 기반 차체 감독을 연결했다. 새 Controller나 주행 실행기는 만들지 않았다. **새 실제시험 준비 완료 판정은 아니다.** 실제 DDS/차량 움직임/물리적 조향·정지 안전성을 이 대역 결과로 주장하지 않는다.

## 연결과 변경 파일

| 파일·함수 | 변경 및 책임 |
|---|---|
| `src/autonomy/scenario_turns.py:PreparedTurnPlan`, `load_turn_plan` | 명시적 LEFT/RIGHT 선택, 경로·차로·연결·좌표·hash 결속. 기존 `curvature_profile`, `constrained_target`, `straight_lead_guard`, endpoint 제한 재사용. 현재 센서 위치로 progress/조향 목표·곡률 cap을 계산하고 응답을 독립 대조. |
| `config/scenarios/remote_prepared_turns_v1.json` | 기본/actual 비활성, 좌·우 원본 파일 SHA 고정. P1A 실제 승인 목록은 미확장. |
| `config/scenarios/p1d_right_town02_candidate.json` | 저장 Town02 지도에서 기존 canonical 함수로 얻은 독립 우회전 폴리라인. 실제 주행/신호 binding 완료 자료가 아님. |
| `src/autonomy/ros2_contract.py:ScenarioTurnRequest`, codec | 별도 `autonomy.scenario.prepared_turn.v1`. TurnBinding + 기존 endpoint binding + 선택적 P1C SignalInput. 이전 codec 필드 불변, 버전 downgrade·불일치 거부. |
| `src/autonomy/adapters/scenario_bridge.py:create_prepared_turn_bridge`, `ScenarioCoreBridge` / `scenario_backend.py:ScenarioCoreEndpoint.handle` | 현재 단일 원격 core로 연결, turn 선택·hash를 계산 전 확인. turn 설정을 기존 endpoint 요청으로 우회할 수 없음. |
| `src/autonomy/m3_follow.py:SensorFollowControl.step` | 센서 위치 projection → 기존 신호 판단 → 기존 곡률/endpoint 최소속도 → **Controller.step 한 번**. GT 정상 입력 없음. |
| `src/autonomy/adapters/scenario_dds.py:ScenarioDdsPeer`, `ScenarioDdsCore` | 동일 버전 요청/응답, 소비 전 경로·cap·조향방향·P1C 신호 상태 대조. 이번 경로의 actual/C7 authority 거부. |
| `src/autonomy/adapters/scenario_session.py` | 동일 센서 lease/readiness/phase 경로에서 turn binding 전달. lease의 endpoint hash 및 선택 신호 plan 대조 유지. |
| `src/autonomy/adapters/scenario_endpoint_runtime.py:prepared_endpoint_sensors`, `create_prepared_endpoint_session`, `EndpointActuation` | 기존 센서 Adapter에 선택된 준비 경로 전달. 같은 SR 적용·다음 frame readback·ACK·목적지 종료 사용. |
| `src/autonomy/adapters/scenario_turn_geometry.py:body_geometry`, `expected_signal` / `scenario_actuation.py:_collect`, `_supervise` | turn opt-in에서만 road12 전용 감독 대신 기존 M3 `corner_margin`과 승인 corridor 사용. junction 내 중첩 connector의 최근접 ID 예외는 기존 M3 방식이며 **자기 경로의 차체 여유 검사 유지**. GT 신호 ID는 정적 소유 관계 감독에만 사용하며 색상은 읽거나 인지 입력으로 주입하지 않음. |
| `tests/test_scenario_turns.py` | 기존 P1A Rig / P1C RGB producer / typed codec / Bus / Phase / sole actuator 재사용. 외부 센서·World·통신만 명시적 대역. |

호출 경로: `load_turn_plan` → 기존 sensor factory와 `create_prepared_endpoint_session` → GNSS/IMU estimate (+ 선택 P1C RGB 신호) → `ScenarioTurnRequest` → `ScenarioCoreEndpoint` → `ScenarioCoreBridge` → `SensorFollowControl` → 기존 `Controller.step` → DDS 응답 검증/단일 consume → `EndpointActuation` → 기존 SR tick → 다음 frame readback/END ACK → 기존 `EndpointCompletion`.

endpoint binding의 profile은 기존 **종점 종료 역할**을 재사용한다. 실제 회전 선택은 별도 turn profile·schema·hash로 결속하며, turn 설정인데 turn plan이 없으면 core/session/apply 모두 차단한다. 실제 승인 프로필을 추가하거나 기존 endpoint actual 권한으로 회전을 실행하도록 열지 않았다.

## 지도 근거

저장 원본: `results/analysis/2026-10-12-m4-system-integration/resume-82/package/_references/Town02.xodr`.
SHA-256: `953c05f17def231239ffcadba3307628a82d0d335b67b4e29c3098f7aed1dd7d`.

| 선택 | 지도 기준 경로 | 점/접속 | 기존 canonical 검사 |
|---|---|---|---|
| LEFT | road5/lane1 → road224/lane1/junction188 → road8/lane1 | 213점/2접속 | 위치 오차 0, waypoint/next/road/lane/방향·폭 일치 |
| RIGHT | road4/lane−1 → road232/lane−1/junction188 → road8/lane1 | 124점/2접속 | 위치 오차 0, waypoint/next/road/lane/방향·폭 일치 |

좌회전은 기존 `config/m3_urban_town02_candidate.json` 바이트를 그대로 사용했다. road5 접근의 분기는 직진/좌회전이므로 이를 우회전으로 부르지 않았다. 우회전은 저장 지도 connector232의 20m 상류에서 고유 successor를 따라 출구 road8까지 준비했다.

`prepare_right_map.py`는 기존 `canonical_signal_target` 및 `validate_urban_route`를 재사용한 이번 자료 생성 절차다. 기존 Windows `D:/CARLA/client-check/Scripts/python.exe`의 **로컬 `carla.Map` 파싱만** 사용했다. 서버·Client/RPC·World·Actor·tick 생성 0. 결과는 `map-geometry.log`. 현재 World의 readback 또는 실제 우회전 성공을 대신하지 않는다. selector의 파일 SHA와 요청의 정규화된 전체 document SHA는 역할이 다르며 둘 다 보존한다.

## 집중 검사 결과

**신규 9개 + 기존 직접 호환 2개 = 고유 11개, 각각 최종 PASS.** 지도 canonical 검사 2건은 위의 별도 정적 검증이며 unit 개수에 더하지 않는다.

- 좌/우 각각 정상 시작 → 곡률 cap/올바른 조향 → endpoint: step/consume/apply/readback **각23**, phase ACK **69**, 종점 전 **0.2m**, 센서·GT 대역 속도0/21표본/연속1초, 정상 terminal brake 다음 frame 확인.
- 양쪽 경로에서 합성 RGB RED 정지 → 새 GREEN 두 frame → A 퇴역 → 곡률 감속 → B RED/GREEN2 → B 퇴역 → endpoint. 신호 정지와 목적지 완료 구분. GREEN이 곡률·endpoint cap을 해제하지 않음.
- route 단절·잘못된 방향/차로/좌표/binding·오래된 pose·차체 이탈·잘못된 조향 응답·누락 readback·미결속 신호 ID 차단. 잘못된 회전 binding은 core step 전, 잘못된 조향은 consume/apply 전에 latch.
- 곡선 lead를 이 폐쇄 경로의 endpoint 요청으로 넣는 것은 거부. 기존 `straight_lead_guard`의 미검증 곡선 lead 거부 유지. `selection=None`은 명시적 폐쇄 시험 범위이며 자유공간 관측이 아님.
- P1A 기본 endpoint 정상 종료/정리, P1C RED→GREEN2 단일 core/apply/readback/ACK 관련 검사 각각 PASS.
- 차체·차로는 실제 지도 폴리라인 위의 **합성 위치와 차체**다. 동역학으로 곡선을 추종한 결과가 아니며, 테스트에서 진행 위치를 주입했다.

검사 명령은 기존 Python에 `PYTHONPATH=src;tests;scripts`, `-B -X utf8 -m unittest -v`와 로그에 표시된 testcase를 사용했다. `test-attempt-01.log`부터 `05.log`까지 모두 보존한다. 총 실행 testcase 28회/고유11/중복17. 실패 후 영향 사례만 재실행했으며 전체 회귀·과거 실제시험을 반복하지 않았다.

첫 실행은 fixture의 지도 yaw를 센서의 ±π 범위로 정규화하지 않은 오류, 초기화 실패 시 fixture session 정리 누락에 의한 연쇄 오류 및 잘못된 테스트 상수명으로 실패했다. `first-error-test.py`와 원문 로그를 보존했다. 두 번째 실행은 새 코드/fixture에서 `PreparedSignalPlan.front()`의 Projection을 거리 수치로 취급한 오류가 남아, 해당 호출을 `.s`로 수정했다. 이후 관련 2개 PASS, 보강한 연결·차단5개 PASS, 종점 정상 종료와 기존 호환3개 PASS. 이 초기 실패를 삭제하거나 실제 장애로 바꾸지 않는다.

## 유지 범위와 다음 실제시험 전 부족한 입력

Controller/PI·Behavior 자체, P0 phase/시간 계약(.2/.2/.05), runtime tick owner, 실제 authority, R84/R85 공유 경로 및 이전 원본은 유지했다. 변경 전 원문은 `before/`, 현재 작업 시작점 대비 최소 변경은 `implementation.diff`, Git/선정 파일 보존 확인은 `preservation.json`. HEAD `e905c75dc44f44325c549273e84308286c946217` 및 index 보존. 이전 미커밋 변경을 HEAD로 되돌리지 않았다.

**실측 전 필요한 입력/작업**:

1. 현재 World의 지도 hash·canonical route 및 Actor 생성 위치/차체 실제 치수 확인. 이번 monitor는 테스트 전용 출구 연장 위치이며 실제 배치가 검증된 좌표가 아니다. 실제 allowlist/실행 준비는 이번에 생성하지 않았다.
2. 좌/우 접근·출구의 실제 신호 ID·정지 경계·lamp geometry와 새 센서 ID/장착/ROI를 같은 세션에서 binding. 좌회전 과거 M3 정적 자료/P1C 연결은 재사용 가능하지만 현재 RGB 수신을 의미하지 않는다. 우회전 실제 신호 정적 binding은 아직 없다. 이번 두 신호 연쇄 검사는 합성 lamp/영상으로 명시했다.
3. 실제 GNSS/IMU/RGB/Radar readiness, 곡선 차체 여유, 조향 응답 및 .2초 전체 주기 실측. 기존 tick 지연 원인 UNKNOWN / 실제 Abort 일반 검증 NOT_VERIFIED는 그대로다.

P1A 10km/h actual PASS, 20km/h 도달·59.75m 주행·목적지 정지는 보존한다. 19~21km/h 연속3초 유지 미달과 원본 전체 NOT_PASSED도 유지한다. PI 튜닝/재평가 0. 목표20km/h, 22.x 단독 FAIL/주의 아님, ≥25km/h 주의 정책 및 회전·신호·종점의 더 낮은 cap 유지. R85/35kmh 보류.

이번 실제 CARLA 서버·WSL·ROS2/DDS·ScenarioRunner·추론·UAC·새 actual Run/승인/manifest·Git 변경·ZIP 생성 **0회**. 단위 검사와 로컬 저장 지도 파싱만 수행했다. 무결성/대역 PASS를 actual PASS로 확대하지 않는다.

**다음 P1E 시작 문장:** “현재 P1A/P1C/P1D 미커밋 원격 경로를 보존하고, 기존 RGB/Radar 선행차 관측과 원격 Controller의 이동 선행차 대응을 오프라인으로 연결하라. 곡선의 미검증 lead metrics는 허용하지 말고, 이번 작업의 실제시험 승인과 분리하라.” 이번에는 P1E를 실행하지 않았다.
