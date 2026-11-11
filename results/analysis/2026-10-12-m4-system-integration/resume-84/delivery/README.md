# R84 — PARTIAL / ACTUAL_NOT_READY

R83 성공과 기존 운영 소스 불변. 새로운 실제시험 0, WSL/UAC/DDS/CARLA 0, 실제 Run/승인 영수증 생성0. 실제 재출발 거리·속도·위험해소·녹색인지·제어시간·원복은 모두 NOT_RUN. R83 결과를 R84로 소급하지 않는다.

## 구현
src/autonomy/scenario_restart.py: 기본 실제 경로 비연결 오프라인 RestartConstraint와 CorridorEvidence. 기존 MotionTarget/Stamp/SignalEstimate/Controller 재사용. 위험 후 정지, 신규 연속 3프레임, RGB/Radar 출처와 .1초 유효성, 관측범위/가림/해소/자유공간, 실제 RGB SignalEstimate 녹색 조건을 요구. 기존 상위 정지 제약 보존, .3m/s 목표 제한, .5m 이동 후 정지, 재위험·출발 후 조건 상실·중복/역행시 영구 정지. 6.3m 기존 설계 여유 유지. 이 값들은 실제 검증된 R84 제동거리 또는 실행 권한이 아니다. 합성 근거를 신뢰 경계 밖에서 주입할 수 있으므로 actual authority는 항상 false, live 호출 없음.

## 차단점과 실제 코드 근거
- adapters/conflict_observations.py: _measure는 반사 표면만 제공. collect는 coverage false/UNKNOWN, free_space None. 빈 bbox/반사점은 비어 있는 공간 측정이 아님.
- scenario_conflict.py validate_packet: coverage/occlusion UNKNOWN, exit NOT_PROVEN, free_space None만 허용. v4에 재출발 자료를 넣는 것은 기존 계약 변경이며 이번에는 변경하지 않음.
- m3_follow.py SensorFollowControl.step: 신호 DISABLED_BY_SCENARIO; 관련 없음/UNKNOWN 생성. m3_signal.observe_signal은 재사용 가능하지만 road8 이동 Ego에서 신호466의 검증된 lamp ROI·시야·관측 연결이 필요. GT 신호 상태는 대체 불가.
- scenario_approach.ApproachConstraint의 stop_latch 및 check_reply.restart_allowed=false 유지. 실제 DDS/R83 성공 경로에 새 후보 연결하지 않음.

## 필요한 후속 구현(이번 미완료)
1. 승인된 상류 swept corridor에 대한 양의 관측범위·가림·공간 증거 생산기. sparse Radar/no detections만으로 구현할 수 없음. RGB 도로 투영/가시성 및 Radar support의 관측 한계·가림 모델을 먼저 입증해야 함. 객체 소실은 해소가 아님.
2. 기존 M3 신호 producer를 실제 센서 위치 기반 lamp ROI와 연결해 RGB 녹색 근거 확보.
3. 이 두 실제 producer가 준비된 이후 별도 typed request/reply 계약 및 원격 constraint/응답 검증/실행 profile 연결. 기존 v4 해제 금지.

## 집중검증
고유6개: 신규5 + 기존R83 실제codec/endpoint 대역1. 첫 실행3PASS/3ERROR(ObservationEvidence.coverage_complete 오기); 실제 필드 coverage_valid로 수정 후 동일6PASS, 최초 로그 보존. 합성조건의 양의 목표→기존Baseline Controller 양의 throttle 확인. 기존 v4 직렬화→endpoint→원격step→응답검증3주기, 요청당step1·RISK뒤영구정지 확인. 실제 DDS 참여자는 생성하지 않음. 새 재출발 DDS 연결/Actual/전체완료는 미검증이다.

## 보존
기존 운영파일 SHA 전수 동일. 추가파일2개(후보/테스트)뿐. 기존실패·성공·V1 보존, Git commit/push0. 실제 실행소스 없음; 이번 사본은 오프라인 판본으로 표시.
