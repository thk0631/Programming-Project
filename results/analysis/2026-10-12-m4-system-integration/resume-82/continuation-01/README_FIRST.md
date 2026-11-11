## 2026-11-03 — R82 continuation-01: 실제 교차로 전체 통과·센서 위험→원격 정지 제한 actual PASS

**INTERSECTION_CROSSING_REMOTE_STOP_LIMITED_ACTUAL_PASS**. 새 Run `m4sr-live3-0c842c46f8b143a084f90d36ba054801`, 실제 단1회·자동재시도0. 기존 Town02 junction188, NPC road4/lane−1→connection199/lane−1→road5/lane−1, Ego road8/lane−1 정차 배치를 유지했다. 기존 R82 사후 `signal=proof` 기록 수정과 실제 callback+LifecycleJournal 1PASS를 재사용했다. 현재 운영소스300개·테스트19개가 사후 manifest와 동일하여 **운영변경0·시험 재실행0**. 새 승인·Run/helper6·실행소스 사본으로 실행; 이전 실패나 승인예산은 재사용하지 않았다.

**이동 실측:** NPC 수평이동 최종 **25.242058m**, 최고 **9.963350km/h**(상한10). frame111756 Green·잔여8.3500005초에서 기록/정수해제 성공→공식 SR SpeedAction RUNNING→실제 throttle/속도→0.1m 이동111770→Green junction 진입 **111780**→충돌구역 **111857**→전체차체 출구차로 road5/−1 이탈 **111998**. 이탈 때 rear_s25.581707m > exit_s24.500001m+1m. 종료 판정시 이동25.034279m·이동관측11.4simulation초, 정리 전 최종25.242058m·11.5초. GT는 경로/배치/안전/독립이동평가 전용이며 센서 RISK나 remote 입력을 합성하지 않았다. Ego 수평이동0m, 최소 bbox간격10.274041m, 충돌0.

**센서→원격 정지:** GNSS/IMU/RGB/Radar callback 각 **246**, raw RGB **244**프레임(손실없는 BGRA/zlib 해시 전수일치), 첫 실제추론 **1.492854초**. 신규 실제 RISK **45프레임**(111860~111946 짝수 및111950), 원격에서 이전 받은 센서와 재검증한 tentative 표면 연속성 **12쌍**, 모두 junction진입 이후. UNKNOWN152개 요청과 측정재사용121개 요청은 별도이며 재사용을 신규 RISK로 세지 않았다. 정상 request/Controller.step/consume/CARLA apply/다음frame readback **각242/242**, ACK **726**, 요청당step·소비 각1, binding/4-origin/source/time/validity 보존. 위험시 base2.777777778→target0, reason **CONFLICT_RISK_STOP**, remote 원본 throttle0/brake1 proposal과 실제 적용/readback 일치. Ego 최종양의throttle0. 강제 full-brake 덮어쓰기만으로 성공 판정하지 않았다.

**시간:** BEGIN→END ACK 평균 **80.569552ms**, 최대 **109.139912ms**, .2초위반0·CYCLE_DEADLINE0. 요청생성→consume 최대39.197082ms, DDS publish→reply 최대19.833121ms, core계산 최대18.324293ms. 요청간격 평균251.101760ms/최대377.241510ms,241간격 중122개 .2초초과는 별도이며 wall-clock20Hz PASS 아님. 정상 종료 제동 API→기존SRtick→readback **35.621530ms**. fault Abort 실제시험은 **NOT_RUN**이며 정상종료제동과 혼동하지 않는다. 기본 .2초/.2초/.05초, 단일tick/actuation 및 시간상한 불변.

**종료·원복:** WSL/CARLA/SR/peer/core/인지worker/Apply/Restore 각1·재시도0. runtime/core/인지worker/server/supervisor/holder/Apply/Restore exit0, Context/IO 정리PASS·강제종료0. 동일World **10886531918679658616**, map load/reload0, settings/weather/view복원PASS, 초기/최종Actor111개·신규잔존0. Windows 두규칙 Persistent/Active4/4 및 앱별WER 초기부재 복원PASS. holder직후Running→독립조회Stopped, 관련프로세스/포트0. 실행전/후 source300개·test19개·helper6 불변; 순간적인 변경후복구 탐지 보장 아님. 최초 제한환경 읽기전용CIM 조회불가1은 보존하고 권한허용 읽기전용 조회로 확인했으며 UAC/실제시험 추가시도 없음.

**한계/다음:** 고정교차로·정차Ego에서 NPC 독립이동→센서 위험·보수적 표면연속성→원격정지까지 한 번 PASS. 객체ID/속도/이탈 자유공간, Ego 접근·양보후재출발·이동중제동거리·보행자actual·범용성·M3/M5전체평가는 미검증. R75/R78/R80/R81 성공과 이전 R82 NOT_PASSED를 보존한다. **M4 INCOMPLETE**. R83의 접근/양보/재출발로 자동 확대하지 않는다. 다음 단일 논의는 별도 지시에서 Ego 접근→정지까지만의 범위와 자유공간/재출발 차단을 정하는 것이다. 이번 작업은 종료하며 Git commit/push·Notion·신규설치0.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-82/continuation-01/`의 FINAL_ASSESSMENT.json, npc-trajectory.jsonl, scenario-action-evidence.jsonl, sensor-risk-to-control.jsonl, continuity-evidence.json, analysis-01/cycle-timing.json, source-freeze-after-actual.json, preservation.json, package/INTEGRITY.json. 실행원본612파일과 실행소스·helper·사용테스트를 통합ZIP으로 제공한다.

---

### 패키지 판본·범위

- pre-execution-snapshot/: 이번 실제 실행 manifest의 운영300파일과 기존 사용테스트19파일. 이번 테스트 재실행은0.
- execution/prepare-attempt-01/: 이번 새승인/소모기록/helper6/명령/종료코드/네트워크/UAC/원복.
- results/m4의 새Run/체크/서버: 원본 sensor/DDS/Action/GT/readback/timing/cleanup. 원본 로그 수정 없음.
- rgb-preview/: 실제 BGRA 원본의 표시용 RGB PNG4장. 새추론·합성이 아니며 원본hash 연결.
- prior-R82 references: 이전 실제실패와 사후 수정diff/1PASS 참조만 포함, 이전 전체ZIP은 중복하지 않음.
- analysis-label-correction.json: 파생 설명문 reason표기 한 항목 정정, 원본 remote reason CONFLICT_RISK_STOP 보존. 운영수정 아님.
- 자체 ZIP SHA는 외부 sidecar/INTEGRITY.json. CRC·파일별 SHA와 원본대조는 기능성공의 대체가 아님.
