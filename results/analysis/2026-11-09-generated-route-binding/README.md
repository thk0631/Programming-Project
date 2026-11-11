# 자동 생성 경로의 저장 근거 결속 — 2026-11-09

**GENERATED_ROUTE_BINDING_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.**

검증 가능한 LEFT 경로에서 신호·정지 경계·카메라 ROI(영상에서 판독할 영역)·감시차량을 연결하고 **공식 센서부터 목적지 종료·정리까지 414주기/ACK 1,242회**를 통과했다. 다만 원래 LEFT 종점의 감시차량 배치와 RIGHT 신호 465의 관측 근거가 부족하므로 모든 생성 경로의 결속 완료로 판정하지 않는다.

## 구현과 재사용

- 시작점은 [직전 완료판](../2026-11-09-final-offline/README.md)의 최신 미커밋 작업트리다. 실제 저장 지도 GRP 생성과 P1A420/P1E214 종단 완료, 과거 P1C/P1D 결과·실패·보류 기록을 보존했다. HEAD/ZIP으로 복원하지 않았다.
- 새 `src/autonomy/adapters/generated_route_binding.py:SavedRouteBinder`는 기존 `SavedMapRouter.generate/verify` 결과만 받는다. 출발·목적지, 지도·생성기·생성 결과 해시, 경로 road/lane/section/진행방향, 신호 controller/교차로 관계, 관측 정지 waypoint와 램프 꼭짓점을 대조한다.
- `config/scenarios/generated_route_evidence_v1.json`에서 원본 경로·SHA를 고정한다. 신호·정지선·ROI를 임의 값이나 과거 Actor ID로 대체하지 않는다. Actor ID는 **역사적 출처 정보**이며 현재 Actor/World/session과 무관하다.
- `select(document, session_id)` 결과를 `load_selected_map_route`로 각각 읽어 peer/core가 독립된 계획을 만든다. 동일 근거를 다시 계산·대조하고 기존 `PreparedSignalPlan`, `PreparedMapRoute`, 공통 센서 결속·codec·단일 Controller·목적지 종료를 재사용한다. 새 Controller/schema/프레임워크는 없다.
- 기존 두 파일의 변경은 `generated_route.py`의 저장 근거 검증 분기와 `scenario_turns.py`의 해당 근거 계약이다. 합성 근거로 표시를 낮춰 검사를 우회하는 경로, 지도·생성 결과·monitor와 맞지 않는 증명도 차단했다. [기존 대비 diff](implementation.diff), [신규 파일 포함 현재 해시](source-manifest.json).
- `SAVED_EVIDENCE_OFFLINE_BOUND`는 오프라인 정적 결속 등급이다. 기본/actual 활성화는 false이며 실제시험 권한이 아니다. 불명 신호를 신호 없는 경로로 승인하지 않는다.

## 경로별 적용 범위

입력 s는 OpenDRIVE 차로 좌표다. lane +1은 s가 감소하는 방향이다. 원래 입력은 보존하고 아래 검증용 목적지는 별도 명시했다.

| 생성 입력 | 정적 결속·검증 | 실행 범위 |
|---|---|---|
| LEFT: road5/lane1/s63 → 224/junction188 → road8/lane1/s18, 91.928788m | 467 결속. 461 정지 경계는 종점 뒤 10.337854m이며 차체 앞끝·종점 오차·정지 여유 밖임을 확인 | **공식 전체 흐름 414/ACK1242 PASS** |
| STRAIGHT: road5/lane1/s40 → s11, 약29m | 467·ROI·차체·monitor 및 독립 peer/core 계획 생성 PASS | 정적 선택/복원 검증; 이 경로의 전체 주행 흐름은 미실행 |
| 기존 LEFT: road5/lane1/s63 → road8/lane1/s5 | 467·461 정적 신호 결속 가능. 종점 뒤 8m 위치에 같은 차로 monitor 여유 부족 | `MONITOR_NO_SAME_LANE_ROOM`, 선택/실행 차단. 두 신호 상태 검증만 수행 |
| 기존 RIGHT: road4/lane−1 → 232/junction188 → road8/lane1 | 지도에 465/controller491/junction188이 있으나 정지 waypoint·램프 관측 결손. monitor 여유도 부족 | `UNBOUND_SIGNAL:465` 등으로 차단; 무신호 경로로 취급하지 않음 |

근거: [LEFT 선택](binding-final-01/binding-evidence/selection-LEFT.json), [직진 선택](binding-final-01/binding-evidence/selection-STRAIGHT.json), [원래 LEFT 차단](binding-final-01/binding-evidence/unbound-LEFT.json), [RIGHT 차단](binding-final-01/binding-evidence/unbound-RIGHT.json).

## 근거의 종류와 한계

| 항목 | 재사용한 근거 | 이번에 확인한 것 / 미확인 |
|---|---|---|
| 지도·탐색 | 저장 Town02.xodr SHA `953c05f17def231239ffcadba3307628a82d0d335b67b4e29c3098f7aed1dd7d`, 실제 설치 GRP/NetworkX | 로컬 Map·실제 탐색. 서버/Client RPC 없음 |
| 정적 신호 | `results/m3/m3urban-20261010-endpoint-pi-release-01/registered-targets.json`, result/pre | 467→road5/lane1/controller490/junction188, 461→road8/lane1/controller484/junction76. 과거 관측일 2026-10-10, Town02. 당시 전체 XODR 해시는 미기록이어서 현재 저장지도와 동일하다고 단정하지 않고 정지 좌표/road/lane/방향을 교차 확인 |
| 정지 경계 | 과거 `get_stop_waypoints` 결과: 467 s12.681889, 461 s7.662141 | API 정지 경계 결속. 도색 정지선의 독립 실측은 **NOT_VERIFIED**; XODR signal.s 자체를 정지선으로 쓰지 않음 |
| 카메라·차체 | 같은 Run의 `front/config.json`, Lincoln MKZ 2020 | 실제 기록의 RGB1280×720/FOV90/mount(1.5,0,2), 차체8점·앞끝2.439902m 재사용. 현재 차량·센서 실측/동일성은 **RUNTIME_REBIND_REQUIRED** |
| RGB | 같은 Run의 `samples/inventory.jsonl`, raw BGRA4개, 같은 frame의 pose·기존 신호 기록 | 원본 SHA 확인 후 **현재 RouteSignalProducer/HSV**로 재처리. 35231/35711=467, 36671=461의 색상·ROI가 기존 산출물과 일치, 36191은 활성 신호 없음. GT 라벨이 없어 인식 정확도 검증은 아님 |
| ROI·가림 | 저장 램프8점과 현재 선택 카메라/경로 pose의 투영 | 접근 구간 ROI 투영 가능. 합성 검은 영상·시야 뒤쪽은 UNKNOWN. 실제 가림/노출/새 경로 연속 영상은 **UNKNOWN** |
| 감시차량·차체 | 실제 차체 치수를 저장 Map에 재배치, 기존 body_geometry/footprint_gap | LEFT 경로 전 표본 8점 허용차로/차체 여유 최소0.749739m, monitor road8/lane1/s10, 종점 차체 간격3.107620m. 양 차량 0.5m 위치 오차만 보수적으로 빼면2.107620m. 현재 Actor 배치·자세 변화는 실행 시 재검사 필요 |

원본 파일별 SHA는 [근거 카탈로그](../../../config/scenarios/generated_route_evidence_v1.json), RGB 재처리 결과는 [recorded-rgb](binding-initial/binding-evidence/recorded-rgb.json). 기존 metadata JSON 1,237개에서 465의 정적 관측 필드를 찾지 못했다([검색 범위·목록](signal-465-search.json)); 전체 원시 데이터에 없다는 증명으로 확대하지 않는다.

## 실제 운영 코드의 오프라인 종단검증

공식 `prepared_endpoint_sensors`·세션 생성 → GNSS/IMU/RGB/Radar 생성·callback → collector·측위·RGB 신호 생산 → 독립 JSON peer/core·strict codec → 기존 Controller.step → consume/apply → 다음 frame readback/END ACK → EndpointCompletion → 종료 제동 확인·소유 자원 정리를 실행했다.

- LEFT 정상 request/step/consume/apply/readback **각414**, ACK **1242**. 공식 callback 각417. 신호467 RED 정지21표본/1초, UNKNOWN·GREEN1 정지 유지, fresh GREEN2 재출발, 좌회전 곡률 제한, 종점0.20m 앞 정지21표본/1초, 정상 종료 제동 확인, 자기 센서만 정리·borrowed 차량 보존·worker stop1. [종단 수치](binding-final-01/binding-evidence/bound-left-e2e.json), [원본 전체 로그/요약](binding-final-01/summary.json).
- 467 GREEN2가 461에 전파되지 않고 각자 새로운 GREEN2를 요구한다. 중복 frame은 확인 횟수를 늘리지 않으며 다른 identity/lane/camera와 stale 관측은 거부한다([두 신호](binding-final-01/binding-evidence/two-signal-state.json)). 이 검사는 신호 생산기·원격 상태까지이며 monitor가 결손인 원래 LEFT의 전체 실행을 우회하지 않았다.
- 현재 저장지도와 실제 치수로 monitor 간격1.9m 차단/2.1m 허용, 차체 허용차로 이탈 차단을 확인했다([간격](binding-negative-01/binding-evidence/monitor-veto.json)). 부모·World/session·센서 종류·source·stale·중복·재사용 Actor ID 패킷 및 readback 누락/불일치 차단도 공식 생성 경로에서 PASS.
- **World/Actor, 처방 위치·속도, 센서 입력/합성 BGRA, 모델 batch, Bus·worker·시계는 대역이다.** 실제 차량 동역학 폐루프, 새 추론, DDS 통신/지연, 물리 제동성능을 입증하지 않는다. 과거 raw RGB 재처리는 별도 단독 근거이며 전체 흐름의 합성 RGB와 혼동하지 않는다. 기록의 내부 `EXERCISED`는 함수 호출 표기이지 actual 실행이 아니다.
- 고유 **13개 최종 PASS(신규10·관련 기존3), 메서드 실행17회, 중복4회**, 실패/오류0. 첫 검사 이후 controller/교차로·근거 무결성 보완으로 해당 검사만 재확인했다. P1D 양방향과 P1A/P1E 공식 첫 원격 요청, 기존 생성 경로의 유한 창·곡률·무결성 회귀 PASS. 기존 전체18/28/68검사를 반복하지 않았다. [명령·판정·재실행 이유](test-summary.json).

## 보존과 남은 결손

- 시작 src/config/tests/scripts566개 중 **564개 바이트 동일·기존2개 변경·신규3개 → 현재569개**. Controller/codec/공식 센서 factory/ROS2/ScenarioRunner/P0/phase 파일은 그대로다. 정상0.2초·Abort0.2초·guard0.05초, 단일 tick/Controller, GREEN2, 2m, 120초 유한 창을 유지했다. Git HEAD/branch/index/staged 보존, 과거 증거 폴더 쓰기0. [보존 대조](preservation.json).
- 실제 CARLA 서버/Client RPC·WSL·ROS2/DDS·UAC·실제 추론 **0회**, 새 actual Run/승인/준비·과거 Run 실행 재사용·설치·Git index/commit/push **0회**. 여기서 과거 Run은 읽기 전용 관측자료만 재사용했다. 검사 출력·소스 해시 문서는 실제시험 준비물이 아니다.
- 아직 필요한 근거: **465의 동일 지도/접근 차로·정지 waypoint·lamp box 관측**, 원래 LEFT/RIGHT 종점에서 안전한 monitor 배치 정책, 새 경로의 실제 연속 RGB·가림·센서/차체/Actor 재결속. 이번에는 이를 얻기 위한 실제 실행이나 준비를 하지 않았다. 사용자에게 복사할 파일을 새로 만들도록 요구하지 않는다.
- 현재 정책은 고정 Town02·검증된 ±1/section0 접근, 동일 차로 종점 뒤8m monitor 후보에 한정한다. 다른 차로·교차로 내부 신호·출발점이 이미 정지 경계를 지난 경우·근거 없는 구간은 차단한다. 범용 지도/무신호 경로 지원은 미완료다.
- P1A10/P1E 과거 actual PASS, P1A20 정속 유지 미달, P1C 과거 신호복원 FAIL, P1D actual 미완료와 M4 전체 미완료를 유지한다. 곡선 lead·신호+이동 lead·보행자·R85·35km/h·측후방/차선변경 등은 자동 재개하지 않았다.
- 다음 단일 후보는 **원래 종점의 monitor 배치 결손을 기존 차체/차로/2m 계약 안에서 처리하는 오프라인 정책**이다. 신호465의 관측 결손은 별도 유지하며, 보류 기능과 실제시험 준비를 후속 자동 작업으로 시작하지 않는다.

[최신 인계](../../../CHATGPT_HANDOFF_V2.md)와 이 README를 다음 시작점으로 사용한다. 아래 과거 완료판의 결과를 이번 부분 완료 판정으로 소급 변경하지 않는다.
