# M4 재개29 설계 재검토 — 2026-10-26

**소유권 충돌 없이 통합할 수 있는 설계는 가능하다. 그러나 현재 두 경로를 그대로 결합할 수는 없다.** 기존 ScenarioRunner(SR)의 tick·센서·최종 명령 적용을 유지하고, 센서 근거를 보존하는 요청/응답 계약, 단일 기존 ScenarioCoreBridge backend, SR 측 응답 감시·실패제동, ROS 프로세스 정리가 최소 추가 대상이다. 이번은 설계 확정이며 통합 구현·실제 실행은 NOT_RUN이다.

프로젝트 루트: `C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex`. 아래 코드 경로는 이 루트 기준이다. 기존 2026-10-14 재개29 검토와 30 PASS 원본은 상위 `resume-29/`에 보존한다. 이 문서는 조교 피드백, 시간 감시 위험, Git 체크포인트 목록을 보완한 새 기록이다.

## 1. 검증 기준점과 이번 범위

- 재개28 `m4sr-20261014-town02-clearnoon-follow-28`: 센서 기반 정상 FOLLOW **actual PASS**, 정상 명령 163/163(CRUISE40+FOLLOW123) readback, ClearNoon14필드, 정상정지, Actor/동일 World/서버/Windows/WSL 복원 PASS. 정상 접근6.841645968m, 정상 최종gap3.155048609m, 8.150000121s에서 정지 완료. 18초 만료 actual은 NOT_EXERCISED.
- ROS2는 재개28 제어 경로에 없었다. 기존 DDS(프로세스 간 메시지 전송) 검증은 합성 입력 5사례 PASS, 정상24/24, 출력32개 재현이다. 두 결과를 합쳐 CARLA–ROS2 통합 PASS로 세지 않는다.
- 이번은 현재 소스·실제 저장 근거·공식 문서 조회와 순수 Python 검사만 수행. 운영 코드·설정·기존 테스트 변경0. CARLA/Client/RPC/SR actual/WSL·ROS2 기동/새 추론/UAC/시스템변경/commit/push/Notion0.
- HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`. 시작 당시 tracked modified9 + untracked5. 원격은 이번에 조회하지 않았으므로 현재 GitHub 일치는 NOT_VERIFIED.

## 2. 현재 실제 호출도

### 2.1 재개28 직접 제어 경로

```mermaid
flowchart TD
  A[scenario_runtime.execute / IntegratedRunner] --> B[공식 ScenarioManager._tick_scenario]
  B --> C[UpdateAllActorControls / ActorControl.run_step]
  C --> D[ScenarioController.run_step / ProposalLoop.step]
  D --> E[WeatherGate / ActorPreparation / ReadinessGate]
  E --> F[BorrowedSensorLease.read]
  F --> G[ControlTap / SensorEgoProvider: GNSS·IMU origins 4개]
  F --> H[FrontPipeline.update: RGB worker / Radar 연결 / select_lead]
  G --> I[ScenarioCoreBridge.observe]
  H --> I
  I --> J[SensorFollowControl.step: Route / WorldState / decide / endpoint_target]
  J --> K[Baseline Controller.step]
  K --> L[ProposalLoop.record / WeatherGate]
  L --> M[ScenarioActuation.step: 센서 근거·GT 안전감독]
  M --> N[ScenarioActuation._apply / Ego.apply_control]
  N --> O[다음 기존 SR tick / confirm_previous]
  O --> D
```

`scenario_runtime.runner_type`의 IntegratedRunner가 공식 SR을 감싼다. `PacedWorld.tick`은 SR의 호출을 기록·페이싱하며 다른 tick 소유자를 만들지 않는다. `_tick_scenario`의 tree가 프로젝트 `ScenarioController.run_step`을 호출하고 `ScenarioSession.claim`은 Ego 제어권 중복을 거부한다.

`scenario_sensors.BorrowedSensorLease.read`의 측위와 `FrontPipeline.update`의 인지는 별개다. 전방 인지는 `detect_candidates → RadarCameraShadow.consume → select_lead`로 이어지고 `ScenarioDetectorProcess`가 기존 RF-DETR 워커와 통신한다. 원본 재사용 stride2, confidence 연결기준0.1, origin/frame/time/freshness 검사는 그대로다. 원격으로 보낼 것은 그 결과인 **EgoEstimate와 LeadSelection**이며 GT 위치/속도가 아니다.

`ScenarioCoreBridge.observe → SensorFollowControl.step → decide/endpoint_target → Controller.step`이 상태를 갱신하는 기존 코어다. `ScenarioActuation.step`은 원본 센서 근거를 재검사하고 별도의 GT 안전감독으로 거부할 수 있다. 명령 적용은 `_apply`와 같은 클래스의 `emergency_stop`에 한정한다. Actor 생성 직후 준비제동은 정상 제어권 부여 전의 별도 준비 단계다.

`confirm_previous`는 다음 기존 SR frame의 `get_control` readback으로 실제 적용값을 확인한다. `_begin_stop → emergency_stop → 다음 기존 tick → _finish_stop`은 최종제동 확인 경로다. 차량 제어 RPC가 반환됐다는 것과 readback 성공은 다르다.

### 2.2 기존 DDS 검증 경로 — 차량에 연결되지 않음

```mermaid
flowchart LR
  A[check_m4_dds.py 독립 송신 프로세스] --> B[world_state + simulation_clock / String JSON]
  B --> C[ros2_node.ThinNode.receive]
  C --> D[MessageBridge.receive / decode / frame 결합]
  D --> E[ThinCore.step / decide / 기본 Controller.step]
  E --> F[wire_result / ThinNode.emit]
  F --> G[motion_target + control_command + status]
  G --> H[독립 수신·평가 / 차량 적용 없음]
  T[create_timer .05 / monotonic poll] --> D
```

`create_node`는 rclpy를 함수 안에서 import한다. QoS는 RELIABLE/KEEP_LAST1/VOLATILE이다. 정상 world/clock 한 쌍만 코어를 호출하고, 오류·소실 후 정지상태를 고정한다. 일반 thin에는 CARLA Client·tick·apply_control이 없다.

**그대로 붙일 수 없는 이유:** ThinCore 기본값은 요청20km/h, wheelbase2.85m, max_steer .70rad다. 실제 SR 코어는 요청10km/h, MKZ2.86046875m/1.2217303432379762rad, 기존 route·종점·LeadSelection 검사를 사용한다. 두 Controller를 동시에 step하거나 일반 thin 결과로 직접 경로를 대체하면 재개28 보존 조건을 만족하지 못한다. 현재 actual에서 두 Controller가 충돌했다는 뜻은 아니다.

## 3. 공식 CARLA ROS Bridge 설정과 자체 Wrapper의 구분

2026-10-26 공식 문서 및 공개 master/Humble 소스를 읽었다. 공식 Bridge를 설치·기동하지 않았다. URL의 master는 가변 참조이며 이번 프로젝트가 채택한 버전으로 간주하지 않는다.

|설정|공식 Bridge에서의 의미|우리 rclpy Thin Wrapper에 대한 판단|
|---|---|---|
|`passive`|Bridge가 World tick을 맡지 않고 외부 tick 소유자를 필요로 함|자체 코드는 이 값을 읽지 않음. 지금도 SR이 유일한 tick 소유자이므로 설정 복사로 해결할 문제가 아님|
|`synchronous_mode`|active Bridge가 World 동기 설정 및 업데이트 루프를 구성|자체 Node 파라미터로 연결돼 있지 않음. World의 sync/.05s 계약은 SR Runtime/Session이 확인|
|`synchronous_mode_wait_for_vehicle_control_command`|active 동기 루프의 차량 명령 수신 대기|자체 코드에는 없음. SR 응답 deadline이나 다음 frame readback을 대신하지 못함|
|`use_sim_time`|ROS의 `/clock` 기반 시각 사용|**일반 rclpy Node에도 적용되는 파라미터**. 앞의 세 설정과 달리 우리 Node의 기본 clock/timer에 영향을 줄 수 있음|

설정 설명 근거: [공식 실행 문서](https://carla.readthedocs.io/projects/ros-bridge/en/latest/run_ros/). 실제 구현의 `sync_mode = synchronous_mode and not passive`, active 루프의 control wait는 최대1초 후 경고하고 계속 진행하는 경로다. 이를 안전제동이나 SR의 명령 적용 확인으로 해석하지 않는다. [공식 bridge.py](https://raw.githubusercontent.com/carla-simulator/ros-bridge/master/carla_ros_bridge/src/carla_ros_bridge/bridge.py)

**passive는 차량 명령 쓰기 금지가 아니다.** 공식 `EgoVehicle`에는 normal/manual control 및 autopilot subscriber가 있고 `control_command_updated`가 `apply_control`을 호출한다. SR과 병행하면 별도 actuator 경로를 제거·격리하는 추가 설계가 필요하다. [공식 ego_vehicle.py](https://raw.githubusercontent.com/carla-simulator/ros-bridge/master/carla_ros_bridge/src/carla_ros_bridge/ego_vehicle.py)

확인한 master의 `CARLA_VERSION`은 **0.9.13**이고 bridge 시작 코드에 Python API 버전 확인이 있다. 이것은 현재 CARLA0.9.16/Humble과의 호환성 확인 자료가 아니다. 다른 버전·포크까지 불가능하다고 단정하지 않는다. [공식 버전 파일](https://raw.githubusercontent.com/carla-simulator/ros-bridge/master/carla_ros_bridge/src/carla_ros_bridge/CARLA_VERSION)

### 설치·실행 여부의 증거 수준

- CONFIRMED: 프로젝트 소스와 실행 연결에는 공식 `carla_ros_bridge` import/launch가 없다. `results/dependencies`에는 기존 SR checkout이 있으며 공식 Bridge checkout은 발견되지 않았다. 재개28 invocation은 자체 SR 경로다.
- 저장 근거: `results/analysis/2026-10-12-m4-dds-actual/packages-after.tsv`에 ros-humble-rclpy3.3.22/ros-base가 있고 carla 이름 패키지는 검색되지 않는다. 이것만으로 WSL 사용자 소스 설치의 부재를 확정할 수 없다.
- 현재 WSL 설치·실행 상태: **NOT_VERIFIED**. 이번에 WSL 조회·기동·ROS graph 탐색을 하지 않았다. Windows 제한 프로세스 CIM 조회는 접근 불가였으므로 빈 후속 출력으로 “실행0개”라고 판정하지 않았다. 승격·UAC 재시도 없음. 현재 부재를 단정할 근거가 부족해도, 기존 운영 경로에 사용되지 않았다는 결론은 별개로 성립한다.

### 새로 확인한 clock 위험 — 미수정

현재 `ros2_node.create_node/ThinNode.__init__`의 watchdog은 `create_timer(.05, ... time.monotonic())`이며 `clock=` 지정이 없다. Humble의 `Node.create_timer`는 미지정 시 Node clock을 사용한다. `TimeSource`는 `use_sim_time`을 기본 false로 선언하고 true면 `/clock`을 구독한다. 따라서 **use_sim_time=true에서 /clock이 없거나 멈추면 watchdog callback 자체가 실행되지 않을 가능성**이 있다. callback 안에서 monotonic을 읽는 것만으로는 예방하지 못한다. 이는 소스에 근거한 조건부 위험이며 이번에 실제 rclpy로 재현하지 않았다. [Humble Node](https://raw.githubusercontent.com/ros2/rclpy/humble/rclpy/rclpy/node.py), [Humble TimeSource](https://raw.githubusercontent.com/ros2/rclpy/humble/rclpy/rclpy/time_source.py)

우리 JSON `simulation_clock` 토픽은 `rosgraph_msgs/Clock`의 `/clock`과 다르다. 선택 설계에서는 기존 명시적 SimulationClock을 코어에 전달하고 `/clock` 도입을 필수로 만들지 않는다. 통신 감시는 **STEADY_TIME 기반 timer 또는 독립 monotonic 감시**로 분리하는 것을 구현 선행조건으로 한다. .05초 검사주기·.2초 timeout은 늘리지 않는다. 현재 최소 Node의 use_sim_time을 무심코 true로 바꾸지 않는다. 향후 /clock이 필요하면 SR snapshot의 단일 발행과 clock 정지/역행 시 통신 감시 지속을 먼저 검증한다.

## 4. 소유권과 위험 분석

|대상|유지할 단일 소유자|충돌·누락 위험|최소 방지책|
|---|---|---|---|
|World/차량/시나리오|공식 SR, 상위 Runtime이 초기 상태 복원|ROS Bridge map 변경·Actor 중복 생성|새 통신 worker에 CARLA API/핸들 없음. 동일 World ID 확인|
|tick|SR → PacedWorld|ROS timer 또는 Bridge가 추가 tick|DDS callback은 자료만 전달; 추가 tick/sleep 따라잡기 없음|
|센서·인지worker|BorrowedSensorLease/Runtime|Bridge 재등록 또는 중복 추론|기존 sensor producer만 사용, 기존 origin/stride 정책 유지|
|Controller/PI 상태|명시적 backend 하나|direct와 remote 모두 step, 기본 thin 설정 혼입|direct 기본 유지. ROS2 선택 시 remote ScenarioCoreBridge 하나만 start/observe; direct fallback 금지|
|정상 apply_control|ScenarioActuation|ROS callback/공식 Bridge가 별도 적용|reply는 proposal. 로컬 원본·Weather·GT veto 후 기존 경계만 적용|
|실패제동|같은 로컬 Actuation|remote STOP 유실·오류 후 늦은 정상 응답|SR 자체 timeout latch → 기존 _begin_stop; 다음 SR frame 제동 readback|
|메시지 유효성|양쪽 codec + SR 현재 요청|World/차량/session 오연결, 중복·역행|요청1개, 식별값·sequence·frame·time·구성hash 일치, 한 번만 step/apply|
|시간 감시|수신측 monotonic/steady clock|sim clock 정지에 watchdog 정지|timer clock 명시, simulation freshness와 생존 감시 분리|
|정리|각 생성 소유자 + 상위 finally|worker 종료 실패로 Actor/World 정리 건너뜀|peer 중지/소유worker 종료 후 기존 정리, 각 실패 독립 기록|
|실행 환경|기존 WSL SR venv/ROS 환경의 명시적 연결|rclpy 미가용·DDS discovery 실패|실제 import/왕복은 별도 승인 단계. 설치·환경 혼합 추정 금지|

Actor 식별자는 세션 결합용 메타데이터다. GT 상태·위치·속도를 코어의 관측 입력으로 보내지 않는다. session 문자열만으로 보안 인증이 완성되는 것도 아니다.

## 5. 권장 최소 아키텍처 하나

**자체 rclpy Thin Wrapper를 확장하여, 기존 ScenarioCoreBridge 한 개를 원격 코어로 사용한다. 공식 ROS Bridge는 이번 통합에 추가하지 않는다.** 공식 Bridge는 풍부한 CARLA 토픽/서비스가 필요한 경우 재검토할 수 있으나, 현재 목적에는 중복 CARLA 접속·명령·Actor·clock 및 버전 검증 부담이 더 크다. 자체 방식은 기존 검증된 SR 소유권과 센서 경계를 그대로 재사용한다. ROS2 관측만 발행하고 차량은 direct로 계속 제어하는 방식은 이번 목표를 충족하지 않는다.

```text
SR 프로세스: 기존 센서/인지 → Readiness/Weather → 현재 요청1개 보관
    └ DDS request(EgoEstimate + LeadSelection + SimulationClock + binding)
         ROS2 코어 프로세스: 기존 ScenarioCoreBridge 한 개 → Baseline Controller
    ┌ DDS reply(binding + WorldState/MotionTarget/ControlCommand + 상태/이유)
SR 프로세스: 만료/원본근거/Weather/GT veto → 기존 ScenarioActuation
    → 다음 기존 SR frame readback → 정상 종료 또는 고정된 실패제동
```

SR peer와 코어 worker는 기존 WSL 내부 DDS를 우선한다. Windows CARLA RPC는 기존 SR 경로만 사용한다. **SR venv에서 rclpy import 가능 여부는 아직 미검증**이다. 환경을 검증하기 전 추가 설치나 별도의 범용 중계 프레임워크를 전제로 하지 않는다.

### 최소 wire 계약 — 모두 향후 구현

|항목|계약|
|---|---|
|기존 v1|`schema/coordinates/session/synthetic/kind/payload` 및 기존 5자료형 codec 보존. 현재 `_convert`는 typed origins/LeadSelection을 표현하지 못함|
|새 scenario schema|별도 version, Run/session, World ID, Ego binding, request sequence, SR frame/simulation timestamp, coordinate profile, route/config/source manifest hash. 새 이름은 제안이며 아직 코드에 없음|
|입력|기존 EgoEstimate의 EgoState/READY/이유/origins4, 기존 LeadSelection의 관측·camera/radar origin·선택 근거, SimulationClock을 손실 없이 직렬화. 선택에 불필요한 GT는 제외. NaN/누락/추가필드/잘못된source는 거부|
|응답|한 메시지 안에 요청 식별·world/target/command·core 상태·이유 결합. 목표속도/경로표현은 기존 MotionTarget 재사용, 전역 route는 고정hash로 결합. 원격에서 applied=true 주장 금지|
|시간|센서 유효성은 SR simulation time, 송수신 timeout은 각 수신측 local monotonic. 서로 다른 프로세스/OS monotonic 숫자를 직접 빼서 지연으로 단정하지 않음|
|순서|미결 요청 최대1개. session/frame/time/sequence 역행·중복·gap·잘못된 reply는 정상 step/apply 전에 거부. 재timestamp, 이전정상명령 유지·재발행, 자동direct전환 없음|
|오류·복구|입력 또는 reply 소실/worker 종료/해석오류 → 양쪽 fault latch, SR 로컬 안전제동. 메시지가 돌아와도 자동 재개 없음. 새 승인 세션과 새 Controller 상태가 필요|

### 시간 예산과 실제 통합 차단 조건

현재 DDS MessageBridge는 마지막 정상 world/clock 결합 뒤 **.2초 초과**에 중단한다. 새 SR reply도 전송 직전 monotonic부터 최대.2초의 유한 대기 설계를 사용한다. 동일한 수치라도 입력 stream 생존과 개별 reply 왕복은 서로 다른 감시다. Keep-last QoS는 전달시간·빠짐없는 처리·중복 적용 방지의 증명이 아니다.

재개28 저장 처리 간격162개 중 최대 **.234596751초**, .2초 초과9개였다. 이것은 기존 SR 처리주기이고 DDS 지연이 아니다. 기존 감시기에 같은 간격을 주입하면 정지함은 이전 검토에서 확인됐다. 따라서 **현재 지연으로 실제 통합이 준비됐다고 판정할 수 없다**. heartbeat로 정상 입력시각을 갱신하거나 .2초를 2초로 늘려 우회하지 않는다. 최초 입력 전 준비제동/유한 시작 마감과 정상 진입 이후 감시를 분리한다. 신규 worker 준비 마감 수치는 다음 환경검증에서 명시적으로 확정해야 한다.

센서 freshness(.1/.25초 등)는 simulation 기준이고 추론 응답 제한2초는 wall-time이다. 감시 스레드가 .2초에 fault를 고정해도 SR 스레드가 동기 추론을 기다리면 실제 제동은 그 대기 반환 뒤가 될 수 있다. SR이 이 동안 추가 tick하지 않는 전제를 유지하고, 감지/제동요청/다음frame확인을 따로 기록한다. **.2초 감지 = .2초 내 차량 제동 완료가 아니다.** SR 자체 중단·서버 상실의 즉시 제동도 보장하지 않는다.

정리 순서: 정상입력 차단·로컬 최종제동/기존 다음tick 확인 → peer 대기 해제 및 소유 ROS worker 종료 → 기존 프로젝트 센서·인지worker 정리 → SR manager/provider·등록friction 단일 정리 → 초기 World settings/weather/view 복원 및 신규Actor0 readback → 서버/Windows/WSL 원복. 각 단계 실패를 다음 cleanup 생략 사유로 사용하지 않는다.

## 6. 승인 후 수정할 정확한 경계

|파일·현재 함수|최소 변경 계획|
|---|---|
|`src/autonomy/ros2_contract.py: encode/decode/_convert`|**가장 먼저 수정할 파일.** 기존 v1 유지, 별도 scenario request/reply 자료형과 엄격한 codec을 추가. origins/selection/identity/target 손실없는 표현부터 고정|
|`src/autonomy/adapters/ros2_thin.py: MessageBridge`|기존 일반 경로 보존, 새 ScenarioMessageBridge 제안. 기존 ScenarioCoreBridge 한 개만 보유, sequence·fault·.2초 감시 및 명시적 결과|
|`src/autonomy/adapters/ros2_node.py: create_node/main`|새 scenario Node factory 제안, 원자적 request/reply, 단일 코어 callback. **watchdog timer의 steady clock 명시**. 기존 기본 Node와 구분|
|새 파일 제안 `src/autonomy/adapters/scenario_ros2_transport.py`|현재 없음. SR 측 ScenarioRos2Peer 요청/응답·유한대기·late/중복폐기·fault/close. CARLA/Controller/tick 보유 금지|
|`src/autonomy/adapters/scenario_session.py: ScenarioSession.__init__, ProposalLoop.__init__/step/record/close`|direct/ROS2 backend 명시 선택. ROS2에서는 local observe 호출 금지. `.bridge.follow.world/.abort_reason` 의존을 명시적 결과로 교체. 원본 estimate/selection을 로컬 감독용으로 유지|
|`src/autonomy/adapters/scenario_runtime.py: runner_type/execute/finalize_result`|소유 ROS worker 시작/종료·환경/설정hash·실패증거만 연결. 기존 Actor/World/tick/Weather/friction 책임 보존|
|`scripts/invoke_m4_scenario_session.ps1`|차후 새 actual 승인에만 ROS 환경·모드·소유PID/종료수집 연결. 기존 예산/finally/Restore 유지|
|`scripts/check_m4_dds.py` 및 관련 경계 테스트|기존5사례 유지, 새 scenario codec/backend와 통신 오류 사례 추가. 실제 CARLA 명령 적용 없음|

`ScenarioCoreBridge.observe`, `SensorFollowControl.step`, `Behavior.decide`, `Controller.step`, `ScenarioActuation.step/confirm_previous/emergency_stop`, 기존 센서/모델/평가기준은 재작성하지 않는다. 공식 SR/XOSC도 변경하지 않는다.

## 7. 최소 검증 및 향후 단일 actual 계획

1. **다음 승인 작업은 순수 오프라인 구현**: 새 codec 정확 왕복, 동일 source/frame/time/origins, GT/MOCK actual 차단, 잘못된session/World/Ego/config·중복·역행·stale/future 거부. 저장163개 입력을 direct/직렬화된 단일backend에 넣어 target/command/PI 상태 비교. 한frame core-step1/normal-apply1, ROS tick0, direct fallback0.
2. **오프라인 장애**: reply .2초 초과/누락/늦은 도착·중복 → 로컬 제동과 latch; 시계 정지/역행/누락에서도 monotonic 감시 지속; weather변경/센서소실/readback불일치/18초종료/예외에서 기존 단일 정리 유지. 불가한 RPC readback을 PASS로 만들지 않음.
3. **별도 승인 무차량 실제 DDS**: 기존 WSL/SR venv+rclpy 가용성 확인, 두 독립 프로세스 정상20개 이상+오류/프로세스종료·복구 차단. 실제 steady timer와 use_sim_time=true/clock freeze 조합 확인. 저장 처리주기 재생과 송수신 계측으로 .2초 전체 입력감시 및 reply 예산 검증. 실패하면 차량 단계 BLOCKED, 임계값 완화 없음.
4. **별도 새 승인 뒤 단일 Town02 actual**: 서버/주행 최대1회·자동재시도0, 기존 동일World/load·reload0/단일SR tick .05/ClearNoon14/warmup0, 초기gap10±.5m/요청10km/h/목표3m/접근≥1m/GT최종2.5–4.5m/GTgap<2m 중단/센서·GT≤.2m/s 연속1초/lead준비2초/FOLLOW_ACTIVE18초 유지. 정상명령 모두 다음frame readback, 최종제동 확인, Actor0·초기World·서버/Windows/WSL 복원 필수. request→remote core→reply→apply→readback을 동일 식별자로 남겨 ROS2 우회 없음을 검증. 예산·관찰·시스템변경은 그때 새 승인으로 확정.

통합 유효성, 정상 FOLLOW 성능, 통신 실패의 안전 처리, 정리/원복을 별도 판정한다. 안전중단·18초만료는 정상 FOLLOW 성공이 아니다. 기존163/163 PASS는 보존하고 새 actual의 성공으로 소급 사용하지 않는다.

## 8. 이번 검사·체크포인트·보존

새 `review_checks.py`: 기존 계약4개 + 현재 clock/소유경계 특성3개 = **7 PASS, FAIL0/ERROR0/SKIP0, exit0**. timer의 clock 미지정 확인은 위험을 발견한 검사이며 문제 해결 PASS가 아니다. 실제 ROS timer 실행 없이 명시적인 monotonic 주입으로 기존 MessageBridge 정지와 복구 차단만 확인했다. 기존 재개29 30 PASS는 이번에 재실행하지 않았다.

실행 명령: `D:/CARLA/client-check/Scripts/python.exe -X utf8 -B results/analysis/2026-10-12-m4-system-integration/resume-29/review-2026-10-26/review_checks.py`. CARLA/rclpy/SR/ML 실제 import 금지장치를 적용했다. 검사 로그는 `offline-checks.json/txt`.

체크포인트 목록은 **CHECKPOINT_TARGETS.md**, 전체 이름·크기는 `checkpoint-inventory.json`. 시작 시 미반영14파일과 분석/raw **802파일, 328,929,167bytes(약313.69MiB)**를 구분했다. 802개 모두 `.gitignore`의 `results/*`에 의해 제외돼 현재 tracked0이다. 이번 목록의 초기 ignore 집계에서 Windows text-mode 줄바꿈 때문에0으로 과소집계한 오류를 NUL 입력으로 바로잡았으며 Git 규칙을 바꾸지 않았다. 전체 이미지 재해시/대용량 복사는 수행하지 않았다.

최종 보존 대조는 `preservation-check.json`. V1/기존 V2·M4 기록/기존 resume29 기록·운영소스/미커밋·기존 판정 보존, 새 문서만 추가/누적한다. Git commit/push 없음. 재개19 NOT_PASSED, 분류소실 CONFIRMED/근본원인UNKNOWN, 재개21날씨UNKNOWN, 재개12timeout/Unreal근본원인OPEN, 속도제어PAUSED/C1~C3FAIL/C4 actual미검증, 환경B CLEAR/EXECUTE NOT_READY 및 M4전체 미완료를 유지한다.

**최종 상태: DESIGN_REVIEW_COMPLETE / INTEGRATION_ACTUAL_NOT_READY. 다음 첫 수정 파일은 ros2_contract.py이며, 구현과 새 실행은 별도 승인 이후다.**
