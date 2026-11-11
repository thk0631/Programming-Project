# 실제 구현에 근거한 기술 설명서 — 중간발표 제작 확정본

기준: 2026-11-11, 현재 366개 운영 source manifest 및 `full-07` 판본. F01 live10의 실측 당시 소스는 359개 판본이다. 현재 통합 연결을 과거 실측에 소급하지 않는다. 아래 `src/...:줄`은 프로젝트 원본 위치이며, 핵심 내용을 `code_excerpts/`에 줄 번호와 함께 포함했다. `source_excerpt_index.csv`가 원본 SHA-256을 제공한다. `excerpt_source_binding.json`에서 선정한29개소스가366개최종manifest와일치함을확인했다. 이 패키지는 코드 실행용이 아니다.

## 1. 발표에서 먼저 말할 문장

“CARLA의 RGB·Radar·Depth와 GNSS·IMU를 받아 관측값과 위험 제약을 만들고, ROS2를 통해 하나의 Controller로 전달합니다. ScenarioRunner만 최종 명령을 적용하고 다음 프레임에서 적용값을 확인합니다. 개별 기능 실측과 여섯 기능 합성 통합은 완료했지만, 여섯 기능의 실제 연속 주행은 아직 검증하지 않았습니다.”

이 시스템은 학부 프로젝트의 제한된 Town02 시뮬레이션이다. 범용 자율주행, 모든 보행자 보호, 실차 적용, 정량적으로 입증되지 않은 인지 정확도, 완전한 GT 배제, 실시간 성능 보장은 주장하지 않는다.

## 2. 실제 책임과 프로세스 경계

|실행 위치/단위|책임|다른 단위와의 연결|핵심 코드|
|---|---|---|---|
|Windows CARLA 서버|Town02 물리·렌더링·Actor·센서 생성 환경|CARLA Python API RPC와 센서 callback|실행 환경 증거 및 CARLA0.9.16|
|WSL ScenarioRunner 프로세스 + project adapter/peer|World/tick/차량 소유, 센서 수집, 관측 생산, request 송신, reply 검사, Ego 적용과 다음-frame readback|CARLA API; detector pipe; `scenario_peer` ROS2 node|`adapters/scenario_runtime.py`, `scenario_session.py`, `scenario_sensors.py`, `scenario_endpoint_runtime.py`|
|WSL 독립 detector subprocess|사전학습 RF-DETR 추론만 수행|부모와 stdin/stdout의 길이·ID가 제한된 binary/JSON 전달. ROS2 node 아님|`adapters/scenario_detector_process.py:87`, `scripts/scenario_detector_worker.py`|
|WSL 독립 core 프로세스|strict decode→계획/센서 계약 확인→판단 제약→단일 Controller→reply|`scenario_core` ROS2 node, 동일 session namespace|`adapters/scenario_live3_process.py:CoreProcessFactory/run_core`, `scenario_ros2_node.py`|
|평가·안전감독|GT와 센서값 비교, gap/차체/충돌·차선·속도 기록, Abort/종료 확인|제어 성공으로 위조하지 않고 별도 결과·veto|`scenario_endpoint_runtime.py`, `scenario_phase.py`, `scenario_integrated_runtime.py`|

인지·판단·Controller 함수 각각이 독립 ROS2 node인 구조가 아니다. peer와 core 각 하나의 `ScenarioRosIO`가 node와 SingleThreadedExecutor를 소유한다. callback은 수신·검사·큐 적재이고 core 계산이나 blocking reply 대기는 별도 소유 흐름에서 수행한다. detector subprocess와 Supervisor/guard thread도 node 개수에 더하지 않는다.

### 실제 메시지 계약

- node 이름: `scenario_peer`, `scenario_core`.
- namespace: `/m4_scenario/s_` + 전체 ScenarioBinding의 canonical JSON SHA-256. Run/session/world/Ego/config 결속이 달라지면 namespace도 달라진다.
- peer→core: `request`; core→peer: `reply`. 메시지 타입은 **`std_msgs/msg/String` 안의 strict JSON**이다. 센서 raw image 전체를 이 request에 넣어 보내는 구조가 아니다.
- phase: `phase_request`, `phase_ack`, 같은 타입·같은 executor. PARK/BEGIN/END와 각각의 ACK가 상태 전이를 결속한다.
- QoS: **RELIABLE / VOLATILE / KEEP_LAST depth=1**. 송수신 application queue도 capacity1. 중복·역순·불일치·overflow를 정상 처리로 넘기지 않는다.
- 일반 request schema는 기능에 따라 다르며 통합판은 `autonomy.scenario.integrated_demo.v1`. Ego estimate·clock·경로 결속·신호·선행차 selection·보행자 packet·clearance를 결합한다.
- `.05 simulation초` 간격(20Hz)의 동일 SR tick 계약이다. 실제 wall-clock 20Hz 성능 보장과 다르다. `use_sim_time=True` 설정만으로 모든 deadline을 simulation time으로 재는 것도 아니다.
- readback은 SR 측 다음 프레임에서 실제 control이 요청 throttle/brake/steer와 일치하는지 검사한다. **readback PASS는 명령 적용 증거이고 물리적 정지·충돌 없음·cleanup 성공을 단독 보증하지 않는다.**

근거: `adapters/scenario_dds.py:20–22,199–246`, `scenario_phase_dds.py:59–79,115–155,186–223`, `scenario_ros2_node.py:11–31,106–135`.

## 3. 센서와 전처리

|센서|현재 실제 설정/단위|생산 처리|한계|
|---|---|---|---|
|RGB|1280×720, 수평FOV90°, Ego local `(1.5,0,2.0)m`, 회전0, sensor_tick0|CARLA BGRA→RGB detector 입력; bbox/confidence; 신호 lamp ROI HSV|confidence는 정답 확률이나 측정 정확도가 아님|
|Radar|수평30°/수직10°, range60m,1500points/s, `(front_bbox+0.1,0,0.8)m`|극좌표→센서 Cartesian→고정 외부변환→RGB 투영, bbox association, 거리·방사 상대속도|중복 bbox·혼합 물체·부족한 점은 불확실; 거리 하나로 사람 신원 확정 불가|
|Depth|960×720, FOV135°, `(2.35,0,2.4)m`, pitch−40°, yaw/roll0|packed BGRA decode→forward-axis depth→3D/ground support→차체 폭 포함 관측 가능 prefix|미관측·가림·결손은 CLEAR 아님; map은 조회할 위치를 주며 빈 공간을 증명하지 않음|
|GNSS|Ego local원점, N0/noise0 선택, seed2042|지도 georeference로 project 좌표 변환|노이즈0 제한 조건; 현실 GNSS 성능 검증 아님|
|IMU|Ego local원점, N0/noise0 선택, seed2042|compass로 yaw, GNSS와 동일 frame/time 검사|imu compass는 CARLA 제공 센서 관측; SLAM을 개발한 것은 아님|

Ego 속도는 `sqrt((Δx)^2+(Δy)^2)/Δt`로 계산한다. 수평 위치만 사용하여 z 진동이 속도를 부풀리지 않도록 한다. 첫 GNSS/IMU pair는 INITIALIZING, 다음 연속 pair가 있어야 READY다. Actor.get_velocity를 Controller의 Ego 속도로 직접 주입하지 않는다. GNSS와 IMU의 sensor ID·동일 frame/time·age≤.1s·연속 pair를 검사한다.

좌표는 프로젝트 right-handed 좌표로 CARLA y/yaw 부호를 변환한다. 센서 local 축, camera local 투영, 세계 좌표, 경로 종·횡 좌표를 동일 숫자로 취급하지 않는다. 자기 차체 bbox와 mount는 기하 calibration에 사용한다.

일반 front pipeline은 기존 stride2 재사용 경로가 있으나 **F01 resume20 및 이를 사용하는 통합 선택에서는 `force_each_frame=True`**이다. 과거 stride2 성능을 현재 F01 매 프레임 성능으로 주장하지 않는다.

근거: `adapters/m3_front_adapter.py:23–33`, `scenario_sensors.py:176–200,249–259`, `localization.py:37–93`, `scenario_pedestrian_resume.py:SETTINGS`, `sensor_coordinates.py`.

## 4. 기능별 입력→처리→판단→출력→증거

### P1A 경로 추종과 목적지 정지

- 입력: 저장 Map/Waypoint polyline, sensor-derived Ego(x,y,yaw,v), same-frame clock.
- 처리: Route.project로 route arclength s와 segment를 구하고 Route.at(s+4+0.3v)를 전방 목표점으로 선택한다. 4의 단위는 m, 0.3의 단위는 s, v는 m/s.
- 판단: 유효 좌표·stamp·허용 경로/heading 검사. 목적지 잔여 d에 따라 `v_cap=sqrt(2×1.5×max(0,d−0.25))`를 적용한다.
- 출력: 공통 MotionTarget과 Controller의 steer/throttle/brake. 목적지 위치허용0.5m, 정지속도≤0.2m/s, 연속 simulation1초 정지 확인.
- 코드: `m3_follow.py:151–168`, `controller.py:endpoint_target, Controller.step`, `scenario_endpoint.py:PreparedEndpoint`, `adapters/scenario_endpoint_runtime.py`.
- 증거: P1A ROS2 실측 `m4sr-live3-3872de9e2f694931a9c1821e842e9f4a` (`results/m4/<Run>/result.json`, 39.751466m·종점0.248535m 앞1초), F01 live10 79.750851m/종점약0.249149m 앞 1초 정지, full07 합성236.673689m/잔여0.214772m.
- 한계: 정적 polyline 추종이며 차선변경 planner가 아니다. 합성 plant의 route progress는 실제 회전 조향 동역학 증거가 아니다.

### P1B 20km/h 목표속도

- 입력: 모든 제약을 거친 target v와 GNSS 차분 v.
- 처리/판단: 아래 baseline PI, saturation과 integral 제한. target가 줄면 양의 적분 누적을 제한한다. stop_required/invalid 입력은 integral0·brake1.
- 출력: 한 Controller가 최종 throttle/brake 생성. 목표20km/h,25km/h 이상은 현재 실험의 주의 기록 기준.
- 코드: `controller.py:122–175`; `adapters/scenario_bridge.py:168`에서 baseline Controller 생성.
- 증거: 20km/h 실측 `m4sr-live3-69555df531f64ad49b4ed20abd43bf57` (`results/m4/<Run>/endpoint-speed-evidence.json`,20km/h도달4.90sim초); F01 live10 최고22.185067km/h/25이상0회. 각각 다른 Run이고 평균 속도·정속 정확도·성공률로 바꾸지 않는다.
- 한계: 목표 도달과19~21km/h 3초 유지 기준은 별개. 과거 목표 도달 시험은 정속 유지 기준 미달이 남아 있다.

### P1C 신호등

- 입력: 경로와 결속된 lamp bounds·stop waypoint, Ego sensor pose, raw RGB.
- 처리: lamp geometry를 camera 좌표에 투영해 ROI 결정; ROI 픽셀의 HSV 분류. 정지거리는 차량 앞범퍼의 route s와 stop_s 차이이다. 신호 기둥까지의 직선거리가 아니다.
- 판단: RED/YELLOW에서 `sqrt(2×2×max(0,stop_distance−2))` 속도 상한. UNKNOWN/가림/유효하지 않은 ROI를 GREEN으로 바꾸지 않는다. 같은 신호의 **서로 다른 fresh frame GREEN2** 후 해제. 같은 frame 재사용으로2회 확인을 만들지 않는다.
- 출력: 기존 단일 Controller가 사용하는 신호 속도/정지 제약.
- 코드: `m3_signal.py:53–62,65–78,81–end`, `m3_urban.py:RouteSignals.observe`, `scenario_signal.py:RemoteRouteSignals`.
- 현재 HSV: H red330~30°(wrap),yellow30.001~65°,green65.001~170°; saturation≥.5,value≥.3,최소1pixel,최소fraction.01. **temporary natural-01 calibration, production보장 아님** (`config/m3_signal_hsv_temporary.json`).
- 통합:461만 RGB 인지 대상.465·475는 scenario 환경GREEN 설정/매frame확인으로 분리. GT setter/readback을 센서 인식 성공에 포함하지 않는다.
- 증거: 실제 이전 PPTX18~20번의 과거 direct Python 실측·시연·실패수정 근거; 현재 ROS2 P1C 공식 합성759주기 및 full07 합성 RED→GREEN2. 현재 ROS2 통합 실제 신호 주행 성공으로 소급하지 않는다.
- 한계: 실제 lamp/ROI 가림·기상/조명 변화 및 자연 신호그룹 지속성은 통합 actual에서 미검증.

### P1D 좌·우회전

- 입력: 연결된 Waypoint polyline, 각 point yaw, 현재 sensor Ego.
- 처리: segment curvature로 횡가속 상한을 만들고 뒤에서 앞으로 감속 envelope를 전파한다. 같은 lookahead Controller가 조향한다.
- 판단: 현재 heading과 waypoint heading 오차절댓값≤.35rad; route/차체허용·명령조향방향·곡률속도 cap 검사.
- 출력: 기존 신호·목적지 제약에 곡률 cap을 추가한 target. 별도의 회전용 Ego actuator는 없다.
- 코드: `m3_urban.py:curvature_profile`, `scenario_turns.py:proof/constrain/check_reply`, `controller.py:152–155`.
- 증거: 과거 direct Python 좌회전 제한 성공(실제 이전 PPTX18번, 시연19번), 현재 P1D LEFT506/RIGHT303 및 full07 합성232우회전/351좌회전. 저장 지도 연결은 MAP_ONLY로 구분한다.
- 한계: 실제 타이어/조향 동역학·통합 차선 유지 검증은 미완료. 단순 polyline를 실제 교차로 연결 없이 이어붙인 것은 아니다.

### P1E 이동 선행차

- 입력: RF-DETR vehicle bbox와 Radar association, Ego sensor v·route, 원래 센서stamp.
- 처리: raw detector collection0.05와 별도로 association/lead selection은 confidence≥0.10을 요구한다. bbox 안의 Radar support 및 속도 support 최소6점. 각 Radar 점을 Ego-local로 변환한 뒤 `x_point−x_front_bbox`의 P10(선형 보간10백분위)을 종방향 gap g로 사용한다. 같은 후보 점들의 유효 방사 상대속도 중앙값 v_rel과 Ego v로 lead_speed=max(0,v+v_rel)를 계산한다. 거리 g에서 정지간격3m를 뺀 여유 r=max(0,g−3).
- 판단: `v_cap=min(r/1.5, sqrt(v_lead²+2×2×r))`, r=0이면0. MovingLeadHold가 근접/저속 정지를 유지하고 같은 프레임 fresh lead 이동(v+v_rel>.2)을 확인해야 해제한다. 관측 소실만으로 재출발하지 않는다.
- 출력: 공통 target의 선행차 제한. 선행차 Actor GT속도는 Controller 입력이 아니다.
- 코드: `m3_sensor_lead.py:select_lead`, `scenario_moving_lead.py:MovingLeadHold.bind`, `behavior.py:68–74`.
- 증거: P1E ROS2 실측 `m4sr-live3-28e911310ecc43df8e6ed46887614f33` (`results/m4/<Run>/moving-lead-readbacks.json`,최소gap3.277470m,양차정지1.05초,재출발후1.018761m); 7.2→1.8→0→5.4km/h lead schedule, Ego감속/정지/재출발. 통합 full07 합성에서도 이어서 수행.
- 통합 범위: road7의 route progress90~116m만 활성화. NPC는 progress88m부터0/4/7/12초에2/.5/0/1.5m/s. progress116m 이후 명시적 SR DeleteEntityAction으로 시연 종료한다. 이를 자연적인 lead 이탈 인지로 설명하지 않는다.
- 한계: 선택은 매 camera frame 안에서 수행하며 candidate_index는 프레임별 검출 인덱스다. 일반 객체 ID 추적기가 아니다. 기존 계약은 직선 전용이므로 방사속도를 곡선상의 실제 종방향속도로 일반화하지 않는다. 이를 곡선 전반의 lead tracking에 확장한 것이 아니다.

### F01 보행자 정지·재출발·one-shot

- 입력: person 검출 RGB bbox/confidence, 같은 frame Depth, Radar 기반 위험 packet, sensor Ego/clock, 정적 경로/횡단 영역.
- 처리: 후보별 RGB 전체 몸체 envelope를 Depth 지지와 측정불확실성을 포함해 경로 종·횡 위치로 투영. bbox 수를 실제 사람 수로 해석하지 않는다. 신뢰할 수 있는 과거 track과 연결되지 않은 confidence<.5 신규 후보는 person-only HOLD에서 제외하지만 원본과 제외 이유는 기록한다.
- 최초 위험: 경로와 후보 영역의 교차 또는 위험 packet이면 BRAKE_YIELD→HOLD. 실제 센서속도≤.2m/s가 연속1초 필요. 사람 위치가 경로 밖이며 nonclosing이고 관련 미해결 위험이 없거나, 선택형4초 소실 정책의 마지막 안전 위치·현재 공간 조건을 만족해야 한다. 4초는 simulation timestamp 기준 실험 가정이지 그동안 사람이 움직이지 않았다는 증거가 아니다.
- 재출발: 관측된 Depth 전방 공간·제동거리 및 경로 위험 해소가0.5초 연속 확인되면 RESUME. 사람 수 또는 단순 검출 유무만으로 결정하지 않는다.
- one-shot완료: 첫 안전 RESUME의 **실제 적용→다음-frame readback→matching END ACK** 후 `pedestrian_yield_completed=True`. Run/Ego에 결속되며 새 session에서는 초기화된다.
- 그 뒤: **새 사람·재진입·검출 소실·nonclosing 변화까지 포함해 보행자 전용 yield 정지를 비활성화한다.** 독립 Depth/유효전방거리·센서 freshness·DDS ACK/readback·Abort·목적지 제동은 유지한다. 일반 보행자 안전성의 완성으로 표현하면 안 된다.
- 코드: `adapters/pedestrian_clearance.py:ClearanceProducer.observe`, `pedestrian_last_valid_4s.py:LastValid4s`, `pedestrian_resume.py:PedestrianObservedResume.constrain`, `pedestrian_one_shot.py:OneShotYield.confirm_resume_end`.
- 실측 증거: live10 `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`;109631 RESUME,109632 적용/readback/ACK뒤완료,이후personHOLD0,109985목적지1초정지. 전체 DEBUG_INCOMPLETE/formal_pass=false는 그대로다.
- 통합 범위: road19 진입153.994646m 이후; 횡단 global s200.888467m. 앞 곡선구간은 기존 P1C/P1D/P1E이며, 곡선 전체의 새로운 Depth 자유공간 안전성은 주장하지 않는다.

## 5. 코드와 일치하는 핵심 수식·변수

|식|변수/단위·상수|코드·주의|
|---|---|---|
|`v=sqrt(Δx²+Δy²)/Δt`|x,y:m;Δt:simulation s;v:m/s|`localization.py:88–89`, 수평GNSS차분|
|`s_target=s+4+0.3v`|s:m,4:m,0.3:s|`m3_follow.py:152`, 경로끝 at에서 처리|
|`δ=atan2(2L·y_local,max(dx²+dy²,.01))`|L:m;δ:rad;`u_steer=clip(δ/δmax,−1,1)`|`controller.py:152–155`;F01 L2.86046875m,δmax1.221730343rad|
|`I*=clip(I+eΔt,−2,2); u=.55e+.18I*`|e=v_target−v:m/s;I:m;u:정규화명령|`controller.py:156–175`;−1<u<1일때만 적분 저장,throttle=clip(u,0,1),brake=clip(−u,0,1)|
|`v_endpoint=sqrt(3·max(0,d−.25))`|d:m;감속설계1.5m/s²|`controller.py:38–45`;실차제동보증아님|
|`κ=abs(wrap(Δyaw))/Δs; v_curve≤sqrt(1/κ)`|κ:1/m;횡가속설계1m/s²|`m3_urban.py:63–73`;역방향전파 `v_i≤sqrt(v_(i+1)²+3Δs)`|
|`d_forward=1000(R+256G+65536B)/(256³−1)`|m;BGRA buffer의 R=index2,G=1,B=0|`adapters/restart_depth.py:22–26`;forward-axis depth, unit-ray range아님|
|`u=w/2+fY/X; v=h/2−fZ/X`, `f=w/(2tan(FOV/2))`|camera local Xforward,Yright,Zup;pixel|`m3_radar_camera.py:41–46`|
|`v_space=max(0,sqrt(.7²+4max(0,D−2))−.7)`|D:측정prefix m;감속가정2m/s²,지연.35s,여유2m|`pedestrian_resume.py:469–479`;`2+.35v+v²/4≤D` 역산. 실측최소제동거리보장아님|

F01 재출발 target는 한 frame당 .05m/s씩 증가하여 설정 dt.05에서1m/s² target 회복률이다. 실제 차량 가속도 측정값이 아니다. 전체 최종속도는 cruise/신호/선행차/회전/목적지/보행자·Depth의 최소 제약이고, invalid/Abort가 우선한다.

## 6. GT 사용 범위 — 허용/비허용을 구분할 표

|영역|현재 사용|온라인 동적 인지와의 구분|
|---|---|---|
|지도·정적 경로|저장Town02 OpenDRIVE/Waypoint·road/lane·stop boundary·lamp bounds|정적 prior 사용. map free-space를 실제 관측으로 처리하지 않음|
|초기 Actor 배치|Ego/lead/walker 위치·heading·차체 bbox·센서 mount 검증|실험 환경 구성과 자기차 calibration|
|자기 상태 제어 입력|GNSS/IMU 및 지도georeference|Controller Ego를 Actor GT로 대체하지 않음. noise0 simulator 센서라는 제한 있음|
|동적 인지|RGB/Radar/Depth, sensor ID/frame/time lineage|NPC 실제좌표/사람수/완료이벤트를 person-clear 증거로 사용하지 않음|
|NPC Action trigger|SR 측 Ego progress/speed 및 walker lateral로 환경Action|장면 제어이며 요청의 CLEAR/RESUME 관측으로 전달하지 않음|
|신호환경|461 RED→GREEN setter,465/475 GREEN 및 Actor snapshot 검증|461온라인 신호판단은RGB.465/475는환경검증뿐|
|독립 평가|GT Ego 진행·속도,Actor 간격,목적지오차,실제정지 비교|결과판정 필드에 EVALUATION_ONLY_NO_CONTROL_FEEDBACK|
|안전감독|허용lane·차체·gap·충돌·World/Actor결속,Abort/veto|감독이 제어를 중단할 수 있으므로 “GT를전혀쓰지않는다” 금지|

## 7. 시간·안전·종료 계약

1. simulation timestamp는 위험 상태 지속시간1초·.5초·4초, 주행/목적지 평가에 사용한다.
2. wall-clock monotonic은 통신/명령 처리기한에 사용한다. 전체주행19.3 simulation초를 한주기19.3초로 해석하지 않는다.
3. 일반200ms cycle 초과는 **명시적 F01 debug diagnostic_only**에서만 경고. 일반모드는 strict 보호 유지.
4. reply/command freshness200ms, phase ACK의 유한200ms, stalled-operation2s,Abort제동확인200ms,guard50ms는 제거하지 않았다. 센서age는 관측별로 다르며 ego/person .1s, 기존FOLLOW .25s를 하나로 섞지 않는다.
5. 정상 reply는단일소비→SRapply→SRsole tick→next-frame readback→END ACK순. missing/stale/duplicate/order/ownership불일치는 정상성공으로 세지 않는다.
6. 목적지1초정지 완료 뒤 현재 통합판은 최종제동·종료확정으로 전환한다. full07은 이 호출과합성core/worker/bus정리까지 확인했다. 실제OS자원정리나DDS프로세스성능PASS와다르다.
7. live10에서는 목적지완료후110023 STALE_COMMAND_BEFORE_APPLY와workerEXIT_TIMEOUT/DDS_CLEANUP_NOT_CONFIRMED가남았다. 기능성공과전체DEBUG_INCOMPLETE가공존한다. 정확한지연근본원인은미확정이다.
8. 실제시험은 새source/helper/Run승인결속,OBSERVE,사용자UAC Apply/Restore,독립Windows readback이필요하다. 이패키지에는실행승인·소진명령을넣지않는다.

근거: `adapters/scenario_phase.py:77–120,172–190,645–660,714–729,906–935`, `scenario_session.py:_finish_stop`, `scenario_live3_process.py:run_core`, full07 및live10결과.

## 8. 실험 설계에 대한 정확한 해석

실측 한 Run은 조건·정책·실행판본에 결속된 사례다. unit test 수,정상제어1651회,ACK4953회를1651/4953번실주행으로세지않는다. 실제 이전 PPTX의 정상 IN_ODD 성공률90%이상을입증할공통분모가없다. 반복횟수는파일럿후확정할계획이었다. 저장프레임의정책재처리는새명령의반사실적비교이고새로운차량궤적의실측이아니다. full07은공식운영함수들을연결하지만 World·pixel·Detector·bus·종방향plant가합성이므로실제CARLA연속완주·물리조향·인지정확도·DDS지연증거가아니다.

후속실험제안: 같은Map/날씨/seed/배치/센서/정책을고정한반복시도,원인별실패분류,one-shot전후동일입력비교와폐루프실측분리,센서오류/재진입부정사례,독립정리성공확인. 이들은향후계획이며이번에실행하지않았다.

## 9. 직접 개발과 재사용

직접 구현 범위는 센서 소유권/좌표·동기 결속,typed observation/strict codec,RGB–Radar association과경로위험제약,HSV ROI판단,상태관리,경로/PI제어,SR적용/readback·ACK계약,실험평가/로그/단일사용진입이다. CARLA물리/렌더링·OpenDRIVE지도·ScenarioRunner프레임워크·ROS2/DDS·RF-DETR사전학습network와weights는 재사용이다. 자체신경망학습·SLAM·새로운범용인지모델개발은주장하지않는다.

패키지의 `dependencies/dependencies_licenses.md`와 CSV가 실제 버전/가중치/라이선스/공식 출처를 구분한다. 외부도구 사용은 개발기여의 부정이 아니라 책임범위를 정확히 밝히는 것이다. 팀원별작업주체는 별도기여근거표만 사용하고 함수작성자를이름으로추정하지 않는다.
