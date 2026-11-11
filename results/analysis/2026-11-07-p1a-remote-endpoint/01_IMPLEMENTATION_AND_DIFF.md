# P1A 실제 구현 및 변경 경계

판정: **P1A_REMOTE_ENDPOINT_OFFLINE_CONNECTED / actual NOT_RUN**.

## 선택한 최소 구조

SR이 실제로 소유하는 기존 정지 Actor를 종점 너머에 두고, Actor 동일성·생존·충돌·최소간격 감독은 유지한다. 해당 Actor의 gap은 목적지 성공 근거로 쓰지 않는다. lead 없는 모든 프로필을 허용하는 공통 변경은 하지 않았다. 새로운 폐쇄 준비 장면에서만 `selection=None`을 명시적으로 허용하며, 이 값은 센서의 CLEAR/차량 부재 증명이 아니다. 기존 FOLLOW는 여전히 유효 lead 및 최종 gap을 요구한다.

경로는 보존된 `config/m1_route.json`의 Town02 road12/lane−1, 점 0~20(약40m)이다. 기존 정지 Actor는 점40(종점보다 약40m 이후)에 놓는다. config SHA·원본 route SHA·route ID·Town02·좌표계(CARLA y/yaw 부호 변환)·dt=.05를 묶었다. 원본 경로는 지도 기하이며, 제어 progress는 센서 ego 위치를 `Route.project`로 투영한다. 실제 현재 지도의 무신호/차로 상태와 물리 생성·안착은 검증하지 않았다.

```text
load_prepared_endpoint(profile 명시)
  ├─ prepare_xosc(prepared_endpoint=True, follow_window=True): 실행 사본 위치만 지정
  ├─ prepared_endpoint_sensors → 기존 BorrowedSensorLease/FrontPipeline
  ├─ load_prepared_endpoint_bridge → 단일 ScenarioCoreBridge/Controller
  └─ create_prepared_endpoint_session → 기존 ScenarioSession.claim/ProposalLoop
       센서 ego(4-origin) → ScenarioEndpointRequest/codec → ScenarioDdsPeer
       → ScenarioDdsCore/ScenarioCoreEndpoint → SensorFollowControl.step
       → 기존 decide → endpoint_target → Controller.step 1회 → reply 검증/consume 1회
       → EndpointActuation(기존 ScenarioActuation apply) → SR 소유 PacedWorld.tick
       → 기존 confirm_previous + END ACK → EndpointCompletion.observe
       → ENDPOINT_STOP_CANDIDATE → SR 정상 terminal brake/다음 tick readback
       → 기존 worker/센서/경계 정리 → 외부 Actor/World/서버 정리 독립 판정
```

위 화살표의 외부 통신·차량·센서·worker·World는 이번에 명시적 대역을 사용했다. 실행기/authority를 새로 만들거나 실제 프로세스를 시작하지 않았다. `create_prepared_endpoint_session`의 내부 arm 플래그는 대역 등록이며 actual 승인 영수증이 아니다.

## 실제 파일·함수

| 파일(root 상대경로) | 변경 내용 |
|---|---|
| `config/scenarios/remote_prepared_endpoint_v1.json` (신규) | default_enabled=false, actual_enabled=false; route 구간·Actor 배치·동일 World·20 요청·종점 조건 고정 |
| `src/autonomy/scenario_endpoint.py` (신규) | `load_prepared_endpoint`, `PreparedEndpoint.verify/proof`, `validate_binding/check_reply/require_offline`; 선택·소스·지도·좌표·소유권 검증 |
| `src/autonomy/adapters/scenario_endpoint_runtime.py` (신규) | `prepared_endpoint_sensors`, `create_prepared_endpoint_session`, `configure_xosc`, `EndpointActuation`, `EndpointTermination` |
| `src/autonomy/adapters/scenario_bridge.py` | 별도 `load_prepared_endpoint_bridge`; 기존 core의 명시적 prepared-route 선택만 확장 |
| `src/autonomy/m3_follow.py` | `SensorFollowControl.step` endpoint 선택 분기; 기존 Controller/PI/조향·endpoint_target 유지 |
| `src/autonomy/ros2_contract.py` | 별도 `autonomy.scenario.prepared_endpoint.v1` typed 요청/응답; route proof·source·시간·타입 검증. 기존 v1 분기 유지 |
| `src/autonomy/adapters/scenario_backend.py` | `ScenarioCoreEndpoint`의 core/route/schema 바인딩 및 기존 admission → core 한 번 호출 |
| `src/autonomy/adapters/scenario_dds.py` | `ScenarioDdsPeer.observe(endpoint=...)`; 기존 outstanding/consume/timeout 그대로 |
| `src/autonomy/adapters/scenario_session.py` | `ProposalLoop` 준비/요청/종료 연결; endpoint만 lead-ready 대신 명시적 범위 사용; 종료 후 센서·worker·deferred 정리 실패 veto |
| `src/autonomy/adapters/scenario_actuation.py` | 명시적 endpoint boundary에만 별도 유효성/종료 평가; 기존 FOLLOW/충돌/gap 보호 유지 |
| `src/autonomy/adapters/scenario_sensors.py` | `BorrowedSensorLease`에 동일 prepared route 선택; 기존 callback·추론·원본 기록 유지, 별도 Controller 생성 없이 경로 전달 |
| `src/autonomy/adapters/scenario_runtime.py` | `prepare_xosc` 실행 사본의 명시적 endpoint 선택. 원본 XOSC/기본 분기 불변 |
| `src/autonomy/adapters/scenario_diagnostic.py` | endpoint는 `require_offline`만 허용; actual 권한 추가 없음 |
| `src/autonomy/adapters/scenario_phase.py` | `terminal_stop`의 명시적 endpoint 정상 종료 사유만 추가. P0 `tick_returned`·기한·Abort 미수정 |
| `tests/test_scenario_prepared_endpoint.py` (신규) | 외부 대역 + 실제 codec/core/session/actuator 연결 및 부정 사례 25개 |

전체 변경은 [implementation.diff](implementation.diff)이며 HEAD 대비 누적 diff가 아닌 **이번 작업 시작 미커밋 원문 대비 diff**다. 바이트별 before/after는 [source-manifest.json](source-manifest.json).

## 종료·안전 계약

- 기존 M3 `EndpointCompletion.observe`를 그대로 호출한다. 센서와 GT 각각 종점 직접거리·경로잔여거리 ≤.5m, 속도 ≤.2m/s, .05s 연속성으로 1초(21표본) 유지, 정상 endpoint 속도0/stop_required/brake 조건을 요구한다.
- 정상 요청 시점 센서·GT를 같은 frame으로 묶어 보존하고, 그 명령의 **다음 frame readback 및 END ACK 이후에만** 해당 표본에 완료 시간을 부여한다. 평가용 GT는 core에 주입하지 않는다.
- timeout/Abort의 강제 full brake는 endpoint 성공이 아니다. 정상 terminal 제동도 별도 다음 frame 확인이 있어야 하며, 종료·정리 오류는 성공 후보를 무효화한다.
- `EndpointActuation.finish`는 센서/worker/Actor/World/SR/서버/포트 독립 결과를 모두 요구한다. 이번 외부 결과는 대역 attestations이며 실제 복원 PASS가 아니다. 자체 결과에도 actual NOT_RUN을 기록한다.
- 0.2초 정상/Abort, guard .05, 최초 Abort anchor, 단일 tick/Controller, 회복 tick 최대1, late/stale 거부 유지. P0의 native block 자체 취소 능력을 주장하지 않는다.
- 기존 출력의 일부 `follow_*` 파일/시간 필드는 호환을 위해 남아 있으나 최종 termination_mode=`prepared_route_endpoint`, reason=`ENDPOINT_STOP_CANDIDATE`, follow=`NOT_RUN`으로 구분한다. 기존 FOLLOW 성공을 이름만 바꾼 것이 아니다.

## 기본값과 범위

20/3.6 m/s는 새 명시적 경로의 자유주행 목표이며 기존 cap/endpoint cap이 우선한다. R75 10km/h 보호와 기존 실제 허가 범위는 유지했다. 역사 schema1/21km/h 판정, Controller PI, R84/R85 설정, 모델, 원본 XOSC는 바꾸지 않았다. TARGET_20_V2의 ≥25km/h caution 평가는 다음 P1B로 남겼다.
