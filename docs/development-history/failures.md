# 실패·차단·미해결 원인과 후속 검증 기록

이 기록은 실패 원본을 대체하지 않는다. 후속 판본의 성공은 이전 Run의 판정을 변경하지 않는다. `UNKNOWN`은 로그로 원인을 확정하지 못한 경우다. 최초 실행 실패, 사후 오프라인 수정, 새 실제 Run을 구분한다. 문서 작성 중 실험·재처리·회귀검사를 실행하지 않았다.

## R81~R85: 이동 표적·자유공간·안전 경계

| 사건/발생 근거 | 관측과 확인된 원인 | 수정·검증 | 남은 한계와 판본 근거 |
|---|---|---|---|
| R80 이동0m 이후 R81 | R80은 Action/target 명령 로그 없어 직접 원인 UNKNOWN. 구성/종료 조건의 불일치가 확인됨 | SR `VehicleLongitudinalControl` 명시, 실제 이동 확인 후 종료. R81 `5745cedc…`19주기/ACK57 제한 actual PASS | Ego는 정차. resume81 (`results/analysis/2026-10-12-m4-system-integration/resume-81`; NOT_UPLOADED — 원본 인덱스 참조)의 implementation-final.diff·source freeze |
| R82 `914627ac…`,frame115043 | `LifecycleJournal.record() got multiple values for argument state`; signal proof의 state와 위치 인자 충돌. parameter release 전 예외, 정상주행0 | `scenario_runtime.py:release_crossing`에서 `signal=proof`로 중첩. 변경 전 재현FAIL/후 오프라인PASS. 새 `0c842c46…` actual242주기 | 최초 실패와 사후 수정 분리. resume82 FIRST_ERROR/implementation-postactual (`results/analysis/2026-10-12-m4-system-integration/resume-82`; NOT_UPLOADED — 원본 인덱스 참조) |
| R83 최초 경계 검사 | `APPROACH_DESIGN_BOUNDARY_NOT_UPSTREAM_OF_ACTUAL_SIGNAL_STOP`; 최초 실행은 반환값 미기록으로 분기UNKNOWN | 후속 기록 보완 후 기둥 위치가 실제 stop-waypoint보다6.442724m 하류인 설계 확인. 상류 Ego/route 배치 수정, `168e5806…` 실제 접근1.532181m→정지 | 지도 설계여유를 실제 비상 최대제동거리로 표현하지 않음. resume83 (`results/analysis/2026-10-12-m4-system-integration/resume-83`; NOT_UPLOADED — 원본 인덱스 참조) |
| R84 c01 근거리 관측 | 필요한2.45~4.45m 공간은 기존RGB/Radar 사각. 저장242프레임 CLEAR0 | 원본 RGB신호와 근거리 공간 생산기 연결, 별도 Depth 도입 진행 | 단순 객체 부재를CLEAR로 쓰지 않음. c01 (`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01`; NOT_UPLOADED — 원본 인덱스 참조) |
| R84 c02 `854a05b0…`,frame115793 | `DEPTH_EXTRINSIC_READBACK`; 생성직후행렬미기록. getter 캐시 관련은 LIKELY/세부UNKNOWN | 같은frame 이미지/Ego/센서 snapshot 보정으로 사후 최소 수정, 오프라인 비교PASS | 실패 실행은 정상제어0/재출발NOT_RUN 유지. c02 (`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02`; NOT_UPLOADED — 원본 인덱스 참조) |
| R84 c03 `4c3651fb…` | Depth514입력·pose514 PASS지만 지면보정0,지역공간NOT_VERIFIED. 최종 `ASSOCIATION_RECORD_BUDGET_EXCEEDED` | 유한 기록1664와 argv 기록 보완, 지면 보정 연구로 진행 | 실제511정지주기·ACK1534(실패PREPARE 포함). 재출발0. c03 (`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03`; NOT_UPLOADED — 원본 인덱스 참조) |
| R84 c04 `98206cb3…`,114103 | `DEPTH_SYNC_CALIBRATION`: 실제sensor110°와producer120° 불일치 | blueprint를config와결속,실제attrs소비검사. 지면 상수 대신 측정 보정 | actual실패 정상0,추가실제재시도0. c04 (`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04`; NOT_UPLOADED — 원본 인덱스 참조) |
| R84 c05 첫 `c706cc96…` | RGB 배경적색7픽셀→UNKNOWN→FINAL_HOLD,재출발0.004623m. COMPLETE이후deadline도 발생 | 램프 두면 공통투영 내부샘플링. 새 `df2e388d…`0.503540m재출발·1초정지 actualPASS | 교차로진입없음. c05 (`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-05`; NOT_UPLOADED — 원본 인덱스 참조) |
| R85 c01 두 실패 | `d4b09…`경로뒤모서리margin−0.619m ARM차단; `17ddf…`첫 SignalEstimate/TrafficSignalObservation 타입불일치 | 실제도로3m후방추가·배치검사유지; 종료후 `.observation`/origin연결 | 두 actual 모두주행0. c01 (`results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01`; NOT_UPLOADED — 원본 인덱스 참조) |
| R85 c02 `b350938b…`,request480/frame117303 |479readback후 native tick+반환검증1.231811s, `CYCLE_DEADLINE`; Abort `BRAKE_CONFIRMATION_TIMEOUT/NOT_VERIFIED` | 이후경계계측/반환후추가RPC차단·P0검사순서수정 | native와추가RPC분리원인UNKNOWN. 실제Ego0m,20/35속도·양보NOT_RUN. c02 (`results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02`; NOT_UPLOADED — 원본 인덱스 참조) |
| R85 c03~06 관측범위 | 실제depth 연속4.5m,20요구11.329m 미달. c04 체적120/5040 시야밖. c06 회전s75 체적96/5040 시야밖→0m | 진단·1920×1440,pitch−56.5° 후보·필요픽셀연산최적화. 저장실제4.5m유지·합성만개선 | 고해상도후에도회전Gate2 BLOCKED. 검증된실제장거리공간아님. R85/35현재보류. c06 (`results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-06`; NOT_UPLOADED — 원본 인덱스 참조) |
| P0 반환 순서 | deadline초과이나guard미표시시 `tick_returned`가 World조회에먼저진입 | `scenario_phase.py`13줄선행기한확인. 변경전3FAIL→후68PASS | 늦은native자체취소나RPC지연원인해결아님. [P0](../../results/analysis/2026-11-07-p0-tick-return-patch/README.md) |

## P1C/P1D 및 공통 센서 계약

P1C 첫 신호설정 시험 `m4sr-live3-d8166738b3094779908ad7b9252b8999`은 환경 readback과 신호복원 실패를 보존한다. 실제 CARLA getter의 cached snapshot 및 `TrafficLight.freeze`가 전역 동결을 수행하는 경계를 확인했고, 그룹 범위 권한을 넘는 freeze를 제거했다. 자연신호 위상을 확보하는 유한 pre-Ego 준비 경로로 전환했다. [readback 수정](../../results/analysis/2026-11-08-p1c-signal-readback-fix/README.md), [자연위상](../../results/analysis/2026-11-08-p1c-natural-phase-gate/README.md).

자연RED actual `0cf2c848…`은 `TURN_BODY_LANE_NOT_APPROVED`로 초기 차체 검사에서 차단됐다. 실패 vertex/waypoint 미기록을 UNKNOWN으로 남긴 뒤 저장지도에서 monitor 중심s1의 이탈을 확인해 s3와종점s11로 최소조정했다. 다음 `818f0a89…`는 차체/RED까지 통과했지만 RGB계획 부모session-hero와 Radar실제부모 불일치로 `FrontShadowCollector` 생성이 차단됐다. 두Run 정상주행0이며 실제 신호 인식/녹색재출발 성공이 아니다. `scenario_sensors` 등 계획→실제부모 결속과 기록용량을 수정한 뒤 공식 합성759/ACK2277을 통과했지만 수정판 actual은 미실행이다. [차체](../../results/analysis/2026-11-08-p1c-body-lane-fix/README.md), [센서결속](../../results/analysis/2026-11-08-p1c-sensor-flow-fix/README.md).

P1D/자동경로는 저장지도 유효연결과 별도 s18 LEFT 합성을 통과했지만 원래 LEFT s5 monitor의 동일차로 배치 여유와 RIGHT465의 lamp/ROI 관측은 결손이었다. 이를 직선연결/임의 CLEAR로 우회하지 않았다. 통합에서는465/475를 환경GREEN으로 설정·readback하고 RGB 성공은461만 주장한다. 선행차 직선 거리 계약도 곡선전체로 확대하지 않고 road7에만 활성화했다.

## F01 소실·재출발의 실패 원인

| 사건 | 최초 차단/관측 | 원인·수정·후속 검증 | 남은 한계/근거 |
|---|---|---|---|
| road19 live03 복수박스 | `MULTIPLE_PERSON_BOXES_AMBIGUOUS` | 사람수대신 각 후보몸체/오차와경로투영 평가. `pedestrian_clearance.py`, `pedestrian_resume.py` | 후보수는실제사람수아님. [path-risk](../../results/analysis/2026-11-10-f01-path-risk/README.md) |
| live05 과거 H5 소실 | 마지막검출 입력103840,103841부터 `PATH_CANDIDATE_LOST_OR_ASSOCIATION_UNKNOWN` 지속 | `PathDeparture.observe`가모든이전후보현재연결을요구하고previous에무한유지. 마지막안전이력과현재공간해소경로추가. 전체1173입력 replay에서103851RESUME | 콘솔103841은입력103840의다음frame. 후속4초판재계산103930과판본다름. [lost-candidate](../../results/analysis/2026-11-10-f01-lost-candidate/README.md) |
| live06 H6 소실 |116704마지막유효위치,116710신뢰0.5701이나세로Depth지지67.91%<70%,116711약.3485로채택기준미달 | 'Depth표본0개/너무멀어서소실'가설을원본으로기각.116710표본129/전경54존재. 안전이력보존·도달가능영역정책추가 | 미검증속도상한을만들지않아unbounded/BLOCKED. 가림·bbox변동·표본화물리원인은UNKNOWN. [reachable-memory](../../results/analysis/2026-11-10-f01-reachable-memory/README.md) |
| 4초 정책 첫판 |116791에서4초성립하나저신뢰미관측경로때문HOLD | 선택형 `pedestrian_last_valid_4s_v1`추가,합성664주기80mPASS지만live06근거BLOCKED유지 | `F01_REACHABLE_REGION_UNBOUNDED_BLOCKED.zip`보존. [4초](../../results/analysis/2026-11-10-f01-last-valid-4s/README.md) |
| 신규 저신뢰 일괄 차단 |116791/116801 옛미관측교차부분집합15/14 | 기존추적연결없는confidence<.5신규후보만제외.실제제외전체69/68. REPLAY116791확인→116801RESUME.기존연결후보·Depth제동유지 | 6Run3884입력반사실적검증,road12과거성공재현한계남음.새실측아님. [필터](../../results/analysis/2026-11-10-f01-low-confidence-filter/README.md) |
| live07 안전한고신뢰검출 |110603 confidence~.7594,이격~5.51m,nonclosing/safety true인데timer resetHOLD | `elif e.measurements`가현재안전을무시. 현재관측A/소실4초B분리. REPLAY110550확인→110560RESUME |실제새출발성공아님. [판단/deadline](../../results/analysis/2026-11-10-f01-path-resume-deadline/README.md) |
| live08 재출발뒤단순소실 |116634실제RESUME후116656HOLD | 승인된후보집합의단순소실/재검출연속성.최종REPLAY116656target1.15m/s,brake0;40입력release유지 |원본RGB/Depth116673까지.116674이후실측입력없음. [연속성](../../results/analysis/2026-11-10-f01-resume-continuity/README.md) |
| live09 H5 작은변화 |118115RESUME,118151약18cm접근추정nonclosing=false,이격~7.12m | 단일횡단가정의one-shot명시선택.506입력REPLAY에서118151target1.85m/s,brake0,이후128입력양의목표 | 과거궤적반사실적명령.새사람/재진입도보행자전용정지비활성한계. [one-shot](../../results/analysis/2026-11-10-f01-one-shot-yield/README.md) |

H1~H6는 추적 가설이다. 동일 RGB박스를 공유해도 실제 신원/중복/배경 오검출을 임의 확정하지 않는다. 원본 진단에선 분류·Depth·현재위치·마지막안전이력·현재차단사유가 구분된다.

## 서로 다른 deadline와 freshness 사건

**live07 frame110604:** 완료주기 BEGIN→CYCLE_COMPLETE194.683ms, 완료후8.880ms에 과거 CYCLE deadline이 남아 Abort. `PhaseContract.readback()`의 END ACK·마지막guard검사 뒤 같은 lock에서 기존 다음 PREPARE2초로 이관했다. 다음 prepare 진입에서 새로 연장하지 않는다. 미완료cycle·늦은tick/readback/ACK 제한은 유지했다. request 생성→codec/admission99.726ms의 세부원인은UNKNOWN이며 detector144.280ms는 그cycle이전 PREPARE다.19.3simulation초를한주기시간으로보지않는다.

**live08 frame116674:** readback191.847ms,최종200.091ms에서 END ACK 완료전 초과. live07의완료된lease결함과다르다. request_created뒤110.403ms는생성마무리/RequestTracker encode-decode-sequence/guard.begin을포함하며send전이다. ACK대기라고단정할수없다. 사용자요청으로 F01debug의 정상전체주기200ms만 diagnostic-only로변경했다. 응답/명령freshness·각phaseACK200ms·I/O정체2초·Abort200ms·guard50ms·프레임/세션/순서/중복/readback은남고일반strict모드는기존deadline차단을유지한다.

**live10 frame110023:** 목적지1초정지109985완료후 `STALE_COMMAND_BEFORE_APPLY`. 일반주기경고7회와별개로요청생성부터200ms신선도보호가차단했다. 지연구간세부원인은미확정,긴급제동확인은완료. 후속 통합판은 목적지완료후불필요한일반명령을생성하지않고최종제동종료로전환했으나실제재검증은아직없다. 과거live10전체는계속 `DEBUG_INCOMPLETE/formal_pass=false`다.

## 정적 환경 관찰·관리자 원복·준비 차단

- 정적관찰01 `f01-env-77a31757f56a42098fc8c9ca10d12ff0`:2026-11-10 04:46:15 UTC 부근 RenderThread null-address `EXCEPTION_ACCESS_VIOLATION`기록이 callback timeout보다앞선다. bIsOOM0이VRAM정상증명은아니며카메라수/blueprint/드라이버정확원인은UNKNOWN. [원본분석](../../results/analysis/2026-11-10-f01-road-observe-02/README.md).
- 관찰02 `f01-env-0f01c7e876b44fee93fbe0653f73798e`: `SERVER_EXIT_DURING_CAPTURE`,tick RPC10초timeout,stations=[],`CLEANUP_NOT_VERIFIED`,`SERVER_DEAD_WORLD_SPECTATOR_SENSOR_READBACK_NOT_VERIFIED`.80m연속시야미입증. 첫크래시의세부원인을두번째에자동승계하지않는다. [실행결과](../../results/analysis/2026-11-10-f01-road-observe-02/execution/observation-result.json).
- 이후 F01주행은기존성공sensor/callback/control구조를재사용했고정적관찰프로그램을연결하지않았다. native크래시절대방지보장은없다.
- road19 live02 `12dcf6ae…`는 `DIAGNOSTICS_APPLY_FAILED`,ApplyExit1,SessionExitnull,RestoreExitnull로실제주행미확인. 실행wrapper실패와복원독립PASS는다르다.
- live05 Restore승인누락후recovery-01의2026-11-10T09:11:56UTC `RESTORE_AND_INDEPENDENT_READBACK_PASS`는원복전용성공이며새주행이아니다. UAC자동승인없음.
- F01 target4/limit5 준비는 `GetActiveTcpListeners`접근거부로 Launcher차단. 관련query를빈결과PASS로바꾸지않았다.
- 통합준비초기 C:14.43GiB<22GiB였으나후속여유확보로디스크기준PASS.2026-11-11T03:51:15Z사용자읽기전용결과는source366·포트·프로세스·Windows원복PASS/WSLStopped다. 이는그당시상태이며현재상태·WSLimport·ROS2/SR준비·새승인·실제통합실행을입증하지않는다.

## 합성 fixture와 운영 결함을 구분한 기록

- live05 소실후보보완: tuple진단 strictJSON거부는 list변환으로수정.3.5m순간이동·소실공간이Depth밖인fixture는안전한HOLD를유발했으므로연속/관측가능조건으로긍정fixture만수정했다.
- reachable-memory: Ego출발점fixture의전방공간미충족1FAIL보존.기존source manifest거부를정상으로기대한검사는계약기대오류로수정했다. 실제재출발회귀BLOCKED는그대로다.
- 4초정책: peer/core선택불일치,7.9경계부동소수점으로소실미발생,private import누락등로그보존. 생산임계값완화없음.
- 저신뢰필터: 시작부터물리장애물이있어출발하지않는동작을실패로기대한fixture,과거Run별Depth실장누락,환경경로누락을구분했다.
- one-shot: 새owner exact-type연결과재처리cold-start calibration비교오류를보존하고해당부분만수정했다.
- 통합 full01~06: 초기tick소유권/Actor형식/lead표현한frame지연/XOSC Action순서수정. full05는종료된phase에normal_stop_candidate를재질문한검사FAIL. full06은주행assertPASS지만최종확정함수호출전close로 `CLEANUP_BEFORE_CONFIRMATION`. 이를종료PASS로채택하지않고full07에서최종제동확정→종료→정리를확인했다. [초기/최종 로그와diff](../../results/analysis/2026-11-11-integrated-system/README.md).

## 여전히 미해결인 종료 확인

live10 worker `EXIT_TIMEOUT`·`DDS_CLEANUP_NOT_CONFIRMED`와종합core/runner/supervisor미통과는남아있다. Actor제거/World복원·CARLA종료·Windows방화벽/WER독립원복은확인됐다. WSL Running만으로누수를확정할수없고전체정리PASS로볼수도없다. 현재문서상 `DEFERRED_POST_DESTINATION_CONTROL_ISSUE`와 `DEFERRED_CLEANUP_VERIFICATION_ISSUE`를유지한다.

새실제시험시에는당시포트/worker/DDS/Windows·의존성상태와새소스결속을확인해야한다. 저장보고서의원복PASS를현재PC상태로재사용하지않는다. 이번게시작업은이문제를수정하거나재현하지않았다.

## 실패판 복원과 원본 추적

대표 보존본은 `F01_REACHABLE_REGION_UNBOUNDED_BLOCKED.zip`(SHA `72a71a92d0a64da63bd059cc04611aa7866f0efa170e4412d96f7cf0559bad68`), `F01_LAST_VALID_4S_WEAK_REGION_BLOCKED.zip`(`859efb0b822b867b5d830d27dcf8add4a8d75246f7423c46b8b522ffd143932f`), `F01_LIVE07_BEFORE_PATH_RESUME.zip`(`56314352141998517af76ac5310b392bc9c1ca46c7e874eee5c5078d89ac3295`), `F01_LIVE09_BEFORE_ONE_SHOT.zip`(`4a508e86082acbf46f1fed3d6877d912f5246f766462452eb863c8fcaa48fd78`), `BEFORE_INTEGRATION.zip`(`af5c2e8655931bdb3b004d72d11148be3545da2497108eec9767db82a1f80423`)다. 각 단계preservation/source-manifest/operating diff와함께읽는다. ZIP의게시·다운로드가능여부는별도자료목록을확인해야하며이해시목록만으로업로드완료를주장하지않는다.
