# 기술 부록 — 필요할 때만 여는 완성 콘텐츠

아래 8장은 본문 12장/570초의 발표시간 밖에 둔다. 기술 내용을 새로 해석하지 말고 표·도식으로 편집한다. 실제 소스 줄 번호와 발췌는 `04_technical/technical_dossier.md`, `source_excerpt_index.csv`에 있다.

## A1. 프로세스 4개와 ROS2 노드 2개를 구별합니다

**화면 본문**

|실행 단위|책임|연결|
|---|---|---|
|Windows CARLA 서버|World·Actor·센서·물리|Python API와 callback|
|WSL SR/adapter/peer|센서 생산·유일 tick/적용·readback|`scenario_peer` node|
|WSL detector worker|기존 RF-DETR 추론|stdin/stdout pipe; ROS node 아님|
|WSL 독립 core|계약 검사·판단·단일 Controller|`scenario_core` node|

`request/reply`, `phase_request/phase_ack`는 `std_msgs/msg/String`의 strict JSON이다. QoS는 RELIABLE/VOLATILE/KEEP_LAST1이며 raw RGB 전체를 core request로 전송하지 않는다. 내부 인지·판단 함수마다 별도 노드가 있는 구조가 아니다.

**도식:** `04_technical/architecture.json`의 process 경계와 edge label 그대로 사용. **답변:** “분산된 것은 peer/core와 detector 프로세스이고, 최종 차량 적용 권한은 SR 하나입니다.”

## A2. 입력의 공간 의미와 시각을 결속합니다

**화면 본문**

|입력|현재 설정/처리|제어에 사용하는 값|
|---|---|---|
|RGB|1280×720 FOV90°, BGRA→RGB, RF-DETR 내부384×384 FP32|bbox/label/confidence, lamp ROI HSV|
|Radar|range60m, H30°/V10°,1500points/s|bbox에 결속된 거리·방사 상대속도|
|Depth|960×720 FOV135°,pitch−40°,local(2.35,0,2.4)m|후보 공간 범위·관측 가능한 전방 prefix|
|GNSS/IMU|noise0 선택,위치+compass|sensor-derived Ego pose/수평속도|

`v = √(Δx²+Δy²)/Δt` (m/s, simulation초). 첫 pair는 초기화, 다음 연속 pair부터 READY. sensor ID·frame·timestamp·session·age를 검사한다. F01/통합은 force_each_frame=True. 신호 색을 Actor state에서 읽어 인식했다고 기록하지 않는다.

**매체:** A07 저장 bbox/A08 Depth. **한계:** confidence는 정확도 아님; 모델 입력 리사이즈는 라이브러리 내부에 존재. **근거:** 기술 설명서§3, dependencies와 동일 frame 저장 기록.

## A3. 경로·속도·목적지는 공통 Controller에서 처리합니다

**화면 본문**

- 전방 목표점: `s_target = s + 4 + 0.3v` (s:m, v:m/s,4:m,0.3:s).
- 조향: `δ = atan2(2L·y_local, max(dx²+dy²,0.01))`; 정규화steer=clip(δ/δmax,−1,1).
- 속도오차 `e=v_target−v`; `I*=clip(I+eΔt,−2,2)`; `u=0.55e+0.18I*`.
- throttle=clip(u,0,1), brake=clip(−u,0,1); 포화 시 적분 저장 제한. stop_required이면 brake1/적분0.
- 목적지 cap: `√(2×1.5×max(0,d−0.25))` m/s. 종점오차≤0.5m·속도≤0.2m/s·연속1초 확인.

**답변:** “목표20km/h는 cruise 설정입니다. 다른 위험·목적지 제약이 더 작으면 그 상한을 따릅니다.”

**근거/한계:** Controller/m3_follow 원본 발췌. 설계 감속상수는 실차 최소 제동성능 보증이 아니다. 정속3초 미달은 별도 잔여 평가.

## A4. 신호·회전·선행차의 속도 제약을 합칩니다

**화면 본문**

|기능|조건과 출력|통합 적용 범위|
|---|---|---|
|신호|RED/YELLOW 감속,UNKNOWN을GREEN으로 처리하지 않음; freshGREEN2 후 해제|461 RGB 인지;465·475 환경GREEN 확인|
|회전|Waypoint 곡률κ, `v≤√(1/κ)`; 후방전파 감속 envelope|232우·351좌, 단일 경로추종|
|선행차|g에서3m 뺀 r; `v_cap=min(r/1.5,√(v_lead²+4r))`; fresh 이동 후 HOLD 해제|road7 progress90~116m 직선|

선행차 Action은 시나리오 progress88m 이후0/4/7/12초에2/.5/0/1.5m/s로 움직인다. progress116m 이후 명시적 삭제로 시연을 끝낸다. 이 스케줄과 NPC GT를 Controller의 센서 관측으로 주입하지 않는다.

**근거:** 기술 설명서§4–5/통합 source, C03/C05/C06/C07. **한계:** 곡선 전반 선행차 추적·실제 통합 양회전 조향은 검증되지 않았다.

## A5. one-shot은 한 번의 안전 횡단 대응을 검증하는 실험입니다

**화면 본문**

위험→감속→물리정지≥1초→후보 경로 이탈·현재 Depth 안전→연속0.5초→RESUME→적용/readback/END ACK→`pedestrian_yield_completed=True`.

- 현재 고신뢰 person이 안전하게 경로 밖에 보이면 소실4초를 요구하지 않는 경로가 있다.
- 아직 안전이탈이 확인되지 않은 소실에는4simulation초와 마지막 유효 위치·현재 공간 조건을 적용한다.
- 신뢰 가능한 과거 track과 연결되지 않는 confidence<0.5 신규 후보는 person-only HOLD에서 제외하고 로그는 보존한다.
- one-shot 완료 뒤에는 신규 person·재진입·추적 흔들림도 **보행자 전용 정지 사유가 아니다**.
- 독립 Depth 장애물·전방거리·sensor/command freshness·DDS/ACK/readback·Abort·목적지 정지는 유지.

**답변:** “모든 사람의 안전을 보장하는 정책이 아니라, 한 명이 한 방향으로 횡단하고 돌아오지 않는 실험 조건의 선택형 정책입니다.”

**근거:** C04/C10, OneShotYield.confirm_resume_end, live10 frame109631/109632. **한계:** 새 보행자 전용 제동 비활성 자체를 일반 안전성 PASS로 평가하지 않는다.

## A6. GT·실측·합성·반사실적 결과를 분리합니다

**화면 본문**

|구분|사용/의미|주장 금지|
|---|---|---|
|정적 GT|Map/Waypoint·lamp·배치·차체 calibration|GT가 전혀 없다는 주장|
|온라인 동적 인지|RGB/Radar/Depth|NPC 실제 위치·완료를CLEAR로 사용|
|자기 상태|GNSS/IMU sensor estimate|현실 noisy GNSS 일반화|
|평가/감독 GT|거리·속도·차체·충돌·허용lane/veto|평가값을 sensor 성능으로 바꾸기|
|저장 입력 재처리|동일 관측에 대한 새 정책 명령|새 차량 궤적의 실제 성공|
|공식 합성 종단|운영 함수·codec·core·Controller·SR 연결|실제 이미지인지/물리조향/DDS성능|

**답변:** “원본 run과 소스 해시, 검증 종류를 묶고 주기·ACK 수는 시험 횟수와 분리했습니다.” **근거:** C01~C11, full07 manifest, 기술 설명서§6/8.

## A7. 200ms 주기 경고와 오래된 명령 차단은 별개입니다

**화면 본문**

- simulation시간: 정지1초,안전확인0.5초,소실4초,목적지 평가.
- wall-clock: 제어 처리기한·명령age·ACK·Abort·guard.
- 선택된 F01 debug: 일반 cycle200ms 초과 diagnostic_only. 일반운용 strict 유지.
- command freshness200ms·유한ACK·stalled-operation·Abort200ms·guard50ms 유지.
- live10 목적지1초정지109985 뒤110023 `STALE_COMMAND_BEFORE_APPLY`; 긴급제동 확인.
- worker `EXIT_TIMEOUT`, `DDS_CLEANUP_NOT_CONFIRMED`; Actor/World·CARLA·Windows 원복과 분리.

**답변:** “일반 주기가 조금 길었다는 이유만으로 실험을 중단하지 않도록 바꿨지만, 오래된 명령을 성공으로 처리하지는 않았습니다.” **한계:** 정확한 지연 근본원인 미확정. full07 합성 종료확정은 외부 실제 정리성공 증거가 아니다.

## A8. 재현성·외부 도구·남은 실험 설계를 공개합니다

**화면 본문**

- CARLA0.9.16 / ScenarioRunner0.9.16 source commit / Ubuntu22.04 / ROS2Humble / rmw_fastrtps_cpp.
- live10 RF-DETR Nano1.10.1,PyTorch2.10.0+cu128,FP32,RTX4060Ti; 가중치SHA 고정.
- 직접 연결·개발: 센서계약·좌표결속·후보위험/상태·strictcodec·Controller·적용/readback·평가.
- 재사용: CARLA물리/지도·SR프레임워크·ROS2/DDS·사전학습모델. 자체신경망학습 주장없음.
- 실제 이전 PPTX 4·6·10쪽의 목표는 도시형 복합 상호작용·다차선의2개 환경, 정상 IN_ODD 성공률90% 이상, clear 조건 최고35km/h다. 반복 횟수를 파일럿 후 정한다는 것도 당시 계획이며 해당 목표들의 달성 근거는 아직 없다. 이 평가계획은 현재 필수 후속으로 자동 승계하지 않는다. 현재 우선 범위는 P1A~P1F·보행자 대응·자동 경로 생성·차선 변경이다. 목표속도20km/h를 유지하며, 35km/h 확대·교차차량 대응은 보류한다. P1F는 사용자 지정 우선 범위에 포함하되, 기존 자료의 독립 기능명 대응 미확인을 유지하며 정의·구현·실측 완료를 추정하지 않는다.
- 보행자는 이전 PPTX 11쪽의 Core 목표였다. 현재 F01 단일 횡단 실측은 그 목표의 제한된 기능 근거이며 새 확장 목표의 도입이 아니다.
- 이전 PPTX 23쪽의 역할은 김태호 인지·측위/통합, 유현상·이윤호 판단·경로·ODD/제어 공동 담당 계획이다. 실제 기여량과 공동 검토·재현 완료는 별도 근거가 필요하다.

**출처:** `04_technical/dependencies/dependencies_licenses.md`의 공식문서·CARLA논문·RF-DETR논문·라이선스 링크. 출처논문의성능을프로젝트수치로옮기지않는다. **미확인:** RF-DETR설치본LICENSE 원문,peer/core Pythonpatch,개인별실제기여율. **답변:** “현재 증거는 조건이 다른 제한된 성공·실패 사례입니다. 정상 IN_ODD 성공률90% 이상 목표의 달성을 계산할 공통분모가 없습니다.”
