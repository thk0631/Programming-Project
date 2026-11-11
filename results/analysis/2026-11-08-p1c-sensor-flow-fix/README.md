# P1C 센서 결속 및 생성→종료 연결 수정 — 2026-11-08

**P1C_SENSOR_BINDING_AND_FLOW_OFFLINE_VERIFIED / ACTUAL_NOT_RUN.** 새로운 실제 자원 실행은 0회다. 이전 Run `m4sr-live3-818f0a8904964965a2dee17af95b6c7a`의 실패·승인 소진·원복 기록은 변경하지 않았다.

## 수정 및 확인된 연관 결함

- `src/autonomy/adapters/scenario_sensors.py:BorrowedSensorLease.__init__/read/_front_callback`: 실제 `sensor.parent.id == ego.id`, 타입·생존·World·중복 ID를 확인한 다음 RGB collector의 부모만 실제 Ego 문자열로 연결한다. 논리 camera ID/reference는 session-scoped 계획값을 유지한다. Radar와 동일한 실제 부모이면서 서로 다른 센서다. 계획 camera/hash는 runtime Actor ID로 재작성하지 않는다. 정적 사양·mount·차체 앞면 검사는 유지하며 실행 매핑과 callback 식별값을 기록한다. 현재 실제 설치 자세의 별도 실측은 새 actual에서만 확인 가능하다.
- **생성자 이후 발견한 결함:** 기존 `FrontPipeline`의 연결 기록 256개 상한이 stride2 기준 약25.6초에 소진되어 자연 GREEN 이전에 `ASSOCIATION_RECORD_BUDGET_EXCEEDED`가 발생했다. 수정 전 실제 생산 코드 경로의 대역 원본은 `flow-06/offline-p1c-flow/`에 보존했다(정상511회 후 실패, 실패 시각27.75sim초). **P1C에서만** 기존 정상 요청 상한 `LIVE_CYCLES=1201`을 기록 용량으로 전달한다. 다른 프로필의256, Radar history64, freshness, 추론 stride, 감시·실행 상한은 그대로다. 1201회 추론/추가 주행을 새로 허용한 변경이 아니다.
- `src/autonomy/scenario_signal.py:PreparedSignalPlan/RemoteRouteSignals`, `src/autonomy/scenario_signal_trial.py:signal_plan`: P1C만 첫 원격 요청에 정지 유지 정책을 선택한다. 실제 RGB RED 관측을 보존한 채 유효 진행 권한을 보류해 **원격 Controller 자체가 throttle0/brake1을 생성**한다. 이 정책 선택은 정적 plan hash에 포함하고 peer/core 양쪽에서 독립 생성한다. 기본False인 기존 계획 hash 형식·행동은 유지한다. DDS 스키마·Controller 알고리즘 변경 없음.
- `src/autonomy/adapters/scenario_signal_trial.py:SignalTrialActuation.step/confirm_previous`: 첫 정상 센서→원격 제동 명령의 다음 frame readback/END ACK가 확인되기 전 양의 throttle을 거부한다. 첫 요청도 기존 정상 요청·시간 예산을 소비하며 별도 tick/Controller/Run을 만들지 않는다.
- `src/autonomy/adapters/scenario_session.py:ProposalLoop.close` 및 lease cleanup: 생성자 실패를 단순 `NOT_CREATED_BEFORE_PHYSICS_READY`로 표기하던 설명을 정정하고, 부분 생성 센서의 지연 정리 기록/manifest를 남긴다. 소유권과 Abort 우선 정리 순서는 변경하지 않았다.

## 하나의 전체 연결 검사

`tests/test_p1c_sensor_flow.py:FlowTests.test_02_complete_actual_profile_flow`에서 현재 약29m `remote_route_signal_live10_v1`을 그대로 사용했다.

| 단계 | 실제로 실행한 생산 함수/경계 |
|---|---|
| 선택·생성 | `scenario_signal_trial.load/signal_plan`, `runner_type._prepare_ego_vehicles`의 실제 sensor/actuator/session factory, `ScenarioSession.claim` |
| 준비 | `NaturalSignalEnvironment.begin_phase_acquisition/phase_advanced/confirm_red`, 기존 ActorPreparation |
| 센서 | `BorrowedSensorLease` 실제 생성·listen 콜백, `ControlTap`, `SensorEgoProvider`, `FrontPipeline`, `RadarStartupCollector/FrontShadowCollector` |
| 신호 | 합성 BGRA 원본→`RouteSignalProducer.observe`→기존 `observe_signal` HSV/ROI 판독. GREEN 결과를 core에 직접 주입하지 않음 |
| 원격 계산 | `assemble_live_child` peer/core 각각 독립 JSON 입력→실제 codec→`ScenarioDdsPeer/CoreEndpoint`→단일 `ScenarioCoreBridge/Controller.step` |
| 적용·확인 | `SignalTrialActuation/EndpointActuation`→SR 소유 apply→`PacedWorld.tick`→다음 frame readback→phase END ACK |
| 정상 종료 | RED 정지1초→UNKNOWN/GREEN1 대기→서로 다른 GREEN2→재출발→목적지 두 속도0 연속1초→`FollowTermination` 정상 후보→최종 제동 확인→소유 sensor/worker 종료 |

**정상 요청/step/consume/apply/readback 각759, ACK2277**, 첫 정상 명령 throttle0/brake1. 정상 관측 구간37.90sim초, 목적지 앞0.20m·21표본/1초 정지, `ENDPOINT_STOP_CANDIDATE`. 원본 `flow-07/offline-p1c-flow/`와 `flow-summary.json`; test-07 PASS에서 각 요청 step1·consume1과 ACK 개수를 직접 검사했다. 외부 API 대역의 센서 생성·명령 API·readback·정리는 통과했으며 빌린 차량은 삭제하지 않았다.

**이 수치는 합성 World·RGB/Radar/GNSS/IMU·모델 결과·Bus·시계/차량 pose에 대한 코드 연결 검증이다.** 실제 CARLA, 물리 동역학, RF-DETR 성능, rclpy/DDS 통신·지연, 실제 World/Windows/WSL 원복 PASS가 아니다. 원본 내부 `actual=EXERCISED`는 생산 함수가 호출됐다는 기존 필드이며 실제시험 증거로 사용하지 않는다. 신호등 setter는 대역에서도 금지했다.

## 집중 검사와 보존

- 고유 **29/29 최종 PASS**(신규8, 기존 직접 영향21); 전체 회귀·과거 actual 재생 없음. 최초 실패/검사 대역 작성 오류 및 수정 후 출력은 `test-01`~`test-11`에 모두 보존했다. 총39 case 실행 중10개 중복 실행이며 PASS29·ERROR8·FAIL2 원본을 최종 PASS로 덮어쓰지 않았다. 처음에는 대역의 tuple/snapshot/listening/detector 서명이 불완전했고, 관련 구검사1개는 생성자를 생략한 `__new__` 대역에 새 상태 필드를 보충했다. 생산 검사를 완화하지 않았다.
- 서로 다른 session/Ego212·512/센서ID 조합, 잘못된 실제 부모·중복 ID·spec·mount 구성·이전 session/World·GT source packet, 첫 원격 제동 확인 전 가속을 거부했다. 기존 duplicate GREEN/UNKNOWN/stale/오식별, 늦은 응답, readback 실패·Abort 후 재개 차단, P1A endpoint/P1E 이동lead/P1D 신호-곡률 연결 관련 검사는 통과했다.
- 운영337파일 중 **5개 변경·332개 동일**, 기존 config·Controller·codec·phase/P0·공식 SR·XOSC 원본은 동일. `before/`, `after/`, `implementation.diff`, `source-manifest.json`, `preservation.json` 참조. Git HEAD/branch/index 유지, commit/push0. V1와 과거 V2 본문·실패 원본 보존.
- 제한된 도구 환경의 첫 포트 조회는 접근 거부였으므로 그때의 `CanStart` 출력은 판정에 사용하지 않았다. 일반 Windows 읽기 전용 재확인에서 CARLA process/port0·C/D reserve 충족. UAC/WSL/서버 실행이 아니며 실제시험 재시도가 아니다.

## 새 단일시험 승인 준비

Run **`m4sr-live3-50afc51e339f4cb1974e2eb7016f3480`**. 준비 폴더 `../2026-10-12-m4-system-integration/p1c-natural-live-04/prepare-attempt-01/`, 미승인 초안은 같은 상위폴더 `approval-draft.json`.

공식 helper 생성/검증 및 metadata 함수를 재사용해 최종 폴더의6개 helper·바이트·해시·Bash 인자·경로를 확인했다. 운영337해시 봉인, 실제 PowerShell `Read-Approval`/`Assert-Live3Approval` 검사 및 helper parse·진단 허용경로 검증 PASS. 초안은 execution_authorized/criteria_confirmed/diagnostics_ready=false라 양쪽 언어의 실제 소비자가 거부한다. 허용 형태의 비교는 메모리에서만 했으며 approved/pending/claim/소진/실행 영수증은 만들지 않았다. 관찰 답변을 true로 작성하지 않았다.

**새 직접 승인 대상:** Town02/ClearNoon road5/lane1 약29m, Ego/monitor 각1·Ego≤10km/h. 자연RED→RGB 적색 정지→서로 다른GREEN2→재출발→목적지 정지. 신호 setter0. PRE_EGO911tick/45.55sim초, 정상1201요청/60sim초, 준비 포함120sim초, 전체600wall초/정리20초. 제어/Abort0.2초·guard0.05초 유지. WSL/CARLA/SR 각최대1, peer/core/인지worker 각1, 재시도0. 기존 TCP/UDP 두 규칙만 Windows172.29.80.1↔WSL172.29.86.81·포트2000–2002·EdgeTraversal Block 및 앱별 WER Type1/Count2; 정식 UAC Apply/Restore 각최대1, Actor·World·Windows·WSL 원복과 독립 확인. 주소 불일치 시 중단.

알려진 P1C 코드 연결 blocker는 이번 검증 범위에서 해결했다. **현재 Linux 주소·실제 센서 영상/부모·자연 위상 여유·실제 DDS 지연·차량 정지 성능은 새 승인 후 확인할 조건**이다. 과거 P1A/P1E actual 성공·P1A20 정속 유지 미달·P1C 실패·P1D 실제 미완료·R85/35kmh/보행자 보류 및 M4 미완료 유지. 다음 행동은 위 새 단일시험 승인이다. 이번 작업은 실행하지 않고 종료한다.
