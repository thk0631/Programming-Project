## 2026-11-03 — R83: 접근→위험 정지 구현, 실제 정지 경계 사전검사 차단

**R83_EGO_APPROACH_YIELD_NOT_PASSED / SAFETY_PRECHECK_BLOCKED_BEFORE_ACTORS**. 새 Run `m4sr-live3-20637a813efa4889b254b36de4bdf238` 단1회, 재시도0. **Ego/NPC 생성0, 실제 전진거리·최고속도 NOT_RUN, 양의 적용0, 정상 request/Controller.step/consume/apply/readback/ACK 각0, 신규 RISK·연속성0, NPC 통과·이동중 원격정지 NOT_RUN**. R82의 성공을 이번 결과로 세지 않는다.

**구현:** 명시적 `intersection_ego_approach_yield_v1`/v4 codec에서만 road8/−1 상류12m 배치·2.16km/h 목표(5km/h 상한)·검증된 교차로 진입전 구역 접근을 허용. UNKNOWN은 그대로이며 CLEAR/자유공간을 주장하지 않는다. 원격 단일 ScenarioCoreBridge의 신선한 RISK→target0/full-brake→정지 latch/재출발 차단과 정상 positive apply/readback, 독립 실제 차체·신호·경계 veto 연결. 기존 R75/v1·R78/v2·R82/v3 정차 scope와 .2초cycle/.2초Abort/.05초guard·단일tick 유지. R83 성공평가는 이동≥1m, 이동중 첫 정지원인 RISK, 정지≥1초, NPC 전체차체 출구이탈·신규위험/연속성·원복 모두 요구한다. 경계제동 후 RISK를 성공으로 바꾸지 않는다.

**설계 한계:** 6.3m는 R75 정상FOLLOW 감속 5.466827878m(2.364780104m/s에서 감속, 양의 throttle 포함)에 센서/주기/Abort/guard 여유를 더한 보수적 설계 예산이며 실측 비상 full-brake 최대제동거리 보장이 아니다. no-go progress15.858708668m는 지도 신호 위치/기하 junction보다1m 앞의 설계 경계, 실제 정지선으로 부르지 않는다. 실제 신호 stop-waypoint가 더 하류인지 필수 확인하도록 했다.

**실제 첫 차단:** RPC Town02/version0.9.16 PASS, World `17765585281450421339` 유지. 공식 SR의 지도/경로 확인 이후 `verify_stop_boundary`에서 `APPROACH_DESIGN_BOUNDARY_NOT_UPSTREAM_OF_ACTUAL_SIGNAL_STOP` 발생, Actor 생성·센서·DDS 개시 전 차단. 신호 Actor 조회는 성공했으나 **road8/−1 stop waypoint 없음인지, 실제 progress보다 설계경계가 하류였는지는 UNKNOWN**(실행본이 반환값 미보존). 이는 시간초과·인지실패가 아니다. WeatherGate 전 중단이므로 ClearNoon 적용/유지 NOT_VERIFIED; 복원PASS와 구분. 센서추론0, 인지모델 worker 초기화만1.

**검사/사후 보완:** 실행 전 Python 고유20개 최종PASS(9호출의 최초FAIL/ERROR 원본 보존), 공식 PowerShell함수9PASS, 공식XSD PASS; 실제 SR parser 완료 NOT_COMPLETED. 종료 후에만 stop-waypoint 전체 반환값·차로선택·투영거리·실패분기·lifecycle 기록을 추가, 관련3PASS(신규2). 경계/안전조건은 완화하지 않음. **실행 당시304source+21test+6helper**와 사후2source+1test 변경을 분리; 실제 재시험0.

**종료·원복:** WSL/CARLA/SR runtime/인지worker/Apply/Restore 각1. peer Context/core자식0, 정상제어0, CYCLE/Abort 실측 NOT_RUN. Runtime exit1 실패와 자원원복은 별개. 서버·인지worker·holder·Apply·Restore exit0, 강제종료0. 동일World, load/reload0, settings/weather/view 복원PASS, 초기/최종Actor111개 동일·신규0. Windows Persistent/Active4/4 및 WER 초기부재 원복PASS. holder STOP LF exit0, 즉시Running→독립Stopped, 관련프로세스/포트0. 승인소진, 추가실행금지.

기존 V1·V2본문·R75/R78/R80/R81/R82 actual·실패원본·미커밋과 HEAD `e905c75dc44f44325c549273e84308286c946217` 보존. Git commit/push·Notion·설치0. **M4 INCOMPLETE**, 원격 접근→정지 실제 성공 미확인. 다음 핵심은 신호466의 실제 stop-waypoint/road8 연결과 안전한 상류 no-go 위치 확정이며, 미기록값 추정·보호우회·자동 재시험 금지.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-83/`의 FINAL_ASSESSMENT.json, FIRST_ERROR.json, actual-timeline.json, test-summary.json, implementation-preactual.diff, implementation-postactual.diff, source-freeze-after-actual.json, preservation.json, package/INTEGRITY.json. actual 원본315파일과 실행/사후 소스판본을 통합ZIP으로 구분 제공한다.

---

