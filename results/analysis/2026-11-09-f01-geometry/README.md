# F01 기하 준비 수정 / 새 사용자 실행 인계

**F01_GEOMETRY_PREPARATION_OFFLINE_PASS / MANUAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE**

이번 수정판 새 Run: `m4sr-live3-5cf38f461dac4398b312085fe799a319`. 실제시험 1회, 자동 재시도 0회. 현재 OBSERVE 확인·pending 승인 게시·claim·Launcher 필수조회·WSL·UAC·CARLA·SR·DDS 실행 모두 미수행이다. 실행 명령은 `../2026-10-12-m4-system-integration/f01-live-03/POWERSHELL_COMMAND.txt`에 있다. 기존 종료 Run과 승인/소진 영수증을 재사용하지 않는다.

## 문제와 수정 근거

이전 Run `m4sr-live3-8229d92fe8b64a79acbc2538b41bf023`의 최초 실패는 F01_NPC_INVALID_GEOMETRY이다. 당시 실패 수치가 없으므로 실제 실패가 z 때문인지 비유한 값 때문인지는 UNKNOWN으로 보존한다. 이번 수정은 확인 가능한 코드 결함에 대한 수정이며 과거 원인 확정이 아니다.

기존 검사 `abs(actor.location.z)>1`은 절대 World Z를 지면 높이로, Actor 원점을 발 위치로 해석한다. 이를 같은 snapshot의 실제 transformed bbox 하단과 현재 World의 road12/lane±1 도로 기준면 간 높이로 대체했다. x/y는 기존 CARLA→project 좌표 변환과 경로 진행/횡방향 투영을 유지한다. 모든 위치·회전·속도·bbox 꼭짓점의 유한성, 지도 기준면 유한성 및 기하 퇴화를 검사한다. 정밀한 지면 0 일치를 요구하지 않는다.

- 준비 높이 범위: 도로면 대비 bbox 하단 -0.2~+0.7m. 상단 +0.7은 기존 OSC spawn0.5m와 설치된 SR CarlaDataProvider의 +0.2m lift에서 나온 제한된 준비 범위다. SR 원본 `results/dependencies/scenario_runner-v0.9.16/srunner/scenariomanager/carla_data_provider.py`의 request_new_actor와 batch 생성 코드를 확인했다.
- READY/주행 높이 범위: -0.2~+0.2m. 0.2m는 기존 준비의 stop-speed0.2m/s × hold1s 위치 변동 예산이다. 이는 물리 접지 증명이 아니며 실측 검증은 새 Run에서 한다.
- 준비 중 수평속도는 기존 정지 기준0.2m/s 이하. 수직 낙하는 위 제한 범위에서만 PENDING이며 3D속도≤0.2m/s 및 높이 READY 조건을 모두 만족한 뒤 기존 1초 연속 안정화에 참여한다.
- 기존 ActorPreparation의 2초 제한을 연장/리셋하지 않는다. 선택적 same-frame additional_ready는 기존 차량 검사에 AND로만 연결된다. 미준비이면 기존 PREPARATION_BRAKE만 적용한다. READY 이후 같은 session/tick owner에서 센서·원격 코어·주행으로 이어진다.
- 잘못된 actor/role/World/frame, 비유한 값, 잘못된 도로/허용 높이, 수평 이동, 통로 이탈, 2m 미만, 충돌은 기다리는 사유가 아니다. 기존 실패 제동과 재출발 차단으로 종료한다.
- 기존 NPC along±0.5/lateral[-0.5,4.5], 초기 lateral[3.5,4.5], 정상 NPC속도1.2m/s, 2m 차체 gap은 유지했다.

## 최소 변경 파일

운영 manifest346개 중343개 동일, 다음3개 변경. 기존 Controller·F01 policy·codec·센서 factory·속도 config·NPC 생성/trigger/경로는 변경하지 않았다.

1. `src/autonomy/adapters/scenario_pedestrian_trial.py`: 도로 상대 bbox 높이, 초기 수직 안정화/수평 안전 구분, 준비 AND 조건, 최초 준비/최초 실패/최종 기하 기록.
2. `src/autonomy/adapters/scenario_preparation.py`: optional additional_ready를 기존 안정화 판정에 AND. 없는 기존 P1A/P1E 동작 동일.
3. `src/autonomy/adapters/scenario_runtime.py`: F01 spectator만 Ego 뒤8m/위10m, pitch-30/yaw180으로 조정. 기존 CARLA 창 Show/visible gate와 view 복원 경로 재사용.

새 집중 검사 `tests/test_f01_geometry_preparation.py`. 주행 코드의 별도 Controller·tick/apply·ROS2 노드·제어중재 계층은 추가하지 않았다.

## 집중 오프라인 검증

**고유 Python8개 최종 PASS**. 전체14 method 실행: PASS8, 초기 오류/실패6 method(세부 unittest ERROR9 및 FAIL2 보고). 초기 원본은 보존하고 해당 항목만 재실행했다. 별도 파일결속/PowerShell AST2검사 PASS이며 실제 승인이나 실제 실행을 뜻하지 않는다.

| 고유 검사 | 최종 근거 |
|---|---|
| 기존 공식 F01 센서→core→Controller→종료 | official-e2e-01.log |
| 초기 낙하 PENDING→READY→동일 공식 종단 | focused-03.log 첫 검사 |
| World Z+40m와 bbox 원점/발 높이 구분 | focused-01.log 해당 PASS |
| NaN/road/height/gap/identity/frame 차단과 JSON 기록(6 subcase) | focused-02.log 첫 검사 |
| NPC 미준비 시 기존 2초 timeout | focused-01.log 해당 PASS |
| 기하 실패→기존 제동→다음frame readback→재출발 차단 | focused-04.log 첫 검사 |
| P1A/P1E 준비 및 공식 첫 요청 영향 회귀(2 session) | focused-01.log 해당 PASS |
| 기존 저장 Town02 지도·exact4/5·XOSC/XSD | map-xsd-03.log |

기존 공식 흐름과 초기 낙하 확장 흐름은 각각 정상요청/Controller.step/적용/readback **70/70/70/70, ACK210**, Controller 요청당1회, 종료 PEDESTRIAN_STOP_HELD. 후자는 첫 frame20 bbox하단0.5m/actor원점1.4m/수직속도-1.5m/s에서 PENDING, frame25부터 기존 1초 안정화 후 READY. 초기 전진→신규 person RISK→제동→합성 감속/1초정지→관측 소실 후 유지→종료·센서/worker정리 PASS. 정상 종료는 first_failure가 null이며 Abort로 기록하지 않는다. P1A/P1E는 각 첫 정상1/Controller1/apply1/readback1/ACK3까지 확인했고 대형 전체 주행을 반복하지 않았다.

외부 World/Actor/센서 수치·검출 backend·Bus·시계·속도는 합성이다. 실제 인식 정확도·CARLA 물리 제동·DDS 지연 PASS가 아니다. 저장 CARLA Map API는 클라이언트 라이브러리의 오프라인 OpenDRIVE 복원에만 사용했고 서버/Client 연결은 하지 않았다.

초기 검사 결손: 정리 뒤 이미 삭제된 임시파일을 읽던 검사 ERROR6, frame RuntimeError 기대 누락 ERROR1; 종료 FINALIZATION을 geometry failure로 잘못 적던 진단 FAIL1 수정; fresh 센서 emit 누락 검사 FAIL1 수정. 지도/XSD는 D venv lxml 누락 ERROR1, primary Python carla 누락 ERROR1 후 이미 설치된 D client-check site-packages와 primary lxml을 오프라인 조회에 함께 사용하여 PASS. 패키지 설치/환경 설정 변경 없음. 원본 로그 focused-01~04, map-xsd-02~03 보존.

## 진단과 관찰

각 actual boundary output의 `f01-geometry.json`: 첫 준비 snapshot, 첫 실패, 마지막 snapshot, 준비 상태. frame/time/World/session/actor/role/type, Ego·walker transform/velocity/bbox8꼭짓점, road/lane/기준면/하단높이, along/lateral/gap, finite/threshold/predicate를 보존한다. 비유한 값은 문자열로 저장하여 JSON 실패로 원인을 잃지 않는다. 수집은 메모리이며 실패 제동 전 파일 IO/추가 진단 RPC를 넣지 않았다. 기존 terminal/cleanup에서 파일을 저장한다. 준비 timeout도 최초 실패에 남긴다.

기존 서버 창 visible gate를 통과해야 주행에 진입한다. spectator 설정은 Ego와 14m 앞 횡단 영역을 함께 보는 기존 경로의 F01 분기이며 종료 시 기존 view를 복원한다. 실제 가림/화면 프레이밍은 ACTUAL_NOT_VERIFIED다.

## 새 실행 범위 / 잔여조건

Town02 기존40m·Ego1·walker1·정적monitor 유지, 자유목표4km/h/실제 sensor·GT감독5km/h, NPC Ego1m trigger·1m/s 경로 유지. 전역20km/h·Controller/PI·0.2초 정상/Abort·0.05guard·단일tick/apply·충돌/차체/2m·freshness 모두 보존. 새 source346/helper6·사용자 지시문·release writer 해시에 결속했다. observation_ready=false, 승인 미게시이며 사용자 OBSERVE 후에만 게시한다.

명령은 기존 invoke_m4_live3_preparation.ps1 -Execute→필수 포트/주소/소스/준비 gate→WSL holder1→정식 UAC Apply→기존 Launcher/CARLA/SR/DDS1→초기 제동 준비→조건 통과 시 같은 실행의 주행→기존 finalizer·UAC Restore/원복 readback 출력으로 이어진다. 실제 리소스 실행/거절된 권한 요청/권한조사 재시도는 수행하지 않았다. 초기 기하 미충족/검출 부족/안전감독만 제동/전진 없음은 F01 성공이 아니다. 실패·종료 후 같은 명령/Run 재실행 금지.

현재 실제 기하·인식/가림·물리 감속·1초 정지·실제 DDS 및 원복 결과는 ACTUAL_NOT_VERIFIED. 새 Run에서 각 단계별로 판정한다. Windows 원복과 WSL 최종 Running/Stopped는 별도 출력하며 holder 종료만으로 WSL Stopped라고 주장하지 않는다. 이전 실제 실패 및 원복 기록은 그대로 보존한다. Git index/기존 미커밋 작업 보존. R85·35km/h·자동재출발·차선변경·LEFT monitor·20정속 조정 없음. M4 전체 미완료.
