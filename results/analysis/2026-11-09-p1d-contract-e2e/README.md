# P1D 공통 계약 적용·공식 생성 경로 종단검증 — 2026-11-09 KST

**P1D_COMMON_CONTRACT_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN.** 최신 미커밋 표준화 판본에서 구현과 필요한 검증을 완료했다. 고유 **28개 최종 PASS**, 총 38회 testcase 실행이며 최초 실패 로그를 보존했다. 실제 CARLA/Client RPC·WSL·DDS participant·모델·ScenarioRunner actual·UAC 실행, 새 실제시험 준비/승인/Run, 과거 Run 재사용은 모두 0회다.

기준은 `main`, HEAD `e905c75dc44f44325c549273e84308286c946217`의 **현재 작업트리**다. HEAD/ZIP 복원 없이 운영 338파일 중 7개 수정·331개 동일, 검사 1파일 추가. 기존 소스·설정·검사·스크립트 561개 중 554개 동일이다. Controller/PI·회전 알고리즘·DDS wire schema/strict codec·P0/phase·제어/Abort 0.2초·guard 0.05초·설정/XOSC는 변경하지 않았다.

## 발견한 결함과 최소 수정

| 파일·함수 | 확인한 결함과 수정 |
|---|---|
| `scenario_sensors.py:BorrowedSensorLease` | P1C에만 논리 카메라→실제 부모 매핑을 호출하여 P1D 양쪽 공식 생성자가 `SIGNAL_ACTUAL_CAMERA_BINDING`으로 실패했다. 선택된 신호 계획에 기존 `bind_front_config`를 적용한다. 실제 부모/타입/World를 먼저 검사하고 논리 ID/reference·정적 계획 hash를 보존한다. registry/packet 계약은 기존 공통 모듈 그대로다. |
| `scenario_turns.py:PreparedTurnPlan.verify_integrity`, `proof` | 생성 후 document/곡률 cap/endpoint 설정 변조가 기존 hash 필드 비교를 통과했다. 원래 내용과 파생 경로 데이터, 선택 신호 무결성을 재확인하며 내용을 새 hash로 덮어 승인하지 않는다. |
| `scenario_endpoint_runtime.py`, `scenario_session.py`, `scenario_bridge.py`, `scenario_dds.py` | 위 내용 검사를 공식 sensor factory 생성·호출, session/actuator/core/peer 생성 및 기존 실행 proof 경계에 연결했다. LEFT/RIGHT·endpoint·선택 신호를 독립 JSON 입력으로 각각 복원해 동일 binding인지 검사했다. actual 허용목록은 미확장이다. |
| `scenario_actuation.py:_minimum_gap`, `scenario_endpoint_runtime.py:EndpointActuation` | RIGHT 진행 22m에서 출구 너머 monitor와 실제 합성 차체 간 거리는 60.121181m인데 직선용 Ego 축 투영이 1.823369m여서 차단됐다. P1D monitor에만 기존 `scenario_intersection_scene.footprint_gap`을 재사용한다. 기존 투영값은 별도 기록하고 **2m 기준 유지**, 1.9m 거부/2.1m 허용·차체 차로 거부를 확인했다. ARM과 정상 감독에 같은 거리 의미를 적용한다. R85 실행을 활성화한 것이 아니다. |
| `scenario_sensors.py:BorrowedSensorLease` | 정상 창 120초 안의 RED 대기가 25.55초에서 `ASSOCIATION_RECORD_BUDGET_EXCEEDED`로 중단됐다. P1D에만 기존 window/dt에서 유한 기록 예산 2401을 연결했다. P1C 1201, 기타 기본값, history/신선도/stride2/안전기한은 유지한다. 26초 RED 후 UNKNOWN/GREEN1 유지→fresh GREEN2 해제를 통과했다. |

새 검사 `tests/test_p1d_sensor_flow.py`는 기존 P1C 외부 센서 helper, P1D 계획, endpoint/phase/Bus/worker helper를 재사용한다. 운영 factory·생성자·collector·producer·validator·Controller·종료판정을 대역으로 바꾸지 않았다. 새 운영 프레임워크나 실행기는 없다.

## 양방향 공식 경로의 결과

`load_turn_plan` → `prepared_endpoint_sensors` / `create_prepared_endpoint_session` → `ScenarioSession.claim` → `BorrowedSensorLease` / `EndpointActuation` → 등록된 실제 listen callback → `ControlTap` / `SensorEgoProvider` / `FrontPipeline` → 실제 BGRA RGB 판독기 / `RouteSignalProducer` → 독립 peer/core·기존 P1D codec → `ScenarioCoreEndpoint` / `ScenarioCoreBridge` / `SensorFollowControl` / 단일 `Controller.step` → consume/apply → `PacedWorld.tick`의 외부 SR tick 대역 → 다음 frame readback/END ACK → `EndpointCompletion` / 최종 제동 확인 / cleanup.

| 항목 | LEFT | RIGHT |
|---|---:|---:|
| 저장 경로 | 5/1 → 224/1/j188 → 8/1 | 4/−1 → 232/−1/j188 → 8/1 |
| 경로 점 / 길이 | 213 / 109.140007m | 124 / 58.358140m |
| 정상 요청 / Controller step / consume / apply / readback | 각각 **506** | 각각 **303** |
| phase ACK | **1518** | **909** |
| 신호 A·B 각각 | RED 1초·UNKNOWN·GREEN1 유지, fresh GREEN2 해제 | 동일 |
| 곡률·조향 | 곡률 cap 유지, LEFT 조향 확인 | 곡률 cap 유지, RIGHT 조향 확인 |
| 목적지 | 0.20m 전, 두 속도 0·연속 1초 | 동일 |
| 종료 | `ENDPOINT_STOP_CANDIDATE`, 최종 brake 다음 frame 확인 | 동일 |
| 정리 | 자기 센서 전부 정리, 빌린 Ego/monitor 생존, worker 종료 1회 | 동일 |

같은 숫자 Actor/sensor ID를 다른 World/session에서 새로 사용해도 정상 생성되며 옛 packet은 거부했다. 부모/World/session/type/source/stale/duplicate 실패는 새 정상 계산 전에 latch되고 임의 재개하지 않는다. 부분 생성/listen 실패도 자기 소유 센서만 정리한다. readback 누락·불일치 시 정상 확인/END ACK가 증가하지 않는다. 종료 후 late callback은 폐기된다. 기존 P1D 방향·schema/hash 교체, endpoint-only 우회, 잘못된 조향 응답, 차체 이탈, 곡선 lead 차단 검사도 통과했다.

**합성 범위:** World/Actor API, GNSS/IMU 측정, BGRA 영상·신호 설치/ROI, Radar·모델 출력, transport Bus, 시계, 경로 위 위치/속도, monitor 배치. 경로 위치를 연속 지정했으며 제어 출력으로 차량 동역학을 적분한 검사가 아니다. 따라서 실제 곡선 추종·물리제동·영상 인식 품질·DDS 지연 성공을 뜻하지 않는다. 실제 우회전 governing signal은 여전히 미확인이고 “신호 없음”으로 판정하지 않는다. `selection=None`은 기존 폐쇄 시험 범위이며 실제 자유공간/곡선 lead 허용이 아니다.

## 표준화 적용 범위와 검증 깊이

| 기능 | 공통 factory 계약 | 현재 확인한 깊이 |
|---|---|---|
| P1A endpoint | 공유 `BorrowedSensorLease` 적용 | 이번 endpoint 종료·소유권/신호 veto 영향 회귀. 공식 실센서 생성부터의 별도 전체 종단검증으로 확대하지 않음 |
| P1C 신호 | 공식 생성·센서 binding 적용 | 이번 공유 변경 후 운영 코드 전체 합성 **759주기/ACK2277**, RED→GREEN2·종점·정리 PASS. 마지막 P1D 전용 기록 예산 분기는 P1C 경로를 바꾸지 않음 |
| P1D LEFT/RIGHT | 이번 공식 factory 적용 | 최종 운영 판본에서 양방향 생성→정리 종단검증 PASS |
| P1E 이동 선행차 | 공유 sensor lease 및 선택 계획 전달 수정 유지 | 선택 신호 포함 계획·정지/재출발·신호/종점 cap 부분 회귀 PASS. 공식 센서 생성부터의 전체 흐름 증거는 이번에 추가하지 않음 |
| R85 depth·보류 기능 | 기존 공유 코드 보존 | 이번 표준화 완료·활성화 주장 없음 |

직접 영향 회귀 17개는 P1C 전체 1, 기존 P1D 9, P1A 2, P1E 3, 공유 센서 경계 2개다. 신규 고유 11개와 합계 28개다. 기존 68개 전체나 과거 actual을 반복하지 않았다.

## 원본·검사 이력

- `test-summary.json`: 고유 검사별 최종 결과, 시도별 수/성공 여부. `*/unittest.log`: 최초 실패를 포함한 원문. 각 `summary.json`에 명령·인터프리터·실행 결과가 있다. 모든 검사에서 외부 runtime/process/network 차단 위반 0.
- `final-p1d-flow/`, `flow-summary.json`: 최종 양방향 증거, 소스 manifest, 독립 JSON fixture 입력, callback·RGB·원격·actuation·readback·cleanup 기록. `shared-impact/`에는 직접 영향 회귀와 P1C 전체 원본이 있다.
- `factory-baseline`: 대역의 ColorPolicy 필드명 오타 ERROR 2건. `factory-before-fix`: 운영 카메라 결속 ERROR 2건. `content-before-fix`: 운영 계획 내용 검사 결손 4건. `content-and-flow`: LEFT 대역의 전방 위치 근사 오류, RIGHT 운영 monitor 거리 의미 오류. `continuous-flow-fixed`: ARM에서 새 거리값의 선계산이 빠진 첫 수정 연결 오류 2건. 모두 원본 보존 후 해당 경계만 수정·재검사했다. `wait-budget-before`: 운영 기록 예산 소진 실패를 보존했다.
- `before/`, `after/`, `implementation.diff`, `source-manifest.json`, `preservation.json`: 작업 시작 당시 미커밋 판본 대비 변경·보존 근거. Git HEAD/branch/index/staged 유지. 과거 준비 승인/manifest 등 관련 14개만 기존 해시와 대조했으며 과거 1967개 전수감사를 반복하지 않았다.
- 수정 운영 파일의 diff 공백 검사는 PASS. 전체 HEAD 대비 검사에 남은 기존 EOF 공백 4건은 작업 시작본과 동일하며 무관한 파일을 정리하지 않았다.

## 남은 결손과 다음 개발 연결

이번 P1D 표준화 적용·오프라인 종단검증 범위는 종료한다. **M4 전체 완료, 모든 기능의 표준화/전체 통합 완료, P1D actual 성공은 아니다.** P1A/P1E의 공식 센서 전체 흐름 증거와 조합 기능의 남은 계약을 후속 개발 범위에 맞춰 채워야 한다.

실측 단계에서는 현재 World 지도·canonical route·Ego/monitor 실제 배치와 치수, 양방향 실제 신호/정지 경계/ROI 결속, 센서 품질, 동역학 조향·정지, 실제 DDS 및 전체 0.2초 기한을 확인해야 한다. 이는 이번 합성 PASS로 대체되지 않는다. 실제 권한·허용목록·실행 준비도 이번에 만들지 않았다.

후속 미완성 기능은 공통 lease/packet binding을 재사용하고 선택 계획을 factory→validator→consumer에 그대로 전달해야 한다. 논리 역할과 실제 ID를 분리하고, source/frame/신선도·독립 codec·단일 Controller/tick·readback/ACK·정리 실패를 검사한다. 선택 기능을 추가할 때 해당 경계와 직접 영향 회귀만 확장한다. 전체 개발 목표를 기존 5개 기능으로 축소하지 않는다.

P1A10/P1E 과거 actual PASS, P1A20 정속 유지 미달, P1C 과거 실패·신호 복원 FAIL, P1D actual 미완료를 유지한다. 목표20km/h·≥25km/h 주의 정책, R85/35kmh·신규 보행자/측후방/차선변경 등의 보류를 자동 해제하지 않는다. 미승인 `m4sr-live3-50afc51e339f4cb1974e2eb7016f3480` 및 source337 준비본은 갱신·재사용하지 않았다.

**다음 시작 문장:** “현재 공통 계약과 P1D 오프라인 완료판을 보존하고, 남은 미완성 기능 목록에서 다음 단일 오프라인 개발 범위를 정해 구현과 필요한 호환성 검사를 진행해줘. 실제 실행·실제시험 준비와 보류 기능의 자동 재개는 하지 마.”
