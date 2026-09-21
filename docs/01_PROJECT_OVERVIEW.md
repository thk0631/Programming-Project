# 프로젝트 구조와 정보 경계

기준: **2026-09-21 / M2 완료**. 이 문서는 모듈 역할과 데이터 흐름을 설명한다. 개발 순서는 [타임라인](02_PROGRESS_TIMELINE.md), 단계·GT·closed-loop 표기는 [용어 사전](04_GLOSSARY.md)을 참고한다.

## Before — M1의 GT 기반 제어

M1은 CARLA Ground Truth(GT, 시뮬레이터 정답 상태) → EgoState → Route/Controller → Vehicle 경로였다. 센서 오차를 분리하고 제어 기반을 먼저 검증했다. 이 성과를 센서 인지 검증으로 소급해 부르지 않는다. [M1 결과](M1_FINAL_VALIDATION_2026-09-15.md)

## Current — Verified through M2

GNSS/IMU에서 계산한 EgoState가 실제 제어 입력이다. Closed-loop(폐루프)는 명령의 결과가 다음 센서 입력에 반영되는 구조다.

```mermaid
flowchart TD
    Vehicle[CARLA Vehicle] --> Sensors[CARLA GNSS + IMU]
    Sensors --> Adapter[Adapter: raw sensor 계약]
    Adapter --> Localization[Localization: 좌표 / yaw / 2D 속도]
    Localization --> Ego[Sensor-derived EgoState]
    Ego --> Gate[READY / INVALID / ABORT]
    Gate --> Route[정적 Route 투영 / MotionTarget 계산]
    Static[정적 지도 / Route] --> Route
    Route --> Controller[Controller]
    Controller --> Vehicle
    Vehicle --> GT[Ground Truth]
    GT --> Evaluation[독립 Evaluation / Log]
    Ego --> Evaluation
    GT -. 중단만 요청 .-> Supervisor[GT Supervisor]
    Supervisor -. 개입 시 ABORT .-> Vehicle
```

Route는 경로와 투영 결과를 제공한다. 실행 경로가 MotionTarget(속도·경로 관련 목표)을 구성해 Controller에 전달한다. Route 자체가 액추에이터 명령을 내리는 객체는 아니다.

| 모듈 | 맡는 일 | 현재 검증 경계 |
|---|---|---|
| Adapter | CARLA 센서와 내부 자료형 사이 변환·actor 관리 | 실제 GNSS/IMU 수집·정리 |
| Localization | 위치·속도·방향 추정 | 정적 지도 좌표 변환, GNSS 수평 차분속도, compass yaw |
| EgoState / readiness | 시각·frame·출처·유효성 전달 및 정상 제어 진입 판단 | 준비 전 출발 금지, READY 상실 후 중단 |
| Route / MotionTarget | 정적 경로와 목표 계산 | Town02 거의 직선 및 초기 편차 복구 |
| Controller | 조향·가속·제동 계산 | N0 무잡음 / N1 합성 잡음 조건의 실제 제어 |
| Evaluation | GT와 센서·실제 주행·종료 증거 평가 | 제어용 상태와 별도 경로 |

### 제어와 평가를 섞지 않는 규칙

| 경계 | 허용 | 금지 |
|---|---|---|
| Sensor → Localization | 원래 timestamp/frame, 측정값, 정적 지도·장착 정보 | 매 frame GT 위치로 보정, spawn 정답을 초기 추정값으로 주입 |
| EgoState → 정상 제어 | 현재 READY 센서 상태, 정적 Route·목표속도 | GT fallback, 과거 상태에 최신 frame을 붙여 재사용 |
| GT → 평가 | 실제 위치·속도·yaw·횡오차·종점·충돌 | 센서 제어의 projection hint나 종료 timer 갱신 |
| GT → 감독 | 위험 시 중단 요청 | 정상 운전이나 성공 종료를 대신 결정 |

GT는 **정상 제어 입력이 아닌 평가·로그와 중단 전용 감독용**이다. GT 접근이 전혀 없다는 뜻은 아니다. 감독 개입은 정상 자율주행 성공으로 기록하지 않는다.

Entry Gate는 실제 센서 제어 진입 전의 고정 기준이며 M2 완료 판정 자체가 아니다. 실행 중에는 READY(정상 상태 제공 가능) 이후 첫 INVALID(누락 등 계약 위반)가 같은 cycle의 ABORT로 이어진다. C6에서 GNSS packet 하나를 끊어 고정 안전제동과 실제 정지까지 확인했다. 모든 fault의 안전성까지 검증한 것은 아니다.

## Next — Planned in M3

```mermaid
flowchart LR
    S[Front RGB + Front/Left/Right/Rear Radar] -.-> P[Perception / Fusion]
    P -. 주변 관측 .-> W[WorldState]
    E[Sensor-derived EgoState] -. 자기 상태 .-> W
    R[Static lane map / Upcoming route maneuver] -.-> W
    W -.-> B[Behavior / maneuver permission]
    B -.-> T[Planned maneuver path / MotionTarget]
    T -.-> C[Existing Controller]
```

점선은 **실제 환경 센서 통합 미구현 계획**이다. RGB는 신호색/전방 객체 의미를, Radar는 거리/시선 방향 상대속도를 제공하는 역할로 나눈다. Fusion은 센서 간 측정을 연결하고 현재 차선 lead 및 좌/우 차선 nearest front/rear/alongside 관계를 정리한다. WorldState는 EgoState·관측·Route maneuver를 모으며 Behavior는 속도 제한과 maneuver 승인을 결정한다. 기존 순수 Python 규칙은 있지만 실제 주변 센서 연결·차선변경·회전은 구현되지 않았다.

2026-09-21 **Front RGB + Front/Left/Right/Rear Radar**를 사용자 승인 기본 방향으로 채택했다. Side RGB/LiDAR는 Shadow 근거가 필요할 때의 후보이며 센서 사양·모델·association·지연/gap 기준은 미정이다. M2는 Route + 목표속도 + Controller의 명시적 경로였으며 가짜 부재 관측을 만들지 않았다. M3도 미관측/연결 실패를 '빈 차선'으로 처리하지 않는다. Radar 반사점 거리/속도는 경로상 범퍼 간격/상대속도와 구분한다.

기존 Route는 정적 경로 투영이다. 인접 차선으로 이어지는 경로와 교차로 회전 궤적은 앞으로 설계·검증해야 하며, 같은 Controller를 재사용한다고 이 기능이 이미 존재하는 것은 아니다. Lane change는 회전 준비용 인접 1개 차선 이동, Turn은 교차로에서의 방향 전환이다. [계약·WorldState·Behavior·M3-A~G 설계](M3_SCOPE_MULTI_RADAR_2026-09-21.md)를 따른다.

**Route는 어디로 갈지, Scenario는 어떤 사건·조건을 시험할지** 정의한다. 동적 GT 객체 상태·미래 신호나 앞차 사건을 Behavior에 정답으로 주지 않는다. M4 ROS2 → OpenSCENARIO 방향은 유지하고 M5는 기능별 반복 정량평가와 최종 통합 Route 두 층으로 진행한다. 좌/우회전은 차선변경 안정화 이후의 Core 기능 검증, 단일 차선 roundabout은 Strong Goal(필수 아님)이다.

## 상세 증거가 필요할 때

- [M2 공식 완료 요약](M2_COMPLETE_2026-09-21.md): A/B/B2/C0~C6의 보고서와 실제 결과 연결
- [설계 결정 기록](DECISIONS.md): 면담 의견·프로젝트 결정·미정 후보 구분
- [현재 상태](03_CURRENT_STATUS.md): M2 완료 범위와 별도 Town04 완만한 곡선 실제1회 PASS
- [타임라인](02_PROGRESS_TIMELINE.md): 최초 FAIL, recovery, session incident, 재감사 이력

GitHub에는 curve 코드·검증 보고서·경량 근거를 보존하며 대용량 원본 PNG/JSONL은 로컬에 있다. [Curve checkpoint](CURVE_CHECKPOINT_2026-09-21.md)는 최초 차단과 실제1회 PASS를 구분한다.
