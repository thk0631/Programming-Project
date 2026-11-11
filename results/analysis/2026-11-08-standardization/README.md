# 공통 계약 표준화와 운영 코드 오프라인 통합검증 — 2026-11-08

**COMMON_CONTRACTS_STANDARDIZED_OFFLINE / ACTUAL_NOT_RUN.** 최신 미커밋 작업트리에서 구현했다. 실제 CARLA/RPC·WSL·ROS2/DDS participant·모델·UAC 실행, 새 실제 Run/승인/claim/receipt, Git index/commit/push 변경은 없다.

## 기준판과 이번 구현

기준은 `main`, HEAD `e905c75dc44f44325c549273e84308286c946217` 및 작업 시작 시 미커밋/미추적 파일이다. HEAD나 과거 ZIP으로 복원하지 않았다. 첨부 `Codex_새채팅_개발인계_표준화착수_20261108.md`와 이번 직접 요청을 따랐다. 저장소의 이전 HANDOFF_ONLY는 이 작업의 오프라인 개발 범위에 한해 갱신되며 실제시험 권한은 계속 없다.

- P1C 최초 부모 혼용 수정과 1201개 유한 기록 예산, 첫 원격 제동 확인은 현행판에 이미 있었다. 기존 수정과 증거를 이어받았다.
- `src/autonomy/sensor_binding.py`에 불변 `SensorLeaseIdentity`, `RuntimeSensorBinding`, `BoundSensorPacket`을 추가했다. phase가 있으면 기존 `ScenarioBinding` 전체를 보유하여 Run/session/World/Ego/config 일치를 확인한다. legacy 경로에 존재하지 않는 Run을 만들어 넣지 않는다.
- `BorrowedSensorLease`의 공유 GNSS/IMU/RGB/Radar 네 센서에 동일한 등록·생존·World·부모·타입·중복 검사를 적용했다. 콜백이 정확히 등록된 결속을 캡처하고 RGB/Radar 수집기는 같은 결속의 packet만 받는다. 다른 세션/World에서 숫자 Actor ID가 재사용돼도 이전 packet은 거부한다.
- 실제 Actor 확인은 기존 소유자 스레드의 생성/read 경계에서 한다. 콜백에 새 Actor/World 호출·tick·대기 루프를 추가하지 않았다. sensor 등록은 `listen`보다 먼저, 소유 목록 등록은 검증보다 먼저 수행하여 부분 생성 실패도 정리한다.
- P1C 계획의 논리 RGB ID/reference와 정적 hash를 유지하고, 확인된 실제 부모만 `bind_front_config`로 연결한다. 단순 문자열 변환·suffix 일치로 다른 부모를 허용하지 않는다. GNSS/IMU의 기존 numeric origin과 Radar 출처 형식도 유지한다.
- 영향 회귀에서 **별도 기존 결함**을 찾았다. P1E 신호 포함 계획을 선택했어도 공통 진입 검사에서 신호 없는 기본 계획을 다시 만들어 hash가 달라졌다. `ScenarioSession`과 `ScenarioActuation`이 선택 계획을 `require_offline_profile`에 전달하도록 수정했다. canonical config/layout/route/hash와 기존 `require_scope`를 확인하며, 실제 signal+lead 조합 금지는 유지한다.
- 정적 신호 계획은 `verify_integrity`로 생성 당시 hash와 현재 내용을 비교한다. 변경된 내용을 새 hash로 승인하지 않고 거부한다. 검사는 생성/진입 경계에만 두었다.

## 계약별 생성자·검증자·소비자

| 경계 | 이번 처리 및 유지한 책임 |
|---|---|
| Run/session/World/Ego | 기존 `ScenarioBinding` → immutable lease identity → owner read 검증. config/Run 변경도 거부 |
| 센서 | factory 검증 → runtime binding → bound callback → packet envelope → 기존 collector/측위/신호 생산기 |
| frame/시간 | `Stamp`·`SimulationClock`·기존 source/age/skew/stride 검증 재사용. simulation time과 monotonic deadline·request 순번은 별개 |
| 경로·기하·계획 | 기존 prepared route/hash·29m 배치·차체 검사 유지. 선택 P1E 계획을 생성자부터 검증자까지 전달; signal 내용/hash 대조 |
| DDS | 기존 schema/strict codec/프로필 권한 및 peer/core 독립 직렬화 유지. packet envelope는 프로세스 내부 전용 |
| 판단·적용 | 단일 Controller → 단일 consume/apply → 다음 frame readback/END ACK. 신호·lead·곡률·종점 cap과 fault latch 유지 |
| 정리 | 소유 센서만 stop/destroy. 부분 listen 실패·late callback 차단·정상 종점/신호 중간정지/고장 구분 유지 |

공통화 적용은 위 네 센서와 선택 계획 전달 경계다. 모듈의 depth 자료형 지원이 R85 depth adapter 전체 공통화를 뜻하지 않는다. depth 운영 분기, PI/Controller, codec, P0/phase, 정상/Abort 0.2초·guard 0.05초, 설정/XOSC는 유지했다.

## 실제 운영 연결 검증

`tests/test_p1c_sensor_flow.py`의 현행 약29m `remote_route_signal_live10_v1`을 사용했다. 아래는 운영 함수를 실제 호출한 **외부 API 합성 대역 검사**다.

| 단계 | 호출된 운영 경계 |
|---|---|
| 준비·생성 | `load/signal_plan`, 자연 RED 확보, `runner_type._prepare_ego_vehicles`, `ScenarioSession.claim`, 실제 sensor/session/actuator factory |
| 입력·인지 | `BorrowedSensorLease`, 실제 listen callback·ControlTap·SensorEgoProvider·FrontPipeline·RadarStartupCollector/FrontShadowCollector, 합성 BGRA → 실제 RGB HSV/ROI 생산 |
| 원격 계산 | peer/core 각각 독립 JSON 입력 → `assemble_live_child` → 기존 codec·DDS peer/core endpoint → 단일 `ScenarioCoreBridge/Controller.step` |
| 적용·종료 | 실제 consume/apply → 기존 SR 소유 tick 대역 → 다음 frame readback/ACK → RED 1초 정지 → UNKNOWN/GREEN1 유지 → 서로 다른 GREEN2 재출발 → 목적지 1초 정지·제동 확인·cleanup |

**고유 68개 최종 PASS**. 총 91회 unittest invocation에는 초기 selector loader ERROR 2회와 변경 영향에 따른 재검증이 포함된다. 최초 실패를 최종 PASS로 덮어쓰지 않았다. 최종 전체 흐름 `integrity-final-flow/`는 **759 정상 요청/step/consume/apply/readback, ACK 2277, 목적지 앞 약0.20m, 두 속도0 연속21표본/1초**, 정상 종점 판정·최종 제동 확인·자기 센서/worker 정리를 통과했다. 최종 운영338파일은 이 실행 직전 source manifest와 일치하며 P1C plan hash도 최초 표준화 단계와 동일하다.

수정 전 dead sensor/foreign World/같은 부모 번호의 다른 World를 거부하지 못한 3개 assertion을 재현하고, 동일 검사로 수정 후 통과했다. P1C 과거 부모 오류는 보존된 실패 직전 source를 같은 factory에 넣어 재현했다. 최초 실패 source를 현행 파일 위에 덮어쓰지 않았다.

새 검사에는 다른 World/session의 동일 숫자 ID 정상 결속, 이전 packet/GNSS callback 거부, sensor ID/type/World/부모 변경, 부분 listen 실패, readback 누락·불일치 시 ACK/정상 확인 미증가와 fault 후 재개 금지가 포함된다. P1A endpoint/late·stale, P1E 이동·감속·정지·fresh 재출발 및 신호/종점 cap, P1D 신호·곡률·잘못된 조향/결속 회귀도 통과했다.

## 증거·실패 이력·보존

- `test-summary.json`: 고유 검사별 최종 판정과 각 시도의 실제 종료코드. `*/unittest.log`는 최초 실패를 포함한 원문이다.
- 초기 selector 오기 2개 loader ERROR, 수정 전 3개 assertion 실패, 기존 P1E 계획 전달 ERROR, client-check Python의 lxml 부재 ERROR, 생성자를 생략한 구형 depth fixture의 `driving` 누락 ERROR를 보존했다. 실제 결함·실행환경·검사 대역 오류를 구분한다. lxml은 이미 설치된 base Python에서 해당 검사만 재확인했으며 설치하지 않았다. depth fixture는 생성자 기본값과 새 packet 결속을 공급하여 기존 검증을 유지했다.
- 운영337개 중6개 수정·331개 동일, 공통 모듈1개 추가로338개. 관련 기존 검사5파일 수정·검사2파일 추가. 시작558파일 중547개 동일·11개 수정·3개 추가다. 변경 파일의 기존 UTF-8·줄바꿈을 유지했다.
- `before/`, `after/`, `implementation.diff`, `preservation.json`: 이번 변경 전후 바이트와 최소 diff. `baseline.json`: 시작 당시 558개 소스/설정/검사/스크립트, Git 상태, 이전 P1C 근거·미승인 준비 파일 1967개의 hash.
- 최종 보존 대조 PASS: 이전 P1C 근거·미승인 준비 파일 **1967개 hash 전부 동일**, Git HEAD/branch/index/staged 동일, 7개 기존 문서의 과거 본문은 원문 그대로 남아 있다.
- `plan-propagation-finding.json`: 신호 포함 P1E 계획을 기본 계획으로 다시 읽던 실패와 수정 근거.
- `flow-summary.json` 및 최종 전체 흐름 폴더: 생산 함수별 결과·센서 결속·정상 종료·정리 원본. 로그의 기존 `actual=EXERCISED`는 운영 함수가 호출됐다는 필드이며 실제 CARLA 실행이 아니다.

## 남은 범위와 다음 작업

합성 World/Actor·GNSS/IMU/RGB/Radar·모델 출력·통신 Bus·시계와 위치/속도를 사용했다. 차량 물리, 실제 센서 자세/영상 품질, 실제 DDS 지연, 실제 자연 신호 여유·제동·World/Windows/WSL 원복은 이번 검증 대상이 아니다. 전체 M4 완료나 모든 미래 연결 결함 제거를 뜻하지 않는다.

P1A10/P1E 과거 actual PASS, P1A20 정속 유지 미달, P1C 과거 실패·신호 복원 FAIL, P1D actual 미완료를 유지한다. 목표20km/h·≥25km/h 주의 정책, R85/35km/h 확대/신규 보행자 기능 보류도 유지한다. 미승인 준비 Run `m4sr-live3-50afc51e339f4cb1974e2eb7016f3480`과 source337 manifest를 갱신하거나 재사용하지 않았다. 이번 수정판과 오래된 준비본은 같은 판이 아니다.

다음 단일 작업은 **P1D 좌·우회전의 공식 센서 생성 경로를 같은 계약으로 연결해 오프라인 종단검증하는 것**이다. 새 기능·실제시험은 후속 지시 범위로 진행하며, actual은 그때의 새 Run/현재 소스/새 직접 승인과 안전조건 확인이 필요하다. 이번 작업은 새 actual 준비물을 만들지 않는다.
