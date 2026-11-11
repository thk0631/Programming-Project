# M4 재개62 — LIVE3_ACTUAL_PARTIAL_OR_FAILED / 0 of 3

**실제 CARLA 서버와 ROS2 peer/core 및 HELLO→READY까지 진행했지만, 첫 신규 RGB 준비 중 PREPARE_DEADLINE으로 중단됐다. 정상 원격 제어주기 0/3·미수행3/3. 실제 3주기 통합 PASS가 아니다.**

Run/Session `m4sr-live3-580f949a847c44f5aa3d63d29b79a4e2` / approval `m4-live3-580f949a847c44f5aa3d63d29b79a4e2`. 2026-10-29 KST, 새 사용자 지시와 이번 관찰준비 답변. 운영283파일 재개61과 동일, 기존승인 재사용0, 재시도0.

## 실제 결과

| 항목 | 실제 근거·판정 |
|---|---|
| 서버 | 1회, PID35560, exit0 / supervisor PID36380 exit0. 충돌 이벤트0·새dmp0 관측. 근본 충돌원인 해결 주장은 아님 |
| 진입 | 새 invoke_m4_live3_preparation → 승인/manifest → Launcher PlanOnly PASS **WSL/UAC 이전**. C138,107,715,584bytes·D260,512,157,696bytes, 관측22:22:08KST. 최종reserve검사도유지 |
| 환경 | WSL 신규1·기존주소172.29.80.1/20↔172.29.86.81/20·nat·Plan/import-only PASS |
| ROS2 | SR PID490의 peer Context1·core PID577 Context1. Fast DDS 실제 graph와 HELLO→READY PASS. 원격 정상요청은0 |
| 정상주기 | step/consume/apply/readback/ACK/END **각0**. 0.2초 정상주기 시간·request/reply RTT NOT_RUN |
| 센서 | GNSS/IMU/RGB/Radar 각callback2, frame85232~85233. 최초RGB85233 실제 MODEL_PREDICT 시작, 결과반환0, 유효LeadSelection 미완료 |
| 물리준비 | ActorPreparation frame85205→85231, 약1.30 simulation초; 85211부터1초 안정유지 PASS |
| 준비명령 | 기록된제동apply29·readback28, 모두throttle0/brake1. 마지막확인85232명령→85233 readback0/1. 정상3주기 집계와 구분 |
| Abort제동 | **NOT_VERIFIED / BRAKE_CONFIRMATION_TIMEOUT**. 마지막준비제동readback을 Abort후확인으로 대체하지않음 |
| 정리 | peer/core IO/Context PASS, core STOP LF/exit0; RF-DETR PID530은기존fail-fast정책으로kill/exit-9 → 정상종료FAIL |
| World | A~E WorldID2099935611538092694 동일Town02, load/reload0, 신규Actor잔존0, settings/weather/view복원PASS |
| Windows/WSL | Apply1/Restore1 exit0, 독립readbackPASS. holderSTOP LF/exit0; 초기Stopped→종료직후Running→Windows독립최종Stopped. 소유PID/관련포트잔존0 |

## 최초 원인과 시간

CONFIRMED: `scenario_session.py:_start_sensors`가 `startup_prepare()`의 기존2초 기한을 시작한 후 센서 준비를 수행한다. frame85233 최초 추론대기 중 guard가 PREPARE_DEADLINE을 발생시켰다. peer의 fault시각 373.208855009s는 같은 SR 프로세스 추론요청시작 후 **1.657745s**, 추론 자체2초deadline보다 **0.342255s 이르다**. RF-DETR 자체2초timeout 또는 새모델성능FAIL로 분류하지 않는다.

peer 단일시계 HELLO publish→READY receive **6.320ms**; 정상제어요청RTT와 다르다. 원격step0·consume0이며 서로다른프로세스시계 차이를 네트워크지연으로 계산하지않았다.

Abort의0.2초 제동확인deadline은373.408855009s. 인지worker close가Abort후 0.192312s에반환됐으며 그후제동확인은실패했다. 정확한최초phase시작/절대기한/event전체는원본에저장되지않아 NOT_VERIFIED로남긴다. 인지지연원인·만약중단하지않았을때추론완료시간·제동지연전체기여도는미확정이다. 정상frame카운터28은준비명령행이며실제정상Live3주기28개가아니다.

다음 최소작업 하나: **오프라인에서 초기PREPARE 예산 시작경계와 인지실패→제동확인→worker정리의 우선순위를 원본과 코드로 검토**한다. 관련파일 scenario_session.py(_start_sensors/step/_begin_stop), scenario_phase.py(startup_prepare/제동기한), scenario_detector_process.py(요청실패/close). 임계값연장·추론재실행·같은승인재시도는이번에하지않았다.

## 원본·보존

새 실제원본: `results/m4/m4sr-live3-580f949a847c44f5aa3d63d29b79a4e2/`(sensors RGB/radar/commands/actuation, worker, ros2-core, weather, world복원), `...-checks/`(supervisor/runtime/lease/종료), `...-server/`(실제시작/서버로그/exit). 실행별helper6개의출처·SHA와새binding diff는이폴더 helper-manifest.json/helper-binding.diff. 원래run59helper는수정하지않음. 런타임phase전체trace가없는부분은재생성하지않음.

assessment.json / timing-derived.json / sensor-and-control-derived.json / execution-final.json / preservation.json / evidence-manifest.json을참조한다. 기존56C7/58offline/59차단/61offline이력보존. **M4 INCOMPLETE**, 정상FOLLOW미검증·실제센서3주기제동통합NOT_PASSED. 소스·모델·안전기준변경0·추가실행0·설치/Git/Notion0. 원본마지막RGB는손실없는zlib원본으로보존했으며성공장면으로표현하지않는다.
