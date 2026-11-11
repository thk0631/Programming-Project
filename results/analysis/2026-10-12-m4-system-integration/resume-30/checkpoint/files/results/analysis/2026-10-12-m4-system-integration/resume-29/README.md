# M4 재개29 — ROS2–ScenarioRunner 소유권·제어 경계 사전검토

작성: 2026-10-14. **오프라인 설계 검토 완료. B안 선택, 운영 통합 구현 NOT_IMPLEMENTED, 실제 ROS2–CARLA 통합 NOT_RUN. 현재 코드 그대로의 실차량 제어 연결은 BLOCKED다.**

단일 tick·Controller·Actuation 소유권을 유지하는 구조는 설계할 수 있다. 그러나 현재 두 경로를 단순 결합하면 입력 근거·코어 설정·응답 검증이 달라지고, 기존 0.2초 통신 감시와 실제 처리 간격도 충돌할 수 있다. 이 보고서의 새 인터페이스 이름은 **제안**이며 구현됐다는 뜻이 아니다. 실제시험 준비 완료로 판정하지 않는다.

## 1. 서로 다른 두 기준점

|근거|확인된 범위|확인되지 않은 범위|
|---|---|---|
|재개28 `results/m4/m4sr-20261014-town02-clearnoon-follow-28/`, `resume-28/final-assessment.json`|ClearNoon Town02 정지 선행차 단일 FOLLOW PASS. 정상 명령 163/163 readback = CRUISE40+FOLLOW123, 정상 접근6.841646m, 마지막 정상 GTgap3.155049m, 정지 유지1.000000015s. Actor/World/서버/Windows/WSL 정리 PASS.|ROS2가 차량 제어 경로에 없음. 18초 만료 actual NOT_EXERCISED. 일반 인지 강건성·M4 전체 완료 아님.|
|`results/analysis/2026-10-12-m4-dds-actual/dds-01/summary.json`와 기존 DDS 보고서|실제 rclpy/Fast DDS 독립2프로세스씩 5사례 PASS. 정상24/24, 오류사례 준비 포함 정상 출력32개 직접 계산 재현. INVALID/STALE/누락/publisher 종료·자동재개 차단.|입력은 합성. 실제 차량 apply_control 없음. publisher 재기동 별도 actual은 수행하지 않음.|

재개28 원본 `source-manifest.json`의 **127개** 파일은 이번 시작 시 모두 일치했다. 이는 해당 manifest의 범위이며, 별도 launcher manifest까지 합친 과거148개 검사와 혼동하지 않는다. 기존 ROS2 실제 결과는 저장 근거로 확인했으며 이번에는 WSL을 기동하지 않았다.

## 2. 실제 호출 흐름

### 기존 SR 직접 경로 — 재개28 actual PASS

```text
scenario_runtime.execute → runner_type의 IntegratedRunner / 공식 ScenarioRunner.run
  → 공식 ScenarioManager._tick_scenario: GameTime·DataProvider 갱신 → tree.tick_once
  → UpdateAllActorControls.update → ActorControl.run_step
  → ScenarioController.run_step → ProposalLoop.step
      session.validate / 이전 명령 다음-frame readback / FollowTermination
      WeatherGate / ActorPreparation / BorrowedSensorLease.read
        ControlTap.collect → SensorEgoProvider.update → EgoEstimate(4개 origin)
        FrontPipeline.update → RF-DETR worker → RGB/Radar association → select_lead
      ReadinessGate.accept / 최초 유효 lead 확인
      ScenarioCoreBridge.start·observe → SensorFollowControl.step
        route.project·route.at → WorldState → decide → endpoint_target
        → 기존 Baseline Controller.step(dt=.05)
      ProposalLoop.record → WeatherGate → ScenarioActuation.step
        → 독립 GT veto / _sensor_lead_valid → _apply
  → 공식 SR의 기존 world.tick → 다음 ProposalLoop.step/confirm_previous
```

`ScenarioManager`의 `--agent` 경로는 사용하지 않는다(`args.agent=None`). `PacedWorld.tick → TickPacer.request`는 SR이 요청한 tick의 간격만 조절하며 별도 tick 생산자가 아니다. NO_CATCH_UP은 50ms **최소 간격**이지 벽시계20Hz 보장이 아니다.

### 기존 ROS2 경로 — 합성 입력의 DDS actual PASS

```text
check_m4_dds.main → peer_worker + core_worker (서로 다른 PID)
peer_worker/sample → 합성 GNSS/IMU → SensorEgoProvider → WorldState + SimulationClock
  → encode → world_state / simulation_clock (std_msgs/String의 JSON)
core_worker → ros2_node.create_node → ThinNode.receive
  → MessageBridge.receive (session·순서·frame 결합·watchdog)
  → ThinCore.step → decide → 자체 Baseline Controller.step
  → wire_result → ThinNode.emit → motion_target / control_command / status
peer_worker → 수신·직접 계산 비교. actuator_bound=false, CARLA API 없음.
```

실제 심벌과 행 번호는 `source-symbols.json`에 저장했다. 오래된 소스 docstring의 NOT_RUN 문구를 최신 actual 판정의 근거로 사용하지 않았다.

## 3. 현재 소유권과 B안에서 유지할 책임

아래 경로는 `src/autonomy/` 기준이다. B안 열은 모두 **미구현 설계**다.

|대상|현재 실제 클래스·함수|B안의 단일 책임|
|---|---|---|
|World·Ego/lead 생성|`adapters/scenario_runtime.runner_type`의 `IntegratedRunner._load_and_wait_for_world/_prepare_ego_vehicles`, 공식 SR/CarlaDataProvider|SR 유지. ROS2는 World/Actor 핸들을 받지 않음.|
|tick|공식 `ScenarioManager._tick_scenario`와 초기화의 SR/DataProvider, `PacedWorld.tick`, `m3_tick_pacing.TickPacer.request`|SR만 진행. ROS timer는 simulation clock을 만들지 않음.|
|원본 callback|`BorrowedSensorLease._localization_callback/_front_callback/_callback_record`, `ControlTap.push/collect`|SR 프로세스의 기존 sensor lease. frame/time/source/id를 그대로 보존.|
|EgoState|`BorrowedSensorLease.read → localization.SensorEgoProvider.update`|기존 GNSS/IMU provider 유지. 두 연속 GNSS/IMU 쌍의4개 origin도 전달.|
|선행차 관측|`FrontPipeline.update → detect_candidates → RadarCameraShadow.consume → select_lead`|기존 SR 측 producer 유지. RGB 원본과 Radar/추론 기록은 현재 위치에 저장.|
|WorldState·Route·MotionTarget|`ScenarioCoreBridge.follow`의 `SensorFollowControl.step`이 경로 투영·WorldState·decide·endpoint_target 수행|ROS2 코어 프로세스의 동일 `ScenarioCoreBridge` 한 개. Route/요청속도/geometry는 검증된 고정 구성으로 결합.|
|Controller 상태|SR: `ScenarioCoreBridge.__init__`의 `follow.controller`; ROS: `ThinCore.__init__`의 `controller`|B안에서는 전자만 원격에서 step. ThinCore를 동시에 실행하지 않음. SR 직접 계산 fallback도 금지.|
|ROS2 송수신|`ros2_node.create_node`의 ThinNode, `ros2_thin.MessageBridge`, `ros2_contract.encode/decode`|별도 명시적 scenario 모드. SR peer는 전달·대기만, worker는 코어만. 현재 일반 thin 모드는 보존.|
|정상 명령 적용|`ProposalLoop.record → ScenarioActuation.step → _apply`|기존 SR 프로세스에 유지. ROS callback에서 apply_control 금지.|
|생성 직후 제동|`IntegratedRunner._load_and_wait_for_world` 내부 `on_spawn`의 full brake|Actuation arm 이전의 기존 생성 안전 경계 유지. 두 번째 정상 제어기가 아님.|
|안전 veto·제동|`ScenarioSession.validate`, `ReadinessGate.accept`, `WeatherGate.check`, `ScenarioActuation._binding/_sensor_lead_valid/_supervise/emergency_stop`|현재 로컬 감독 유지. ROS2 통신 정상 여부가 이 검사를 대체하지 않음.|
|readback·종료|`ScenarioActuation.confirm_previous`, `ProposalLoop._begin_stop/_finish_stop`, `FollowTermination`|기존 다음 SR frame에서 확인 후 단일 SR stop. 정상·안전중단·18초 만료 구분.|
|timeout|센서 lease/ControlTap, detector `_exchange`, ROS `MessageBridge.poll`, `FollowTermination.decision`|각 clock/소유자 유지 + SR 측 응답 감시 추가 필요. 원격 stop 메시지 도착에 의존하지 않음.|
|센서·worker 정리|`ProposalLoop.close`, `BorrowedSensorLease.close`, `ScenarioActuation.close`, `ScenarioDetectorProcess.close`|기존 책임 유지. 새 통신 peer/worker만 별도 소유·종료 확인 추가.|
|SR Actor·friction 정리|`IntegratedRunner._cleanup` → `cleanup_manager_once` → 공식 manager/provider → `PacedWorld.cleanup_friction_once`|소유한 객체만 한 번 정리. 모르는 Actor 삭제 금지.|
|World·서버·OS·WSL 정리|`execute.finally → scenario_lifecycle.restore_world`; `invoke_m4_scenario_session.ps1` 및 소유 세션 감독|동일 World/초기 settings·weather·view/전체 신규Actor0 확인, 서버·Windows·WSL은 독립 판정.|

`BorrowedSensorLease`와 runtime의 Route 조회도 `load_stationary_lead_bridge(...).follow.route`를 사용하므로 계산하지 않는 Controller 객체가 일시적으로 생성된다. 이것을 두 개의 실행 중인 제어기로 과장하지 않는다. 핵심 금지는 **동일 frame에 두 코어가 step하거나 두 소유자가 정상 명령을 적용하는 것**이다.

## 4. 그대로 결합할 수 없는 차이

1. **코어가 다르다.** 현재 thin은 기본 `BehaviorConfig.cruise_speed_mps=20/3.6`, `Controller(2.85,.70)`다. 재개28은 승인값10/3.6과 MKZ 기하 `Controller(2.86046875,1.2217303432379762)`를 사용한다. thin에는 `SensorFollowControl`의 route projection·endpoint_target·LeadSelection 근거 검증이 없다. 단순히 제어명령 topic만 적용하면 재개28의 동작 보존이 아니다.
2. **원본 출처가 축약된다.** WorldState의 lead observation만으로는 `ScenarioActuation._sensor_lead_valid`가 요구하는 EgoEstimate4 origins, LeadSelection/ObservationEvidence를 복구할 수 없다. Stamp가 SENSOR라는 선언은 센서 정체성 인증이 아니다.
3. **결과 결합이 없다.** 현재 target/command/status는 별도 topic이며 status에는 frame/sequence가 없다. 세 topic의 마지막 값을 임의 조합하면 다른 frame·오류 상태와 섞일 수 있다.
4. **원격 명령 수신 측 안전 경계가 없다.** thin은 적용 코드가 없으며, SR도 DDS 결과 수신·현재 요청 대조·응답 timeout·원격 worker 사망 검사를 아직 갖지 않는다.
5. **통신 감시와 실행 속도가 다르다.** §6의 0.2초 제약은 단순 전송 연결 전에 반드시 다뤄야 한다. 임계값을 바꾸거나 타이머를 끄는 안은 채택하지 않는다.

## 5. 메시지 계약: 존재 / 누락 / 최소 제안

현재 wire는 `schema=autonomy.thin.v1`, 좌표계, `session`, `synthetic`, `kind`, `payload`의 정확히6개 필드다. 기존 v1의 엄격한 필드 검사·nullable 값·오른손 좌표·m/mps/s/rad·내부 좌회전 양수 steer는 보존한다.

|정보|현재 실제 계약|B안 최소 제안 — MISSING|
|---|---|---|
|Run/Session|session 문자열 비교 있음. 독립 run_id 필드 없음.|현재 run_id를 session에 일대일 결합. 새 세션만 활성화하고 완료/오류 세션 재사용 금지.|
|World·차량|wire에 없음. SR 로컬의 world_id/actor_id 검증은 있음.|envelope에 world_id, ego_id. wrapper의 소유권 대조용으로만 사용하고 코어/인지 특징에 넣지 않음. lead GT identity/위치/속도는 보내지 않음.|
|frame·simtime|Stamp와 SimulationClock 존재. world/ego는 clock과 일치 검사, 순서는 frame으로 확인.|현재 요청 frame/time + 원본 측정 stamps + 고정 dt를 그대로 보존. 수신 시 현재 SR snapshot과 재대조.|
|요청·응답 순서|별도 sequence/request_id 없음.|세션 내 증가 request_id, 입력 payload hash, 응답의 동일 request_id/hash. frame+1·중복 처리/적용 차단을 별도 검사.|
|source·validity|각 Stamp 존재. GT/default MOCK 차단. synthetic flag 있음.|정상 scenario 모드는 synthetic=false, 실제 sensor manifest와 origins 일치. 유효성 값을 새로 true로 만들어 복구하지 않음.|
|EgoState|position/speed/yaw/stamp 있음.|`EgoEstimate.status/ego/origins` 전달 추가. 기존 타입 재사용, 임의 roll/pitch 추가 없음.|
|WorldState·LeadSelection|WorldState의 ego/lead/signal/route/stamp codec 있음. **LeadSelection/EgoEstimate codec 없음**.|입력은 검증된 EgoEstimate+LeadSelection+SimulationClock. worker의 기존 SensorFollowControl이 WorldState를 생성. observation/evidence/origins/coverage/invalid_reason를 손실 없이 전달하고 WorldState는 결과 근거로 기록.|
|Route·MotionTarget|RouteProgress는 현재 target/progress/finished/stamp. MotionTarget은 한 목표점/속도/stop/behavior/reasons/stamp. 전체 Route 아님.|새 session 초기화에서 현재 route 파일/hash·시나리오/설정 hash·요청속도10km/h·geometry·baseline 정책을 검증. 전체 경로를 매 frame 새로 만들어 보내지 않음.|
|ControlCommand|정규화된 steer/throttle/brake/stamp, 범위·동시가속제동 거부.|동일 값을 **proposal**로 반환. 적용 여부는 로컬 readback만 결정. 원격 applied=true 주장 금지.|
|오류·STOP|ThinCore CoreResult.status, target.reasons, invalid/brake1 존재. status JSON에는 session/synthetic/status/actuator_bound만 있음.|하나의 원자적 reply에 status/reason/core state/target/command/현재 요청 식별 결합. 정상/STOP을 target·stamp와 교차검사. 오류 발생 frame과 마지막 정상 frame을 구분.|
|실제 시각|Node event_sink에서 수신·출력 monotonic 기록; 전송 공통 envelope에는 없음.|각 프로세스 PID·로컬 monotonic·요청ID로 send/receive/core-start/end/apply/readback 기록. 서로 다른 시계 숫자를 무조건 빼지 않음.|

기존 `_convert`는 tuple[str,...]만 지원하며 origins의 dataclass tuple, bbox tuple, diagnostics dict는 처리하지 않는다. 새 scenario용 엄격한 codec이 필요하다. diagnostics는 자유로운 객체 직렬화가 아니라 실제 LeadSelection 필드의 유한값/구조를 명시해 기록하고, 차단 근거를 문자열로 버리지 않는다. 새 schema를 별도로 두어 v1 송수신을 암묵적으로 바꾸지 않는다.

## 6. 시각·watchdog·지연

|계약|현재 책임·수치|통합 시 유지할 의미|
|---|---|---|
|simulation clock|SR snapshot, dt=.05s, 다음frame, NO_CATCH_UP|ROS2 수신시간/OS epoch로 대체 금지. 기다리는 동안 추가 tick 금지.|
|GNSS/IMU|ControlTap.collect wall wait 기본2s; SensorEgoProvider TimingPolicy(.1,.1); ReadinessGate 4 origins|자료 수신 제한과 simulation freshness를 구분.|
|전방 packet|BorrowedSensorLease.read 별도 wall2s|해당 frame RGB+Radar만 허용. 누락을 absence로 바꾸지 않음.|
|추론|ScenarioDetectorProcess startup90s, 각 실제 `_exchange` 응답2s|프로세스 준비와 실제 영상 응답이 다름. 첫 추론도2s, 저장 warmup0 유지. DDS deadline으로 복사 금지.|
|lead freshness|follow_stamp_fresh .25s 및 기존 float32 표현오차 범위, skew .25s; 기존 stride2 원본 재사용|전송 지연 때문에 재timestamp/새 관측으로 세지 않음.|
|Behavior/Controller|Behavior max_age .5s; Controller target .1s 및 같은frame|더 엄격한 SR/provenance 검사를 생략하는 허용치가 아님.|
|ROS 입력 stream|MessageBridge: 첫 입력 전 WAITING_INPUT, 첫 입력/마지막 정상 결합 후 **.2초 초과** → latch. ThinNode timer .05s|simtime 정지와 무관한 receiver monotonic. timer는 hard realtime 보장 아님. 잘못된/중복 메시지가 감시 기준을 새로 만들면 안 됨.|
|센서·lead 준비 / FOLLOW 종료|기존 ReadinessGate·lead 준비2s **simulation**, FollowTermination 첫 정상 활성화부터18s **simulation**|DDS 발견 대기나 통신 timeout과 다른 시계. timeout은 정상 정지 성공이 아님.|
|신규 DDS reply 대기|현재 MISSING|SR peer에서 전송 직전 local monotonic부터 유한한 응답한도. 초기 설계 한도는 기존 통신감시와 같은 **최대.2s**, 별도 2s 허용 없음. 현재frame의 Weather/소유권/원본 증거/응답 만료를 적용 직전 재확인.|

**저장 근거의 시간 제약:** 재개28 정상163개 중 연속162쌍의 기존 lead 검증 시작 간격은 중앙값 **0.1288462005s**, 최대 **0.234596751s**(112848→112849), .2초 초과 **9개**다. 적용 이벤트 간격도 최대0.235035910s/.2초 초과9개였다. 해당 simulation 간격은 .050000000745s다. 실제 추론82개 중 첫1.453432720s, 나머지 최대.132844974s. 근거 `timing-evidence.json`.

이는 **같은 SR 프로세스에서 저장된 처리/적용 간격**이며 아직 없는 DDS 전송시간이 아니다. 이 간격을 기존 MessageBridge의 local wall 입력으로 주입하는 대역에서는 `MISSING_OR_TIMEOUT`과 자동재개 차단을 확인했다. 따라서 그대로 주기 연결해도 항상 작동한다고 주장할 수 없다. 최초 추론은 최초 정상 메시지 전이므로 discovery/준비 상태에서 수행하고 그 자체를 .2초 통신소실이라고 판정하지 않는다. 그러나 첫 정상 메시지 이후에는 .2초 감시를 중지·재시작하거나 heartbeat로 last_success를 갱신하여 우회하지 않는다.

선택 B안은 보수적으로 기존 .2초 감시를 유지한다. 다음 구현은 이 지연에서 **정확히 중단되는 것**까지 검증한다. 그 다음 실제 무차량 DDS 준비시험에서 SR 측 입력주기+송수신+코어+로그 비용이 한도 내인지 계측해야 한다. 만족하지 못하면 실제 차량 단계는 BLOCKED로 남긴다. 개선이 필요할 경우 별도 근거와 승인으로 실행 비용/스케줄 구조를 검토하며, 이번에 timeout 변경이나 가짜 신선도 갱신을 설계에 끼워 넣지 않는다.

첫 입력 전 일반 thin의 discovery 대기는 무제한 WAITING_INPUT이다. 실제 결합에서는 차량이 항상 준비제동 상태인 동안만 허용하며, 상위의 별도 유한 프로세스 준비 마감이 필요하다. **그 신규 시작 마감 수치는 미확정**이며, 기존 DDS 테스트의8초 발견 대기를 운영 안전기준으로 승격하지 않는다. 준비 완료 후에만 core START를 승인한다.

## 7. 장애별 최종 처리 계약

현재 로컬 기능과 **새 통신 경계에서 필요한 처리**를 구별한다. 신규 DDS 장애 처리는 아직 실제 차량에 연결되지 않았다.

|장애|현재 근거 / 필요한 추가 감지|설계상 결과|
|---|---|---|
|입력 또는 reply 누락|MessageBridge .2s 입력감시 있음; SR reply deadline MISSING|현재frame에 정상명령0, 로컬 `_begin_stop → boundary.emergency_stop`; latch 유지.|
|publisher/subscriber/worker 종료|DDS publisher 종료는 기존 actual 확인. SR의 원격 명령 수신 측 감시는 MISSING|소유 PID 종료/응답 timeout 중 먼저 확인된 사유로 로컬 stop. 원격 STOP 도착 대기 금지.|
|DDS 지연·timeout|현재 MessageBridge.poll; 신규 peer local deadline 필요|늦게 온 정상 reply 폐기·증거 기록. 같은 요청 재시도·direct fallback 금지.|
|frame gap/중복/역순·timestamp 역행|ThinCore/MessageBridge와 SR 연속tick 검사 각각 존재|codec/수신 경계에서 core step 이전 거부. 적용 직전 한 번 더 대조. 따라잡기 step 금지.|
|stale/future/INVALID·잘못된source|기존 sensor/lead/command 검사 존재|값을 보정해 정상 처리하지 않음. INVALID remote stop은 정상 command로 넣지 않고 로컬 안전 중단 경로 사용.|
|World/session/ego 불일치|wire에는 session만, 로컬 Session.validate 있음|새 envelope+현재 World/borrowed Ego+보관 중 요청 일치 필수. 잘못된 Actor에 제동 명령도 보내지 않음.|
|중복 명령/late reply|Actuation.normal_frames와 next-frame readback 존재; 원격request-ID 검사 MISSING|한 Controller update·한 정상 apply/frame. 안전 우선제동이 같은 frame에서 추가되는 기존 예외는 유지.|
|readback 불일치|ScenarioActuation.confirm_previous 및 검사 PASS|즉시 로컬 안전제동, 이전 정상명령 평가표본 폐기, 다음 SR tick에서 제동 확인.|
|WeatherGate 실패|record 이전/센서 readiness/정상명령 전 check, 대역·재개28 actual 확인|DDS reply가 정상이어도 적용 금지. 환경사전검사 실패로 기록.|
|Actor/server 소유권 상실|Session.validate/_binding/SameWorldClient 및 cleanup 있음|안전제동 **시도**와 성공을 구분. RPC 불가 시 readback/World복원 NOT_VERIFIED; 프로세스0으로 PASS 대체 금지.|

실패 후 SR 쪽 stop latch와 remote core의 fault를 유지하며 다음 정상 메시지로 복구하지 않는다. 세션 종료/소유 worker 종료 후 **새 승인된 세션의 새 Controller 상태**에서만 재개할 수 있다. 기존 프로세스 내부 PI 상태를 다른 세션에 넘기지 않는다.

DDS callback은 결과·fault를 제한된 버퍼에 기록하는 것만 허용한다. CARLA를 만지는 일은 기존 SR 실행 스레드의 단일 Actuation 경계로 돌아온다. DDS 대기는 작은 유한 polling으로 종료/timeout을 확인하되 wall deadline을 늘리지 않는다. 이전 적용 명령을 새 frame의 명령으로 재발행하지 않는다. SR 소유 tick이 멈춰 있는 동안의 마지막 물리 명령은 새 적용이 아니지만, timeout 시 같은 frame에서 제동으로 대체하고 다음 **기존 SR tick** readback을 요구한다. SR 프로세스 자체가 멎거나 서버가 죽는 경우의 즉각 제동은 현재 구조로 보장하지 않으며 별도 프로세스 감시와 종료 증거가 필요하다.

센서/추론의 동기 대기 중에도 통신 감시를 수행하려면 SR peer의 제한된 executor를 별도 수신 스레드에서 돌리는 경계가 필요하다. 이 스레드는 **fault만 고정**하고 차량을 제어하지 않는다. 기존 SR 스레드가 추론 응답을 기다리는 중이면 실제 제동 호출은 그 유한 대기가 반환하거나 실패한 뒤에야 가능하다. 따라서 `.2초 감지`를 `.2초 내 CARLA 제동 완료`로 주장하지 않는다. 동기 SR이 다음 tick을 진행하지 않는다는 계약이 이 동안의 전제이며, main-loop 정지·서버 상실까지 견디는 차량 안전기능은 이번 범위를 벗어난다. 새 통합 검사에서는 이 지연과 감지→제동→다음frame 확인 시각을 따로 기록해야 한다.

## 8. A/B 비교와 선택

|안|장점|제약|선택|
|---|---|---|---|
|A: 직접 FOLLOW 유지·ROS2 관측 전용|기존163/163 경로에 영향이 작음|DDS가 없어도 차량이 달리므로 ROS2가 필수 제어 경로라는 M4 증거가 아님|주 목적에 부족. 이번 다음 단계로 선택하지 않음.|
|B: 센서입력 DDS 왕복→단일 기존 코어→기존 Actuation|통신 실패가 실제 제어 승인에 반영되고 기존 알고리즘 재사용 가능|provenance/설정/소유권/왕복마감/환경 호환 검증 필요|**다음 최소 구현 대상으로 선택**, actual READY 아님.|

```text
[SR 프로세스] 센서/인지/Readiness/Weather, 현재 요청 1개 보관
    → 요청(EgoEstimate + LeadSelection + Clock + 세션/World/ego/구성 식별)
    → [ROS2 코어 프로세스] 실제 ScenarioCoreBridge 1개만 start/observe
    → 응답(요청식별 + WorldState + MotionTarget + ControlCommand + 상태/이유)
    → [SR 프로세스] 만료/중복/입력근거/Weather/GT veto 재검사
    → 기존 ScenarioActuation → SR 기존 다음tick → readback
```

SR peer와 코어 node는 같은 기존 WSL 배포판의 로컬 DDS 사용을 우선한다. CARLA 서버는 기존 Windows, CARLA RPC는 SR만 사용한다. 기존 Humble/시스템Python3.10과 SR venv/Python3.10이 있다는 저장 근거는 있으나 **SR venv에서 rclpy를 실제 import·송수신할 수 있는지는 NOT_VERIFIED**다. 기존 상위 스크립트는 ROS setup을 source하지 않는다. 나중에 설치 없이 읽기/import 및 실행 환경을 검증하고, 안 되면 임의로 site-packages를 섞거나 패키지를 강등하지 않는다. 이번에는 WSL 실행 자체0이다.

## 9. 다음 구현의 최소 변경 대상 — 이번에는 변경0

|실제 파일/함수|승인 후 예상 변경|
|---|---|
|`ros2_contract.py: encode/decode/_convert`|기존 v1 그대로 유지. 별도 scenario schema의 엄격한 request/reply codec 추가(새 이름 제안: encode_scenario_request/decode_scenario_request/encode_scenario_reply/decode_scenario_reply). 기존 sensor/dataclass 재사용, typed origins 및 identity·sequence 지원.|
|`adapters/ros2_thin.py`|새 `ScenarioMessageBridge` 제안. 기존 ThinCore를 변경·병용하지 않고 고정된 ScenarioCoreBridge 하나를 보유. 수신·중복 검사 후 한번만 observe. .2초 오류 latch/상태초기화 유지. 일반 DDS시험 경로 보존.|
|`adapters/ros2_node.py: create_node/main`|기존 기본 node 보존. 명시적 scenario factory/모드 제안(`create_scenario_node`). request/reply 원자 메시지, bounded QoS·단일 executor, 타이머가 Controller.step을 호출하지 않게 함.|
|새 **미존재** `adapters/scenario_ros2_transport.py`|`ScenarioRos2Peer` 제안: SR 측 publish→현재frame response 확인→proposal 반환, 유한 대기·로컬 timeout·close. CARLA/tick/Controller 보유 금지.|
|`adapters/scenario_session.py: ScenarioSession.__init__, ProposalLoop.__init__/step/record/close`|명시적 direct/ROS2 backend 선택. ROS2모드에서 local bridge.observe를 호출하지 않음. 현재 `.bridge.state/.follow.world/.follow.abort_reason` 의존을 명시적 결과로 연결하고 가짜 follow 객체를 만들지 않음. readiness는 로컬 원본과 결과를 함께 검증. 오류는 기존 `_begin_stop/_finish_stop`. direct 기본 경로 유지.|
|`adapters/scenario_runtime.py: runner_type/execute/finalize_result`|새 모드와 소유 worker 생명주기/설정 hash/시작 마감/종료증거만 연결. 기존 World·tick·Weather·friction cleanup 불변. 승인 등록은 미래 실제시험 지시에서 별도 처리.|
|`scripts/invoke_m4_scenario_session.ps1`|차후 ROS2모드에만 승인된 ROS 환경·소유 프로세스 정보를 전달. 기존 Restore/finally/예산은 유지. 이번에 dispatch/새 승인파일 추가 없음.|
|`scripts/check_m4_dds.py` 및 관련 테스트|기존 합성5사례 보존. 별도 명시적인 scenario 메시지 검사 진입을 추가하되 CARLA 적용은 없도록 함.|

`ScenarioCoreBridge.observe`, `SensorFollowControl.step`, `Behavior.decide`, `Controller.step`, `ScenarioActuation.step/confirm_previous/emergency_stop`의 정책·계산은 변경 대상으로 삼지 않는다. source/model/confidence/안전수치/시나리오/XOSC/SR 원본도 그대로다. SR 로컬에는 원본 estimate/selection을 보관해 최종 감독에 넘기고, worker가 전송한 true/ready 플래그만 믿지 않는다. Runtime에서 새 외부프로세스가 실패해도 기존 cleanup finally를 빠져나가지 않게 해야 한다.

정리 순서 제안: 정상 입력 차단·로컬 최종제동과 기존 다음tick 확인 → 통신 peer 중지/대기 해제·소유 core worker 종료 확인 → 기존 센서/인지worker 정리 → SR manager/provider·등록friction 단일정리 → 초기 World 복원 → 서버·Windows·WSL 원복. 단계별 START/RETURN/FAIL·PID·시각을 남기고 어느 실패에서도 다른 소유자의 객체를 삭제하지 않는다. 강제 종료와 정상 종료도 구분한다.

## 10. 이번 검사와 다음 검사

실행: Windows 기존 `D:/CARLA/client-check/Scripts/python.exe -X utf8 -B results/analysis/2026-10-12-m4-system-integration/resume-29/review_checks.py`.

**30 PASS / FAIL0 / ERROR0 / SKIP0 / exit0** = 기존 관련27 + 이번 특성확인3. `offline-checks.json/txt`에 정확한 목록 저장. 실제 CARLA/rclpy/SR/ML import를 차단했고 Node 검사는 명시적 메모리 대역이다. 최초 테스트 실패 없음. 운영 구현 추가 없음.

|영역|기존 확인 / 이번 재검사|신규 오프라인 필요|실제 필요|
|---|---|---|---|
|성공 기준점|재개28 manifest127 일치·판정 원본 유지; 기존 core명령 대역 동일|저장163입력의 direct/새codec/단일원격backend target·command·PI 상태 비교|새 통합시험은 별도판정|
|계약|기존v1 lossless/source/invalid/session 검사, 신규 origins 불가 확인|EgoEstimate/LeadSelection 정확 왕복·원자reply·구성 mismatch·source·GT차단|독립 프로세스 wire 기록 대조|
|단일 Controller/tick/apply|기존bridge연속frame/readback/오류정리 검사|동일frame 두 callback·중복response에서 step/apply 횟수0 또는1, ROS tick0, direct fallback0|실제 SR 다음frame·단일writer 확인|
|지연·누락·중복·역행|기존27에 순서/오류 latch·watchdog·로컬안전 검사가 포함; 저장간격 주입 시 .2초 중단 확인|SR peer에서 timeout/late/clock regression/world mismatch→같은frame 제동; callback 교착/무제한대기 금지|DDS 응답/전체주기 계측·publisher와worker 종료|
|복구|기존DDS 및 대역 no-auto-resume|실제 새 peer 연결·late reply로 기존세션 부활 불가, 새세션 PI초기화|새 무차량DDS 사례 후 승인차량시험|
|Weather/readback/18초|기존Weather 및 next-frame mismatch/18초 대역 재확인. 실제163/163·Weather PASS, 실제18초만료 미실시|새 통신경로 지연 중 Weather변경/STOP/latch/종료 간 충돌|새 actual readback·종료근거|
|정리|기존 정상·예외 대역정리, 재개28전체원복PASS|DDS 발견실패/worker중단/close예외의 부분생성 정리, actor손실 시 stop불확인|소유PID0·Actor0·동일World복원·서버/OS원복|

새 검사들이 통과하기 전 실제 차량 경로를 열지 않는다. 메시지 누락을 제외하거나 watchdog을 늘려 PASS로 만들지 않는다.

## 11. 남은 차단 조건·UNKNOWN·다음 작업 하나

- **확정된 MISSING:** scenario 요청/응답 codec, 단일 코어 backend 선택, SR 측 reply watchdog·세션/World/차량/sequence 결합, 소유 ROS2 프로세스 cleanup.
- **확정된 시간 제약:** 현재 저장 입력처리 간격9개가 .2초를 넘는다. 동일 시간표를 가정한 기존 감시기는 중단한다. 새 통합의 실제 지연/전송주기는 UNKNOWN이며 성공 보장 없음.
- **환경 NOT_VERIFIED:** ROS2와 기존 SR venv의 동일 프로세스 client 결합, ROS 환경/namespace/QoS/소유단일publisher 경계. 일반적 session 문자열 검사는 보안 인증이 아님.
- **기존 미완료 유지:** 재개19 NOT_PASSED·64/64 readback PASS, car→suitcase 소실 CONFIRMED/원인UNKNOWN, 재개21 주행날씨UNKNOWN, 재개28단일PASS/미선택suitcase 후보잔존, 재개12timeout·과거Unreal 근본원인OPEN. M4전체 미완료, 환경B CLEAR/EXECUTE NOT_READY, 속도제어PAUSED/C1~C3 FAIL/C4 actual미검증 그대로.
- **다음 한 작업:** 별도 승인 후 **B안의 CARLA 비의존 요청/응답 경계와 단일 ScenarioCoreBridge backend를 오프라인 구현**하고, 저장 입력 명령 보존·로컬 통신실패제동·0.2초 지연차단·중복step방지·정리만 검증한다. 실제 DDS/WSL/CARLA는 이 후 별도 실행 승인·준비를 거친다. 통신예산을 충족하지 못하면 실제 FOLLOW는 계속 차단한다.

이번에는 새 actual Run ID/승인영수증을 만들지 않았다. CARLA/Client/RPC/WSL/ROS2/DDS/SR/신규추론/UAC/시스템변경/commit/push/Notion 모두0. V1·기존V2·과거원본·미커밋 작업 보존 확인은 `preservation-check.json`. 결과는 HANDOFF V2/M4 보고서/STATUS/NEXT 상단 및 개발일지/결정기록에 누적한다.
