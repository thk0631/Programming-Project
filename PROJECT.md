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

## 2026-11-09 최신 결과 — 자동 생성 경로의 저장 근거 결속

**GENERATED_ROUTE_BINDING_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 저장 Town02·과거 실제 467/461 정지 waypoint·램프·카메라/차체 기록을 공통 계약에 연결했다. 별도 명시 LEFT(road5 s63→road8 s18) 공식 센서→독립 peer/core→단일 Controller→종점·정리 414주기/ACK1242, 종점0.20m 앞/1초 PASS. 과거 raw RGB4개 재처리, 두 신호 GREEN2 분리·차체8점·2m·잘못된 결속/readback 차단, 고유13 최종PASS(17회 실행). 실제 자원·새 actual 준비·과거 Run 실행·Git index 변경0.

원래 LEFT 종점의 monitor 배치와 RIGHT 신호465 관측 결손은 UNBOUND로 차단한다. STRAIGHT는 정적 결속·독립 계획 복원까지이며 전체 주행 흐름 완료로 세지 않는다. 현재 Actor/센서 재결속·실제 연속 RGB/가림·도색 정지선 실측은 미검증이다. P1A/P1E 완료판·기존 P1C/P1D·과거 실패/보류와 안전기한을 보존한다. 전체 M4 미완료다.

[단일 결과·검증 범위·원본·남은 결손](results/analysis/2026-11-09-generated-route-binding/README.md). 

아래는 작성 시점별 과거 원문이며 소급 변경하지 않는다.

---

## 2026-11-09 최종 오프라인 결과·개발 종료

**AUTO_ROUTE_GRP_E2E_OFFLINE_PASS_AND_SHARED_GAPS_REVIEWED / ACTUAL_NOT_RUN.** 실제 저장지도 GRP 직진/좌/우 생성·생성 LEFT489/ACK1467·P1A420/ACK1260·P1E214/ACK642 오프라인 종단 완료, 고유18 최종PASS. 실제 자원·새 실제시험 준비·Git변경0, 오늘 종료. 최신 미커밋만 기준이며 이전 실패/보류 원본 유지. [최신 인계](CHATGPT_HANDOFF_V2.md)와 [단일 결과](results/analysis/2026-11-09-final-offline/README.md)를 먼저 읽는다.

---

## 2026-11-09 최신 범위 — 공통 지도 경로 계약

**AUTO_ROUTE_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 최신 P1D 미커밋 판본에 저장 지도 경로 어댑터와 별도 공통 경로 profile/schema를 연결했다. 명시 통로 재표본화→공식 센서→독립 JSON peer/core→기존 단일 Controller→종점·정리는489요청/ACK1467·종점앞0.20m/1초 PASS. 이 경로는 자동 탐색 결과가 아니다. 실제 GlobalRoutePlanner는 Windows NetworkX 누락으로 import에서 차단되어 자동 생성 직진/좌/우·생성 결과 E2E는 미완료다. 고유23 PASS+환경 차단1 ERROR(34회 실행), 기존 P1D LEFT506/RIGHT303·P1C759 전체 및 P1A/P1E 부분 영향회귀 PASS. 과거 실패·이번 초기 오류 보존, 실제 자원/새 실제시험 준비/과거 Run 재사용/Git index 변경0. [구현·미완료 경계](results/analysis/2026-11-09-auto-route/README.md). 전체 M4 및 자동 경로 생성 완료로 확대하지 않는다.

---

## 2026-11-09 최신 범위

P1D 양방향 공식 센서 생성부터 목적지 종료·정리까지 공통 계약 적용과 오프라인 검증을 완료했다. **P1D_COMMON_CONTRACT_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN**, 고유28 PASS. 전체 M4·모든 기능 통합 완료가 아니다. [수정·적용 범위·남은 결손](results/analysis/2026-11-09-p1d-contract-e2e/README.md). 다음 미완성 기능도 기존 ROS2/ScenarioRunner/Controller·공통 계약을 이어받으며 실제 실행/준비는 이번 범위 밖이다.

---

## 2026-11-08 최신 범위

공통 계약 표준화와 운영 코드 오프라인 검증을 완료했다. **고유68 PASS / ACTUAL_NOT_RUN**, 전체 M4 미완료. [정확한 변경·현재 근거·다음 작업](results/analysis/2026-11-08-standardization/README.md). 아래의 과거 HANDOFF_ONLY 및 실제시험 계획은 현재 실행 지시가 아니다.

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

## 2026-11-08 P1C 자연 신호 실제 — RED 확보 PASS / 주행 전 차로 검사 차단

**P1C_NATURAL_PHASE_ACQUIRED_DRIVING_BLOCKED.** Run `m4sr-live3-0cf2c84881aa4f2b8dd9595c5392970a`. 자연RED 112tick/5.600000083sim초 확보·다음frame확인PASS, 신호변경0/복원NOT_NEEDED. 차량2대 생성 후 첫 준비 `_collect→body_geometry`에서 `TURN_BODY_LANE_NOT_APPROVED`; 실패 waypoint/꼭짓점 미기록으로 세부원인UNKNOWN. 실제RGB·GREEN2·주행·재출발·종점·원격step/consume/정상apply/readback/ACK 모두0·NOT_RUN. Abort full-brake 다음frame확인18.162143ms PASS(물리정지 검증 아님). SR/peerexit1·core미생성;인지worker추론0/exit0·서버/holderexit0. 신규Actor0/초기111보존·동일World/settings/weather/view복원PASS. UACApply1/Restore1exit0·방화벽/WER독립원복PASS·Ubuntu최종Stopped·잔존0. 실제시험1/재시도0·337소스보존·운영변경/검사반복/Git변경0·승인소진. 다음은 P1C 승인차로와 실제차체 waypoint 결속의 최소 수정; 이번 실행을 반복하지 않는다. [원본·판정·증거](results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-02/final/README.md). 과거실패와P1A/P1E성공·P1D미완료·R85보류·M4미완료 유지.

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

## 2026-11-07 P1A 20km/h 전용 시험 준비 — 새 승인 대기

**P1A_20KMH_READY_AWAITING_APPROVAL / actual NOT_RUN.** 기존저속PASS경로를 재사용해 전용 `remote_prepared_endpoint_20kmh_v1`을 연결했다. 같은Town02 road12/lane−1 목적지를40→60m 연장, 기존monitor위치보존(새종점뒤20m). 목표20km/h·19~21대역3초유지별도평가·25이상주의기록,22.x단독FAIL/Abort금지. 기존10km/h프로필·Controller·phase/.2/.2/.05·정지/복구계약불변. 고유집중18PASS; 최초대역3오류원본보존후fixture만교정. 기존30전체반복0. 새Run `m4sr-live3-69555df531f64ad49b4ed20abd43bf57`의helper6·소스324최종준비,읽기전용Launcher/Windows초기값PASS·UbuntuStopped. WSL/CARLA/DDS/UAC0,새실제승인/소진0. 다음은별도승인후20km/h목적지주행단일1회,자동재시도0. [변경·거리·검사·실행범위](results/analysis/2026-10-12-m4-system-integration/p1a-20kmh-01/README.md). 기존저속actualPASS와과거본문은보존한다.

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

현재 **개발 PAUSED**. [중단 시점 재개 기록](docs/PROJECT_RESUME_2026-11-06.md)와 [HANDOFF V2](CHATGPT_HANDOFF_V2.md)를 최신 시작점으로 사용한다. c06 Gate2 차단/actual0, 활성 직선20km/h·회전2m/s,35km/h 보류. 과거 본문과 Git·미커밋 이력을 보존한다.

## 2026-11-06 R85 continuation-06 — Depth 후보 적용·최적화 / 회전 시야 Gate2 차단

**R85_C06_IMPLEMENTED_GATE2_BLOCKED_ACTUAL_NOT_RUN**. 실제시험 **0/2회**, 20km/h/양보/재가속/좌회전 actual NOT_RUN. R85 1920×1440·−56.5°·HFOV120·xyz(2.35,0,3.2) 및30m조회 연결, 필요한 픽셀만3D변환하는 최적화. 저장실제3프레임0/0/4.5m와 request269 목표2.889459m/s·throttle1 유지; 합성12.7m에서는20km/h목표. 동일Windows 합성입력 CPU중앙209.724→111.184ms(−46.99%), PREPARE부분이며CYCLE성능실측아님.

**실행 전 새 차단 근거:** 실제 경로의 s72/75/80/85m에서 승인된 카메라의 가까운 점유체적이 왼쪽 시야 밖. s75 지면480/480이나체적96/5040이시야밖→연속0m. 이상적평면 계산이며 실제주행실패로 소급하지 않음. 높이만3.7m인 미적용대안은 점검위치에서초기12.3m/회전최저8.3m이나 별도센서변경범위확정과추가기하검증필요. 운영높이는3.2m유지, UNKNOWN·안전기준완화0.

운영4파일변경/기존319중315해시동일, 고유82최종PASS(총보고85시도, 최초환경/fixture오류3보존). R84·phase·Controller·원본보존, .2/.2/.05와2s/600s/20s/80sim/1600유지. 1.231811초원인UNKNOWN·actualAbort미검증유지. WSL/CARLA/DDS/UAC/추론/적용0, 새Run·승인소진0, 원복NOT_RUN(변경0), Git/Notion0. **35km/h개발은 최신사용자지시로보류**, A/B기타필수기능유지. M4 INCOMPLETE. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-06/README.md` 및 `assessment.json`; 오프라인증거 `REVIEW.zip`(actual패키지아님).

## 2026-11-04 — 활성 완료 일정

현재 목표는 **11월 20일 필수 기능 구현·실제 연결 동결, 11월 30일 평가·시연·보고서 포함 완료**다. 최종 35km/h 및 A/B 필수 범위는 유지한다. 상세는 [활성 완료 계획](docs/NOV2026_DELIVERY_PLAN.md), 작업 방식은 [개발 운영 기준](docs/DEVELOPMENT_WORKFLOW_NOV2026.md)을 따른다. 아래 과거 일정·결과는 원문 보존이며, 오늘은 문서 전환만 수행했다.

---

## 2026-11-04 R85 continuation-02 — 실제 단일시험, 원격479주기 완료·주행0

**R85_ACTUAL_NOT_PASSED_479_CYCLES_CYCLE_DEADLINE**. 사용자 지정 기존 junction76 좌회전 유지. Run `m4sr-live3-b350938b39074e1b9993b04701de7d69`: step/consume/apply480, readback/END ACK479, phaseACK1439. 이전 SignalEstimate/DDS와 경로초기hint 연결은 actual 통과. Ego이동0m·최고0km/h·양의throttle0;20km/h·정속·위험양보·재가속·통과 NOT_RUN,35actual NOT_RUN. RGB RED268/GREEN200/YELLOW12; 녹색에서도 유효차체 track0·occluded=true로 공간조건 정지. 전역CLEAR로 바꾸지 않음.

request480/frame117303 apply 후 tick+반환검증1.231811초로 CYCLE_DEADLINE. native호출/후속binding RPC의 분리원인은UNKNOWN(일부 phase local_s는guard시각). Abort확인 BRAKE_CONFIRMATION_TIMEOUT/NOT_VERIFIED, core/runtimeexit1 FAIL 유지. worker/serverexit0, 신규Actor0·잔존process/port0·World/Windows원복PASS, holderexit0·후속UbuntuStopped. 정상요청→consume 최대18.786ms, 완료주기 최대90.722ms. 기한완화·추가실행없음. 오늘1회예산소진.

이번 운영수정4파일(정적초기경로hint와R85 RGB대기), 실행전12관련PASS+5리허설분기, 종료후 실제wire3재생+Abort2PASS. 실행후운영수정0. V1/기존본문/과거원본/미커밋보존·Git/Notion0·M4 INCOMPLETE. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/README.md`, 범주ZIP과BUNDLE_INDEX는동일폴더delivery. 다음은가림/경로관측근거및tick반환지연분리의최소보완이며추가실제승인은없다.

## 2026-11-04 R85 continuation-01 — 구현·실제2회, 정상 주행0 / 사후 신호 계약 수정

**R85_IMPLEMENTED_ACTUAL_NOT_PASSED_POST_REPAIR_OFFLINE_PASS**. 긴 접근로 junction76(Ego road11→99→7, 직진NPC road7→93→8), 별도 driving DDS·단일 원격 Controller·전체차체 경로구간 관측·정속 후 NPC 시작·양보/복귀/전체통과 판정을 연결했다. R83/R84 원본과 기존 프로필은 보존한다.

trial01 `m4sr-live3-d4b09cb142814f8ba64c31f0ba64af2a`: 실제 지도PASS, 경로가 차량 중심에서 시작해 뒤 모서리 margin−0.619m로 ARM 차단. 실제 도로3m를 뒤쪽에 추가하고 생성위치·안전검사 유지, 관련6PASS. trial02 `m4sr-live3-17ddf64de48e418da429303a1242a7aa`: 실제 배치margin1.082m·안정화·ClearNoon·센서PASS, DDS HELLO/READY 및 PARK/BEGIN ACK2. 첫 정상 요청의 SignalEstimate/TrafficSignalObservation 타입 불일치로 송신 전 Abort. **정상 step/consume/apply/readback0, 양의throttle0, 완료주기0, Abort확인13.196ms**. normal_frames29는 준비제동이지 정상주행이 아니다. RGB 실제RED, 근거리 지면보정2/3프레임, bounded track0.20km/h·양보·재가속·통과NOT_RUN,35actualNOT_RUN.

두 실행 모두 runtimeexit1 실패를 유지; worker/serverexit0, trial02 coreexit0(계산0). 신규Actor0·World/Windows원복PASS·holderexit0·후속UbuntuStopped. 실제2회 예산소진·추가실행0. 종료 후 실제신호 `.observation`과 origin 연결 최소수정, 저장오류 재현·관련5PASS; 해당수정 actualNOT_RUN. 초기57고유+신규4=고유61 판본별 집중검증. source/시간기한/oldraw/이력보존, Git/Notion변경없음. M4 INCOMPLETE. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/README.md`, 범주별 ZIP·BUNDLE_INDEX는 같은폴더 delivery. 다음은 새승인20km/h 단일검증이며 기존승인 재사용금지.

## 2026-11-03 R85 — 부분 구현, 고속 실제시험 NOT_RUN

**R85_PARTIAL_IMPLEMENTATION_ACTUAL_BLOCKED**. 20–35km/h의 완성/실제 PASS 아님. 속도별 정지거리·관측거리 기반 속도제한, 도달시간 구간의 충돌 가능성·양보/해제 후보, 기존 ScenarioCoreBridge의 명시적 선택 경로 및 단일 Controller.step 연결, 측정 depth 경로 전방 연속공간 생산기, RGB/Radar 표면 이동 진단을 추가했다. 기존 direct/R84/DDS v5·PI·시간기한·실행 권한 경로는 유지한다. R85 DDS codec/실제 SR 연결은 미구현이며 활성화하지 않았다.

R84 저장 depth12프레임 재생: 신규3프레임 보정 후10개에서 앞범퍼 기준 연속4.5m 확인. 이전2m지역보다 늘었지만 고속 주행 근거는 아니다. 표면36측정/4속도추정/차체이탈증명0, 반복측정192개는 신규로 재사용하지 않았다. M3 실제20km/h 도달거리18.2246m, 최고22.1656km/h, 전제동 시작 최고0.2412km/h → 고속 제동거리 실측 근거 없음. 감속도2/3/4m/s²를 **가정**한 정지거리20km/h=11.62/8.76/7.34m,35km/h=29.62/21.25/17.06m. 실제 제동 성능값 아님.

신규19 + 기존 영향회귀(상속 중복3 제외28) = 고유 구현47개 최종PASS(시험ID50개). 첫 환경검사2오류 및 재생 중복입력 오류 원본 보존; 기존 import 경로만 바로잡아 해당2개 PASS. 실제 CARLA/WSL/DDS/UAC/추론/주행0, 새 Run/승인소진 영수증0. 센서 장거리 공간·차체 이탈/신원, 고속 제동·속도상한, junction76을 포함하는 접근 연장 및 R85 DDS/SR 연결이 남아 있다. R84 실제성공·첫실패·COMPLETE→PARK OPEN·R83원본·V1 보존. 상세 resume-85/README.md.

## 2026-11-03 R84 continuation-05 — 실제 제한 재출발·재정지 PASS

**R84_LIMITED_UPSTREAM_RESTART_ACTUAL_PASS**. 첫 Run `m4sr-live3-c706cc96f62e4a0484037a6d3c24cb49`는 실제120도 보정/600셀·위험정지 후 RGB 배경 적색7픽셀 혼입→UNKNOWN→FINAL_HOLD, 재출발0.004623m 실패. 이후 epoch979 COMPLETE 후 다음PARK 전 CYCLE_DEADLINE·Abort23.340ms, 원본 보존. 원복 뒤 R84 신호등 두 면 공통 투영 내부로 샘플링 제한(임계값/안전정책 유지), 저장 실제 오류 재현·수정 및 집중6PASS.
두 번째 새 Run `m4sr-live3-df2e388dc09e429a937ce0e2b0fa3a40`: 실제depth120도·3프레임보정·600/600공간→Ego접근1.501m에서 신규센서RISK 원격정지→실제RGB녹색 신규3프레임/지역공간→한번재출발 **0.503540m**→FINAL_HOLD **1.000000s**. step/consume/apply/readback **383/383/383/383**, ACK1149. 정상cycle최대 **132.360ms**, 위반0·CYCLE_DEADLINE0. 최고속도전체 2.642km/h, 재출발 0.367m/s. 최종앞범퍼 정지선여유8.964m·설계경계7.964m, 교차로진입없음. NPC junction통과PASS. peer/core/worker/server exit0, Actor신규0·동일World/settings/weather/view복원·Windows독립readbackPASS, holder0·후속UbuntuStopped. 실제2회·자동재시도0·추가실행없음. R83/과거실패/V1이력보존. M4전체완료로 확대하지 않음. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-05/README.md`.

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

## 2026-11-03 — R82 continuation-01: 실제 교차로 전체 통과·센서 위험→원격 정지 제한 actual PASS

**INTERSECTION_CROSSING_REMOTE_STOP_LIMITED_ACTUAL_PASS**. 새 Run `m4sr-live3-0c842c46f8b143a084f90d36ba054801`, 실제 단1회·자동재시도0. 기존 Town02 junction188, NPC road4/lane−1→connection199/lane−1→road5/lane−1, Ego road8/lane−1 정차 배치를 유지했다. 기존 R82 사후 `signal=proof` 기록 수정과 실제 callback+LifecycleJournal 1PASS를 재사용했다. 현재 운영소스300개·테스트19개가 사후 manifest와 동일하여 **운영변경0·시험 재실행0**. 새 승인·Run/helper6·실행소스 사본으로 실행; 이전 실패나 승인예산은 재사용하지 않았다.

**이동 실측:** NPC 수평이동 최종 **25.242058m**, 최고 **9.963350km/h**(상한10). frame111756 Green·잔여8.3500005초에서 기록/정수해제 성공→공식 SR SpeedAction RUNNING→실제 throttle/속도→0.1m 이동111770→Green junction 진입 **111780**→충돌구역 **111857**→전체차체 출구차로 road5/−1 이탈 **111998**. 이탈 때 rear_s25.581707m > exit_s24.500001m+1m. 종료 판정시 이동25.034279m·이동관측11.4simulation초, 정리 전 최종25.242058m·11.5초. GT는 경로/배치/안전/독립이동평가 전용이며 센서 RISK나 remote 입력을 합성하지 않았다. Ego 수평이동0m, 최소 bbox간격10.274041m, 충돌0.

**센서→원격 정지:** GNSS/IMU/RGB/Radar callback 각 **246**, raw RGB **244**프레임(손실없는 BGRA/zlib 해시 전수일치), 첫 실제추론 **1.492854초**. 신규 실제 RISK **45프레임**(111860~111946 짝수 및111950), 원격에서 이전 받은 센서와 재검증한 tentative 표면 연속성 **12쌍**, 모두 junction진입 이후. UNKNOWN152개 요청과 측정재사용121개 요청은 별도이며 재사용을 신규 RISK로 세지 않았다. 정상 request/Controller.step/consume/CARLA apply/다음frame readback **각242/242**, ACK **726**, 요청당step·소비 각1, binding/4-origin/source/time/validity 보존. 위험시 base2.777777778→target0, reason **CONFLICT_RISK_STOP**, remote 원본 throttle0/brake1 proposal과 실제 적용/readback 일치. Ego 최종양의throttle0. 강제 full-brake 덮어쓰기만으로 성공 판정하지 않았다.

**시간:** BEGIN→END ACK 평균 **80.569552ms**, 최대 **109.139912ms**, .2초위반0·CYCLE_DEADLINE0. 요청생성→consume 최대39.197082ms, DDS publish→reply 최대19.833121ms, core계산 최대18.324293ms. 요청간격 평균251.101760ms/최대377.241510ms,241간격 중122개 .2초초과는 별도이며 wall-clock20Hz PASS 아님. 정상 종료 제동 API→기존SRtick→readback **35.621530ms**. fault Abort 실제시험은 **NOT_RUN**이며 정상종료제동과 혼동하지 않는다. 기본 .2초/.2초/.05초, 단일tick/actuation 및 시간상한 불변.

**종료·원복:** WSL/CARLA/SR/peer/core/인지worker/Apply/Restore 각1·재시도0. runtime/core/인지worker/server/supervisor/holder/Apply/Restore exit0, Context/IO 정리PASS·강제종료0. 동일World **10886531918679658616**, map load/reload0, settings/weather/view복원PASS, 초기/최종Actor111개·신규잔존0. Windows 두규칙 Persistent/Active4/4 및 앱별WER 초기부재 복원PASS. holder직후Running→독립조회Stopped, 관련프로세스/포트0. 실행전/후 source300개·test19개·helper6 불변; 순간적인 변경후복구 탐지 보장 아님. 최초 제한환경 읽기전용CIM 조회불가1은 보존하고 권한허용 읽기전용 조회로 확인했으며 UAC/실제시험 추가시도 없음.

**한계/다음:** 고정교차로·정차Ego에서 NPC 독립이동→센서 위험·보수적 표면연속성→원격정지까지 한 번 PASS. 객체ID/속도/이탈 자유공간, Ego 접근·양보후재출발·이동중제동거리·보행자actual·범용성·M3/M5전체평가는 미검증. R75/R78/R80/R81 성공과 이전 R82 NOT_PASSED를 보존한다. **M4 INCOMPLETE**. R83의 접근/양보/재출발로 자동 확대하지 않는다. 다음 단일 논의는 별도 지시에서 Ego 접근→정지까지만의 범위와 자유공간/재출발 차단을 정하는 것이다. 이번 작업은 종료하며 Git commit/push·Notion·신규설치0.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-82/continuation-01/`의 FINAL_ASSESSMENT.json, npc-trajectory.jsonl, scenario-action-evidence.jsonl, sensor-risk-to-control.jsonl, continuity-evidence.json, analysis-01/cycle-timing.json, source-freeze-after-actual.json, preservation.json, package/INTEGRITY.json. 실행원본612파일과 실행소스·helper·사용테스트를 통합ZIP으로 제공한다.

---

## 2026-11-03 — 재개82: 실제 교차로 구성·준비 확인, 출발 전 기록 오류로 actual NOT_PASSED

**ACTUAL_NOT_PASSED_PRESTART_RECORDING_EXCEPTION**. Run `m4sr-live3-914627acdbaf4fa69bcbd0190ef37497` 단1회. 실제 Town02 **junction188**의 NPC **road4/lane−1 → junction connection199/lane−1 → road5/lane−1**, Ego **road8/lane−1** 접근/정지와 잠재경로236/lane−1→road4/lane+1를 정적 XODR 및 실제 Map API로 확인했다. 실제 full-bbox 합법 배치·초기간격15.274832m·ActorPreparation PASS, 신규 RGB/IMU/GNSS/Radar callback 각3개, 저장RGB2장, 최초 실제추론1.543301초, ROS2 HELLO/READY PASS. **표적 수평이동0m, junction 진입/통과/이탈 NOT_RUN, 신규RISK0·유효연속성0, 정상 request/Controller.step/consume/apply/readback/ACK 각각0**. 초기 crossing/pedestrian UNKNOWN을 자유공간이나 성공으로 바꾸지 않았다.

직접원인 **CONFIRMED**: frame115043에서 `scenario_runtime.py:release_crossing`의 신호 관측 딕셔너리를 `LifecycleJournal.record(stage,state,**data)`에 `**proof`로 전달해 신호의 `state`와 위치 인자 `OBSERVED`가 충돌. 정확한 오류는 `TypeError:LifecycleJournal.record() got multiple values for argument 'state'`. 신호는 Green·남은8.4초였으나 기록이 parameter release보다 먼저 예외를 내어 release0 유지, SR SpeedAction INVALID/미시작, target speed0/제동 유지. 원격 코어는 준비됐지만 정상 계산에 진입하지 않았다. 별도 안전중단 제동 API→기존 SRtick→다음frame readback **13.986218ms PASS**. 정상 .2초주기 PASS는 **NOT_RUN**이며 CYCLE_DEADLINE 재발 판정의 근거로 사용하지 않는다.

종료 후에만 `signal=proof` 중첩 필드로 한 줄 수정했다. 실제 nested callback의 AST와 **진짜 LifecycleJournal**를 함께 실행하는 집중 검사에서 수정전 동일 TypeError 재현 FAIL→수정후 녹색해제/적색대기/40초 대기중단 PASS. 사후 수정은 **OFFLINE_ONLY**, 실제 재시도0. 실행 전 고유20 Python검사 PASS(최초 map-end 실패 보존), 공식 XSD 및 실제 parser PASS, 새 PowerShell 승인/source/600요청 계약 확인. 통신·Controller·인지·v3계약/.2초/guard.05초 불변. R75/R78/R80/R81 실제 성공은 소급 확대하거나 재시험하지 않음.

실제 WSL/서버/SR/peer/core/인지worker/UAC Apply·Restore 각1. runtime exit1은 실패 그대로 보존; core/인지worker/서버/holder/Apply/Restore exit0, Context/IO 정상, 강제종료0. 동일 World **5841354781114192194**, map load/reload0, settings/weather/view 복원PASS, 신규Actor0·기존Actor 보존, Windows Persistent/Active4/4·WER 초기부재 복원PASS. holder직후Running→독립조회Stopped, 관련프로세스/포트0. 실행 중 source300개 변경0; 실행후 운영수정1파일과 회귀테스트1파일을 별도 판본/manifest/diff로 보존. V1·과거V2·실패원본·기존미커밋·HEAD `e905c75dc44f44325c549273e84308286c946217` 보존. Git commit/push·Notion·설치0.

**M4 INCOMPLETE**. 교차로 합법 배치/초기 센서와 복원은 실측했지만 이동 중 위험→원격정지/전체진입이탈은 이번에 미실행. Ego 접근·양보후출발·보행자·자유공간·M3/M5전체성능도 완료 아님. 다음 단일 작업은 **수정된 신호기록 콜백을 사용하는 동일 R82 교차로 단일시험을 새 승인으로 실행**하는 것. 기존 Run/예산 재사용 금지; R83 기능 구현 없음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-82/`의 FIRST_ERROR.json, FINAL_ASSESSMENT.json, npc-trajectory.jsonl, sensor-risk-to-control.jsonl, implementation-execution.diff, implementation-postactual.diff, preservation.json 및 package/INTEGRITY.json.

---

## 2026-11-03 — 재개81: 이동 교차표적 → 센서 위험 → 원격 정지 제한 actual PASS

**MOVING_CROSSING_LIMITED_ACTUAL_PASS**. 새 Run `m4sr-live3-5745cedcc4544274bd533f31939cbb78` 단1회. 교차표적 **0.632851m 이동·최고5.900869km/h**(상한10), 원격 Controller.step/consume/CARLA full-brake apply/다음frame readback **각19/19**, ACK **57**. 신규 RISK **9개**, 원격 검증 tentative 표면연결 **9쌍**. 최소이동0.1m 확인 frame115453 이후에도 신규RISK **3개(115453/55/57)**·양끝이 이동확인 이후인 연결 **2쌍**, 관측0.300000초를 확보한 뒤 종료했다. Ego 양의 최종throttle0·충돌0. R75 원격 FOLLOW·R78 정지위험 성공은 보존하며 재실행하지 않았다. R79/R80의 이동0m NOT_PASSED는 소급 변경하지 않는다.

이동 실행사본에 공식 SR `VehicleLongitudinalControl`을 명시해 기존 직각 직선기하와 target 제어책임을 일치시켰다. 공식SR/원본XOSC/기존 Ego Controller·v3센서/연속성/시간계약은 불변. 실제 tree 이후 읽기 전용 Action/target command 기록50개: int1해제115439 → `CheckParameter SUCCESS`와 `ChangeActorTargetSpeed RUNNING`115440 → target throttle1 readback115441 → 수평0.1m확인115453. ActorControl 단일소유, 추가tick/target명령 writer0. R80에는 실제Action/target명령 로그가 없으므로 과거0m의 직접원인은 **UNKNOWN**을 유지한다. 확인된 구성 불일치와 이동을 요구하지 않는 조기종료 결함을 수정한 R81 경로가 실제 동작함을 입증했다.

정상주기 BEGIN→END ACK 평균101.777ms/최대155.168ms, .2초위반0·CYCLE_DEADLINE0. 요청→consume최대85.294ms, DDS publish→reply최대25.045ms, core계산최대21.903ms. 요청간격 평균266.129/최대359.732ms(18간격 중.2초초과15)는 별도이며 wall-clock20Hz PASS가 아니다. 정상 종료제동 API·SRtick·readback32.756ms. fault Abort actual은 NOT_RUN. 표적1m/s 설정에 대한 실제 최고1.63913m/s는 상한내였으나 정밀 목표속도추종 검증으로 표현하지 않는다.

WSL/서버/SR/peer/core/인지worker/Apply/Restore 각1·재시도0. runtime/core/worker/서버/holder/UAC Apply·Restore exit0, Context/IO 정상정리·강제종료0. Town02 동일 World2804439743460949759·map load/reload0, settings/weather/view 복원PASS, 신규Actor0·기존111개 보존. Windows 두 규칙 Persistent/Active4/4·WER 초기부재 복원PASS. holder직후Running→독립조회Stopped, 관련프로세스·포트0. 준비 관측의 enum/null은 기존 제한 안에서 공식 RPC가 통과했으며 새 준비수정/자동재시도 없음.

운영변경4파일 `scenario_crossing_scene.py`, `scenario_runtime.py`, `scenario_session.py`, `scenario_termination.py`; 테스트 신규1/수정1. 집중 **고유12 PASS**, 구R79 integration fixture 부적합 오류 및 최초검사/집계오류 원본은 보존하고 PASS로 바꾸지 않았다. 공식 XSD terminating검증과 실제 runtime parser PASS. 실행소스295·테스트18·helper6 사본/해시 및 actual454파일 보존, 실행후 운영변경0. V1·과거V2본문·기존미커밋·HEAD `e905c75dc44f44325c549273e84308286c946217` 보존, Git commit/push·Notion·설치0.

**검증 한계:** Ego 정차 상태에서 움직이는 표적의 센서 위험/보수적 표면 대응→원격정지 기능만 PASS. 객체ID/물체속도/이탈·자유공간·자동재출발, Ego 이동중회피/제동거리, 보행자actual, M3/M5전체성능은 미완료. GT는 배치·안전·독립이동/종료평가에만 사용하고 정상센서/원격코어에 주입하지 않음. **M4 INCOMPLETE**. 다음 작업은 기존 위험정지 경로를 재사용한 보행자 관측 producer의 실제 연결 범위를 좁혀 구현·검증하는 것; 추가actual은 별도승인.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-81/`의 FINAL_ASSESSMENT.json, scenario-action-evidence.json, actual-feature-provenance.json, analysis-01/cycle-timing.json, implementation-final.diff, preservation.json, package/INTEGRITY.json.

---

## 2026-11-03 — R80까지 GitHub 동기화 기준 / M4 전체 INCOMPLETE

현재 구현은 CARLA 센서→ROS2 DDS→원격 ScenarioCoreBridge/Controller→ScenarioRunner 단일 차량명령 적용·다음 frame 확인까지 연결한다. 교차차량·보행자 판단/관측 계약 및 M5 분류·집계 코드도 포함하지만 실제 미검증 기능을 완료로 세지 않는다.

| 기준점 | 실제 검증 결과 | 한계 |
|---|---|---|
| R74 continuation-03 | 센서→DDS→원격 Controller→무가속 apply/readback **3/3 PASS** | 기능진단v2, 정상 FOLLOW 주행과 구분 |
| R75 | 원격 FOLLOW **167/167**, 이동 **6.886383m**, 최고 **8.513208km/h** | Town02 정지선행차 제한 PASS; wall-clock 20Hz 지속주행 입증 아님 |
| R78 | 신규 RISK **3**, 원격 정지 apply/readback **6**, 목표 **2.778→0m/s**, 제한 actual PASS | 정지 표적 진단 |
| R79 | 정지명령 **5**, 교차표적 이동 **0m**, tentative 연결 **0**, 전체 **NOT_PASSED** | 당시 실패와 사후 정수형 수정은 별도 기록 |
| R80 | 신규 RISK **3**, 원격 tentative 연결 **3**, step/consume/apply/readback **각6**, absent/off-route lead에서도 위험정지 | 표적 이동 **0m**이므로 이동 교차차량 actual **NOT_PASSED** |

R80 남은 문제는 SR 이동 Action/표적 제어명령의 실제 실행 근거 부족과 이동 확인 전에 끝날 수 있는 시험 종료경계다. 이동하지 않은 직접 원인은 **UNKNOWN**. 정지표적 연속성·원격 정지를 이동표적 성공으로 확대하지 않는다. M4 전체, 이동 교차차량 양보/재출발, 보행자 actual, 자유공간 안전성, 범용 자율주행, M5 반복평가는 **미완료**다.

이번 작업은 Git 동기화만 수행한다. 기존 main/origin 이력과 미커밋 원문을 보존하며 CARLA·WSL·ROS2·UAC·실제시험·새 추론·R81 구현0회. 소스·테스트·설정·진행 문서를 반영하고 실행 ZIP·raw·승인영수증·대용량 설치물·개인정보/자격증명은 제외한다. 개인 계정 경로가 있는 게시용 파일은 `WINDOWS_USER`/`WSL_USER` 등으로 익명화하며 **로컬 운영 원문은 그대로 유지**한다. 따라서 Git 사본의 개인경로 placeholder는 실행환경 설정값이 아니고, 실제 검증의 소스 판본은 로컬 R80 manifest/snapshot이다. 알고리즘 변경·시험 재실행 없이 개인정보 표기와 문서 끝 공백만 게시용 사본에서 정리했다. 과거 Git 이력은 재작성하지 않는다.

전체 포함/제외 기준·게시 사본 차이·로컬 자료 의존성은 [Git 인계 검토](docs/GIT_HANDOFF_REVIEW.md)를 따른다. 로컬 상세 결과는 `results/analysis/2026-11-03-r80-github-sync/`에 별도 보존한다. 동기화 완료는 최종 원격 HEAD 대조 기록으로 확인하며 이 사전 요약을 push 성공 영수증으로 사용하지 않는다.

아래는 각 작성 시점의 과거 기록이며 소급 수정하지 않는다.

---

## 2026-11-03 — 재개80: 실제 원격 정지 6주기·신규 RISK3/연결3, 표적 이동0m로 전체 NOT_PASSED

**MOVING_CROSSING_LIMITED_ACTUAL_NOT_PASSED / ACTUAL_PARTIAL_NOT_PASSED**. 새 Run `m4sr-live3-0b317a7bb45648abace761132d928625` 단1회. 교차표적 수평 이동 **0m**(필수≥0.1m), 신규 원격 RISK **3개**(115774/115776/115778), 원격에서 이전 센서 원본과 재검증한 tentative 표면 연결 **3개**, Controller.step/consume/동일 정지 proposal CARLA apply/다음frame readback **각6회**, 정상 ACK **18회**. 최초 기능 실패는 최종 이동량 평가이며 runtime 예외는 없었다. 정지표적 범위의 센서 연속성·원격 정지는 실측했지만 **실제 움직이는 표적의 위험/연속성 검증은 미완료**다. 모든 정리·원복 PASS. GT는 독립 배치·안전·이동평가 전용이고 원격 판단/표면 연결에 주입하지 않았다.

실제 요청115773~115778, 확인115774~115779. base2.777777778m/s→RISK 제약 target0, 원격 throttle0/brake1/steer0와 실제 적용/readback 동일. 마지막115778은 실제 LeadSelection exists=false/on_route=false인데도 v3 `VALID_CONFLICT_STOP`에서 crossing RISK를 검증하여 원격 정지 완료: R79의 FOLLOW 선행차 전제 결합 해소를 실제 확인했다. v1/v2 선행차 전제는 유지. 준비캐시115772는 별도 seed이고 신규3개로 세지 않으며 캐시115774/115776 재사용도 신규로 세지 않았다. 연결은 객체ID·이동·이탈증명이 아닌 보수적 센서 표면 대응이며 거리0.273163/0.215123/0.289563m, 기존0.75m 문턱 유지. 정지표적임에도 연결 가능하므로 연결수로 표적 이동을 주장하지 않는다.

이동해제는 frame115772에서 정수1과 공식 `ParameterRef` 숫자 비교 true를 기록했다. 이것은 **현지 비교 probe**이며 실제 SR `CheckParameter` 노드/SpeedAction/target controller 실행을 증명하지 않는다. 관측 GT9표본115771~115780의 x/y는 동일, 최대3D속도0.003038m/s는 수직안착이다. 센서 종료조건 RISK3·연결2가 충족되어 이동해제 후0.35simulation초에 `CONFLICT_STOP_COMPLETE`, 최종GT0.4초에 종료했다. 현재 종료조건에 표적이동 필수조건이 없는 사실은 CONFIRMED; 관측창이 짧아 출발 전 종료됐는지, SR Action/controller 전달이 미진입했는지는 **UNKNOWN**. 실제 target command/gear 및 tree상태가 저장되지 않아 추측 수정하지 않았다. 공식 SR/원본XOSC 수정·actual재시도0.

정상 BEGIN→END ACK 평균84.470375ms/최대89.993369ms, .2초 위반0·CYCLE_DEADLINE0. 요청생성→consume최대37.313867ms, publish→reply최대16.355178ms, core계산최대14.544593ms. 요청간격 평균282.831226/최대354.619797ms, 5간격 중.2초초과3은 별도 기록: wall-clock20Hz PASS가 아니다. 정상 종료제동 API·SR tick·readback37.042140ms. fault Abort actual은 NOT_RUN(정상 종료제동과 구분). 최종 양의 throttle0·충돌0. 표적 종방향제어·Ego FOLLOW주행·회피주행·보행자actual·CLEAR/자동재출발은 이번 검증 범위 밖이다.

WSL/서버/SR/peer/core/인지worker/Apply/Restore 각1, 자동재시도0. runtime/core/인지worker/서버/holder/Apply/Restore **exit0**, Context/IO 정리PASS·강제종료0. Town02 World5013176480648288955 동일, map load/reload0, settings/weather/view 복원PASS, 신규Actor0·기존111개 보존. Windows 두 규칙 Persistent/Active Store4/4·WER 초기부재 복원PASS. holder직후Running→독립목록조회Stopped, 관련프로세스·2000~2002연결0. 준비 중 enum/null 포트 관측이 불완전했지만 기존 제한 안에서 RPC 준비를 통과해 실제 시나리오 진입. 별도 사용자 준비 질문0, 실제 OS UAC 승인 수행. 종료 후 첫 제한환경 WSL목록조회 access-denied는 보존하고 읽기전용 권한 조회 exit0으로 확인했으며 신규기동 없음.

최소 변경 운영7파일: scenario_continuity.py의 구역내 유일한 측정표면군집(≥3점)·선택점 provenance·v3 stop-only 검증, ros2_contract.py의 v3 nullable/absent/off-route 보존, m3_follow.py/ScenarioCoreBridge의 route base→위험제약→Controller.step1, ScenarioSession/ScenarioActuation의 stop-only readiness 및 응답검증, scenario_runtime.py의 정수해제 readback. 기존 Controller/인지모델/PI·기한·phase·공식SR·원본XOSC 유지. 오프라인Python 고유18 PASS(24실행, 중복6, 최초fixture오류4/후속fixture오류2 보존), R75저장첫6·R78전체6 명령/target/직렬화/direct상태동일, R79저장4신규표면 링크0→3 및 실패frame113829 정지연결. 저장재생의113829 Ego는 이전Ego에 시계정합을 맞춘 대역이며 과거실측으로 표현하지 않음. 실제 추가추론은 이번 승인된worker만, 저장재추론0.

실행소스295·테스트17·helper6 스냅샷/해시, actual원본436파일 보존. 실행 중 및 종료 후 운영소스 변경0(READY전·정리후 검증; 순간변경 탐지 보장 아님). V1·과거V2본문·R75/R78성공·R76/R77/R79실패·기존미커밋/HEAD 보존. Git commit/push·Notion·설치0. **M4 INCOMPLETE**.

다음 작업 하나: SR의 교차표적 SpeedAction→target controller 실제명령·이동 연결을 확인하고, 이동조건 충족 전 정지센서 기준만으로 시험이 끝나는 경계를 보완한다. Ego 제어입력에 GT를 넣지 않고 독립 시험완료/평가 조건으로만 구분해야 한다. 추가 actual은 새 승인 필요. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-80/`의 FINAL_ASSESSMENT.json, FIRST_ERROR.json, actual-feature-provenance.json, analysis-01/cycle-timing.json, preservation.json, package/INTEGRITY.json.

---

## 2026-11-02 — 재개79: 실제 단일시험 NOT_PASSED, 정지명령 5주기·표적 이동 0m

**MOVING_CROSSING_LIMITED_ACTUAL_NOT_PASSED / ACTUAL_FAILED**. 새 Run `m4sr-live3-2d90fa5cc7434a65a74010e9ff8a3ef5`. 실제 센서→DDS→원격 Controller.step→consume→동일 정지 proposal CARLA apply/readback **각5회**(입력113824~113828, 확인113825~113829), 정상 완료 ACK15. 제6주기 PARK/BEGIN ACK2 이후 codec에서 차단되어 총 ACK17이며, 제6요청 publish/step/consume/apply는 없다. 최종 양의 throttle0. 원격 base2.777777778→target0, throttle0/brake1 유지.

독립 GT의 교차표적 수평 이동량 **0m**. 작은 3D 속도최대0.003038m/s는 수직 안착이며 교차이동이 아니다. 따라서 **A 이동표적RISK 실패 / B 신규측정 연속성0연결 실패 / C 정지표적 위험→원격정지 5주기 PARTIAL / D CLEAR·자동재출발 NOT_RUN / E 보행자actual NOT_RUN**. 원본 신규 RISK 측정113823/113825/113827/113829 중113823은 준비캐시,113829는 DDS 전 차단; 원격에서 신규로 소비된 것은113825/113827 **2개**다. R78 저장자료 오프라인 2연결을 이번 actual로 세지 않았다.

확인된 결함 세 가지: ① 새 이동해제값 문자열 `'1'`이 공식 SR `CheckParameter`의 숫자 비교를 통과하지 않아 실제 표적이 출발하지 않음. **actual 종료 후에만** `scenario_runtime.py`의 해당 값 한 줄을 정수 `1`로 수정, 공식 클래스 실제 AST 본문으로 수정전 RUNNING/수정후 SUCCESS 확인2 PASS. 재실행0. ② bbox에 연결된 전체 Radar 표면 평균이 배경 반사점 영향으로0.964/1.154/2.041m 변동하여0.75m 연속성 문턱을 초과. 점은 객체중심·실제 이동으로 해석하지 않았고 문턱완화 없음. ③ frame113829는 crossing RISK가 있지만 기존 LeadSelection route rejection 후 `_scenario_selection`의 `scenario request requires a valid on-route sensed lead`에서 안전중단. 이 FOLLOW 선행차 전제와 교차위험 정지전용 입력의 결합은 아직 수정하지 않음.

정상 BEGIN→END ACK 최대87.778192ms/평균80.078957ms, .2초 위반0·CYCLE_DEADLINE0. 원격계산최대13.421580ms, 요청생성→consume최대36.600397ms, publish→reply최대16.344733ms. 요청간격은 평균263.245499/최대353.539608ms(4간격중.2초초과2)로 별도 기록; wall-clock20Hz PASS 아님. Abort 제동 API·SR 소유 tick·다음frame readback **8.536784ms**. 초기ActorPreparation·실제GNSS/IMU/RGB/Radar 준비PASS, 최초RGB1.428943s.

WSL/서버/SR/peer/core/인지worker/Apply/Restore 각1회, 재시도0. **runtime/SR exit1은 실패 그대로**, core/인지worker/서버/holder/Apply/Restore exit0, Context/IO·소유프로세스 정리PASS, 강제종료0. Town02 World5587789022267152253 유지·map load/reload0·settings/weather/view 복원PASS, 신규Actor0/기존111개 보존. Windows Persistent/Active Store4/4·WER 초기상태 복원PASS. holder직후Running→독립조회Stopped; 관련프로세스·포트0. 안전 종료·원복 성공을 기능성공으로 세지 않는다.

구현: opt-in `moving_crossing_stop_v1`/`autonomy.scenario.crossing.v3`, 측정frame/time·범주·bbox·표면점의 tentative 연속성 근거와 원격 독립 확인, SR 소유 이동Action/독립 기하·안전평가 연결. 확정객체ID·GT 제어입력·CLEAR·출발허가 생성 없음. 기존v1/v2·R75 FOLLOW·R78 producer·Controller·.2초/.05초 계약 유지. 집중Python 고유19 PASS(20실행, 최초fixture오류1 및 재검사1 원본보존), PS진입3 PASS, R78 저장3프레임/5요청 원본command·target/v2wire 동일 및 direct Controller상태 동일. 공식XSD·설치지도 기하검사PASS. 사후 숫자형 수정2검사는 별도이며 actual 검증이 아니다.

실행당시295운영소스·16테스트·helper6는 `pre-execution-snapshot-final/`, `pre-execution-helpers-final/`에 보존; READY전/정리후/사후수정직전 해시동일. 현재운영소스는 사후한줄수정으로 실제판본과 다르며 `post-actual-repair/` 및 `source-manifest-after.json`으로 구분. 순간 파일변경 검출을 보장한다는 뜻은 아님. R75/R78 성공·R76/R77 실패·V1·이전문서본문·미커밋 보존, 승인소진. Git commit/push·Notion·설치0. **M4 INCOMPLETE**.

다음 작업: 교차위험 정지전용 v3 입력에서 FOLLOW 선행차 전제와 분리할 최소 경계 및 배경반사점에 흔들리지 않는 센서 표면 연결을 저장원본으로 보완한다. 사후 이동신호 수정의 actual 효과는 미검증이며 다음 actual은 새 승인 필요. 이번 시도는 종료, 사용자 필수 원복작업 없음. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-79/`의 FINAL_ASSESSMENT.json, FIRST_ERROR.json, actual-feature-provenance.json, analysis-01/cycle-timing.json, preservation.json, package/INTEGRITY.json.

---

## 2026-11-02 — 재개78: 중복 bbox 위험 근거 보완 및 실제 원격 정지 PASS

**CONFLICT_REMOTE_STOP_LIMITED_ACTUAL_PASS**. 새 Run `m4sr-live3-78e4a307865b44cfbc5818e6fb0583bb`. 실제 신규 RISK3프레임(118411/118413/118415), UNKNOWN0, 요청·Controller.step·consume·CARLA apply/readback **각6회**, ACK18, 양의 최종 throttle0. 최초 캐시118409와 stride 재사용3요청은 새 측정3개에 포함하지 않았다. 기존 정지표적의 차량범주 표면 점105개(38/28/39)가 FEATURE_LEVEL_MULTI_BBOX 출처로 고정 구역 안에 확인됐다. 전체 raw index/label/confidence·대표 선택·RGB해시→v2 packet reason→원격 CONFLICT_RISK_STOP 연결 PASS. base2.777777778m/s→target0 및 원격 정지proposal(throttle0/brake1) 그대로6회 적용·다음frame 확인; SR 강제덮어쓰기 없음.

BEGIN→END ACK 최대86.649280ms/평균85.431262ms, .2초 위반0·CYCLE_DEADLINE0. 원격 계산최대14.418609ms, 요청생성→consume최대38.516883ms. 요청간격은 별도 평균293.513260/최대370.685829ms(5간격중.2초초과3)로 wall-clock20Hz PASS가 아니다. 정상terminal 제동38.004469ms 확인; fault Abort는 이번 actual NOT_EXERCISED(.2초 계약 유지).

운영변경은 `conflict_observations.py`의 `_measure/collect` 한 파일: 모든 매칭이 같은 crossing/person 범주일 때 최고confidence→최소rawindex 대표에 점1회 기록. 혼합범주·미지원라벨은 계속제외, 검증객체ID/footprint/Cartesian속도/자유공간을 생성하지 않는다. v2코덱·Controller·R75 FOLLOW·Launcher/WSL/UAC·안전기한 불변. 고유Python16+PS진입3 PASS. 첫 검사수집오류3(경로·메서드명)와 사후 정상종료시각집계오류는 원본 보존/해당 도구만 수정. R77 저장자료 실제producer 재생10신규RISK/360점·codec/core19회(step1), 모델추론0; 과거R77 actual FAIL을 대체하지 않음.

WSL/서버/SR/peer/core/인지worker/Apply/Restore 각1회·재시도0. runtime/core/worker/서버/holder/UAC exit0, Context/IO 정상. Town02 World17561654677967149408 유지·map load/reload0·settings/weather/view 복원PASS, 신규Actor0/기존111개 보존. Windows Store4/4·WER 초기부재 복원PASS; holder직후Running→독립조회Stopped, 관련프로세스/포트0. 운영292소스·테스트15·helper6 실행전후동일. 승인소진, Git/Notion/설치0.

R75 성공·R76/R77 실패/V1·과거문서본문 보존. 이번은 정지표적의 표면RISK→원격정지 기능 검증이다. 실제 이동교차차량 양보·보행자 횡단·제동거리·tracking/CLEAR/자동재출발 NOT_RUN/미완성, **M4 INCOMPLETE**. 다음 단일기능은 기존 정지제약을 유지한 교차차량/보행자 실제관측 연속성·이탈근거 producer 연결이며 실제 실행은 별도승인. 현재 사용자 필수 복구작업 없음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-78/` FINAL_ASSESSMENT.json, actual-feature-provenance.json, analysis-01/cycle-timing.json, FIRST_ERROR.json, preservation.json. 통합ZIP과 CRC/멤버SHA256 검증은 package/INTEGRITY.json 참조.

---

## 2026-11-02 — 재개77: 정지표적 위험→원격정지 ACTUAL_FAILED

Run `m4sr-live3-2a35ad833bd14f33a572e0c957cc4379`. R76 운영소스292개·테스트14·helper6 유지, 재구현/과거61검사·R75재주행0. 명시적 사용자 승인으로 공식 단일흐름만 수행했고 준비/실행 중 병행분석Python0. 실제 계수: {"new_risk_count": 0, "actual_cycles": 20, "controller_step": 20, "consume": 20, "normal_apply": 20, "normal_readback": 20, "phase_ack": 60, "positive_final_throttle": 0}.

실제 .2초 주기최대104.462972ms/위반0, UNKNOWN 이유로 양의base2.777777778→0 제약20회. RISK0의 원인은 중복 bbox의 모호성 제외로 구역내 지지점이 없었기 때문(CONFIRMED); 정책변경 없이20요청 상한에서 Abort제동37.563748ms 확인. 정상RISK완료는 FAIL. 첫 파생분석의 Abort시작키 오류와 지지점전체0 과도한 assertion은 원본 보존 후 analysis-02에서 수정, 운영변경/actual재시도 없음. 자세한 최초오류는 ROOT_CAUSE/FIRST_ERROR 참조. 다음은 저장근거로 중복 가설과 실제객체 중첩을 구분하는 producer 연결의 최소 보완이다.

Windows=RESTORED_READBACK_PASS, Apply/Restore exit=0/0, 서버exit=0, holderexit=0, 최종WSL=Stopped. 실제 World/Actor/제동·시간 판단과 최초오류는 아래 R77 FINAL_ASSESSMENT·원본 참조. 실행하지 못한 단계는 NOT_RUN이며 프로세스 종료를 World복원으로 간주하지 않는다. 실제재시도0, 소스동결 전후동일, Git/Notion/설치0.

R75 실제FOLLOW 성공·R76 실패 원본 유지. 이번 범위는 기존 정지표적의 센서표면 RISK→원격 정지에 한정한다. 실제 교차차량/보행자 이동회피·CLEAR/이탈·자동재출발 NOT_RUN, M4 INCOMPLETE. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-77/` FINAL_ASSESSMENT.json·cycle-timing.json·preservation.json 및 package/CARLA_M4_R77_CONFLICT_REMOTE_STOP_EVIDENCE.zip.

---

## 2026-11-02 — R76 위험 관측의 원격 정지 제약 구현

`CONFLICT_REMOTE_OFFLINE_READY_ACTUAL_PREFLIGHT_BLOCKED`. v2 위험 packet→기존 base target 정지제약→단일 Controller→동일 proposal 적용을 좁은 정지진단 profile로 연결했다. 고유61 오프라인 PASS, R75 저장167개 기능OFF 동일. 실제는 서버준비 UNEXPECTED_RELATED_PROCESS로 RPC/SR/DDS 이전 차단, 새기능 step/consume/apply/readback0. 준비 중 병행한 분석Python의 간섭 LIKELY; 포트 관측불완전 원인 UNKNOWN. 서버exit0·Windows원복/holder/후속Stopped 확인, World RPC복원 NOT_VERIFIED. 재시도0.

R75 remote FOLLOW ACTUAL_PASS 유지, M4 INCOMPLETE; 일반 actual_ready=false와 CLEAR/재출발 차단 유지. 다음은 새승인 하 같은 RISK→원격정지 단일진단. 분석준비를 먼저 마치고 서버준비 중 별도WindowsPython을 실행하지 않는다. 상세·원본·실행소스·통합ZIP: `results/analysis/2026-10-12-m4-system-integration/resume-76/`. Git/Notion/설치0.

---

## 2026-11-02 — 재개75: 실제 원격 Controller 정지선행차 FOLLOW PASS

**REMOTE_FOLLOW_LIMITED_ACTUAL_PASS**. Run `m4sr-live3-5e473b51dedf4c3d8830c7b4f473a6d5`. 새 명시 scope에서 센서→DDS→원격 ScenarioCoreBridge/Controller→consume→CARLA 정상 명령→다음frame readback **각167회**, ACK501, 양의 throttle167회. CRUISE39/FOLLOW128 모두 포함, local fallback0. 입력117520~117686, readback117521~117687.

전진6.886383m, 주행GT최고8.513208km/h(센서8.483643), 최소/최종gap3.109620m, 충돌0. 정상 센서·GT≤.2m/s hold1.000000015초 후 terminal fullbrake 확인37.187578ms/GT .001216717m/s. 정상 감속은 throttle감소(정상brake0)였으며 8.35초에 정상종료; 18초만료/Abort actual은 NOT_EXERCISED.

새 remote profile 정상CYCLE.2초 실제167/167 준수, 최대70.288349ms·CYCLE_DEADLINE0. 요청생성→consume최대17.759526ms. 요청발행 간격은 평균214.273230/최대324.996356ms로 별도이며 wall-clock20Hz PASS가 아니다. simulation dt.05 유지. R67 READY전/정리후 해시검증 PASS. 센서callback각171/저장RGB169, 기존 유효 전방관측 재사용 유지.

RPC0.9.16/Town02/World3040864637875519956 A~E동일·load/reload0·ClearNoon·settings/weather/view복원 PASS. 신규Actor0/기존111개 보존. runtime/core/worker/서버/holder exit0·강제종료0·Context/IO PASS. Apply1/Restore1 exit0·독립Store4/4·WER부재 PASS, 최종UbuntuStopped·프로세스/포트0.

운영10파일 최소수정, 집중고유16PASS; Controller/PI/센서/모델/direct/R74 brake-only/공식SR/원본XOSC 보존. 실행290소스·4테스트·6helper 동결. 최초 도구검토 거부 후 새 직접승인으로 실제1회만 실행; 승인소진·재시도0. 분석01 중복메타행 assertion과 분석02수정은 사후 파생작업이며 실제재실행 아님. 과거실패/V1/V2/R74원본 보존.

**M4 INCOMPLETE**. 한 정지선행차 조건의 원격 FOLLOW 성공을 M3/전체안전·20/35km/h 완료로 확대하지 않는다. 다음 단일기능은 기존 M3 교차차량·보행자 관측을 원격 코어 계약에 연결(근거없는CLEAR 차단), actual 별도승인. Git/Notion/설치0.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-75/` README.md, assessment.json, cycle-timing.json, preservation.json, 통합 package/CARLA_M4_R75_REMOTE_FOLLOW_EVIDENCE.zip 및 INTEGRITY.json.

---

## 2026-11-02 — 재개74 continuation-03: Windows 복구 및 실제 CARLA–ROS2 무가속3/3 PASS

**LIVE3_FUNCTIONAL_V2_3_OF_3_PASS**. Run `m4sr-live3-4ed30fa37b8645f4a4ffda05ecc0c9a7`. R73 복구 전 새 조회 미복구 확인 후 신규 복구 UAC1회(PID15036 exit0), 독립 Store4/4·WER 부재 PASS. 이어 미사용 R74 단일시험을 공식 경로로 수행했다. 실제 센서→DDS→원격 Controller.step→consume→CARLA full-brake apply→다음 frame readback 각3, phase ACK9. 양의 최종 throttle0. 입력114260~114262→readback114261~114263.

BEGIN→END ACK 65.968554/64.686513/57.987422ms, 요청생성→consume 약13.05~13.28ms. CYCLE_DEADLINE 재발0. 실행 프로필은 functional_v2(10초); strict.2초는 측정상3/3 충족일 뿐 별도 strict 실행 PASS가 아니다. Abort NOT_EXERCISED; 정상terminal 제동35.909986ms 별도 확인. 기존 유효 전방 관측 재사용(age.05/0/.05초)을 유지했으며 새 RGB 추론3회로 표현하지 않는다.

RPC0.9.16/Town02, World8593303002402161950 A~E 동일·load/reload0·ClearNoon·settings/weather/view 복원 PASS, 신규Actor0. runtime/core/인지worker/서버/holder exit0·Context/IO PASS·강제종료0·관련프로세스/포트0. 시험 Apply/Restore 각1회 exit0·독립원복4/4 PASS. Ubuntu 최초Stopped→holder직후Running→후속독립Stopped. 기존290 운영소스/3테스트·6helper 동결 확인, 새 운영수정·재검사0.

관찰 NOT_CONFIRMED/명시적 면제 유지. 과거 실패·PARTIAL 원본/V1/V2/미커밋 보존. R74 실제예산 소진·재시도0, 원격 가속/FOLLOW 이번NOT_RUN, M4 INCOMPLETE. 다음은 별도 지시·승인 하 원격 출력의 제한된 FOLLOW 연결/시험. 사용자 수동복구 불필요.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-03/`의 README.md, assessment.json, cycle-timing.json, preservation.json. 통합ZIP은 같은 경로 package/CARLA_M4_R74_RECOVERY_AND_LIVE3_CONTINUATION03.zip, 최종크기/해시/CRC/누락은 package/INTEGRITY.json. 추가 실제 실행 없음.

---

## 2026-11-02 17:48 KST — 재개74 continuation-02: 현재 Windows 미복구 확인

**PARTIAL_WINDOWS_RESTORE_PENDING; 실제 정상0/3, step/consume/apply/readback/ACK 각0.**
17:48:23 KST 새 읽기 전용 조회(exit0)에서 R73 정확한 두 방화벽 규칙의 Persistent/ActiveStore 초기값 일치0/4, 앱 WER 잔존을 확인했다. 과거 조회/영수증 부재를 현재 증거로 대체하지 않았다. 자동 UAC/Restore·새 WSL/CARLA/SR/DDS/추론0. 기존 R74 단일시험 예산 미사용, 실제 Run/영수증 미발급.

운영 소스290개·최종 테스트3개 해시 동일; continuation-01 국소4+연결2+관찰면제2 결과 재사용, 재검사/운영 수정0. 기능진단v2/strict.2초 NOT_RUN·Abort NOT_EXERCISED, M4 INCOMPLETE. 사용자 대화형 관리자 PowerShell의 기존 백업 원복 명령을 안내했다. 현재 복구가 확인되기 전 실행 금지. 기존 V1/V2 본문·R73 실패·이전 ZIP 보존.

근거/복구 명령/새 PARTIAL ZIP: `results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-02/`의 README.md, windows-readback-current.json, RECOVERY_ACTION.md, package/INTEGRITY.json. 이전 결과를 덮어쓰지 않고 누적했다.

---

## 2026-11-02 — 재개74 이어가기: 문맥 결함 수정·연결 리허설 통과 / Windows 원복 대기

**PARTIAL_WINDOWS_RESTORE_PENDING, 실제 정상0/3·Controller.step/consume/apply/readback/ACK0.** 현재 운영소스는 R73 종료후 manifest290개와 동일하다. 테스트 Render-OfflineText의 전체명령 치환 시 원본 PSScriptRoot/PSCommandPath 누락을 최소수정했고 PowerShell7.6.5 국소4+저장R71/R73 연결2+관찰미확인 면제 연결2=이번8사례 PASS. 실제 helper/session writer·consumer·RPC→창→SR argv→Python 준비검사를 연결했고 외부 OS·native 동작은 대역이다. native Linux/ROS/CARLA 및 기능진단10초·strict.2초·Abort 실측은 NOT_RUN/NOT_EXERCISED. 전체회귀·새설계0.

17:20:14 KST 독립 조회에서 재개73 정확한 TCP/UDP 두 규칙(Persistent/Active)과 앱WER 원복 미완료. 사용자가 기존 관리자 PowerShell 명령을 실행해야 하며 readback 결과는 prepare-attempt-01/restored-readback.json이다. 코드기준/백업을 대조한 명령은 채팅에 안내했고 자동UAC0. 원복 전 WSL/Apply/CARLA/DDS 금지. 재개74 조건부 실제1회 예산은 미사용이며 새 actual Run/사용영수증0; 과거 소진 승인은 재사용하지 않는다.

추가지시에 따라 이미 승인된 범위의 관찰 준비 재질문을 하지 않고 기존 명시적 면제 경로를 사용하며 observation_ready=false/NOT_CONFIRMED를 유지한다. 정식 OS/도구 권한·제동·소유권·원복 조건은 유지한다. 각 시도 후 원본/실행판본/해시/누락을 포함한 진단ZIP을 제공하고 원복 대기는 PARTIAL로 표시한다. 이 규칙을 AGENTS.md에 반영했다.

기존 R74 rehearsal01~06 오류/중간PASS, R73 실패·V1·과거본문·미커밋 보존. 원래06 빈Path 직접인과는 full stack 부재로 LIKELY, 정적누락/현지동일식 재현은 CONFIRMED. 원복 후 기존 승인 범위의 실제폴더 고정·v2 단일시험으로 이어간다. 새 M3/M5·설치·Git/Notion0, M4 INCOMPLETE.

근거: results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-01/README.md, assessment.json, context-01/, rehearsal-07/, rehearsal-08-waiver/, implementation.diff, windows-readback-before.json. 로컬 PARTIAL ZIP: 같은 폴더 package/CARLA_M4_R74_PARTIAL_CONTINUATION01.zip (최종 해시는 외부 INTEGRITY.json). 기존 ZIP을 덮어쓰지 않는다.

---

## 2026-11-02 — 재개73 종료: 실제0/3·RPC World ID 전달 수정 / Windows 원복 미완료

**LIVE3_PREFLIGHT_BLOCKED, 정상0/3·원격 Controller.step/consume/apply/readback/ACK0. 기능진단10초·strict.2초 NOT_RUN, CYCLE_DEADLINE/R67효과 NOT_VERIFIED. M4 INCOMPLETE.** 새 직접승인 Run `m4sr-live3-459060134e8440b1b9df1ec3a20f19f8`에서 공식 알림 writer→동일consumer의 WSL전/UAC직전검사 PASS, WSL1·UAC Apply1(exit0)·CARLA1 실행. 실제 읽기전용RPC는0.9.16/Town02/World17857865849068118606,0.044266911초·변이호출0으로 성공했지만 PowerShell `[long]` 전용검사가 BigInteger를 거부하여 `RPC_RESPONSE_BINDING_INVALID`, SR진입전 차단. DDS/인지/센서/차량명령0. 새 actual 성공으로 확대하지 않는다.

**우선조치: Windows 설정 원복 필요.** 최초 Restore와 별도 직접승인 추가Restore가 각1회 OS취소반환, 관리자자식PID/exitcode 없음. 창 표시/사용자조작 UNKNOWN. 15:22:08 KST 독립조회에서 Persistent/ActiveStore의 CARLA TCP/UDP 두 규칙 제한과 앱별WER Type1/Count2 잔존. 추가자동요청0. 정확한 대화형 관리자 PowerShell 원복명령은 `results/analysis/2026-10-12-m4-system-integration/resume-73/WINDOWS_RESTORE_REQUIRED.md`. 기존 before.json을 사용하며 복구·독립readback 전 새 실제시험 금지. 실패 원본/영수증을 성공으로 덮어쓰지 않는다.

서버/감독기 exit0·강제종료0, import2/readonlyRPCchild/holder exit0, holder STOP LF. 초기Ubuntu Stopped→종료직후Running→독립Stopped, 소유PID/관련프로세스/포트0. Actor생성0, World/settings/weather/view/Actor복원과 실제제동은 NOT_RUN. 전체 preparation exit1과 자원반납을 구분.

이번 구현은 알림9필드·Run/승인/source/helperSHA·UTF8·UTC문자형을 공식 writer/consumer에서 검증하고, 종료후 `m4_rpc_preparation.ps1:Test-M4RpcWorldId/Invoke-M4RpcPreparation` 및 `m3_pi_window.ps1:Assert-M4WindowRpcEvidence`에 정확한 uint64 정수 검증을 공통 연결했다. 숫자값을 double/string으로 변환하지 않고 null/bool/소수/음수/범위초과를 차단. Run/PID/지도/버전/시간/포트 보호·원격코어·시간정책·direct/FOLLOW는 유지. 실제 동결290소스/6helper 불변 확인후 종료후 수정2파일 분리; 수정 actual 재실행0.

최종 고유65 PASS(실행91/중복26/최초UTC검사FAIL1 보존), 종료후 영향검사49 PASS. 저장 실제 큰ID로 수정전거부→수정후RPC/창/JSON정밀도 보존을 확인했다. 대역 PASS는 actual아님. 과거R71 raw332/R72 raw51 hash불변, V1/이전본문/미커밋 보존. 신규M3/M5개발·전체회귀·Git/Notion/설치0. R19실패/R28directFOLLOW PASS/R56C7 PASS 유지.

다음 단일 개발목표는 **Windows 복구 확인 후 새승인으로 수정된 전달 경계를 통과한 실제 센서→원격Controller3주기**. 이미 완료한 수정/전체회귀를 반복할 필요 없음. 근거 `resume-73/FINAL_RESULT.md`, assessment.json, cycle-timing.json, test-summary.json, ROOT_CAUSE.md, final-independent-readback.json, execution-frozen-source-verification.json, source-manifest-final.json(실행본), source-manifest-post-execution.json(종료후), preservation-final.json.

---

## 2026-11-02 — 재개72: 실제0/3·UAC 알림 형식 차단 / v2 오프라인·M3 연속성 연결

**LIVE3_PREFLIGHT_BLOCKED, 실제 정상0/3·Controller.step/consume/apply/readback/ACK0. FUNCTIONAL_DIAGNOSTIC/STRICT_CYCLE NOT_RUN, CYCLE_DEADLINE 및 R67효과 NOT_VERIFIED.** Run `m4sr-live3-dd03a5daaec64769be063d3f3065bc54`에서 WSL신규1·Plan/import2 PASS(Context0), 이후 Codex 작성 알림JSON의 `RunId`와 공식consumer의 `run_id` 불일치로 StrictMode 예외가 발생했다. UAC/서버/RPC/SR/DDS/인지/차량명령0이며 OS승인취소나DDS실패가 아니다. 원본수정·자동재시도0, WSL예산소진·Run재사용금지.

holderSTOP LF exit0, import2 exit0, 소유PID잔존0. 초기Stopped→종료직후Running→14:43:57 KST 독립Stopped. 방화벽/WER **UNCHANGED_NOT_APPLIED**, Actor/World복원·서버exit·차량제동 NOT_RUN. 실행소스290/helper6 불변확인 후 종료 이후 변경을 분리했다.

실행 전 functional_v2의 정상CYCLE/요청10초를 peer/core/Phase/pending/consume에 일관되게 연결하고 기존strict.2초·Abort.2초·guard.05초·600/20초·센서유효성·가속0를 보존했다. v1/default/direct/FOLLOW/C7 기본은 불변. R71RPC→창→SR 보호경계 및 저장actualproof PS검사PASS이나 이번 actual은 그전차단. 종료후 기존delivery도구에 정확한 `write_uac_notification`/`--notify-uac`를 추가, 실제consumer오류재현과 수정대역PASS(실제재실행0).

별도 `experiments/m3_conflict_tracking/`에 현재RGB/Radar 관측의 잠정후보ID 연속성, 독립footprint/명시적free-space 입력검증, 같은ID 이탈관측→기존ConflictCore/Controller 연결을 구현했다. 관측소실을CLEAR로처리하지 않으며 실제footprint/free-space생산·실제ID정확도는미검증. actual_ready=false, Runner활성화0. 고유80개 최종PASS(실행89/중복9, 최초테스트참조오류3원본보존). M5PREFLIGHT_BLOCKED/eligible=false, 성공률분모0. 기존136전체/C7/threaded163재실행0.

다음 핵심은 **새승인+공식알림writer로 실제센서→원격Controller3주기**. M4 INCOMPLETE, 기존R28직접FOLLOW PASS와원격actual미완료구분. V1/과거본문/raw/미커밋보존, Git/Notion/설치0. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-72/FINAL_RESULT.md`, assessment.json, source-manifest.json(실행동결), source-manifest-post-execution.json(알림수정후), preservation-final.json.

## 2026-11-02 — 재개71 종료: 실제 RPC 준비 PASS / 창 표시 경계 차단 / M3 센서 생산기·M5 적격성 연결

**LIVE3_PREFLIGHT_BLOCKED, 정상0/3·원격 Controller.step0·consume/apply/readback/ACK0**. 새 직접 승인 Run `m4sr-live3-12455ac5c84b4f479c706096dad93bb5`에서 WSL1·UAC Apply/Restore 각1(exit0)·CARLA1을 실행했다. R70 새 읽기전용 RPC 경로 actual PASS: client/server0.9.16, Town02, World3864824686713182196, 0.05739826초, 변이호출0. 그 다음 `m3_pi_window.ps1`의 종전 Show/Listen 단독조건이 `Owned RPC listener missing`으로 중단시킨 것이 CONFIRMED. 실제 SR/ROS2 peer·core/인지/차량명령0, CYCLE_DEADLINE 및 R67 소스검증 이동 효과 NOT_VERIFIED. 실제 창 부재나 사용자 조작으로 추정하지 않는다.

서버/감독기 exit0·강제종료0·프로세스/포트0. UAC 원복과 Persistent/ActiveStore·WER 독립 readback PASS. holder STOP LF exit0·소유PID잔존0, 즉시Running 이후 14:09:12 KST 독립조회 Ubuntu Stopped. 프로젝트/SR Actor생성0, runtime 미진입이므로 World/Actor 복원은 NOT_VERIFIED/NOT_RUN이며 정상복원 PASS로 바꾸지 않는다. 승인소진·자동재시도0·이번Run재사용금지.

정리 후 실행소스290/helper6 불변을 확인하고 신규변경을 분리했다. Live3 Show에만 공식 RPC gate의 Run/PID/실행파일/시각/버전/지도/World/300초 준비창과 현재endpoint소유 확인을 연결했다. default legacy Show/Close·가시성·런타임 직전 소유권 보호 유지. 수정 후 actual NOT_RUN. M3 `ConflictObservationAdapter`는 기존 raw RGB 차량/person+동일frame Radar+센서Ego4출처→표면반사점 위치·구역위험을 생산한다. bbox중첩은 모호함으로 제외, 원시radial속도를 Cartesian으로 사용하지 않음. frame-local ID만 기록하고 tracking/크기/오차/free-space/이탈은 미확정; CLEAR생성0. FrontPipeline opt-in hook 기본None, actual활성화0. 실제 SensorEgoProvider의 DERIVED Ego+4 SENSOR 출처를 코어까지 보존하여 UNKNOWN→기존Controller 제동을 오프라인 확인했다.

M5에 A/B·시나리오·평가단위·명시적 IN_ODD proof 결합을 추가했고 현재 진단을 정상주행 분모에서 제외했다. 원본6건 분류에서 R28 ACTUAL_PASS/R19 SAFE_ABORT(원판정NOT_PASSED) 유지, A/B 적격반복0·성공률null. R70에서 빠졌던 M1/M2 evaluate API도 R69동일해시 원문으로 최소복구했다. 고유 **62 PASS**(실행86/중복24/FAIL0), 해당 변경 영향만 검증했으며 기존136 전체·C7·threaded163 재실행0. 저장 R19 114218 형식재계산,114219 새추론없음 INVALID,114220 필요Ego원본없음 NOT_VERIFIED; 합성계약구역이고 새추론/actual 아님.

다음 M4 핵심은 **새 승인으로 보완된 창 연결을 거친 실제 센서→원격Controller3주기**이며 .2/.2/.05초·가속0 유지. M3는 실제 동일객체 추적/범위·이탈·독립자유공간이 남고 실제출발 NOT_READY. M5 반복평가·M4전체 INCOMPLETE,80%/90%달성률 미산정. V1·과거V2·R19FAIL/R28PASS/R56C7PASS·R70/R71실패·미커밋 보존, Git/Notion/설치0.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-71/FINAL_RESULT.md`, assessment.json, cycle-timing.json, execution-frozen-source-verification.json, post-execution-implementation.diff, source-manifest-post-execution.json, test-summary.json, saved-sensor-contract-replay.json, m5-derived/, preservation-final.json.

---

## 2026-10-27 — 오늘 개발 종료: B 제한 실제검증·누적 Git/GitHub/Notion 동기화 확인

**B 단일시험 EXPECTED_FAIL_CLOSED·정리 PASS.** 정상4개(frame112727~112730), publish/step5·consume4. 5번은기한전계산됐으나peer STREAM_TIMEOUT으로미소비, 이후158개미발행. 원본163전체재생성공아님. 만료후신규계산/정상소비·자동재개0, WSL Stopped·소유잔존0. 추가B/C/CARLA실행·튜닝없음.

**누적 저장 확인:** 시작로컬/실제원격main `d5ee2cd3da9906111880d63cc96d5e5c07f30a13` → 기술체크포인트 `c8de74bd9f7a5b4c476eeb271dc80673decf73c0`, 선별115파일 정상commit/push·독립원격SHA/파일/V1blob확인PASS. 재개23~39를누적반영했고M3및재개22이전은기존포함내용과대조했다. 정확한시험기간은추정하지않고10/14·10/26·10/27실제기록을사용했다.

**Notion PASS:** 루트·01·04의10/12내용, 02·03의9/11상세/9/13후속내용을각각기준으로누적누락반영. 기존5페이지갱신+M4상세1페이지생성,6개재조회완료. 기존본문전체·참조33개·링크33개보존. 상세 https://app.notion.com/p/4055985bbc7d81ecbdd9c62ad4530565 . 기술링크는검증된c8de74b에고정하며,이번종료문서후속커밋의최종SHA는최종보고/로컬영수증으로분리해자기참조갱신을하지않는다.

raw/RGB/영상/dump/model/env/백업/실행승인영수증·Notion원문은LOCAL_ONLY. 원본유지·분류완료,미분류/검토필요/저장서비스차단0. 로컬raw없이GitHub clone만으로전체회귀/actual재현가능하다고표현하지않는다. OneDrive등외부백업완료미확인. V1바이트·과거V2·FAIL/actual원본보존.

**다음작업하나: 별도지시로 C장애주입시험의오프라인준비.** Cactual·CARLA–ROS2 NOT_RUN, M4전체미완료. 재개36A163은당시소스actual이고재개38보호수정actual로소급하지않는다. M3속도PAUSED/Baseline·C1~3FAIL/C4미검증·환경B CLEAR NOT_READY·Unreal/RGB/overshoot OPEN·35km/h/IN_ODD90%미달성목표유지. 오늘추가개발/실험/자동예약없이종료한다.

근거: `docs/GIT_CHECKPOINT_2026-10-27.md`, `docs/checkpoints/2026-10-27-m4-resume39/SYNC_STATUS.json`, CUMULATIVE_DELTA.md, 로컬 `results/analysis/2026-10-12-m4-system-integration/resume-39/sync/`(technical-github-receipt.json, notion/completion.json, final-receipt.json). 아래의PENDING/과거현재상태는각작성당시이력이다.

---

## 2026-10-27 — M4 재개39 Phase2: 실제 B 예상 안전중단 PASS / 누적 저장 진행

실제 Scenario DDS B를새승인으로1회수행했다. **정상응답4개(frame112727~112730), 요청publish5/step5/consume4, EXPECTED_FAIL_CLOSED·cleanup PASS.** 요청5는core-local기한전에계산·응답했으나peer STREAM_TIMEOUT으로정상소비차단. 이후158개미발행(미완료suffix159). 원본163전체재생PASS가아니며 정상prefix·발행간격4개만검증했다.

peer anchor12.414817305→deadline12.614817305→latch12.614851575초. 만료후신규계산/결과소비·자동재개0. RTT4개평균14.063071ms/최대14.585422ms, 발행간격오차최대5.129906ms≤10ms, 누적drift15.043474ms별도. 사례3.723212362초. 실제ROS2자식2개/core·peer exit0/강제종료0/소유잔존0, STOP LF정리와WSL Stopped원복확인. 운영소스변경0, CARLA/추론/차량명령/UAC/설치/시스템변경0.

이번새승인으로Git/GitHub/Notion누적저장을진행한다. 로컬main·실제원격main의시작SHA는둘다`d5ee2cd3da9906111880d63cc96d5e5c07f30a13`(재개22까지체크포인트). 소스·문서누적미반영은재개23~39중심. Notion은페이지내용별마지막반영점이달라9/13~10/12이후누락을각각확인한다. 현재이구간작성시점의commit/push/Notion쓰기완료는아직PENDING이며검증후종료구간에추가한다. 약2주시험기간은사용자설명이며시작·종료일/무변경을추정하지않는다.

**다음하나: C장애주입오프라인준비.** 별도지시전실행0. Cactual·CARLA–ROS2통합NOT_RUN, M4미완료. 재개19FAIL/28직접FOLLOW/35smoke/36A163당시소스PASS·37최초FAIL·38수정·기타OPEN유지. 기존35/36 actual에38보호코드검증을소급하지않는다. 환경B다차선과DDS B는별개다.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-39/phase2/README.md`, assessment/timing-summary/per-request-verification/execution-closed/preservation-check 및실제raw. 경량저장과최종동기화는 `docs/GIT_CHECKPOINT_2026-10-27.md`, `docs/checkpoints/2026-10-27-m4-resume39/` 참조. V1·과거본문·raw·미커밋원본보존.

---

## 2026-10-14 — GitHub 누적 코드·문서 저장 확인 / raw 원격백업 미확인

통합 커밋 `13979d9020ab876ad9f46b040a1918740ea104aa` (`checkpoint: preserve M3/M4 integration through resume22`)을 기존 GitHub main에 정상 fast-forward push했다(exit0). 독립 ls-remote 및 fetch 결과 같은 SHA, 원격 tree5,958파일=선별 집합, 신규5,347/변경15=5,362파일 확인. V1 519,340bytes/SHA256 유지, 기존 V2 원문·작업 원본 보존, 재개19 194개 및 재개06/08 덤프 대조 일치. 미분류0. Git 제외 원본은 삭제하지 않았으며, 프로젝트 LOCAL_ONLY_EVIDENCE **16,309파일/9,053,374,225bytes**(이번 백업 작업의 원본·기록29개 포함). 외부 환경/모델은 별도 목록이고 원격백업 NOT_VERIFIED.

**코드·문서 체크포인트와 GitHub 반영 PASS / 전체 데이터 백업 PARTIAL**이다. 세부 파일 목록·그룹별 수·보존 근거: `docs/GIT_CHECKPOINT_2026-10-14.md`, `docs/checkpoints/2026-10-14/completion-source.json`. 이 완료 기록은 별도 문서 커밋으로 보존하며 최종 ref는 push 후 다시 확인한다. 기능 테스트/실제 실행/추론/UAC/설치/Notion0, 과거 성능 FAIL·NOT_RUN 및 재개22 offline63PASS/actual NOT_RUN 상태 불변.

다음은 **별도 새 승인 이후 M4 재개23 ClearNoon 단계별 readback·초기날씨 복원 단일 actual 검증**. 이번 백업 승인으로 실행하지 않는다.

---

## 2026-10-14 개발 종료 — 재개22까지 누적 Git 체크포인트

마지막 공통 main `1a41596742b8e3f911b3768eb3d0894581fc3fce` 이후 M3 환경B·M4 ROS2/SR·공통 실행도구와 전체 문서·작은 재현 근거를 조사해 저장한다. 상세 분류·원본 보존·복원 조건은 `docs/GIT_CHECKPOINT_2026-10-14.md`와 `docs/checkpoints/2026-10-14/` 참조. push 결과는 후속 영수증으로 별도 확인하며, raw/모델/설치본은 LOCAL_ONLY 또는 EXTERNAL_DEPENDENCY/원격백업 NOT_VERIFIED이다. 과거 문서·실험 원본·V1 그대로 보존, 새 기능·실험·추론·시스템 변경 없음.

최신 개발 상태: 재개22 WeatherGate **오프라인63 PASS / 실제 ClearNoon NOT_RUN**. 재개19 readback64/64 PASS·전체 FOLLOW NOT_PASSED, 재개20 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN, RGB timeout·Unreal 근본원인 OPEN. ROS2 DDS 제한 PASS/CARLA–ROS2 통합 미완료, M3 부분완료·속도제어PAUSED/C1~3 FAIL/C4 actual NOT_VERIFIED·환경B NOT_READY 유지. 기본Baseline과 최종A/B·35km/h·90% 목표 불변.

다음 하나: **M4 재개23 — ClearNoon 적용 후 단계별 readback과 초기 날씨 복원을 단일 실제시험으로 검증**. 새 승인 이후에만 진행하며 이번에는 실행하지 않는다.

---

## 2026-10-12 최신 — M4 실제 DDS 통신 검증 완료

WSL Humble 설치 및 합성 센서 입력을 사용한 실제 두 프로세스 DDS 통신5사례PASS. 정상32명령·frame/time/source/validity 보존, 오류·소실 정지 확인. M4 전체와 CARLA–ROS2 통합은 미완료다. 다음은 별도 지시에 따른 ScenarioRunner/OpenSCENARIO 실행 구조·CARLA 비의존 시나리오 인터페이스 준비. 기존 M3/속도제어 보류 및 A/B·35km/h·90% 목표 유지. [실제 결과](docs/M4_ROS2_DDS_ACTUAL_2026-10-12.md), [활성V2](CHATGPT_HANDOFF_V2.md). 아래 과거 이력 보존.

---

## 2026-10-12 최신 우선순위 — M4 통신 계층 개발

CARLA 장애 대응은 호출스택 수집 준비로 한정한다. M4 ROS2 thin wrapper 최소 코드와 오프라인30PASS 완료, ROS2 로컬 사용 불가로 실제 메시지 왕복/CARLA 통합은 NOT_RUN. 다음은 별도 승인한 ROS2 최소 환경 준비 및 CARLA 없는 통신 시험이다. ScenarioRunner/OpenSCENARIO 준비를 이어갈 계획이며 M4 전체 완료는 아니다. 기존 M3/속도제어 보류와 최종 A/B·35km/h·90% 목표 유지. 최신 상세는 [활성 V2](CHATGPT_HANDOFF_V2.md)와 [구현 보고서](docs/M4_ROS2_THIN_WRAPPER_2026-10-12.md) 참조. 아래 과거 이력 보존.

---

## 2026-10-12 최신 — 속도제어 보류 / 환경 B 개발로 우선순위 전환

사용자 결정: C4 actual 비교와 추가 속도제어 개발은 **PAUSED**, 완료가 아니다. C1/C2/C3 실제 성능FAIL, C4 오프라인92PASS·actual NOT_VERIFIED, overshoot OPEN, 기본Baseline 유지. 최종35km/h·대표환경A/B·정상IN_ODD 성공률90% 목표 유지. M0/M1/M2는 정의된 범위 완료, M3부분완료, M4 ROS2/ScenarioRunner·M5반복평가 미완료다.

기존 Urban ego-only 신호/회전 및10/10 Endpoint 실제PASS를 보존한다. 다음은 **환경B 인접 같은방향 차선변경 경로·측후방 관측 유효성 기반 허용/거부의 최소 오프라인 구현**이다. 측후방 관측 미구현이면 NOT_READY로 actual 차선변경을 차단한다. 이번CARLA 서버/Client/RPC/실제주행·센서실배치·튜닝은 승인되지 않았다.

코드 체크포인트 `e99788835ff2b39ba2391293acfcf555d6285eb7`: 관련56개 소스/설정/테스트 선별커밋. HEAD 아카이브와 선별파일로 만든 별도 복원 작업사본에서 핵심62PASS/exit0, 커밋 내용과 검사사본 일치 확인. C4를 정식 성능PASS로 승격하지 않았다. 경량근거 `docs/checkpoints/M3_CHECKPOINT_2026-10-12.json`. GitHub main 사전조회는 기존HEAD8f9914a와일치했으며 아래 문서커밋 후 정상push 결과를 별도 기록한다. raw/영상/모델/환경/임시물은 로컬보존이며GitHub백업범위가 아니다. 새다차선코드는 이체크포인트와분리한다.

아래는 이전시점의계획·상태이며C4 actual 실행승인으로재사용하지않는다.

---

# 활성 인계 전환 — 2026-10-11

최신 재개 문서는 [CHATGPT_HANDOFF_V2.md](CHATGPT_HANDOFF_V2.md)다. V1 `CHATGPT_HANDOFF.md`는 원문 과거 이력 보존용이며 새 결과를 누적하지 않는다. Candidate2 opt-in 구현·핵심 오프라인141PASS, 기존1,119명령/stamp동일; actual 성능 미검증/기본Baseline 유지. 현재20km/h는 최종35km/h 목표를 향한 중간검증이다. [이번 구현 결과와 실행 대기 계획](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md). 아래 문서는 작성 당시 내용을 보존한 이력이며 최신 상태는 V2/STATUS/NEXT_ACTIONS 상단을 우선한다.

---

# 2026-10-10 최신 — PI 후보 1 actual 1회 완료 / 기능 PASS·비교실험 D

**종합 D — BLOCKED / NOT_EXERCISED(효과검증 불완전)**. 실행 전 차단이 아니라 승인된 `m3urban-20261010-endpoint-pi-release-01`을 실제1회 완료했다. **주행 기능은 PASS**: A RED32.200000480s→GREEN2→좌회전90.020774841°→B RED28.600000426s→GREEN2/B통과→Endpoint정지. 차체최소여유0.443397767m,종점센서/GT각평면거리약0.247589114m·잔여약0.247589107m,속도0/0m/s·21표본1.000000014901s. 명령1956/1956/1956,collision/관측적색위반/controlINVALID/ABORT0,cleanup/복원/runner·server exit0/포트해제 확인.

속도 비교 사전조건인 ‘첫 정상throttle부터 연속 초기CRUISE’가 신호 안전정지로 끊겼다. 첫throttle35236/t78.058678258,최초GREEN1정지35245(+0.45s),추가UNKNOWN/GREEN1정지35257–62·35275–80로 초기13표본이다. 기준/시작점을 사후 변경하지 않아 제어성능 공식항목은 NOT_EVALUATED/NOT_COMPARABLE. 초기중단은 첫적분해제35355(+5.95s)보다 앞이므로 후보PI분기의결과라고단정할수없다.

전체 실제 GT/센서 최고21.668653260/21.666138482km/h로21상한도초과. 참고공간구간(고정연속구간대체아님)에서는 Baseline→Candidate GT>20 ZOH1.85→0.40s,도달4.50→5.95s,MAE1.396892→1.914301/RMSE1.514676→2.119610km/h. 전체주행초과ZOH는1.85→0.80s. 정상CRUISE명령전환0→2/불필요brake0,안전정지포함초기전환8·1초최대4. 후보개선성공/순수인과효과/후보채택으로해석하지않는다.

후보 옵션이 실제Controller로 전달되는27개오프라인검사와 설치지도1개PASS,기존465PASS당시파일일치 확인(465전체를이번에재실행한것아님). 실제후보1952명령과Baseline1687명령을각원본센서입력으로재구성해수치·stamp차이0. PI내부값은직접로그아닌재구성이다. actual전후source/config/test/script287파일변경0,평가기준SHA동일,코드·gain·HSV·경로·속도cap·로깅변경0.

전체SAFETY_STOP30=A UNKNOWN15/A GREEN대기6/B UNKNOWN8/B GREEN대기1. raw신호invalid134는사전관측등의무효자료이며controlINVALID0과구분한다. 중대센서고장주입NOT_EXERCISED. 실제증거50파일/124,432,444bytes,기존sparseRGB만보존;전체영상/FPS미측정을녹화나측정완료로표현하지않는다.

서버1개PID18584/UTC2026-10-10T06:03:54.3570154Z,runner1회PID3076/06:06:07.695517→06:08:20.309476UTC,WM_CLOSE1회/강제종료0. 자연신호/기존renderer/NO_CATCH_UP·dt0.05유지. 관련포트와서버프로세스해제. 재시도·Baseline재실행·튜닝·설치·commit/push·Notion0. 과거PID/승인은재사용하지않았다.

HEAD8f9914a86d1f831563b457260b7f434609dbcb03,시작modified11/untracked97/staged0/lock0,remote main NOT_VERIFIED. 시작937파일및이번raw해시보존검사를수행한다. 과거Baseline Endpoint actual PASS,10/2제한PASS,10/3DEMO,원본FAIL,curve lead RESEARCH/PAUSED유지. 기본Controller는Baseline,overshoot OPEN,M3전체/M4/M5미완료다.

**다음 행동 하나:** 이번저장로그로초기A신호UNKNOWN/GREEN2 안전정지13표본의원인을오프라인분석할지사용자검토. 그원인을분리하기전추가actual이나gain/신호threshold수정을자동진행하지않는다.

[고정기준·실제시간순서·정량비교·그래프·보존·다음행동](docs/M3_URBAN_PI_INTEGRAL_RELEASE_ACTUAL_2026-10-10.md)

---

# 2026-10-10 최신 — 후보 1 PI 적분 해제 오프라인 검증 완료 / actual 승인 대기

**A — OFFLINE CANDIDATE VERIFIED.** Controller 기본은 기존 Baseline이며 명시적 `release_positive_on_target`에서만 error≤0/양의 저장적분을 현재 PI 계산 전에0으로 해제한다. Kp/Ki·±2·포화저장·조향·센서·신호·속도프로파일·경로·Endpoint·cleanup은 유지했다. 새 Endpoint 설정은 정책 한 키만 다르고 기존 성공 설정/기존 테스트 원문은 변경하지 않았다. runner는 선택 정책을 config 보조 기록/result/control row에 남긴다.

기본 Controller가 과거 세 실행의3341명령과 stamp를 **차이0으로 정확히 재현**한 뒤 후보 명령을 비교했다. 각 실행의 센서 목표초과36표본에서 throttle36→0, 원본 peak4673/29855/59014의 throttle0.033736361/brake0 → 후보0/0.326263639. 최초 목표 도달 전 명령 동일. 각87명령 변화(초기80/첫 신호 감속7); 목표미달50표본의 throttle 최대0.36 감소, 목표미달 후보brake0. 10/10 곡률176/Endpoint128/SAFETY_STOP24표본의 명령 차이0, 정지요구 해제15회 명령 동일. 과거 속도 궤적은 고정입력이므로 새 최고속도·overshoot 개선·후보 Endpoint actual은 **NOT_VERIFIED**다.

최종 관련28모듈 **465PASS/0FAIL/0ERROR/0SKIP, exit0**(신규27/기존438). 최초검사는462메서드/461PASS/1SKIP와 로컬Map setUpClass ERROR1,exit1이었다. 분석용 carla import 전면차단이 원인으로, 기존 테스트를 제외하지 않고 로컬Map만 허용·Client생성차단한 새 검사에서 모두 통과했다. Client생성시도0/실제연결0. 프로젝트내 프로세스 전용TEMP 사용, 시스템/전역환경 변경0. 첫FAIL기록 보존.

초기 가속↔제동 직접전환0→5(1초최대2), 합성 target±0.01m/s 교대20입력에서19전환(작은출력≤0.00559). 보상제거 후 가속저하·경계진동·음의적분 잔류는 actual에서 확인할 위험이며 추가 gain/필터/히스테리시스 변경은 하지 않았다.

10/10 Endpoint **수정 전 Baseline actual PASS**,10/2제한PASS,10/3DEMO,과거FAIL을 보존한다. 실제22.040094km/h overshoot OPEN,curve lead RESEARCH/PAUSED,M3전체/M4/M5미완료 유지. 이번 CARLA서버/Client연결/tick/주행·추론·설치·튜닝·commit/push·Notion0. 기존 로컬지도 API 검사와 actual을 구분한다.

시작HEAD8f9914a86d1f831563b457260b7f434609dbcb03,modified10/untracked94/staged0/lock0,실제GitHub main NOT_VERIFIED. 시작890파일SHA256·Controller/기존수정runner/문서원문 사본을 새 `results/analysis/2026-10-10-pi-integral-release-offline/`에 보존했다. 기능2파일과문서6파일의의도한누적외기존자료보존은 preservation-after.json에 기록한다. 이전 실제/분석 산출물은 덮어쓰지 않는다.

**다음 행동 하나:** 동일Town02/20km/h/ego-only/자연신호/기존Endpoint에 후보1만 켠 actual1회 승인 여부 검토. 과거10/10을보존Baseline으로비교하며 별도Baseline재실행/자동재시도는 제안하지 않는다. GT/센서peak≤21.0,GT>20 ZOH≤1s,도달≤5s,기존tracking악화없음,불필요제동0/진동기준,신호·차체·Endpoint·cleanup기준을 실행 전에 고정하는 상세계획을 작성했다. 이것은 최종성능요구 변경이나 actual 승인 획득이 아니다.

[구현·검사·명령 비교·위험·단일 actual 제안](docs/M3_URBAN_PI_INTEGRAL_RELEASE_OFFLINE_2026-10-10.md)

---

## 2026-10-10 — 20km/h overshoot 저장 로그 분석 완료 / 개선 미승인

저장된10/2 공식·10/3 DEMO·10/10 Endpoint 원본에서 최고속도를 각각 다시 계산했다. 세 실행 모두 sensor22.019349353/GT22.040094010km/h이며 peak frame4673/29855/59014, simulation time17.898104563/16.847237658/53.603907123s다. 첫throttle 이후8.150000121s, 경로s38.003513427m가 같고 초기482행의 위치·속도·명령 패턴도 일치한다. 서로 다른 원본 해시와 이후 신호 대응 차이를 확인했으므로 보고서 숫자 재사용이 아니다. 동일 N0/초기조건에 따른 초기 동작 일치이며 전체 주행의 통계적 재현성 주장은 하지 않는다.

peak 최종target은20km/h였다. 당시 재구성 P−0.308511707보다 I기여+0.342248067이 커서 throttle+0.033736361/brake0이었다. 양의 적분 잔량으로 목표초과 중에도 가속명령이 남는 현상은 CONFIRMED. 적분범위±2/포화 시 저장 억제가 있으므로 무한windup이나 anti-windup 부재는 원인으로 확정하지 않는다. 차량 동역학과 GNSS50ms 구간 차분속도의 영향은 SUPPORTED_HYPOTHESIS이며 기여량·특정 수정 효과는 미검증이다. 센서 frame/time 정합과 원측정 재생을 확인했고 GT를 제어 입력으로 대체하지 않았다.

초기CRUISE의 GT>20은3구간/37표본, 최대초과2.040094010km/h(10.200470%), 평균초과1.157058847km/h. 관측span 합1.700000025s / 다음tick까지 표본을 유지하는 ZOH 근사1.850000028s를 구별한다. 재구성 명령3341개 불일치0, 원측정 재생 READY속도3440개 차이0, frame/time 검사 통과. PI 내부값은 직접로그가 아닌 재구성이다. 그래프5개/CSV/입력67파일SHA256/검사 로그를 새 `results/analysis/2026-10-10-urban-speed-overshoot/`에 보존했다.

이번은 **분석 완료 / 개선 미구현 / overshoot OPEN**. Endpoint ego-only 단일actual PASS,10/2 제한PASS,10/3DEMO,원본FAIL을 그대로 유지한다. B UNKNOWN19/SAFETY_STOP24는 별도 관측 문제이며 신호 정책을 수정하지 않았다. M0/M1/M2 정의범위 완료, M3전체/M4/M5 미완료, curve lead RESEARCH/PAUSED,35km/h 미달성 목표를 유지한다. CARLA server/client/tick·actual·추론·설치·production/gain/설정 변경·commit/push·Notion 모두0.

1순위 제안은 Controller.step에서 유효한 비정지 입력의 e≤0일 때 양의 적분 잔량을 해제하는 정책 하나의 **오프라인 구현·검증**이다. gain/센서/신호/속도제약을 유지하며 정속 undershoot·불필요한 제동·신호/회전/Endpoint 회귀를 확인해야 한다. 실제 효과는 아직 증명하지 않았다. [근거·그래프·후보·승인 전 비교 기준](docs/M3_URBAN_SPEED_OVERSHOOT_ANALYSIS_2026-10-10.md). 아래는 당시 상태와 권한을 보존한 과거 기록이다.

---

## 2026-10-10 — Endpoint 단일 actual PASS / 속도 초과·UNKNOWN 미해결

승인된 `m3urban-20261010-endpoint-01` 실제 주행 **1회 PASS(Town02 ego-only 단일 범위)**. A RED20.900000311s → GREEN2/재출발 → 약90.040352° 좌회전 → B RED26.500000395s → GREEN2/통과 → 종점 정지 완료. B 정지로 조기 종료하지 않았다. 종점 sensor/GT 평면거리 각각0.249176072m, 잔여거리0.249176010m, 최종속도0/0m/s, 연속정지1.000000014901s(21표본). collision/control INVALID/ABORT/관측된 적색위반0, 명령1691/1691/1691, 차체 최소여유+0.443895296m. 정리/복원 정상, runner/server exit0, 관련 포트 해제 확인. 원본 PASS_PENDING_SERVER_EXIT는 수정하지 않고 별도 assessment로 PASS를 판정했다.

요청20km/h 대비 sensor max22.019349353/GT max22.040094010km/h **overshoot OPEN** 유지. SAFETY_STOP24=A UNKNOWN2+B UNKNOWN19+GREEN1대기3이며 원관측 invalid도 별도 존재한다. 안전정지 시 throttle0/brake>0, 중대 센서고장 주입시험은 NOT_EXERCISED. 이 결과는 속도목표·반복성·M3전체 완료가 아니다. curve lead RESEARCH/PAUSED 및 M4/M5 미완료 유지.

기존 설치 지도 검사를 이번에1PASS/0SKIP(exit0)로 실행했다. 경로213점/109.140007249m, 정상 종점정지와 차체 조건 양립 확인. 마지막72개71PASS/1SKIP 이후 source/config/test/scripts285파일 변경0이며 전체72개를 이번에 재실행한 것은 아니다. 시작400파일 원본 보존,6문서에만 누적기록. 기존 FAIL/10월2일PASS/10월3일DEMO는 그대로다. 기능코드/config/test/정책/renderer 변경0, 추가actual0/모델추론0/설치0/튜닝0/commit0/push0/Notion0.

HEAD `8f9914a86d1f831563b457260b7f434609dbcb03`, 시작 modified10/untracked92/staged0/lock0. 실제 GitHub main NOT_VERIFIED. [실행 흐름·정량결과·판정·보존 근거](docs/M3_URBAN_ENDPOINT_ACTUAL_2026-10-10.md). 아래는 과거 시점의 기록이며 NOT_RUN/미승인 등의 표현을 현재 상태로 읽지 않는다.

---

# 2026-10-10 최신 상태 — Endpoint 종료 조건 오프라인 구현 완료

사용자가 승인한 임시폴더 오류 재확인과 Endpoint 종료 조건 분리를 완료했다. 동일29개 재검사는28PASS/0FAIL/0ERROR/1SKIP(exit0), 구현 후 관련72개는71PASS/0FAIL/0ERROR/1SKIP(exit0)다. 선택적 설치 지도 검사는 미실행이다.

기존 B-stop 설정/판정과 제어·센서 정책은 유지한다. 별도 Endpoint 설정은 B 정지만으로 성공하지 않으며 A/B 통과, 센서/평가GT 종점거리 각각≤0.5m, 양쪽 속도≤0.2m/s ≥1s, 명령 적용·차체·정리/복원을 요구한다. 위치값은 평가 조건이며 Controller를 수정하지 않았다. 현재는 **OFFLINE VERIFIED / ACTUAL NOT_RUN**이다.

기존 10/2 Urban ego-only LIMITED ACTUAL PASS는 B 적색 정지까지다. Endpoint actual은 NOT_RUN, overshoot GT22.040094km/h는 OPEN, curve lead는 RESEARCH/PAUSED다. 원본 FAIL/result/설정/기존 테스트는 보존했다. actual0/모델 추론0/설치0/제어기 튜닝0/commit0/push0/Notion0.

최종 개발 목표2환경·정상IN_ODD90% 이상·파일럿 후 반복수 확정은 유지한다. 다음은 별도 Endpoint actual 단일 실행계획 검토다. [구현·검증 및 actual 계획](docs/M3_URBAN_ENDPOINT_OFFLINE_2026-10-10.md). 아래는 이전 시점의 상태이며 미승인/다음 행동 문구는 당시 기록이다.

---

# 2026-10-10 현재 목표 — 재개 점검 및 로드맵 검토 단계

사용자가 이번 대화에서 재확인한 목표는 **동일 코어를 사용하는 2개 대표 환경(A 도시형 복합 상호작용/B 다차선), 정상 IN_ODD 성공률90% 이상, 파일럿 후 본 평가 전 반복 횟수 확정**이다. 10/8 발표 후 새 기능·Core·정량 목표 변경을 확정한 것은 아니다. 아래 역사적 3환경/99%/100회 계획과 달리 현재 작업은 이 최신 사용자 지침을 따른다. clear 최대35km/h는 미달성 목표이며 collision0/적색신호 위반0/중대 센서고장 후 불안전 지속0은 별도 목표다.

Core는 목적지 기반 경로, lead/signal, 경로 기반 차선변경·측후방 확인, 교차차량 양보, 비신호 횡단보도 단일 보행자 감속·정지·이탈 확인 후 재출발, 목적지 정지, ODD/fault, ROS2 thin wrapper, ScenarioRunner/OpenSCENARIO 실제 연계, 반복평가다. 동적 재탐색·악천후 확대·공격적 gap acceptance는 확장, LiDAR는 Core 제외. 센서 수/배치와 Town15는 미확정이다.

M0/M1/M2 완료 범위와10/2 Urban ego-only LIMITED ACTUAL PASS를 유지하며 M3전체/M4/M5는 미완료다. endpoint NOT_EXERCISED,20km/h 요청 대비GT max22.040094km/h overshoot OPEN,curve lead RESEARCH/PAUSED를 유지한다. 10/3은 시연 재현이다.

현재 파일 기준은 성공 당시와 일치하지만 재개 오프라인 검사29개 중16PASS/12환경ERROR/1SKIP(exit1)로 일부 미완료다. 다음 권장안은 ERROR12 재확인 후 **endpoint 종료 경로 분리의 오프라인 구현**이며 아직 미승인이다. actual·설치·튜닝·commit/push 승인 없음. [점검·파일별 로드맵·12/10 내부 목표 일정](docs/DEVELOPMENT_RESUME_2026-10-10.md)을 참조한다.

아래 본문은 작성 당시 기록이며 과거 중지/next action/실행 승인을 현재 지시로 재사용하지 않는다.

---

# 2026-10-02 최신 상태 — 기능 개발 일시 중지 / 결과 정리 단계

**URBAN EGO-ONLY LIMITED ACTUAL PASS** — `m3urban-20261002-ego-only-02`.
검증 checkpoint: `6468719b17422f3c27cc511a8636a1cff6305159`. 실행 source checkpoint는 `4613276a88ec9794520aaa08860a603aaa9d2f43`이며 actual 전후 source/config/test 282파일 SHA256 변경0이다. 이번 동기화는 문서 정리이며 코드·설정·검증 결과를 바꾸지 않는다.

- M2 COMPLETE 유지. 센서 기반 localization·route following·직선/완만곡선 Controller 검증을 보존한다.
- 직선 앞차 기능 LIMITED FIRST INTEGRATION COMPLETE, RGB 신호 RED 정지/GREEN 재출발 LIMITED ACTUAL PASS. GREEN+정지 앞차 보호·재출발(384)과 RED+움직이는 앞차(명시적512)의 제한된 통합 PASS를 구분한다. 공용 detector 기본384이며 도시 ego-only는 detector/lead 입력을 사용하지 않는다.
- 이번 urban: 직선 → A RED 정상정지 → GREEN2 재출발 → A 통과 → junction188/road224 좌회전 완주·road8 진출 → B RED STOP_SIGNAL 정상정지. B 사전관측은 A retire 후 회전 중 시작하고 activation 후 fresh B를 소비했다. `lead_enabled=False`다.
- A RED hold12.10s, yaw 변화90.371193°, B activation source5191/age0.050000000745s, B RED hold1.000000015s, 정지선 관측 여유1.997490m, final sensor/GT speed0, body corridor minimum+0.444629m. collision/control INVALID/ABORT0, command825/825/825, server exit0/포트해제.
- B boundary는 OFFLINE FIX VERIFIED에 더해 이번 corrected actual에서 동작 확인. Original ego-only-01 FAIL은 그대로 보존한다. 원본 result의 PASS_PENDING_SERVER_EXIT는 수정하지 않고 assessment와 server exit0 receipt를 결합해 판정한다.
- **한계:** 요청20km/h 대비 GT max22.040094km/h overshoot OPEN ISSUE/not tuned; B UNKNOWN8cycle/SAFETY_STOP; endpoint NOT_EXERCISED; 화면 FPS NOT_MEASURED. Curve lead perception RESEARCH/PAUSED. M3 전체·production/general urban driving·30km/h·multi-seed/weather/traffic robustness 완료가 아니다. 과거 RenderThread exact root cause도 NOT_CONFIRMED다.
- **다음 단계:** 프로젝트 전체 평가표·발표·보고서 준비. Urban ego-only 기능개발은 현재 단계에서 종료했으며 추가 actual·overshoot/UNKNOWN 튜닝·endpoint 시험·curve lead 연구를 자동 진행하지 않는다. ROS2/OpenSCENARIO 및 미검증 확장 목표를 완료로 바꾸지 않는다.

[최종 actual 보고서](docs/M3_URBAN_EGO_ONLY_CORRECTED_ACTUAL_2026-10-02.md). GitHub는 코드·config·tests·경량 보고서, 로컬 `results/`는 원본 evidence, 미commit `CHATGPT_HANDOFF.md`는 상세 재개 문서, Notion은 사람이 읽는 진행 요약이다. OneDrive 경로에 있다는 사실만으로 cloud backup 완료를 뜻하지 않는다.

## 아래 본문은 2026-09-21까지의 역사 기록

아래의 “현재”, “다음”, “미구현/미착수”와 계획 표는 작성 당시 상태다. 최신 상태는 위 요약과 최종 actual 보고서를 따른다. 과거 계획·FAIL·완료 범위는 삭제하거나 소급 재판정하지 않는다.

---

# 최신 milestone — M2 공식 완료 (2026-09-21)

**M2 — Sensor-based Ego-State / Localization closed-loop validation COMPLETE**

M0/M1 이력 보존. 제한된 Town02 거의직선 약90m/20km/h에서 실제 GNSS+IMU EgoState 센서폐루프 N0정상3/3·N0편차2/2·N1세seed3/3 및 대표 GNSS packet loss INVALID/ABORT 안전중단을 검증했다. 주변 인지/일반도로/실차/모든fault 완료는 아니다. [공식 완료 범위](docs/M2_COMPLETE_2026-09-21.md).

2026-09-21 사용자 후속 결정: 최종 Core는 지정 Route의 직선·곡선, 앞차 추종/감속/정지, 신호 대응, 회전 준비용 인접 1개 차선변경, 좌/우회전, moderate traffic, 종점 정지다. 단일 차선 roundabout은 Strong Goal(필수 아님), 높은 교통밀도/복잡한 gap 상호작용은 Stretch다. 추월·한 번에 여러 차선 이동은 제외한다.

**M3 기본 설계 채택 / Planned:** 기존 GNSS+IMU + Front RGB + Front/Left/Right/Rear Radar. 전방 신호·앞차부터 검증하고 측후방 Shadow → Route-driven lane change로 확장한다. 센서 사양/모델/association/latency/gap 수치는 미정이며 구현·설치는 시작하지 않았다. [최신 M3-A~G 및 통합 목표](docs/M3_SCOPE_MULTI_RADAR_2026-09-21.md). M4 ROS2/OpenSCENARIO는 유지하고 M5는 기능별 반복 정량평가와 최종 통합 Route로 나눈다. M2 완료와 별도 Town04 mild curve 실제1회 PASS, 아래 과거 계획은 그대로 보존한다.

---
아래는 작성 당시 단계별 기록이며 소급 변경하지 않는다.

# M2-C0 준비 구현 — 2026-09-17

**M2-C0 closed-loop readiness implemented; actual sensor closed-loop NOT_RUN.**

M2-A는 오프라인 센서 계약, M2-B는 실제 센서 Shadow, M2-B2는 잡음 Shadow와 Entry/Completion 기준 고정, M2-C0는 2D 속도 및 READY/INVALID/ABORT 준비 구현이다. M0/M1의 GT 기반 완료 결과는 유지한다. 현재 주변 인지나 실제 센서 폐루프를 완료한 상태가 아니다.

첫 센서 폐루프의 향후 범위는 Town02 기존 약90m 빈 도로, 20km/h, GNSS+IMU, 동기20Hz/every-frame, N0다. N1은 N0 반복 검증 후 별도 승인, N2는 현재 단순 차분의 stress 한계로 제외한다. C0에서는 실제 주행 없이 후보 명령만 검증했다. Windows268/268 PASS, WSL은 직전267/267 PASS 및 최종268 승인서비스 차단 NOT_RUN을 구분한다. [구현 보고](docs/M2_C0_READINESS_2026-09-17.md).

---
아래는 이전 단계의 목표·상태 기록으로 보존한다.

# M2 범위 확정 및 M2-A 구현 — 2026-09-16 후속

**M2: Sensor-based Ego-State / Localization Closed-loop Validation.** GNSS+IMU로 EgoState를 구성하고 동적 GT를 차량 판단 입력으로 사용하지 않은 상태에서 기존 Route/Controller로 제한된 빈 도로 폐루프를 검증한다. 실제 신호·앞차·차선 인지 및 RGB/LiDAR는 M3다. M2를 Perception 완료로 표현하지 않는다.

현재는 **M2-A sensor contract/offline foundation implemented; actual CARLA sensor validation NOT_RUN**. 아래 최초 초안의 GNSS+IMU 미채택·M2 최소 Perception 표현은 이 후속 결정으로 구체화됐다. Contract Gate는 채택했고 성능 수치는 Shadow 분석 후 최종 시험 전에 freeze한다. M0/M1 사실·결과는 그대로다. [구현·검증 상세](docs/M2_A_OFFLINE_2026-09-16.md).

---
## 아래는 범위 확정 전 9/16 설계 기록


# 프로젝트 최신 목표 — 2026-09-16 Sensor-first 전환

> **적용 범위:** 아래는 M1 완료 이후의 새 계획이다. 2026-09-15까지의 계획과 검증 결과는 아래 과거 본문과 원래 결과 문서에 그대로 보존한다.

## 근거와 확정 수준

| 구분 | 내용 |
|---|---|
| 실제 확인된 사실 | M0 완료. M1은 Ground Truth(시뮬레이터 정답 상태) 기반 Route/Controller 폐루프 주행 검증이었다. |
| 조교 면담 의견 | 센서 기반 인지·판단·제어를 우선 완성하고, 목표를 과도하게 넓히지 않으며, 선택 근거와 반복 실험·실패 분석을 남기자는 의견. 수업 공식 합격 규정으로 해석하지 않는다. |
| 우리 설계 결정 | 9/16 사용자 승인에 따라 M2 이후를 Sensor-first(센서 입력 우선)로 전환한다. 기존 구조와 M1 기준점은 유지한다. |
| 검토 중인 후보 | 구체 센서 조합·도입 순서·인지 알고리즘·반복 횟수·ODD 가중치와 임계값. GNSS+IMU → RGB → LiDAR 및 반복 10회는 확정 요구사항이 아니다. |

## 최신 핵심 목표와 완료 범위

CARLA 센서에서 얻은 관측을 처리해 자기 위치와 주변 상황을 추정하고, 그 결과로 판단·제어하는 모듈형 자율주행 시스템을 직접 구현한다. 서로 다른 시나리오에서 성능과 실패를 정량적으로 평가한다. 시뮬레이션 검증을 실차 안전 보장으로 표현하지 않는다.

- **M0 완료:** 순수 Python 구조와 단위 테스트, 기존 개발환경 준비 결과를 유지한다.
- **M1 정의 범위 검증 완료:** Town02 약 90m 거의 직선 경로, 20km/h, Ground Truth 기반 경로·속도 제어와 종점 정지. 정상 3/3, 초기 ±0.5m 편차 2/2, 보완 후 실제 Ctrl+C 1/1 PASS.
- 정상·편차 시험은 촬영 중단 보완 전 코드, Ctrl+C 최종 시험은 보완 후 코드에서 검증됐다. 이 차이와 실패 이력을 보존한다. 상세 수치·합격 기준은 [M1 최종 검증](docs/M1_FINAL_VALIDATION_2026-09-15.md)을 따른다.
- M1을 센서 기반 인지 검증으로 바꾸어 부르지 않는다. 곡선·신호·전방 차량·ROS2·OpenSCENARIO는 아직 실제 검증되지 않았다.

## 기본 목표와 확장 목표

| 단계 | 9/16부터 적용할 계획 | 현재 상태 |
|---|---|---|
| M2 | 실제 센서 입력, 최소 Perception(인지) / Localization(측위), 센서 기반 자기 상태, GT와 독립 비교 | 입력 계약과 최소 검증 기준을 정할 설계 단계 |
| M3 | 센서 기반 신호·전방 차량 대응, Route와 Scenario 분리, 기존 Behavior 연결 | 계획 |
| M4 | ROS2 통신 모듈화 후 OpenSCENARIO / ScenarioRunner 통합 | 계획, 버전·설치는 별도 검토 |
| M5 | 반복·조건 변화 평가, 실패 분석, 재현 절차와 최종 문서·영상·코드 정리 | 계획. 기록 체계는 M2부터 적용 |
| Stretch Goal | ODD Monitor, DEGRADED, TAKEOVER_REQUESTED, Fallback / Minimal Risk Stop | 기본 목표 안정화 이후 선택 확장 |

Autoware는 핵심 로드맵에서 제외한다. 과거 검토 이력은 유지하며, 필요하면 최종 선택 비교 대상으로만 재검토한다. ODD(시스템이 동작하도록 정한 환경 범위)의 Hard Constraint + Weighted Risk Score는 후보 설계로 보존하며 수치를 확정하지 않는다.

기존 Adapter → WorldState → Behavior → MotionTarget → Controller를 폐기하지 않는다. 센서 주행 경로에는 Perception/Localization을 추가하고, GT는 별도의 평가 경로로 분리한다. 센서 조합과 정적 지도·경로 정보의 허용 범위는 [M2 계약 초안](docs/M2_SENSOR_CONTRACT_PLAN.md)에서 다음 단계에 확정한다.

근거·완료 조건·리스크는 [9/16 로드맵](docs/ROADMAP_SENSOR_FIRST_2026-09-16.md), 설계 변경 이력은 [결정 기록](docs/DECISIONS.md)을 참조한다.

---

# 2026-09-15까지의 프로젝트 설명과 계획 — 과거 원문 보존

아래의 단계 번호·도입 순서·미구현 설명은 작성 당시 상태다. 현재 목표와 다음 작업은 위 9/16 계획이 우선하며, 과거 사실을 새 계획으로 소급 변경하지 않는다.


# CARLA 기반 모듈형 자율주행 시스템 구현 및 시나리오 기반 성능 평가

최신 상태(2026-09-15): M0/1A/1B/1C 완료 유지. M1 정의 범위 검증 완료: 정상3/3·초기 ±0.5m 편차2/2·실제 Ctrl+C1/1 PASS. Town02 약90m 거의 직선 경로·20km/h·Ground Truth·capture=true 범위이며 전체 자율주행 프로젝트 완료가 아니다. 곡선·신호·앞차·ROS2·OpenSCENARIO는 미검증이다. 상세 [최종 검증](docs/M1_FINAL_VALIDATION_2026-09-15.md). 월요일~수요일 원격제어 데스크톱 사용 가능 정보는 문제 해결 사례로 분류하지 않는다. D1 후속 통합 호환성은 별도 검증한다.

현재 방향 갱신: 2026-09-10. 목표: CARLA 환경에서 경로 추종·신호 대응·전방 차량 대응을 위한 판단·제어 로직을 직접 구현하고, ROS2와 OpenSCENARIO를 연동하여 반복 가능한 시나리오에서 직접 구현한 로직의 성능과 개선 효과를 정량적으로 평가한다.

기본 추진 방향 A: CARLA + Python 직접 구현 + ROS2 + OpenSCENARIO. 목표와 스택 방향을 선택한 것이며 호환 버전·OS·설치 방식이나 실제 통합 성공을 확정한 것은 아니다.
M0 결과, F1~F5, 운영/제외 범위, M0~M5 구조는 보존한다.

## 목표와 요구사항 상태

가상 도로의 지정 경로를 주행하며 신호등과 전방 차량에 대응하고 반복 가능한 시나리오에서 성능을 평가한다. 아래 F1~F5와 M0~M5는 사용자와 정한 프로젝트 계획이다. 수업 최종 합격 조건 자체로 확정된 것은 아니다. 수업 근거는 docs/COURSE_REQUIREMENTS.md에 별도로 기록한다.

- F1: 미리 지정한 경로 추종.
- F2: 빨간 신호 정지와 초록 신호 재출발.
- F3: 같은 차로 전방 차량 추종 및 감속·정지.
- F4: 시나리오 설정 기반 실행.
- F5: 로그 저장, 성공/실패 판정과 성능 분석.

## 운영 범위

실제로 검증한 지도 1개, 짧은 고정 경로, 같은 차로 유지, 맑은 낮과 건조 노면, 전방 차량 우선 1대, 필요한 경우 신호 있는 단순 직진 교차로. 초기 20 km/h, 실제 검증 후 최대 30 km/h 수준을 검토한다. 복잡한 자동 교통보다 통제 가능한 조건을 우선한다. M1 검증 지도·경로·생성 위치는 config/m1_route.json에 고정되어 있으며, 현재 실제 검증은 주변 교통이 없는 약90m 거의 직선 경로에 한정한다.

제외: 차선 변경·추월·주차, 복잡한 비보호 교차로, SLAM(주변 지도 작성과 자기 위치 추정)·새 지도, 센서 융합, 대규모 딥러닝, MPC(미래 움직임을 최적화하는 제어)·강화학습, 전체 스택 재구현, 실차 연결, KITTI/Waymo 등 대용량 데이터셋 별도 프로젝트.

## 기술 계획

발표 자료 확보도 기존 개발 기록에 포함한다. 실제 주행 영상, 구조·환경·진행 도식, 실패 해결 및 정량 비교 자료를 기능 단계에 맞춰 남긴다. 설계/구현/실제 검증을 구분하며 자료 제작을 위한 별도 GUI는 현재 범위에 추가하지 않는다. 시점·우선순위·근거 연결은 [발표 자료 기록 방침](docs/PRESENTATION_EVIDENCE_PLAN.md)을 따른다.

A 방향에서 판단·제어 로직을 직접 구현하고 ROS2(프로그램 간 상태·명령 통신)와 OpenSCENARIO(시나리오 표준 형식)를 통합한다. 호환 ScenarioRunner 등 실행 도구의 구체 조합은 후속 조사 대상이다. Git/GitHub 활용 계획을 유지하며 수업의 세부 활용 방식은 안내 대기다.

직접 기여: 경로 추종, 신호/앞 차량을 함께 고려한 판단, 조향/가감속 제어와 개선. 통합 기여: CARLA 상태/제어, ROS2 실제 송수신, 표준 시나리오 실행. 평가 기여: 로그·지표와 기본 구현 대비 개선 효과 분석. 최종 결과물을 CARLA+Python 단일 프로그램으로 한정하지 않는다. 현재 구현 완료를 뜻하지 않는다.

B(CARLA+ROS2+Autoware+OpenSCENARIO)는 미채택 대안으로 보존한다. 직접 판단·제어를 구현하고 이해하려는 사용자 목표에 따라 A를 기본 추진 방향으로 선택했다. B가 불가능하거나 열등하다는 기술 평가를 수행한 것은 아니다. Autoware는 현재 기본 구성에 포함하지 않으며 기능/통합 이점이 환경 구축 난이도, CARLA/ROS2 통합 난이도, 프로젝트 기간, 직접 구현·수정 범위, 결과 분석·비교 가능성, 수업 적합성에 비추어 충분할 때 재검토한다. Docker/OpenCV/Open3D/C++ 등도 구체적 필요가 있을 때 검토한다.

프로젝트 목표와 직접 구현 범위 확인 → 사용할 소프트웨어 스택 결정 → 각 프로그램의 호환 버전 조사 → OS/실행 환경 결정 → 필요한 설치 승인 → M1 실제 실행. 현재 목표와 기본 스택 방향을 정하고 호환 후보 조사를 마쳤다(docs/COMPATIBILITY_RESEARCH.md). 다음은 장비 확인과 조합/실행 환경 선정이다. 조교가 ROS2 Humble을 권장했지만 채택 버전은 미확정이다. UE4/UE5 문서와 native interface/별도 bridge를 구별하고 OS/설치 방식을 미리 고정하지 않는다.

초기에는 Ground Truth(시뮬레이터의 정답 정보)로 판단·제어를 검증한다. 최종 센서 기반 인식과 정답 정보의 사용 범위는 별도 판단하며 두 종류의 입력을 혼동하지 않는다.

## 단계와 완료 조건

M0~M5 구조와 아래 조건은 유지한다. 후속 통합 조사 결과에 따라 M2~M4 세부 조건을 조정할 수 있으나 변경 근거를 기록하며 지금 임의로 단계를 완료하거나 다시 시작하지 않는다.

| 단계 | 완료 증거 | 현재 상태 |
|---|---|---|
| M0 초기화 | 로컬 파일, 환경 검사, 순수 Python 테스트, 다음 행동 | 완료, 기존 증거 STATUS.md에 보존 |
| M1 첫 경로 | 서버 연결·생성·상태·제어·정리, 우리 경로 추종과 실제 로그 | 정의 범위 검증 완료: 정상3/3·편차2/2·Ctrl+C1/1, 약90m 거의 직선 한정 |
| M2 ROS2 | 실제 상태/명령 송수신 및 차량 반영, 시간/좌표/지연 검증, 직접 연결 기준 버전 보존 | 미착수 |
| M3 기본 3종 | 일반/신호 정지·재출발/앞 차량 추종·정지 실제 실행과 평가 | 미착수 |
| M4 표준·반복 | OpenSCENARIO 최소 1개 실제 실행, 설정 반복, baseline/ablation, 실패 분석 | 미착수 |
| M5 제출 | 팀원 재실행, README·출처·결과·영상·보고서 및 코드 이해 | 미착수 |

baseline은 비교 기준 구현, ablation은 일부 기능을 제한한 비교다. M1은 첫 작동 기준일 뿐 전체 과목 완료가 아니다. M3 안정화 전에는 선택 기능 확장보다 통합·평가·제출을 우선한다.

최종 완료 제안: F1~F5, M2 및 M4 통합의 실제 증거, 팀원 재현, 수치 목표를 최종 비교 전에 고정한 시험 보고서, 라이선스/AI 사용 공개와 수업 제출물 충족. 교수님 확인 결과로 이 기준을 변경하며 DECISIONS.md에 변경 이력을 남긴다.

## 수업 답변과 남은 결정

사용자 전달 조교 답변: 고정된 직접 구현량보다 목표의 명확성과 달성이 중요하며 목표에 맞는 직접 구현·수정·개선이 바람직하다. A 같은 구성은 괜찮다는 의견이며 전체 호환성/최종 결과물의 완성 승인이 아니다. 초기 Ground Truth 판단·제어 검증은 가능하다는 답변을 받았다.

ROS2 Humble 권장, 미래자동차사업단/학과 장비 대여 가능 여부 문의, 필요시 직접 환경 구축 안내를 받았다. 장비·설치 이미지 제공 확약은 아니다. GitHub 활용·최종 제출·평가 상세는 발표 당일 안내 예정이다. AI 규정·실제 날짜는 답변에서 확인되지 않았다. 팀원·역할·가용 기간도 미확인이다. 상세 출처 구분은 docs/COURSE_REQUIREMENTS.md를 따른다.
