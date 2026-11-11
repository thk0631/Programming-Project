## 2026-11-03 — 재개81: 이동 교차표적 → 센서 위험 → 원격 정지 제한 actual PASS

**MOVING_CROSSING_LIMITED_ACTUAL_PASS**. 새 Run `m4sr-live3-5745cedcc4544274bd533f31939cbb78` 단1회. 교차표적 **0.632851m 이동·최고5.900869km/h**(상한10), 원격 Controller.step/consume/CARLA full-brake apply/다음frame readback **각19/19**, ACK **57**. 신규 RISK **9개**, 원격 검증 tentative 표면연결 **9쌍**. 최소이동0.1m 확인 frame115453 이후에도 신규RISK **3개(115453/55/57)**·양끝이 이동확인 이후인 연결 **2쌍**, 관측0.300000초를 확보한 뒤 종료했다. Ego 양의 최종throttle0·충돌0. R75 원격 FOLLOW·R78 정지위험 성공은 보존하며 재실행하지 않았다. R79/R80의 이동0m NOT_PASSED는 소급 변경하지 않는다.

이동 실행사본에 공식 SR `VehicleLongitudinalControl`을 명시해 기존 직각 직선기하와 target 제어책임을 일치시켰다. 공식SR/원본XOSC/기존 Ego Controller·v3센서/연속성/시간계약은 불변. 실제 tree 이후 읽기 전용 Action/target command 기록50개: int1해제115439 → `CheckParameter SUCCESS`와 `ChangeActorTargetSpeed RUNNING`115440 → target throttle1 readback115441 → 수평0.1m확인115453. ActorControl 단일소유, 추가tick/target명령 writer0. R80에는 실제Action/target명령 로그가 없으므로 과거0m의 직접원인은 **UNKNOWN**을 유지한다. 확인된 구성 불일치와 이동을 요구하지 않는 조기종료 결함을 수정한 R81 경로가 실제 동작함을 입증했다.

정상주기 BEGIN→END ACK 평균101.777ms/최대155.168ms, .2초위반0·CYCLE_DEADLINE0. 요청→consume최대85.294ms, DDS publish→reply최대25.045ms, core계산최대21.903ms. 요청간격 평균266.129/최대359.732ms(18간격 중.2초초과15)는 별도이며 wall-clock20Hz PASS가 아니다. 정상 종료제동 API·SRtick·readback32.756ms. fault Abort actual은 NOT_RUN. 표적1m/s 설정에 대한 실제 최고1.63913m/s는 상한내였으나 정밀 목표속도추종 검증으로 표현하지 않는다.

WSL/서버/SR/peer/core/인지worker/Apply/Restore 각1·재시도0. runtime/core/worker/서버/holder/UAC Apply·Restore exit0, Context/IO 정상정리·강제종료0. Town02 동일 World2804439743460949759·map load/reload0, settings/weather/view 복원PASS, 신규Actor0·기존111개 보존. Windows 두 규칙 Persistent/Active4/4·WER 초기부재 복원PASS. holder직후Running→독립조회Stopped, 관련프로세스·포트0. 준비 관측의 enum/null은 기존 제한 안에서 공식 RPC가 통과했으며 새 준비수정/자동재시도 없음.

운영변경4파일 `scenario_crossing_scene.py`, `scenario_runtime.py`, `scenario_session.py`, `scenario_termination.py`; 테스트 신규1/수정1. 집중 **고유12 PASS**, 구R79 integration fixture 부적합 오류 및 최초검사/집계오류 원본은 보존하고 PASS로 바꾸지 않았다. 공식 XSD terminating검증과 실제 runtime parser PASS. 실행소스295·테스트18·helper6 사본/해시 및 actual454파일 보존, 실행후 운영변경0. V1·과거V2본문·기존미커밋·HEAD `e905c75dc44f44325c549273e84308286c946217` 보존, Git commit/push·Notion·설치0.

**검증 한계:** Ego 정차 상태에서 움직이는 표적의 센서 위험/보수적 표면 대응→원격정지 기능만 PASS. 객체ID/물체속도/이탈·자유공간·자동재출발, Ego 이동중회피/제동거리, 보행자actual, M3/M5전체성능은 미완료. GT는 배치·안전·독립이동/종료평가에만 사용하고 정상센서/원격코어에 주입하지 않음. **M4 INCOMPLETE**. 다음 작업은 기존 위험정지 경로를 재사용한 보행자 관측 producer의 실제 연결 범위를 좁혀 구현·검증하는 것; 추가actual은 별도승인.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-81/`의 FINAL_ASSESSMENT.json, scenario-action-evidence.json, actual-feature-provenance.json, analysis-01/cycle-timing.json, implementation-final.diff, preservation.json, package/INTEGRITY.json.

---

## 증거 읽는 순서

1. FINAL_ASSESSMENT.json: 실제 이동 / 신규 위험 / 표면 연속성 / 원격 정지 적용 / 미실행 범위를 독립 판정.
2. ROOT_CAUSE.md 및 ROOT_CAUSE_ACTUAL.md: R80 과거 원인 UNKNOWN, 확인된 구성·조기종료 결함과 R81 실제 Action 연결.
3. scenario-action-evidence.json: 공식 tree의 condition/action/controller, target throttle/brake/gear와 속도. target 양의 throttle은 승인된 이동환경이며 Ego 양의 throttle0과 구별.
4. actual-feature-provenance.json, analysis-01/cycle-timing.json: raw RGB/Radar와 측정 origin·신규/캐시·센서연결·DDS·원격 target/명령·API/readback.
5. pre-execution-snapshot-final/와 pre-execution-helpers-final/: 실제 실행당시 판본. before-source 및 implementation-final.diff는 R81 전후 차이. implementation.diff는 앞선 준비시점 diff로 보존.
6. 실행-final 및 raw의 before/Applied/Restored/owner/서버/World/WSL 영수증, actual-evidence-manifest-final.json, preservation.json, package/INTEGRITY.json.

normal_frames48는 준비/제동 포함 수이며 원격 정상주기19와 다르다. actual_driving=NOT_RUN은 Ego FOLLOW주행0이며 교차target actual이동은 수행했다. execution-binding-final.json의 execution_started=false와 test-summary의 actual0은 준비시점 기록이다. 실제 실행과 승인소진은 새 used/budget와 종료영수증에 기록됐다.

정지중에도 준비캐시/신규센서 RISK가 있었으며 신규9개 중 이동확인후3개를 별도 검증했다. 캐시10회(첫 seed 포함)를 신규9개에 더하지 않는다. 표면연결9개는 객체 정체성/보행자/자동재출발 근거가 아니다. 이번 image hash 검증은 압축파일과 압축해제 raw BGRA SHA를 분리하며 저장추론 재실행은 하지 않았다.
