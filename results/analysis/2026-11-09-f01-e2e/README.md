# F01 공식 센서·원격 제어 종단 연결 — 2026-11-09

**F01_OFFICIAL_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 최신 미커밋 작업트리의 기존 `PedestrianStopHold`를 재사용했다. 공식 센서 생성부터 제한 접근, person 위험 정지, 관측 소실·모호한 분류 후 정지 유지, 다음 프레임 명령 확인, 정상 종료 제동 및 소유 센서 정리까지 실제 운영 코드를 하나의 흐름으로 통과했다. 외부 입력·World·통신은 합성이므로 실제 인식 정확도나 CARLA 물리 주행 PASS가 아니다.

직전 [정책 수준 8개 PASS/부분 구현](../2026-11-09-f01-pedestrian/README.md)은 당시 판정 그대로 보존한다. 이번 근거와 합쳐 과거 부분 구현을 소급하여 완료로 바꾸지 않는다.

## 적용 계약과 소유권

- 기존 공통 지도 경로 선택의 `vehicle_config.f01`에 `profile=pedestrian_stop_hold_v1`, 정적 `zone`, `front_m`, `half_width_m`, `max_age_s=0.1`, 이 내용의 `sha256`을 명시한다. 기존 계획·설정 해시에 포함하고 독립 core에서 같은 선택을 복원한다. `actual_enabled=false`만 허용한다.
- 별도 명시 wire 버전 `autonomy.scenario.pedestrian_stop.v1` / `ScenarioPedestrianRequest`에 기존 경로·회전·신호 입력과 `ConflictPacket`을 함께 전달한다. 구 schema와 `conflict_stop_diagnostic_v1`의 의미는 변경하지 않았다.
- `ScenarioCoreBridge.pedestrian_owner`만 정지 정책을 소유한다. 기존 `follow.controller` 하나를 사용한다. SR의 `pedestrian_held`는 수신된 정지 요구의 해제를 거부하는 검증 기록이며 위험 판단이나 Controller를 새로 실행하지 않는다.
- 정상/Abort 0.2초, guard 0.05초, 기존 SR 단일 tick/최종 적용, 충돌·차체·2m 감독을 유지했다. 목표20km/h 정책과 더 낮은 경로·신호·보행자 제약을 유지하며 정속 튜닝은 하지 않았다.

## 실제 운영 호출 흐름

1. `prepared_endpoint_sensors` → `BorrowedSensorLease`: 공식 GNSS/IMU/RGB/Radar 생성, 부모·World/session·논리/실제 카메라 결속.
2. 기존 콜백 → `SensorEgoProvider` 및 front collector: 측위와 RGB/Radar raw 입력 수집. 기존 person 분류/융합·`ConflictObservationAdapter`로 위험 관측 생성. GT나 actor 위치를 person 인식 입력으로 사용하지 않는다.
3. `ScenarioDdsPeer.observe` → strict encode/decode → 독립 `ScenarioCoreEndpoint` → `ScenarioCoreBridge.observe`: packet binding·출처·frame/time·현재 측위 lineage·설정 검증 후 재사용한 `PedestrianStopHold.constrain`을 기존 목표속도에 최소 제약으로 적용.
4. 기존 `FollowCore` → 단일 `Controller.step`: 최종 명령 계산. 기존 signal/endpoint/curve 목표 계산 후 F01 제약을 적용한다.
5. 응답 strict 검사 → peer consume → `ScenarioSession` → 기존 `EndpointActuation.step`: 선택 설정/위험영역/경로 거리 증명 검사 및 정지 해제 거부 후 기존 SR 소유 적용.
6. 다음 SR frame `confirm_previous` 및 END ACK 이후에만 정상 주기/정지 관측을 인정. 위험을 실제로 관측한 이력, 센서·평가용 GT 속도 각각≤0.2m/s, target stop/full-brake, 연속≥1초를 모두 요구한다. UNKNOWN만으로 F01 위험 정지 성공을 만들지 않는다.
7. `EndpointTermination` → `PEDESTRIAN_STOP_HELD` → 기존 Phase/Session 최종 제동 → 다음 frame readback → `loop.close`/센서·peer·core·borrowed World 정리. borrowed Ego/monitor 소유권을 침범하지 않는다.

## 검증 결과

고유 **11개 최종 PASS**, 총 **14회 실행(13 PASS / 1 FAIL)**. 실패 원본과 각 실행 소스 해시는 보존했다. 전체 검사 재실행이나 과거 자료 전수 해시는 하지 않았다.

| 범위 | 최종 근거 | 결과 |
|---|---|---|
| F01 공식 정상 종단 | `final-04/binding-evidence/f01-complete.json` 및 같은 실행 raw 로그 | 정상 요청/Controller/적용/readback 각각27, Controller 인스턴스1, ACK81 |
| 위험 전 제한 접근 | GNSS/IMU 측위, fresh RGB GREEN2, UNKNOWN 경계 접근 cap | throttle>0; 위험을 안전한 자유공간으로 처리하지 않음 |
| person 위험·소실·모호 분류·신호 전환 | `final-04/p1d-flow/offline-f01-complete-world-17/` | person+Radar 위험 후 target0·throttle0/brake1, RED→GREEN·관측 소실 이후에도 유지 |
| 정지와 최종 제동의 구분 | 같은 실행의 commands/actuation/termination | 합성 속도0 정지 유지 후 종료, 관측 시작~최종 확인1.10초; 최종 제동 frame49→50 확인은 별도 |
| 잘못된 부모/World/session/type/source, stale·중복 frame | `flow-02` F01 실패 경로 검사 | core 진입/추가 가속 차단, 기존 실패 제동 및 재개 금지 |
| 같은 숫자 ID의 과거 World/session 패킷 | `flow-02` | 이전 관측 거부 |
| DDS 응답 누락·0.201초 지연 | `flow-02` | 추가 consume/정상 적용 차단, fault·종료 및 재개 금지 |
| readback 누락·불일치 | `flow-02` | 해당 정상 확인/ACK 미인정, 실패 제동 |
| 중복 원격 요청·정지 해제 응답 | `final-04` | 중복 Controller step 금지, held→false 명령 적용 거부 |
| 소유 리소스 정리 | `final-04/.../cleanup.json` 및 테스트 | 4개 센서 정리 오류0, worker stop1, borrowed Ego/monitor 보존 |

운영 코드를 성공 대역으로 대체하지 않았다. 테스트는 기존 `test_p1d_sensor_flow.Rig`를 재사용하고 독립 core 계획 복원/실제 strict JSON codec을 거친다. external World/Actor·시계·Bus·detector backend 출력과 RGB/Radar 원시 관측은 합성이다. 차량 이동·속도는 합성 궤적으로 제공하므로 제동 명령에 대한 CARLA 물리 감속 성능이나 실시간 DDS 성능을 검증하지 않는다. raw 기록의 기존 `CURRENT_CARLA_RGB`, `EXERCISED` 등 내부 필드도 이 대역 실행을 실제시험으로 바꾸지 않는다.

## 발견·수정한 연결 결함과 영향 회귀

`flow-01`은 기존 목적지 종료 명칭을 사용한 연결 확인이었다. F01 전용 종료를 명시한 `flow-02`에서 공통 Session/Phase/Actuation이 이를 정상 종료로 인정하지 않아 **1 FAIL**이 발생했다. 세 경계의 종료 허용 조건에 F01 정지 완료를 추가하고 `flow-03`, `final-04`에서 다시 통과했다. 기존 기한 검사와 tick 함수는 수정하지 않았다. 실패를 삭제하거나 PASS로 덮어쓰지 않았다.

| 기존 기능 | 필요한 영향 회귀만 실행한 결과 |
|---|---|
| P1A | 공식 전체 목적지 흐름420요청/ACK1260, 종점0.20m앞·정지1초·정리 PASS |
| P1C | 다른 runtime 센서 ID와 정적 계획 결속/콜백 회귀 PASS |
| P1D | LEFT/RIGHT 공식 factory→첫 원격 요청 PASS; 이번에 전체 회전 반복하지 않음 |
| P1E | 공식 factory→첫 원격 요청 PASS; 이번에 전체 이동 선행차 반복하지 않음 |
| 구 conflict 진단 | 차량/person strict 왕복 및 단일 step 회귀 PASS; 정상 접근 프로필로 전환하지 않음 |

실행별 [flow-01](flow-01/summary.json), [flow-02](flow-02/summary.json), [flow-03](flow-03/summary.json), [final-04](final-04/summary.json)의 명령·결과·로그를 사용한다. 실행 guard의 외부 자원 접근 시도 기록은 모두 빈 목록이다. `run_offline_checks.py`는 기존 검사 실행기를 재사용한 오프라인 검사 보조물이며 실제시험 launcher/승인/Run 준비물이 아니다.

## 보존과 남은 결손

- 시작점572개 운영/설정/검사/스크립트 중10개 연결 파일 수정,562개 바이트 보존. 새 운영 모듈 `src/autonomy/scenario_pedestrian.py`와 집중검사 `tests/test_f01_official_flow.py` 추가. 재사용 정책·ConflictCore·Controller·기존 검사 원문은 보존한다. 상세는 `preservation.json`, `implementation.diff`.
- 이번 공식 F01 경로는 기존 저장 Town02 canonical STRAIGHT 경로와 합성 신호/위험영역을 사용했다. 새 GRP 생성 성공, 원래 LEFT s5 monitor 결손 해결, RIGHT465 관측 보완으로 세지 않는다.
- 실제 보행자가 촬영된 확인 가능한 관측 원본은 이번 종단 근거에 없다. 실제 person 검출 정확도·가림/오식별·Radar 연관·CARLA 물리 감속·실제 DDS 지연/정리·현재 Actor 재결속은 미검증이다.
- 경로/신호/목적지와 F01 제약은 이번 공식 흐름에서 결합했다. 이동 선행차 입력과 F01을 동시에 담는 공식 원격 흐름은 아직 없다. 기존 정책 수준의 최소 목표 합성과 P1E 회귀를 그 결합 종단 PASS로 승격하지 않는다.
- 자동 재출발은 구현하지 않았다. 자유공간/이탈 근거 없이 안전하다고 판단하지 않는다. 원래 LEFT s5 BLOCKED, RIGHT465 관측 부족, 과거 실제 실패·성공, R85/35kmh 보류 및 M4 미완료를 유지한다.
- 실제 CARLA 서버/WSL/ROS2 DDS/UAC, 실제시험 준비·Run·승인 생성, Git add/commit/push는 0회다. 코드와 증거에 있는 `offline-*`는 합성 fixture 식별자다.

다음 단일 개발 후보: **기존 이동 선행차 제약을 F01 선택 계약에 함께 전달하고 신호·선행차·보행자 정지 요구의 결합을 오프라인으로 검증하기**. 이번에는 시작하지 않았으며 별도 후속 지시를 따른다.
