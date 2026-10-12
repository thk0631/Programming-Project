## 2026-10-12 최신 — 속도제어 보류 / 환경 B 개발로 우선순위 전환

사용자 결정: C4 actual 비교와 추가 속도제어 개발은 **PAUSED**, 완료가 아니다. C1/C2/C3 실제 성능FAIL, C4 오프라인92PASS·actual NOT_VERIFIED, overshoot OPEN, 기본Baseline 유지. 최종35km/h·대표환경A/B·정상IN_ODD 성공률90% 목표 유지. M0/M1/M2는 정의된 범위 완료, M3부분완료, M4 ROS2/ScenarioRunner·M5반복평가 미완료다.

기존 Urban ego-only 신호/회전 및10/10 Endpoint 실제PASS를 보존한다. 다음은 **환경B 인접 같은방향 차선변경 경로·측후방 관측 유효성 기반 허용/거부의 최소 오프라인 구현**이다. 측후방 관측 미구현이면 NOT_READY로 actual 차선변경을 차단한다. 이번CARLA 서버/Client/RPC/실제주행·센서실배치·튜닝은 승인되지 않았다.

코드 체크포인트 `e99788835ff2b39ba2391293acfcf555d6285eb7`: 관련56개 소스/설정/테스트 선별커밋. HEAD 아카이브와 선별파일로 만든 별도 복원 작업사본에서 핵심62PASS/exit0, 커밋 내용과 검사사본 일치 확인. C4를 정식 성능PASS로 승격하지 않았다. 경량근거 `docs/checkpoints/M3_CHECKPOINT_2026-10-12.json`. GitHub main 사전조회는 기존HEAD8f9914a와일치했으며 아래 문서커밋 후 정상push 결과를 별도 기록한다. raw/영상/모델/환경/임시물은 로컬보존이며GitHub백업범위가 아니다. 새다차선코드는 이체크포인트와분리한다.

아래는 이전시점의계획·상태이며C4 actual 실행승인으로재사용하지않는다.

---

## 2026-10-12 최신 — Candidate 4 출력 감쇠 구현·오프라인 검증 완료

**M3 부분 완료. Candidate4 `near_target_rise_throttle`는 명시적 출력 정책으로 구현·오프라인 PASS, actual NOT_RUN/성능 NOT_VERIFIED. 기본 Baseline과 C1/C2/C3 실제 성능 FAIL 유지.**

- Baseline 적분/P/I 이후 T=T0×(1−w), brake 그대로. q=clip(1−e/.5,0,1), g=q²(3−2q), r=max(필터 상승률,0), w=.5×g×r/(r+2). timestamp 기반 필터τ=.1초. 초기 계수 한 세트이며 감쇠는 최대50%, 목표에서 먼 구간0. 기존 적분정책과 조합하지 않음.
- 신규10+관련82=92 PASS, FAIL/ERROR/SKIP0, exit0. 저장6개 주행의3,339명령/stamp/기존 내부상태와 metrics 정확 재현. 실제 Runner 생성/step/기록/평가 및 session 게이트는 합성 입력·프로세스 대역으로만 확인.
- C3 입력 고정 재계산:4.50초 Baseline throttle .462183→C4 .404793(원본C3 .442325);8.50초 Baseline .055438→C4 .039175. 원본C3는 brake .046707이므로 정책간 적분 차이를 구분해야 한다. C4 brake는 동일 입력 Baseline과559행 모두 동일. 새 차량 궤적/최고속도/도달/MAE 예측 아님.
- **미해결 위험:** 감쇠 후 출력은 기존 anti-windup에 반영되지 않는다. 감쇠 중 적분 증가19행/15초와 합성 장기 입력I상한2 도달 확인. 수치 경계·기존 저장 계약은 유지했으나 실제 효과 상쇄·회복 후 초과 위험은 미검증. 새로운 적분 정책·Kp/Ki 수정 없음.
- 초기 잡음 테스트의 큰 속도 점프 혼입1FAIL은 입력 분리로 수정. 이후 기존 테스트 cp949 디코딩10ERROR는 실행 프로세스 `-X utf8`로 동일92개 재검사 통과. 과거 로그·오류·기준을 보존했고 테스트 제외/전역설정 변경 없음.
- 다음: 새 승인·관찰 준비 후 기존 도구로20km/h 새Baseline1회→게이트→C4 1회. 설정/Runner/평가 연결 준비됐으나 실제 승인 미부여. 최고≤21·초과≤1초·도달≤5초·추종8개/진동/안전/종점 기준 유지. 최종35 목표,25→30→35 미검증.

상세: [Candidate4 구현·검증·실행 준비](docs/M3_PI_CANDIDATE4_OFFLINE_2026-10-12.md), 근거 `results/analysis/2026-10-12-pi-candidate4-offline/`. V1 원문·아래 V2 과거 기록·기존 미커밋/actual 원본 보존. HEAD8f9914a86d1f831563b457260b7f434609dbcb03,원격main NOT_VERIFIED. CARLA 서버/Client/RPC·튜닝·추가구현·commit/push 없이 이번 작업 종료. 아래는 이전 시점 기록이다.

---

## 2026-10-12 최신 — PI 이득·출력·차량 응답 통합 진단 완료 / 오늘 작업 종료

**M3 부분 완료, Baseline 기본값 및 C1/C2/C3 실제 성능 FAIL 유지. 이번은 저장 로그 분석만 수행했으며 Candidate4 구현·이득/설정/평가기준 변경·CARLA 서버/Client/RPC·추가 실험·튜닝·commit/push 없음.**

- 3개 비교 쌍의6개 주행을 첫 정상 throttle simulation time으로 정렬. 3,339개 명령/stamp와 C2/C3 기록 trace 정확 재현. 분석 정합성 확인이며 새 actual PASS가 아니다.
- C3 첫GT20 도달4.50초: 센서19.122803/GT20.015473km/h, P+.134016+I항.308309=throttle.442325. I상태1.712827, 다음50ms GT가속+5.936889m/s². 8.50초 최고21.954086에서 I1.363088, P−.292063+I항.245356=brake.046707; 이 명령은 최고속도 관측 뒤 적용된다.
- Baseline은15초 brake0인데도 반복 진동한다. 도달 후 출력포화는모두0이며 출력0경계는 코드상 연속. 양의 적분잔량·관측의 구간 평균 성격·비균일한 차량응답을 함께 고려해야 한다. 변속/엔진 상태의 실제 원인과 순수 지연시간은 미확정.
- **다음 개선 방향 하나: 센서 상승률에 따른 제한된 양의 출력 감쇠.** PI 계산 후 throttle을 직접·일시적으로 줄이고 적분은 보존하는 최소 설계다. 아직 구현/계수선정/성능검증 전. 초기 먼 구간·감속 회복에서는 부드럽게 해제하고, 적분 제한과의 정합성·잡음·도달지연 부작용을 확인해야 한다. 관측 전 급가속은 예측하지 못하므로21상한 개선도 가설이다.
- 다음 승인 시 위 방향의 최소 오프라인 구현→별도 승인 후 기존20km/h 기준 그대로 새 비교시험. 또 다른 적분정책을 자동 추가하지 않는다. 최종35km/h 목표 유지,25→30→35 확장은 미검증/보류.

상세: [통합 진단 및 한 가지 개선안](docs/M3_PI_INTEGRATED_RESPONSE_DIAGNOSIS_2026-10-12.md), 근거 `results/analysis/2026-10-12-pi-integrated-response/`. V1 원문·과거 실행원본·기존 미커밋 변경 보존. HEAD8f9914a86d1f831563b457260b7f434609dbcb03, 원격main NOT_VERIFIED. **오늘은 이 보고서와 상태 저장으로 종료하며 추가 구현·실행 없음.** 아래는 이전 시점의 기록이다.

---

## 2026-10-12 최신 — Candidate 3 실제 비교 완료 / 성능 FAIL

**M3 부분 완료 유지. 새 Baseline1회→게이트PASS→새C3 1회: 비교 유효성PASS, 두주행 기능·안전·종점·정리PASS, C3제어성능FAIL.** Run ID `m3pi-20261012-candidate3-baseline-01` / `m3pi-20261012-candidate3-candidate-01`, 서버2회·재시도0·실행중코드/계수/기준수정0.

- 시간창GT최고22.165569→21.954086km/h,센서22.120976→21.933110:21상한FAIL. GT초과3.50→3.05초:1초FAIL. GT도달4.50→4.50초(센서4.55):5초PASS.
- 추종8개모두악화. 시간창GT MAE/RMSE1.454916/1.554276→1.632211/1.753673km/h,후기창도악화. 직접가속/제동0→8회(1초최대2로해당기준PASS),센서경계통과13→12회(≤2 FAIL),불필요제동0.
- 첫억제1.40초·센서18.454836km/h,w=.054456. 첫GT초과4.50초I1.712827/throttle.442325,센서초과4.55초I1.590135/throttle.142454. GT최고8.50초I1.363088/brake.046707. 도달후미달7.00→7.45초,1초정착미확인.
- collision/INVALID/ABORT/SAFETY_STOP0,종점거리약.248262/.249044m·양속도0·21관측1초이상정지,cleanup·복원·Runner/서버exit0·포트해제PASS. 새실제명령549+559=1108개정확재현(C3 trace실제기록,Baseline I재구성). 과거82오프라인PASS/1682재현과별도결과다.
- **다음결정: 적분정책추가중단, PI이득·출력변환·차량동역학응답종합분석으로전환.** 새Candidate4·튜닝·추가실행없음. C3미채택,기본Baseline,과거C1/C2 FAIL유지.25→30→35확장보류·미검증. 이번승인실행은완료됐고다음실행은새승인필요.

상세: [실제 비교 결과](docs/M3_PI_CANDIDATE3_ACTUAL_2026-10-12.md), `results/m3/m3pi-20261012-candidate3-pair-01-checks/comparison.json` 및final-assessment/preservation-after.json. V1원문·기존미커밋·과거원본보존,316소스/설정/테스트불변,HEAD8f9914a86d1f831563b457260b7f434609dbcb03유지,원격main NOT_VERIFIED,commit/push없음. 아래는이전시점기록이다.

---

## 2026-10-12 최신 — Candidate 3 최소 구현·핵심 오프라인 검증 완료

**현재 M3 부분 완료. Candidate 3 `near_target_approach_rise`는 구현·오프라인 PASS, actual NOT_RUN/성능 NOT_VERIFIED. 기본정책은 Baseline이며 C1/C2 과거 실제 성능 FAIL을 유지한다.**

- C2 초기5초 양의 유입 억제 .308173m, 잔량/trial 감소 .378197m. 고정 입력에서 먼 구간 억제만 제거하면 명령 차이 적분 +.152517초이며 전체 억제 제거 차이의65.53%다. 실제 도달 지연의 인과 비율은 아니다. GT 차분도 초기 높은 상승률을 보였다.
- C3는 `q=clip(1-e/delta,0,1)`, `g=q*q*(3-2*q)`, `w3=g*w2`. 기존 δ=.5m/s/Tp=.2s/τa=.1s/τI=.75s 유지, 추가 상태·튜닝계수 없음. 20목표에서18.2 이하 억제0,18.2~20 연속 활성화. 초기 회복을 돕는 대신 최고속도 초과를 악화시킬 위험도 남는다.
- Controller·직선 plan/후보 평가 식별·session candidate3 선택 연결, 별도 `config/m3_pi_straight_candidate3.json`. Kp/Ki·안전·신호·센서·종료·평가기준과 기존3정책 보존.
- 핵심82 PASS(신규8+관련74), FAIL/ERROR/SKIP0, exit0. 최초 신규 session 테스트대역 파일 누락으로1FAIL 후 대역을 보완했으며 원본로그 보존. 실제 CARLA 실행 없음.
- 새 Baseline549+C2563=1112명령 우선 재현, C1570 포함 총1682개 명령·timestamp·I·trace 정확 일치. 원본metric3개와 최신comparison도 동일. 저장 입력 C3 명령 재계산은 실제 성능 예측이 아니다.
- 다음: 새 승인 후 fresh Baseline1회와 조건부C3 1회의20km/h 비교. 21상한/1초초과/5초도달/8추종/진동/안전 기준 유지. 결과가 같은 문제를 보이면 적분 변형 반복보다 PI이득·출력변환·차량응답을 함께 검토한다.25→30→35는 미검증, 단계별 기준·승인 필요.

상세: [집중 분석·구현·검증 및 다음 실행계획](docs/M3_PI_CANDIDATE3_OFFLINE_2026-10-12.md). 근거 `results/analysis/2026-10-12-pi-candidate3-offline/`. V1 원문, 기존 미커밋 내용·과거 실제 원본 보존. HEAD8f9914a86d1f831563b457260b7f434609dbcb03, 원격main NOT_VERIFIED, commit/push 없음. 아래는 이전 시점 기록이다.

---

# CHATGPT HANDOFF V2 — 최신 활성 인계

## 최신 결과 — 2026-10-12 기록 / 2026-10-11 Candidate 2 actual

**현재 M3 부분 완료. 새 Baseline 1회 + Candidate 2 1회 실제 비교 완료: 비교 유효성 PASS, 두 주행 기능·안전·종점·정리 PASS, Candidate 2 제어성능 FAIL.**

- Run ID: `m3pi-20261011-candidate2-baseline-01` / `m3pi-20261011-candidate2-candidate-01`. 각 새 세션, 서버 총2회, 재시도0. 사용자 이번 관찰 준비 답변을 확인해 실행했으며 과거 승인을 재사용하지 않았다.
- 시간창0~15초 GT 최고22.165569→21.736745km/h, 센서22.120976→21.691411km/h:21상한 FAIL. GT 초과3.50→1.00초는 Candidate 2 PASS(원값1.0000000149초, 기존1e-6초 허용오차).
- GT 도달4.50→7.15초, 센서4.50→7.20초:5초 기준 FAIL. GT 추종 MAE/RMSE1.454916/1.554276→1.478942/1.596559km/h. 거리·시간×센서·GT×MAE·RMSE 총8비교 모두 악화. 후기10~15초 오차도 악화.
- 첫 억제1.15초/센서14.11km/h. 목표 통과 순간 적분0 초기화는 없지만 조기 억제·도달 지연과 잔량·재가속이 공존. 원인 기여는 가설이며 개별 인과 입증 아님. 시간창 직접전환0→4회(1초 최대2, 해당기준 PASS), 센서경계통과13→4회(≤2 FAIL), 연속1초 정착 미확인.
- collision/INVALID/ABORT/SAFETY_STOP0, 종점 두속도0m/s·1초이상·위치/차체경계/적용 PASS. 각 Runner/서버 종료0, 소유actor·센서·설정 정리 PASS, 포트해제 확인.
- 실제 Candidate 2 trace563개 및 Baseline 명령549개, 합계1112개 정확재현. Baseline 내부I는재구성, C2는실제기록과재구성일치. 과거141오프라인PASS/1119회귀는 별도 이력이며 이번 재실행 아님.
- 제품코드·설정·평가기준314파일 불변. 기본정책 Baseline 유지. V1 원문·기존미커밋작업 보존, Git HEAD8f9914a86d1f831563b457260b7f434609dbcb03 유지, 원격main NOT_VERIFIED, commit/push 없음.
- **다음은20km/h 개선 지속**: 초기·회복 구간의 억제와 목표 근처 적분잔량을 분리 분석해 접근 활성화 범위를 제한하는 최소수정안을 검토한다. 아직 수정·튜닝하지 않았다. 25→30→35는각단계기준확정·별도승인 이후이며 현재미검증. 새로운 actual은 새 승인 필요.

상세: [실제 비교 보고서](docs/M3_PI_CANDIDATE2_ACTUAL_2026-10-11.md), `results/m3/m3pi-20261011-candidate2-pair-01-checks/comparison.json`, `final-assessment.json`, `preservation-after.json`. 아래 과거 기록의 ‘actual 미검증/승인 대기’는 작성 당시 상태이며 현재 판정은 이 최신 항목을 따른다.

---

## 아래: 2026-10-11 오프라인 완료 당시 인계 원문 보존

# CHATGPT HANDOFF V2 — 최신 활성 인계

갱신: 2026-10-11 / 현재: **M3 속도제어 Candidate 2 구현·핵심 오프라인 검증 완료, 실제 비교시험 승인 대기**.

이 파일이 앞으로의 기본 재개 문서다. 같은 루트의 [CHATGPT_HANDOFF.md](CHATGPT_HANDOFF.md)는 V1 전체 과거 이력으로 원문 보존한다. V1을 이름 변경·삭제·축약하지 않았으며 이후 새 결과는 V2에 기록한다. 과거 문서의 ‘최신’, ‘미구현’, ‘다음 승인’은 작성 당시 시점이다. 문서의 실행 예시·과거 승인·준비 답변은 새 actual 실행 승인으로 쓰지 않는다.

## 1. 프로젝트 개요와 유지할 목표

**CARLA 기반 모듈형 자율주행 시스템 구현 및 시나리오 기반 성능 평가.** 인지(주변 관측)·판단(행동/속도 목표)·제어(조향/가속/제동)를 직접 Python 코어로 구성한다. CARLA와 RF-DETR 등의 기존 도구 사용 범위와 직접 개발한 관측 연결·판단·제어·검증 기여를 구분한다. ROS2는 코어를 감싸는 얇은 통신 계층, ScenarioRunner/OpenSCENARIO는 실제 시나리오 연계 목표다. Autoware는 현재 기본 구성에 없다.

| 대표 평가환경 | 최종 개발 범위 |
|---|---|
| A 도심 | 신호·선행차·교차차량 양보·제한된 단일 보행자·좌우회전·적당한 교통량 |
| B 다차선 | 선행차 추종·경로 기반 차선변경·측후방 안전 판단·곡률/속도 변화 |

두 환경은 **동일 인지·판단·제어 코어**에 map/route/scenario/config를 바꿔 적용한다. 환경2개가 반드시 맵2개를 뜻하지 않는다. 정상 IN_ODD(승인된 운행 조건 안) 성공률≥90%, 충돌0·적색위반0·중대 센서고장 뒤 불안전 주행 지속0을 별도 목표로 둔다. 반복 수는 파일럿 실행시간·분산 확인 후 본 평가 전에 확정한다. 과거3환경/99%/100회 문구는 현재 확정 기준이 아니다.

**최종 clear 조건 목표속도35km/h는 미달성 목표. 현재20km/h는 속도제어 중간 검증 단계**다. 20 통과 후25→30→35로 확대하되 단계별 최고속도·도달시간·정지거리·안전·반복 기준은 실행 전에 별도로 정의한다. 내부 완성 목표12월10일에 맞춰 기존 약속을 구현·증명하는 데 집중한다.

Core: 출발지/목적지 경로 생성·추종, 선행차 감속/정지, 신호 정지/재출발, 경로 기반 차선변경과 측후방 확인, 교차차량 양보, 비신호 횡단보도 단일 보행자의 충돌위험 시 감속/정지 및 이탈 확인 후 재출발, 목적지 정지, ODD/fault 대응, ROS2 thin wrapper, ScenarioRunner/OpenSCENARIO 최소 실제 실행, 재현 가능한 반복평가·실패 분석. 동적 재탐색·악천후 확대·공격적 gap acceptance는 확장 후보이며 LiDAR는 Core 제외. 정확한 최종 센서 수·배치, Town15 도입은 미확정이다.

10/8 발표 뒤 신규 기능·Core·정량 목표 변경은 없다는 사용자 지침을 유지한다. 구현량·실제 실행·팀원별 이해·검증 증거가 중요하다는 피드백이며 특정 화자 귀속이나 공식 신규 요구로 확대하지 않는다. 상세 [개발 재개 점검](docs/DEVELOPMENT_RESUME_2026-10-10.md).

## 2. 실제 개발 상태 — M0~M5

| 단계 | 상태 및 제한 |
|---|---|
| M0 | 완료 이력 보존. 재초기화 대상 아님 |
| M1 | GT(Ground Truth, 시뮬레이터 정답) 기반 경로·제어 폐루프의 정의된 범위 완료. 센서 인지 완료로 부르지 않음 |
| M2 | GNSS/IMU EgoState를 실제 제어에 쓰는 센서 폐루프 완료(정의된 범위). Town02 약90m/20km/h N0정상3/3·편차2/2·N1세seed3/3 및 GNSS availability loss 안전중단. [공식 범위](docs/M2_COMPLETE_2026-09-21.md). Town04 완만곡선 별도 제한 검증 이력은 V1 참조 |
| M3 | **전체 미완료**. 제한된 직선 lead·signal·Combined·Urban ego-only 및 목적지 정지 actual 존재. 최고속도/추종 개선과 Urban lead 통합, 나머지 Core 미완료 |
| M4 | ROS2 thin wrapper 및 ScenarioRunner/OpenSCENARIO 실제 코어 통합 미검증. 설치 가능성만으로 통합 완료 처리 금지 |
| M5 | 두 대표환경의 Baseline/Ablation/Proposed 비교·최종 반복평가 미완료 |

인지·통합의 검증 경계:

- 선행차: 전방 RGB/Radar 기반 센서 관측, 제한된 직선 FOLLOW 및 정지 선행차 대응. [9/27 정지차 PASS](docs/M3_D2_NO_CATCH_UP_2026-09-27.md)는 `m3d2-20260927-stopped-lead-04` 한 번의 제한 통합이다. 9/23 원본·corrected·retry03 세 FAIL을 소급 변경하지 않는다. 일반 차량 추종·곡선 앞차 완료가 아니다.
- 신호: RGB ROI(영상 영역)/HSV(색상·채도·명도) 분류, static/session 신호 연결, source/frame/timestamp/freshness 및 서로 다른 fresh GREEN2 검증. 지정된 지도·신호·조건의 실제 검증이며 범용 조도/가림 인식 완료가 아니다. [신호 실제 검증](docs/M3_SIGNAL_CONTROL_2026-09-29.md).
- Combined: [GREEN+정지 앞차/재출발](docs/M3_COMBINED_CORRECTED_2026-09-30.md), [RED+움직이는 앞차의 신호 제한](docs/M3_COMBINED_RED_512_2026-09-30.md) actual. detector384/명시적512 등의 조건을 구분한다. 직선 전제의 결과를 Urban 곡선 lead로 확대하지 않는다.
- **곡선 lead는 RESEARCH/PAUSED**. Urban 성공 run은 lead OFF. 측후방 계약의 오프라인 존재가 실제 차선변경 완료를 뜻하지 않는다. 범용 출발지/목적지 planner, route-driven 차선변경/측후방, 교차차량, 제한 보행자, 통합 ODD/fault 상태관리가 남아 있다.

## 3. Urban 실제 근거와 Endpoint

| 실제 실행 | 판정과 정확한 범위 |
|---|---|
| `m3urban-20261002-ego-only-02` | LIMITED ACTUAL PASS. A RED→GREEN2→약90.37° 좌회전→B RED 정지. lead OFF, endpoint 당시 NOT_EXERCISED, GTmax22.040094km/h, B UNKNOWN8cycle. collision/INVALID/ABORT0. [보고서](docs/M3_URBAN_EGO_ONLY_CORRECTED_ACTUAL_2026-10-02.md) |
| 10/3 시연 | DEMO/VIDEO_CAPTURE_REPRODUCTION. 10/2 정량 검증 대체 아님. 최종 OBS 파일/화질은 별도 미확인 |
| `m3urban-20261010-endpoint-01` | **Baseline ego-only Endpoint actual PASS**. A RED20.90s→GREEN2→좌회전90.04°→B RED26.50s→GREEN2/B 통과→종점 정지. [보고서](docs/M3_URBAN_ENDPOINT_ACTUAL_2026-10-10.md) |
| `m3urban-20261010-endpoint-pi-release-01` | C1 **주행 기능 PASS / PI 성능 NOT_EVALUATED·NOT_COMPARABLE / 종합 D**. 초기 A 신호 안전정지로 고정 CRUISE 비교창 불충족. 전체 관측 GTmax21.668653km/h지만 공식 성능 개선 PASS 아님. [보고서](docs/M3_URBAN_PI_INTEGRAL_RELEASE_ACTUAL_2026-10-10.md) |

10/10 Baseline Endpoint: 센서/GT 종점거리 각0.249176m, 최종속도0/0m/s,21표본1.000000015s 정지. collision/INVALID/ABORT/관측적색위반0, 명령1691/1691/1691, 차체 최소여유+0.443895m, cleanup/복원/runner·server exit0. **센서 최고22.019349 / GT22.040094km/h overshoot는 OPEN**. SAFETY_STOP24=A UNKNOWN2+B UNKNOWN19+GREEN1대기3이며 원관측 invalid도 별도 존재한다. ROI/가림·HSV의 독립 원인은 미확정이다. fault 주입을 모두 검증했다는 뜻이 아니다.

종료모드: 기존 `config/m3_urban_ego_only.json`은 B-stop을 보존한다. 별도 `config/m3_urban_ego_endpoint.json`은 B RED에서 완료하지 않고 GREEN2→B통과→목적지 정지까지 요구한다. `EndpointCompletion.observe`는 두 속도≤.2m/s 연속≥1s, 센서/GT 평면거리 및 경로잔여≤.5m, 승인 차체 경계, 명령 실제 적용, 정상 endpoint 상태를 검사하고 cleanup/복원/server exit를 별도로 확인한다. 원본 `PASS_PENDING_SERVER_EXIT`는 수정하지 않고 별도 assessment를 읽는다.

원본: [Baseline Endpoint raw](results/m3/m3urban-20261010-endpoint-01/), [최종 checks](results/m3/m3urban-20261010-endpoint-01-checks/), [Urban C1 checks](results/m3/m3urban-20261010-endpoint-pi-release-01-checks/).

## 4. PI 제어 개발 — 기본값과 실제 FAIL 보존

Controller는 bounded PI(적분값을 제한하는 비례·적분 제어)이며 PID가 아니다. Kp=.55, Ki=.18, 적분±2, 기존 포화 시 저장 규칙·출력상한·조향을 유지한다.

| 정책 | 선택 이름 / 상태 |
|---|---|
| Baseline | `baseline` — **Controller 기본값 유지**, 기존 PI |
| Candidate 1 | `release_positive_on_target` — 목표 통과 시 양의 적분을 즉시 해제. 별도 보존, 직선 실제 성능 FAIL, 미채택 |
| Candidate 2 | `approach_rise_continuous` — 목표 접근·상승 추세에 따른 연속 양의 적분 억제. **이번 구현·오프라인 검증 완료, 실제 성능 NOT_VERIFIED** |

유효 actual 비교는 10/11 `m3pi-20261011-straight-baseline-05`와 `m3pi-20261011-straight-candidate-05`다. 둘 다 기능 PASS, 비교조건 유효, 서버 정상 종료. Candidate 1 성능 FAIL이며 Baseline 역시 아래 후보 성능목표를 충족한 것이 아니다.

| 기존 actual 15초창 | Baseline | Candidate 1 |
|---|---:|---:|
| GT 최고속도 km/h | 22.165569 | 21.827316 |
| GT>20km/h 시간 s | 3.500000 | 1.450000 |
| 최초 GT 목표도달 s | 4.500000 | 4.500000 |
| 도달후 GT MAE km/h | 1.454916 | 1.895795 |
| 도달후 GT RMSE km/h | 1.554276 | 2.096513 |
| 유의미 가속↔제동 전환 | 0 | 5 |

MAE는 평균 절대오차, RMSE는 제곱오차 평균의 제곱근이다. 공간/시간×센서/GT×두 오차지표의 **8개 비교 모두 C1 악화**. 목표 경계통과13→6이며 후보 기준2회를 넘는다. collision/INVALID/ABORT/SAFETY_STOP 각0, 명령549/570개, 각 종점속도0/0·1초 유지. 이 한 쌍으로 강건성·성공률을 주장하지 않는다.

확인된 계산 원인: 첫 적분 해제4.50초에는 GT21.278332km/h로 이미21을 초과했다. 양의 I1.800760을 없애면서 동일 입력의 throttle .195756 대신 brake .128381이 생겼다. 이후8.65/12.60초 해제가 반복됐다. 목표미달 체류7.00→9.05초와 오차 기여 악화를 재구성했다. 차량 엔진/기어·액추에이터 지연의 독립 원인은 미확정이며 ‘모든 진동이 변속 때문’이라고 단정하지 않는다. GNSS 차분속도의 구간평균 성격은 stale 증거와 다르다. [원인 분석·당시 수식 설계](docs/M3_PI_TRACKING_CAUSE_AND_NEXT_POLICY_2026-10-11.md).

actual 원본 [Baseline](results/m3/m3pi-20261011-straight-baseline-05/), [C1](results/m3/m3pi-20261011-straight-candidate-05/), [pair checks](results/m3/m3pi-20261011-straight-pair-04-checks/), [실행 보고서](docs/M3_PI_STRAIGHT_SESSION_REPAIR_ACTUAL_2026-10-11.md). pair 폴더명은04이지만 유효 주행은05다. 그 이전 RPC/관찰기/인자/UTC 창 검사 차단·실패도 원본대로 보존하며 성능 FAIL과 구분한다.

## 5. Candidate 2 이번 구현과 검증

현재·직전 센서속도와 실제 timestamp 차이 h로 부호 있는 상승률을 지수 필터링하고 양의 부분 a+만 사용한다. `e=목표−센서속도`, `w=clip((δ+Tp*a+−e)/δ,0,1)*clip(Tp*a+/δ,0,1)`. 양의 적분 유입을 `(1-w)`배로 줄이고 `w*(1-exp(-h/τI))` 비율로 양의 trial 잔량을 줄인다. 목표 통과 자체로 I를0으로 만들지 않는다. 상승이 약해지거나 하강하면 w가 줄어 정상 적분이 회복을 담당한다. P와 출력 산술은 유지하며 GT/미래입력은 없다.

고정 초기값: δ=.5m/s, Tp=.2s, 필터τa=.1s, 감소τI=.75s. 한 세트만 선택, 파라미터 탐색 없음. 정상dt.05에서 최대 잔량감소 약6.45%/cycle. dt·연속frame·시간일치·유한성 검증, stop/invalid/목표없음 및 목표변경의 새 상태 초기화가 있다. 기존 목표하향 시 I 처리와 모든 안전 우선권을 유지한다. 빠른 상승에서는 고정 폭보다 멀리서 억제될 수 있어 도달 지연 위험이 남는다.

**최종 오프라인 141 PASS, FAIL/ERROR/SKIP0, exit0**(신규15+관련126). 기본 PI/C1/Urban 신호·Endpoint/직선 Runner/평가기/예외·정리 회귀 포함. 기존1,119명령·timestamp·내부적분과 과거 metric/pair JSON 완전 동일. 최초 신규 부동소수 비교 FAIL1과 cp949 읽기 ERROR10은 로그를 남기고 신규 테스트 허용오차 및 프로세스 UTF-8 옵션으로 해결했다. 기존 테스트나 평가 기준을 완화하지 않았다.

저장 과거 입력에서 C2 명령을 재계산한 진단도 저장했다. 첫 통과에서 I1.215319가 남고 throttle .092443/brake0이 계산됐다. **과거 차량 궤적에 대한 명령 재계산일 뿐 C2 최고속도·MAE 개선 실측이 아니다**. 새 차량 모델·성능 예측 PASS 없음. 실제 C2/35km/h 모두 NOT_RUN·NOT_VERIFIED.

설정: [m3_pi_straight_candidate2.json](config/m3_pi_straight_candidate2.json), [핵심 테스트](tests/test_controller_approach_integral.py), [구현·수식·검사·actual 계획](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md), [이번 전체 오프라인 근거](results/analysis/2026-10-11-pi-candidate2-offline/).

## 6. 핵심 코드·데이터 흐름

```text
CARLA sensors → Adapter/collector → SensorEgoProvider(GNSS/IMU) → EgoState
RGB/Radar → 신호·lead 관측(source/frame/time/validity) → WorldState
Route + WorldState → 행동/신호·lead·곡률·endpoint 속도제약 → MotionTarget
Controller.step → ControlCommand → Adapter.apply_control → 다음 sensor tick
GT → 별도 평가·로그·차체 안전감독·종료 검사 (정상 제어 입력 대체 금지)
```

| 실제 파일 | 역할/주요 경계 |
|---|---|
| `src/autonomy/types.py`, `sensor_contract.py` | 내부 단위 m/m·s⁻¹/s/rad, Stamp/source/time/frame/validity와 데이터 계약 |
| `src/autonomy/localization.py` | `SensorEgoProvider.update` GNSS/IMU 자기상태·차분속도 |
| `src/autonomy/route.py` | `Route.project/at` 경로 투영·추종점. 범용 목적지 planner와 구별 |
| `src/autonomy/behavior.py`, `m3_urban.py` | `decide`, `constrained_target` 제약 합성·MotionTarget |
| `src/autonomy/m3_urban_ego.py` | `UrbanEgoControl.step`, 신호 cache/binding·경로/센서 상태 결합 |
| `src/autonomy/controller.py` | PI 세 정책, 조향, endpoint 속도 함수. C2는 명시적 파라미터 필수 |
| `src/autonomy/m3_urban_completion.py` | `termination_mode`, `EndpointCompletion` 평가용 완료·실패 원인 |
| `src/autonomy/adapters/m3_urban_ego.py`, `pi_straight_adapter.py` | Urban/직선 CARLA 경계. 객체를 코어 밖에서 변환 |
| `src/autonomy/m3_pi_straight.py`, `m3_pi_metrics.py`, `pi_trial_io.py` | 계획 비교/Controller 생성, 고정 지표·판정, 독점 생성 파일/partial 보존 |
| `scripts/run_m3_urban_ego.py`, `run_m3_pi_straight.py` | 실행 생명주기, 명령 시도/반환/완료 기록, finally 제동/cleanup/복원 |
| `scripts/evaluate_m3_pi_straight.py` | 저장된 새 두 run의 오프라인 비교. 프로세스 exit0만으로 성능 PASS 판단 금지 |

신호 관련성/사전관측 경계·fresh GREEN2·신호 누락/stale/UNKNOWN 정책은 유지한다. 앞차 대상 없음과 관측 실패를 구분한다. 기존 `MotionTarget`·bounded PI·gain/감속/분류 threshold·freshness·안전 감독은 이번 C2 작업에서 바꾸지 않았다. 직선 시험은 신호를 가짜 GREEN으로 만들지 않고 승인 경로의 정적 부재+live 중단 감독을 쓴다.

실행 도구: `scripts/start_m1_town02.ps1` launcher, `invoke_m3_pi_session.ps1` session, `m3_pi_session.py` precheck/run/assess, `invoke_m3_pi_preparation.ps1` 독립 PowerShell caller, `observe_m3_pi_preparation.ps1` 준비 관찰, `m3_pi_window.ps1` 소유 창 표시/종료. `Policy=baseline/candidate/candidate2`가 각 직선 JSON으로 연결된다. C2도 새 Baseline gate 없이는 시작 금지다.

중요 설정: `config/m3_pi_straight_baseline.json`, `m3_pi_straight_candidate.json`(C1), `m3_pi_straight_candidate2.json`, `m3_pi_straight_route.json`, `m3_pi_straight_criteria.json`. Urban은 `config/m3_urban_ego_only.json`, `m3_urban_ego_endpoint.json`, `m3_urban_ego_endpoint_pi_release.json`을 구분한다.

## 7. 다음 작업과 완료 기준

**다음 한 가지: 별도 승인 후 동일 현 소스의 fresh Baseline–Candidate 2 20km/h 직선 실제 비교 한 쌍.** 과거 baseline-05는 원인 참고용이며 새 소스와 공식 pair로 쓰지 않는다. 이번 승인 범위는 오프라인 구현·검증 및 V2 작성으로 소진했으며 실제 실행은 시작하지 않았다.

기존20 기준 유지: 40.1m/15초 두 창에서 GT·센서최고≤21km/h, GT>20≤1s, GT도달≤5s, GT도달 후 공간/시간×GT/센서×MAE/RMSE8개 모두 Baseline 이하. 불필요 제동(max(sensor,GT)≤19.5km/h에서 brake>0)0, 유의미 throttle↔brake(≥.01) 전환은 반개구간1초당4회 미만, 센서 목표 경계통과≤2. ±.5km/h1초 정착은 진단이며 필수 gate로 바꾸지 않는다. 유효조건·안전·명령·종점·정리·server exit도 필수다.

Baseline 기능/비교조건 실패면 Candidate를 실행하지 않는다. Candidate가 유효창에서 기준을 못 맞추면 성능 FAIL, 조건·주행 실패면 그 원인대로 별도 기록한다. 문턱 변경/표본 삭제/창 이동/자동 튜닝 재시도로 PASS를 만들지 않는다. 실행 계획/정확한 인자는 [이번 구현 보고서 5절](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md)에 있다.

이후20 통과·반복성 확인→Urban 신호/곡률/endpoint 회귀→25/30/35 단계별 기준 확정·실행. Urban lead는 곡선 거리/속도 인지 검증에 의존한다. ROS2 통신·ScenarioRunner/OpenSCENARIO 최소 실행 가능성은 이 작업들과 조기에 별도 점검하되 설치와 통합 완료를 구별한다. 남은 lane change/측후방·yield/pedestrian·ODD 및 두 환경 M5가 일정의 큰 위험이다. 팀원별 코드 이해·독립 재현·다른 사람 검토를 갖추되 이름/인원을 추정해 배정하지 않는다.

## 8. 개발 환경과 재개 방법

- 프로젝트: `C:/Users/thk0631/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex`. ZIP의 project/는 과거 사본이므로 현재 트리에 덮어쓰지 않는다.
- Windows CARLA 설치 `D:/CARLA/0.9.16`, 기존 서버 exe `D:/CARLA/0.9.16/CarlaUE4/Binaries/Win64/CarlaUE4-Win64-Shipping.exe`. Python `D:/CARLA/client-check/Scripts/python.exe`(3.12.14), 기존 client/server0.9.16. 이번에는 CARLA 모듈 import/Client/RPC로 다시 확인하지 않았다.
- 오프라인 검사에는 `-B -X utf8`, 프로젝트 내부 새 격리 TEMP/TMP를 사용한다. 기존 Windows 권한·전역 환경·OneDrive 설정 변경 없음. 핵심 import/테스트는 CARLA/ROS2 없이 동작해야 한다.
- 이전 lead/Combined 추론은 WSL 환경을 쓴 이력이 있으나 이번 직선 PI는 Windows·lead/추론 OFF다. 과거 gateway/weights/배포판 경로를 새 승인 없이 실행하지 않는다. 관련 정확한 버전·명령은 각 actual 보고서 참조.
- HEAD/main `8f9914a86d1f831563b457260b7f434609dbcb03`. **GitHub 실제 main NOT_VERIFIED**. 로컬 origin/main과 실제 원격이 같다고 가정하지 않는다. 이번 commit/push/stage/설치 없음.
- 작업 시작 tracked modified12/untracked138, Git 가시657파일. 기존 미커밋 작업을 보존하면서 이번 C2 관련 변경을 추가했다. 새 대화에서는 `git status`와 미커밋 차이·lock부터 다시 읽는다. 최종 변경/해시 목록은 [preservation-after.json](results/analysis/2026-10-11-pi-candidate2-offline/preservation-after.json)을 기준으로 확인한다.
- actual마다 fresh session, tick 주체 하나, dt.05/NO_CATCH_UP, 실제 창/콘솔·PID/exe/생성시각·포트 소유권, 지도·actor0·원본 설정을 확인한다. 자신이 만든 actor만 정리하고 설정/날씨/관찰자/지도 복원과 서버 정상 종료를 독립 확인한다. 과거 준비 게이트·PID·인자·서버 receipt 재사용 금지. Source manifest 변경 시 새 비교 기준점을 준비한다.

읽기 순서: **AGENTS.md → 이 V2 → PROJECT.md/STATUS.md/NEXT_ACTIONS.md → 이번 구현 보고서 → 필요한 실제 원본·V1**. STATUS 등의 상단이 현재이고 아래는 누적 과거다. 과거 자동화/실행 승인은 현 작업 권한이 아니다. 사용자 지시에서 새 범위를 확인하고 최소 작업부터 이어간다.

안전한 설정 확인 명령(시뮬레이터 호출 없음):

```powershell
& 'D:/CARLA/client-check/Scripts/python.exe' -B -X utf8 scripts/run_m3_pi_straight.py --config config/m3_pi_straight_candidate2.json
```

이번 테스트의 정확한141개 명령·1,119 재생 스크립트 및 결과는 [구현 보고서 3절](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md)에 있다. 산출물을 덮어쓰지 않도록 재검사에는 새 출력 경로를 쓴다.

## 9. V1·원본 보존과 운영

V1 [CHATGPT_HANDOFF.md](CHATGPT_HANDOFF.md)는 **519,340bytes / SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94`**를 유지한다. 상세 의사결정·실패·코드 수정·실험 이력이 필요할 때 V1과 원본 보고서를 함께 읽는다. V2에 요약했어도 원문은 삭제되지 않았다. 앞으로 V1에 새 결과를 계속 누적하지 않는다.

과거 성공/실패 result·config·tests를 성공으로 소급 수정하지 않는다. 원격 Git은 로컬 대용량 results의 전체 백업이 아니며 OneDrive 경로만으로 동기화 완료를 주장하지 않는다. [DEVELOPMENT_LOG](docs/DEVELOPMENT_LOG.md), [DECISIONS](docs/DECISIONS.md)는 누적 기록이며 발표 자료는 [PRESENTATION_EVIDENCE_PLAN](docs/PRESENTATION_EVIDENCE_PLAN.md)에 따라 구현·검증 수준을 구분한다. 새 기능은 모의 입력 PASS만으로 actual 완료로 부르지 않는다.
