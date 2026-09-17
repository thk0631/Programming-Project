# 짧은 용어 사전

| 용어 | 이 프로젝트에서의 의미 |
|---|---|
| CARLA | 도로·차량·센서를 제공하는 운전 시뮬레이터. 실제 사용 버전0.9.16. |
| Ground Truth / GT | 시뮬레이터가 알고 있는 정답 위치·속도 등. M1 제어 입력,현재 M2-C에서는 독립 평가/로그·중단 감독용. |
| GNSS | 위성항법 위치 센서 계열. CARLA에서는 위도·경도·고도를 받는다. |
| IMU | 가속도·각속도 등을 측정하는 관성 센서. CARLA IMU는 compass도 제공하며 현재 yaw 계산에 사용한다. |
| Ego / EgoState | 우리가 제어하는 자기 차량 / 그 차량의 위치·속도·방향·시각·출처·유효성 자료형. |
| Localization | 센서 측정에서 자기 위치·방향·속도를 추정하는 과정. 현재 주변 물체 인식과 구별한다. |
| Perception | Camera/LiDAR 등에서 신호·앞차 같은 주변 환경을 해석하는 인지 계층. M3 실제 구현 대상. |
| WorldState | 자기 상태와 주변 관측을 모아 판단에 전달하는 내부 자료형. 현재 M2 제한 시험은 전체 Behavior 경로를 사용하지 않는다. |
| Route | 따라갈 정적 경로. 현재 약90m 거의 직선이며 초기 offset 시험에서도 이동시키지 않는다. |
| Scenario | 신호·앞차·기상·초기조건 같은 사건과 시험 조건. 미래 정답을 Behavior에 주는 통로가 아니다. |
| Behavior / Decision | 관측을 보고 순항·추종·정지 등 행동과 속도 제약을 결정하는 부분. |
| MotionTarget | 제어기가 따라야 할 목표 속도·방향 등에 관한 내부 명령. |
| Controller | 자기 상태와 목표를 받아 조향·가속·제동 명령을 계산하는 제어기. |
| Adapter | CARLA 객체와 프로젝트 내부 자료형을 변환하는 경계. |
| Shadow Mode | 센서 추정값을 기록·평가만 하며 실제 차량 제어는 기존 GT 경로가 담당하는 시험. |
| Closed-loop / 폐루프 | 제어 명령의 결과가 다음 센서 입력으로 돌아와 다음 명령에 반영되는 실행. |
| N0 | deterministic/no-noise integration condition. 코드·좌표·시간 연결 확인용 무잡음 조건. |
| N1 | 낮은 synthetic noise profile. 실제 장비 정확도를 재현한다고 주장하지 않는다. Shadow와 폐루프 결과를 구분한다. |
| N2 | stress synthetic noise profile. 현재 단순 estimator의 위치/속도 Gate 미달 이력을 보존한다. |
| Synthetic noise | 시험을 위해 정한 합성 잡음. 현실 센서 인증 수치와 다르다. |
| Frame / timestamp / tick | 시뮬레이션 단계 번호 / 측정 시각 / 한 단계 진행. 현재20Hz는 nominal0.05초 간격. |
| READY / INVALID / ABORT | 유효 센서 상태 / 계약 위반·누락 등 / 주행 중단. 현재 READY 후 최초 INVALID는 ABORT. |
| Stale | 유효 시간이 지난 측정. 최신 frame을 붙여 새 상태로 위장하지 않는다. |
| Projection hint | 경로 투영 시 이전에 있던 선분 근처를 이어서 탐색하기 위한 상태. Sensor와 GT가 따로 가진다. |
| MAE / RMSE / P95 | 절대오차 평균 / 제곱오차 평균의 제곱근 / 오차의95백분위. 작을수록 일반적으로 좋지만 정해진 범위·기준으로 판정한다. |
| Gate / freeze | 다음 단계 진입 또는 완료 기준 / 평가 전에 기준을 고정하는 것. Entry 통과가 M2 완료는 아니다. |
| Calibration / holdout | 방법·기준을 정할 자료 / 기준 고정 후 별도로 평가할 자료. |
| Elapsed stop duration | 정지 조건이 연속 유지된 실제 timestamp 차이.20Hz20샘플은 약0.95초이며1초와 다르다. |
| Cleanup / restoration | 자기 차량·센서 정리 / 지도 운영 상태·설정·날씨·시점 복원. |
| ROS2 | 모듈 사이 메시지 통신 등에 사용할 소프트웨어 기반. 현재 실제 통합 미검증. |
| OpenSCENARIO / ScenarioRunner | 시나리오 기술 형식 / CARLA에서 시나리오 실행에 사용할 도구. 향후 통합 계획. |
| ODD | 시스템이 동작하도록 정한 환경·조건 범위. Level3-like 확장의 후보이며 현재 인증된 자율주행 수준이 아니다. |
| Takeover / Fallback | 운전자에게 제어 인계를 요청 / 기능 제한 시 대체 대응. Stretch Goal. |
| Commit / push / PR | 로컬 변경 묶음 저장 / 원격 GitHub로 전송 / 변경 검토 요청. 각각 별도 행위다. |
| NOT_RUN | 실제로 실행하지 않음. PASS도 성능 FAIL도 아니다. |

다음: [실행 안내](05_HOW_TO_RUN.md) 또는 [현재 상태](03_CURRENT_STATUS.md).
