## 2026-11-03 — R83 continuation-01: 실제 Ego 접근→센서 위험→원격 양보 정지 PASS

**R83_EGO_APPROACH_YIELD_PASS**. 새 Run `m4sr-live3-168e5806ed0641079afca30ee6a69456`, 실제1회·재시도0. **Ego 실제 전진1.532181m, 최고2.642472km/h(상한5), 양의 정상 적용83회; NPC25.242058m·최고9.963350km/h(상한10), junction188 전체차체 출구이탈 PASS.** 기존 R75/R78/R82 성공 및 앞선 R83 사전검사 NOT_PASSED는 보존한다.

**경계 원인·수정:** 이전 설계는 신호 기둥 위치를 사용해 실제 stop-waypoint보다6.442724m 하류였다. 기존 M3 저장 실제 조사(`signals-static.json`, Town02 0.9.16)의 road8/lane−1, XODR s16.7959918976·좌표(45.851856,210.793854)를 재사용. 이번 actual에서 신호466의 해당 차로·정지참조를 재조회해 XY오차0m, s오차1.78e−14m로 일치 확인했다. 옛 route 좌표로 old design15.858708668 < actual stop9.415985143 비교는 FALSE; 검사를 제거하지 않고 실제 배치를 수정했다. Ego는 같은 road8/−1에서 s10.38→3.38(7m 상류), 새 중심(45.853020,224.209839). 새 route 원점s.379999/좌표(45.853279,227.209839), 앞범퍼+센서여유progress5.700000, no-go15.415985 < actual stop16.415985 < junction28.000000. no-go는 실제 stop참조1m 상류. 초기 유효room9.715985m, 기존 설계 제동예산6.3m 유지·접근허용3.415985m. 기둥좌표·XODR도로s·route progress·차체앞끝을 구분했다.

**위험→정상 원격제동 인과:** `request-84 / frame116585 / sim270.508991294s`에서 신규 실제 RGB/Radar RISK, Ego GT0.545559m/s·센서0.530094m/s, NPC2.409082m/s. remote base0.6→target0·CONFLICT_RISK_STOP·원본 throttle0/brake1 → 동일한 CARLA 정상적용 → 다음frame116586 readback 일치. 그 다음frame에서 센서/GT≤.2m/s, 정지유지7.850000s·재출발0. 정지후 실제 앞끝route6.973266, 실제 stop참조여유9.442719m/no-go여유8.442719m/junction여유21.026734m. 위험발생시 **Ego 신호Red**였지만 이전부터 검증된 정지선 상류 접근만 허용했고 경계를 넘지 않았다. 원격 정지의 최초 latch는 CONFLICT_RISK_STOP이며 고정경계/적색신호/full-brake override를 RISK 성공으로 바꾸지 않았다. Ego junction진입0·신호경계위반0·충돌0.

**센서·통신:** GNSS/IMU/RGB/Radar callback 각246, 원본 RGB244개 해시 검증. 첫 실제추론1.506763s. 신규 RISK52프레임, 보수적인 센서 표면연속성2쌍(객체ID 확정 아님). 정상 request/Controller.step/consume/apply/다음frame readback **242/242**, ACK726. 원격proposal와 실제 적용값 전수일치·요청당step/consume1, source·4-origin·clock/binding 보존. UNKNOWN138은 CLEAR로 바꾸지 않음. GT는 배치/안전/독립평가 전용. NPC Green진입frame116525→충돌구역116602→road5/−1 전체차체이탈116743; 정상관측11.5simulation초.

**시간·종료:** cycle평균80.401261ms, 최대122.823808ms, .2초위반0·CYCLE_DEADLINE0. 정상 종료 제동35.604798ms; fault Abort 실제는 NOT_RUN으로 구분. 요청간격과 cycle는 별도이며 wall-clock20Hz PASS 아님. WSL/CARLA/SR/peer/core/인지worker/Apply/Restore 각1, 실제재시도0. runtime/core/worker/server/supervisor/holder/Apply/Restore 모두exit0·강제종료0, Context/IO 정리PASS. 동일World `14506341407422389608`, map load/reload0, ClearNoon14필드 적용·유지 및 초기settings/weather/view복원PASS. 초기/최종Actor111·신규0, 기존Actor보존. Windows 두규칙 Persistent/Active4/4 및 WER 초기부재 복원PASS. holder LF STOP exit0→즉시Running→독립Stopped, 소유프로세스/포트0.

**변경·검증:** 운영4파일(접근config/route, scenario_approach.load, scenario_approach_scene 실제 stop참조 검증·기록), 관련테스트2파일. 집중8개 첫실행PASS, 공식XSD PASS, 실제 SR parser PASS. 최초 오프라인 Map lane-validity tuple 접근 오류는 geometry-01.log에 보존하고 tuple index로 수정; 실제 실행/모델 변경 아님. 304source·22test·6helper 실행사본과 원본613파일 보존, 실행전후 hash동일·사후 운영수정0. Git commit/push·Notion·설치0, HEAD/기존미커밋/V1/과거V2본문 보존.

**한계:** 고정 교차로·저속·한 시도에서 접근→센서RISK정지만 제한 PASS. 제동거리 상한/실차안전, 자유공간/CLEAR, 객체ID, 자동재출발·Ego교차로통과·보행자/차선변경·M3/M5전체평가는 미검증. 6.3m는 이전 FOLLOW 감속 근거에 여유를 더한 설계예산이지 검증된 비상제동거리 보장이 아님. 이번 RISK→최종정지 이동0.004745m는 이 저속시뮬레이션의 샘플 기반 관측이며 일반성 주장 금지. **M4 INCOMPLETE**. 승인소진; 추가실행/R84 시작하지 않는다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-83/continuation-01/`의 FINAL_ASSESSMENT.json, boundary-comparison-offline.json, BOUNDARY_AND_CAUSALITY.md, ego-risk-stop-timeline.jsonl, sensor-risk-to-control.jsonl, npc-trajectory.jsonl, analysis-01/cycle-timing.json, preservation.json, package/INTEGRITY.json.

---

