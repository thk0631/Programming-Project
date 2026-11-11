# R85 continuation-02 — 오늘 마지막 단일 실제시험 종료

**R85_ACTUAL_NOT_PASSED_479_CYCLES_CYCLE_DEADLINE**. 실제 20km/h 가속·정속·위험 양보·재가속·교차로 통과는 완성하지 못했다. 정상 원격 연산/소비/적용480회, 다음 frame readback/END ACK 완료479회, 양의 최종 throttle0회, Ego 이동0m·최고0km/h. 사용자가 선택한 기존 junction76 좌회전 경로이며 직진 성공 주장이 아니다.

Run/Session `m4sr-live3-b350938b39074e1b9993b04701de7d69`. 오늘 승인 최대1회 소진, 자동재시도0,35km/h actual0. 준비목적이 아닌 실제 CARLA·WSL·SR·peer/core/인지worker를 각1회 사용했다. Git commit/push·Notion·새설치0.

| 실제 단계 | 결과 |
|---|---|
| Town02/기존 배치/ActorPreparation/ClearNoon·센서/DDS 준비 | PASS |
| 신호→codec→원격 core 연결 | 480요청 모두 유효, step/consume 각1회 |
| 정상 apply/readback/phase ACK | apply480 / readback479 / ACK1439(480 PARK+480 BEGIN+479 END) |
| Ego 20km/h·2초 정속 | NOT_RUN: 이동0m, 최고0km/h |
| 교차차량 release/횡단·위험 양보·재가속·통과 | NOT_RUN: release 선행조건 미충족 |
| 첫 실패 | request480/frame117303, apply 후 기존 SR tick/반환검증 구간 CYCLE_DEADLINE |
| Abort 제동 확인 | NOT_VERIFIED, BRAKE_CONFIRMATION_TIMEOUT; 직전 제동유지와 구분 |
| core/runtime 정상 종료 | FAIL: 각각 exit1 |
| 인지worker/CARLA 서버 종료 | exit0 / exit0, 강제종료false |
| 신규Actor/프로세스/포트 잔존 | 0 / 0 / 0 |
| 동일World·settings/weather/view 복원 | PASS, load/reload0 |
| Windows Apply/Restore·독립원복 | exit0 / exit0, RESTORED_READBACK_PASS |
| WSL | holder STOP/exit0, 직후Running→후속독립조회Stopped |

## 실제 시간과 관측

제어요청 frame116824~117303, 다음 반환117304. FOLLOW_ACTIVE 이후24.00000036sim초. 실제 요청 간격 평균323.417ms,최대489.599ms(480개 입력 준비를 포함한 479간격). phase계약의 PREPARE와 활성 CYCLE은 다르므로 요청 간격이0.2초를 넘는 것을 정상CYCLE 초과와 혼동하지 않는다.

요청생성→consume 평균13.563ms,p95 14.121ms,최대18.786ms. DDS publish→reply receive 평균5.770ms,최대10.607ms. core compute 평균3.153ms,최대9.772ms. 완료479주기 평균73.823ms,최대90.722ms. 마지막 tick+반환검증1.231811초에서0.2초 위반1회. 서로 다른 프로세스 monotonic 절댓값을 빼지 않았다.

실제 RGB 제어요청 RED268/GREEN200/YELLOW12. 녹색200개에도 전체차체 연결0/occluded=true라 출발차단. 실제 녹색 첫request269도 저장wire 재생에서 동일한 공간조건 정지가 나왔다. 신호색을 강제로 변경하거나 가림을 무시하지 않았다. 세부 원인 및 UNKNOWN은 ROOT_CAUSE.md, 개별480요청 시간·판정은 trial-01/request-timing.json.

## 구현과 집중 검증

기존 신호 wrapper 수정 유지. 실제3m 경로 prefix에 맞춰 정적 초기 segment12를 core와 depth경로 생산기에 일치시켰다(동적 GT가 아니라 고정 map/spawn 탐색초깃값). R85진입 전 RGB RED/UNKNOWN 정지 요구도 유지. 수정4파일은 changed-files.json/implementation.diff, 실행 판본319소스와198테스트는 trial-01/pre-execution-snapshot, helper6개는 실행준비폴더 및 사본에 있다. 후속 운영수정0.

실행 전 관련unittest12PASS·실제RED/합성GREEN/UNKNOWN/STALE/출처오류 리허설5분기PASS. 실행 후 실제wire3개 재생PASS·직접 관련 Abort계약2PASS. unittest 고유14/실행14/중복0이며 리허설 분기와 합산하지 않는다. 최초리허설 오류와 fixture 보정 로그는 그대로 보존했다. 대역PASS를 실제주행PASS로 확대하지 않는다.

## 자료와 판본

assessment.json, ROOT_CAUSE.md, NEXT_ACTION.md, test-summary.json, preservation.json, source-manifest-final.json, implementation.diff. 실제원본은 `results/m4/m4sr-live3-b350938b39074e1b9993b04701de7d69` 및 `-checks`, `-server`에 있다. 실제 당시 code/helper snapshot을 현재 파일로 대체하지 않는다. 기존 R75/R78/R82/R83/R84 성공과 R85이전실패 원본·V1·V2기록 보존, M4 INCOMPLETE.

제출은 delivery/00_SUMMARY~06_RECOVERY 범주별 ZIP과 BUNDLE_INDEX.json. 각 ZIP 목표40MiB 이하; 단일원본40MiB초과인 front-observations.jsonl은 독립ZIP 예외. 원본이미지 재인코딩·삭제없음, CRC/memberSHA/원본집합 검증. 로컬경로 제공이며 채팅 업로드 완료를 뜻하지 않는다. 모든 제어·안전정리·원복 후 압축했다.
