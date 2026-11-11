# 현재 운영 아키텍처와 책임 경계

2026-11-11, 통합366소스 판본을 기준으로 작성했다. F01 live-10 실측은 이전359소스 판본이다. 현재 코드의 합성 검증을 과거 실측에 소급하지 않는다. 모든 코드·근거 경로는 저장소 루트 기준이다.

## 실제 프로세스와 통신

|경계|책임|운영 코드|
|---|---|---|
|Windows CARLA0.9.16 서버|Town02 물리·렌더링·Actor·센서 환경|CARLA Python API와 프로젝트 launcher|
|WSL ScenarioRunner/project peer|유일한 World tick·Ego 적용 소유, 센서 callback 수집·관측 생산·reply 적용|`src/autonomy/adapters/scenario_runtime.py`, `scenario_sensors.py`, `scenario_session.py`|
|독립 detector subprocess|사전학습 RF-DETR 추론. ROS2 노드가 아님|`scenario_detector_process.py`, `scripts/scenario_detector_worker.py`|
|독립 ROS2 core 프로세스|strict decode·입력 결속·상태 판단·단일 Controller·reply|`scenario_live3_process.py:run_core`, `scenario_bridge.py:ScenarioCoreBridge.observe`|
|감독·평가·종료|frame/소유권/Abort·GT 독립 평가·원복 확인|`scenario_phase.py:PhaseContract`, `scenario_actuation.py:ScenarioActuation`, `scenario_termination.py`|

peer/core 각각 `ScenarioRosIO`가 ROS2 node와 SingleThreadedExecutor를 소유한다. 인지·판단·제어라는 모든 내부 함수가 별도 노드인 구조가 아니다. `scenario_ros2_node.py:create_scenario_io`와 `_assemble_phase_services`가 이 경계를 조립한다.

`scenario_dds.py:scenario_namespace`는 전체 ScenarioBinding의 canonical JSON SHA-256으로 namespace를 만든다. Run/session/world/Ego/config 결속이 바뀌면 다른 세션이다. `request`/`reply` 및 `scenario_phase_dds.py:PhaseChannels`의 `phase_request`/`phase_ack`는 `std_msgs/msg/String` 안에 strict JSON을 담는다. raw 이미지 전체를 core로 전송하는 구조는 아니다. QoS는 RELIABLE/VOLATILE/KEEP_LAST depth1, application queue도 제한된다.

## 한 제어 주기의 책임

1. 공식 센서 생성·callback에서 sensor/frame/time/parent 결속을 확인한다.
2. RGB/Radar/Depth 및 GNSS/IMU 관측 생산기가 typed observation을 만든다.
3. `ScenarioDdsPeer.observe`가 선택된 schema로 request를 만든다. 통합 선택은 `scenario_integrated.py:SCHEMA`, `autonomy.scenario.integrated_demo.v1`이다.
4. `ScenarioDdsCore.process_once`가 strict codec·session/frame·계획 결속을 확인하고 `ScenarioCoreBridge.observe`를 호출한다.
5. 경로/회전·신호·선행차·보행자·목적지 제약을 결합한 뒤 `controller.py:Controller.step`을 요청당 한 번 실행한다.
6. SR 측 reply 단일 소비와 명령 유효성 확인 후 `ScenarioActuation.step`이 Ego에 적용한다. 별도 기능마다 throttle/brake를 쓰지 않는다.
7. 기존 단일 SR tick 뒤 `ScenarioActuation.confirm_previous`가 다음-frame 실제 control readback을 확인한다. `PhaseContract`의 PARK/BEGIN/END와 ACK가 단계 완료를 결속한다.
8. 목적지 완료 시 `scenario_session.py:ProposalLoop._finish_stop`이 최종 제동·종료 확정으로 전환한다. full-07은 정상제동 readback 뒤 최종확정과 소유자 정리까지 확인한 합성 결과이다.

readback PASS는 명령 적용 근거이지 물리 정지·충돌 없음·프로세스 정리의 단독 증거가 아니다. 센서기반/GT 독립 평가와 외부 원복은 별도로 기록한다.

## 센서 → 처리 → 출력

|입력|처리와 출력|코드·한계|
|---|---|---|
|GNSS·IMU|georeference 좌표, compass yaw, 수평 차분속도; 동일 frame/time과 연속 pair 검사|`localization.py`; noise0 제한 실험, SLAM 개발 아님|
|RGB|CARLA BGRA 변환, 사전학습 RF-DETR person/vehicle bbox·confidence|`m3_front_adapter.py`, detector worker; confidence는 측정 정확도가 아님|
|RGB lamp ROI|지도 lamp geometry 투영→HSV→RED/YELLOW/UNKNOWN/GREEN2|`m3_signal.py`, `scenario_signal.py`; stop waypoint 기준 앞범퍼 거리|
|Radar+vehicle bbox|센서 외부변환·영상 association, 종방향 gap와 방사 상대속도|`m3_sensor_lead.py`, `m3_radar_camera.py`; 직선 lead 계약|
|Depth+person bbox|forward-axis depth 복원, 몸체 envelope·불확실성의 경로 투영|`adapters/pedestrian_clearance.py:ClearanceProducer.observe`; 미관측/가림을 CLEAR로 만들지 않음|
|전방 Depth|차체 폭·경로 안전 여유를 포함한 관측 가능 prefix와 속도 cap|`adapters/restart_depth.py`, `pedestrian_resume.py`; 실제 관측 범위와 지도 prior 분리|

현재 F01 실장: RGB1280×720/FOV90°, local(1.5,0,2.0)m; Radar range60m/H30°/V10°/1500points/s; Depth960×720/FOV135°,local(2.35,0,2.4)m,pitch−40°. 실제 구성의 기준은 `scenario_sensors.py`, `scenario_pedestrian_resume.py`와 해당 Run manifest다. 센서 변경을 이번 기록 작업에서 수행하지 않았다.

## 기능별 핵심 연결

- P1A/P1B: `m3_follow.py`의 Route projection/lookahead → `controller.py:endpoint_target` 및 `Controller.step`. 경로 목표점은 `s+4+0.3v`(s:m,v:m/s); endpoint cap은 `sqrt(3*max(0,d−0.25))`m/s이다. 이는 설계식이며 실제 최소 제동거리 보장이 아니다.
- P1C: `scenario_signal.py:RemoteRouteSignals`와 기존 HSV 생산기. UNKNOWN은 GREEN이 아니며 서로 다른 fresh frame GREEN2가 필요하다.
- P1D: `m3_urban.py:curvature_profile`, `scenario_turns.py`. 동일 Controller의 조향과 곡률 속도 제약을 사용한다.
- P1E: `scenario_moving_lead.py:MovingLeadHold.bind`, Radar/vehicle selection. fresh lead 이동을 확인해 해제하며 GT lead 속도를 온라인 입력으로 넘기지 않는다.
- F01: `pedestrian_resume.py:PedestrianObservedResume.constrain`, `pedestrian_last_valid_4s.py:LastValid4s`, `pedestrian_one_shot.py:OneShotYield.confirm_resume_end`. 최초 위험정지·1초 유지·경로위험 해소·0.5초 안전 확인을 거친 RESUME의 apply/readback/END ACK 뒤 one-shot 완료를 기록한다. 이후 새 사람/재진입까지 보행자 전용 제동이 꺼진다는 제한을 숨기지 않는다.
- P1F 통합: `scenario_integrated.py:load_plan/check_request/check_reply`, `integrated_pedestrian_stage.py:IntegratedPedestrianStage`, `adapters/scenario_integrated_runtime.py:IntegratedActuation/create_session`. `config/routes/integrated_demo_v1.json`과 `config/scenarios/integrated_demo_v1.json` 선택에서 활성화한다.

통합에서 461은 RGB 신호 판단, 465·475는 `SignalEnvironment`의 환경 GREEN 설정/readback이다. 선행차는 road7 직선 구간에서만 활성화하고 `NpcSchedule` 및 SR Action으로 이동·감속·정지·출발을 구성한다. lead 퇴장은 명시적 DeleteEntityAction이며 자연 이탈 인식 성공이 아니다. F01은 road19 진입 이후 활성화한다.

## 시간·안전·GT 경계

simulation timestamp는 1초 정지·0.5초 확인·4초 소실·목적지 평가에 사용한다. wall-clock monotonic은 freshness와 통신/적용 기한에 사용한다. 명시적 F01 debug의 일반200ms cycle 초과만 diagnostic_only이며 일반 운용 모드는 strict다. command/reply freshness200ms, 유한 ACK/I/O, Abort200ms·guard50ms·readback·소유권 보호는 유지한다.

GT는 저장 지도/초기 배치·센서 calibration, NPC 장면 Action, 독립 성능 평가 및 안전감독에 사용한다. 온라인 Ego는 GNSS/IMU 경로이며 동적 lead/person은 센서 생산 경로이다. NPC 실제 위치·횡단 완료·시나리오 사람 수를 person CLEAR 판단에 직접 주입하지 않는다. 안전감독이 GT로 중단할 수 있으므로 완전한 GT 배제라고 표현하지 않는다.

현재366소스의 합성 결과와 기존 실제 Run의 source manifest를 반드시 함께 읽는다. 실제 DDS 지연·물리 조향·외부 cleanup은 합성 계약 PASS로 대체하지 않는다.
