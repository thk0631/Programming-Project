# 실제 기능 차단 및 종료 원인

## CONFIRMED — 실제 depth 자세 검증은 이번 Run에서 통과
514개 같은 프레임의 영상/Ego/센서 snapshot 비교 PASS. 최대 위치 오차0.000012802m. 이전 Run의 미기록 행렬이나 유일 원인은 소급 확정하지 않는다.

## CONFIRMED — 고정 바닥 참조와 관측 표면 불일치
restart_depth가 쓰는 floor=-ego.position.z는 월드 바닥 z=0 가정이다. 실제 ego z=.215105891m, 관측 근거리 평면의 ego상대 z는 약.00775~.00856m로 약.223m 차이. 기준 바닥 오차 최대.639465m, 실제 floor/volume0/600, 보정 통과 프레임0. 표면의 지면 의미는 독립 분류되지 않았으며 단순 높이 수정으로 자유공간을 주장하지 않는다.
저장 depth의 반사실적 floor0/.008 비교도 floor596/600·volume598/600만 통과하고 최대 잔차.437~.445m가 남는다. 경계 셀의 가림/물체/광선모델 원인은 추가 확인 필요. 계산 자료는 depth-ground-analysis.json, 정상 입력 대체0·새 추론0.

## 실제 중단 경계의 미완료
보정 거부를 즉시 Abort로 구분하지 않고 준비/정지 대기로 유지한 점은 요청한 실패 즉시중단 요건을 충족하지 못했다. 양의 throttle은 끝까지0이나 정상 준비 대기와 확정된 보정 거부의 종료 분기가 더 필요하다. 이를 안전 준비 성공으로 기록하지 않는다.

## CONFIRMED — 최종 중단은 관측 기록 용량
정상511주기 후 epoch512/frame115510에서 ASSOCIATION_RECORD_BUDGET_EXCEEDED. 기본256행과 stride2의 조합이 승인된1600요청보다 먼저 소진. 실제 오류 원문을 보존하고 R84 한도1664로 사후 수정·집중 검증. 안전 감시/관측 임계값 완화 없음, 실제 재실행 없음.

## 소유권 확인에 막힌 외부 중단 요청
기존 Signal-OwnedWsl이 WSL_COMMAND_IDENTITY_CHANGED로 차단해 SIGINT는 전송되지 않았다. 기록 writer의 sys.argv는 인터프리터를 제외하지만 consumer의 /proc/cmdline은 포함하는 구조 불일치 재현. 당시 실제 /proc 원문은 미보존이므로 해당 순간의 모든 인자까지 소급 확정하지 않는다. 전체argv 원본 기록으로 사후 수정했으며 strict consumer는 유지. 이 요청은 최종 종료 원인이 아니다.

## 기한과 종료
정상511주기 평균91.053ms/최대135.958ms, .2초 위반0. 최초 PREPARE legacy2초는2.038826초로 NOT_MET(기존 기능진단 준비 상한 사용), 첫RGB1.511017초. Abort 명령 다음frame확인14.499ms. peerexit1은 실패 종료이며 core/worker/serverexit0 및 자원 반납과 구분한다.
