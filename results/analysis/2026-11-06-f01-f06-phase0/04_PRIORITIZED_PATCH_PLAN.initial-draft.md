# 후속 최소 변경 계획 — 이번 Phase 0에서 구현하지 않음

## 판정과 우선순위

**PHASE0_EVIDENCE_RECONCILED**. 현재535개출처확정,인계후운영drift0,관련114PASS. 공백을특정했으므로오프라인개발지시를작성할자료는있다. **실제움직이는Ego시험 READY는아니다.** R85교차차량과35확장보류,현재목표20/주의≥25. 모든여섯기능은기존단일원격core/Controller로통합한다.

## P0 — 공통 안전·판본 보존

|상태|경계·필요작업|완료/차단 조건|
|---|---|---|
|추가실측근거필요|`scenario_runtime.PacedWorld.tick`, `scenario_phase.PhaseContract.tick_returned/before_readback/abort_locked`, `scenario_session.ProposalLoop._phase_tick_failed`|c02의1.231811초는native+postvalidation합계. c03분리계측을다시작성하지않고보존. native진행중/반환후상태·최초deadline·brakeAPI/tick/readback순서를원본근거로확인해야함. 원인UNKNOWN을임의RPC timeout/제동기한연장으로메우지않음. 현재actual없으므로움직이는시험차단유지.|
|바로오프라인검증가능, 이미기본검사통과|`scenario_backend.RequestTracker`, `_CoreAdmission`, `PhaseGuard`, owner cleanup|기한이전/정확경계/초과, decode→step·consume경쟁, 진행중step, 늦은reply폐기,자동재개없음을기존검사로재사용. 이번deadline11 PASS는nativeCARLA Abort실측아님. 관련변경이없으면이번114전체반복금지.|
|판본확정완료|현재manifest535, R75/R78/M3 historicalmanifest|공유수정범위를변경마다명시;R85전체롤백/공유파일삭제금지. 새profile기본비활성, source/preparation후종료해시. 과거소진승인재사용없음.|
|실제승인필요|Windows환경/WSL/ROS2/CARLA/센서/runtime|향후기능별제한된새승인으로현재환경readback·native계측·제동확인·독립복구. 이번권한으로기동/receipt생성불가. TestWorld/C7합격은물리제동확인아님.|

P0에원인확정전임의패치를약속하지않는다. 준비검사를늘리기위해새실행기/새guard/병렬tick을만들지않는다. 기능의오프라인연결은가능하지만실제활성화차단은유지한다.

## P1 — 기능별 최소 연결과 순서

|순서/기능|정확한수정경계(후속승인)|재사용/필요입력|집중검사·완료기준|
|---|---|---|---|
|1 F01 person 귀속|`scenario_conflict.ConflictStopConstraint.bind`, `ros2_contract._scenario_reply`/선택codec, `scenario_actuation.step`, `scenario_termination.ConflictStopTermination.proposed/decision`, `scenario_session.ProposalLoop.record`|기존person producer/packetv2,rawfeature/bbox/support/frame; R78차량negative와현재person synthetic. source/validity/권한고정|person새RISK만person완료기여;차량RISK·UNKNOWN·stale·재사용·source오류·변조필드·미확인readback은성공불가.단일step/consume/apply契約.旧R78v2호환. **walkeractual배치는별도후속**|
|2 F05 정책버전 분리|`m3_pi_metrics`의새policy入口/분리된평가결과,새criteria후보; `m3_pi_straight`/M5평가선택|기존schema1전체불변,TARGET_20_V2문서|25주의와목표품질분리,22.04독립FAIL금지,종단표본/누락/센서GT별episode,과거FAIL불변. Controller계수변경없음|
|3 F03 실제신호remote입력|`scenario_sensors.FrontPipeline/BorrowedSensorLease.read`, `ros2_contract`새선택request, `scenario_backend.handle`, `scenario_bridge.observe`, `m3_follow.SensorFollowControl.step`|M3SignalSample/observe_signal/RouteSignals재사용,신호ROI·차로·정지선staticbinding;R84독립v5근거|REDstop,서로다른freshGREEN2만해제,중복frame불가,UNKNOWN/stalefailclosed,lead동시더낮은target,step1. 기존R75신호disabled명시경로유지|
|4 F02 endpoint remote종료|`scenario_termination`명시Endpoint모드, `scenario_session`선택, `scenario_actuation`endpoint평가, `scenario_bridge`routebinding|endpoint_target/EndpointCompletion, M3route·sensor/GT분리평가|정상endpointproposal→apply→다음readback→양출처≤.2·1초/오차≤.5;timeout/마지막강제brakeFAIL. leadgap FOLLOW와성공혼용금지|
|5 F04 경로·좌우회전|`scenario_bridge.load_stationary_lead_layout/bridge`의새route선택, `m3_follow.step`constraint경계, `m3_urban.constrained_target`재사용, actuationbodyveto|M3도시route/curvature/signals,별도right준비경로. 새로운globalplanner가목표아님|정적map/좌표·투영·곡률cap·body/corridor·endpoint/signals모두일치,좌/우별검사. curvedlead미검증guard유지. rightactual은새승인후만|
|6 F06 moving lead 및F05actual20|`scenario_sensors`→LeadSelection→동일core/Behavior, SR owned lead action/profile·평가|R75staticactual와M3저속moving/signal근거,confidence.1/P10/relative-speed계약|moving→정지→fresh재출발,stale/오분류/가림latch,과거관측재사용금지,간격/상대속도/GREEN둘다만족. 20/곡선/반복을독립실측;없으면NOT_RUN|

순서는작은오프라인연결을앞세운것이다. F02는신호없는명시적profile로먼저연결가능하나,일반도시경로완료에는F03/F04가필요하다. F05평가판본은뒤의actual전고정해야한다. F01보행자진입/이탈/crossing재개기능을이번stop-only에묶어확장하지않는다.

## 실제 승인 전 요구조건과 남은 입력

- **핵심차단**: 현재native tick/Abort제동기한실측미확인. 단위검사로해결선언금지. 향후안전하게한정된진단설계/승인과원본계측이필요하며진행중native호출불명시추가RPC금지.
- **기능별결손**: person-only Actor/profile·zone·결과계약, 일반신호versionedrequest, endpointremote완료, prepared우회전경로/차체검증, 20품질새평가, moving-leadremote반복. 서로다른Run의성공을합쳐최신통합PASS로계산하지않음.
- **입력충분**: 다음F01출처수정의producer/packet/codec/constraint/actuation/termination실제소스·테스트와R78negative가로컬에존재. 이번114검사의저장원본누락없음. 새모델·설치불필요.
- **이번작업과무관한미확인**: R85전방space/35kmh확장,차선변경·측후방실측,전환경반복시연. 보류하되이자료부재때문에F01오프라인설계를막지않음.

## 다음 Codex 구현 작업 하나 — F01 person RISK 귀속을 원격 종료까지 보존

다음문장은**제안초안이며이번작업의실행명령/승인이아니다**.

> 현재main HEAD e905c75dc44f44325c549273e84308286c946217 이후미커밋535개와이Phase0보고서를기준으로, F01보행자stop-only의feature귀속을원격reply→actuation→종료까지연결하라. 기존ConflictObservationAdapter/person원시근거·v2packet·단일ScenarioCoreBridge/SensorFollowControl/Controller·기존Actuation/readback을재사용한다. 먼저scenario_conflict.py:ConflictStopConstraint.bind에서현재집계RISK와feature별근거를구분하고,현행strictcodec에임의필드를붙이지않는명시적선택/버전경계를설계·구현하라. 기본R75/R78요청/응답의호환성과기존vehicle판정을유지한다. person전용종료는해당request의검증된pedestrian feature에서새frameRISK가발생하고정상remote target이제한되어apply/readback/END까지완료된경우만집계한다. crossing/car만RISK인경우,UNKNOWN/stale/재사용/반사점애매함/late/미확인readback을person성공으로세지말라. 새Controller/새tick/새추적기/GT인지/보행자CLEAR·자동재출발은금지한다. 관련producer·codec·termination·대역단일step/consume검사만추가/실행하고이번114전체를관성적으로반복하지말라. source전후/diff·기존성공원본·정확한남은walker배치/actual조건을기록한다. native tick/Abort문제는미해결로유지하고CARLA/WSL/DDS/UACactual·Git변경은실행하지말라.

필수입력: 본문F01함수연결,현행`tests/test_m3_conflict_observations.py`와`test_scenario_conflict_stop.py`, 기존ROS2contract테스트helper, R78`FINAL_ASSESSMENT.json`/실행snapshot。保存R71 person6은groundtruth정답으로쓰지않는다.

완료: 명시person요청의provenance가같은request를따라종료까지보존됨,차량negative가person완료0,원래계약회귀통과,권한비활성및singleowner불변,actualNOT_RUN. **기능구현완료범위는오프라인출처연결이고보행자실제정지성공아님.**

## 이번 종료

새기능코드/설정/테스트수정0. 실제실행/승인요청/Run/receipt생성0. 보고서와문서누적외진행하지않는다. **ACTUAL_NOT_RUN / ROS2_DDS_NOT_RUN / CARLA_NOT_RUN / GIT_NOT_CHANGED.**
