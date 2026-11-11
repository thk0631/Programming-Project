# M4 재개30 — Scenario 요청·응답 계약 오프라인 구현 (2026-10-26)

**ScenarioRunner의 기존 센서·선행차 근거를 손실 없이 전달하고 기존 ScenarioCoreBridge의 응답을 원래 요청에 대응시키는 별도 메시지 계약을 구현·검증했다.** 통신 backend, 실제 ROS2/DDS 왕복, SR 차량 적용은 구현·실행하지 않았다.

프로젝트 루트는 `C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex`이며 아래 경로는 루트 기준이다. 재개28 `m4sr-20261014-town02-clearnoon-follow-28`의 직접 FOLLOW PASS(정상명령163/163, 최종제동후 GT gap3.150138807m, 정지1.000000015s, 충돌·veto·중단0, 전체원복PASS)를 보존한다. 이 기록은 ROS2 실제 통합 PASS가 아니다.

## 1. 변경 전에 실제 체크포인트 생성 — PASS

백업 경로:

`results/analysis/2026-10-12-m4-system-integration/resume-30/checkpoint/files/`

|항목|시작 시 실제 확인 및 복사 결과|
|---|---|
|Git HEAD|d5ee2cd3da9906111880d63cc96d5e5c07f30a13 유지|
|기존 미반영 대상|14개 모두 복사, 시작 목록 차이0|
|재개23~28 Git 제외 근거|802개 / 328,929,167bytes, 이전 목록 대비 추가·누락·크기변경0|
|관련 소스·테스트·V1·기존29 문서까지 포함한 전체|**970개 / 332,441,379bytes** 실제 독립 일반 파일 복사|
|저장공간|복사 직전 여유25,835,315,200bytes, 쓰기/읽기 probe 성공|
|무결성|970개 원본→사본 SHA256 및 복사 후 원본 재대조 모두 일치|
|복원 가능성|백업의 ros2_contract.py를 restore-probe에 다시 복사·읽기·SHA256 비교 PASS. 운영 파일로 실제 되돌리지는 않음|
|V1|519,340bytes / SHA256 fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94|

명시적인 원본 목록을 확정한 뒤 백업 디렉터리를 만들었다. 백업이 다시 원본 목록에 포함되는 순환 복사, hardlink/symlink 대체, 기존 사본 덮어쓰기 없음. 이전 inventory에는 전체802개의 SHA가 없었으므로 과거 SHA 일치라고 주장하지 않고 **이번에 얻은 현재 SHA와 실제 복사본 일치**를 기록했다. 원래 상대경로·크기·SHA·복사본SHA는 `checkpoint-manifest.json`의 970개 row에 있다.

이는 같은 프로젝트/로컬 저장장치의 독립 사본이며 디스크 장애에 대비한 외부 백업이나 GitHub 원격백업은 아니다. Git add/commit/push·ignore 변경0. 백업 PASS 이후에 운영 코드 수정을 시작했다.

## 2. 실제 수정 범위와 호출 경계

운영 코드 변경은 **`src/autonomy/ros2_contract.py` 하나**다. 기존 v1 함수와 직렬화 형식은 유지하고 파일 하단에 별도 `autonomy.scenario.v1`을 추가했다.

- 자료형: `ScenarioBinding`, `ScenarioRequest`, `ScenarioReply`.
- 요청 API: `encode_scenario_request(request)`, `decode_scenario_request(text, expected_binding)`.
- 응답 API: `scenario_reply_from_core(request, command, detail)`, `encode_scenario_reply(reply, request)`, `decode_scenario_reply(text, request)`.
- 검증/변환: `_scenario_value`, `_scenario_request`, `_scenario_selection`, `_scenario_reply`, `_scenario_binding`, `_scenario_stamp`, JSON/envelope 보조 함수.
- 신규 테스트: `tests/test_ros2_scenario_contract.py`의 `ScenarioCodecTests` 15개. 기존 테스트 수정0.
- 분석 스크립트: 이 폴더의 `preserve_before.py`, `run_checks.py`, `check_saved_evidence.py`, `finish_records.py`. 저장 원본 분석 및 기록 전용이며 실행용 승인/Runner를 만들지 않는다.

```text
기존 센서 결과 EgoEstimate + LeadSelection + SR SimulationClock
  → ScenarioRequest 생성 → encode/decode → 기존 자료형 그대로 복원
  → [테스트에서만] 기존 ScenarioCoreBridge.observe(estimate, selection, clock)
  → 기존 (ControlCommand, detail)
  → scenario_reply_from_core → encode/decode → 같은 요청의 제안임을 검증
  → 차량 적용 경로 없음
```

코덱은 Controller를 생성하거나 step/reset하지 않는다. 실제 호출은 향후 backend 책임이다. 기존 ThinCore의20km/h/2.85m/.70rad 설정을 SR의10km/h/MKZ기하 대신 사용하지 않는다. ScenarioCoreBridge, Controller, 센서·모델·Actuation·WeatherGate·watchdog·원본 XOSC·공식 SR·직접 Runner 변경0.

## 3. wire 필드와 의미

모든 메시지의 envelope는 `schema`, `coordinates`, `kind`, `payload`를 정확히 요구한다. `schema=autonomy.scenario.v1`, `coordinates=project_right_handed_m_rad_left_positive_steer`, `kind=request/reply`다. JSON 중복키·알 수 없는 필드·버전·종류·좌표계·65,536문자 초과를 거부한다. CARLA 객체나 임의 객체를 문자열화하지 않는다.

### 요청 payload

|필드|자료형/의미|
|---|---|
|binding.run_id/session_id|string, 비어 있지 않은 실행·세션 식별. 최대128문자|
|binding.world_id/ego_id|정수(불리언·실수 제외). World는0이상, Ego는양수. 큰 World ID도 정수로 보존|
|binding.core_config_sha256|소문자64자리 SHA256. 호출자가 고정한 route·scenario 설정·요청속도/기하/정책 구성 식별. 코덱은 파일을 읽거나 설정을 변경하지 않음|
|request_id|string, 요청 상관관계 식별. 생성·중복 추적은 호출자 책임|
|clock|기존 SimulationClock의 frame/timestamp_s. 시간은 simulation 기준이며 ROS 수신시각으로 대체하지 않음|
|estimate|기존 EgoEstimate의 status/ego/origins 전체. READY, sensor/derived EgoState, 현재 frame/time, 4개의 MeasurementOrigin|
|selection|기존 LeadSelection의 observation/evidence/candidate_index/bbox/diagnostics 전체|

4-origin은 두 고유 sensor_id의 이전·현재 쌍, `[GNSS,IMU,GNSS,IMU]` 순서에 해당하는 ID 반복, 이전frame/current frame, 동일 쌍 timestamp, 기존 .05초 간격(오차1e-7)·.1초 age 계약을 검사한다. 메시지 자체가 sensor_id의 물리적 종류를 인증하지는 않는다. 센서 생성자의 실제 소유권·ID 대응은 향후 기존 SensorLease/Readiness 경계가 계속 보장해야 한다.

현재 스키마는 **이 정지 선행차 시험에서 정상 코어 요청을 만들 수 있는 READY + 유효 on-route 선행차**에 한정한다. 관측 누락/INVALID/STALE/유효한 대상 없음은 정상 요청으로 직렬화하지 않고 거부한다. 이 거부를 실제 안전제동에 연결하는 것은 NEXT_STEP이며 이번 코덱이 제동했다는 뜻이 아니다. 범용 absence/준비 메시지 프로토콜을 새로 만들지 않았다.

LeadSelection은 RGB/Radar origin2개의 sensor source·frame/time·validity, 관측 stamp와의 대응, 기존 `lead_input_error`의 freshness/skew, 선택 인덱스·bbox·지원 근거를 검사한다. `diagnostics`는 기존 선택 producer의 **reason/confidence/supporting_point_count/velocity_supporting_point_count/ambiguity_present/eligible_candidate_count/route_rejected_indices/measurement_age_s/minimum_support/support_rejected**만 허용한다. confidence0.1 이상 및 기존 지원수의 정합성을 확인하되 측정값을 수정하지 않는다. bbox는4개 유한값과 양의 폭/높이를 요구하며 임의 화면 해상도로 자르지 않는다.

diagnostics의 measurement_age_s는 producer가 기록한 당시 값이다. stride2 재사용에서 **새 현재시각의 age로 덮어쓰지 않는다**. 요청 clock과 원본 관측 stamp를 따로 보존한다. GT/MOCK source는 이 scenario 계약에 허용하지 않는다. 테스트의 SENSOR 표기는 명시적인 합성 fixture이며 실제 센서 성공 근거로 세지 않는다.

route/Behavior/Controller의 운영 수치를 매 frame 새로 전송하거나 바꾸지 않는다. 다음 backend가 고정된 구성 fingerprint를 확인하고 기존 `load_stationary_lead_bridge` 설정을 사용해야 한다. 이번 저장자료 검사에서만 기존 scenario JSON SHA·route JSON SHA·승인 당시 요청10km/h를 정렬된 JSON으로 묶어 fingerprint를 만들었으며 payload를 `saved-evidence-02.json`에 보존했다. 원격 handshake 구현은 아직 없다.

### 응답 payload

|필드|자료형/의미|
|---|---|
|binding/request_id/clock|원래 요청과 정확히 일치. Run/Session/World/Ego/config, 요청ID, frame/time 중 하나라도 다르면 거부|
|valid|bool. RUNNING 결과는true, ABORTED 결과는false. 차량 적용 승인 플래그가 아님|
|command|기존 ControlCommand 또는 ABORTED의 명령없음 null. steer/throttle/brake 범위·유한값·동시가속제동 금지·현재 derived stamp 확인|
|detail|아래의 기존 ScenarioCoreBridge 반환 필드만 허용. 임의 runtime/GT/Actor 데이터를 추가할 수 없음|

RUNNING detail은 기존 observe 반환의 `state`, `applied`, `actuation_enabled`, `command_is_proposal`, `behavior`, `target`, `observation_status`, `observation`, `observation_age_s`, `abort_reason`, `controller_input_origin`, `signal_mode`, `freshness_bound_s`, `observation_validation_started_monotonic_s`다. target은 기존 MotionTarget의 모든 필드를 보존한다. 원본 요청 selection.observation과 응답 observation을 대조하며 정상 상태·현재 command/target stamp·기존 SENSOR_ONLY/DISABLED_BY_SCENARIO/.25 의미를 확인한다. 정지 target 또는 경로 target 없음인데 가속하는 모순도 기존 Controller 정지 계약에 따라 거부한다.

ABORTED detail은 기존 `_stop`의 `state/reason/applied/actuation_enabled/command_is_proposal`이다. 명령이 있다면 throttle0/brake1인 중단 제안이어야 하며 없는 명령을 임의 생성하지 않는다. command stamp의 validity를 true로 수리하지 않는다. 모든 응답에서 **applied=false, actuation_enabled=false, command_is_proposal=true**를 강제한다.

`scenario_reply_from_core`는 기존 asdict 결과에 남은 Enum/tuple을 JSON 문자열/배열 표현으로 옮기고 엄격히 검증한다. 이는 수치·상태·의미 변환이 아니다. SR이 나중에 덧붙인 sensors/ego_estimate/application/GT 평가 metadata는 코어 응답 detail에 넣지 않는다. 원본 자료는 별도로 그대로 보존한다. 코덱은 arbitrary reply가 실제 신뢰된 Controller에서 계산됐는지 인증하지 못하므로 향후 단일 worker와 발행자 소유권 검증도 필수다.

## 4. 시간·상태 검사의 경계

- frame/time 형식·현재 요청/응답 일치·기존 센서 freshness는 이번 구현에서 검사한다.
- request_id 중복, 이미 사용한 frame 재적용, 요청 순서 역행, late reply·응답 deadline은 **무상태 코덱에서 구현하지 않았다**. 동일 정상 메시지를 두 번 decode하면 같은 값이 나온다는 특성 검사로 이 한계를 명시했다. 중복 차단 PASS로 보고하지 않는다.
- wall timeout은 향후 요청 프로세스의 local monotonic으로 측정해야 한다. 응답 detail의 원격 monotonic은 설명용 원본으로만 보존하며 서로 다른 프로세스 시각을 빼지 않는다.
- .2초 watchdog/.05초 timer/추론2초 불변. 현 ros2_node의 timer clock 미지정 위험도 **미수정 OPEN**이다. JSON SimulationClock은 ROS /clock이 아니다.
- 저장 SR 간격 최대.234596751초 및 .2초 초과9개는 DDS 측정이 아니다. 통합 지연을 충족한다고 주장하지 않으며 실제 차량 경로를 열지 않았다.

## 5. 실제 오프라인 검사 결과

|검사|결과|
|---|---|
|신규 Scenario codec 15 + 기존 v1/Thin 16 + 직접 core 관련3|최종 **34 PASS, FAIL0, ERROR0, SKIP0, exit0** (`tests-03.json/txt`)|
|정상 요청·응답,4-origin·선택근거·identity 보존|PASS|
|누락/추가키·타입·NaN/Infinity·잘못된식별/상관관계·source·validity·frame/time·지원근거·잘못된명령 거부|PASS, 구체 subcase는 신규 테스트 원문과 로그|
|코덱 중 Controller.step 미호출·PI 상태 불변|PASS|
|합성 입력의 direct core vs codec를 거친 기존 core|명령/target/PI 상태 동일|
|재개28 실제 저장 입력163개 요청 왕복|**163/163 완전 동일**, origins4 및 전체 selection 필드 대조|
|재개28 저장 응답163개 왕복|**163/163 명령+core detail 동일**|
|실제 selection 근거|producer 결과82개 + 기존 stride2 재사용81개. 이전 origin/frame/time 그대로|
|저장입력 재계산 direct vs codec core|163개 명령/target/PI 동일|
|재계산 vs 당시 저장 command/target|163개 모두 동일, 차이0|
|기존 v1 변경전 codec vs 현재 codec|**329표본 직렬화 바이트 동일**(command/target326+World/Ego/Clock3)|
|ROS2/DDS actual, CARLA/SR actual|**NOT_RUN**|

저장자료 검사는 request ID와 config fingerprint만 **새 오프라인 검사 metadata**로 만든다. 과거 actual에 DDS 요청이 있었다고 꾸미지 않는다. 기존 frame·timestamp를 이용해 실제 commands의 observation과 실제 front-observations의 selection을 연결했고 누락을 가짜 값으로 채우지 않았다. 새 추론·센서 생성·차량 동역학 계산 없음. 제어명령 재계산을 새 차량 궤적 또는 성능 향상으로 해석하지 않는다.

### 최초 오류와 수정 기록

`tests-01`:33개 중19 PASS/ERROR14/assertion FAIL0/exit1. 모든 새 테스트의 공통 준비 과정에서 코어의 `asdict(MotionTarget)`에 남은 Enum/tuple을 JSON-only detail 검사에 바로 넣어 거부했다. `scenario_reply_from_core`의 표현 정규화만 추가했고 기존 코어는 변경하지 않았다.

`tests-02`:33 PASS. 이후 코드 검토에서 정지 target과 양의 throttle의 모순 검사를 추가하고 reply 누락/추가필드·정지 모순 테스트1개를 더했다. `tests-03`:34 PASS. 저장 근거 검사 `saved-evidence-01/02` 모두 PASS이며 최종 코드 기준은02다. 최초 실패와 중간 성공 원본을 삭제하지 않았다.

사용 명령은 기존 Windows Python `D:/CARLA/client-check/Scripts/python.exe -X utf8 -B`와 이 폴더의 `preserve_before.py`, `run_checks.py`, `check_saved_evidence.py`다. 검사 진입에서 CARLA/rclpy/SR/ML 실제 import를 차단했다. 기존 v1 Node 테스트의 명시적 메모리 대역은 실제 ROS2 메시지 송수신이 아니다.

## 6. 보존과 남은 작업

변경 전/후 diff는 `ros2_contract.py.diff`, `test_ros2_scenario_contract.py.diff`. 기존14개 목록·전체970개 before/backup SHA는 `checkpoint-manifest.json`, 종료 후 대조는 `preservation-check.json`, 최종 Git 목록은 `git-after.txt`에 있다. V1/과거V2/M4 이력 및 성공·실패 원본을 보존하며 문서에는 새 결과만 누적했다. 재개19 실패 raw에 쓰기 작업을 수행하지 않았다. 기존 실패를 전체 성공으로 변경하지 않는다.

다음 작업 하나는 **기존 ScenarioCoreBridge 단일 backend와 SR 측 요청 추적·응답 감시·실패제동·worker cleanup의 오프라인 연결**이다. 이때 steady clock 감시, duplicate core-step/apply 방지, 새로운 세션의 상태 초기화, late reply 폐기, 자동재개 금지, 기존 WeatherGate/readback/Actor/World 복원을 같이 검증해야 한다. 이번 계약이 그 기능들을 이미 제공한다고 보고하지 않는다.

실제 DDS/WSL 단계 및 CARLA 통합은 각각 별도 승인 이후다. 현재 기본 Controller는 Baseline, 재개28 직접FOLLOW PASS, M4전체 미완료, 이전 RGB timeout/Unreal 근본원인OPEN·속도제어PAUSED·C1~C3FAIL/C4 actual미검증·환경B CLEAR/EXECUTE NOT_READY를 유지한다.
