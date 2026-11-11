# 원인과 판본 구분
1. 이전 지면 오류는 운영 producer에서 제거했다. 저장514장 최종 판본 재처리: floor600/600 모두, CALIBRATING2→CALIBRATED512, 기존110도 체적598/600으로 SPACE_UNKNOWN514. 이는 새로운 실제 보정 PASS가 아니다.
2. FOV115는 내부표본만 커버하고 체적 모서리는 u=-4.8566/644.8566이어서 제외. 최종120도 후보는 모서리 u25.596..614.404. 실제 새센서 확인 전에는 기하 후보일 뿐이다.
3. 이번 actual의 직접 원인 CONFIRMED: config/DepthCorridor는120도, _setup_depth blueprint는 하드코딩110도. actual depth-calibration-verified.json의 attributes.fov110과 실행 소스가 일치. frame114103 DEPTH_SYNC_CALIBRATION으로 첫 정상 요청 전에 Abort.
4. 실행 전 테스트는 factory attrs 대신120도 DepthFrame을 직접 만들어 전달 누락을 놓쳤다. 이는 테스트 범위 결함이며 runtime 검사 완화 이유가 아니다. 새 테스트는 실제 writer attrs→packet→실제 consumer로 연결한다. 실행 원본에 적용시120 !=110 FAIL, 사후 수정2PASS. actual 재실행0.
5. 실제 자원 시작 전 알림 파일 생성 누락, 다음 폴더명과 최초 claim attempt 불일치가 각1회 발생. 두 폴더 원본 보존. 둘 모두 claim/WSL/UAC/server0. 최종 별도폴더의 첫 승인 소비만 실제1회. guard삭제/실패 영수증 재사용 없음.
6. 기존 전체argv 기록은 이번 실행판본에 적용됐지만 실제 SIGINT는 미수행. 정상 peer 실패 종료와 core/worker/server 정상 종료, 자원 반납을 구분한다. 기록한도1664의 장기 actual은 첫 요청 이전 실패로 미검증.
