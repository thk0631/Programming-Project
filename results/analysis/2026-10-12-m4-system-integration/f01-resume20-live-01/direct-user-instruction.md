# 이번 사용자 지시의 실행 범위 요약 (원문 인용 아님)

최신 미커밋 코드로 Town02 road12/lane-1, s47..127 직선 약80m를 사용한다.
Ego1대 + 지정 walker1명만 교통 참여자로 생성하며 monitor/배경 교통은 생성하지 않는다.
목표20km/h, 25km/h는 기록 주의 기준. 횡단 상대 s44m, lateral -3.5→8.0m 단방향.
RGB/Radar 위험 정지 후 RGB 몸체 범위 + 현재 depth 전방 공간의 연속 근거로만 재출발한다.
같은 원격 core/Controller로 목적지 정지까지 연결한다. spectator는 Ego 추적, 센서 실장과 별개.
선택 remote_pedestrian_resume20_v1 / pedestrian_observed_resume_v1 / diagnostic_observe_v1.
60 simulation초 관찰, Q 또는 Ctrl+C는 기존 소유 정리 경로로 중지한다.
가상 충돌/차선/간격/속도 편차는 기록하며 그 이유만으로 조기 종료하지 않는다.
센서/통신/제어 무효 시 가속 금지, 제동과 가능한 진단 관찰을 유지한다.
정상/Abort .2초, guard .05초, 단일 SR tick/최종 적용, 2m 감독을 유지한다.
이번 에이전트 작업은 개발/오프라인 검증/새 실행 준비만 승인된다.
실제 단일 관찰 실행은 사용자가 이 새 Run의 명령을 직접 실행하고 OBSERVE 및 UAC Apply/Restore를 승인한 뒤 필수 gate를 통과할 때만 허용한다.
CARLA/WSL/SR 최대 각각1회, 재시도0. 과거 Run/소진 승인 재사용 금지.
Actor/World/settings/weather/spectator, 소유 프로세스, Windows 방화벽/WER 원복과 독립 readback을 기록한다.
WSL 전체 배포판 상태와 시험 소유 프로세스 종료는 별개이며 무관한 배포판을 강제 종료하지 않는다.
오프라인 PASS는 실제20km/h 인식/물리 정지/재출발 PASS가 아니며 전체 M4는 미완료다.
