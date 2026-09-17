# 프로젝트 구조와 정보 경계

기준: 2026-09-17 / M2-C3. 실선은 현재 경로, 점선은 확장 계획 또는 별도 감독 경계다. 코드가 존재하는 것과 실제로 검증한 것을 구분한다.

## 현재 실제 검증된 센서 폐루프

```mermaid
flowchart TD
    Vehicle[CARLA Vehicle] --> Sensors[CARLA GNSS + IMU]
    Sensors --> Adapter[Adapter: raw sensor 계약]
    Adapter --> Localization[Localization: 좌표·yaw·2D 속도]
    Localization --> Ego[Sensor-derived EgoState]
    Ego --> Gate[READY / INVALID / ABORT]
    Gate --> Route[고정 Route 투영·목표 계산]
    Static[정적 지도·기존 Route] --> Route
    Route --> Controller[기존 Controller]
    Controller --> Vehicle
    Vehicle --> GT[Ground Truth]
    GT --> Evaluation[독립 Evaluation / Log]
    Ego --> Evaluation
    GT -. 중단만 가능 .-> Supervisor[GT Supervisor]
    Supervisor -. 개입 시 ABORT .-> Vehicle
```

개념적으로 `GNSS/IMU → Localization → EgoState → Route → Controller → Vehicle`이다. 실제로 Route는 지오메트리와 투영 결과를 제공하고, 실행 경로가 속도 목표(MotionTarget)를 계산하여 기존 Controller에 전달한다. Route 자체가 차량을 구동하는 객체는 아니다.

| 경계 | 허용되는 정보 | 금지되는 혼입 |
|---|---|---|
| Sensor → Localization | GNSS/IMU 측정, 원래 timestamp/frame, 정적 georeference·장착 정보 | 매 frame GT 위치를 넣어 보정 |
| EgoState → 정상 제어 | 현재 유효 센서 추정 위치·속도·yaw, 정적 Route·목표속도 | GT fallback, 이전 상태를 최신 frame으로 위장 |
| GT → 평가 | 실제 위치·속도·yaw·횡오차·종점·충돌 | Sensor 제어용 projection hint/timer를 갱신 |
| GT → 감독 | 위험을 감지하면 중단 요청 | 정상 주행이나 성공 종료를 대신 결정 |

GT의 기본 역할은 **Evaluation only — 정상 판단·제어 입력이 아님**이다. 다만 현재 실제 코드에는 독립 ABORT 감독도 있다. 이를 숨기고 “GT 접근이 전혀 없다”고 설명하면 안 된다. supervisor가 개입한 실행은 자율주행 성공으로 기록하지 않는다.

초기 센서 준비 전에는 출발하지 않는다. READY 이후 첫 INVALID는 ABORT 요청으로 이어지며 마지막 정상 EgoState를 재사용하지 않는다. 이는 첫 센서 폐루프용 보수적인 시험 정책이며 완성된 실차 안전 기능이 아니다.

## 확장할 목표 구조 — M3 이후 계획

```mermaid
flowchart LR
    S[Camera / LiDAR 후보] -.-> P[Perception]
    P -. 주변 관측 .-> W[WorldState]
    E[Sensor-derived EgoState] -. 자기 상태 .-> W
    W -.-> B[Behavior / Decision]
    B -.-> T[MotionTarget]
    T -.-> C[Controller]
```

Camera/LiDAR의 구체 조합과 인지 알고리즘은 아직 확정하지 않았다. M3의 목표는 센서 기반 신호·전방 차량 대응이다. 기존 WorldState/Behavior/MotionTarget 구조를 활용할 계획이며, 현재 M2는 이를 우회하는 명시적인 제한 시험 경로다. “빈 도로이므로 센서가 앞차 없음·신호 없음을 관측했다”는 가짜 관측을 만들지 않는다.

**Route와 Scenario:** Route는 어디로 갈지 정의한다. Scenario는 신호·앞차·초기 편차·기상 등 조건과 사건을 정의한다. 미래 시나리오 정보를 Behavior에 정답처럼 주지 않는다. 동일 코드에 서로 다른 조건을 적용하는 것이 평가 목표다.

## 다음 통합 단계

- M4: ROS2 통신 모듈화 후 OpenSCENARIO/ScenarioRunner 통합. 현재 실제 통합 미검증.
- M5: 반복·조건 변화·실패 분석·재현 절차·최종 자료 정리. 기록은 이미 진행 중이며 M5 전체 완료가 아니다.
- Stretch: ODD 감시·Takeover·Fallback. 기본 목표 이후의 선택 확장이다. Autoware는 핵심 범위에서 제외했다.

## 안내와 상세 증거를 연결하는 지도

| 알고 싶은 것 | GitHub에 포함된 상세 문서 |
|---|---|
| GT 기반 M1이 무엇을 검증했나 | [M1 최종 검증](M1_FINAL_VALIDATION_2026-09-15.md) |
| 면담 후 왜 Sensor-first가 되었나 | [결정 기록](DECISIONS.md), [9/16 로드맵](ROADMAP_SENSOR_FIRST_2026-09-16.md) |
| 센서 계약·좌표·기본 추정 | [M2-A](M2_A_OFFLINE_2026-09-16.md) |
| 실제 센서와 GT의 Shadow 비교 | [M2-B](M2_B_SHADOW_2026-09-16.md) |
| 합성 잡음·독립 holdout·Gate | [M2-B2](M2_B2_ROBUSTNESS_2026-09-17.md) |
| 2D 속도·입력 이상 중단 준비 | [M2-C0](M2_C0_READINESS_2026-09-17.md) |
| 최초 C1 실패와 후속 복구 | [Recovery 누적 기록](M2_C1_RECOVERY_2026-09-17.md) |
| retry01 수치 비교와 0.95초 문제 | [판정 의미 보완](M2_C1_VALIDATION_SEMANTICS_2026-09-17.md) |
| 센서/GT 독립 1초 정지 적용 | [Elapsed-time 통합](M2_C1_STOP_DURATION_INTEGRATION_2026-09-17.md) |
| retry02 최초 완전 PASS와 정상 반복 | [C2 보고서](M2_C2_N0_REPEATED_VALIDATION_2026-09-17.md), [C2 요약](M2_C2_N0_SUMMARY_2026-09-17.json) |
| 양쪽 초기 편차 복구 | [C3 보고서](M2_C3_N0_OFFSET_VALIDATION_2026-09-17.md), [C3 요약](M2_C3_N0_SUMMARY_2026-09-17.json) |

상세 문서는 작성 당시 상태와 후속 기록을 누적한 자료다. 맨 위의 오래된 NOT_RUN/FAIL 문구만으로 현재를 판단하지 말고, 날짜·후속 절과 [현재 상태](03_CURRENT_STATUS.md)를 함께 읽는다. GitHub에는 경량 보고서를, 전체 PNG/JSONL/실행 manifest는 로컬 `results/`에 보존한다. 신규 clone에 원본이 자동 포함되지 않는다. 로컬 전용 C1 최초/개별 retry 보고서도 이번 팀 안내 commit에 임의 포함하지 않았다.
