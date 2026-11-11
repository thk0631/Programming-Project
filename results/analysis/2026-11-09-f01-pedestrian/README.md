# F01 보행자 정지 정책 — 부분 구현

**F01_POLICY_PARTIAL / OFFICIAL_E2E_NOT_COMPLETE / ACTUAL_NOT_RUN. 전체 M4 미완료.**

요청한 공식 생성→callback→관측→DDS/ScenarioCoreBridge→제어 적용/readback→종료/정리의 단일 흐름은 아직 완료하지 못했다. 아래 8개 PASS를 이 전체 흐름의 성공으로 읽으면 안 된다. 자료 부족 때문에 사용자에게 파일을 요구하는 단계가 아니라 운영 연결 구현이 남은 상태다.

## 구현

- `src/autonomy/pedestrian_stop.py:PedestrianStopHold`: 기존 route_conflict_entry·ConflictPacket 검증을 재사용한 명시적 정지 유지 정책. 고정 위험영역 전에는 정지 경계까지 제동 가능한 속도로 접근하며 UNKNOWN을 자유공간이나 진입 허가로 바꾸지 않는다. person/Radar 위험·stale·정지 경계 접근 시 유지 상태를 고정한다. 이탈이나 새로운 빈 관측으로 해제하는 API는 없다.
- `m3_conflict_core.py`: 명시적 pedestrian_stop_hold opt-in에서 기존 목표속도/신호/lead/종점 제약 뒤에 위 정책을 적용하고 기존 Controller.step을 정확히 한 번 호출한다. 기본 경로는 변경하지 않았다. 같은 pedestrian 상태 소유자 중복은 거부한다. 새로운 Controller/노드/실행기는 없다.
- 기존 ConflictObservationAdapter의 raw person 분류와 RGB/Radar 표면점 결합을 사용한다. Actor ID·GT·추정한 객체 크기/속도를 인식 근거로 주입하지 않는다. 해당 생산기는 UNKNOWN을 CLEAR로 만들지 않는다.
- 기존 PedestrianYield는 추적·자유공간 확인 후 자동 해제 가능한 정책이다. 이번 stop-only 범위에서는 그 해제 경로를 활성화하지 않고 기존 경로/신호/lead 계산과 surface 증거를 재사용했다.

## 확인한 범위

`tests/test_pedestrian_stop_hold.py`: 실제 운영 관측 생산기→ConflictPacket 생성→기존 strict DDS 직렬화/역직렬화→정지 정책→ConflictCore의 단일 Controller를 호출한다. 모든 영상 검출 결과·Radar·측위 입력은 합성이다. 공식 sensor factory/callback, ScenarioCoreBridge, 원격 peer/core 왕복, apply/readback은 이 신규 검사에 포함되지 않는다.

- 위험 출현 전 제한 접근, person 위험 시 목표0/full brake, 22후속 관측 소실 표본에서 정지 유지. 처방 속도이며 물리 감속/정지 성능 증거가 아니다.
- suitcase는 person으로 강제 변환하지 않고 UNKNOWN. 위험 경계에서는 정지한다.
- packet 누락·World 불일치·중복 호출은 오류 및 상태 고정, stale은 정지 유지. 신규 정책 오류 이후 실제 SR Abort 제동까지 연결한 검사는 미완료다.
- 신호 RED/lead/종점 제약의 정지 요구를 완화하지 않는다. 이것은 동일 도메인 core 수준의 결합이며 P1A/P1C/P1D/P1E 원격 통합 성공이 아니다.
- 영향 회귀: 기존 ConflictCore 비활성 경로의 Controller 상태/출력 동일, 기존 person conflict codec의 원격 정지 단일 step, P1D 양방향 공식 첫 요청, P1A/P1E 공식 첫 요청 PASS. P1C 전체 회귀는 미실행이며 해당 소스는 수정하지 않았다.

고유8 최종PASS, 메서드9회. `focused-01`은7PASS+1ERROR(exit1): 새 검사에서 inputs의 반환값 개수를 잘못 읽은 fixture 오류. 해당 검사만 수정해 `focused-02` 1PASS(exit0). 최초 로그를 보존했다. [첫 로그](focused-01/unittest.log), [수정 후](focused-02/unittest.log), [검사 판정](test-summary.json), [보존](preservation.json).

## 미완료 연결과 다음 최소 작업

현재 새 정책은 **ConflictCore에만 연결**되어 있다. 실제 운영 ScenarioCoreBridge와 sensor factory의 opt-in에는 연결하지 않았다. 기존 `conflict_stop_diagnostic_v1`은 처음부터 정지만 허용하는 계약이며, 이를 정상 접근용으로 조용히 재사용하지 않았다. endpoint/signal/turn 요청도 conflict 동시 입력을 거부한다.

다음은 하나의 명시적 F01 선택 계약으로 sensor factory의 기존 ConflictObservationAdapter를 활성화하고 같은 선택을 peer/core가 검증하도록 연결하는 작업이다. ScenarioCoreBridge의 단일 Controller 앞에 새 유지 정책을 적용하고, 기존 strict reply/actuator가 제한 접근과 정지를 독립 검증해야 한다. 이후 공식 센서→정상 접근→위험 정지→관측 소실 유지→readback/정리 종단검증이 필요하다. 정책 클래스만 연결한 현재 상태에서 F01 완료나 실제시험 준비를 선언할 수 없다.

실제 보행자 영상 재처리/인식 정확도·실제 CARLA 주행·물리 정지·DDS 지연 모두 NOT_RUN. 저장 실제 보행자 자료의 존재 여부도 이번 작업에서 확정하지 않았다.

최신 monitor 정책·LEFT s5 BLOCKED·RIGHT465 결손은 보존했다. 같은 차로 재탐색0. 기존 정상/Abort0.2초·guard0.05초, ROS2/SR/공식 factory/단일 tick·제어 적용 소스는 수정하지 않았다. 새 실제 Run/승인/준비, CARLA 서버/WSL/DDS/UAC, Git add/commit/push, 보류 R85/35kmh 재개 모두0. 다음 기능을 자동 시작하지 않는다.
