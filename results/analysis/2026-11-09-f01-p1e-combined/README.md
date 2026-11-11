# F01 보행자 정지 + P1E 이동 선행차 복합 대응 — 2026-11-09

**F01_P1E_COMBINED_OFFICIAL_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 최신 미커밋 F01 완료판에서 기존 선행차 관측·`MovingLeadHold`와 `PedestrianStopHold`를 같은 Ego·정상 요청·원격 코어·단일 Controller에 연결했다. 공식 센서 생성부터 위험 정지 유지, 적용/readback/END ACK, 정상 종료 제동 및 소유 리소스 정리까지 운영 코드로 통과했다.

## 적용 범위와 계약

기존 F01 wire는 `selection: None`을 강제하므로 의미를 변경하지 않고 **`autonomy.scenario.pedestrian_moving_lead.v1` / `ScenarioPedestrianLeadRequest`**를 추가했다. 필드는 기존 F01과 같으며 `selection`만 기존 `LeadSelection` 타입으로 필수화한다. 기존 선택 문서 `vehicle_config.f01`에 `lead_policy: moving_lead_hold_v1`을 명시하고 기존 F01/전체 계획 SHA에 포함한다. factory·peer·독립 core 복원·actuator가 같은 선택을 검사한다. 기본 비활성, `actual_enabled=false` 제한을 유지한다.

기존 P1E의 직선 P10 거리/방사 상대속도 의미를 재사용한다. 여러 회전의 합이0인 경로를 직선으로 오인하지 않도록 구간별 방향을 확인하고, 기존 `straight_lead_guard`와 곡률/목적지 속도 상한도 유지한다. **곡선에서의 선행차 추종을 새로 허용한 기능은 아니다.** 미검증 곡선 선택은 `F01_LEAD_STRAIGHT_ROUTE_ONLY` 등 기존/명시 검사로 차단한다.

운영 연결은 다음과 같다.

1. `prepared_endpoint_sensors` → `BorrowedSensorLease`: 기존 GNSS/IMU/RGB/Radar 4개 공식 생성·부모·World/session 결속 및 실제 운영 콜백.
2. `FrontPipeline`: 기존 RGB 차량 후보/Radar 연관·`select_lead`, 원본 person 분류/`ConflictObservationAdapter`를 함께 실행한다. 복합 선택에서만 목적지 경로가 버리던 `LeadSelection`을 유지한다.
3. `ScenarioSession` → `ScenarioDdsPeer` → strict codec → 독립 계획을 복원한 `ScenarioCoreEndpoint`: 같은 요청에 두 관측을 담고, 각각의 출처·유효성·시간/프레임·센서 결속을 검사한다. 두 관측의 원래 RGB/Radar origins/frame/time도 일치해야 한다. stride2 재사용은 원래 프레임 그대로이며 새 관측으로 승격하지 않는다. 선행차 .25초/F01 .1초 기준을 완화하지 않는다.
4. `ScenarioCoreBridge` → `SensorFollowControl`: 기존 선행차 거리/상대속도·신호·곡률·목적지 최소 속도를 계산하고, 기존 `MovingLeadHold`의 fresh departure 판단 뒤 기존 `PedestrianStopHold`를 적용한다. 최종 `Controller.step`은 요청당1회다.
5. 응답 검사에서 기존 `decide`를 상태 없이 재사용해 선행차 상한을 독립 확인한다. 이는 검증 함수이며 또 다른 Controller/상태 소유자/중재기가 아니다. F01 증명·경로·신호·곡률 검사도 유지한다.
6. peer consume → 기존 SR 소유 `EndpointActuation.step`의 적용 → 다음 World frame readback·END ACK → 위험 정지의 센서/평가용 GT 속도≤0.2m/s 연속1초 확인 → `PEDESTRIAN_STOP_HELD` 정상 종료 → 최종 제동 readback → 기존 close/정리.

복합 코어 안의 `moving_lead_hold`와 `pedestrian_owner`는 서로 다른 정책의 소유자이며 각각1개다. peer에 복제된 복합 판단 상태를 추가하지 않았다. 기존 SR의 F01 held 기록은 정지 해제 응답을 거부하는 검증용이다. 새 ROS2 노드, Controller, 실행기, 직접 제어 경로는 없다.

## 최종 공식 종단 결과

| 항목 | 복합 F01+P1E | F01 단독 영향 회귀 | P1E 단독 영향 회귀 |
|---|---:|---:|---:|
| 정상 요청 / Controller.step | 38 / 38 | 27 / 27 | 214 / 214 |
| 정상 적용 / 다음 프레임 readback | 38 / 38 | 27 / 27 | 214 / 214 |
| ACK | 114 | 81 | 642 |
| Controller 인스턴스 | 1 | 1 | 기존 단일 Controller |
| 정상 종료 | PEDESTRIAN_STOP_HELD | PEDESTRIAN_STOP_HELD | MOVING_LEAD_COMPLETE |
| 실제 CARLA/DDS | NOT_RUN | NOT_RUN | NOT_RUN |

복합 최종 원본은 [final-07 결과](final-07/binding-evidence/combined-complete.json), [운영 raw 기록](final-07/p1d-flow/offline-combined-complete-world-17/), 정리 기록 `cleanup.json`이다. 회귀는 [checks-05](checks-05/summary.json)의 해당 검사만 실행했다. P1D LEFT/RIGHT 공식 factory→첫 원격 요청도 PASS다. 이번에 P1A/P1C/P1D 전체 주행이나 기존 전체 검사를 반복하지 않았다.

- **A — 선행차만 존재:** 복합 흐름에서 UNKNOWN 보행자 관측을 유지하면서 선행차 이동→감속→정지→새 센서 관측 재출발을 확인했다. target은 약3.3338→0.6671→0→1.0005m/s, 첫 `MovingLeadHold.departures=1`. 기존 P1E 단독214주기/ACK642도 동일하게 정상 종료했다.
- **B — 추종 중 보행자 등장:** 합성 Ego 속도 약0.5m/s에서 car/person의 서로 겹치지 않는 RGB 상자와 별도 Radar 반사점으로 person 위험을 생성했다. 운영 관측 생산기를 거쳐 target0·throttle0/brake1 및 다음 frame readback을 확인했다. GT나 실제 Actor ID로 person을 인식하지 않았다.
- **C — F01 이후 선행차 재출발:** person 위험 뒤 선행차를 다시 정지 관측으로 바꿨다가 fresh 이동 관측으로 전환했다. 선행차 정책의 두 번째 출발(`departures=2`)은 허용되지만 F01 held는 유지되어 최종 명령은 계속 throttle0/brake1이다. person 소실/UNKNOWN, RED→GREEN도 이를 해제하지 않았다.
- 정지 관측 시작1.95s부터 정상 명령 관측2.95s까지1.00초, 최종 제동 다음 frame 확인3.05s까지1.10초다. 정상 적용frame22~59, 최종 제동frame60→61이다. **합성 속도 정지 관측**과 **최종 full-brake 명령 확인**은 구분한다.
- 센서4개 및 충돌 센서 등 소유 리소스를 기존 close로 정리하고 worker stop1회를 확인했다. borrowed Ego/monitor는 외부 소유이므로 보존한다. 외부 실제 서버/프로세스/World 원복 PASS는 주장하지 않는다.

F01 UNKNOWN은 자유공간 허가가 아니다. 위험영역에 접근하기 전 허용된 범위에서만 선행차 추종을 하며, 관측이 불명확한 위험영역을 통과시키는 변경은 하지 않았다. A의 정상 추종 보존을 무관측 전 구간 자유주행으로 해석하지 않는다.

## 오류 검증과 최초 실패

고유 **10개 최종 PASS**, 총 **15회 실행 = 12 PASS + 3 FAIL**. 초기 실패 원본과 당시 소스 manifest를 모두 보존했다. [검사 색인](verification-index.json)에 각 검사 최종 결과·실행 경로를 기록한다.

| 검증 | 결과 |
|---|---|
| 부모/World/session/type/source 불일치, stale·중복 frame | 정상 core 진입/추가 가속 차단, 실패 제동 및 재개 금지 |
| DDS 응답 누락·0.201초 지연 | 추가 consume/정상 적용0, 기존 fault 경로 유지 |
| readback 누락·불일치 | 해당 readback/END ACK 미인정, 재개 차단 |
| 서로 다른 원래 관측 프레임 혼합 | strict 검사 거부; 실제 wire 주입에서 `F01_LEAD_OBSERVATION_MIX`, 추가 Controller/적용0, 최종 실패 제동 readback 확인 |
| 선행차 상한보다 큰 응답 | `F01_LEAD_TARGET_CAP`; 계산된 응답을 consume/적용하지 않고 실패 제동 readback 확인 |
| 중복 원격 요청/코어 소유 | 추가 step 금지, 같은 core의 중복 endpoint 소유 거부, 실행 중 정책/Controller 객체 유지 |
| 구 F01 schema로 복합 요청 오표기 | 거부; 구 계약을 조용히 확장하지 않음 |
| 곡선에 P1E 거리 의미 적용 | 명시 선택에서 거부; 기존 곡률·직선 검증 유지 |

`flow-01`/`flow-02`는 공통 지도 경로가 기존 `MAP_ROUTE_LEAD_UNSUPPORTED`로 선행차를 차단하는 연결 결함이다. 두 번째 실행은 운영 함수의 예외 추적을 추가해 같은 실패의 원인을 확인했다. 복합 선택/직선 조건에만 입력을 허용했다. `flow-03`에서는 기존 목적지 응답의 observation_age=0 규칙이 원래 프레임을 유지하는 선행차 관측과 충돌했다. 새 복합 schema만 실제 lead stamp를 기준으로 검사하도록 수정했다. 기한·freshness를 완화하거나 관측을 현재 프레임으로 재표기하지 않았다.

`flow-04`에서 정상 연결, `checks-05`에서 복합 오류와 기존 F01/P1E/P1D 회귀, `wire-06`에서 실제 직렬화 경계 오류 주입, `final-07`에서 움직이는 Ego의 위험 정지 및 F01 이후 선행차의 두 번째 재출발을 강화해 검증했다. 마지막 단계에서는 운영 코드를 변경하지 않았으며 관련 정상 검사1개만 다시 실행했다.

## 보존·한계·작업 종료

- 시작574개 운영/설정/검사/스크립트 중10개 운영 연결 파일만 수정,564개 바이트 보존. 새 파일은 집중검사 `tests/test_f01_p1e_combined.py`다. 기존 `PedestrianStopHold`, `MovingLeadHold`, Behavior, Controller, Phase/최종 제동, F01/P1E 기존 검사 원문은 보존한다. [보존 결과](preservation.json), [이번 변경 diff](implementation.diff).
- 정상/Abort0.2초·guard0.05초, 단일 World tick/최종 적용, 충돌·차체·2m 감독 및 목표20km/h 정책 유지. 별도 정속 튜닝0.
- 기존 저장 Town02 지도와 기존 공식 합성 fixture를 사용했다. RGB pixels/검출 backend/Radar 반사점/궤적/속도/World/Actor/시계/ROS API Bus는 대역이다. 독립 peer/core 객체와 계획 복원·strict JSON 왕복은 실행했지만 실제 OS 프로세스·DDS 지연·CARLA 물리 폐루프 검증은 아니다. 실제 person 검출 정확도·가림/오식별률·실제 주행 성능은 **미검증**이다.
- 자동 보행자 재출발, 곡선 선행차 추종, 실제 활성화, R85·35km/h, monitor 재조사를 하지 않았다. 원래 LEFT s5 BLOCKED와 RIGHT465 관측 결손, 과거 실제 실패/성공을 그대로 보존한다.
- 실제 CARLA/WSL/ROS2 DDS/UAC, 실제시험 준비·승인·Run 생성, Git add/commit/push0. `offline-*` 식별자는 테스트 fixture이며 실제시험 Run이 아니다. 외부 자원 실행 guard의 차단 시도 기록은 모두0이다.

이번 복합 기능의 공식 오프라인 연결은 완료했다. **전체 M4는 미완료**이며 실제 CARLA·DDS 성공과 구분한다. README·최신 HANDOFF/상태 문서를 갱신하고 이번 작업을 종료한다. 다른 기능을 자동으로 시작하지 않는다.
