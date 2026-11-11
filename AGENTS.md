## 2026-11-11 KST — 여섯 기능 통합 운영 구현·공식 합성 종단 PASS / 실제 진입 BLOCKED

**INTEGRATED_SIX_FEATURE_OFFLINE_E2E_PASS / ACTUAL_ENTRY_BLOCKED / ACTUAL_NOT_RUN.**
확정 Town02 4−1→232−1(우)→8+1→92+1→7+1→351+1(좌)→19−1,236.888461m에 단일 Ego/Controller·strict codec·독립 core·SR apply/readback 연결 완료.461 RGB RED→GREEN2,465/475는환경GREEN확인(인지성공주장금지),road7만선행차,road19만F01 one-shot을활성화한다.

최종공식합성 1651주기/ACK4953·236.673689m·목적지1초정지·최종제동확정·owned센서/worker/버스정리PASS. 고유18개집중검사최종PASS. 외부World/픽셀/Detector/버스/종방향plant는합성이며실제물리조향·인지·DDS성능·외부Windows정리PASS가아니다. F01 이전곡선구간의새Depth자유공간안전성도주장하지않는다.

운영기존361중20수정/341동일+신규5=366. Controller·one-shot·Phase/안전기한·Git index·실측/보존ZIP유지. 초기실패와full06의종료확정누락원본보존,full07에서최종종료까지확인. 실제core에불필요한CARLA wheel의존제거·계획해시동일PASS.

최신C여유89.28GiB로디스크기준PASS이나현재Windows포트/프로세스/방화벽조회는권한거부로UNKNOWN. 새Run/실제명령/승인발급0,CARLA/WSL/UAC시작0. 일반사용자PowerShell의현재읽기전용조회와WSL/import·새helper/승인결속후에만실제단일시험준비. 과거명령재사용금지.

상세 [통합 구현·검증·차단 근거](results/analysis/2026-11-11-integrated-system/README.md), [최종 결과](results/analysis/2026-11-11-integrated-system/result.json), [366소스 manifest](results/analysis/2026-11-11-integrated-system/verified-source-final.json). 아래는작성당시이력을그대로보존한다.

---

## 2026-11-11 KST — 발표용 통합 개발 재개 / 실제시험 BLOCKED

**INTEGRATED_DEMO_PARTIAL / ACTUAL_ENTRY_BLOCKED / ACTUAL_NOT_RUN.** 사용자 새 요청으로 이전 개발 중단 이후 통합 준비를 재개했다. Town02 road4−1→232−1(우)→8+1→92+1→7+1→351+1(좌)→19−1,236.888461m의 실제 저장 Map 연결·475표본 차체 검사 PASS. live10 원본에서465/461/475 stop waypoint를 대조했지만465/475 lamp/ROI와 one-shot+신호+회전+구간 선행차 공식 계약·NPC Action은 미완료다. 여섯 기능 통합 PASS가 아니다.

F01 resume20 목적지1초 정지 확인 후 일반 제어를 종료하도록 운영2파일 최소 수정. 고유7개 최종PASS, 공식 합성526주기/ACK1578·79.781098m·자동 최종제동/정리 PASS(여섯 기능 종단검증 아님). 최초 새 검사 tick 중복 ERROR 원본 보존·해당 검사 수정 재확인. 기존359소스 중357동일+신규 운영/설정2개. Controller/센서/DDS/정책/안전기한 및 live10 실제 기능 성공·DEBUG_INCOMPLETE 판정 보존.

현재 포트/프로세스 읽기 전용 조회는 접근 거부, 외부 자원 정상 여부UNKNOWN. 새 Run/실행명령/승인 발급0, CARLA/WSL/UAC 실제 실행0. 기존 명령 재사용 금지. 최신 상세 결과와 다음 필요한 연결은 [통합 준비 기록](results/analysis/2026-11-11-integrated-demo/README.md), 발표 주장 범위는 [발표 근거 목록](results/analysis/2026-11-11-integrated-demo/PRESENTATION_EVIDENCE.md)을 읽는다. 아래 중단 기록과 과거 READY는 작성 당시 이력이며 소급 수정하지 않는다.

---

## 2026-11-11 KST — 기능 개발 중단·실제 성과 확정

**FUNCTIONAL_DEVELOPMENT_PAUSED / F01_FUNCTIONAL_SUCCESS_LIVE10 / M4_INCOMPLETE.**

사용자 지시에 따라 현 개발 단계를 종료한다. 새 명시적 요청 전 기능 추가·정책 변경·최적화·실제시험·반복 검사를 시작하지 않는다. 아래 과거 READY/실행 명령/다음 단계는 당시 이력이며 현재 승인이 아니다.

live-10 `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`: road19 20km/h 접근, 보행자 감속·1초 정지,109631 RESUME/109632 적용·readback·ACK 완료, 이후 보행자 HOLD0,79.750851m 목적지·109985 연속1초 정지 **실제 기능 성공**. 최고22.185067km/h·25이상0. 원본 `DEBUG_INCOMPLETE / formal_pass=false`는 그대로 유지한다.

선택 정책 `pedestrian_one_shot_yield_v1`은 첫 정상 재출발 뒤 새 사람/재진입을 포함한 보행자 전용 정지를 비활성화하는 **단일 횡단 실험**이다. 독립 Depth·freshness·DDS/ACK·readback·Abort·목적지 제동은 유지하지만 일반 보행자 안전성 PASS가 아니다.

종점 이후110023 `STALE_COMMAND_BEFORE_APPLY`와 worker `EXIT_TIMEOUT`/`DDS_CLEANUP_NOT_CONFIRMED`는 각각 **DEFERRED_POST_DESTINATION_CONTROL_ISSUE / DEFERRED_CLEANUP_VERIFICATION_ISSUE**. Actor/World·CARLA·Windows 방화벽/WER 원복은 확인됐고 마지막WSL Running은 누수 확정도 전체 정리 PASS도 아니다. 이번에는 수정하지 않았다.

최신 [상세 인수인계](docs/PROJECT_HANDOFF_2026-11-11.md)와 [보존 색인](results/handoff/2026-11-11-functional-development-paused/README.md)을 먼저 읽는다. 운영359소스/설정·Git index·실측 원본을 유지하며 기존 문서는 아래 원문 그대로 보존한다. 모든 과거 실행 명령은 재사용 금지. 다음 실제시험이 새로 요청되면 당시 worker/DDS/포트/Windows 상태부터 새로 확인한다.

---

## 2026-11-09 F01 목표4·상한5 — 실행 전 권한 차단

**F01_TARGET4_LIMIT5_OFFLINE_PASS / ENTRY_PERMISSION_BLOCKED / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 이번 직접 실행 지시에 따라 F01 자유주행 목표4km/h와 sensor/GT 감독 상한5km/h를 분리했다. 전역20km/h·기존 Controller/PI·안전기한·NPC1m trigger/통로는 유지했다. 영향 검사 고유 Python3+PowerShell3=6개 최종PASS, 공식 합성 정상/Controller/apply/readback 각70·ACK210. 기존14개 전체/복합 전체 회귀는 반복하지 않았다. 초기 부분편집 fixture ERROR2 원본 보존·해당2개 재검증 완료.

새 Run `m4sr-live3-2fe1b6429fde46b5ada14a7852fe4ff5`, source346·helper6·직접 지시 원문 해시/유효 승인으로 정식 준비1회 호출. 19:58 KST Launcher `GetActiveTcpListeners` 접근 거부로 `LAUNCHER_PREFLIGHT_QUERY_FAILED` exit1. 읽기 전용 포트 조회의 정식 권한 상승 요청도 도구 정책 `sandbox_approval=false`로 자동 거절됐다. **WSL/UAC/CARLA/SR/DDS·실제 위험/제동/정지 모두0·NOT_RUN**, claim/실행 소진0, 실제 변경0·원복NOT_NEEDED(외부 현재 상태 독립확인 아님). 재시도0·우회0이며 이 준비 시도는 종료한다.

8파일 최소 수정, 시작581소스 중573동일. Git HEAD/index·기존 미커밋과 원본 보존. 실제 센서/물리/DDS 검증과 전체 M4 미완료 유지. 현재 차단은 사용자 일반 승인 부족이 아니라 정식 필수 조회가 금지된 도구 권한이다. 권한이 허용되는 환경의 새 후속 지시 전까지 실제시험·기존 준비 재사용·다른 기능을 자동 시작하지 않는다.

[최종 결과·변경 범위·오류 원본·실제 단계별 구분](results/analysis/2026-11-09-f01-target4-actual/README.md). 아래 과거 기록은 원문 그대로 보존한다.

---

## 2026-11-09 F01 실제 5km/h 단일시험 진입 준비

**F01_LOW_SPEED_ENTRY_OFFLINE_READY / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 기존 P1A/P1E Launcher·SR Actor/센서·독립 peer/core·ScenarioCoreBridge·단일 Controller·readback/원복을 재사용한다. 기본 비활성 `remote_pedestrian_stop_live5_v1`과 명시 `autonomy.scenario.pedestrian_endpoint.v1`을 추가해 기존 F01 정책·`PEDESTRIAN_STOP_HELD`를 실제 진입 경로에 연결했다. 구 F01/P1E/복합 계약은 유지한다.

저장 Town02 road12의 기존 P1A 직선, Ego+보행자1+기존 정적 monitor 구성이다. Ego1m 이동 뒤 SR NPC가 도로 내부 lateral4→0→4m를 이동한다. 5km/h 명목 정지 여유2.119512m·RGB/Radar 수평 시야 계산 PASS이며 실제 가림/검출/물리 제동은 미검증이다. GT는 배치/감독/독립 평가 전용이다.

고유 Python11 + PowerShell3 = **14개 최종 PASS**. Python21실행(17PASS/2FAIL/2ERROR), 최초 지도·XSD·종료평가·SR times 누락 실패 원본 보존·수정 완료. 새 공식 진입 흐름 정상/Controller/apply/readback **각70·ACK210**, 전진→신규 위험→감속/1초정지→소실 후 유지→정상 종료 제동·센서/worker 정리 PASS(외부 입력/World/Bus/운동 합성). 기존 F0127/ACK81·F01+P1E38/ACK114·신호우선 복합70/ACK210·P1A/P1E 공식 첫 요청 및 종료 평가 영향 회귀 PASS. 실제 SR 전체 import/Actor 제거/World 원복·CARLA 물리 및 DDS 성능은 실제 확인 필요다.

시작576소스 중562동일·14수정, 신규5. 기존 정책/Controller/0.2초/guard0.05초·Git HEAD/index 보존. 실제 CARLA/WSL/ROS DDS/UAC·새 실행 승인/소진 영수증/actual Run·Git add/commit/push0. 실행은 **새 직접 승인과 당시 gate 통과 전 차단**한다. 다음 후보는 5km/h·보행자1·시도1·서버1·재시도0의 F01 단일 실제시험이며 자동 시작하지 않는다. 전체 M4 및 LEFT s5/RIGHT465/R85/35kmh/20kmh 정속 결손·보류 유지.

[준비 구성·변경 파일·검사 원본·실제 잔여조건·승인 후보 범위](results/analysis/2026-11-09-f01-live-entry/README.md). 아래 과거 기록은 작성 당시 원문으로 보존한다.

---

## 2026-11-09 P1C + P1E + F01 공식 오프라인 종단 완료

**P1C_P1E_F01_OFFICIAL_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 기존 `autonomy.scenario.pedestrian_moving_lead.v1`의 signals/selection/pedestrian 및 명시 F01+moving_lead 선택을 재사용하여 세 기능의 동일 요청·ScenarioCoreBridge·단일 Controller 연결을 검증했다. 새 계약/정책/Controller는 추가하지 않았다. 운영 1파일에서 신호·선행차·보행자 근거/유지 상태와 최종 목표를 구분하는 진단 기록을 추가하고 다음 frame readback/END ACK 이후에만 완료 기록한다.

공식 센서 생성→콜백→운영 관측→strict codec·독립 peer/core→단일 Controller→SR apply/readback·END ACK→정지 유지·정상 종료 제동/정리: 신호 우선 **70주기/ACK210**, 보행자 위험 후 신호 **71주기/ACK213**. 합계 정상 요청/Controller/apply/readback **각141·ACK423**, 세션별 Controller 1개. GREEN2에서 lead 감속/정지/fresh 재출발, 이동 lead에도 RED 1초 정지, UNKNOWN/GREEN1 정지, GREEN2 후 lead 정지 유지, 이후 fresh lead 재출발을 확인했다. F01 이후 RED→GREEN2·lead 재출발·person 소실/UNKNOWN에도 정지 유지, 합성 속도 정지 1초·최종 제동 확인까지 1.10초다.

고유 **15개 최종 PASS**, 18회 실행(15 PASS·초기 검사 표현 FAIL2/API 실패 기대 ERROR1 원본 보존). F01 단독27/ACK81·P1E 단독214/ACK642·기존 복합38/ACK114 동일 PASS, P1C 공식 부모 결속/첫 요청/정리 2세션 영향 회귀 PASS. 신호/센서 결속·stale/중복/혼합·DDS 소실/지연·readback·소유권 차단 확인. 적용 API 예외는 전달 불명으로 **NOT_VERIFIED**를 유지하고 재시도/tick/재출발을 차단했으며 제동 성공으로 세지 않는다.

시작 운영/설정/검사/스크립트575개 중574개 동일·운영1변경·검사1신규. 기존 정책/Controller/codec/기한0.2초/guard0.05초·차체/충돌/2m·직선 lead 범위·Git HEAD/index/staged 보존. 외부 World/Actor·Bus·검출·센서/궤적은 합성이므로 실제 인식·물리 제동·DDS 성능 PASS가 아니다. 실제 자원 실행/실제시험 준비/승인/Run·Git add/commit/push0. LEFT s5 BLOCKED·RIGHT465 결손·R85/35kmh 보류·전체 M4 미완료 유지.

[적용 범위·A/B/C/D/E·검사/실패 원본·남은 결손](results/analysis/2026-11-09-p1c-p1e-f01/README.md). 이번 복합 기능 작업을 종료하며 다른 기능이나 실제시험 준비를 자동 시작하지 않는다. 아래 기록은 작성 당시 원문 그대로 보존한다.

---

## 2026-11-09 F01 + P1E 복합 대응 공식 오프라인 완료

**F01_P1E_COMBINED_OFFICIAL_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 기존 공식 센서·차량/person 관측을 같은 `autonomy.scenario.pedestrian_moving_lead.v1` 요청에 연결했다. 명시 `f01.lead_policy=moving_lead_hold_v1`에서 기존 선행차 거리/상대속도·MovingLeadHold 뒤 PedestrianStopHold를 적용하고, 기존 단일 Controller만 요청당1회 실행한다. 구 F01/P1E 계약과 직선 거리 의미·곡선 차단, 신호/곡률/목적지·안전기한은 보존한다.

복합 공식 생성→콜백→독립 peer/core·strict codec→단일 Controller→SR apply/readback·END ACK→정지 유지·정상 종료 제동/정리 **각38·ACK114**. 선행차만 있을 때 감속·정지·fresh 재출발, 움직이는 Ego에서 person 위험 target0, F01 후 선행차의 두 번째 재출발/관측 소실/UNKNOWN에도 정지 유지를 확인했다. 합성 속도 정지1초, 최종 제동 확인까지1.10초. 고유10 최종PASS(15회 실행·초기 연결 FAIL3 원본 보존). F01 단독27/ACK81·P1E 단독214/ACK642 동일 PASS, P1D 좌/우 공식 첫 요청 영향 회귀 PASS.

World/Actor·Bus·검출 backend·센서/궤적은 합성이며 실제 인식 정확도·CARLA 물리 감속·DDS 성능 PASS가 아니다. 기존 정책/Controller·Phase/기한·미커밋 작업·Git index 보존. 실제 CARLA/WSL/DDS/UAC·실제시험 준비/승인/Run·Git add/commit/push0. 원래 LEFT s5 BLOCKED·RIGHT465 결손·R85/35kmh 보류·전체 M4 미완료 유지.

[운영 연결·A/B/C/D 검증·회귀·실패 원본·한계](results/analysis/2026-11-09-f01-p1e-combined/README.md). 이번 복합 기능 작업을 종료하며 다른 기능을 자동 시작하지 않는다. 아래 기록은 작성 당시 원문 그대로 보존한다.

---

## 2026-11-09 F01 공식 오프라인 종단 연결 완료

**F01_OFFICIAL_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 기존 `PedestrianStopHold`를 새 명시 선택 `pedestrian_stop_hold_v1` 및 wire `autonomy.scenario.pedestrian_stop.v1`로 연결했다. 공식 GNSS/IMU/RGB/Radar factory·콜백·person/Radar 관측→strict codec·독립 peer/core→ScenarioCoreBridge·단일 Controller→SR 적용·다음 frame readback/END ACK→관측 소실 후 정지 유지→최종 제동·소유 센서 정리를 한 흐름으로 검증했다. 정상27/Controller27/적용27/readback27·ACK81, 단일 Controller1개, 합성 정지 관측~최종 확인1.10초. 자동 재출발 없음.

고유11 최종PASS(14회 실행·초기 종료 연결 FAIL1 원본 보존). F01 종료 사유를 Abort로 처리하던 공통 경계 연결을 수정했다. 영향 회귀는 P1A 전체420/ACK1260, P1C 센서 결속, P1D 좌/우·P1E 공식 첫 요청, 구 conflict codec이며 전수 반복하지 않았다. 기존 정책/Controller와 미커밋 작업·Git index 보존, 정상/Abort0.2초·guard0.05초·충돌/차체/2m 불변. 실제 자원·실제시험 준비/Run/승인·Git add/commit/push0.

World/Actor·Bus·검출 backend·궤적·센서 입력은 합성이므로 실제 인식 정확도/물리 감속/DDS 성능 PASS가 아니다. 공식 F01과 이동 선행차의 동시 원격 결합은 남아 있다. 원래 LEFT s5 BLOCKED·RIGHT465 관측 부족·R85/35kmh 보류·전체 M4 미완료 유지.

[적용 계약·운영 호출·검증 원본·남은 결손](results/analysis/2026-11-09-f01-e2e/README.md). 다음 단일 후보는 **기존 이동 선행차 제약과 F01의 공통 원격 결합 오프라인 개발**이며 이번에 자동 시작하지 않는다. 아래 기록은 작성 당시 원문으로 보존한다.

---

## 2026-11-09 monitor 배치 정책 결과

원래 LEFT s5는 목적지를 유지한 채 같은 차로 중심선 배치 여유 부족으로 BLOCKED. 유한 정책 구현·별도 s18 공식종단414/ACK1242·고유5최종PASS. RIGHT465 결손 유지, ACTUAL_NOT_RUN. [최신 인계](CHATGPT_HANDOFF_V2.md), [원본·판정](results/analysis/2026-11-09-monitor-policy/README.md). 실제 실행/준비·Git변경0.

---

## 2026-11-09 최신 결과 — 자동 생성 경로의 저장 근거 결속

**GENERATED_ROUTE_BINDING_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 저장 Town02·과거 실제 467/461 정지 waypoint·램프·카메라/차체 기록을 공통 계약에 연결했다. 별도 명시 LEFT(road5 s63→road8 s18) 공식 센서→독립 peer/core→단일 Controller→종점·정리 414주기/ACK1242, 종점0.20m 앞/1초 PASS. 과거 raw RGB4개 재처리, 두 신호 GREEN2 분리·차체8점·2m·잘못된 결속/readback 차단, 고유13 최종PASS(17회 실행). 실제 자원·새 actual 준비·과거 Run 실행·Git index 변경0.

원래 LEFT 종점의 monitor 배치와 RIGHT 신호465 관측 결손은 UNBOUND로 차단한다. STRAIGHT는 정적 결속·독립 계획 복원까지이며 전체 주행 흐름 완료로 세지 않는다. 현재 Actor/센서 재결속·실제 연속 RGB/가림·도색 정지선 실측은 미검증이다. P1A/P1E 완료판·기존 P1C/P1D·과거 실패/보류와 안전기한을 보존한다. 전체 M4 미완료다.

[단일 결과·검증 범위·원본·남은 결손](results/analysis/2026-11-09-generated-route-binding/README.md). 

아래는 작성 시점별 과거 원문이며 소급 변경하지 않는다.

---

## 2026-11-09 최종 오프라인 결과·개발 종료

**AUTO_ROUTE_GRP_E2E_OFFLINE_PASS_AND_SHARED_GAPS_REVIEWED / ACTUAL_NOT_RUN.** 실제 저장지도 GRP 직진/좌/우 생성·생성 LEFT489/ACK1467·P1A420/ACK1260·P1E214/ACK642 오프라인 종단 완료, 고유18 최종PASS. 실제 자원·새 실제시험 준비·Git변경0, 오늘 종료. 최신 미커밋만 기준이며 이전 실패/보류 원본 유지. [최신 인계](CHATGPT_HANDOFF_V2.md)와 [단일 결과](results/analysis/2026-11-09-final-offline/README.md)를 먼저 읽는다.

---

## 2026-11-09 최신 사용자 요청 — 출발·목적지 경로 계약 부분 연결

**AUTO_ROUTE_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 최신 P1D 미커밋 판본에 저장 지도 경로 어댑터와 별도 공통 경로 profile/schema를 연결했다. 명시 통로 재표본화→공식 센서→독립 JSON peer/core→기존 단일 Controller→종점·정리는489요청/ACK1467·종점앞0.20m/1초 PASS. 이 경로는 자동 탐색 결과가 아니다. 실제 GlobalRoutePlanner는 Windows NetworkX 누락으로 import에서 차단되어 자동 생성 직진/좌/우·생성 결과 E2E는 미완료다. 고유23 PASS+환경 차단1 ERROR(34회 실행), 기존 P1D LEFT506/RIGHT303·P1C759 전체 및 P1A/P1E 부분 영향회귀 PASS. 과거 실패·이번 초기 오류 보존, 실제 자원/새 실제시험 준비/과거 Run 재사용/Git index 변경0. [범위·결손·누락 파일 경로](results/analysis/2026-11-09-auto-route/README.md). 다음은 `networkx-3.4.2-py3-none-any.whl` 1개 확보 후 실제 GRP 생성 및 생성 결과의 공식 종단검증만 오프라인으로 잇는 단계다. 저장 통로 검증을 자동 생성 성공으로 대체하지 않으며 전체 검사 반복·실제시험 준비·보류 기능 자동 재개는 하지 않는다.

---

## 2026-11-09 최신 사용자 요청 — P1D 공통 계약·종단검증 완료

**P1D_COMMON_CONTRACT_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN.** 최신 미커밋 표준화 판본에서 P1D 공식 센서 생성·공통 부모 결속, 선택 계획 내용 검사, 회전 monitor 거리 의미, 유한 수집 기록 예산을 연결했다. LEFT506/ACK1518·RIGHT303/ACK909·각 종점앞0.20m/1초·정리, 고유28 최종PASS. 실제 자원/새 실제시험 준비/과거 Run 재사용/Git index 변경0. [범위·근거·남은 결손](results/analysis/2026-11-09-p1d-contract-e2e/README.md). P1C 전체 영향회귀는 통과했으며 P1A/P1E는 부분회귀 수준을 유지한다. 다음은 남은 미완성 기능의 단일 오프라인 개발 범위를 정하는 단계다. 실제시험 준비나 보류 기능을 자동 재개하지 않는다. 아래 과거 본문은 보존한다.

---

## 2026-11-08 최신 사용자 결정 — 공통 계약 표준화·오프라인 검증 완료

**COMMON_CONTRACTS_STANDARDIZED_OFFLINE / ACTUAL_NOT_RUN.** 새 직접 요청으로 이전 HANDOFF_ONLY 이후 공통 계약 구현·오프라인 검사만 진행했다. GNSS/IMU/RGB/Radar 결속·선택 P1E 계획 전달·정적 신호 계획 무결성 검사, 고유68 PASS·합성759주기/ACK2277. [결과·범위·한계](results/analysis/2026-11-08-standardization/README.md). 기존 미커밋/성공·실패/미승인 준비 Run은 보존하며 실제 CARLA/WSL/DDS/UAC·과거 Run 재사용은 승인되지 않았다. 다음 단일 개발은 P1D 공식 생성 경로의 오프라인 종단검증이며 후속 지시 범위로 진행한다. 아래 과거 기록은 보존한다.

---

## 2026-11-08 최신 사용자 결정 — P1C 보류·보존 / 새 Codex 인계

**P1C_PAUSED_PRESERVED / HANDOFF_ONLY.** 사용자는 현재 개발 중인 P1C를 버리지 않고 보류하며 새 Codex 대화로 개발 문맥을 인계하도록 지시했다. 아래 과거의 “새 단일시험 승인 요청/진행”은 자동 후속 지시가 아니다. 이번 요청은 개발·검사·실제시험 승인이 아니며 전체 프로젝트 폐기/롤백도 아니다.

현재 P1C 센서 결속·생성→종료 연결 수정은 고유29개 오프라인 최종PASS, 합성759주기/ACK2277이며 수정판 actual은 NOT_RUN이다. 새 준비 Run `m4sr-live3-50afc51e339f4cb1974e2eb7016f3480`과 helper·소스337 manifest는 미승인 초안 그대로 보존한다. 승인 필드 변경·claim·실행·과거 승인 재사용 금지. 향후 P1C 재개/새 실제시험은 새 사용자 지시와 당시 조건 대조가 필요하다.

P1A10/P1E 과거actual PASS, P1A20 정속유지 미달, P1C 과거 실패·신호복원FAIL, P1D actual 미완료, R85 교차차량/35kmh/보행자 보류, 목표20kmh 및 M4 미완료를 유지한다. 현재 미커밋 소스·설정·테스트를 기준으로 하며 HEAD/과거 ZIP으로 덮어쓰지 않는다.

이번 작업은 문서 누적·원본 수집·표준 ZIP 및 무결성 확인만 한다. 운영 코드/설정/테스트 변경·프로젝트 검사/재생·CARLA/WSL/DDS/UAC·Git index/commit/push·외부 업로드는 수행하지 않는다. 새 시작점: [2026-11-08 인계](docs/PROJECT_HANDOFF_2026-11-08.md), 전달 폴더 `results/handoff/2026-11-08-codex-transition/`. 아래 기존 본문은 보존한다.

---

## 2026-11-08 P1C 센서 결속·전체 흐름 오프라인 검증 / 새 승인 대기

**P1C_SENSOR_BINDING_AND_FLOW_OFFLINE_VERIFIED / ACTUAL_NOT_RUN.** 실제 부모·World/session/중복 검사를 유지하며 논리 RGB 계획→실제 Ego 부모 매핑을 수정했다. 생성자 이후 연결검사에서 자연GREEN 전에 소진되는 association 기록256개 한도를 확인해 P1C에만 기존1201요청 예산의 유한 기록 용량을 연결했다. 첫 실제 센서 원격제동 명령의 다음frame readback/END ACK 후에만 가속을 허용한다. Controller/codec/phase·0.2초/guard0.05초 불변.

현재29m P1C의 공식 sensor/session/actuation 생성자, 콜백·GNSS/IMU·RGB HSV·Radar, 독립 JSON peer/core·codec·단일Controller, 소비/apply/readback/ACK, RED1초·GREEN2·재출발·목적지1초 종료를 한 대역 흐름으로 통과: 정상각759·ACK2277·종점앞0.20m. **합성 World/센서/모델/Bus/시계이며 실제 주행·DDS 지연 PASS가 아니다.** 집중 고유29개 최종PASS(39회 실행; 초기 ERROR8/FAIL2 원본 보존). 337운영중5수정·332동일, 기존 성공·실패/미커밋·Git HEAD/index 보존.

새 Run `m4sr-live3-50afc51e339f4cb1974e2eb7016f3480`의 helper6·source337·공식 승인소비/경로검사 준비 완료. 승인초안false, claim/WSL/UAC/CARLA/DDS0. 다음은 자연신호10km/h 단일시험의 **새 직접 승인**이며 이전 Run/승인 재사용 금지. [수정·전체흐름·제한·정확한 승인범위](./results/analysis/2026-11-08-p1c-sensor-flow-fix/README.md). P1A/P1E 과거성공·P1A20정속미달·P1C실패·P1D실제미완료·R85/35/보행자보류·M4미완료 유지.

---

## 2026-11-08 P1C 자연 신호 실제 — 차체 통과 / RGB–Radar 부모 결속 차단

**P1C_NATURAL_RED_BODY_PASS_SENSOR_BINDING_BLOCKED.** Run `m4sr-live3-818f0a8904964965a2dee17af95b6c7a`. 자연RED55tick/2.750000041sim초·RPC/ClearNoon·두Actor차체8꼭짓점/안정화PASS. RGB plan부모session-hero와Radar actual부모112 불일치로 `FrontShadowCollector` 생성중 안전중단. 센서4개생성·Abort callback각1, RGB판정/추론0;DDS HELLO→READY만PASS, 정상step/consume/apply/readback/ACK0·주행/GREEN2/종점NOT_RUN. Abort명령 다음frame확인8.703093ms PASS(물리제동성능 아님). SR/peerexit1·core/worker/서버/holderexit0, 신규Actor0/초기111보존·동일World설정/날씨/view복원PASS. 신호변경0/복원NOT_NEEDED, UACApply1/Restore1exit0·독립Windows원복PASS·최종WSLStopped·잔존0. 실제1/재시도0·337소스보존·운영변경/검사반복/Git변경0·승인소진. 다음은P1C 계획/실제센서 부모식별 연결의 최소수정; 새실제시험 별도승인. [원본·판정·근거](results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-03/README.md). 과거실패·P1A/P1E성공·P1D미완료·R85보류·M4미완료 유지.

---

## 2026-11-08 P1C 차체 배치 수정 — 신규 실제시험 승인 대기

**P1C_BODY_LANE_OFFLINE_FIXED / ACTUAL_NOT_RUN.** 저장XOSC+동일Town02 Map 국소재구성에서 monitor113 중심s1의 첫이탈vertex4가(224,1,188), 허용(5,1,-1) 밖임을 확인. 실제 첫vertex미기록은 유지. P1C monitor s3·종점s11/약29m로 최소조정, 허용차로/안전기준유지. 각8점PASS·기존오차경계 최소gap2.021934m>2m. 최초/실패차체 actor/role/frame/expected-observed 기록. 고유Python12PASS(첫lxml환경ERROR1보존·해당검사만재확인), 신규entry5PASS. 운영5파일변경/332보존·Controller/tick/기한불변. 새Run `m4sr-live3-818f0a8904964965a2dee17af95b6c7a`·337source/helper6·미승인초안 준비, WSL/CARLA/DDS/UAC/실제주행/claim/Git변경0. 다음은 별도신규승인후P1C자연신호10km/h단일1회; 성공후P1D좌→우/5기능통합 우선. [수정·근거·승인범위](results/analysis/2026-11-08-p1c-body-lane-fix/README.md). 과거P1C실패·P1A/P1E성공·20정속미달·R85보류·M4미완료 유지.

---

## 2026-11-08 P1C 자연 신호 실제 — RED 확보 PASS / 주행 전 차로 검사 차단

**P1C_NATURAL_PHASE_ACQUIRED_DRIVING_BLOCKED.** Run `m4sr-live3-0cf2c84881aa4f2b8dd9595c5392970a`. 자연RED 112tick/5.600000083sim초 확보·다음frame확인PASS, 신호변경0/복원NOT_NEEDED. 차량2대 생성 후 첫 준비 `_collect→body_geometry`에서 `TURN_BODY_LANE_NOT_APPROVED`; 실패 waypoint/꼭짓점 미기록으로 세부원인UNKNOWN. 실제RGB·GREEN2·주행·재출발·종점·원격step/consume/정상apply/readback/ACK 모두0·NOT_RUN. Abort full-brake 다음frame확인18.162143ms PASS(물리정지 검증 아님). SR/peerexit1·core미생성;인지worker추론0/exit0·서버/holderexit0. 신규Actor0/초기111보존·동일World/settings/weather/view복원PASS. UACApply1/Restore1exit0·방화벽/WER독립원복PASS·Ubuntu최종Stopped·잔존0. 실제시험1/재시도0·337소스보존·운영변경/검사반복/Git변경0·승인소진. 다음은 P1C 승인차로와 실제차체 waypoint 결속의 최소 수정; 이번 실행을 반복하지 않는다. [원본·판정·증거](results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-02/final/README.md). 과거실패와P1A/P1E성공·P1D미완료·R85보류·M4미완료 유지.

---

## 2026-11-08 P1C 자연 위상 확보 — 새 저속시험 승인 대기

**P1C_NATURAL_PHASE_GATE_OFFLINE_CONNECTED / ACTUAL_NOT_RUN.** P1C opt-in에서 Ego생성 전 동일 SR thread/InitializationClient로 신호467 자기RED를 제한적으로 확보한다. 실제3controller/G10Y3R2/frozenfalse·동일World·freshframe/시계·전환 확인, 최대911tick/45.55sim초 후 차단. 다음frameRED재확인·첫정상RGB RED/잔여20.3초·RED정지1초·fresh RGB GREEN2 유지. 신호 setter/freeze/reset0·변경0일 때만 NOT_NEEDED. 기존 초기8틱·정상60초/1201요청·.2제어/.2Abort/.05guard·600wall/정리20 유지, PRE_EGO부터 제어구간120sim초 별도감시. 과거 신호복원FAIL을 소급하지 않는다.

집중 Python고유9/9·PowerShell3/3 PASS, 최초 임시로그 대역오류보존·영향검사만 재확인. 새Run `m4sr-live3-0cf2c84881aa4f2b8dd9595c5392970a` 최종337source/helper6·argv/저장경로·읽기전용Launcher/방화벽/WER 확인. **승인false·claim/WSL/CARLA/DDS/UAC/실제주행0**. 최종준비 `results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-02/final/`; 첫draft보존·대체표시. 기존 미커밋/과거원본/Git HEAD·index보존, P1A/P1E과거성공·P1A20정속미달·P1D미완료·R85보류·M4미완료 유지. [구현·검사·새 승인범위](results/analysis/2026-11-08-p1c-natural-phase-gate/README.md). 다음은 신규승인후 저속1회이며 자동실행하지 않는다.

---

## 2026-11-08 P1C 자연 신호 주기 — 오프라인 연결 완료

**P1C_SIGNAL_ENVIRONMENT_OFFLINE_READY / ACTUAL_NOT_RUN.** 기존 P1C opt-in을 `NATURAL_CYCLE_READ_ONLY_V1`로 연결했다. freeze/set_state/set_*_time/reset_group0, 새 tick/대기루프0. 실제 그룹의 서로 다른 controller·대상 활성 RED elapsed·나머지 대기 RED/elapsed0를 확인하고 기존 SR 초기 tick 뒤 진행을 검증한다. 첫 적용 전 RGB fresh RED와 잔여 RED≥접근·정지20초+여유0.3초를 재확인한다. 자연 GREEN 최대대기35초, RGB fresh GREEN2·단일 Controller·.2제어/.2Abort/.05guard 유지. 해당 시작 위상/시간이 없으면 출발하지 않는다. 계산된 약32초 구간은 조건부 모델이며 실제 도달시간/초기위상은 미검증이다.

환경 변경0의 종료는 NOT_NEEDED이며 과거 신호복원FAIL을 소급하지 않는다. 고유9 PASS(신규6·영향3), 최초 대역의 package/run_id 누락 오류는 보존하고 해당2건만 수정·재확인. 운영337개 중332개동일/필수5개변경·관련검사1, 과거actual원본392해시일치. 실제자원/새actualRun·승인/Git변경/ZIP0. P1A/P1E 과거성공·P1D미완료·R85보류·M4미완료 유지. 다음은 **새 Run·신규 직접 승인에서만 P1C10 자연신호 단일시험**이며 이번에 준비물은 생성하지 않았다. [변경·검사·실제 조건](results/analysis/2026-11-08-p1c-signal-scope-fix/README.md).

---

## 2026-11-08 P1C 신호 readback 오프라인 보완 — 실제 준비 결손 유지

**P1C_SIGNAL_ENVIRONMENT_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 운영 2파일·관련 검사 1파일 수정. RED 요청을 기존 SR 초기 tick 전, 새 snapshot 확인을 tick 후·Ego spawn 전에 연결했다. GREEN 전환은 기존 제동 주기를 유지하며 다음 SR frame에서 확인하고 RGB fresh GREEN2를 계속 요구한다. 신호 원복 요청→기존 World 복원→새 관측 확인을 분리하며 stale/부분 불일치/서버 불능은 RESTORE_NOT_VERIFIED다. 추가 tick·wait·sleep·재시도 없음.

공식 CARLA0.9.16에서 getter의 cached snapshot 및 TrafficLight.freeze의 전역 FreezeAllTrafficLights 호출을 확인했다. 그룹 전용 권한에서 전역 동결을 제거했고, 초기 frozen=false이면 변경·Ego 생성 전 P1C_GROUP_FREEZE_NOT_SUPPORTED로 차단한다. 따라서 다음은 **그룹 범위 RED 고정 방법/소유권 해결**이며 새 actual 준비 완료가 아니다. 과거 실제 불일치의 세부 원인은 미기록으로 UNKNOWN·신호 복원 FAIL 유지.

집중 고유14 PASS(유효 실행23·변경 영향 중복9), 최초 테스트 클래스 지정 loader ERROR1 원본 보존. 기존 actual 원본392개 해시 일치, 운영 manifest337개 중335개 동일/2개 이번 변경, P0·phase runtime 바이트 동일. 실제 CARLA/RPC/WSL/ROS/DDS/UAC·새 Run/승인·Git 변경·ZIP0. P1A/P1E 과거성공·P1A20 정속미달·P1D실제미완료·R85보류·M4미완료 유지. [변경·검사·잔여조건](results/analysis/2026-11-08-p1c-signal-readback-fix/README.md).

---

## 2026-11-08 P1C 실제시험 — 신호 환경 확인 실패 / 주행 미실행

**P1C_ACTUAL_ENVIRONMENT_BLOCKED.** Run `m4sr-live3-d8166738b3094779908ad7b9252b8999`. Town02 RPC·정적신호467결속PASS 후 차량생성 전 `P1C_RED_APPLY_READBACK`. 신호그룹복원도 READBACK_MISMATCH3건으로 **FAIL**, 값/관측frame미기록으로 근본원인UNKNOWN. 주행/RGB신호/GREEN2/종점·DDS/Controller/apply/readback 모두NOT_RUN(0회). 기존SR/peer호스트exit1·core0·인지worker모델로드만/추론0/exit0. World/settings/weather/view복원PASS·신규Actor0/초기111보존·서버exit0·포트/소유프로세스0. UACApply1/Restore1exit0·방화벽/WER독립복원PASS·holderexit0·후속UbuntuStopped. 신호복원FAIL은 유지하며 추가실행/검사/운영변경/Git변경0,337소스보존. 승인소진·재시도금지. 다음은 signal환경 적용/원복 readback 시점의 최소 수정; 별도요청 전 실행하지 않는다. [원본과 판정](results/analysis/2026-10-12-m4-system-integration/p1c-live-01/README.md). P1A/P1E 과거성공·P1D실제미완료·R85보류·M4미완료 유지.

---

## 2026-11-08 P1E 저속 이동 선행차 실제 PASS

**P1E_LOW_SPEED_ACTUAL_PASS.** Run `m4sr-live3-28e911310ecc43df8e6ed46887614f33`에서 RGB/Radar 선행차 이동→감속→정지→신규 관측 재출발과 Ego 대응을 실제 확인했다. Ego 총 진행12.162524m·최고9.081973km/h, 최소범퍼간격3.277470m. 양 차량/센서속도≤0.2m/s 정지1.050초·간격3.277~3.294m 후 신규 선행차 이동관측으로 재가속·1.018761m 재접근했다. DDS/단일 Controller.step/consume/apply/다음frame readback 각각264, ACK792. 정상13.20simulation초, CYCLE 평균73.630ms·최대98.044ms, RTT 평균13.810ms·최대29.476ms,0.2초 위반0·Abort0.

정상종료 full-brake API/다음frame 확인37.414ms(중간 물리정지와 종료명령 확인은 별개). 신규 Actor잔존0·초기111 Actor ID보존·동일World14720325590152526775·지도load0·settings/weather/view 복원PASS. SR/peer/core/인지worker/서버/holder exit0, 강제종료0. UAC Apply1/Restore1 exit0·방화벽양Store/WER 독립원복PASS, holder STOP LF 후 즉시Running/후속UbuntuStopped 구분. 실제시험1·재시도0·실행중 운영변경0·334소스해시 일치·Git변경0. 이번 actual에서 기존 검사를 재실행하지 않았다.

20km/h 이동선행차·신호통합·반복평가·비상Abort 실제검증으로 확대하지 않는다. P1A 기존 판정·P1C/D actual NOT_RUN·R85보류·M4전체미완료 및 과거실패 원본을 유지한다. [상세 원본과 판정](results/analysis/2026-10-12-m4-system-integration/p1e-live-01/README.md). 승인 소진: 이 Run 재사용 금지. 새 기능/실제시험은 새 지시 범위로만 진행한다.

---

## 2026-11-07 P1A 20km/h 실제 — 도달·목적지 정지 PASS / 속도 유지 미달

**P1A_20KMH_ACTUAL_PARTIAL_CRUISE_HOLD_NOT_PASSED.** Run `m4sr-live3-69555df531f64ad49b4ed20abd43bf57`에서실제59.752554m·최고GT22.150947km/h,목적지0.247444m앞두속도0연속1초정지. step/consume/apply/다음frame각326·ACK978,CYCLE최대93.943ms·기한위반0·Abort0. 목표20은206요청/10.25sim초유지되나실제속도17.288~22.147km/h변동(가속2초이후),19~21대역최장0.200초로사전3초유지미달.22.x자체FAIL/Abort아님·25주의0. 최초미충족은정상종료후성능평가이며원본FAILED_OR_INCOMPLETE/peerexit1유지.

신규Actor0·World/settings/weather/viewRPC복원PASS,core/인지worker/서버/holderexit0,강제종료0,UACApply1/Restore1exit0·독립원복PASS,최종UbuntuStopped. 실행중소스변경0·324해시일치·자동재시도0·Git/P1B/기타기능0. 기존10km/hPASS와R85보류원본보존. 다음은저장326요청으로20목표에서속도변동원인을최소오프라인확인;새실제시험은별도승인. [전체수치·원본·판정·ZIP](results/analysis/2026-10-12-m4-system-integration/p1a-20kmh-01/README.md). 아래과거본문보존.

---

## 2026-11-07 P1A 실제 저속 목적지 주행 PASS

**P1A_ACTUAL_LOW_SPEED_PASS.** 새 Run `m4sr-live3-3872de9e2f694931a9c1821e842e9f4a`에서 원격 DDS/Controller로 실제39.751466m 주행, 최고GT9.868978km/h, 종점오차0.248535m·센서/GT속도0 연속1초를 확인했다. step/consume/apply/다음frame readback 각367, ACK1101, .2초 기한위반0·Abort0. Actor 신규0·동일World/settings/weather/view 복원, SR/core/worker/서버exit0, 최종WSLStopped. 최초 Restore취소 원본을 보존하고 사용자의 추가 원복전용 승인1회로 exit0/독립원복PASS를 확인했다. 실제시험1·재시도0, 운영변경0·기존30검사 반복0·Git변경0.

이번 성공은 **10km/h 직선 목적지 주행에 한정**한다. 20km/h·다른 네 기능·비상Abort 일반검증은 미완료이며 추가 실행은 별도 지시/승인이 필요하다. [원본·수치·복구 이력·증거](results/analysis/2026-10-12-m4-system-integration/p1a-low-speed-02/README.md). 아래 이전 본문은 보존한다.

---

## 2026-11-07 P1A 첫 저속 실행 연결 및 준비 차단

**P1A_ACTUAL_PARTIAL_OR_FAILED.** 신규 opt-in 실제 연결·집중23 PASS/XSD PASS 후 새 승인 Run `m4sr-live3-c13423a0ab36413ebf73b3bc2e729468`으로 WSL1·UAC Apply1을 수행했다. Apply 자식 exit1로 CARLA/SR/DDS/주행0·NOT_RUN. 진단 폴더가 기존 허용 루트 밖인 계약 위반을 확인했고(실제 자식 stderr 미기록), 허용정책은 유지한 채 같은 검사를 WSL/claim/UAC 전에 호출하도록 사후 최소 수정2파일·집중7 PASS. 재시도0. 방화벽 양 Store 전후동일·WER없음, Restore불필요/미실행, holder exit0·최종UbuntuStopped. 실제 P0 Abort 검증 및20km/h는 미완료다.

다음은 **기존 진단 허용 루트 내부의 새 준비 폴더·새 manifest/Run/승인으로 P1A 저속 단일시험**이다. P1B 우선 지시보다 최신 사용자 실제주행 우선 지시를 따른다. 기존 기본 경로·과거 성공/실패·R85 보류·Git 이력/index를 보존했다. [변경·원본·집중검사·실행 및 정리 결과](results/analysis/2026-11-07-p1a-live-entry/README.md). 아래 본문은 이전 원문이다.

---

## 2026-11-07 P1A — 기본 비활성 원격 경로·목적지 정지 연결

**P1A_REMOTE_ENDPOINT_OFFLINE_CONNECTED / actual NOT_RUN.** 명시적 `remote_prepared_endpoint_v1`에서 기존 Route·endpoint_target·EndpointCompletion·단일 Controller를 원격 codec/core → SR sole apply → 다음 frame readback/END ACK → 목적지 종료로 연결했다. 실제 정지 monitor Actor의 소유권·충돌·최소gap 감독은 유지하며 gap을 endpoint 성공으로 쓰지 않는다. 새 profile은 기본 및 actual 비활성, 실제 승인 허용목록은 미확장이다.

최종 신규 집중25/25 PASS, 관련 기존 회귀85개 PASS. 기존 R84 `__new__` 대역의 driving 필드 누락1개는 변경 전후 동일 ERROR로 보존했고 생성자 기본값을 제공한 동등 검사는 PASS했다. 전체 오류 이력을 모두 PASS로 바꾸지 않는다. 대역 정상25요청/step/consume/apply/readback·ACK75·종점21표본/연속1초를 확인했으며 실제 DDS/센서/주행 성공이 아니다.

시작 운영536개(기존535+P0검사1) 중11개 수정·525개 바이트 유지, 신규4개. P0 tick_returned 함수와 PacedWorld.tick 바이트 동일, phase 파일에는 endpoint 정상 종료 사유만 추가했다. 기존 P0 68검사·163/threaded 재생을 반복하지 않았다. native tick 지연 원인 UNKNOWN·실제 Abort 제동 NOT_VERIFIED, 20km/h 실제 달성 NOT_RUN을 유지한다.

다음 단일 작업은 **P1B TARGET_20_V2 평가 정책의 별도 오프라인 구현**이다. 이번에는 ≥25km/h caution/22.x 정책, 다른 기능, actual 승인·Run 영수증을 만들지 않았다. R85 교차차량/35확장 보류 및 보행자 제외를 유지한다. 실제 CARLA/RPC/ROS2/DDS/WSL/UAC·Git add/commit/push 0회. 기존 V1·P0 증거·과거 성공/실패·미커밋 작업은 보존한다.

상세: [P1A 구현·검사·잔여 조건](results/analysis/2026-11-07-p1a-remote-endpoint/README.md). 아래 이전 본문은 원문 그대로 보존한다.

---

## 2026-11-07 P0 tick 반환 순서 최소 수정 — 오프라인 완료

**P0_TICK_RETURN_OFFLINE_FIXED.** 사용자 제공 후보와 현재 기준 소스 해시가 일치하여 `PhaseContract.tick_returned`에 동기 기한 검사 13줄만 삽입했다. guard가 아직 fault를 표시하지 않아도 기한 초과 NORMAL 반환은 World 조회 전에 차단한다. 유효한 native 반환은 미검증 snapshot으로 기록하고 기존 소유자 제동 경로로 반환한다. 정상/Abort 0.2초, guard 0.05초, strict `>`, 단일 tick 및 재개 금지는 유지한다.

적용 전 후보 6개는 3 PASS/3 FAIL로 결함 재현, 적용 후 집중 고유 **68/68 PASS**(신규 P0 7·기존 관련 61). 기존 운영 535개 중 1개 수정·534개 원문 유지, 신규 검사 1파일. 실제 CARLA/ROS2/DDS/WSL/UAC·새 Run/승인·Git add/commit/push 0회다. native RPC 지연 원인은 UNKNOWN, 실제 Abort 제동은 NOT_VERIFIED, 수정판 actual은 NOT_RUN이다. 과거 실패/성공과 인계 ZIP을 보존한다.

최신 사용자 지시에 따라 다음 단계는 **보행자를 제외한 5개 기능의 원격 통합 개발**이며 이번에는 시작하지 않았다. 과거 F01 보행자 우선 추천보다 이 결정이 우선한다. 최종 목표20km/h·R85 교차차량/35확장 보류는 유지하며 이번 P0 수정으로 전역 속도 정책을 변경하지 않았다.

상세: [P0 적용·검증·잔여 문제](results/analysis/2026-11-07-p0-tick-return-patch/README.md). 아래 과거 본문은 원문 그대로 보존한다.

---

## 2026-11-06 F01–F06 현행판 Phase 0 — 안전 경계 공백 확인

**PHASE0_BLOCKED_WITH_GAPS.** 현행 운영 파일535개는 인계판과 동일. 기존 집중 검사114/114 PASS. 별도 tick 반환 순서 대역4사례 중3개 기대 충족,1개에서 P0 공백 확인: CYCLE 기한이 지났어도 guard가 아직 fault를 표시하지 않았으면 `PhaseContract.tick_returned`가 기한 검사 전에 World 조회 경계에 진입한다. native RPC 실제 지연 원인은 UNKNOWN, 실제 Abort 제동은 NOT_VERIFIED다. 운영 코드·설정·테스트 원문 수정0.

새 전역 속도 정책은 목표20km/h,22.x 일시 초과 자체는 FAIL/주의 아님,≥25km/h SPEED_CAUTION 및 원인 분석이며 자동FAIL/Abort 아님. 신호·보행자·lead·곡률·종점·고장 대응의 더 낮은 제약은 유지한다. 구판21 기준과 과거FAIL 원본은 보존한다. R85 교차차량/35확장은 보류하고 공유 소스는 유지한다.

이번 첨부 요청은 기존 문서 인계 이후의 안전한 오프라인 검사만 추가 승인했다. CARLA/WSL/ROS2/DDS/UAC 실제 실행0, 새Run/승인 영수증0, Git 이력/index/branch 변경0. 다음 권장 작업은 **scenario_phase.py:PhaseContract.tick_returned의 동기 기한 확인 순서 최소 수정과 관련 대역 회귀**다. F01 person 귀속 연결은 그 다음이며, 이번에는 어느 수정도 실행하지 않았다.

상세 보고: [현재판 감사](results/analysis/2026-11-06-f01-f06-phase0/01_CURRENT_WORKTREE_AUDIT.md), [F01–F06 연결](results/analysis/2026-11-06-f01-f06-phase0/02_F01_F06_EVIDENCE_MATRIX.md), [새 속도 정책 설계](results/analysis/2026-11-06-f01-f06-phase0/03_SPEED_POLICY_20KMH_V2.md), [다음 최소 수정안](results/analysis/2026-11-06-f01-f06-phase0/04_PRIORITIZED_PATCH_PLAN.md). 아래 과거 본문·판정과 인계 ZIP은 그대로 보존한다.

---

## 2026-11-06 최신 결정 — R85만 보류 / 전체 프로젝트 개발 계속

**R85 교차차량 개발은 보류·보존하고, 다른 기능 개발은 계속한다. 최종 목표속도는20km/h, 35km/h 확대는 보류한다.** 아래 과거의 전체 PAUSED·교차차량부터 재개·최종35km/h 지시보다 이번 사용자 결정이 우선한다. 공유 소스 삭제·전체 rollback은 하지 않는다.

현재 작업은 읽기 전용 조사·문서·원본 복사·인계 패키징만이다. 기능 수정·프로젝트 검사/재생·CARLA/WSL/DDS/UAC·Git 변경·업로드0. 이후 실제 실행에는 새 명시적 승인이 필요하며 과거 예산을 재사용하지 않는다. [전체 프로젝트 인계](docs/PROJECT_HANDOFF_2026-11-06.md)를 새 채팅 시작점으로 사용한다. 다음 추천은 기존 person 생산기·DDS·원격 정지를 재사용한 **단일 보행자 정지 전용 시나리오·판정 연결**의 오프라인 개발이다. 이번에는 해당 개발을 실행하지 않았다. 과거 성공/실패와 당시 판본·본문은 아래에 그대로 보존한다.

---

## 2026-11-06 재개 앵커 — 개발 PAUSED

현재 개발은 **PAUSED**. 작업 재개 전 [중단 시점 재개 기록](docs/PROJECT_RESUME_2026-11-06.md)와 최신 HANDOFF를 읽는다. 이번 인계는 문서 보존만 승인하며 3.7m 적용·기능검사·실제시험을 승인하지 않는다. 아래 과거 지침과 본문은 보존한다.

## 2026-11-04 — 11월 활성 개발 운영 기준

현재 작업 방식은 [개발 운영 기준](docs/DEVELOPMENT_WORKFLOW_NOV2026.md), 상세 현재 상태·잔여 작업·일정은 [활성 완료 계획](docs/NOV2026_DELIVERY_PLAN.md)을 먼저 읽는다. 아래 과거 기록과 V1/V2 본문은 보존한다. 이번 전환은 문서만 변경했으며 개발·실행 대기, 신규 실제시험 예산은 0회다. 다음 개발과 실제시험은 각각 새 사용자 요청·승인 범위를 따른다.

---

# 활성 HANDOFF 운영 — 2026-10-11 전환

작업 시작 시 이 규칙과 함께 루트 `CHATGPT_HANDOFF_V2.md`를 최신 활성 인계로 읽고 PROJECT.md/STATUS.md/NEXT_ACTIONS.md 및 실제 파일을 확인한다. `CHATGPT_HANDOFF.md`는 V1 과거 원문 보존용이며 이름 변경·삭제·새 결과 누적을 하지 않는다. 이후 개발 결과와 현재 진행 상태는 V2에 기록하고 필요할 때 V1/원본 보고서를 조회한다. 과거 문서의 실행 승인과 준비 답변을 새 실행 승인으로 재사용하지 않는다.

---

# 지속 작업 규칙

이 프로젝트에서 Codex는 기본 소스코드 수정자이자 학부생의 개발 튜터다. 한국어로 설명하고 처음 등장하는 용어는 짧게 풀어 쓴다. 학생의 경험, 이름, Git 작성자, 학교 계정은 추정하지 않는다. 이전 대화나 다른 프로젝트 기억을 근거로 삼지 않는다.

## 작업 시작

1. 이 파일, PROJECT.md, STATUS.md, NEXT_ACTIONS.md를 읽는다.
2. 실제 파일, Git 상태, 미커밋 변경, lock 흔적을 확인한다. 다른 작업을 덮어쓰지 않는다.
3. 현재 milestone(검증할 개발 단계)에 맞는 최소 작업만 한다. 이전 작업을 무조건 다시 시작하지 않는다.

## 구현과 범위

- M0 완료 결과를 보존한다. A 방향과 조교 답변의 문서 반영은 승인됨. 코드 구현·설치 착수는 후속 요청과 권한 범위를 확인한다. 재초기화하지 않는다.
- 사용자에게 여러 파일 생성/코드 복사를 맡기지 말고 프로젝트 내부에서 직접 구현하고 검증한다.
- 핵심은 실제 폐루프 시뮬레이션(제어 결과가 다음 판단 입력으로 돌아오는 실행). mock 테스트, 정적 데이터 평가, autopilot 실행을 본체 완성으로 보고하지 않는다.
- CARLA 객체는 adapter 밖으로 내보내지 않는다. 측위와 관측을 분리하고 source, 시뮬레이션 시각/frame, validity를 보존한다. Ground Truth를 센서 인식으로 부르지 않는다.
- 작은 Python 모듈과 표준 unittest를 유지한다. 핵심 import/테스트는 CARLA·ROS2 없이 동작해야 한다. ROS2는 통신 계층으로 추가한다.
- 기본 방향은 CARLA + Python 직접 판단·제어 + ROS2 + OpenSCENARIO다. ROS2 최소 연결과 호환 ScenarioRunner/OpenSCENARIO 최소1개 실제 실행 계획을 유지한다. Autoware는 현재 기본 구성에서 제외하며 기능·통합 이점이 구축/통합 난이도·기간·직접 기여·분석 가능성·수업 적합성에 비추어 가치가 있을 때 재검토한다. 도구 개수 자체를 목표로 삼지 않는다.
- 결정 순서: 프로젝트 목표와 직접 구현 범위 확인 → 사용할 소프트웨어 스택 결정 → 각 프로그램의 호환 버전 조사 → OS/실행 환경 결정 → 필요한 설치 승인 → M1 실제 실행. Humble은 조교 권장이지 설치 확정이 아니다.
- 초기 Ground Truth 판단·제어 검증은 사용자 전달 조교 답변에서 긍정적으로 확인됨. 최종 센서 인식 범위는 별도 판단하며 정답 입력과 센서 인식을 구분한다.
- 내부 단위 m, m/s, s, rad와 좌표 변환 책임을 유지한다. 앞 차량은 같은 경로·방향·차량 크기 기준, 신호 거리는 정지 경계 기준이다.
- 대상 없음과 관측 실패를 구별한다. 신호/앞 차량 제약은 함께 계산하고 더 보수적인 속도 및 모든 이유를 남긴다.
- 빈 결과, 미구현, NOT_RUN을 성공으로 위장하지 않는다. 실제 CARLA 결과와 mock 결과를 분리한다.
- M1 이후 tick(시뮬레이션 한 단계) 주체는 하나, 고정 시간 간격/버전/지도/seed/초기조건을 기록한다. timeout·중단·자기 actor만 정리·설정 복원 규칙을 지킨다. 동일 seed만으로 완전 재현을 주장하지 않는다.
- 제어/Safety Guard는 시뮬레이션에서 검증하며 실차 안전 보장으로 표현하지 않는다. M3 이후 확장은 일정과 안정성 검토 후 승인된 하나씩만 한다.

## 권한

프로젝트 내부 비파괴 문서·코드 생성, 읽기 환경 검사, 작은 로컬 테스트는 허용됨. 큰 설치(CARLA/UE/ROS2/CUDA), 드라이버/관리자 시스템 변경, WSL/OS/디스크 변경, 대용량 다운로드/유료 클라우드, GitHub 생성/공개/push, 삭제·대규모 덮어쓰기·다른 폴더 수정·선택 기능 추가는 별도 승인 필요.
토큰/비밀번호/SSH 키 수집·저장 금지. 전체 디스크/환경변수 무차별 검색 금지. 전역 Git 작성자 설정 금지. reset --hard/clean/force push 금지. 수업 원본/대용량 파일은 Git에 넣지 않는다.

## 작업 종료

발표용 자료를 기능 개발과 함께 확보한다. docs/PRESENTATION_EVIDENCE_PLAN.md에 따라 도식의 설계/구현/검증 범위를 구분하고, 적절한 실제 CARLA 단계에서 렌더링 화면과 같은 실행의 로그·수치를 보존한다. 별도 GUI나 발표 꾸미기를 선행 과제로 추가하지 않는다. 미실행 장면/성능을 완료처럼 표현하지 않는다.

적절한 테스트를 실행한 뒤 STATUS.md, NEXT_ACTIONS.md를 실제 결과로 갱신한다. docs/DEVELOPMENT_LOG.md는 누적하고 설계 변경은 docs/DECISIONS.md에 추가한다. 반복 실패는 원인 가설·증거·새 진단을 기록하며 맹목 재시도하지 않는다.
응답은 [현재 단계], [실제로 수행한 일], [검증 결과], [학생이 이해해야 할 핵심], [지금 내가 해야 할 행동 1개], [다음 작업 시작 문장] 순서. 실제 명령/종료 코드/미실행 CARLA를 구분한다. 학생 행동은 하나로 좁힌다. 자동 후속 작업이나 알림을 약속하지 않는다.

## 2026-11-02 재개74 추가 운영 지시

- 이미 명시적으로 승인된 실행 범위에서 관찰 준비·PC 앞인지·진행 여부를 대화로 재질문하지 않는다. 필요한 시작 안내만 한다. 기존의 명시적 관찰 면제 경로를 사용하고 실제 관찰이 확인되지 않았으면 `observation_ready=false`, `observation_status=NOT_CONFIRMED`를 유지한다. 과거 관찰 답변을 재사용하거나 true로 위조하지 않는다. 관찰 재확인을 요구하는 과거 지침보다 이 사용자 지시가 우선한다.
- 정식 OS UAC, 도구의 필수 권한 절차, 범위를 벗어난 새 작업 승인은 유지한다. 원복 미확인 상태의 새 실제시험 금지와 단일 실행예산·소유권·제동·원복 조건은 완화하지 않는다. 과거 UAC 취소에 대한 자동 재요청 권한을 새로 부여하지 않는다.
- 시험 배치 또는 실제 시도 종료마다 기존 수집 도구로 통합 진단 ZIP을 전달한다. 성공뿐 아니라 준비 차단·부분 실행·오류·원복 대기도 포함한다. 원복 대기 시 PARTIAL 패키지를 제공하고 후속 결과는 새 패키지로 추가하며 기존 ZIP을 덮어쓰지 않는다. 제동·정리보다 수집·압축을 앞세우지 않는다.
- 실행 직전 실제 manifest에 해당하는 소스·설정·helper·사용 테스트 사본과 해시를 보존한다. 원본 stdout/stderr·명령·종료코드·receipt·센서/phase/명령/readback/timing, 최초 오류, 사후 수정 diff, 최신 HANDOFF, 원본↔ZIP 인덱스와 누락 목록을 포함한다. 미보존 판본을 현재 파일로 대체하지 않는다. 원본 보존·민감정보 제외·CRC 및 파일별 SHA-256 확인을 수행하고 ZIP 자체 해시는 외부 sidecar/최종 답변에 기록한다. 로컬 ZIP 경로를 채팅 첨부 완료로 표현하지 않는다.

## 2026-11-03 — 실제시험 증거 제출 방식 변경(사용자 지시)

앞으로 모든 CARLA–ROS2 실제시험의 사용자 제출물은 00_SUMMARY, 01_SOURCE, 02_RUNTIME_LOGS, 03_SENSOR_DATA, 04_DDS_CONTROL, 05_SCENARIO, 06_RECOVERY 범주 ZIP을 우선한다. 각 ZIP 목표 40MiB 이하, 초과 범주는 순번 분할, 단일 원본 초과는 독립 ZIP 및 예외 기록. 원본 바이트·경로·판본을 유지하고 파일은 한 범주에만 저장, 교차참조는 BUNDLE_INDEX.json으로 제공한다. ZIP별 크기·수·SHA-256, 파일별 경로·크기·SHA-256, Run/Session·실행 소스 판본, 누락·중복·제외·기존 미기록 자료를 색인하고 CRC/전수 해시 및 원본 집합 일치를 검증한다. 기존 통합 ZIP은 로컬 보존 가능. 시험 종료와 안전 정리·원복 후에만 압축하며 제어·제동·정리를 지연시키지 않는다. 원복 대기 시 안전 조치 후 PARTIAL로 명시하며 정상 복원으로 위장하지 않는다. 과거 통합 ZIP 의무보다 이 제출 지시를 우선한다. 표준 ZIP 및 기존 수집 자료를 재사용하고 새 실행 프레임워크를 만들지 않는다.

R83 분할 전달 위치: results/analysis/2026-10-12-m4-system-integration/resume-83/continuation-01/split-delivery/. 기존 R83 실제 판정·원본 ZIP은 보존한다. 이번에는 재분류·압축만 수행, CARLA/WSL/UAC/시험/기능 수정/Git commit/push 0.
