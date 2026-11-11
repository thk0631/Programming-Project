# R84 continuation-02 — 근거리 depth 관측부터 실제 원격 재출발까지 완성

## 0. 작업 목표와 기준

이번 작업은 R84의 남은 기능을 구현하는 후속 작업이다. 센서 보완 제안이나 재출발 조건 검사만 작성하고 종료하지 않는다. **근거리 거리센서 → 공간 증거 생산 → RGB 녹색 → 새 DDS 계약 → 원격 Controller → 실제 제한 재출발**을 하나의 작업으로 연결한다.

현재 기준:
- R83 continuation-01의 실제 접근·센서 위험 정지 성공은 보존한다.
- R84 최초: 오프라인 RestartConstraint 후보만 구현, 실제 미연결.
- R84 continuation-01: RGB/Radar 시야·장애점 생산기와 RGB 신호 관측, FrontPipeline 선택 연결 구현. 실제시험/승인 소진/Run 생성 모두 0.
- 저장 R83 재처리 242프레임: RED 241, UNKNOWN 1, GREEN 0, 자유공간 확인 0.
- 양의 재출발 DDS 경로 및 실제 재출발은 아직 미완료다.

먼저 AGENTS.md, 최신 HANDOFF V2, resume-84/continuation-01/README.md와 현재 미커밋 상태를 확인한다. 이미 수행된 후속 작업이 있으면 그 결과를 재사용하고 중복 실행하지 않는다. R83 전체 이력 재감사나 무관한 회귀 반복은 하지 않는다.

이 문서는 실행 승인을 만들어 내는 영수증이 아니다. 사용자가 함께 보내는 **본문의 직접 승인**과 실제 도구/UAC 권한을 따른다. 코드와 실제 시험은 아래의 범위에 한정한다.

## 1. 변경 전 기준 보존 및 이번 설계 변경의 의미

수정 대상 원본·해시, 현재 HEAD/미커밋 목록, 기존 센서 설정과 계약을 before/에 보존한다. 과거 PASS/FAIL/UNKNOWN 및 실제 실행 당시 소스를 수정하지 않는다.

짧은 DESIGN_CHANGE.md에 다음을 먼저 고정한다.
1. 기존 RGB/Radar는 유지한다. 기존 센서 사양을 몰래 덮어쓰지 않는다.
2. **R84 프로필에 CARLA 기본 `sensor.camera.depth` 1대만 추가**한다. 물리 장비 구입, 설치, 새 모델/가중치 다운로드, stereo 구현은 이번 범위가 아니다.
3. 기존 stop-only/v4/R83 동작을 유지하고, R84에만 별도 프로필·schema 버전으로 제한 재출발을 연결한다.
4. depth로 확인하는 것은 **정지선 상류의 한정된 이동 구간**이다. `LOCAL_CORRIDOR_CLEAR`는 교차로 전체 CLEAR, 교차차량의 객체 신원 확정, 가림 너머 전체 안전의 증명이 아니다.
5. 기존 전역 conflict `UNKNOWN`을 `CLEAR` 또는 `RESOLVED`로 바꾸지 않는다. R84에서는 별도 지역 공간 증거·RGB 녹색·상류 경계를 모두 만족할 때만 지역 이동 권한을 부여한다. 현재의 유효한 RISK는 재출발에 우선하는 정지 사유다.
6. R83의 Abort/fault latch는 절대로 해제하지 않는다. 새 R84의 정상 양보 상태만 증거에 따라 한 번 해제할 수 있도록 구분한다.

이 구분은 기존 후보가 요구한 포괄적 `risk_resolved=True`를 근거 없이 채우는 것을 막기 위한 명시적 계약 변경이다. 실제 교차로 위험 전체가 해소됐다고 보고하지 않는다.

## 2. 센서 배치: 추측이 아니라 계산한 후보에서 출발

확인한 기존 배치에서 필요한 바닥 구간은 Ego 원점 기준 x=2.45~4.45m, y=±1.25m이다. 기존 수평 RGB의 바닥 가시 시작은 약5.44m, Radar는 약14.15m다. 이는 모든 장애물이 보이지 않는다는 뜻이 아니라 이 구간의 바닥·빈 공간을 확인할 수 없다는 뜻이다.

`04_DEPTH_GEOMETRY_CANDIDATE.json`은 다음 **미검증 초기 후보**의 평면 바닥 투영 결과다.
- blueprint: sensor.camera.depth (UE5 wide_angle_lens 기능을 가정하지 말 것)
- Ego 기준 위치 (x,y,z)=(2.35,0,1.60)m
- CARLA pitch=-55°, yaw=0°, roll=0°
- 640×480, 수평 FOV110°
- 기존 0.05s 시뮬레이션 frame과 동기 취득

기존 보정의 바닥 z=-0.215377569m를 사용한 핀홀 계산에서는 x2.45~4.45m, y±1.50m의 4,941표본이 화면 안이다. x9.25m까지 확장한 바닥 계산도 포함했다. 이것은 실제 차체 가림·depth 측정·전체 3D 공간 확인 PASS가 아니다.

최신 실제 Ego bbox/센서 외부파라미터와 3D 변환으로 다시 확인한다. 같은 depth 한 대의 높이·pitch·FOV·해상도는 코드 동결 전 조정할 수 있다. 목적은 앞범퍼 직전부터 이동 거리 및 정지 여유까지 전폭을 보는 것이다. 전방 RGB를 아래로 돌려 신호등 시야를 잃지 않는다.

화각을 픽셀 중심과 연속 frustum 경계 중 무엇으로 계산하는지 일관되게 기록한다. 카메라 pitch/roll·렌즈 왜곡·Ego 자체 가림을 확인한다. 옛 yaw-only RGB 생산기에 하향 depth를 억지로 끼우지 않는다. 새 센서의 회전/보정은 독립적으로 처리한다.

## 3. raw depth 취득·거리 복원·동기 연결

CARLA 0.9.16 공식 센서 문서 및 현지 버전 구현을 따른다.
- raw_data는 BGRA다. R/G/B를 넓은 정수형으로 변환한 뒤
  depth_m = 1000 * (R + 256*G + 65536*B) / 16777215
  로 복원한다. uint8 연산 overflow, B/R 뒤바꿈, 0~255 표시 영상의 거리 오용을 금지한다.
- raw packed depth를 보존한다. 시각화용 grayscale/log-depth는 별도 파생물이다.
- 해당 버전 depth의 광축 깊이와 광선 유클리드 거리 정의를 확인하고, 알려진 평면의 중앙·화면 가장자리 검사를 통해 역투영을 검증한다. 단순히 픽셀 광선을 단위벡터로 정규화해 무조건 곱하지 않는다.
- 센서 ID, parent Ego, frame, simulation timestamp, 실제 보정/변환을 유지한다. 동적 actor bbox/위치/semantic label/맵 occupancy를 공간 관측의 대체 입력으로 사용하지 않는다.

기존 센서 생성·lease·callback·정리 소유권에 추가한다. profile/manifest/approval/sensor count 검증에서 새 depth를 명시적으로 허용하고 기존 프로필은 불변으로 둔다.

RGB·Radar·depth·센서 EgoEstimate는 원래 취득 frame 기준으로 맞춘다. GPU 카메라의 도착 지연을 고려해 bounded buffer로 조립하되 과거 depth를 현재 frame으로 재표기하지 않는다. callback 안에서 대기/RPC/압축을 하지 않는다. 새로운 tick 소유자를 만들지 않는다.

초기 취득 확인은 정차·제동을 유지하는 PREPARE 단계에서 수행한다. 녹색을 기다리는 전체 시간을 한 개 CYCLE의 0.2초 안에 넣지 않는다. 정상 CYCLE·Abort 기한은 유지한다.

## 4. 공간 증거 생산기: 필요한 구간만, 실제 양의 관측으로

새 depth 경로는 `CLEAR / OCCUPIED / UNKNOWN`을 구역별로 구분한다.

- Ego의 계획된 전진 swept footprint와 횡방향 여유를 설정하고, 추가 제어 지연·정지 여유를 포함한 영역을 depth 관측으로 확인한다.
- 기존 6.3m는 경계용 설계 reserve이지 실측 일반 최대 제동거리나 depth 관측 증명이 아니다. 경계 reserve는 유지한다. 장애물에 대해 실제 관측한 거리 안에서 멈출 수 있는 저속 범위를 별도로 설명한다.
- depth에서 관측된 바닥과 높이 차이를 사용하고, 지도의 road plane은 기대 기하/보정으로만 사용한다. 지도에 도로가 존재한다는 이유로 CLEAR를 만들지 않는다.
- 셀별 유효 return·바닥 지지·장애 표면·가림을 기록한다. 필요한 영역이 영상 밖, invalid/max-range, 자체 차체 가림, 미관측이면 UNKNOWN이다.
- 희소 81개 점 또는 전체 평균 바닥 비율만으로 영역 전체를 CLEAR로 선언하지 않는다. 선언한 해상도에서 셀별 지지와 장애 검사를 수행하고, 미확인 셀을 보간해 없애지 않는다.
- nearer return, 바닥보다 높은 물체, 과도한 경사/단차, 가림으로 보이지 않는 셀을 구별한다. 가능한 장애물 크기·높이·거리 오차·셀 해상도의 제한을 수치로 기록한다. 임의 크기 모든 장애물 안전을 주장하지 않는다.
- 기존 Radar의 양의 장애물 근거 및 현재 유효한 conflict RISK는 depth CLEAR보다 우선한다.
- 매 요청의 새 depth와 RGB 근거를 사용하며 3개 서로 다른 신규 측정 frame에서 조건이 유지돼야 해제한다. detector stride2 재사용을 새 측정으로 세지 않는다.

현재 `CorridorEvidence`에는 RGB/Radar origin만 있다. 새 depth origin/보정/구역/유효기간을 가진 별도 typed proof를 구현하고 실제 depth가 없으면 양의 재출발을 허용하지 않는다. 임의 bool `coverage_complete=True` 주입만으로 통과되는 live 경로를 만들지 않는다.

## 5. 녹색신호와 완료 시점까지 연결

기존 M3 observe_signal을 재사용한다. road8/-1에 해당하는 OpenDRIVE 신호466의 정적 등화함 좌표를 새 Run에서 확인한다. 과거 actor ID32를 재사용하지 않는다. 정적 위치 확인과 동적 신호 색 인식을 구분한다.

녹색 결정은 실제 RGB 픽셀/ROI/기존 색 판독 결과에서 나온다. GT 신호 색은 별도 안전 veto·평가만 가능하며 녹색 인지의 대체 근거가 아니다. 다른 방향 신호, ROI 밖 픽셀, 적색/황색 혼재, 만료 관측은 거부한다. 새 녹색 관측 3프레임 근거와 crop/판독 수치를 보존한다.

R83 저장영상의 GREEN0은 당시 적색이었다는 재처리 결과다. 기존 영상에 녹색이 없다는 이유로 녹색 코드 연결을 중단하거나 픽셀을 바꿔 actual PASS로 삼지 않는다. 합성 녹색은 오프라인 검사로만 사용한다.

특히 다음 종료 문제를 반드시 함께 고친다.
- NPC 출구 이탈 + RISK 수 확보 시 종료하는 기존 R83 성공 조건을 R84의 최종 종료 조건으로 재사용하지 않는다.
- NPC가 통과한 뒤에도 Ego를 제동 유지하며 단일 SR tick으로 자연 신호주기를 진행하고 RGB 녹색/공간 근거를 기다린다.
- 신호를 녹색으로 강제 고정하거나 수명 기한을 반복 리셋하지 않는다.
- NPC 통과 40초 평가와 Ego 녹색 대기는 별도 구간이다. 완료한 NPC의 평가 시간을 WAIT_GREEN 동안 계속 늘려 거짓 실패를 만들지 않는다.

## 6. 원격 상태·DDS·적용 경로를 이번 작업에서 완성

새 schema/profile 이름은 현지 충돌 없는 값으로 고정하고 다음 경로를 모두 연결한다.

actual depth/RGB/Radar → FrontPipeline/지역 공간·신호 생산기 → typed DDS 요청 → 원격 상태판단 → 기존 Controller.step 1회 → typed 응답 검증 → 단일 SR 적용 → 다음 frame readback

권장 정상 상태:
APPROACH → YIELD_HOLD → WAIT_LOCAL_CLEAR_AND_GREEN → RESTART_LIMITED → FINAL_HOLD.

R84 정상 양보 latch와 Abort/통신고장/무효권한/경계위반의 hard fault latch를 분리한다. hard fault 후 자동 복구는 금지한다.

실제 소스에서 확인한 누락 지점을 빠뜨리지 말 것:
- R83 `ApproachConstraint.stop_latch` 및 check_reply의 restart_allowed=false
- `SensorFollowControl.step`의 DISABLED_BY_SCENARIO 신호와 stop-only target admission
- `scenario_approach.allow_target`의 정확한 타입 기반 허용
- `RestartConstraint`의 actual_authority=false 표시, `risk=='RESOLVED'` 전제, 0.5m terminal 조건
- 새 센서가 없는 CorridorEvidence, request/reply codec/검증, profile whitelist, manifest/authority, 최종 evaluator/종료 조건

기존 v4의 latch를 전역 제거하거나 임의 target을 모두 허용하지 않는다. R84 전용 상태·검증자에서 증거로 허용된 한 번의 해제만 수행한다. 이전 0속도 target을 그대로 재출발 제약에 다시 넣어 영원히 정지하는 구성도 피한다. 매 요청 fresh base target에 현재 신호·공간·위험 제약을 합성하고 Controller는 한 번만 계산한다.

전역 conflict UNKNOWN은 그대로 보존한다. 새 지역 이동 권한은 확인된 상류 swept corridor 내부에만 유효하다. 이것을 교차로 진입/전역 위험 해소 권한으로 확대하지 않는다. 새 RISK나 센서/녹색/공간 조건 상실 시 제동하고 이번 시험에서는 재출발을 반복하지 않는다.

## 7. 집중 검증 및 한 번의 실제시험 구성

분석만 하고 끝내지 말고 최소한 다음을 구현·확인한 뒤 실행물을 동결한다.
- raw depth decode와 3D 투영: 중앙/가장자리 평면, byte order, 단위, mount 회전
- 빈 바닥/장애물/가림/영상 밖/invalid/오래된 frame의 구별
- 서로 다른 3프레임만 해제 근거로 사용
- 적색/황색/UNKNOWN, 현재 RISK, hard fault, 범위 밖이면 재출발 거부
- 실제 새 codec→원격 endpoint→Controller→reply→적용 대역까지 양의 재출발과 종료 정지 연결
- R83 v4/R75 기존 성공 경로 불변의 직접 영향 검사
- 새 depth 소유권과 종료 정리, R84 완료조건이 R83 조기 종료에 걸리지 않음

8 PASS·242 저장재생 등 이미 확보한 결과는 재사용한다. 무관한 전체 회귀를 반복하지 않는다. 미측정 depth를 옛 R83 영상에서 생성했다고 하지 않는다.

실제시험은 **한 Run의 연속 단계**로 구성한다.
A. 정차·full brake 상태에서 새 depth callback/거리/보정/자체가림/현재 등화함 매핑 확인.
B. 검증된 R83 접근 구조로 짧게 접근하고 실제 신규 RISK로 정지.
C. NPC가 기존 경로로 정상 이탈한 뒤에도 tick·센서·원격 제어를 계속하며 정차 유지.
D. 현재 RISK 없음 + 유효한 지역 depth 공간 증거 + RGB GREEN 3프레임 + 상류 경계/권한을 모두 만족하면 원격 Controller로 한 번만 재출발.
E. 목표 0.5m 전진 뒤 정상 정지. 총 재출발 이동은 2m 이하이고 실제 정지 참조·설계 경계 모두 넘지 않는다. 정상 최종 제동/원복을 수행한다.

실제 negative obstacle 시험을 별도로 하지 않았다면 그 사실은 남긴다. 이번 승인에 없는 임의 NPC/보행자/대형 장비를 추가해 범위를 넓히지 않는다.

## 8. 승인 범위와 예산

사용자의 동봉 승인 본문을 받은 경우 다음 범위로 구현 및 조건부 실제시험까지 이어간다.

- R84 continuation-02 신규 Run/Session의 실제시험 최대1회, 자동 재시도0.
- Town02/ClearNoon, junction188, Ego1대·기존 교차차량1대, 기존 센서 + 근거리 depth1대.
- Ego 전체 최고3km/h; 접근 목표는 기존0.6m/s 이하. 재출발 목표0.3m/s 이하, 목표거리0.5m, 총 전진2m 이하. NPC 최고10km/h.
- 교차로 내부 진입, 자동 재출발 반복, 보행자/차선변경 개발 금지.
- 총 정상 요청 최대1600개, 제어 구간 최대80초 simulation time. NPC 횡단 자체는 기존40초 이내. 이 증가는 자연 녹색 대기 구간을 확보하기 위한 R84 별도 예산이며 개별 주기 기한 완화가 아니다.
- 기존 전체 실행600초 wall time와 정리20초 예약은 유지하고 더 이른 상한이 우선한다. 시작 전에 기존 자연 신호주기·서버 기동 이후 상태를 확인해 이 한도 안에 완료 가능한지 계산한다. 기한 무제한/반복 초기화 금지.
- SR BEGIN 이전→END ACK 소비0.2초, 최초 local Abort→제동 확인0.2초, 독립 guard0.05초 유지.
- 센서 .1초 유효성 및 기존 frame/source/time 기준 유지. simulation time과 wall time을 혼용하지 않는다.
- WSL 신규 기동·CARLA 서버·ScenarioRunner 각각 최대1회, ROS2 peer/core·인지 worker 각각1개, 정식 UAC Apply/Restore 각각 최대1회.
- 기존 방화벽·앱별 WER의 승인된 제한 적용/원복 외 설치·시스템 변경 금지. 신호 상태/주기 강제 변경 금지.
- 기존 startup/function profile과 세션 고정 수명 재사용. outstanding1, 요청당 step/consume 최대1, 단일 SR tick/적용 소유권, Abort 이후 신규 정상 계산/적용 차단 유지.
- Git commit/push 및 Notion 변경 금지.

실제시험 예산은 미사용이라고 새로 추정하지 말고 현지 영수증을 확인한다. 이미 이번 후속시험이 실행됐으면 중복하지 않는다.

## 9. 작업을 불필요하게 끊지 않는 원칙

- 'depth가 필요하다'는 보고만 하고 끝내지 않는다. depth 추가와 profile/계약/원격 연결 구현이 이번에 명시적으로 포함되어 있다.
- 실제 연결 부품이 없다는 것은 구현해야 할 항목이지 오프라인 코딩 전체를 중단할 외부 승인 부족 사유가 아니다.
- 가속은 실측 근거가 준비된 뒤에만 허용하되, 녹색/depth 현장 자료는 위 정차 상태의 실제 단계에서 취득할 수 있다. 아직 실제 depth 자료가 없다는 이유로 센서 취득 단계 자체를 금지하는 순환 차단을 만들지 않는다.
- 실제 실행 전 파일/형식/테스트 연결 오류는 같은 작업에서 최소 수정·집중 검증하고 계속한다. 운영 코드 동결 후 실제 세션 중 임의 hot edit는 하지 않는다. 실제 안전 실패로 끝난 Run은 복구 후 보존하고 새 actual을 자동 반복하지 않는다.
- 필수 UAC/도구 권한만 정상 요청한다. 관찰 준비/이미 승인된 진행 여부는 다시 묻지 않는다.
- 실제 준비/실행 동안 별도 Python 분석·수집·압축 작업을 병행하지 않는다.

외부 제약이 정말 남으면 구현한 연결과 실제 막힌 값·원인을 구체적으로 보고한다. 근거 없는 CLEAR·GREEN·재출발 성공으로 채우지 않는다.

## 10. 완료 판정과 증거 제출

전체 성공은 다음 연쇄를 실제 새 Run에서 확인해야 한다.
1. Ego 접근 후 실제 센서 RISK로 정지.
2. NPC junction 진입·통과·전체 이탈은 별도 평가로 확인.
3. 현재의 지역 depth 거리/바닥·장애·가림 근거와 RGB 녹색으로 한정 재출발 허용.
4. 새 DDS 요청/원격 constraint/Controller proposal/정상 consume/양의 적용/readback 일치.
5. 0.5m 이상~2m 이하의 실제 재출발 및 경계 상류 재정지.
6. 충돌·신호 위반·0.2초 위반0, 종료/Actor·World·Windows·WSL 원복 PASS.

보고는 `LIMITED_LOCAL_DEPTH_RGB_RESTART` 범위로 명시한다. 전역 CLEAR·객체 신원 확정·교차로 전체 통과·일반 주행 안전성은 미검증이다. 시뮬레이터의 이상적인 depth에서 성공해도 실제 하드웨어 성능으로 확대하지 않는다.

제출물은 범주별 00_SUMMARY / 01_SOURCE / 02_RUNTIME_LOGS / 03_SENSOR_DATA / 04_DDS_CONTROL / 05_SCENARIO / 06_RECOVERY ZIP과 BUNDLE_INDEX.json, README/TABLE이다. 각 ZIP 가능하면40MiB 이하, raw 바이트/CRC/SHA256 검증 및 누락 명시.

실행 당시 source/helper/config/profile·센서 보정·depth raw·RGB 신호 crop·셀별 공간 판정·새 DDS 증거·정지/해제 상태전이·적용/readback·정지 여유·원복을 포함한다. 옛 R83 자료는 참조 경로·원본 해시로 연결하고 특별히 이번 분석에 필요하지 않은 수백MB 원본을 매번 재압축/재업로드하지 않아도 된다. 원본 삭제는 금지한다.

최종 첫 문장은 실제 depth 관측, RGB 녹색, 원격 재출발, 이동거리, 원복이 각각 어디까지 완료됐는지 답한다. 구현 완료와 actual 미실행을 구별한다.
