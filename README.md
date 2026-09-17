# CARLA 기반 모듈형 자율주행 프로젝트

**센서 입력에서 자기 상태와 주변 상황을 추정하고, 직접 구현한 판단·제어를 반복 가능한 CARLA 시나리오에서 정량 평가하는 프로젝트입니다.**

## 현재 목표와 milestone

현재 M2의 목표는 GNSS+IMU로 구성한 EgoState(자기 차량 상태)를 이용한 제한 경로 폐루프 검증입니다. 이후 센서 기반 신호·전방 차량 대응, ROS2와 OpenSCENARIO 통합을 계획합니다.

**2026-09-17: M2-C3 N0 초기 ±0.5m 복구 2/2 PASS.** CARLA N0 무잡음·Town02 약90m 거의 직선·20km/h 조건에서 센서 기반 실제 주행 정상3/3과 좌우 편차 복구를 확인했습니다. **M2 전체 완료는 아닙니다.**

## 핵심 구조

```mermaid
flowchart LR
    S[CARLA GNSS + IMU] --> L[Localization]
    L --> E[Sensor-derived EgoState]
    E --> R[고정 Route / 목표 계산]
    R --> C[Controller]
    C --> V[CARLA Vehicle]
    V --> S
    V --> G[Ground Truth]
    G --> A[독립 Evaluation / Log]
    P[Camera·LiDAR / Perception / Behavior] -. M3 계획 .-> C
```

그림은 개념 요약입니다. 현재 GT는 정상 제어 입력에 들어가지 않으며, 별도 감독 경로는 위험 시 **ABORT만** 요청합니다. READY 검사·Sensor/GT 경계와 M3 목표 구조는 [구조 안내](docs/01_PROJECT_OVERVIEW.md)에 있습니다.

## 검증된 것과 남은 것

| 실제 검증됨 | 아직 해당 범위에서 미검증 |
|---|---|
| M1 GT 기반 기본 제어·편차·중단 처리 | 현실 GNSS 정확도·실차 안전 |
| M2 N0 센서 폐루프 정상3/3,±0.5m2/2 | N1 센서 폐루프,곡선,실제 센서 fault/Ctrl+C |
| 독립1초 정지·충돌0·증거 저장·cleanup·복원 | 센서 기반 신호·앞차,ROS2,OpenSCENARIO,Level3-like |

B2의 N1 Shadow 평가와 N1 센서 폐루프는 다릅니다. 최초 C1 FAIL과 retry01 FAIL도 보존했습니다. [현재 수치](docs/03_CURRENT_STATUS.md) · [실패부터 재검증까지](docs/02_PROGRESS_TIMELINE.md).

## 처음 왔다면 — 30분 안내

1. 이 README
2. [00_START_HERE — 기본 개념](docs/00_START_HERE.md)
3. [01_PROJECT_OVERVIEW — 현재 구조와 상세 증거](docs/01_PROJECT_OVERVIEW.md)
4. [02_PROGRESS_TIMELINE — 발전 과정](docs/02_PROGRESS_TIMELINE.md)
5. [03_CURRENT_STATUS — 검증/미검증/다음 작업](docs/03_CURRENT_STATUS.md)

찾아보기: [용어 사전](docs/04_GLOSSARY.md) · [실행 안내](docs/05_HOW_TO_RUN.md) · [팀 작업 규칙](docs/06_TEAM_WORKFLOW.md).

기존 상세 보고서는 그대로 유지합니다. GitHub에는 경량 문서·요약을, PNG/raw 로그 전체는 로컬에 보존합니다. [상세 증거 지도](docs/01_PROJECT_OVERVIEW.md)에서 단계별 보고서로 이동할 수 있습니다.

## 다음 기술 작업

**N1 synthetic noise 조건에서 정상 offset0 sensor closed-loop 1회 — 아직 NOT_RUN.** 현재 진입점은 N0 고정이므로 최소 연결 범위·진입 조건을 검토한 뒤 진행합니다. [NEXT_ACTIONS](NEXT_ACTIONS.md).
