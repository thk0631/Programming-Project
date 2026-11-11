## 2026-11-09 최신 결과 — 자동 생성 경로의 저장 근거 결속

**GENERATED_ROUTE_BINDING_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 저장 Town02·과거 실제 467/461 정지 waypoint·램프·카메라/차체 기록을 공통 계약에 연결했다. 별도 명시 LEFT(road5 s63→road8 s18) 공식 센서→독립 peer/core→단일 Controller→종점·정리 414주기/ACK1242, 종점0.20m 앞/1초 PASS. 과거 raw RGB4개 재처리, 두 신호 GREEN2 분리·차체8점·2m·잘못된 결속/readback 차단, 고유13 최종PASS(17회 실행). 실제 자원·새 actual 준비·과거 Run 실행·Git index 변경0.

원래 LEFT 종점의 monitor 배치와 RIGHT 신호465 관측 결손은 UNBOUND로 차단한다. STRAIGHT는 정적 결속·독립 계획 복원까지이며 전체 주행 흐름 완료로 세지 않는다. 현재 Actor/센서 재결속·실제 연속 RGB/가림·도색 정지선 실측은 미검증이다. P1A/P1E 완료판·기존 P1C/P1D·과거 실패/보류와 안전기한을 보존한다. 전체 M4 미완료다.

[단일 결과·검증 범위·원본·남은 결손](../results/analysis/2026-11-09-generated-route-binding/README.md). 다음 단일 후보는 원래 종점의 monitor 배치 결손을 기존 차체/차로/2m 계약 안에서 처리하는 오프라인 정책이다. 신호465 근거 결손은 별도 유지한다. 실제시험 준비와 보류 기능을 자동 재개하지 않는다.

아래는 작성 시점별 과거 원문이며 소급 변경하지 않는다.

---

## 2026-11-09 현재 활성 항목 — 출발·목적지 경로 생성

**AUTO_ROUTE_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 최신 P1D 미커밋 판본에 저장 지도 경로 어댑터와 별도 공통 경로 profile/schema를 연결했다. 명시 통로 재표본화→공식 센서→독립 JSON peer/core→기존 단일 Controller→종점·정리는489요청/ACK1467·종점앞0.20m/1초 PASS. 이 경로는 자동 탐색 결과가 아니다. 실제 GlobalRoutePlanner는 Windows NetworkX 누락으로 import에서 차단되어 자동 생성 직진/좌/우·생성 결과 E2E는 미완료다. 고유23 PASS+환경 차단1 ERROR(34회 실행), 기존 P1D LEFT506/RIGHT303·P1C759 전체 및 P1A/P1E 부분 영향회귀 PASS. 과거 실패·이번 초기 오류 보존, 실제 자원/새 실제시험 준비/과거 Run 재사용/Git index 변경0. 다음은 `networkx-3.4.2-py3-none-any.whl` 1개 확보 후 실제 GRP 생성 및 생성 결과의 공식 종단검증만 오프라인으로 잇는 단계다. 저장 통로 검증을 자동 생성 성공으로 대체하지 않으며 전체 검사 반복·실제시험 준비·보류 기능 자동 재개는 하지 않는다.

상세는 [단일 결과·경계·남은 기능](../results/analysis/2026-11-09-auto-route/README.md). 목표20km/h·P1A10/P1E 과거 actual PASS·P1A20 정속미달·P1C 신호복원 FAIL·P1D actual 미완료·M4 미완료를 유지한다. R85/35km/h/보행자·측후방·차선변경·곡선 lead 등의 보류는 자동 해제하지 않는다.

---

## 2026-11-06 최신 결정 — R85만 보류 / 전체 프로젝트 개발 계속

**R85 교차차량 개발은 보류·보존하고, 다른 기능 개발은 계속한다. 최종 목표속도는20km/h, 35km/h 확대는 보류한다.** 아래 과거의 전체 PAUSED·교차차량부터 재개·최종35km/h 지시보다 이번 사용자 결정이 우선한다. 공유 소스 삭제·전체 rollback은 하지 않는다.

현재 작업은 읽기 전용 조사·문서·원본 복사·인계 패키징만이다. 기능 수정·프로젝트 검사/재생·CARLA/WSL/DDS/UAC·Git 변경·업로드0. 이후 실제 실행에는 새 명시적 승인이 필요하며 과거 예산을 재사용하지 않는다. [전체 프로젝트 인계](PROJECT_HANDOFF_2026-11-06.md)를 새 채팅 시작점으로 사용한다. 다음 추천은 기존 person 생산기·DDS·원격 정지를 재사용한 **단일 보행자 정지 전용 시나리오·판정 연결**의 오프라인 개발이다. 이번에는 해당 개발을 실행하지 않았다. 과거 성공/실패와 당시 판본·본문은 아래에 그대로 보존한다.

---

## 2026-11-06 재개 앵커 — 개발 PAUSED

현재 **개발 PAUSED**. [중단 시점 재개 기록](PROJECT_RESUME_2026-11-06.md)를 최신 재개 기준으로 사용한다. 활성 목표는 직선20km/h 정속≥2sim초와 위험 양보·재가속·좌회전 전체 통과이며 회전 상한은2m/s다. 모델 필요거리11.328549m/3.0125m는 각 속도에 대응하며 실측 제동거리가 아니다.

c06 Gate2 FAIL/actual0, 현높이3.2m·3.7m 미승인/미적용, tick 원인UNKNOWN·실제Abort미검증 유지. **35km/h 개발·실제시험 보류**, A/B 다른 필수 기능 유지. 11월20일 동결·11월30일 완료는 목표이며 성공 보장이 아니다. 중단 기간과 남은 실측을 반영해 재개 시 일정을 재평가한다. 새 승인 없이 과거 실행 계획을 활성화하지 않는다. 아래 원문은 보존한다.

## 2026-11-06 R85 continuation-06 — Depth 후보 적용·최적화 / 회전 시야 Gate2 차단

**R85_C06_IMPLEMENTED_GATE2_BLOCKED_ACTUAL_NOT_RUN**. 실제시험 **0/2회**, 20km/h/양보/재가속/좌회전 actual NOT_RUN. R85 1920×1440·−56.5°·HFOV120·xyz(2.35,0,3.2) 및30m조회 연결, 필요한 픽셀만3D변환하는 최적화. 저장실제3프레임0/0/4.5m와 request269 목표2.889459m/s·throttle1 유지; 합성12.7m에서는20km/h목표. 동일Windows 합성입력 CPU중앙209.724→111.184ms(−46.99%), PREPARE부분이며CYCLE성능실측아님.

**실행 전 새 차단 근거:** 실제 경로의 s72/75/80/85m에서 승인된 카메라의 가까운 점유체적이 왼쪽 시야 밖. s75 지면480/480이나체적96/5040이시야밖→연속0m. 이상적평면 계산이며 실제주행실패로 소급하지 않음. 높이만3.7m인 미적용대안은 점검위치에서초기12.3m/회전최저8.3m이나 별도센서변경범위확정과추가기하검증필요. 운영높이는3.2m유지, UNKNOWN·안전기준완화0.

운영4파일변경/기존319중315해시동일, 고유82최종PASS(총보고85시도, 최초환경/fixture오류3보존). R84·phase·Controller·원본보존, .2/.2/.05와2s/600s/20s/80sim/1600유지. 1.231811초원인UNKNOWN·actualAbort미검증유지. WSL/CARLA/DDS/UAC/추론/적용0, 새Run·승인소진0, 원복NOT_RUN(변경0), Git/Notion0. **35km/h개발은 최신사용자지시로보류**, A/B기타필수기능유지. M4 INCOMPLETE. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-06/README.md` 및 `assessment.json`; 오프라인증거 `REVIEW.zip`(actual패키지아님).

현재 실행 순서: 센서배치결함해결 → R85광학설정의정차전용권한/최종제동연결 → Gate0~2 → 정차센서·제동·Abort실측 → 통과시에만20km/h통합주행. 전체600초여유·메모리·동적pitch는미확인이다. 아래35km/h계획은이력이며현재개발은보류한다.11월20일/30일일정은목표이며PASS보장이아니다.

## 2026-11-05 R85 continuation-05 — 최소센서 설계 / actual0

선택후보1920×1440·pitch−56.5°/FOV120/xyz기존유지.640/−55는기하21.7m지만픽셀지지포함4.5m;1280/−55는8.2m(각도격자최대9.5m);1920/−56.5는이상적합성평면12.7m로20요구11.329m의최소검토해상도,2560미선택.근거리600/600바닥·체적은합성검사만PASS,실제4.5m불변.실제R85경로+합성depth CPU중앙0.385s/최대0.457s는PREPARE처리이며CYCLE0.2s위반으로단정하지않음(초기설명정정기록).전체수명·추론부하여유와실측보정은미확인.35요구29.118m는별도원거리광학채널후속설계만존재.8집중검사첫PASS·운영319해시동일·설정미적용·CARLA/WSL/DDS/UAC0.첫정차시험설정/확인항목준비,가속READY아님.기존tick/AbortUNKNOWN및기한유지.상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-05/README.md`.다음은R85필요픽셀계산동등성·부하개선후별도승인정차관측.기존본문/실패/V1/미커밋보존,Git/Notion0.

## 2026-11-05 R85 continuation-04 — 4.5m 직접 원인 확인 / 센서 변경 승인 대기

실제 depth117092의 첫4.5m 실패는 지면480/480이 보이지만 체적5040중120이 pitch−65° 카메라 상단 시야 밖인 기하 한계.0~30m는 직선이며 회전은62.82m 앞이다. 운영생산기에 기본비활성 거리별 진단을 추가했고 첫UNKNOWN에서진행권한을 고정한다. 실제 저장입력 변경전후4.5m동일, request269 목표2.889459m/s·throttle1(재생,실제적용아님) 유지. 고유20최종PASS/21실행,첫합성테스트 오류원본보존.20필요11.329m·35필요29.118m는 가정 기반 제동거리; 실제미확보.−55°/2560×1920 후보는 이상적평면14.5m로 설계만, 센서미변경·actual0. 별도센서승인·정차실측/부하·tick/Abort확인 전20km/h READY아님.1.231811초원인UNKNOWN/실제Abort미확인/.2/.2/.05유지. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-04/README.md` 및 `SENSOR_CHANGE_PROPOSAL.md`. 기존성공·실패·본문보존,Git/Notion0,M4 INCOMPLETE.


## 2026-11-05 R85 continuation-03 — 부분 구현·저장 재생, actual 0/2

녹색 초기 접근을 현재 depth 제동거리 안으로 제한하여 저장 실제 요청269의 원격 양의 proposal을 확인했다. 고유60 관련검사 최종PASS. 원본 depth를30m 조회해도 연속4.5m이며20km/h 요구11.329m에 못 미쳐 actual NOT_RUN. native/반환검증 계측과 만료 후 추가 검증RPC 차단은 후보 구현; 실제 Abort 미검증 유지. 상세 results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-03/README.md. 기존 실제 결과·본문 보존. 다음은 장거리 진행 체적 관측 확보와 정차 tick/Abort 실측 조건 확정.

# 2026년 11월 활성 완료 계획·작업표

**2026-11-04 KST 기준 / 문서 전환 완료, 개발·실행 대기.** 상세 현재 상태는 이 문서에 모은다. 작업 방법은 [개발 운영 기준](DEVELOPMENT_WORKFLOW_NOV2026.md), 과거 기록은 [HANDOFF V2](../CHATGPT_HANDOFF_V2.md)를 따른다. 이전 전환 제안은 미전달·미실행이며, 아래 새 개발 작업을 오늘 수행한 것이 아니다. **새 실제시험 승인·실행 예산 0회**. 날짜 변경이나 아래 일정이 실행 승인을 대신하지 않는다.

## 1. 목표·일정 기준

- **11월 20일:** 필수 기능 구현·실제 연결의 기능 동결 목표.
- **11월 30일:** 반복평가·핵심 결함 수정·시연·결과표·보고서까지 완료 목표.
- **20km/h는 초기 통합 속도, 최종 최고35km/h 대응·실제 검증 유지.** 회전·곡률·위험 구간은 적절한 감속을 별도로 검증한다. 급가감속·승차감 자체는 실패 사유가 아니다.
- 공통 경로 생성/추종·속도·종점, A 신호/lead/교차차량/단일 보행자/좌우회전/적당한 교통량, B 경로 차선변경/측후방/선행차/곡률, 공통 코어·ROS2·SR/OpenSCENARIO, 고장 대응, 평가·제출을 모두 유지한다.
- 정상 IN_ODD 성공률≥90%, 충돌·적색 위반·중대 센서고장 후 불안전 지속0 목표. 반복 수와 분모는 사전 확정한다. 기존 12월10일 등 일정은 과거 계획이며 삭제·소급 수정하지 않는다.

일정은 보장이나 범위 축소 승인이 아니다. A/B를 서로 다른 지도 두 개로 새로 제한하지 않으며, 악천후·동적 우회·공격적 차간 진입·무관한 지도/모델/UI는 별도 확장이다.

## 2. 현재 판본과 근거 범위

| 항목 | 오늘 읽기 전용 확인 |
|---|---|
| Git | `main`, HEAD `e905c75dc44f44325c549273e84308286c946217` (R80까지 checkpoint) |
| 시작 작업트리 | tracked 변경40, untracked37; 기존 변경 보존, `.git/index.lock` 없음 |
| 현재 후보 | [R85 continuation-02 source manifest](../results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/source-manifest-final.json)의319운영파일과 현재 파일 전부 일치 |
| manifest 파일 SHA-256 | `468dca1147988f42a84124c40f7f15b7491427560f1b043c5fef1fb684445254` |
| 실행본 | 같은 결과 폴더의 `trial-01/pre-execution-snapshot/`, source/test manifest와 helper 사본. 현재 파일로 대체하지 않음 |
| R85 변경4파일 | `scenario_bridge.py`, `scenario_sensors.py`, `intersection_driving.py`, `scenario_driving.py`; [변경 목록](../results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/changed-files.json)·[diff](../results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/implementation.diff) 정적 확인. 이번 수정0 |
| 전달 자료 | [기존 BUNDLE_INDEX](../results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/BUNDLE_INDEX.json):25 ZIP/2,027파일, 원본실행1,348파일, 누락0 기록. 오늘 전체 ZIP 재검증·재압축 아님 |
| 전환 지시 출처 | `C:/Users/USER/Downloads/CODEX_NOV2026_WORKFLOW_TRANSITION.md`, SHA-256 `a2b974da37886d5fd02c09bf6b725cafafead288b657dc04d983b66b77380d5a` |

오늘 자료 읽기는 최신 README/assessment/ROOT_CAUSE/NEXT_ACTION/diff/manifest, 기존 timing 중 대표 요청269/480, 전달 색인, 관련 소스의 정적 분기와 필요한 기존 기능 보고서로 한정했다. 프로젝트 모듈 import·실행·센서 재처리·검사 실행은 없다. Git HEAD만으로 미커밋 R81~R85 판본을 설명하지 않는다.

## 3. 최신 실제 기준점 — 판정 불변

Run/Session: `m4sr-live3-b350938b39074e1b9993b04701de7d69`.
결과: **R85_ACTUAL_NOT_PASSED_479_CYCLES_CYCLE_DEADLINE**.
근거: [README](../results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/README.md), [assessment](../results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/assessment.json), [원인 분석 ROOT_CAUSE](../results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/ROOT_CAUSE.md), [요청별 timing](../results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/trial-01/request-timing.json).

| 평가 축 | 유지할 실제 사실 |
|---|---|
| 기능 | 사용자 선택 Town02 junction76 **좌회전**. 준비PASS, 유효요청/Controller.step/consume/apply480, readback/완료479, phase ACK1,439. 양의throttle0, Ego0m·0km/h.20km/h 정속·위험 양보·재가속·통과 미완료,35actual 미수행 |
| 관측·출발 | RGB RED268/GREEN200/YELLOW12. 전체차체 track0/occluded=true. 첫녹색 request269/frame117092도 `SPACE_OR_CONFLICT_COVERAGE_UNKNOWN`으로 target0. 신호 미검출만의 실패가 아님 |
| 시간 | DDS publish→reply 최대10.607ms, core compute 최대9.772ms, 완료479주기 최대90.722ms. request480/frame117303의 apply 후 tick+반환검증1.231811초로 CYCLE_DEADLINE |
| 안전·복구 | Abort 확인 NOT_VERIFIED/BRAKE_CONFIRMATION_TIMEOUT, core/runtime 각exit1. 서버/인지worker 각exit0, 신규Actor/프로세스/포트잔존0, World/Windows원복PASS, holder0 후 UbuntuStopped. 정상복구와 제동확인 실패를 합산하지 않음 |

요청 발행 간격 평균323.417ms와 활성 주기는 다른 지표다. PREPARE·simulation time·wall time도 분리한다. `TICK_RETURNED.local_s` 일부는 guard의 마지막 관측 시각이며 정확한 native 반환 시각이 아니다.1.231811초 전부를 native tick 원인으로 단정하지 않는다.

**관찰된 코드 분기와 근본 원인을 구분:** `BoundedObjectProducer.observe`의 `bool(evidence.objects and not tracks)`가 보존된 코드에 있다. 그러나 실제 광학적 가림인지, 어떤 연결 실패가 주원인인지, Ego/NPC 시작 조건에 순환 의존성이 있는지,4.5m depth가 직접 차단 원인인지, native/후속RPC/기록/스케줄링 중 지연 책임인지는 작업 A/B의 조사 대상이다. 출발 차단을 당연한 정상 안전 동작으로도, 무조건 삭제할 불필요한 조건으로도 확정하지 않는다.

R85 결과에 이미 기록된 실행전12검사·5리허설 분기와 실행후3wire 재생·Abort2검사는 **과거 근거**다. 오늘 재실행하지 않았고 이전 미전달 전환 제안을 수행한 것으로 계산하지 않는다. 문서 전환에 기능 진척률을 부여하지 않는다.

## 4. 보존할 실제 성공 기준점

| 기준점 | 확인된 제한 범위 | 확대하면 안 되는 주장 |
|---|---|---|
| [R75](../results/analysis/2026-10-12-m4-system-integration/resume-75/README.md), Run `m4sr-live3-5e473b51dedf4c3d8830c7b4f473a6d5` | 원격 FOLLOW167요청/적용/readback,6.886383m,최고8.513208km/h,최종gap3.109620m | 곡선·35km/h·일반lead·통합반복평가 성공 아님 |
| [R84 continuation-05](../results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-05/README.md), Run `m4sr-live3-df2e388dc09e429a937ce0e2b0fa3a40` | depth640×480/FOV120°·신규3프레임보정, 접근1.501m→센서위험정지→실제녹색/지역공간→재출발0.503540m→1초정지. step/consume/apply/readback383,종료/복원PASS | 정지선 상류의 제한 재출발.20/35km/h·전체교차로통과·일반도로 안전성 아님 |
| R83 및 R78~R82 | 기존 접근정지·센서 위험정지·NPC 교차로 통과의 보고된 성공은 그대로 보존 | 오늘 원본 전체 재감사하지 않음. 새판본의 반복 안정성/최종통합 성공으로 소급 금지 |

R84 첫 실패 및 COMPLETE→다음 PARK 장기지속성 위험도 둘째 성공으로 삭제하지 않는다. 실행 당시 snapshot/manifest를 각 결과 폴더에서 참조하고 branch/tag/commit을 오늘 새로 만들지 않는다.

## 5. 필수 기능별 잔여 작업

상태는 코드 구현 / 오프라인 연결 / 제한 실제 성공 / 반복평가 / 제출 준비를 구분한다. 아래 실제 성공은 해당 과거 판본·조건에 한정한다. 이번 조사에서 근거를 충분히 대조하지 못한 항목은 **조사 대기**다. 모든 기능을 새로 미구현 처리하지 않으며 완료율의 분모·가중치가 없어 80% 같은 수치를 산출하지 않는다.

| ID·필수 기능 | 현재 상태·근거 | 실제 결손 / 다음 연결 / 의존성 |
|---|---|---|
| F01 출발지·목적지 경로 생성/추종 | 제한 경로 실제 근거. `src/autonomy/route.py`; [M1 보고서](M1_FINAL_VALIDATION_2026-09-15.md) | 일반 출발/목적지 경로 생성 책임·최신원격 연결 조사 대기. 고정route 성공을 일반생성으로 확대 금지. F03·A/B 후 통합 |
| F02 목적지 감속·정지 | [M3 종점 actual](M3_URBAN_ENDPOINT_ACTUAL_2026-10-10.md) 제한 직접경로PASS | 최신ROS2/SR 판본의 목적지 종료 연결·반복성 미확인. F01·F03에 의존 |
| F03 속도·가감속·35km/h | Baseline 유지. R75 저속실제, R85 20 미도달. [기존 R70 기능표](../results/analysis/2026-10-12-m4-system-integration/resume-70/FEATURE_EVIDENCE_MATRIX.md)의 PI C1~C3 FAIL/C4 actual미검증·PAUSED 보존 | A/B 후20통합, 이후35 조건의 감지/지연/실측제동·속도상한/경로유지. PI 튜닝 자동재개 아님 |
| F04 RGB 신호 정지·재출발 | M3 종점, R84 지역재출발 제한실제; R85 실제 신호DDS480 연결 | 복수신호·최신통합·35 조건 미검증. 기존 신호코드 재사용. A/F03 |
| F05 선행차 추종·정지 | R75 제한 원격 actual PASS | 곡선lead·35·다양한lead 통합 미검증. 기존 LeadSelection/Behavior/Baseline 유지. F03 |
| F06 교차차량 양보·해소 후 정상복귀 | R83/R84 저속제한 실제성공, R85전체복귀미완료. `intersection_driving.py`·관련 adapters | A 출발/진입/해제 분리, B시간/Abort, F03 후20→35의 위험·전체이탈·재가속·통과 |
| F07 제한 단일 보행자 | [R71 보고서](../results/analysis/2026-10-12-m4-system-integration/resume-71/README.md): `m3_conflict_core.py`, `crossing_yield.py`, `adapters/conflict_observations.py` 운영·센서 producer 오프라인 연결 | 실제 person 위치/추적동일성·전체이탈·자유공간 증명과 감속정지/재출발 미검증. 표면근거와객체 전체 구분. 독립 구현 가능, actual은B/F03조건 공유 |
| F08 좌우회전·적당한 교통량 | M3 좌회전 직접실제PASS. R85좌회전 선택은 이동0. [곡선 지도 분석](CURVE_ROUTE_MAP_ANALYSIS_2026-09-21.md) | 우회전 actual·적당한 교통량의 실제 통합은 조사 대기. F01/F03 및A기능 조합. A/B를다른지도강제하지않음 |
| F09 B 경로 차선변경 | [차선변경 오프라인](M3_LANE_CHANGE_OFFLINE_2026-10-12.md), `lane_change.py`·`lane_change_route.py`; CLEAR/EXECUTE NOT_READY | 실제 허용/거부·단일변경·경로복귀 미검증. F10/F03선행, 공격적gap/추월 확대 없음 |
| F10 B 측후방·현재/목표차로 관측 | [센서Adapter](M3_LANE_SENSOR_ADAPTER_OFFLINE_2026-10-12.md) 오프라인. [Radar actual](M3_LANE_RADAR_STATIC_ACTUAL_2026-10-12.md)은 인프라차단·생성0 | 실제 검출/범위/가림·앞옆뒤 시간계약 미평가. 독립 producer개발 가능. 실제앞차·곡률/속도변화 조합까지 F09/F03와 연결 |
| F11 공통코어·ROS2·SR/OSC | R75/R84 제한실제, R85계산480/완료479 | 새코어재작성 불필요. A/B 및 A/B환경에서 같은코어+명시설정으로 전체행동 실제연결 |
| F12 고장·제동·종료·복구 | 과거 fault실측 근거 유지; 최신R85 Abort NOT_VERIFIED/core1, 자원원복PASS | 작업B가 움직이는 actual 전 선행. 센서/통신/실행 고장 후 불안전지속0 검증 필요. 과거C7을최신CARLA로소급금지 |
| F13 반복평가·분류 | `src/autonomy/evaluation.py`의 classify/load_record/summarize 구현, R71 당시 A/B 적격0·성공률null | 최신판본별 적격성·반복수/분모 사전확정, 기능/시간/복구와 준비차단 구분. 현재최종 반복평가 조사 대기. F01~12후동일판본 |
| F14 시연·결과표·코드설명 | [발표 근거 방침](PRESENTATION_EVIDENCE_PLAN.md), 실행원본/색인 존재 | 대표영상확보/최종주장표/재현법/보고서 제출상태 조사 대기. 과거단계표는역사. F13 및 승인actual에서 같은Run 영상계획, GUI꾸미기선행금지 |

각 행의 작업량·필요 인원·시간은 **산정 대기**다. 기존 구현 재사용 범위와 필요한 실측을 실제 개발 착수 때 확인한다. 표의 조사 대기는 새 실패 판정이 아니다.

## 6. 다음 첫 작업 A — 녹색 출발과 위험 해제 조건

| 작업표 항목 | 내용 |
|---|---|
| ID / 상태 | A-GREEN-APPROACH / 등록만, 오늘 구현·재현 미수행 |
| 완성할 실제 행동 | 정상 녹색·확인된 접근 공간에서 출발하고 위험에는 정지. 최초출발/접근속도/진입/양보해제 책임을 구분 |
| 판본·관련 파일 | 2절 후보. `adapters/intersection_object_tracks.py:BoundedObjectProducer.observe`, `intersection_driving.py:IntersectionDrivingConstraint.bind`, `adapters/scenario_sensors.py`, `scenario_driving.py:CruiseRelease` |
| 현재 근거·입력 | request269/frame117092 실제녹색,track0,occluded=true,기본20km/h→최종0. R85 원본 `sensors/front-observations.jsonl`, RGB/Radar/depth보정·worker응답·`live3-peer-events.json`; 기존 timing269·ROOT_CAUSE |
| 선행 의존성 | 저장 입력·현재판본과 좌표/경로초기segment 결합 확인. R84성공 producer 재사용 검토. 움직이는actual에는B 해결/검증 선행 |
| 예상 수정 범위 | 원인이 입증된 생산기·경로/객체 연결·관측상태·지역 접근 제약과 직접DDS전달만. 기존 기능 전면재작성 금지. 구체수정은 다음개발에서 확정 |
| 필요한 검증 | 저장실제 차단재현, 연결실패/진짜가림/시야밖/기한/고장 분리, 기본→최종속도 모든제약, Ego/NPC release/추적/이탈 선행조건 그래프, 정상진행과위험제한 쌍, 실제codec/core/적용전검증 |
| actual 필요 | 실제출발·검출거리·위험감속·해제·통과는 필요. 오늘승인0, 합성GREEN이나제약제거로 실제성공 대체금지 |
| 완료 근거 | 확정원인·미확정 분리, 운영연결에서 유효정상입력 진행/위험차단, 남은실측 명시; actual승인후 같은Run 센서원인→원격판단→행동 연결 |
| 불확실성 | 가림의물리적근거, 전체차체 연결0의원인, 시작조건 순환의존,4.5m 직접영향. 경로전체 안전/동적GT를 근거리권한으로 대체금지 |

## 7. 다음 첫 작업 B — tick 지연·Abort 확인

| 작업표 항목 | 내용 |
|---|---|
| ID / 상태 | B-TICK-ABORT / 등록만, 오늘 계측·수정·검사 미수행 |
| 완성할 실제 행동 | 단일SR tick 소유권 하에서 정상명령/다음frame 확인을 완료하고, 고장시 정해진 기한의 제동확인·종료를 구분해 입증 |
| 판본·관련 파일 | 2절 후보. `adapters/scenario_runtime.py:PacedWorld.tick`, `scenario_phase.py:tick_call_start/tick_returned/_world_clock/owner_tick_failure`, `scenario_actuation.py:_binding`, 관련 termination |
| 현재 근거·입력 | request480/frame117303 apply완료→tick/반환검증1.231811초. 원본 `ticks.jsonl`, `live3-phase-events.json`, core/peer events, actuation-evaluation, brake_confirmation 및 cleanup. API기한/native반환시각을 재구성해 발명하지 않음 |
| 선행 의존성 | 같은프로세스시계·기록 의미 정적확인. A와 분석병행가능, 공통파일 수정충돌방지 |
| 예상 수정 범위 | 입증된 불필요한 중복작업·제동보다앞선기록/검증 문제만 최소수정. 분리정보 없으면 기존call경계의 native반환/후속binding RPC 최소계측 설계. 기한완화·검사삭제·추가tick 금지 |
| 필요한 검증 | 정상/늦은native반환·소유권·추가호출금지·고장latch·자동재개금지·명령발행/서버수락/다음frame 구분; 기존관련회귀만. 비동기시계 절댓값간 차이 계산금지 |
| actual 필요 | 서버내지연·실제제동확인에는 필요. 정차 상태에서의 계측/고장 확인을 향후 승인준비단계에 명시. 확인불가면움직이는통합시험승인대상으로바로넘기지않음 |
| 완료 근거 | 확인구간/UNKNOWN 분리, 필요한계측과수정범위, 관련검사, 실제고장검증잔여 명시. 최종기능/시간/복구 각각평가 |
| 불확실성 | native tick·반환후settings RPC·스케줄링·기록의실제비중, Abort시작과확인지연 인과. 기존정차는확인PASS가아님 |

## 8. 후속 기능 작업과 의존관계

아래는 계획이며 개발 착수나 실제시험 승인이 아니다. 모든 작업의 현재 판본은 2절을 따른다. 시간·인력은 산정 대기이며 개발 시 판본 변경을 기록한다. 기존 근거로 미확인 부분을 좁히고 아래 완료 근거를 채운다.

| 작업ID·행동 | 의존성·재사용/수정 범위 | 필요한 검증·완료 근거 / 실측·불확실성 |
| C20 통합 주행 | A+B→F03/06/11. 기존R85 driving/센서/DDS/SR 재사용 | 출발→20km/h→2sim초정속→녹색NPC위험→센서양보→실제이탈→재가속→전체통과→정상복귀 한Run. 새actual필수, 현재미완료 |
| C35 최종 속도 대응 | C20과실제관측/제동한계, F03/05/06/08 | 35 정상구간 지속·회전/위험감속·제동거리·경로유지 실측. 순간도달로대체금지. 가정감속도·검출범위의실제성능미확인 |
| A-PED 단일보행자 | F07기존producer/코어 활용, A/B실행기기다리며독립코드작업가능 | 실제객체동일성·점유·이탈·새자유공간·정지/복귀. raw미검출≠CLEAR. actual별도필수 |
| B-LANE 다차선 주행 | F10관측→F09허용/거부/경로변경, F03/05/08속도·곡률 | 전방/측후방 근거와차선변경/거부/복귀 actual. 인프라차단과센서미검증구분. 독립생산기먼저 |
| ROUTE-END 공통 목적지 | F01/F02·M3종점/R75제어 재사용 | 출발/목적지경로 책임 확인→신호·회전·lead/위험제약과목적지정지 연결. 우회전·적당교통량 조사대기,최신actual필요 |
| INTEGRATE A/B 기능 동결 | 필수F01~12, 공통코어/명시설정·기한·고장복구 | 기능목록누락0과판본별실제근거. 성공기능회귀는변경영향범위만. 지도/시나리오확대자체가목표아님 |
| EVAL 반복평가 | 동결후F13, 기존분류기 | 사전반복수/IN_ODD적격분모·전체시도기록, 성공률≥90% 및 별도0사건목표. 현재적격표본·작업량조사대기 |
| DEMO 제출 | F14+평가, 기존발표방침 | 같은Run 영상·판본·결과표·재현법·코드기여설명. 오늘새영상없음, 향후실행승인과함께확보 |

공통 기반이 막혀도 A-PED/B-LANE의 독립 구현을 모두 11월 후반으로 미루지 않는다. 같은 코어 파일은 한 작업이 책임지고 실제 실행 자원은 순차 사용한다. 오늘 읽기 전용 근거 조사는 하위 작업으로 분담했지만, 이를 향후 개발자 수나 작업시간 보장으로 계산하지 않는다.

## 9. 마일스톤·일정 위험

| 기간 | 목표 결과 | 위험 판단 |
|---|---|---|
| 11/4 오늘 | 운영 기준·활성 작업표·짧은 인계, 코드/시험 진척 0 | 실제 승인 없음·개발 대기 |
| 11/5~7 | 작업 A/B 원인 분리·가능한 최소 수정·실제 연결 후보 | 시간 자료가 없는 원인은 미확정, 독립 기능 준비 병행 |
| 11/8~10 | C20 실제 성공 기준점 | 11/10까지 실패하면 공통 병목 재평가 |
| 11/11~16 | C35 실제 검증 및 환경 A/B 필수 미완료 연결 | 11/16 주요 연결 미준비면 11/20 동결 위험 명시 |
| 11/17~20 | 공통 코어 통합·필수 누락 보완·기능 동결판 | 조건 미충족은 미완료 표시, 필수 범위 축소 금지 |
| 11/21~26 | 동일 판본 반복평가·핵심 결함/변경 영향 회귀 | 판본 변경 시 기존 평가와 수정 후 근거 분리 |
| 11/27~30 | 최종 시연·영상·결과표·보고서·설명자료 | 부족한 실제 자료를 합성 실행으로 대체 금지 |

**주요 위험:** 아직 20km/h 통합 성공이 없고 Abort 제동 확인은 미검증이며, 35km/h 실측도 없다. 보행자 전체 이탈/자유공간, 측후방 관측 범위/차선변경, 우회전/교통량·최신 종점 연결과 반복평가가 남았다. 마지막 일주일에 실측 의존 작업이 집중되지 않도록 독립 작업을 앞당긴다.

팀원 수·일일 개발 가능 시간·사용량·실제시험 기회는 확인되지 않았다. 하루 8시간/다수 개발자/무제한 시험을 가정하지 않으며 소요시간과 달성 가능성은 산정 대기다. 다음 개발·실제시험의 구체 승인 범위와 가용 시간·시험 기회, 일정 충돌 시 자원 추가 또는 필수 범위 변경은 사용자 결정이 필요한 항목이다. 오늘은 이를 질문하며 문서 완료를 미루지 않는다.

## 10. 다음 승인과 오늘 종료

다음 개발 요청은 **작업 A와 B의 재현·최소 수정·실제 운영 연결 집중검증**으로 시작한다. 소스/테스트 수정·재생은 다음 개발 범위로 정하며 오늘 수행하지 않는다. 실제시험은 새 Run/Session, 속도/경로·센서·횟수·시간/요청 상한·중단·UAC/원복 범위를 명시하여 별도 승인을 받는다. 소진된 R85 승인 재사용과 35km/h 실제시험 자동 확대는 금지한다.

오늘은 문서 2개와 기존 인계의 짧은 안내만 추가한다. 이전 V1/V2 본문·raw·ZIP·미커밋 변경·Git HEAD/branch/index를 보존한다. 기능 판정은 3절 그대로이며 코드 수정/기능 검사/재생/실제시험/설치/Git 변경/외부 서비스 변경/새 승인 생성은 모두 0이다. 본 계획은 시험 준비 PASS나 성공 예고가 아니다.

## 11. 문서 전환 완료 확인

다음은 파일 읽기·해시 비교 결과다. 프로젝트 테스트나 실제 기능 검증 결과가 아니다.

| 확인 대상 | 결과 |
|---|---|
| 신규 문서 | 본 계획과 개발 운영 기준, 총 2개 |
| 짧은 안내 추가 | AGENTS, HANDOFF V2, PROJECT, STATUS, NEXT_ACTIONS, DEVELOPMENT_LOG, DECISIONS, 총 7개 |
| 기존 본문 | 7개 문서 모두 추가 안내 아래의 이전 바이트 전체를 SHA-256으로 비교하여 동일 확인 |
| 운영 파일 | src/scripts/tests/config/experiments의 캐시 제외 528개, 전후 전체 목록·해시 동일 |
| 운영 파일 집합 SHA-256 | 정렬한 절대경로와 파일 해시를 LF로 연결한 값: `5698971236b5f4f55e28e2c8caf17d87f820a4fef0d9ad166a474336cc1e3b34` |
| V1·Git | V1·index 해시와 HEAD 동일, main 유지, index.lock 없음. 기존 미커밋 항목 전부 유지 |
| 문서 링크 | 두 신규 문서의 로컬 링크 23개 모두 실제 파일 존재 |
| 실행·권한 | 프로젝트 import/검사/재생/실제 자원 실행/새 실행 승인 생성 모두 0, Git 변경 명령·외부 서비스 변경 없음 |

과거 raw·ZIP은 읽거나 참조만 했으며 수정·재수집·재압축하지 않았다. 기존 ZIP 무결성 결과는 해당 색인의 기록으로 참조하며 오늘 새로 검증했다고 표시하지 않는다. 문서 검토 중 사용한 파일 읽기 명령의 형식 오류는 자료 조회에 한정됐고 프로젝트 기능 실패나 재시험으로 집계하지 않는다.
