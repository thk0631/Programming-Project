## 2026-11-03 — 재개82: 실제 교차로 구성·준비 확인, 출발 전 기록 오류로 actual NOT_PASSED

**ACTUAL_NOT_PASSED_PRESTART_RECORDING_EXCEPTION**. Run `m4sr-live3-914627acdbaf4fa69bcbd0190ef37497` 단1회. 실제 Town02 **junction188**의 NPC **road4/lane−1 → junction connection199/lane−1 → road5/lane−1**, Ego **road8/lane−1** 접근/정지와 잠재경로236/lane−1→road4/lane+1를 정적 XODR 및 실제 Map API로 확인했다. 실제 full-bbox 합법 배치·초기간격15.274832m·ActorPreparation PASS, 신규 RGB/IMU/GNSS/Radar callback 각3개, 저장RGB2장, 최초 실제추론1.543301초, ROS2 HELLO/READY PASS. **표적 수평이동0m, junction 진입/통과/이탈 NOT_RUN, 신규RISK0·유효연속성0, 정상 request/Controller.step/consume/apply/readback/ACK 각각0**. 초기 crossing/pedestrian UNKNOWN을 자유공간이나 성공으로 바꾸지 않았다.

직접원인 **CONFIRMED**: frame115043에서 `scenario_runtime.py:release_crossing`의 신호 관측 딕셔너리를 `LifecycleJournal.record(stage,state,**data)`에 `**proof`로 전달해 신호의 `state`와 위치 인자 `OBSERVED`가 충돌. 정확한 오류는 `TypeError:LifecycleJournal.record() got multiple values for argument 'state'`. 신호는 Green·남은8.4초였으나 기록이 parameter release보다 먼저 예외를 내어 release0 유지, SR SpeedAction INVALID/미시작, target speed0/제동 유지. 원격 코어는 준비됐지만 정상 계산에 진입하지 않았다. 별도 안전중단 제동 API→기존 SRtick→다음frame readback **13.986218ms PASS**. 정상 .2초주기 PASS는 **NOT_RUN**이며 CYCLE_DEADLINE 재발 판정의 근거로 사용하지 않는다.

종료 후에만 `signal=proof` 중첩 필드로 한 줄 수정했다. 실제 nested callback의 AST와 **진짜 LifecycleJournal**를 함께 실행하는 집중 검사에서 수정전 동일 TypeError 재현 FAIL→수정후 녹색해제/적색대기/40초 대기중단 PASS. 사후 수정은 **OFFLINE_ONLY**, 실제 재시도0. 실행 전 고유20 Python검사 PASS(최초 map-end 실패 보존), 공식 XSD 및 실제 parser PASS, 새 PowerShell 승인/source/600요청 계약 확인. 통신·Controller·인지·v3계약/.2초/guard.05초 불변. R75/R78/R80/R81 실제 성공은 소급 확대하거나 재시험하지 않음.

실제 WSL/서버/SR/peer/core/인지worker/UAC Apply·Restore 각1. runtime exit1은 실패 그대로 보존; core/인지worker/서버/holder/Apply/Restore exit0, Context/IO 정상, 강제종료0. 동일 World **5841354781114192194**, map load/reload0, settings/weather/view 복원PASS, 신규Actor0·기존Actor 보존, Windows Persistent/Active4/4·WER 초기부재 복원PASS. holder직후Running→독립조회Stopped, 관련프로세스/포트0. 실행 중 source300개 변경0; 실행후 운영수정1파일과 회귀테스트1파일을 별도 판본/manifest/diff로 보존. V1·과거V2·실패원본·기존미커밋·HEAD `e905c75dc44f44325c549273e84308286c946217` 보존. Git commit/push·Notion·설치0.

**M4 INCOMPLETE**. 교차로 합법 배치/초기 센서와 복원은 실측했지만 이동 중 위험→원격정지/전체진입이탈은 이번에 미실행. Ego 접근·양보후출발·보행자·자유공간·M3/M5전체성능도 완료 아님. 다음 단일 작업은 **수정된 신호기록 콜백을 사용하는 동일 R82 교차로 단일시험을 새 승인으로 실행**하는 것. 기존 Run/예산 재사용 금지; R83 기능 구현 없음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-82/`의 FIRST_ERROR.json, FINAL_ASSESSMENT.json, npc-trajectory.jsonl, sensor-risk-to-control.jsonl, implementation-execution.diff, implementation-postactual.diff, preservation.json 및 package/INTEGRITY.json.

---

### 판본 구분

- pre-execution-snapshot-final/: 실제 실행한 source300개와 테스트사본. source-manifest-final.json이 고정한다.
- post-execution-source/: 종료 이후 한 줄 기록 오류 수정 및 새 회귀테스트. actual 미검증.
- before-source/: R81 이후 미커밋 상태를 포함한 작업 시작 판본. 과거 코드로 복원하지 않는다.
- 원본 센서/Action/DDS/명령/readback/cleanup은 results/m4의 새Run 경로, preparation 원본은 execution-final/prepare-attempt-01.
- actual-evidence-manifest-final.json은 실행 원본360개의 해시. 기존 FAIL/exit1은 수정하지 않음.
- 별도 데스크톱 영상·스크린샷 없음. 저장RGB BGRA/zlib와 원본hash는 포함.
- 최초 중간 오프라인 오류와 사후 재현 FAIL을 남김. 패키지 무결성 PASS는 기능 PASS가 아님.
