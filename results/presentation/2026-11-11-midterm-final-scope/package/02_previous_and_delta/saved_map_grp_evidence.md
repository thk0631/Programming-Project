# 자동 경로 생성의 완료 범위

원본: `results/analysis/2026-11-09-final-offline/README.md`
원본 SHA-256: `5034f70f93114209cbc20146c8c32525b420b7e1ca0cdf0935886dc80f42f93f`

저장 Town02 OpenDRIVE와 실제 CARLA GlobalRoutePlanner.trace_route를 오프라인으로 사용했다. CARLA 서버/RPC 실행이 아니며 임의 현재 세계에서 실제 주행을 검증한 것도 아니다.

| 생성 경로 | 표본 | 길이 | 범위 |
|---|---:|---:|---|
| STRAIGHT road12 s10→s40 |61|29.999992m|저장 지도 경로 생성 |
| LEFT road5 s63→224→road8 s5 |205|104.928788m|저장 지도 생성 및 공식 합성 종단489주기/ACK1467 |
| RIGHT road4→232→road8 |124|58.358140m|저장 지도 경로 생성 |

그래프64nodes/88edges, lane-change edge0. LEFT/RIGHT 회전 경로가 생성됐다는 사실이 차선변경을 뜻하지 않는다. 네트워크 탐색/Waypoint 연결 근거와 차량 물리주행 근거를 분리한다.

현재 통합은 별도 검증된 236.888461m 고정 경로를 사용한다. 따라서 “자동 경로 생성은 전혀 미구현”과 “어떤 XYZ든 넣으면 실제 여섯기능 자동완주” 모두 부정확하다.

아래 원본 README는 작성 당시 상황의 증거로만 보존한다. 포함된 과거 다음 단계나 환경 상태는 새 실행승인이 아니다. 실행 명령/승인 스크립트를 이 자료에서 배포하지 않는다.

---

# 2026-11-09 마지막 오프라인 개발 — 실제 GRP 생성·P1A/P1E 공식 종단 연결

**AUTO_ROUTE_GRP_E2E_OFFLINE_PASS_AND_SHARED_GAPS_REVIEWED / ACTUAL_NOT_RUN.**

NetworkX 의존성 차단을 해소하고 설치된 CARLA `GlobalRoutePlanner.trace_route`로 직진·좌·우회전 경로를 생성했다. 자동 생성된 좌회전 경로는 공식 센서 생성부터 기존 원격 코어·단일 Controller·종점·정리까지 **489요청/ACK1467**을 통과했다. P1A10 **420요청/ACK1260**, P1E **214요청/ACK642**의 공식 센서 전체 흐름 결손도 메웠다. 운영 코드의 추가 수정은 생성기 소스 해시 검증 7줄뿐이다. **실제 주행·DDS·물리 폐루프 성공 또는 M4 전체 완료가 아니다. 오늘 개발을 종료하며 다른 기능·실제시험 준비는 시작하지 않았다.**

## 1. 시작점과 의존성

- 기준: `main`, HEAD `e905c75dc44f44325c549273e84308286c946217`의 **기존 미커밋 작업트리**. HEAD나 과거 ZIP으로 복원하지 않았다.
- 이전 [자동 경로 보고서](../2026-11-09-auto-route/README.md)의 `AUTO_ROUTE_PARTIAL_WITH_GAPS`: 명시 통로 489주기는 통과했으나 실제 GRP 생성은 NetworkX 누락으로 0회였다. 그때의 고유23 PASS+환경ERROR1과 원본은 그대로 보존한다.
- 제공 wheel: `C:/Users/USER/Downloads/networkx-3.4.2-py3-none-any.whl`. 프로젝트 사본: `tmp/auto-route-deps/networkx-3.4.2-py3-none-any.whl`.
- SHA-256 **`df5d4365b724cf81b8c6a7312509d0c22386097011ad1abe274afd5e9d3bbc5f`**, 1,723,263바이트. 지시문 기대 해시 일치, ZIP CRC PASS, RECORD 581항목의 크기/해시 확인. 메타데이터 NetworkX3.4.2, Python>=3.10, purelib, py3-none-any.
- 이번 Python3.12.14 **검사 프로세스의 sys.path에만** wheel을 추가했다. 실제 import 경로가 해당 wheel이며 `networkx.__version__=3.4.2`. pip/설치/다운로드/영구 환경 변경 없음.
- 저장 지도 `results/analysis/2026-10-12-m4-system-integration/resume-82/package/_references/Town02.xodr`, SHA **`953c05f17def231239ffcadba3307628a82d0d335b67b4e29c3098f7aed1dd7d`**.
- 실제 사용한 외부 GRP `D:/CARLA/0.9.16/PythonAPI/carla/agents/navigation/global_route_planner.py`, SHA **`adccc6f5e3290d7fa3c7284bd7597628491da95d817d6015e955fbf37ddfe86e`**. 공식 파일 불변. `carla.Map` 저장 지도 파싱만 사용했고 Client/World RPC는 금지했다.
- 원본: [wheel 검증](wheel-verification.json), [실제 import](dependency-runtime.json), [시작 상태](baseline.json).

## 2. 실제 GRP 탐색 결과

기존 `SavedMapRouter.generate`를 통해 실제 GRP 객체의 그래프 생성과 `trace_route`를 실행했다. 생성기·경로 검증자를 성공 대역으로 바꾸지 않았다. 좌표, heading, road/lane/s 투영, 원래 waypoint/route option, 최종 폴리라인과 generation hash는 아래 JSON에 있다.

| 입력 | 경로/연결 | 표본 | 길이 | 원본 |
|---|---|---:|---:|---|
| 직진 | road12 lane−1, s10→s40 | 61 | 29.999992m | [real-STRAIGHT](grp-final-01/grp-evidence/real-STRAIGHT.json) |
| 좌회전 | road5 lane1 s63→connector224/junction188→road8 lane1 s5 | 205 | 104.928788m | [real-LEFT](grp-final-01/grp-evidence/real-LEFT.json) |
| 우회전 | 기존 P1D 우회전 입력, road4 lane−1→connector232/junction188→road8 lane1 | 124 | 58.358140m | [real-RIGHT](grp-final-01/grp-evidence/real-RIGHT.json) |

- 같은 입력의 생성 문서/해시가 재현됐다. 좌회전 목적지 road8 s5→s8 변경 시 길이 **104.928788→101.928788m**, 목적지·해시가 변경됐다([원본](grp-final-01/grp-evidence/goal-change.json)).
- 실제 그래프 **64 nodes/88 edges**, 모든 edge가 LANEFOLLOW이고 차선변경 edge 0. 반환 trace의 LEFT/RIGHT는 교차로 회전 option이며 차선변경이 아니다.
- 변경하지 않은 그래프는 확인한 지원 endpoint 19개/361쌍에서 모두 연결됐다. **자연적으로 도달 불가능한 Town02 사례를 찾았다고 주장하지 않는다.** 별도 검사에서 실제 구성 그래프의 edge를 제거한 장애 대역을 넣고, 실제 GRP/NetworkX 탐색이 `NetworkXNoPath → AUTO_ROUTE_NO_PATH`로 차단되며 결과 정규화에 진입하지 않음을 확인했다([원본](grp-negative-02/grp-evidence/disconnected-graph-fault.json)). 실제 지도는 변경하지 않았다.
- 실제 generate의 뒤쪽 목적지·도로 밖·방향/지도 불일치, 생성 문서·폴리라인·section/advance·해시 변조, 곡률 속도 제한, 제어창/종점 예산 실패를 검사했다. 실제 신호 결속이 없는 문서는 **UNBOUND_NOT_SIGNAL_FREE**를 유지한다.
- 차체 corridor/monitor 2m 차단은 운영 함수+합성 World로 확인했다. 실지도 전체 차체·신호·카메라 배치 검증으로 확대하지 않는다. 기존 명시 통로 canonical-stage는 별도 보조 회귀 1개이며 GRP 성공 수에 대체하지 않는다.

## 3. 공식 운영 코드 종단 연결

`load_selected_map_route`/프로필 계획 복원 → `runner_type._prepare_ego_vehicles` → `ScenarioSession.claim`/`BorrowedSensorLease`/actuator 생성 → GNSS·IMU·RGB·Radar 등록/callback → 측위·collector/신호 판독 → 독립 JSON peer/core와 strict codec → `ScenarioCoreBridge`/단일 `Controller.step` → consume/apply/다음 frame readback/END ACK → `EndpointCompletion` 또는 `MovingLeadEvidence` → 최종 제동·자기 소유 자원 정리를 호출했다. 기존 검사 helper를 재사용했다.

| 기능/검증판 | 정상 request/step/consume/apply/readback | ACK | 종료 근거 |
|---|---:|---:|---|
| 실제 GRP 생성 LEFT | 각각489 | 1467 | 합성 신호2개 RED·UNKNOWN·GREEN1 유지/GREEN2 해제, 곡률·조향, 종점0.20m앞·21표본/1초, 최종 제동 |
| GRP 다른 목적지2개 | 각각2씩 | 각각6 | 30m/약35m 직진 계획이 독립 복원되고 서로 다른 목적지/계획 해시로 공식 factory/core 도달; 전체 종점시험 아님 |
| P1A10 | 각각420 | 1260 | 처방 이동39.800002m, 종점0.20m앞·1초 정지, ENDPOINT_STOP_CANDIDATE·최종 제동 |
| P1E | 각각214 | 642 | 이동→감속→1초 정지→신규 이동관측/양의 원격 proposal→1m 재접근, MOVING_LEAD_COMPLETE·최종 제동 |

핵심 원본: [생성 경로 종단](grp-final-01/grp-evidence/real-generated-left-e2e.json), [별도 목적지0](grp-final-01/grp-evidence/offline-grp-distinct-0.json), [별도 목적지1](grp-final-01/grp-evidence/offline-grp-distinct-1.json), [P1A 결과](p1ae-flow-02/summary.json), [P1E 결과](p1ae-focused-03/summary.json), [종단 요약](e2e-summary.json).

P1A 최초 성공 summary에 `normal_applies` 필드가 없으므로 원본을 고치지 않고 `sensors/commands.jsonl`의 `normal_sensor_control=true / applied=true / api_returned=true / SENSOR_ONLY` 420행으로 별도 확인했다. P1E의 SR 이동 해제는 정확히 `projectMovingLeadActive=1` 한 번이다. P1E 선택 signal_plan은 None이므로 신호+lead 통합시험이 아니다.

**대역의 정확한 범위:** World/Actor/센서 물리, 위치·속도·시간, raw RGB/Radar, 인지 모델 출력, 신호 ROI/monitor 배치, Bus·worker는 합성이다. 양의 throttle이 이후 위치를 물리적으로 만들지 않고 처방 위치를 제공한다. RF-DETR 추론, 실제 rclpy/DDS 및 물리 폐루프 조향/제동·센서 인식률은 검증하지 않았다. 센서 입력과 평가용 GT는 운영 경로에서 분리되지만 두 대역은 같은 처방 운동을 바탕으로 하므로 독립 실측 정확도 근거가 아니다. 운영 반환값의 `actual=EXERCISED`는 이 합성 실행에서 함수가 호출됐다는 내부 표기일 뿐이며 이번 최상위 판정은 항상 **ACTUAL_NOT_RUN**이다.

P1A/P1E 부정 경계: 잘못된 Ego 부모, stale/잘못된 source·World/session/중복·이전 packet, 센서 숫자 ID 재사용, 미검출·suitcase 오분류, readback 실패의 END ACK 차단, fault 후 정상 재개 금지. 예외 시 **SR 소유 회복 tick 정확히1회 → 제동 readback → cleanup**을 확인했다. 정상/예외 종료 원본 4개를 다시 실행하지 않고 읽어, 센서/core/IO/worker/boundary/phase 오류 목록이 비어 있고 소유 센서 제거·빌린 차량 보존·합성 worker stop1/exit0을 확인했다([기록 검증](recorded-cleanup-check.json)). World/서버 복원은 원본의 EXTERNAL_CONFIRMATION_REQUIRED이며 Windows/WSL 복원 성공을 새로 주장하지 않는다.

## 4. 최소 수정과 검사 이력

운영 수정: `src/autonomy/adapters/generated_route.py:SavedMapRouter.verify` **7줄 추가**. generated 문서의 `planner.source_sha256`를 조작하고 generation hash를 재계산해도 기존 검증이 통과하던 결함을 재현했다. 현재 설치 GRP 파일의 SHA와 비교하고 불일치면 `AUTO_ROUTE_GENERATOR_SOURCE_MISMATCH`로 차단한다. 원본 GRP·Controller·코덱·phase/P0·공통 factory·설정은 변경하지 않았다. canonical-stage 분기는 유지한다.

새 검사: `tests/test_generated_route_final.py`, `tests/test_p1ae_sensor_flow.py`. [최소 diff](implementation.diff), [최종 소스 해시](source-manifest.json), [검사별 명령/exit code/중복/원문](test-summary.json).

**고유18개 최종 PASS / 메서드 실행22회 / 재실행4회.** GRP 관련9개·P1A/P1E9개. 초기 비통과는 운영 결함 FAIL1, fixture FAIL2, fixture ERROR1메서드(하위2사례)이며 최종 통과로 과거 원문을 덮지 않았다. 전체 이전 검사·1967원본 재감사·threaded163은 반복하지 않았다.

| 시도 폴더(각 summary/unittest.log/source-manifest 보존) | 메서드 수 | exit | 결과/원인 |
|---|---:|---:|---|
| grp-initial | 1 | 0 | 실제 GRP 직진/좌/우 및 동일입력 PASS |
| grp-provenance-before | 1 | 1 | 운영 source hash 변조 차단 누락 재현 |
| grp-final-01 | 6 | 0 | 수정 후 생성·종단·실패 경계 PASS |
| grp-negative-02 | 2 | 0 | 실제 검색 단절 장애/기존 canonical-stage PASS |
| p1ae-initial | 1 | 1 | 대역 SR ParameterRef의 int 대신 string 반환 |
| p1ae-flow-02 | 3 | 1 | 첫 요청/P1A 전체 PASS; P1E 대역이 lead와 Ego를 동시에 이동시켜 양의 재출발 proposal 불충족 |
| p1ae-focused-03 | 6 | 0 | lead 이동→원격 proposal→Ego 이동 순서로 대역 수정, P1E 전체·부정 검사 PASS |
| p1ae-abort-cleanup-04 | 1 | 1 | 회복 tick 전 같은 frame으로 helper 재호출한 대역 오류(하위2 ERROR) |
| p1ae-abort-cleanup-05 | 1 | 0 | 기존 owner 회복 순서에 맞춘 예외 제동·cleanup PASS |

최초 실패 로그는 해당 폴더에 그대로 있다. source hash 결함 외에는 운영 코드를 바꿔 PASS를 만들지 않았다. P1C759/ACK2277, P1D LEFT506/ACK1518·RIGHT303/ACK909는 직전 공유 계약 판본의 근거를 재사용했다. 이번 변경이 generated 검증 분기에 국한되고 공유 파일이 바이트 동일해 전체 재실행은 하지 않았다.

## 5. 현재 상태·미완료·다음 채팅

- 최신 미커밋 소스가 유일한 시작점이다. 기존 source337 미승인 P1C 준비본/Run/승인·옛 ZIP은 보존용이며 최신 실행판으로 재사용하면 안 된다. 이번에는 새 actual Run/승인/준비물/live manifest를 생성하지 않았다. `source-manifest.json`은 오프라인 코드 감사 자료다.
- 이번 작업 시작564개 중 **563개 동일, generated_route.py 1개 수정, 새 검사2개 → 현재566개**. 기존 미커밋·미추적을 원문 보존했고 Git HEAD/branch/index/staged/lock 불변을 확인했다([preservation](preservation.json)). before/after와 과거 문서 본문도 보존한다. 새 대형 ZIP 없음.
- P1A10 과거 실제 PASS·P1A20 목적지 PASS/정속3초 미달·P1E 저속 실제 PASS는 당시 조건에 한정한다. P1C 실제 실패(최초 신호복원 FAIL 포함), 현재판 P1C/P1D/생성경로 actual NOT_RUN을 유지한다. 최신 수정판의 actual 성공으로 소급하지 않는다.
- 남은 실제 조건: 생성 경로의 실제 신호·정지선·카메라 ROI·monitor·차체 결속, 물리 조향/제동, 실제 DDS/센서 지연, native tick 지연 원인UNKNOWN 및 실제 Abort 제동 검증. 정상/Abort0.2초·guard0.05초/P0·2m 감독·GREEN2·유한 예산 유지.
- 미완성 기능: 보행자 전용 정지·재출발, R85 교차차량(보류), 측후방/차선변경, 동적 복합주행/신호+이동 lead/곡선 lead, 20km/h 정속 품질·반복평가/시연. 목표20km/h 유지, 35km/h 확대 보류. 이번 종단 PASS로 이들을 완료 처리하지 않는다.
- **다음 하나의 개발 후보:** `SavedMapRouter.prepare`/`PreparedMapRoute`와 기존 P1C/P1D 결속 함수를 재사용하여 **자동 생성 경로의 신호·정지선/카메라 ROI/monitor 차체 결속을 저장 지도·보유 관측자료로 오프라인 연결**한다. 지금은 합성 결속만 사용했고 UNBOUND 정책이 남아 있어 공통 경로 활용의 직접 결손이다. 저장 자료에 없는 RGB 시야/실제 Actor 변환은 UNKNOWN으로 남긴다. 새 사용자 개발 범위를 받은 뒤에만 착수하며 이번에는 실행하지 않는다.
- 실제시험에는 별도 새 권한·소스 동결·World/Actor/설정/안전 사전확인과 원복 조건이 필요하다. 오늘 CARLA 서버/Client/RPC·WSL·실제 ScenarioRunner·DDS·추론·UAC·Git 변경은 모두0이다.

최신 인계: [CHATGPT_HANDOFF_V2.md](../../../CHATGPT_HANDOFF_V2.md). 다음 채팅은 이 README와 최신 인계 첫 섹션을 읽으면 완료 검사를 다시 돌리지 않고 현행판에서 이어갈 수 있다.
