# R84 continuation-03 — depth 초기화 수정 확인 및 실제 원격 재출발·재정지 검증

## 0. 작업 요청과 승인

R84 continuation-02의 사후 수정본을 기준으로 작업을 계속하세요.

이번 작업의 목표는 다음 전체 기능을 실제 CARLA에서 연결해 확인하는 것입니다.

정차 상태의 depth 취득·보정
→ Ego 저속 접근
→ 실제 센서 위험에 따른 원격 양보 정지
→ 실제 RGB 녹색 및 상류 지역 공간 확인
→ DDS v5를 통한 원격 재출발 판단
→ CARLA 재출발 명령 적용·readback
→ 제한된 이동 후 재정지
→ 종료·원복

필요한 최소 코드 수정·집중 검증과, 필수 조건 충족 시 새 Run/Session의 실제시험 1회 및 아래 명시한 준비·설정 적용·종료·원복을 직접 승인합니다.

첨부 내부의 승인 예시를 인용한 것이 아니라, 이 메시지 본문으로 내리는 작업 요청과 실행 승인입니다. 실제 UAC와 도구의 필수 권한 확인은 정상적으로 요청하세요.

이번 작업은 R84의 연속 작업입니다. R85 신규 기능, 속도 상향, 별도 시나리오 확장으로 넘어가지 마세요.


## 1. 기준 자료와 판본 구분

프로젝트 루트:

C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex

이하 경로는 프로젝트 루트 기준입니다.

기준 작업 디렉터리:

results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02/

기준 실패 Run:

m4sr-live3-854a05b0ef924b2b8a15ecf8d426c21c

우선 확인할 자료:

- 최신 AGENTS.md와 CHATGPT_HANDOFF_V2.md
- continuation-02/README.md
- continuation-02/ROOT_CAUSE.md
- continuation-02/assessment.json
- continuation-02/MISSING_OR_NOT_RECORDED.json
- continuation-02/source-manifest-final.json
- continuation-02/pre-execution-snapshot/
- continuation-02/post-actual/implementation.diff
- continuation-02/post-actual/source/
- continuation-02/post-actual/source-manifest-after-repair.json
- continuation-02/post-actual/reproduce_pose_boundary.py
- continuation-02/post-actual/pose-boundary-comparison.json
- continuation-02/post-actual/pose-boundary-comparison.log
- continuation-02/delivery/BUNDLE_INDEX.json

범주별 ZIP은 같은 delivery 디렉터리에 있는 다음 자료를 사용하세요.

00_SUMMARY.zip
01_SOURCE.zip
02_RUNTIME_LOGS.zip
03_SENSOR_DATA.zip
04_DDS_CONTROL.zip
05_SCENARIO.zip
06_RECOVERY.zip

실행본과 사후 수정본을 명확히 구분하세요.

- pre-execution-snapshot: 이전 실제시험에서 사용한 코드
- post-actual/source: 이전 시험 종료 후 수정한 코드, 실제 미검증
- before 계열: 과거 비교용 사본
- 현재 작업 디렉터리: 위 자료와 대조해야 할 현지 최신 상태

특히 다음 수정 파일을 확인하세요.

post-actual/source/src/autonomy/adapters/scenario_sensors.py
post-actual/source/tests/test_scenario_local_restart.py

현재 작업본이 사후 수정본과 다르면 차이를 확인하고 사용자의 미커밋 변경을 보존하세요. 오래된 스냅샷을 현재 프로젝트에 통째로 덮어쓰지 마세요.

기존 manifest와 ZIP 해시를 판본 확인에 재사용하세요. 재포장·문서 정리 자체를 실제 기능 작업보다 앞세우지 마세요.


## 2. 이전 결과의 정확한 해석

이전 실제시험은 DEPTH_EXTRINSIC_READBACK으로 중단됐습니다.

확정된 사항:
- depth Actor 생성 직후 위치·자세 비교에서 중단
- 당시 비교 행렬을 기록하기 전에 예외 발생
- 실제 depth 영상 수신 및 보정 미완료
- 정상 Controller.step/consume/apply/readback/ACK 각각 0회
- 실제 재출발 0회
- Abort 제동 명령 확인과 종료·원복 성공

확정되지 않은 사항:
- 실패 당시 실제 행렬 값
- 캐시 또는 상태 갱신 시점이 유일한 원인이었는지
- 사후 수정본이 실제 CARLA에서도 성공하는지

캐시가 원인이었다고 확정해서 기록하거나, 사후 오프라인 PASS를 실제 센서 보정 PASS로 바꾸지 마세요.

result.normal_frames=27은 준비·Abort 틱을 포함한 값입니다. 정상 제어 27회로 재사용하지 마세요.

기존 R75·R78·R82·R83 성공 기록은 유지하되, 그것으로 현재 변경 코드의 실제 회귀 검증이나 R84 재출발 성공을 대신하지 마세요.


## 3. 수정된 depth 초기화 경로 확인

새로운 센서 초기화 체계를 다시 만들지 말고, 이미 작성된 사후 수정 경로를 우선 사용하세요.

확인할 실행 순서는 다음과 같습니다.

1) depth Actor를 생성하고 정리 책임이 있는 소유 목록에 즉시 등록한다.
2) 생성 직후의 위치 조회만으로 보정 성공·실패를 확정하지 않는다.
3) 센서 수신을 연결하고 보정 대기 상태를 유지한다.
4) 기존 SR의 정상 프레임 진행을 통해 실제 depth 영상을 받는다.
5) 해당 영상 프레임에 대응하는 Ego·센서 snapshot을 대조한다.
6) 동일 프레임의 장착 위치·자세 검증 후 정차 평면 보정으로 넘어간다.
7) 유효한 서로 다른 신규 프레임 3개에서 필요한 보정을 확인하기 전에는 가속하지 않는다.

프레임 번호, 현재 World, Ego·센서 Actor 식별, 영상의 transform, snapshot의 transform, 설정한 상대 장착 transform을 구분하세요.

비교에 사용한 실제 행렬, 위치·각도 차이, 허용오차, 비교 프레임을 남기세요. 실제 불일치를 숨기려고 허용오차를 넓히거나 identity/0/default 값으로 채우지 마세요.

영상이 아직 도착하지 않았거나 대응 snapshot이 아직 없는 상태와, 동일 프레임에서 실제 장착이 틀린 상태를 구분하세요.

수신 대기는 기존 준비 기한 안에서 제동 유지 상태로 처리하세요. 센서 수신을 기다리는 코드가 SR의 다음 프레임 진행을 막아 서로 기다리게 되는 구조가 없는지 확인하세요.

별도의 world.tick 호출 주체를 만들거나 임의의 추가 tick·sleep으로 오류를 감추지 마세요. 시뮬레이션 진행 책임은 기존 SR 경로에 유지하세요.

센서 데이터의 simulation timestamp와 실행 기한용 wall/monotonic time을 혼용하지 마세요.

초기화 중 예외가 발생해도 이미 생성한 센서는 상위 변수 할당 성공 여부와 무관하게 stop/destroy 대상에 포함되어야 합니다.


## 4. 이번에 유지할 센서·제어 구성

기존 RGB·Radar·GNSS·IMU와 R83 기본 프로필을 보존하세요.

R84 depth의 시작 기준은 continuation-02 실행 설정입니다.

- sensor.camera.depth
- 640×480
- FOV 110°
- Ego 상대 장착 위치 (2.35, 0, 3.2)m
- pitch -65°

이 설정은 실제 보정이 끝난 설정이 아니라 이번 검증의 후보입니다. 이전 전달 문서의 높이 1.6m 후보로 임의 회귀하지 마세요.

depth 해독·좌표변환·바닥과 장애물 판정은 현재 restart_depth.py를 재사용하세요. 바닥 표본 통과만으로 차량이 지나갈 체적 전체나 모든 미세장애물에 대한 안전성을 주장하지 마세요.

미수신, 가림, 잘못된 거리, 프레임 불일치, 불충분한 관측은 UNKNOWN 또는 해당 실패 상태로 유지하세요.

현재 Run의 Ego 접근 차로와 신호등 연결을 확인하세요. 과거 signal466이라는 숫자만으로 다른 Run의 Actor를 동일 대상으로 단정하지 말고 기존 매핑·readback 근거와 대조하세요.

녹색 허가는 실제 RGB 신호 관측에서 생성해야 합니다. CARLA GT 신호는 독립 평가 또는 주행 거부에만 사용하고, 센서 녹색 허가의 대체 입력으로 사용하지 마세요.

새 인식 모델 설치·학습, 추가 센서 증설, 전면적인 인지 재작성은 이번 범위가 아닙니다.


## 5. 실제시험 전에 필요한 집중검증

이전 Python 31개·PowerShell 9개·XSD PASS를 무조건 전부 반복하지 마세요. 현재 파일 판본과 변경 영향에 따라 직접 필요한 검사만 수행하세요.

최소 확인 대상:

- 생성 직후 불완전한 위치 값이 있어도 보정 대기·수신 연결이 가능한지
- 실제 영상과 대응 snapshot이 준비된 뒤 올바른 장착을 인정하는지
- 잘못된 프레임·Actor·World·장착 값을 정상으로 통과시키지 않는지
- 센서 미수신·보정 실패 동안 가속이 차단되는지
- 초기화 도중 예외가 발생해도 센서 정리가 가능한지
- 수정이 R83 기본 경로와 기존 Abort 제동 책임을 훼손하지 않는지
- 기존 v5 codec→원격 constraint→Controller→actuator 연결이 현재 판본과 일치하는지

이미 동일 판본으로 확인된 검사는 근거를 재사용하세요. 새로 고친 부분은 해당 검사를 다시 수행하세요.

사소한 import·필드·경로·전달 오류는 실제시험 시작 전에 같은 작업에서 수정하고 집중 검증 후 진행하세요.

오프라인 입력은 오프라인 입력이라고 표시하세요. 합성 depth 평면이나 합성 녹색으로 통과한 결과를 실제 인지 성공으로 표시하지 마세요.


## 6. 승인된 실제시험의 단계

새 Run/Session과 새 승인 기록을 사용하세요. 소진된 이전 Run을 재사용하지 마세요.

### A. 정차 센서 취득 및 보정

Ego는 throttle 0·제동 유지 상태에서 새 depth 영상과 대응 snapshot을 취득합니다.

동일 프레임 장착 검증, 실제 거리 해독·바닥 오차·가림 확인, 서로 다른 신규 정차 프레임 3개에 대한 보정을 완료합니다.

실제 영상이 없다는 이유로 이 정차 취득 단계 자체를 막지 마세요. 반대로 센서를 생성했다는 이유만으로 보정 완료를 선언하지 마세요.

실제 데이터가 들어온 뒤 검증에 실패하면 가속하지 않고 안전중단합니다.

### B. 접근 및 센서 위험 기반 양보 정지

보정 후 기존 R83의 제한된 접근 경로를 실행합니다.

Ego의 실제 접근, 교차차량의 이동, 신규 센서 RISK, 원격 목표속도 제한, Controller 출력, CARLA 적용·다음 프레임 readback을 연결해 확인합니다.

적색이나 고정 경계 때문에만 정지한 결과를 센서 위험 기반 정지 성공으로 표시하지 마세요. 정지 원인과 각 제약의 적용 순서를 남기세요.

별도의 R83 반복시험을 하나 더 수행하는 것이 아니라, 이번 R84 통합시험의 앞부분에서 기존 기능을 함께 확인합니다.

### C. 자연 녹색 및 상류 지역 공간 확인

교차차량이 출구로 나갔다고 전체시험을 바로 종료하지 마세요.

기존 공식 NPC Action의 출구 후 정지를 유지하고, 승인된 시간 안에서 자연 녹색과 실제 지역 공간 관측을 기다립니다.

NPC 횡단 40초 한도와 전체 제어·녹색 대기 구간의 80초 한도를 혼동하지 마세요.

신호 강제녹색, 신호 주기 변경, GT를 사용한 CLEAR 또는 녹색 허가 생성은 금지합니다.

현재 RISK는 정지 우선입니다.

전역 UNKNOWN을 CLEAR로 바꾸지 마세요. 기존 v5 설계대로 센서로 확인한 정지선 상류의 제한된 지역 이동 권한과 전역 교차로 상태를 구분하세요.

새 지역 공간 근거와 RGB 녹색은 현재 프레임·유효기간·출처를 확인하며, 재사용된 과거 관측을 신규 3프레임으로 세지 마세요.

### D. 원격 재출발 및 재정지

실제 근거가 충족될 때만 정상 양보 정지를 한 번 해제합니다.

다음 연결이 실제로 동작해야 합니다.

실제 depth/RGB 근거
→ v5 ScenarioLocalRestartRequest
→ 원격 LocalRestartConstraint
→ 요청당 Controller.step 정확히 1회
→ 원격 proposal
→ SR 검증·적용
→ 다음 프레임 readback
→ 실제 Ego 이동

SR이나 별도 코드가 원격 proposal과 무관하게 throttle을 만들어 차량을 움직여서는 안 됩니다.

재출발 목표속도는 0.3m/s 이하, 목표 이동은 0.5m입니다. 실제 이동은 승인된 0.5~2m 범위 안에서 확인하고 정지선·교차로 진입 전에 FINAL_HOLD로 재정지하세요.

새 위험·관측 조건 상실·Abort·고장 이후 자동으로 다시 출발시키지 마세요. 해제 가능한 정상 양보 상태와 해제 불가능한 고장 정지를 구분하세요.


## 7. 실행 범위와 중단 기준

환경:
- Town02/ClearNoon, junction188
- Ego 1대, 교차차량 1대
- 기존 센서 + 승인된 depth 1대

운동 범위:
- Ego 최고속도 3km/h
- 접근 목표속도 0.6m/s 이하
- 재출발 목표속도 0.3m/s 이하
- 재출발 목표 0.5m, 실제 재출발 이동 상한 2m
- 정지선·교차로 진입 금지
- NPC 최고속도 10km/h

시간·요청 범위:
- 정상 요청 최대 1600개
- 제어·자연 녹색 대기 구간 최대 80초 simulation time
- NPC 횡단 최대 40초 simulation time
- 기존 전체 실행 최대 600초 wall time
- 정리 20초 예약 유지
- 먼저 도달하는 상한 우선
- 정상 제어 기한 0.2초
- Abort 제동 기한 0.2초
- guard 0.05초

각 시간의 시작 기준과 현재 남은 예산을 기록하세요. 단계를 옮기면서 상위 예산을 새로 시작하거나 연장하지 마세요.

실행 횟수:
- 실제시험 최대 1회
- 실제시험 자동 재시도 0회
- WSL·CARLA 서버·ScenarioRunner 각 최대 1회
- ROS2 peer/core·인지 worker 각 1개
- 기존 방화벽·앱별 WER에 대한 정식 UAC Apply/Restore 각 최대 1회
- 종료 후 독립 원복 확인

실제시험이 시작된 뒤 실행 코드를 바꾸거나, 실패한 시험을 새 시험으로 다시 시작하지 마세요.

정차 상태에서 정상적으로 데이터를 기다리는 동작은 같은 시험의 준비 단계입니다. 다만 검증 실패나 기한 초과를 단순 대기라고 바꿔 숨기지 마세요.

실제 실패 시 기존 제동 우선 경로로 중단하고 정리·원복하세요. 무거운 로그 처리·압축·worker 정리가 제동보다 앞서지 않게 하세요.

필수 UAC와 도구 권한 외의 “관찰 준비가 됐는가”, “계속 진행할까” 같은 확인 질문은 하지 마세요.


## 8. 원본 기록과 판정

이번에는 실패가 발생한 검사에서 다음 자료가 빠지지 않도록 하세요.

- 설정한 depth 장착값
- 실제 비교한 행렬과 차이
- 영상·Ego·센서 snapshot의 frame 및 시간
- Actor/World 식별
- 첫 depth callback 및 실제 수신 원본
- 보정 전후 결과와 거부 사유
- 정지·재출발 판단에 사용한 RGB 신호 ROI와 색상 근거
- 지역 공간 판정과 관측 한계
- v5 요청·응답·proposal·apply·readback 연결 식별자
- 준비·보정·정상 제어·Abort·정리의 단계 구분

원본 depth 영상은 뒤 단계의 처리 실패 때문에 전부 사라지지 않도록 기존 기록 경로에서 보존하세요. 실제 생성되지 않은 자료는 만들거나 과거 Run 자료로 채우지 마세요.

실제 실행 코드는 실행 전 판본으로 고정해 보존하세요. 시험 후 수정이 필요하면 별도 post-actual 위치와 diff로 구분하고 실제 검증 완료로 표시하지 마세요.

최종 결과에는 아래 항목을 각각 판정하세요.

1. depth 실제 수신
2. 동일 프레임 장착 검증
3. 실제 정차 3프레임 보정
4. Ego 접근 및 센서 위험 기반 정지
5. 실제 RGB 녹색 확인
6. 실제 상류 지역 공간 근거
7. 원격 v5 재출발 명령과 적용·readback
8. 재출발 이동거리·최고속도·재정지
9. 정상 제어 기한 및 Abort 결과
10. Actor·World·Windows·WSL 원복

전체 자동 재출발 PASS는 실제 접근·위험 정지·조건 확인·원격 재출발·제한 이동·재정지와 필수 안전조건이 모두 충족된 경우에만 사용하세요.

깊이 보정만 성공했거나, 녹색을 못 본 채 안전하게 정지 유지한 경우에는 해당 부분의 성과와 전체 기능 미완료를 함께 보고하세요.

Abort readback 성공은 제동 명령 확인이며 일반적인 물리 제동거리 검증과 구분하세요.


## 9. 제출 방식과 보존

기존 범주별 분할 제출 방식을 유지하세요.

00_SUMMARY.zip
01_SOURCE.zip
02_RUNTIME_LOGS.zip
03_SENSOR_DATA_*.zip
04_DDS_CONTROL.zip
05_SCENARIO.zip
06_RECOVERY.zip
BUNDLE_INDEX.json
README.md
TABLE.md

각 ZIP은 가능하면 40MiB 이하로 분할하고, ZIP 및 파일별 SHA-256·CRC·원본 경로·자료 역할·누락 여부를 기록하세요.

시험 종료와 안전 정리·원복 이후에 압축하세요. 자료가 생성되지 않은 범주는 색인에 이유를 명시하고 허구의 실행 로그를 만들지 마세요.

새 결과는 resume-84/continuation-03 아래에 저장하되 이미 존재하면 덮어쓰지 말고 다음 사용 가능한 continuation 디렉터리를 사용하세요.

기존 R75·R78·R82·R83 성공 원본, R84 실패 원본, V1/V2 이력과 사용자의 미커밋 변경을 보존하세요.

Git commit/push, Notion 변경, 신규 모델 설치, 속도 상향, R85 개발은 하지 마세요.

최우선 목표는 문서 갱신이나 검사 개수 증가가 아니라,
사후 수정된 depth 취득 경로에서 시작해 실제 센서 근거로 원격 재출발·재정지까지 완성하는 것입니다.