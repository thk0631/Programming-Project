# 2026-10-02 최신 상태 — 기능 개발 일시 중지 / 결과 정리 단계

**URBAN EGO-ONLY LIMITED ACTUAL PASS** — `m3urban-20261002-ego-only-02`.
검증 checkpoint: `6468719b17422f3c27cc511a8636a1cff6305159`. 실행 source checkpoint는 `4613276a88ec9794520aaa08860a603aaa9d2f43`이며 actual 전후 source/config/test 282파일 SHA256 변경0이다. 이번 동기화는 문서 정리이며 코드·설정·검증 결과를 바꾸지 않는다.

- M2 COMPLETE 유지. 센서 기반 localization·route following·직선/완만곡선 Controller 검증을 보존한다.
- 직선 앞차 기능 LIMITED FIRST INTEGRATION COMPLETE, RGB 신호 RED 정지/GREEN 재출발 LIMITED ACTUAL PASS. GREEN+정지 앞차 보호·재출발(384)과 RED+움직이는 앞차(명시적512)의 제한된 통합 PASS를 구분한다. 공용 detector 기본384이며 도시 ego-only는 detector/lead 입력을 사용하지 않는다.
- 이번 urban: 직선 → A RED 정상정지 → GREEN2 재출발 → A 통과 → junction188/road224 좌회전 완주·road8 진출 → B RED STOP_SIGNAL 정상정지. B 사전관측은 A retire 후 회전 중 시작하고 activation 후 fresh B를 소비했다. `lead_enabled=False`다.
- A RED hold12.10s, yaw 변화90.371193°, B activation source5191/age0.050000000745s, B RED hold1.000000015s, 정지선 관측 여유1.997490m, final sensor/GT speed0, body corridor minimum+0.444629m. collision/control INVALID/ABORT0, command825/825/825, server exit0/포트해제.
- B boundary는 OFFLINE FIX VERIFIED에 더해 이번 corrected actual에서 동작 확인. Original ego-only-01 FAIL은 그대로 보존한다. 원본 result의 PASS_PENDING_SERVER_EXIT는 수정하지 않고 assessment와 server exit0 receipt를 결합해 판정한다.
- **한계:** 요청20km/h 대비 GT max22.040094km/h overshoot OPEN ISSUE/not tuned; B UNKNOWN8cycle/SAFETY_STOP; endpoint NOT_EXERCISED; 화면 FPS NOT_MEASURED. Curve lead perception RESEARCH/PAUSED. M3 전체·production/general urban driving·30km/h·multi-seed/weather/traffic robustness 완료가 아니다. 과거 RenderThread exact root cause도 NOT_CONFIRMED다.
- **다음 단계:** 프로젝트 전체 평가표·발표·보고서 준비. Urban ego-only 기능개발은 현재 단계에서 종료했으며 추가 actual·overshoot/UNKNOWN 튜닝·endpoint 시험·curve lead 연구를 자동 진행하지 않는다. ROS2/OpenSCENARIO 및 미검증 확장 목표를 완료로 바꾸지 않는다.

[최종 actual 보고서](docs/M3_URBAN_EGO_ONLY_CORRECTED_ACTUAL_2026-10-02.md). GitHub는 코드·config·tests·경량 보고서, 로컬 `results/`는 원본 evidence, 미commit `CHATGPT_HANDOFF.md`는 상세 재개 문서, Notion은 사람이 읽는 진행 요약이다. OneDrive 경로에 있다는 사실만으로 cloud backup 완료를 뜻하지 않는다.

## 아래 본문은 2026-09-21까지의 역사 기록

아래의 “현재”, “다음”, “미구현/미착수”와 계획 표는 작성 당시 상태다. 최신 상태는 위 요약과 최종 actual 보고서를 따른다. 과거 계획·FAIL·완료 범위는 삭제하거나 소급 재판정하지 않는다.

---

# 최신 milestone — M2 공식 완료 (2026-09-21)

**M2 — Sensor-based Ego-State / Localization closed-loop validation COMPLETE**

M0/M1 이력 보존. 제한된 Town02 거의직선 약90m/20km/h에서 실제 GNSS+IMU EgoState 센서폐루프 N0정상3/3·N0편차2/2·N1세seed3/3 및 대표 GNSS packet loss INVALID/ABORT 안전중단을 검증했다. 주변 인지/일반도로/실차/모든fault 완료는 아니다. [공식 완료 범위](docs/M2_COMPLETE_2026-09-21.md).

2026-09-21 사용자 후속 결정: 최종 Core는 지정 Route의 직선·곡선, 앞차 추종/감속/정지, 신호 대응, 회전 준비용 인접 1개 차선변경, 좌/우회전, moderate traffic, 종점 정지다. 단일 차선 roundabout은 Strong Goal(필수 아님), 높은 교통밀도/복잡한 gap 상호작용은 Stretch다. 추월·한 번에 여러 차선 이동은 제외한다.

**M3 기본 설계 채택 / Planned:** 기존 GNSS+IMU + Front RGB + Front/Left/Right/Rear Radar. 전방 신호·앞차부터 검증하고 측후방 Shadow → Route-driven lane change로 확장한다. 센서 사양/모델/association/latency/gap 수치는 미정이며 구현·설치는 시작하지 않았다. [최신 M3-A~G 및 통합 목표](docs/M3_SCOPE_MULTI_RADAR_2026-09-21.md). M4 ROS2/OpenSCENARIO는 유지하고 M5는 기능별 반복 정량평가와 최종 통합 Route로 나눈다. M2 완료와 별도 Town04 mild curve 실제1회 PASS, 아래 과거 계획은 그대로 보존한다.

---
아래는 작성 당시 단계별 기록이며 소급 변경하지 않는다.

# M2-C0 준비 구현 — 2026-09-17

**M2-C0 closed-loop readiness implemented; actual sensor closed-loop NOT_RUN.**

M2-A는 오프라인 센서 계약, M2-B는 실제 센서 Shadow, M2-B2는 잡음 Shadow와 Entry/Completion 기준 고정, M2-C0는 2D 속도 및 READY/INVALID/ABORT 준비 구현이다. M0/M1의 GT 기반 완료 결과는 유지한다. 현재 주변 인지나 실제 센서 폐루프를 완료한 상태가 아니다.

첫 센서 폐루프의 향후 범위는 Town02 기존 약90m 빈 도로, 20km/h, GNSS+IMU, 동기20Hz/every-frame, N0다. N1은 N0 반복 검증 후 별도 승인, N2는 현재 단순 차분의 stress 한계로 제외한다. C0에서는 실제 주행 없이 후보 명령만 검증했다. Windows268/268 PASS, WSL은 직전267/267 PASS 및 최종268 승인서비스 차단 NOT_RUN을 구분한다. [구현 보고](docs/M2_C0_READINESS_2026-09-17.md).

---
아래는 이전 단계의 목표·상태 기록으로 보존한다.

# M2 범위 확정 및 M2-A 구현 — 2026-09-16 후속

**M2: Sensor-based Ego-State / Localization Closed-loop Validation.** GNSS+IMU로 EgoState를 구성하고 동적 GT를 차량 판단 입력으로 사용하지 않은 상태에서 기존 Route/Controller로 제한된 빈 도로 폐루프를 검증한다. 실제 신호·앞차·차선 인지 및 RGB/LiDAR는 M3다. M2를 Perception 완료로 표현하지 않는다.

현재는 **M2-A sensor contract/offline foundation implemented; actual CARLA sensor validation NOT_RUN**. 아래 최초 초안의 GNSS+IMU 미채택·M2 최소 Perception 표현은 이 후속 결정으로 구체화됐다. Contract Gate는 채택했고 성능 수치는 Shadow 분석 후 최종 시험 전에 freeze한다. M0/M1 사실·결과는 그대로다. [구현·검증 상세](docs/M2_A_OFFLINE_2026-09-16.md).

---
## 아래는 범위 확정 전 9/16 설계 기록


# 프로젝트 최신 목표 — 2026-09-16 Sensor-first 전환

> **적용 범위:** 아래는 M1 완료 이후의 새 계획이다. 2026-09-15까지의 계획과 검증 결과는 아래 과거 본문과 원래 결과 문서에 그대로 보존한다.

## 근거와 확정 수준

| 구분 | 내용 |
|---|---|
| 실제 확인된 사실 | M0 완료. M1은 Ground Truth(시뮬레이터 정답 상태) 기반 Route/Controller 폐루프 주행 검증이었다. |
| 조교 면담 의견 | 센서 기반 인지·판단·제어를 우선 완성하고, 목표를 과도하게 넓히지 않으며, 선택 근거와 반복 실험·실패 분석을 남기자는 의견. 수업 공식 합격 규정으로 해석하지 않는다. |
| 우리 설계 결정 | 9/16 사용자 승인에 따라 M2 이후를 Sensor-first(센서 입력 우선)로 전환한다. 기존 구조와 M1 기준점은 유지한다. |
| 검토 중인 후보 | 구체 센서 조합·도입 순서·인지 알고리즘·반복 횟수·ODD 가중치와 임계값. GNSS+IMU → RGB → LiDAR 및 반복 10회는 확정 요구사항이 아니다. |

## 최신 핵심 목표와 완료 범위

CARLA 센서에서 얻은 관측을 처리해 자기 위치와 주변 상황을 추정하고, 그 결과로 판단·제어하는 모듈형 자율주행 시스템을 직접 구현한다. 서로 다른 시나리오에서 성능과 실패를 정량적으로 평가한다. 시뮬레이션 검증을 실차 안전 보장으로 표현하지 않는다.

- **M0 완료:** 순수 Python 구조와 단위 테스트, 기존 개발환경 준비 결과를 유지한다.
- **M1 정의 범위 검증 완료:** Town02 약 90m 거의 직선 경로, 20km/h, Ground Truth 기반 경로·속도 제어와 종점 정지. 정상 3/3, 초기 ±0.5m 편차 2/2, 보완 후 실제 Ctrl+C 1/1 PASS.
- 정상·편차 시험은 촬영 중단 보완 전 코드, Ctrl+C 최종 시험은 보완 후 코드에서 검증됐다. 이 차이와 실패 이력을 보존한다. 상세 수치·합격 기준은 [M1 최종 검증](docs/M1_FINAL_VALIDATION_2026-09-15.md)을 따른다.
- M1을 센서 기반 인지 검증으로 바꾸어 부르지 않는다. 곡선·신호·전방 차량·ROS2·OpenSCENARIO는 아직 실제 검증되지 않았다.

## 기본 목표와 확장 목표

| 단계 | 9/16부터 적용할 계획 | 현재 상태 |
|---|---|---|
| M2 | 실제 센서 입력, 최소 Perception(인지) / Localization(측위), 센서 기반 자기 상태, GT와 독립 비교 | 입력 계약과 최소 검증 기준을 정할 설계 단계 |
| M3 | 센서 기반 신호·전방 차량 대응, Route와 Scenario 분리, 기존 Behavior 연결 | 계획 |
| M4 | ROS2 통신 모듈화 후 OpenSCENARIO / ScenarioRunner 통합 | 계획, 버전·설치는 별도 검토 |
| M5 | 반복·조건 변화 평가, 실패 분석, 재현 절차와 최종 문서·영상·코드 정리 | 계획. 기록 체계는 M2부터 적용 |
| Stretch Goal | ODD Monitor, DEGRADED, TAKEOVER_REQUESTED, Fallback / Minimal Risk Stop | 기본 목표 안정화 이후 선택 확장 |

Autoware는 핵심 로드맵에서 제외한다. 과거 검토 이력은 유지하며, 필요하면 최종 선택 비교 대상으로만 재검토한다. ODD(시스템이 동작하도록 정한 환경 범위)의 Hard Constraint + Weighted Risk Score는 후보 설계로 보존하며 수치를 확정하지 않는다.

기존 Adapter → WorldState → Behavior → MotionTarget → Controller를 폐기하지 않는다. 센서 주행 경로에는 Perception/Localization을 추가하고, GT는 별도의 평가 경로로 분리한다. 센서 조합과 정적 지도·경로 정보의 허용 범위는 [M2 계약 초안](docs/M2_SENSOR_CONTRACT_PLAN.md)에서 다음 단계에 확정한다.

근거·완료 조건·리스크는 [9/16 로드맵](docs/ROADMAP_SENSOR_FIRST_2026-09-16.md), 설계 변경 이력은 [결정 기록](docs/DECISIONS.md)을 참조한다.

---

# 2026-09-15까지의 프로젝트 설명과 계획 — 과거 원문 보존

아래의 단계 번호·도입 순서·미구현 설명은 작성 당시 상태다. 현재 목표와 다음 작업은 위 9/16 계획이 우선하며, 과거 사실을 새 계획으로 소급 변경하지 않는다.


# CARLA 기반 모듈형 자율주행 시스템 구현 및 시나리오 기반 성능 평가

최신 상태(2026-09-15): M0/1A/1B/1C 완료 유지. M1 정의 범위 검증 완료: 정상3/3·초기 ±0.5m 편차2/2·실제 Ctrl+C1/1 PASS. Town02 약90m 거의 직선 경로·20km/h·Ground Truth·capture=true 범위이며 전체 자율주행 프로젝트 완료가 아니다. 곡선·신호·앞차·ROS2·OpenSCENARIO는 미검증이다. 상세 [최종 검증](docs/M1_FINAL_VALIDATION_2026-09-15.md). 월요일~수요일 원격제어 데스크톱 사용 가능 정보는 문제 해결 사례로 분류하지 않는다. D1 후속 통합 호환성은 별도 검증한다.

현재 방향 갱신: 2026-09-10. 목표: CARLA 환경에서 경로 추종·신호 대응·전방 차량 대응을 위한 판단·제어 로직을 직접 구현하고, ROS2와 OpenSCENARIO를 연동하여 반복 가능한 시나리오에서 직접 구현한 로직의 성능과 개선 효과를 정량적으로 평가한다.

기본 추진 방향 A: CARLA + Python 직접 구현 + ROS2 + OpenSCENARIO. 목표와 스택 방향을 선택한 것이며 호환 버전·OS·설치 방식이나 실제 통합 성공을 확정한 것은 아니다.
M0 결과, F1~F5, 운영/제외 범위, M0~M5 구조는 보존한다.

## 목표와 요구사항 상태

가상 도로의 지정 경로를 주행하며 신호등과 전방 차량에 대응하고 반복 가능한 시나리오에서 성능을 평가한다. 아래 F1~F5와 M0~M5는 사용자와 정한 프로젝트 계획이다. 수업 최종 합격 조건 자체로 확정된 것은 아니다. 수업 근거는 docs/COURSE_REQUIREMENTS.md에 별도로 기록한다.

- F1: 미리 지정한 경로 추종.
- F2: 빨간 신호 정지와 초록 신호 재출발.
- F3: 같은 차로 전방 차량 추종 및 감속·정지.
- F4: 시나리오 설정 기반 실행.
- F5: 로그 저장, 성공/실패 판정과 성능 분석.

## 운영 범위

실제로 검증한 지도 1개, 짧은 고정 경로, 같은 차로 유지, 맑은 낮과 건조 노면, 전방 차량 우선 1대, 필요한 경우 신호 있는 단순 직진 교차로. 초기 20 km/h, 실제 검증 후 최대 30 km/h 수준을 검토한다. 복잡한 자동 교통보다 통제 가능한 조건을 우선한다. M1 검증 지도·경로·생성 위치는 config/m1_route.json에 고정되어 있으며, 현재 실제 검증은 주변 교통이 없는 약90m 거의 직선 경로에 한정한다.

제외: 차선 변경·추월·주차, 복잡한 비보호 교차로, SLAM(주변 지도 작성과 자기 위치 추정)·새 지도, 센서 융합, 대규모 딥러닝, MPC(미래 움직임을 최적화하는 제어)·강화학습, 전체 스택 재구현, 실차 연결, KITTI/Waymo 등 대용량 데이터셋 별도 프로젝트.

## 기술 계획

발표 자료 확보도 기존 개발 기록에 포함한다. 실제 주행 영상, 구조·환경·진행 도식, 실패 해결 및 정량 비교 자료를 기능 단계에 맞춰 남긴다. 설계/구현/실제 검증을 구분하며 자료 제작을 위한 별도 GUI는 현재 범위에 추가하지 않는다. 시점·우선순위·근거 연결은 [발표 자료 기록 방침](docs/PRESENTATION_EVIDENCE_PLAN.md)을 따른다.

A 방향에서 판단·제어 로직을 직접 구현하고 ROS2(프로그램 간 상태·명령 통신)와 OpenSCENARIO(시나리오 표준 형식)를 통합한다. 호환 ScenarioRunner 등 실행 도구의 구체 조합은 후속 조사 대상이다. Git/GitHub 활용 계획을 유지하며 수업의 세부 활용 방식은 안내 대기다.

직접 기여: 경로 추종, 신호/앞 차량을 함께 고려한 판단, 조향/가감속 제어와 개선. 통합 기여: CARLA 상태/제어, ROS2 실제 송수신, 표준 시나리오 실행. 평가 기여: 로그·지표와 기본 구현 대비 개선 효과 분석. 최종 결과물을 CARLA+Python 단일 프로그램으로 한정하지 않는다. 현재 구현 완료를 뜻하지 않는다.

B(CARLA+ROS2+Autoware+OpenSCENARIO)는 미채택 대안으로 보존한다. 직접 판단·제어를 구현하고 이해하려는 사용자 목표에 따라 A를 기본 추진 방향으로 선택했다. B가 불가능하거나 열등하다는 기술 평가를 수행한 것은 아니다. Autoware는 현재 기본 구성에 포함하지 않으며 기능/통합 이점이 환경 구축 난이도, CARLA/ROS2 통합 난이도, 프로젝트 기간, 직접 구현·수정 범위, 결과 분석·비교 가능성, 수업 적합성에 비추어 충분할 때 재검토한다. Docker/OpenCV/Open3D/C++ 등도 구체적 필요가 있을 때 검토한다.

프로젝트 목표와 직접 구현 범위 확인 → 사용할 소프트웨어 스택 결정 → 각 프로그램의 호환 버전 조사 → OS/실행 환경 결정 → 필요한 설치 승인 → M1 실제 실행. 현재 목표와 기본 스택 방향을 정하고 호환 후보 조사를 마쳤다(docs/COMPATIBILITY_RESEARCH.md). 다음은 장비 확인과 조합/실행 환경 선정이다. 조교가 ROS2 Humble을 권장했지만 채택 버전은 미확정이다. UE4/UE5 문서와 native interface/별도 bridge를 구별하고 OS/설치 방식을 미리 고정하지 않는다.

초기에는 Ground Truth(시뮬레이터의 정답 정보)로 판단·제어를 검증한다. 최종 센서 기반 인식과 정답 정보의 사용 범위는 별도 판단하며 두 종류의 입력을 혼동하지 않는다.

## 단계와 완료 조건

M0~M5 구조와 아래 조건은 유지한다. 후속 통합 조사 결과에 따라 M2~M4 세부 조건을 조정할 수 있으나 변경 근거를 기록하며 지금 임의로 단계를 완료하거나 다시 시작하지 않는다.

| 단계 | 완료 증거 | 현재 상태 |
|---|---|---|
| M0 초기화 | 로컬 파일, 환경 검사, 순수 Python 테스트, 다음 행동 | 완료, 기존 증거 STATUS.md에 보존 |
| M1 첫 경로 | 서버 연결·생성·상태·제어·정리, 우리 경로 추종과 실제 로그 | 정의 범위 검증 완료: 정상3/3·편차2/2·Ctrl+C1/1, 약90m 거의 직선 한정 |
| M2 ROS2 | 실제 상태/명령 송수신 및 차량 반영, 시간/좌표/지연 검증, 직접 연결 기준 버전 보존 | 미착수 |
| M3 기본 3종 | 일반/신호 정지·재출발/앞 차량 추종·정지 실제 실행과 평가 | 미착수 |
| M4 표준·반복 | OpenSCENARIO 최소 1개 실제 실행, 설정 반복, baseline/ablation, 실패 분석 | 미착수 |
| M5 제출 | 팀원 재실행, README·출처·결과·영상·보고서 및 코드 이해 | 미착수 |

baseline은 비교 기준 구현, ablation은 일부 기능을 제한한 비교다. M1은 첫 작동 기준일 뿐 전체 과목 완료가 아니다. M3 안정화 전에는 선택 기능 확장보다 통합·평가·제출을 우선한다.

최종 완료 제안: F1~F5, M2 및 M4 통합의 실제 증거, 팀원 재현, 수치 목표를 최종 비교 전에 고정한 시험 보고서, 라이선스/AI 사용 공개와 수업 제출물 충족. 교수님 확인 결과로 이 기준을 변경하며 DECISIONS.md에 변경 이력을 남긴다.

## 수업 답변과 남은 결정

사용자 전달 조교 답변: 고정된 직접 구현량보다 목표의 명확성과 달성이 중요하며 목표에 맞는 직접 구현·수정·개선이 바람직하다. A 같은 구성은 괜찮다는 의견이며 전체 호환성/최종 결과물의 완성 승인이 아니다. 초기 Ground Truth 판단·제어 검증은 가능하다는 답변을 받았다.

ROS2 Humble 권장, 미래자동차사업단/학과 장비 대여 가능 여부 문의, 필요시 직접 환경 구축 안내를 받았다. 장비·설치 이미지 제공 확약은 아니다. GitHub 활용·최종 제출·평가 상세는 발표 당일 안내 예정이다. AI 규정·실제 날짜는 답변에서 확인되지 않았다. 팀원·역할·가용 기간도 미확인이다. 상세 출처 구분은 docs/COURSE_REQUIREMENTS.md를 따른다.
