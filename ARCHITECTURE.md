# 논리 구조와 M0 구현 경계

2026-09-12 검증 추가: Windows CARLA↔WSL Python 경계의 진단 스크립트 차량 제어·RGB 스트림은 실제 검증됨(docs/D1_1C_RESULT.md). 본체 Adapter→Planner→Controller 폐루프와 ROS2/SR는 이 결과에 포함되지 않는다.

현재 적용 (2026-09-10): 기본 추진 방향 A: CARLA + Python 직접 구현 + ROS2 + OpenSCENARIO. 목표와 스택 방향을 선택한 것이며 호환 버전·OS·설치 방식이나 실제 통합 성공을 확정한 것은 아니다.
아래 흐름은 직접 구현 중심 A 방향의 설계로 유지한다. M0 자료형/핵심 로직과 외부 연결 경계를 보존한다. ROS2 통신과 OpenSCENARIO 실행의 구체 연결은 후속 호환성 조사/실제 검증 대상이다. 초기 Ground Truth와 최종 센서 인식 범위 판단을 분리한다. 미채택 B/Autoware용 연결을 구현했다고 주장하지 않는다.

Scenario Manager → CARLA 환경 준비 및 실행 수명 관리

CARLA Adapter → Ego State Provider / Ground Truth Observation Provider

Route Provider → 미리 정한 waypoint(경로를 구성하는 목표점) 경로

Ego State + Observations + Route → World State Assembler → Behavior Planner → Motion Target → Controller → Safety Guard → CARLA Adapter → 차량 제어

Logger / Evaluator는 각 단계의 상태·명령·사건·결과를 기록한다.

## 역할과 실제 구현

발표 도식의 배지·선 표기는 [발표 자료 기록 방침](docs/PRESENTATION_EVIDENCE_PLAN.md)을 따른다. 아래 M0 구현 경계와 별도1A 진단 adapter를 구분하고, WorldState 자료형 구현을 실제 Assembler 완성으로 표시하지 않는다. ROS2/SR와 본체 제어 연결은 실제 검증 전까지 설계 표기다.

| 모듈 | 역할 | M0 |
|---|---|---|
| Scenario Manager | 설정, 서버 수명, 생성/정리, tick 책임 | 계획 |
| Adapter / providers | CARLA 객체를 자료형으로 변환, 자기 상태와 주변 관측 분리 | Protocol과 명시적 NotImplementedError |
| Route Provider | 검증 경로 제공 | RouteProgress 자료형만 |
| World State Assembler | frame/시간/유효성 맞춰 상태 조합 | WorldState 자료형만 |
| Behavior Planner | 모든 속도 제약을 함께 반영 | 작은 순수 함수 decide |
| Controller | 목표를 steer/throttle/brake로 변환 | 미구현, Pure Pursuit/PID 제안 |
| Safety Guard | 명령 범위·지연·누락 대응 | ControlCommand 범위 검사만, 실행 계층 미구현 |
| Logger / Evaluator | 실제 실행 기록과 성공 판정 | 기본 수치 함수만, 주행 logger 미구현 |

Pure Pursuit는 앞쪽 경로점을 향해 조향하는 방법, PID는 속도 오차와 그 누적/변화를 사용하는 제어기다. 이번에는 둘 다 구현하지 않았다. 작은 모듈에서 시작하고 독립 서비스나 ROS2 node를 과도하게 만들지 않는다.

## 자료형과 단위

`types.py`의 frozen dataclass는 필드 이름을 명시하고 생성 후 수정하지 않는 데이터 묶음이다. Stamp는 source, timestamp_s, frame, valid를 담는다. 입력 source는 ground_truth/sensor/mock, 계산 출력은 derived다. 각 입력의 원래 Stamp는 WorldState 안에 보존한다.

- EgoState: Point 위치, 양의 전진 speed_mps, yaw_rad, Stamp.
- LeadVehicleObservation: exists, on_route, 범퍼 간 경로 거리 gap_m, lead-ego 상대속도, Stamp. 존재하지 않으면 거리/상대속도 None이고 on_route=false. 관측 실패는 valid=false.
- TrafficSignalObservation: relevant, 상태, ego 앞 범퍼~정지 경계 거리, Stamp. 통과한 경계는 음수. 기둥까지의 거리가 아니다.
- RouteProgress: 다음 목표점, [0,1] 진행률, finished, Stamp. 완료 주장은 progress=1과 일치해야 한다.
- WorldState: 위 네 입력과 조합 시각. 경로 원본은 향후 Route Provider가 보관한다.
- MotionTarget: 목표점, 목표 속도, 즉시 0 속도 여부, 대표 Behavior, 모든 판단 이유, Stamp.
- ControlCommand: steer [-1,1], throttle/brake [0,1], Stamp. 양의 throttle/brake 동시 요청은 거부한다.

내부 거리 m, 속도 m/s, 시간 s, 각도 rad. 경로 지도 좌표는 오른손 기준 x/y 수평·z 위쪽, yaw는 +x에서 +y 방향 양수. 차량 기준 x 전방/y 좌측/z 위. CARLA 좌표로부터 초기 제안 변환은 y 부호 반전, yaw 부호 반전 및 degree→rad다. 조향 부호도 adapter에서 변환한다. 실제 지도 원점 및 ROS frame_id/TF(좌표계 간 변환 정보)는 M1/M2에서 검증하고 고정한다. 현재 변환은 문서 설계이며 실행 검증되지 않았다.

## 판단 함수의 한계

0.5 s 초과 지연, 미래 시각/frame, 유효성 실패, 필수 수치 누락은 EMERGENCY_STOP 목표를 만든다. 관측 유효성 검사 후 FINISHED는 0 속도다. 일반/앞 차량/신호 속도 상한을 계산해 최소값을 선택한다. 대표 Behavior는 최소 상한에 해당하고 reasons는 모든 제약을 보존한다. 동률은 목록 순서대로 선택하므로 대표 이름만으로 활성 제약을 해석하지 않는다.

초기 정책 상수: 정지 간격 3 m, 시간 간격 1.5 s, 정지선 여유 2 m, 계산용 감속 2 m/s². 모두 mock 검증용 제안이며 합격 기준/실제 제동 성능이 아니다. 신호의 sqrt(2*a*거리) 상한과 단순 추종 상한은 동역학·지연·제어기 튜닝을 대신하지 않는다. 노란불은 보수적 정지 제약으로 취급한다. 갑작스러운 장애물에 대한 실차 안전은 주장하지 않는다.

가장 가까운 actor를 단순 전방 대상으로 선택하지 않는다. 같은 차로/경로와 진행 방향, 차량 크기를 적용하는 선택 로직은 M1 이후 adapter/provider 책임이다. Ground Truth는 시뮬레이터가 알려 주는 정답 정보로 센서 인식이 아니다. 인식 확장 시 같은 관측 인터페이스에 sensor source를 공급한다. 날씨만 바꾼 Ground Truth 시험으로 악천후 인식 강건성을 주장하지 않는다.

ROS2는 이 핵심을 감싸는 통신 계층으로 추가하고 직접 연결 기준 버전을 보존한다. 실제 컴퓨터 시간과 시뮬레이션 시간을 혼합하지 않는다. tick 주체는 연결 방식 확정 시 하나로 정한다.
