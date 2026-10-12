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

# 2026-10-11 최신 — Candidate 2 오프라인 구현 완료 / 활성 HANDOFF V2

**OFFLINE IMPLEMENTED / CORE CHECKS PASS / actual NOT_RUN·성능 NOT_VERIFIED.** 새 정책 `approach_rise_continuous`를 Controller에 opt-in으로 구현했다. 센서속도·실제 시간 간격의 상승 추세와 목표 오차로 양의 적분 유입·잔량을 연속 억제한다. δ=.5m/s, Tp=.2s, τa=.1s, τI=.75s 한 세트를 고정했다. 기본 Baseline/Candidate1 이름·기존 Kp/Ki·조향·안전·신호·속도제약·종점 기준을 보존했다. 별도 Candidate2 JSON, Runner 진단 기록, 평가기 식별 및 session Policy 연결을 추가했다.

최종 핵심 **141 PASS / FAIL·ERROR·SKIP0 / exit0**(신규15+관련126). 저장된 Baseline 549/Candidate 1 570 총1,119개 명령·stamp·내부적분 및 과거 metric/pair 판정 완전 동일. 최초 신규 수치 비교FAIL1과 Windows cp949 읽기ERROR10은 원본 로그를 남기고 신규 수치 검사/프로세스 UTF-8 옵션으로 해결했다. 기존 테스트·평가 기준 변경0. 새 저장입력 명령 재계산은 C2 실제 속도/MAE 개선 증거가 아니다.

**최신 활성 인계: `CHATGPT_HANDOFF_V2.md`. `CHATGPT_HANDOFF.md`는 V1 과거 이력 보존용**이며 519,340bytes/SHA256 fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94를 유지한다. 앞으로 새 진행 결과는 V2에 기록한다. V1·기존 상태문서 과거 내용·실험 원본을 삭제하지 않았다.

기본 Baseline/후보1 미채택·성능FAIL/양쪽 직선기능PASS, Urban Baseline Endpoint actualPASS/Urban C1종합D, Overshoot·ROI OPEN, CurveLead RESEARCH/PAUSED, M3전체/M4/M5미완료 유지. 최종35km/h는 목표, 현재20은 중간검증이다. HEAD main/8f9914a86d1f831563b457260b7f434609dbcb03, 원격 main NOT_VERIFIED. 이번 CARLA서버/Client/RPC/주행·추론·설치·commit/push·Notion0.

구현·초기계수·검사·다음actual계획: `docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md`. 근거·최종 보존 대조: `results/analysis/2026-10-11-pi-candidate2-offline/`. 아래 과거 원문은 작성 당시 이력이다.

다음 한 가지: **별도 새 승인 후** 현 소스를 공통 동결한 fresh Baseline1회→조건 충족 시 Candidate2 1회의20km/h 직선 비교를 검토한다. 두 창의 최고21/GT초과1초/GT도달5초/추종8개/제동·전환·안전·종점 기준은 그대로다. 과거 실제 실행 승인·관찰 답변·source manifest·Baseline을 재사용하지 않는다. 이번에는 실행을 시작하지 않는다.

---

# 2026-10-11 최신 — 직선 PI 추종오차 분석·차기 정책 설계 완료

저장 baseline-05/candidate-05의1,119개 명령(stamp 포함)을 기존 Controller로 차이0 재현했다. 직접 기록과 재구성 P/I를 구분한다. 최초 해제4.50초에는 이미 GT21.278332km/h였다. I1.800760 해제로 PI가 동일 입력의+.195756(throttle)에서−.128381(brake)로 바뀐다. 이후 재축적·재해제8.65/12.60초가 확인됐다. 의미 있는 전환5회 전체를 분석했으며4.95초 throttle.002003의 strict전환은 기존.01기준에서 제외되는 이유도 남겼다.

시간창 도달후10.5초 중 목표미달7.00→9.05초. GT MAE의 초과구간기여−.327675보다 미달기여+.768555가 커서 총+.440880 악화됐다. ±.5km/h 누적체류는.25→.45초로 소폭 개선됐으나1초정착은 둘 다없다. 모든 안정성지표가 악화됐다고 단정하지 않는다. 센서구간평균과 급격한GT변화가 확인됐으며 엔진/기어·액추에이터 지연의 독립 기여는 미확정이다.

추천1개: 목표 접근·상승 추세에서 양의 적분 유입을 억제하고 잔량을 연속 감소시키는 opt-in 정책. 수학적 설계만 작성했으며 새 정책 구현·파라미터/Kp/Ki튜닝·새속도궤적 검증은 없다.20km/h 기존기준 우선 통과 후25→30→35 단계별 기준을 사전 확정한다.35도달·안정성 NOT_VERIFIED.

분석 무결성/오차기여8개 재합성 일치, 국소6검사PASS·exit0. CARLA서버/Client/RPC/주행·모델추론·설치·Git변경명령·Notion0. 기존소스/설정/평가기/raw 보존, 상태문서는 원문 바이트를 보존해 누적한다. 기본Baseline/후보1미채택·성능FAIL/양쪽기능PASS, Urban후보종합D, Overshoot·ROI OPEN, M3전체/M4/M5미완료 유지. remote main NOT_VERIFIED.

보고서: docs/M3_PI_TRACKING_CAUSE_AND_NEXT_POLICY_2026-10-11.md. 분석·CSV·그래프·검사·보존근거: results/analysis/2026-10-11-pi-tracking-cause/.

현재 단계: 분석·차기정책설계 완료. 새 후보 정책은 미구현이며 추가 실행 없이 사용자 확인을 기다린다.

---

# 2026-10-11 최신 — 직선 PI 실제 비교 확보 / 후보 성능 FAIL

**VALID_COMPARISON / Baseline·Candidate FUNCTIONAL_PASS / CANDIDATE_FAIL / SERVER_EXIT_PASS.** 실행 보조 연결을 수정하고 유효한 baseline-05/candidate-05 한 쌍을 확보했다. 종료 조건 A에 따라 추가 실행 없이 종료한다.

15초 GT 최고속도 22.165569→21.827316km/h, GT >20 지속시간 3.500000→1.450000초로 줄었고 최초 목표 도달은 모두4.5초다. 목표 도달 이후 공간·시간×센서·GT×MAE·RMSE 8개 비교는 모두 악화됐다. 15초 GT 추종 MAE1.454916→1.895795 / RMSE1.554276→2.096513km/h, 의미 있는 가속·제동 전환0→5, 센서 목표 경계 통과13→6이다. 후보는 최고21km/h·시간창초과1초·경계2회 기준 일부와 추종8개 기준에 실패했다. 기본 Controller Baseline/후보 미채택 유지, 한 쌍으로 통계적 강건성 주장 없음.

서버3/4회, Runner2/4회(Baseline1/Candidate1), 확인된 인프라 재시도1, 성능 재시도0, 강제종료0. 첫 baseline-04는 새 창 helper의 로컬/UTC 시각 비교 오류로 주행 전 차단됐다. 정확한 소유권 확인과 WM_CLOSE로 정상 종료한 뒤 UTC 비교를 수정하고18PASS/0FAIL/0ERROR/0SKIP·exit0을 확인했다. 두 실제 주행은 동일 frozen312소스를 사용했다. 각 Runner/서버/supervisor exit0, 마지막 관련 프로세스·포트0.

두 실행 collision/controlINVALID/ABORT/SAFETY_STOP 각0, 명령 Baseline549/549/549·Candidate570/570/570, 차체최소여유 각1.076416m. 종점 센서/GT거리 약0.248262/0.248739m, 속도0/0m/s를21표본1.000000015초 유지, cleanup/복원PASS. 실제 주행화면·sparseRGB·로그 연결 보존, 전체영상이라고 주장하지 않는다.

추가: scripts/invoke_m3_pi_session.ps1, scripts/m3_pi_session.py, scripts/m3_pi_window.ps1, tests/test_m3_pi_session.py. 기존308소스·설정·평가기·테스트 불변. 초기 import ERROR와 exit전달 FAIL, 첫actual 창오류 원본·수정 전 소스·재시도 결정을 보존했다. 상태문서5개는 종료 시 누적, 과거 원문 바이트 보존. HEAD main/8f9914a86d1f831563b457260b7f434609dbcb03 유지; remote main NOT_VERIFIED. Git변경명령·설치·보안변경·튜닝·Notion 없음.

과거 Urban Baseline Endpoint PASS, Candidate Urban 기능PASS/공식성능NOT_EVALUATED/종합D 및 pair-01/02/03 차단 원본은 그대로다. Overshoot·ROI OPEN, Curve Lead RESEARCH/PAUSED, M3 전체·M4/M5 미완료 유지.

보고서: docs/M3_PI_STRAIGHT_SESSION_REPAIR_ACTUAL_2026-10-11.md. 근거: results/m3/m3pi-20261011-straight-pair-04-checks/ 및 baseline-05/candidate-05 raw·checks·server, results/analysis/2026-10-11-pi-session-repair/. 최종 보존 대조: 해당 analysis의 preservation-after.json.

현재 단계: 직선 후보 성능 판단 완료(FAIL), 기본값 변경 없음. 다음 구현이나 actual은 시작하지 않는다.

아래는 이번 작업 이전 원문을 그대로 보존한 이력이다.

---

# 2026-10-11 최신 — 직선 PI pair-03 사전검사 차단 / 서버 미시작

**BLOCKED_PRECHECK / NOT_EXERCISED / NOT_RUN.** 이번 서버·준비 호출부/관찰기·Client/RPC·Baseline/Candidate Runner/주행·actor/tick·재시도는 각각 0회다. 이번 관찰 준비 답변은 받았으며 사용자 미응답으로 멈춘 것이 아니다.

소스·설정·스크립트·테스트 308개와 고정 준비 호출 템플릿, 직전 산출물 manifest 1,242개가 모두 일치했다. 그러나 기존 pair-02 supervisor/owned_window/runner_console/invoke_once는 -02 경로가 코드에 고정돼 있고, server_precheck도 과거 준비 결과 경로를 읽는다. 새 -03의 감독·정상 종료·RPC/콘솔 전체 연결은 고정되지 않았다. 직전 오프라인 검증은 준비 호출 경계의 검증이며 전체 실행 생명주기 완료로 확대하지 않는다.

사용자 승인문 2·13·15절의 미검증 변경 시 시작 금지와 새 helper 작성/수정 금지에 따라 **서버 시작 전에 중단**했다. 준비 caller/observer 자체의 새 실패나 RPC timeout/PI 오류가 아니다. 즉석 경로 치환·보조 코드 작성·준비 관찰 재호출 없이 실제 파일/계약을 조사했다. 기존 124 PASS와 Launcher 26 assertions는 과거 오프라인 결과이고 이번 재실행은 없다.

Windows 호스트 사전 OS 조회에서 관련 프로세스 0/포트 2000–2002 비점유, 기존 Python 3.12.14 64bit/설치 CARLA 메타데이터 0.9.16/PowerShell 7.6.5를 확인했다. 초기 제한 셸 CIM 접근 오류와 호스트 읽기 성공을 분리 기록했다. carla import/RPC 0. 실제 창·센서·속도·평가창·Endpoint/cleanup은 NOT_EXERCISED이며 서버/Runner exit는 미생성으로 해당 없음이다.

시작 main/8f9914a86d1f831563b457260b7f434609dbcb03, modified 12/untracked 파일 131/staged 0/lock 0. Git 가시 650개·선정 근거 1,807개·소스 308개를 고정했고 변경은 신규 보고서와 상태문서 5개 누적 및 새 감사 자료뿐이다. 문서의 이전 전체 바이트·기존 FAIL/PASS/result는 보존한다. 최종 수치는 새 preservation-after.json에 기록한다.

과거 pair-01/02 BLOCKED, RPC 진단 PASS, Urban Baseline Endpoint PASS, Urban Candidate 기능 PASS/성능 NOT_EVALUATED/종합 D를 유지한다. 기본 Controller Baseline/후보 미채택, Overshoot·ROI OPEN, Curve Lead RESEARCH/PAUSED, M3 전체/M4/M5 미완료, remote main NOT_VERIFIED다. 코드/설정/테스트/helper·Git 이력·설치·시스템·Notion 변경 0.

**다음 한 가지 제안:** 과거 helper 원본을 보존하고 Run ID/경로 입력과 새 준비 gate 소비를 연결한 전체 생명주기 호출을 오프라인 구현·통합검증한다. 현재는 제안뿐이며 미구현·미승인이다. 추가 actual이나 튜닝을 시작하지 않는다.

보고서: `docs/M3_PI_STRAIGHT_ACTUAL_PAIR_03_2026-10-11.md`. 근거: `results/m3/m3pi-20261011-straight-pair-03-checks/`. 아래 과거 원문은 전체 바이트를 보존한다.

---

# 2026-10-11 최신 — 준비 관찰기 실제 호출 경계 오프라인 검증 A

**A — OFFLINE ACTUAL INVOCATION PATH VERIFIED.** 실제 pair-02 호출 명령을 기록에서 확보하여 수정 전 오류를 재현했다. 독립 pwsh -NoProfile -File은 PASS였고, 실제 상위 구조의 & observer.ps1은 Write-M3NewJson 오류를 재현했다. 진단 복사본에서 함수가 이미 정의되어 있어도 closure 안에서는 Get-M3LiveSnapshot 조회가 먼저 실패하고 실패 저장의 Write-M3NewJson 조회가 다시 실패함을 확인했다. 과거 actual 최초 예외는 저장되지 않아 PRIMARY_ERROR_NOT_RECOVERABLE로 유지한다.

신규 scripts/invoke_m3_pi_preparation.ps1이 독립 PowerShell -File 실행과 인자 전달, stdout/stderr·exit 수집, JSON 파싱 및 준비 게이트를 담당한다. observer는 최초 오류를 저장 전에 stderr로 보존하고 2차 기록 오류를 분리하도록 catch만 보강했다. 포트 enum·PID·신원·fatal/crash·240/300초·Live OS 수집 및 제어·설정·평가기·launcher 정책은 변경하지 않았다. 부모 안에서 observer를 직접 &로 호출하지 않는다.

이번 최종 고유 검사 **124 PASS / FAIL·ERROR·SKIP 각 0 / exit 0**: 신규 통합 32 + 확정 명령 전체 1 + 기존 관찰기 66 + 관련 연결 25. 별도 launcher 1 script/26 assertions PASS는 합산하지 않는다. 첫 통합 26 PASS/6 FAIL은 테스트 명령 인용 오류·메타데이터 안전검사 오탐이며 당시 소스와 로그를 보존하고 테스트만 수정했다. 과거 553개는 재실행하지 않았다.

저장 OS 관측의 244.2390523초 준비 판정을 상위 gate.json까지 확인했으며 새 서버 성공이 아니다. Live 분기는 OS 읽기·시계 대역을 둔 격리 복사본으로 검사했다. 이번 서버·Client·RPC·actor·tick·주행·추론 각각 0회. 과거 pair-02 BLOCKED_PRECHECK/NOT_EXERCISED/NOT_RUN/SERVER_EXIT_PASS는 그대로다.

정확한 다음 호출 명령·SHA256·cwd·로그·게이트·검사 ID는 results/analysis/2026-10-11-pi-preparation-invocation-offline/next-actual-invocation-verified.json 및 .ps1.txt에 고정했다. 신규 Baseline/Candidate -03 경로 충돌 없음 확인. 템플릿은 실행 승인이 아니며 실제 시작 전 소스/경로와 사용자 준비를 재확인한다. 실제 상위 명령도 임의로 간소화하지 않는다.

기본 Controller Baseline/후보 미채택, 기존 Urban Baseline Endpoint actual PASS, Candidate Urban 기능 PASS/공식 성능 NOT_EVALUATED/종합 D, Overshoot·ROI OPEN, Curve Lead RESEARCH/PAUSED, M3 전체·M4/M5 미완료 유지. 원격 main NOT_VERIFIED, OneDrive Cloud OUT_OF_SCOPE. 기존 원문·실패 폴더 보존, Git 변경 명령·설치·시스템 변경 없음.

보고서: docs/M3_PI_STRAIGHT_PREPARATION_INVOCATION_OFFLINE_2026-10-11.md. 근거: results/analysis/2026-10-11-pi-preparation-invocation-offline/. 시작 HEAD main/8f9914a86d1f831563b457260b7f434609dbcb03, modified 12/untracked 128/staged 0/lock 0. 최종 보존 대조는 preservation-after.json에 기록한다. 아래 과거 원문을 전체 바이트로 보존한다.

현재 단계: 실제 준비 호출 경계의 오프라인 검증 완료. RPC·센서·주행 실제 검증은 새로운 승인 전까지 미실행이다.

---

# 2026-10-11 최신 — 준비 관찰기 반영 actual pair-02 / 호출 오류로 BLOCKED_PRECHECK

**서버 1회 / 준비 관찰기 LIVE 1회(exit 1) / 실제 Client·RPC·Runner·actor·tick·Baseline/Candidate 주행 각각 0회.** 검증된 scripts/observe_m3_pi_preparation.ps1을 사용했으나 Write-M3NewJson 함수를 찾지 못하는 오류로 중단했다. Codex가 검증된 독립 pwsh -File 대신 현재 PowerShell 안에서 & script.ps1으로 호출한 차이를 확인했다. 파일 해시뿐 아니라 실제 호출 문맥까지 일치시키지 못한 실행 연결 문제다. 호출 범위와 오류의 인과관계, 저장 실패 이전의 최초 예외는 추가 오프라인 재현이 필요하다. RPC timeout/서버 기동 실패/PI 오류로 분류하지 않는다.

준비 조건을 우회하거나 수정·재시도하지 않았다. 소유 서버 PID 14512 / Supervisor 25348, 생성 UTC 11:42:03.2519712Z. 실패 후 최초 기록된 LISTEN은 11:42:43.1833061Z(생성 후 약 39.9313초)이며 실제 포트 개방 순간을 의미하지 않는다. 240초 준비 관찰 미완료, 실제 지도·차체·센서 READY·주행 기능 NOT_EXERCISED. 원본 준비 폴더에 관측 JSON이 없으며 stderr와 외부 종료 코드 1을 보존했다.

WM_CLOSE 1회 / 강제종료 0 / 자동재시도 0. 서버 exit 0, Supervisor exit 0, 종료 후 관련 프로세스 0·포트 0 확인. **실험 유효성 BLOCKED_PRECHECK / 기능 NOT_EXERCISED / 후보 성능 NOT_RUN / 서버 SERVER_EXIT_PASS.** Candidate는 NOT_RUN_BASELINE_GATE_FAILED다. 속도·도달시간·오차·진동·종점 및 세 평가창의 실제 자료가 없어 평가기/비교 그래프를 생성하지 않았다.

시작 main/8f9914a86d1f831563b457260b7f434609dbcb03, modified 12/untracked 127/staged 0/lock 0. 최종 검증 소스·설정·스크립트·테스트 306개 일치와 새 helper manifest를 확인했다. 기존 제어·설정·평가기·launcher 변경 없음. 이전 91개/553개 PASS와 과거 actual 원본은 보존하고 이번 LIVE 호출 성공으로 확대하지 않는다. 최종 보존 대조는 새 pair-02-checks/preservation-after.json에 있다.

Controller 기본 Baseline/후보 미채택, 기존 Urban Baseline Endpoint actual PASS, Candidate Urban 기능 PASS/성능 NOT_EVALUATED/종합 D 유지. Overshoot·ROI OPEN, Curve Lead RESEARCH/PAUSED, M3 전체·M4/M5 미완료, 원격 main NOT_VERIFIED, OneDrive Cloud OUT_OF_SCOPE. Git 변경 명령·설치·튜닝·Notion 갱신 없음.

보고서: `docs/M3_PI_STRAIGHT_ACTUAL_PAIR_RETRY_2026-10-11.md`. 근거: `results/m3/m3pi-20261011-straight-pair-02-checks/`, `m3pi-20261011-straight-baseline-02-checks/`, `m3pi-20261011-straight-baseline-02-server/`, `m3pi-20261011-straight-candidate-02-checks/`. 아래 과거 원문은 전체 바이트를 유지한다.

현재 단계: 새로운 준비 호출 오류로 actual 중단, 서버 정상 종료 완료. 이번 비교시험으로 후보 개선 여부를 판단할 수 없다.

---

# 2026-10-11 최신 — 준비 관찰기 정규화 수정 / A OFFLINE PREPARATION OBSERVER FIX VERIFIED

저장 OS State=2(System.Int64)를 문자열 Listen과 비교한 원본 오류를 재현했다. 실제 TCP enum 메타데이터로 정규화하는 재사용 코드 `scripts/observe_m3_pi_preparation.ps1`와 신규 검사 `tests/test_m3_pi_preparation.ps1`를 추가했다. 과거 results 안의 start_session.ps1/os_check.ps1은 수정하지 않았다. 원본값과 정규화 결과를 함께 남기고 포트·PID·프로세스 신원·fatal/crash·240/300초 정책을 유지한다.

최종 신규 고유 66개 + 관련 연결 회귀 고유 25개 = 91개 PASS, FAIL/ERROR/SKIP 각 0, 두 프로세스 exit 0. 기존 launcher 1개 스크립트의 assertion 26개 PASS/exit 0은 합계에 더하지 않는다. 초기 재현 추출/테스트 ID/명령 경로 오류 로그도 보존했다. 이전 553개 PASS는 역사적 결과이며 이번에 재실행하지 않았다.

저장 19개 생명주기 관측을 검사했고 실제 공유 루프·CLI Replay는 startup 관측 13개에서 서버 생성 후 244.2390523초에 SERVER_PROCESS_READY_FOR_RPC_PROBE/exit 0을 반환했다. 최초 기록된 LISTEN은 생성 후 20.9641708초이며 정확한 포트 개방 순간으로 해석하지 않는다. PORT_LISTEN_CONFIRMED와 준비 완료, 실제 RPC_VERIFIED는 별개다. 이번 RpcStatus는 NOT_VERIFIED다.

이번 서버 시작·실제 Client·RPC·actor·tick·주행 각각 0회. 이전 파일럿 BLOCKED_PRECHECK/NOT_RUN과 관찰기 exit 1, 서버 정상 종료 원본을 보존한다. 기존 Endpoint actual PASS, Candidate Urban 기능 PASS/성능 NOT_EVALUATED/종합 D, 이전 RPC PASS 및 이전 실패는 변경하지 않는다. Controller 기본 Baseline/후보 미채택, Overshoot·ROI OPEN, Curve Lead RESEARCH/PAUSED, M3 전체·M4/M5 미완료 유지. 원격 main NOT_VERIFIED.

보고서: `docs/M3_PI_STRAIGHT_PREPARATION_OBSERVER_OFFLINE_2026-10-11.md`. 근거: `results/analysis/2026-10-11-pi-preparation-observer-offline/`. 시작 HEAD main/8f9914a86d1f831563b457260b7f434609dbcb03, modified 12/untracked 124/staged 0/lock 0. 최종 변경·해시 대조는 해당 근거의 preservation-after.json에 기록한다. 아래 과거 원문은 바이트 단위로 보존한다.

현재 단계: 준비 관찰 보조 코드 오프라인 수정 완료. 실제 RPC·센서 READY·직선 PI 주행 검증은 다음 새 승인 전까지 미실행이다.

---

# 2026-10-11 최신 — 연결 수정 반영 파일럿: 준비 관찰 보조 코드 오류 / BLOCKED_PRECHECK·NOT_RUN

**서버1회 / Baseline0회 / Candidate0회 / 실제Client·RPC·actor·tick·주행 각각0. 자동재시도0.** 이번 actual 승인을 받고 새 소스304개 manifest와 환경을 대조한 뒤 Baseline용 서버를 시작했지만, Codex가 이번에 작성한 준비 관찰 보조 스크립트의 자료형 비교 오류로 실행 전 중단했다. 직접 원인은 CONFIRMED_EXECUTION_HELPER_PORT_STATE_SERIALIZATION_MISMATCH다.

포트는 실제로 생성 후20.964초부터 PID27432 소유 LISTEN이었다. OS JSON의 State=숫자2를 관찰기가 문자열 Listen과 비교해 ready=False로 잘못 처리했다. “포트가 열리지 않았다”는 진행 안내는 오류였으며 사용자에게 정정했다. 새 CARLA RPC timeout이나 Runner/PI 실패가 아니다. 저장 원본·열거형 확인으로 원인을 검증했고 실패 코드를 고쳐 재시도하거나 과거 판정을 PASS로 바꾸지 않았다.

준비 관찰은 300초 한도 도달로 exit1. 기존 WM_CLOSE 정상 종료1회 후 서버 exit0 / Supervisor exit0 / 관련 프로세스0 / 포트해제를 확인했다. 강제종료0. 실제 지도·차체·센서READY·제어·평가창·종점은 NOT_EXERCISED이며 서버 정상 종료를 기능 PASS로 대신하지 않는다. Candidate는 CANDIDATE_NOT_RUN_BASELINE_GATE_FAILED, 후보 성능 NOT_RUN. 속도·추종 수치나 비교 그래프는 자료가 없어 생성하지 않았다.

기존 생산 소스·설정·테스트304개, 기준·평가기 해시 유지. 과거553개 PASS는 저장 검증이며 이번 신규 PowerShell 관찰기까지 검증했다는 뜻이 아니다. 이전10/11 RPC PASS·E/NOT_RUN·오프라인A,10/10 RPC timeout,Endpoint PASS,Candidate Urban 기능PASS/성능NOT_EVALUATED/종합D 보존. 과거 RPC timeout 직접원인 NOT_CONFIRMED. Controller기본Baseline/후보미채택, Overshoot·ROI OPEN, Curve Lead RESEARCH/PAUSED, M3전체·M4/M5미완료, 원격main NOT_VERIFIED 유지.

보고서: `docs/M3_PI_STRAIGHT_ACTUAL_PAIR_2026-10-11.md`. 근거: `results/m3/m3pi-20261011-straight-pair-01-checks/` 및 `straight-baseline-01-checks/`, `straight-baseline-01-server/`, `straight-candidate-01-checks/`. 시작 main/8f9914a86d1f831563b457260b7f434609dbcb03, modified12/untracked123/staged0/lock0. 과거 원문은 아래에 그대로 보존한다.

현재 판정은 BLOCKED_PRECHECK / 기능 NOT_EXERCISED / Candidate NOT_RUN, 서버 정상종료 PASS다. 더 이상 서버나 Runner를 시작하지 않는다.

---

# 2026-10-11 최신 — 직선 PI 연결 인자 오프라인 검증 A / actual NOT_RUN

**A — OFFLINE CONNECTION WIRING VERIFIED.** 새 승인 범위인 오프라인 수정·회귀검증만 수행했다. `--host`, `--port`, `--connect-timeout` 전체 지정/전체 생략을 지원하고, 같은 설정을 pre snapshot → 상속된 Adapter.connect → post snapshot에 전달한다. 공용 SessionObserver에 port/RPC timeout opt-in만 추가했다. 옵션 생략 시 기존 localhost:2000, snapshot 상한30초 / connect10초, 호출 순서와 예외 처리 유지. CarlaAdapter.connect·Controller·JSON·신호·센서·tick·cleanup 시간제한은 불변이다.

기존 직선35 PASS 후 신규25 검사에서 테스트의 잘못된 로그 키 참조로 ERROR1/exit1을 발견했다. `motion_target`을 실제 `target`으로 고친 뒤 신규25 PASS/exit0, 기존 회귀528 PASS/exit0. 고유 **553 PASS / FAIL0 / ERROR0 / SKIP0**이며 35개 중복 및 반복 실행을 합산하지 않았다. 첫 오류 로그 보존. Baseline 저장167개 명령/timestamp 재현 PASS, 두 JSON 차이는 적분정책 하나, 기준·평가기 SHA256 불변이다. 이번 결과는 합성 입력/외부 경계 대역의 오프라인 검증이며 속도 개선이나 실서버 연결 성공이 아니다.

생산 코드 수정은 `scripts/run_m3_pi_straight.py`, `src/autonomy/adapters/m1_session_adapter.py` 두 파일, 신규 테스트는 `tests/test_m3_pi_connection.py`다. 명시적 모드의 요청값·전달값·관측 적용값·adapter 보고 endpoint를 구분하고 실제 네트워크 검증은 NOT_VERIFIED로 둔다. pre 실패의 post 미실행 사유와 connect/prepare/주행/cleanup/저장/post 예외를 보존하며 주소 우회 재시도는 없다.

서버/실제Client/실제RPC/actor/tick/주행 각각0. Git stage/commit/push 등·설치·튜닝·추론·Notion·OneDrive 설정 변경0. HEAD main/8f9914a86d1f831563b457260b7f434609dbcb03, 원격main NOT_VERIFIED 유지. 과거10/11 RPC PASS와 E·NOT_RUN,10/10 timeout,Endpoint actual PASS,Candidate Urban 기능PASS/성능NOT_EVALUATED/종합D 보존. 기본Baseline/후보미채택, Overshoot·ROI OPEN, Curve Lead RESEARCH/PAUSED, M3전체·M4·M5미완료 유지.

보고서: `docs/M3_PI_STRAIGHT_CONNECTION_OFFLINE_2026-10-11.md`. 새근거: `results/analysis/2026-10-11-pi-straight-connection-offline/`의 before/backup/시험로그/verification-summary/preservation-after/output-manifest. 기존 원문은 아래에 그대로 보존한다.

다음 actual은 미승인 상태로 중지한다. 현재 A는 연결 인자의 오프라인 전달 구조 판정이다.

---

# 2026-10-11 최신 — 직선 actual 승인 후 정적 사전검사 차단 / E·NOT_RUN

**E — BLOCKED_PRECHECK / NOT_RUN.** 사용자가 Baseline1회→유효성/안전/정리 게이트 통과 시 Candidate1회, 서버최대2개를 새로 승인했으나, 시작 전 연결 계약 대조에서 차단했다. 이번 서버/Client/RPC/runner/actor/tick/실제주행은 각각0회다. Candidate는 CANDIDATE_NOT_RUN_BASELINE_GATE_FAILED이며 이유는 Baseline 실행 전 공통사전검사 차단이다. 실제 안전·기능 FAIL이나 새RPC timeout으로 분류하지 않는다.

승인 조건은 Windows호스트의 127.0.0.1:2000/timeout30초다. 실제 runner의 pre/post snapshot은 localhost 고정(50/126행), adapter는 a.connect() 무인자(53행)여서 상속된 CarlaAdapter.connect의 localhost:2000/10초를 사용한다. CLI는 config/output/actual-authorized만 있고 JSON에 연결키가 없으며 미정의키를 거부한다. 기존 보조 실행기도 이를 바꾸지 않는다. localhost와127.0.0.1의 동등성을 가정하거나 factory/monkey patch로 몰래 변경하지 않았다.

사용자 승인문3절의 “코드·설정 변경이 필요한 경우, 승인 없이 수정하지 말고 BLOCKED_PRECHECK로 보고” 조건을 적용했다. 서버OS/240초관측/LIVE_PRECHECK·센서READY·화면준비·actual은 진행하지 않았다. 사용자 관찰준비도 요청하지 않았다. 실제 성능자료가 없어 그래프/속도/오차/종점 성공을 만들지 않았다.

최종 오프라인 tests-04-final/result.json에 기록된 source/config/script/test303개와 현재 SHA256은 전부 일치한다. 과거35PASS/exit0는 저장결과 확인이며 이번재실행이 아니다. 두 JSON의 값 차이는 controller_integral_policy 하나다. 기준파일SHA bbad24ab2ce7c10f1e18209a46d4fa58489802ed824f411292f96cf84752535c, 평가기SHA 51b740f2034dc2e4d6132da5f5f99484e3760e7d16d4e10fe8d142bee9f90d92 유지.

10/11 RPC_READ_ONLY_PASS/SERVER_EXIT_PASS는 유지하며 근본원인은 NOT_CONFIRMED다. 과거10/10 직선실패원본, Baseline Endpoint PASS, Candidate Urban 기능PASS/공식성능NOT_EVALUATED/종합D 보존. 기본Controller Baseline/후보미채택, Overshoot·ROI OPEN, Curve Lead RESEARCH/PAUSED, M3전체·M4·M5미완료, 원격main NOT_VERIFIED, OneDrive클라우드 OUT_OF_SCOPE 유지.

시작HEAD main/8f9914a86d1f831563b457260b7f434609dbcb03, modified11/untracked120/staged0/lock0. Git가시639파일·소스303개·선정증거192개 대조와 문서5개 이전바이트 보존을 수행한다. 새근거는 results/m3/m3pi-20261011-straight-pilot-checks/에만 기록하며 actual/server폴더는 만들지 않았다. 코드/설정/기존테스트 변경0, 설치/튜닝/Git변경명령/Notion0.

[연결 차단 근거·미실행 항목·파일 보존·최소 수정안](docs/M3_PI_STRAIGHT_ACTUAL_PILOT_2026-10-11.md)

**다음 행동 하나:** 직선 runner에 명시적 host/port/connect timeout 전달과 전후 snapshot 동일host 사용을 위한 최소 오프라인 수정·회귀검증만 승인할지 검토한다. 공용 기본값·cleanup/tick timeout·제어/센서/평가기준을 유지하는 구체안은 보고서7절에 있다. 현재 미승인으로 수정하지 않았으며, 수정 후 actual도 새 소스해시와 함께 다시 확인받는다. 추가실행 없이 멈춘다.

---

# 2026-10-11 최신 — 단일 버전 RPC A: 읽기 전용 PASS / 서버 정상 종료

**RPC_READ_ONLY_PASS / SERVER_EXIT_PASS.** 새 사용자 승인에 따라 m3rpc-20261011-version-only-01 전용 서버1회·Client1회·get_server_version1회만 수행했다. 차량/센서생성0, tick0, 실제주행0, 자동재시도0. 과거 RPC timeout 직접 원인은 NOT_CONFIRMED, 재발방지 NOT_VERIFIED이며 이번 조건의 연결 확인과 구분한다.

Windows호스트 D:/CARLA/client-check/Scripts/python.exe, Python3.12.14 64bit, 실제 carla 경로 D:/CARLA/client-check/Lib/site-packages/carla/__init__.py. 기존 Default launcher/CaptureLogs 고정, 서버·검사 동일호스트 실행문맥, 127.0.0.1:2000/timeout30초. 서버PID17376/생성UTC03:49:32.2885748, Supervisor24172, 생성후241.505906초에 요청하여 client/server0.9.16 응답. 포트2000 최초관측은 생성후11.589752초이며 정확한 Listen 전환시각은 아니다. OS타임라인48개·fatal/GPU패턴0·기존CrashContext메타정보동일.

원본 monotonic 응답시간0.0초는 GetTickCount64 해상도15.625ms의 한계이며 지연0을 뜻하지 않는다. UTC기록간격3.001ms에는 파일쓰기/처리가 포함되므로 순수RPC시간으로 제시하지 않는다. 수치보정을 위해 재호출하지 않았다. 과거 실패와 주소·실행문맥·대기조건이 동시에 달라 직접 원인을 확정하지 않았다. 공용소스·설정·제어정책 변경0.

소유신원 재확인 뒤 WM_CLOSE1회, 서버EXIT_OBSERVED/ExitCode0, Supervisor/Client프로세스exit0, 03:53:37.3051100UTC 관련프로세스0/포트2000–2002해제 확인. 강제종료0. 지도조회/변경·world API·actor·TrafficManager·실제주행은 하지 않았다. RPC PASS를 센서READY/Endpoint/PI성능 PASS로 확대하지 않는다.

Baseline Endpoint actual PASS, Candidate Urban 기능PASS/공식성능NOT_EVALUATED/종합D, 기존직선파일럿BLOCKED_PRECHECK/NOT_RUN 및 Baseline·Candidate actual각0회 유지. 기본Controller Baseline/후보미채택, Overshoot·신호ROI OPEN ISSUE, Curve Lead RESEARCH/PAUSED, M3전체·M4·M5미완료. GitHub원격main NOT_VERIFIED, OneDrive클라우드 OUT_OF_SCOPE.

시작HEAD main/8f9914a86d1f831563b457260b7f434609dbcb03, modified11/untracked119/staged0/lock0. 기존Git가시638개·source/config/script/test303개·선정증거143개를 시작해시와 대조한다. 문서5개의 이전바이트를 보존하며 새 결과만 누적한다. 실제시험원본/과거PASS·FAIL은 변경하지 않는다. 새진단 전용스크립트는 results/diagnostics/m3rpc-20261011-version-only-01-checks/ 안에만 있으며 기존테스트재실행·설치·튜닝·Git stage/commit/push·Notion0.

[단일 요청·실행환경·시각·원인등급·종료·보존 결과](docs/M3_PI_STRAIGHT_RPC_DIAGNOSTIC_RESULT_2026-10-11.md)

**다음 행동 하나:** 새 공통 사전검사와 직선 Baseline1회→안전/자료조건 충족 시 Candidate1회의 최대한쌍 actual 파일럿을 별도로 승인할지 검토한다. 실제지도/차체/physics/센서READY/초기조건/관찰준비/단일tick/정리 검증과 기존고정평가기준을 유지해야 한다. 이번승인으로 주행을 시작하지 않으며 자동후속작업 없이 멈춘다.

---

# 2026-10-10 최신 — 직선 PI RPC 기존 기록 분석·진단계획만 완료

**PLAN_ONLY / NOT_EXECUTED. RPC 장애 NOT_RESOLVED / NOT_VERIFIED, 직접 원인 NOT_CONFIRMED.** 이번 사용자 승인은 저장 기록·현재 소스 조사와 계획 문서 작성뿐이다. 서버 시작·CARLA import·Client 생성·RPC·actual·모델 추론·테스트 재실행은 각각 0회다. 코드·설정·환경·Git 이력 변경 없이 문서와 보존 감사만 작성했다.

직전 Endpoint 재검증은 사용자가 다시 보낸 임시폴더/Endpoint 오프라인 승인에 따른 별도 작업이었다. 동일29개=28PASS/1SKIP, Endpoint포함72개=71PASS/1SKIP, FAIL/ERROR0, exit0 기록을 유지하며 이번에 재실행하지 않았다. 해당 재검증은 RPC 연결을 확인한 일이 아니며 별도 새 RPC 진단 결과는 확인되지 않았다. 과거 실제 실행 승인/관찰 준비 답변은 재사용하지 않는다.

실패 파일럿은 첫 get_server_version(localhost:2000)에서 timeout30000ms/검사exit1. 지도 조회·spawn·tick·두 주행 이전이며 서버PID8984의 WM_CLOSE/exit0/포트해제는 별도 성공이다. B의 서버/검사 실행 문맥 차이와 서버 준비/응답성이 원인 후보지만 확정하지 않았다. A/B는 Windows Python3.12.14 64bit·동일실행파일을 사용했고 로그 수집 옵션은 달랐다. A의 저장 성공precheck 첫server_version은 생성후234.077초, B는 요청 시작시각/간격 미기록이다. A의 서버 최초 요청시각 또는 필수 준비시간을 뜻하지 않는다.

권장 후속 범위는 새 소유서버 최대1회 → Windows호스트 D:/CARLA/client-check/Scripts/python.exe, 127.0.0.1:2000, timeout30초, get_server_version1회 → 신원 재확인/WM_CLOSE 정상종료·포트해제다. 기존 launcher/옵션을 보존하고 생성후240초/준비한도300초의 수동 OS관측 계획을 제안한다. 기존 snapshot 검사기는 world/map까지 호출하므로 사용하지 않는다. 재연결/지도/actor/tick/주행은 제외하며 현재 미승인이다. RPC결과와 서버정리를 나눠 기록하고 종료미검증은 SERVER_EXIT_FAILURE가 우선한다.

Baseline Endpoint actual PASS, Candidate Urban 기능PASS/성능NOT_EVALUATED/종합D, 직선파일럿BLOCKED_PRECHECK/두actual0회, 기본Controller Baseline/후보미채택, Overshoot·ROI OPEN, Curve Lead RESEARCH/PAUSED, M3전체·M4·M5 미완료를 유지한다. 원격main NOT_VERIFIED, OneDrive OUT_OF_SCOPE, 설치/튜닝/commit/push/Notion0.

시작HEAD main/8f9914a86d1f831563b457260b7f434609dbcb03, modified11/untracked118/staged0/lock0. 기존Git가시637파일·소스303개·선정증거143개를 시작해시와 대조하며 누적문서4개의 이전바이트를 보존한다. 감사근거는 results/analysis/2026-10-10-rpc-diagnostic-plan-01/preservation-after.json이다. 과거PASS/FAIL/result는 수정하지 않는다.

[실패단계·A/B/C 비교·단일 진단절차·판정·Git 보존 계획](docs/M3_PI_STRAIGHT_RPC_DIAGNOSTIC_PLAN_2026-10-10.md)

**다음 행동 하나:** 보고서를 검토한 뒤 새서버최대1회+버전RPC1회+정상종료만 승인할지 결정한다. 승인 전 자동 시작하지 않으며 이번 계획은 구현/연결 성공 기록이 아니다.

---

# 2026-10-10 최신 — Endpoint 현재 구현 오프라인 재검증 완료

사용자가 재요청한 범위는 임시폴더 ERROR12 재확인과 Endpoint 종료 조건 분리의 오프라인 구현·검증까지다. 현재 종료 분리는 이미 구현돼 있어 재구현/되돌리기 없이 새 검사만 수행했다. **동일29개=28PASS/FAIL0/ERROR0/SKIP1, Endpoint 포함72개=71PASS/FAIL0/ERROR0/SKIP1, 각각 exit0.** 29개 ID가 원 로그와 완전 일치하며 과거ERROR12 전부 이번PASS다. 29개는72개에 포함된다. SKIP1은 이전과 같은 명시적 설치 지도 검사다.

프로젝트 내부 새 격리 TEMP/TMP/TMPDIR를 검사 프로세스에만 지정했다. 과거 실패 temp 경로는 없어 정확한 ACL 원인은 여전히 미확정이며 시스템 기본 temp를 복구했다고 주장하지 않는다. Windows 권한·전역환경·OneDrive 설정 변경0. CARLA/ROS2/모델 import를 차단했고 시도0, **이번 서버/Client/주행/추론0**이다.

기본 b_stop은 기존 B RED 종료와 fallback을 보존한다. endpoint는 명시적 전용 설정이며 B 정지만으로 성공하지 않는다. fresh GREEN2/신호 통과 뒤 정상 종점 제동, 센서·GT 각각평면/잔여거리≤0.5m, 속도≤0.2m/s, 연속시각≥1s, 차체·명령 적용·정리/복원을 모두 요구한다. 관련Endpoint22개 테스트PASS. GT 제어 대체, gain/감속/HSV/freshness 변경0. 기능 source/config/test303개 모두 작업 전과 동일하며 새 설계 변경은 없다.

기존10/10 Baseline Endpoint actual PASS와 후보Urban 기능PASS/성능NOT_EVALUATED/종합D,10/2제한PASS·01FAIL,10/3DEMO를 보존한다. 직선PI의RPC precheck BLOCKED/두 주행0회도 그대로이며 이번 재검증으로 해결되지 않았다. 기본Controller는Baseline,overshoot/ROI OPEN,curve lead RESEARCH/PAUSED,M3전체/M4/M5미완료다.

HEAD main `8f9914a86d1f831563b457260b7f434609dbcb03`, 시작modified11/untracked117/staged0/lock0. 원격main NOT_VERIFIED/OneDrive OUT_OF_SCOPE,commit/push/설치/튜닝/Notion0. 기존636개파일·별도증거82개와 과거FAIL/원테스트10개 해시를 대조한다. 문서4개는 이전바이트를 보존해 누적하고 기능파일은 수정하지 않았다.

보고서: [Endpoint 재검증](docs/M3_URBAN_ENDPOINT_OFFLINE_RECHECK_2026-10-10.md). 새 검사근거: `results/resume/2026-10-10-endpoint-offline-recheck-02/`의 `same-29/result.json`, `endpoint-72/result.json`, `contract-review.json`, `preservation-after.json`.

**지금 사용자 행동 하나:** 재검증 보고서와 추가actual 단일 시나리오 계획을 검토한다. 기존Endpoint actual이 존재하므로 추가 실행은 별도회귀이며 최초검증으로 되돌리지 않는다. RPC연결·실제지도·센서·차체·새세션/화면 확인은 별도승인 뒤 진행할 선행조건이다. 이번 요청은 RPC진단이나 actual승인이 아니며 자동 후속작업 없이 멈춘다.

---

# 2026-10-10 직선 PI 파일럿 사전검사 중단 — BLOCKED_PRECHECK / NOT_RUN

이번 최대 Baseline 1회 + Candidate 1회 승인은 공통 검사에서 중단했다. **Baseline 실제 주행 0회 / Candidate 실제 주행 0회**다. 준비용 전용 CARLA 서버 1회 시작 후 첫 `get_server_version()`에서 30초 RPC timeout(exit 1)이 발생했다. 차량·센서 생성/지도 변경/world.tick/runner/양의 throttle은 0회다. Candidate는 `NOT_RUN_BASELINE_GATE_FAILED`, 후보 성능은 NOT_RUN이다. 원인은 NOT_CONFIRMED이며 서버와 검사기의 실행 환경 차이를 우선 진단해야 한다.

303개 소스·설정·테스트 SHA256이 최종 오프라인 검사와 일치하고 설정 차이는 적분 정책 하나다. 기존 528개 고유 테스트 범위/최종35 PASS/저장167명령 회귀는 이전 오프라인 근거이며 이번 재실행이 아니다. 실제 차체·physics·센서 READY·초기조건과 고정 평가창은 미검증/미실행으로 유지한다.

서버 PID8984를 실행파일·생성시각·포트 소유권으로 확인하고 WM_CLOSE 1회로 정상 종료했다. 서버 exit0, 관련 프로세스0/포트 해제 확인. 강제종료·재시도·추가 주행 없음. `src/scripts/config/tests` 변경0, 기존 근거/미커밋 작업/과거 판정 보존. HEAD main `8f9914a86d1f831563b457260b7f434609dbcb03`; 원격 main NOT_VERIFIED, OneDrive OUT_OF_SCOPE.

10/10 Baseline Endpoint PASS와 후보 Urban 기능 PASS/공식 성능 NOT_EVALUATED/종합D를 유지한다. 기본 Controller는 Baseline, Overshoot/신호 ROI OPEN, 곡선 lead RESEARCH/PAUSED, M3 전체·M4·M5 미완료다. 속도·추종·제동 개선 효과에 대한 새 실측 결론은 없다.

**다음 행동 하나:** 차량 주행 없이 새 소유 서버1회 + 동일 호스트 실행 환경에서 읽기 전용 localhost RPC 진단1회 + 정상 종료만 승인할지 검토한다. 자동 반복·설치·제어 수정은 포함하지 않는다. 진단 뒤 직선 주행 재개는 별도 확인한다. 현재 승인으로 자동 재개하지 않는다.

상세: [신규 보고서](docs/M3_PI_STRAIGHT_PILOT_2026-10-10.md). 증거: `results/m3/m3pi-20261010-straight-pilot-checks/final-assessment.json`, `preservation-after.json`; 형식은 새 직선 파일럿 판정이며 과거 Urban 재판정이 아니다.

---

# 2026-10-10 최신 — 직선 PI 비교시험 오프라인 구현·검증 완료 / actual NOT_RUN

Town02 road12/lane-1/section0/junction-1, 정규 s25→145의 241점·120.005856088m 경로를 로컬 carla.Map으로 검사했다. 해당 road 신호 항목0, dense 0.25m 연결·전체 차체 계획 검사 최소여유1.075906274m, 지도경사0, 기존 곡률 cap20km/h 유지. 40.1m 측정 종료 뒤79.905856088m가 남고 기존 endpoint cap 시작은109.467790245m다. 실제 actor·stop waypoint·차량 물리·센서 준비는 LIVE_PRECHECK_REQUIRED다.

기존 Controller/Behavior/Localization/ROI/HSV/GREEN2/freshness/Urban runner/성공설정 수정0. 시험 전용 source5·script2·config4·test/support5를 추가했다. 같은 runner/공용 Controller에서 controller_integral_policy의 baseline 또는 release_positive_on_target만 선택한다. GT는 평가·중단 감독에만 쓴다. source/route/criteria/실제 물리/초기 상태의 쌍 조건을 검사하며 Controller를 독립 초기화한다.

측정 원점은 첫 정상 양의 throttle 적용 cycle의 센서 진행량/시뮬레이션 timestamp다. 상대0~40.1m 공간창, 고정0~15초 보조창/10~15초 후기창을 분리했다. ZOH 시간 가중 오차·초과시간·도달·명령 전환, 새 Baseline 대비8개 추종 비교를 구현했다. 21km/h는 후보 성능 기준이며 Baseline 중단/clamp가 아니다. 미도달은 성능 FAIL, 교란/누락은 조건 미성립으로 구분한다. 종점 정상정지와 finally 안전제동·cleanup을 분리하고 partial/pending을 보존한다.

관련 회귀527개 고유ID PASS/FAIL0/ERROR0/SKIP0/exit0, 중복8 ID는 한 번만 실행. 마지막 시험 전용 기록 보강 후 신규35PASS/exit0. 최종 범위는 기존493+신규35=528개 고유ID이며 재검사를 중복 합산하지 않는다. Baseline 기존 첫171행 중167명령/stamp 회귀 일치, 실제 SensorEgoProvider→Controller와 GT 분리 검사. 합성2개462행씩의 저장→평가기 연결에서 미도달을 의도대로 FAIL 처리. 이 합성 결과는 실제 주행/성능 PASS가 아니다. 프로세스 전용 내부 TEMP 사용, Client 생성 시도0/실제연결0/actual0/추론0/설치0/튜닝0/stage·commit·push0/Notion0.

기존 A 분석B·초기13=GREEN1 3+UNKNOWN10·35355 이전119명령 동일, Baseline Endpoint actual PASS, 후보 Urban 기능PASS/공식 성능NOT_EVALUATED/종합D 유지. 후보 기본값 미채택, overshoot와 ROI 관측 OPEN ISSUE, curve lead RESEARCH/PAUSED, M3전체/M4/M5 미완료. 35km/h와 IN_ODD90%는 미달성 최종목표, 대표환경 A/B2개, 본 반복 횟수는 파일럿 이후 확정이다.

시작HEAD main/8f9914a86d1f831563b457260b7f434609dbcb03, modified11/untracked99/staged0/lock0. 재사용300파일 사본·SHA와 이전 복구manifest를 이용하고 대용량raw 전체를 재복사/재해시하지 않았다. 원격main NOT_VERIFIED, OneDrive OUT_OF_SCOPE. 이번 폴더의 단계별 완료·최종 보존receipt와 각 테스트 ID/소스 해시를 보존한다.

**다음 승인 한 가지:** 새 기준(15초 보조창·시간 가중 오차·0.01 유의 명령)을 검토한 뒤 **새 직선 Baseline1→후보1의 최대 한 쌍 actual 파일럿**. 각 독립 세션/초기화/출력경로/종료증거, Baseline 안전·자료 실패면 후보NOT_RUN, 자동 보충0/튜닝0/Urban 자동실행0. 지금은 미승인이므로 실제 실행하지 않는다.

[파일별 구현·계산식·지도·회귀·파일럿 계획](docs/M3_PI_STRAIGHT_OFFLINE_2026-10-10.md)

---

# 2026-10-10 최신 — 초기 A 신호 오프라인 분석 복구·완료 / 원인 분석 B

사용자가 전원 종료를 알린 뒤 기존 분석 파일 57개와 입력·소스·기존 근거 1,103개를 확인했다. 누락·예상 밖 변경·손상 발견 0, JSON 19개 파싱 및 그림 4개/자산 20개 읽기 검증 완료. 기존 명령 재구성·픽셀 계산·그래프를 다시 실행하지 않았다. 저장되지 않았던 최종 보고서와 다음 실험 설계안, 이번 상태 기록·종료 감사를 새로 완성했다. 21:10:56 KST 새 환경 확인에서 Python/CARLA 프로세스와 TCP/UDP 2000–2002 점유 0. 과거 서버 receipt를 전원 종료 증거로 사용하지 않았고 OneDrive 동기화는 NOT_VERIFIED다.

**원인 분석 B — 부분 확인.** 초기 안전정지 13개는 GREEN1 확인 대기 3개(35245/35262/35280), 유효 RGB UNKNOWN 10개(35257–61/35275–79)다. 모두 fresh/valid, A XODR467/actor33, 목표0·throttle0/brake1. RGB source는12개이며, source35277을 두 번 소비해 control35279의 age는0.10초다. 같은 frame BGRA가 있는 UNKNOWN 4개 source/5개 제어 표본에서는 ROI 내부 녹색 지지 부족을 재현했다. source35274는1/112<1%,35275–77은ROI 안0/밖7개 녹색 픽셀로 ROI 아래의 전구를 놓쳤다. 첫 UNKNOWN source35256–60의 픽셀이 없고 정확한 카메라 pitch/roll·독립 GT 신호 위상도 없어 배경 원인은 미확정이다. threshold/ROI/GREEN2 정책을 변경하지 않았다.

저장 입력의 신호→판단→제어 재구성은 Baseline1691행/Candidate1956행의16개필드와 일치했다(STARTUP 제외 Controller3639호출). 후보 입력→Baseline 명령의 첫 차이는35355, 그 이전119호출은 동일하며 초기13표본은 모두 그 이전이다. 따라서 초기 안전정지를 후보 적분 해제의 직접 결과로 볼 근거가 없다. 이는 저장 궤적을 고정한 명령 비교이며 새로운 실제 궤적 예측이 아니다.

첫 정상 throttle 뒤0.45초에 연속 비교 구간이 끊겼다. 안전정지 명령 ZOH합0.65초와 실제 도달시간 차이1.45초를 동일시하지 않는다. **기존 actual 기능 PASS / 공식 성능 NOT_EVALUATED / 종합 D 유지.** GT최고21.668653km/h>21, 도달5.95초, MAE1.914301/RMSE2.119610km/h를 보존한다. 분석 B와 actual D를 구별한다. Baseline 기본값·후보 미채택·overshoot OPEN·곡선 lead RESEARCH/PAUSED·M3전체/M4/M5 미완료, 기존 PASS/FAIL 원본을 유지한다.

다음 실험의 **미승인 설계 제안**은 신호 없는 직선의 Baseline/Candidate 속도시험과 기존 Urban Endpoint 기능 회귀를 분리하는 것이다. 새 대표 평가환경을 추가하지 않는다. 정확한 직선 위치는 미검증이며, 새 시나리오·설정 구현과 actual 실행은 하지 않았다. 다음 승인 요청 하나는 이 전용 시험의 오프라인 시나리오·설정·검증 구현이며 Controller/Behavior/HSV 정책 수정·튜닝·CARLA 접속/주행은 제외한다.

이번 전체 분석 및 복구의 신규 CARLA/Client/tick/actual·추론·설치·기능 코드/설정 변경·튜닝·commit/push·Notion은0이다. 복구 검사는 새 결과 경로에 기록했다. 과거 분석도구 진단 실패 로그3개와 차트 생성 실패 로그1개도 그대로 보존했고, 이를 전원 종료 손상이나 actual 실패로 재분류하지 않았다.

[13표본 전체·복구 근거·그림·비교실험 설계·보존 감사](docs/M3_URBAN_PI_INITIAL_A_SIGNAL_SAFETY_STOP_ANALYSIS_2026-10-10.md)

---

# 2026-10-10 최신 — PI 후보 1 actual 1회 완료 / 기능 PASS·비교실험 D

**종합 D — BLOCKED / NOT_EXERCISED(효과검증 불완전)**. 실행 전 차단이 아니라 승인된 `m3urban-20261010-endpoint-pi-release-01`을 실제1회 완료했다. **주행 기능은 PASS**: A RED32.200000480s→GREEN2→좌회전90.020774841°→B RED28.600000426s→GREEN2/B통과→Endpoint정지. 차체최소여유0.443397767m,종점센서/GT각평면거리약0.247589114m·잔여약0.247589107m,속도0/0m/s·21표본1.000000014901s. 명령1956/1956/1956,collision/관측적색위반/controlINVALID/ABORT0,cleanup/복원/runner·server exit0/포트해제 확인.

속도 비교 사전조건인 ‘첫 정상throttle부터 연속 초기CRUISE’가 신호 안전정지로 끊겼다. 첫throttle35236/t78.058678258,최초GREEN1정지35245(+0.45s),추가UNKNOWN/GREEN1정지35257–62·35275–80로 초기13표본이다. 기준/시작점을 사후 변경하지 않아 제어성능 공식항목은 NOT_EVALUATED/NOT_COMPARABLE. 초기중단은 첫적분해제35355(+5.95s)보다 앞이므로 후보PI분기의결과라고단정할수없다.

전체 실제 GT/센서 최고21.668653260/21.666138482km/h로21상한도초과. 참고공간구간(고정연속구간대체아님)에서는 Baseline→Candidate GT>20 ZOH1.85→0.40s,도달4.50→5.95s,MAE1.396892→1.914301/RMSE1.514676→2.119610km/h. 전체주행초과ZOH는1.85→0.80s. 정상CRUISE명령전환0→2/불필요brake0,안전정지포함초기전환8·1초최대4. 후보개선성공/순수인과효과/후보채택으로해석하지않는다.

후보 옵션이 실제Controller로 전달되는27개오프라인검사와 설치지도1개PASS,기존465PASS당시파일일치 확인(465전체를이번에재실행한것아님). 실제후보1952명령과Baseline1687명령을각원본센서입력으로재구성해수치·stamp차이0. PI내부값은직접로그아닌재구성이다. actual전후source/config/test/script287파일변경0,평가기준SHA동일,코드·gain·HSV·경로·속도cap·로깅변경0.

전체SAFETY_STOP30=A UNKNOWN15/A GREEN대기6/B UNKNOWN8/B GREEN대기1. raw신호invalid134는사전관측등의무효자료이며controlINVALID0과구분한다. 중대센서고장주입NOT_EXERCISED. 실제증거50파일/124,432,444bytes,기존sparseRGB만보존;전체영상/FPS미측정을녹화나측정완료로표현하지않는다.

서버1개PID18584/UTC2026-10-10T06:03:54.3570154Z,runner1회PID3076/06:06:07.695517→06:08:20.309476UTC,WM_CLOSE1회/강제종료0. 자연신호/기존renderer/NO_CATCH_UP·dt0.05유지. 관련포트와서버프로세스해제. 재시도·Baseline재실행·튜닝·설치·commit/push·Notion0. 과거PID/승인은재사용하지않았다.

HEAD8f9914a86d1f831563b457260b7f434609dbcb03,시작modified11/untracked97/staged0/lock0,remote main NOT_VERIFIED. 시작937파일및이번raw해시보존검사를수행한다. 과거Baseline Endpoint actual PASS,10/2제한PASS,10/3DEMO,원본FAIL,curve lead RESEARCH/PAUSED유지. 기본Controller는Baseline,overshoot OPEN,M3전체/M4/M5미완료다.

**다음 행동 하나:** 이번저장로그로초기A신호UNKNOWN/GREEN2 안전정지13표본의원인을오프라인분석할지사용자검토. 그원인을분리하기전추가actual이나gain/신호threshold수정을자동진행하지않는다.

[고정기준·실제시간순서·정량비교·그래프·보존·다음행동](docs/M3_URBAN_PI_INTEGRAL_RELEASE_ACTUAL_2026-10-10.md)

---

# 2026-10-10 최신 — 후보 1 PI 적분 해제 오프라인 검증 완료 / actual 승인 대기

**A — OFFLINE CANDIDATE VERIFIED.** Controller 기본은 기존 Baseline이며 명시적 `release_positive_on_target`에서만 error≤0/양의 저장적분을 현재 PI 계산 전에0으로 해제한다. Kp/Ki·±2·포화저장·조향·센서·신호·속도프로파일·경로·Endpoint·cleanup은 유지했다. 새 Endpoint 설정은 정책 한 키만 다르고 기존 성공 설정/기존 테스트 원문은 변경하지 않았다. runner는 선택 정책을 config 보조 기록/result/control row에 남긴다.

기본 Controller가 과거 세 실행의3341명령과 stamp를 **차이0으로 정확히 재현**한 뒤 후보 명령을 비교했다. 각 실행의 센서 목표초과36표본에서 throttle36→0, 원본 peak4673/29855/59014의 throttle0.033736361/brake0 → 후보0/0.326263639. 최초 목표 도달 전 명령 동일. 각87명령 변화(초기80/첫 신호 감속7); 목표미달50표본의 throttle 최대0.36 감소, 목표미달 후보brake0. 10/10 곡률176/Endpoint128/SAFETY_STOP24표본의 명령 차이0, 정지요구 해제15회 명령 동일. 과거 속도 궤적은 고정입력이므로 새 최고속도·overshoot 개선·후보 Endpoint actual은 **NOT_VERIFIED**다.

최종 관련28모듈 **465PASS/0FAIL/0ERROR/0SKIP, exit0**(신규27/기존438). 최초검사는462메서드/461PASS/1SKIP와 로컬Map setUpClass ERROR1,exit1이었다. 분석용 carla import 전면차단이 원인으로, 기존 테스트를 제외하지 않고 로컬Map만 허용·Client생성차단한 새 검사에서 모두 통과했다. Client생성시도0/실제연결0. 프로젝트내 프로세스 전용TEMP 사용, 시스템/전역환경 변경0. 첫FAIL기록 보존.

초기 가속↔제동 직접전환0→5(1초최대2), 합성 target±0.01m/s 교대20입력에서19전환(작은출력≤0.00559). 보상제거 후 가속저하·경계진동·음의적분 잔류는 actual에서 확인할 위험이며 추가 gain/필터/히스테리시스 변경은 하지 않았다.

10/10 Endpoint **수정 전 Baseline actual PASS**,10/2제한PASS,10/3DEMO,과거FAIL을 보존한다. 실제22.040094km/h overshoot OPEN,curve lead RESEARCH/PAUSED,M3전체/M4/M5미완료 유지. 이번 CARLA서버/Client연결/tick/주행·추론·설치·튜닝·commit/push·Notion0. 기존 로컬지도 API 검사와 actual을 구분한다.

시작HEAD8f9914a86d1f831563b457260b7f434609dbcb03,modified10/untracked94/staged0/lock0,실제GitHub main NOT_VERIFIED. 시작890파일SHA256·Controller/기존수정runner/문서원문 사본을 새 `results/analysis/2026-10-10-pi-integral-release-offline/`에 보존했다. 기능2파일과문서6파일의의도한누적외기존자료보존은 preservation-after.json에 기록한다. 이전 실제/분석 산출물은 덮어쓰지 않는다.

**다음 행동 하나:** 동일Town02/20km/h/ego-only/자연신호/기존Endpoint에 후보1만 켠 actual1회 승인 여부 검토. 과거10/10을보존Baseline으로비교하며 별도Baseline재실행/자동재시도는 제안하지 않는다. GT/센서peak≤21.0,GT>20 ZOH≤1s,도달≤5s,기존tracking악화없음,불필요제동0/진동기준,신호·차체·Endpoint·cleanup기준을 실행 전에 고정하는 상세계획을 작성했다. 이것은 최종성능요구 변경이나 actual 승인 획득이 아니다.

[구현·검사·명령 비교·위험·단일 actual 제안](docs/M3_URBAN_PI_INTEGRAL_RELEASE_OFFLINE_2026-10-10.md)

---

## 2026-10-10 — 20km/h overshoot 저장 로그 분석 완료 / 개선 미승인

저장된10/2 공식·10/3 DEMO·10/10 Endpoint 원본에서 최고속도를 각각 다시 계산했다. 세 실행 모두 sensor22.019349353/GT22.040094010km/h이며 peak frame4673/29855/59014, simulation time17.898104563/16.847237658/53.603907123s다. 첫throttle 이후8.150000121s, 경로s38.003513427m가 같고 초기482행의 위치·속도·명령 패턴도 일치한다. 서로 다른 원본 해시와 이후 신호 대응 차이를 확인했으므로 보고서 숫자 재사용이 아니다. 동일 N0/초기조건에 따른 초기 동작 일치이며 전체 주행의 통계적 재현성 주장은 하지 않는다.

peak 최종target은20km/h였다. 당시 재구성 P−0.308511707보다 I기여+0.342248067이 커서 throttle+0.033736361/brake0이었다. 양의 적분 잔량으로 목표초과 중에도 가속명령이 남는 현상은 CONFIRMED. 적분범위±2/포화 시 저장 억제가 있으므로 무한windup이나 anti-windup 부재는 원인으로 확정하지 않는다. 차량 동역학과 GNSS50ms 구간 차분속도의 영향은 SUPPORTED_HYPOTHESIS이며 기여량·특정 수정 효과는 미검증이다. 센서 frame/time 정합과 원측정 재생을 확인했고 GT를 제어 입력으로 대체하지 않았다.

초기CRUISE의 GT>20은3구간/37표본, 최대초과2.040094010km/h(10.200470%), 평균초과1.157058847km/h. 관측span 합1.700000025s / 다음tick까지 표본을 유지하는 ZOH 근사1.850000028s를 구별한다. 재구성 명령3341개 불일치0, 원측정 재생 READY속도3440개 차이0, frame/time 검사 통과. PI 내부값은 직접로그가 아닌 재구성이다. 그래프5개/CSV/입력67파일SHA256/검사 로그를 새 `results/analysis/2026-10-10-urban-speed-overshoot/`에 보존했다.

이번은 **분석 완료 / 개선 미구현 / overshoot OPEN**. Endpoint ego-only 단일actual PASS,10/2 제한PASS,10/3DEMO,원본FAIL을 그대로 유지한다. B UNKNOWN19/SAFETY_STOP24는 별도 관측 문제이며 신호 정책을 수정하지 않았다. M0/M1/M2 정의범위 완료, M3전체/M4/M5 미완료, curve lead RESEARCH/PAUSED,35km/h 미달성 목표를 유지한다. CARLA server/client/tick·actual·추론·설치·production/gain/설정 변경·commit/push·Notion 모두0.

1순위 제안은 Controller.step에서 유효한 비정지 입력의 e≤0일 때 양의 적분 잔량을 해제하는 정책 하나의 **오프라인 구현·검증**이다. gain/센서/신호/속도제약을 유지하며 정속 undershoot·불필요한 제동·신호/회전/Endpoint 회귀를 확인해야 한다. 실제 효과는 아직 증명하지 않았다. [근거·그래프·후보·승인 전 비교 기준](docs/M3_URBAN_SPEED_OVERSHOOT_ANALYSIS_2026-10-10.md). 아래는 당시 상태와 권한을 보존한 과거 기록이다.

---

## 2026-10-10 — Endpoint 단일 actual PASS / 속도 초과·UNKNOWN 미해결

승인된 `m3urban-20261010-endpoint-01` 실제 주행 **1회 PASS(Town02 ego-only 단일 범위)**. A RED20.900000311s → GREEN2/재출발 → 약90.040352° 좌회전 → B RED26.500000395s → GREEN2/통과 → 종점 정지 완료. B 정지로 조기 종료하지 않았다. 종점 sensor/GT 평면거리 각각0.249176072m, 잔여거리0.249176010m, 최종속도0/0m/s, 연속정지1.000000014901s(21표본). collision/control INVALID/ABORT/관측된 적색위반0, 명령1691/1691/1691, 차체 최소여유+0.443895296m. 정리/복원 정상, runner/server exit0, 관련 포트 해제 확인. 원본 PASS_PENDING_SERVER_EXIT는 수정하지 않고 별도 assessment로 PASS를 판정했다.

요청20km/h 대비 sensor max22.019349353/GT max22.040094010km/h **overshoot OPEN** 유지. SAFETY_STOP24=A UNKNOWN2+B UNKNOWN19+GREEN1대기3이며 원관측 invalid도 별도 존재한다. 안전정지 시 throttle0/brake>0, 중대 센서고장 주입시험은 NOT_EXERCISED. 이 결과는 속도목표·반복성·M3전체 완료가 아니다. curve lead RESEARCH/PAUSED 및 M4/M5 미완료 유지.

기존 설치 지도 검사를 이번에1PASS/0SKIP(exit0)로 실행했다. 경로213점/109.140007249m, 정상 종점정지와 차체 조건 양립 확인. 마지막72개71PASS/1SKIP 이후 source/config/test/scripts285파일 변경0이며 전체72개를 이번에 재실행한 것은 아니다. 시작400파일 원본 보존,6문서에만 누적기록. 기존 FAIL/10월2일PASS/10월3일DEMO는 그대로다. 기능코드/config/test/정책/renderer 변경0, 추가actual0/모델추론0/설치0/튜닝0/commit0/push0/Notion0.

HEAD `8f9914a86d1f831563b457260b7f434609dbcb03`, 시작 modified10/untracked92/staged0/lock0. 실제 GitHub main NOT_VERIFIED. [실행 흐름·정량결과·판정·보존 근거](docs/M3_URBAN_ENDPOINT_ACTUAL_2026-10-10.md). 아래는 과거 시점의 기록이며 NOT_RUN/미승인 등의 표현을 현재 상태로 읽지 않는다.

---

## 2026-10-10 — Endpoint OFFLINE VERIFIED / actual NOT_RUN

동일29개 테스트를 프로젝트 내부 새 임시 경로에서 재실행해28PASS/0FAIL/0ERROR/1SKIP, exit0. 이전 임시폴더 ERROR12 모두 이번에는 통과했다. 기존 실패 결과는 그대로 보존했다. 과거 sandbox 경로를 현재 조회할 수 없어 정확한 ACL 원인은 미확정이며 시스템 권한·전역 환경변수는 변경하지 않았다.

기존 runner `execute`에 종료 모드를 분리하고 순수 평가 모듈 `m3_urban_completion.py`, Endpoint 전용 config, 신규22개 테스트를 추가했다. 기존 B-stop은 원래 endpoint fallback을 포함해 호환하며, 신규 Endpoint는 B 통과·종점 위치·양쪽 속도와 연속1초·명령/차체/정리 조건을 독립 평가한다. 모든 기존 config와 테스트·Controller·신호 정책은 변경0이다.

최종 검사72개=71PASS/0FAIL/0ERROR/1SKIP(exit0). 기존Urban29 + 신규Endpoint22 + M1 9 + M2정지시간12이며 실행 간 합산이 아니다. 첫 구현 검사는 신규 테스트의 tuple/JSON 배열 직접 비교로11개 메서드 실패(하위21건); 새 테스트의 비교만 수정했고 실패 로그도 보존했다. 선택적 설치 지도 SKIP이 남아 실제 종점 도로·주행은 미검증이다.

기존 10/2 Urban ego-only LIMITED ACTUAL PASS는 B 적색 정지까지다. Endpoint actual은 NOT_RUN, overshoot GT22.040094km/h는 OPEN, curve lead는 RESEARCH/PAUSED다. 원본 FAIL/result/설정/기존 테스트는 보존했다. actual0/모델 추론0/설치0/제어기 튜닝0/commit0/push0/Notion0.

시작 HEAD/main/로컬origin참조8f9914a86d1f831563b457260b7f434609dbcb03, modified9/untracked88/staged0/lock0. 실제 GitHub main은 NOT_VERIFIED 유지. 작업 전392개 파일 해시와 작업 후 보존 검사는 `results/resume/2026-10-10-endpoint-offline/`에 있다. [구현/판정/실제1회 계획](docs/M3_URBAN_ENDPOINT_OFFLINE_2026-10-10.md).

---

## 2026-10-10 — 재개 파일 점검 완료 / 오프라인 실행 검증 일부 미완료

실제 저장소 main/HEAD/local main/origin 추적참조 `8f9914a86d1f831563b457260b7f434609dbcb03`, 시작 staged0/modified8/untracked87/lock0. 시작 시95개 미커밋 파일은 ZIP project/와 원바이트 일치. 선택한60개 실행·설정·테스트·launcher 파일은10/2 actual manifest와 일치한다. 현재 GitHub main은 네트워크 이름조회 오류(exit1)로 NOT_VERIFIED다.

허용된 작은 오프라인 검사1회: import53/JSON4/상속apply_control 확인,29개 중 **16PASS/0 assertion FAIL/12ERROR/1SKIP, exit1**. ERROR12는 sandbox 임시폴더의 WinError5 접근 오류이며 runner/저장/B-cache 일부 새 검증은 미완료다. 프로젝트 내부 새 임시 후보의 파일 쓰기·읽기만 확인했으며 테스트 재실행/권한 변경 없음. 전체PASS나 actual 준비 완료로 표시하지 않는다.

공식10/2 Urban ego-only-02 LIMITED ACTUAL PASS 및 원본01 FAIL 유지. M0/M1/M2 정의 범위 완료, M3전체/M4/M5 미완료. endpoint NOT_EXERCISED,GT22.040094km/h overshoot OPEN,B UNKNOWN8/SAFETY_STOP,curve lead RESEARCH/PAUSED 유지. 10/3은DEMO이며 OBS파일/화질 미확인이다.

사용자 재확인 목표: **2환경·정상 IN_ODD90% 이상·파일럿 후 반복수 확정**, 단일 보행자 제한 대응 포함 Core 유지. 35km/h 미달성, collision/적색위반/중대고장 후 불안전 지속0은 별도 목표. 과거3환경/99%/100회는 역사 기록이다. 발표평가 해석은 사용자 전달이며 화자를 특정하지 않는다.

다음 권장안은 ERROR12 한정 재확인을 선행하는 endpoint 종료 경로 분리의 **오프라인 구현(미승인)**이다. 기능 코드/config/기존 테스트 변경0,actual0/추론0/튜닝0/설치0/commit0/push0/Notion0. 감사 도구·결과와 문서만 추가했다. [상세 점검과 승인 전 로드맵](docs/DEVELOPMENT_RESUME_2026-10-10.md).

아래는 기존 이력이다.

---

## 2026-10-06 — 전체 개발 이력 Work 인계 패키지

새 Work가 처음부터 현재까지 이어 읽도록 `results/work_handoff/20261006_project_history/`와 `results/work_handoff/20261006_CARLA_PROJECT_FULL_HANDOFF.zip`을 구성했다. 루트 `00_READ_ME_FIRST.md` → guide01–06 → 필요한 원문 순서다. 확보된9/10~10/6 사용자/공개 답변·진행1563메시지와 첨부55개, 전체 main80commit bundle, 현재 코드/config/tests/docs·미커밋 차이, 실행 텍스트 근거·발표v1/v2를 포함한다.9/10이전 대화 원문은 복원했다고 주장하지 않고 초기 문서·Git으로 보완한다. 전체 raw픽셀/영상·환경·weights는 제외 목록과 로컬 위치를 남겼다.

공식 Urban ego-only-02 LIMITED ACTUAL PASS와10/3 VIDEO_CAPTURE_REPRODUCTION을 구분하고 과거FAIL·curve lead RESEARCH/PAUSED·overshoot OPEN ISSUE를 유지한다. 최신 발표는10/5 v2/19장/10월8일이며35km/h·3환경·100회+·99%는 향후목표다. OBS파일/화질 NOT_VERIFIED, PPT Gate Pending 유지. 새 기능개발·actual·모델추론·튜닝·설치·commit/push·Notion0, staged0. 이번 검사는 인계파일 복사/링크/해시/ZIP 및 Git bundle의 보존 검사다.

포함파일·출처·제외목록·검증결과는 패키지 inventory에 있다. 초기 작업사본의 해당4문서도 history/document_snapshots_before_handoff에 보존한다. 과거 명령은 새 실행승인이 아니며 OneDrive는 OUT_OF_SCOPE다.

## 2026-10-05 — 교수님 공지 반영 인계 v2 완료

아직 인계하지 않은 v1 ZIP을 보존하고 `results/presentation_handoff/20261005_carla_plan_v2_handoff.zip` 생성. 교수님 사용자 전달 공지의 계획발표일 **10월8일**을 반영했다.19장/계획80% 방향·Core 목표·actual 수치 유지,기능별 역할/공식팀장·실행확인환경·오픈소스와 직접기여·입출력계약·baseline 비교·10/8 준비점검과 조기 ROS2/SR 확인 제안을 보강했다. 새 비교계획·역할표는 제안/TBD,준비 완료 주장이 아니다.

원문공지전사·검토/변경표·공식소스조사·1A/1B/1C 환경근거6개 추가. ZIP112파일/7,234,042bytes,Brief링크141개/개정문서전체149개·CRC·바이트·원본hash검사PASS(exit0),v1 SHA256불변. v2 SHA256 f8d11a09b7bdd2f02660d7f270505b36b63c325d3d1b52174c2c5a3e0cdacf72. PPTX/새CARLA/ROS2·SR예제/설치/단위시험/commit/push/외부전송0. 발표시간·파일제출시각·팀장/나머지역할·3인재현·미검증도구실행은TBD/NOT_VERIFIED다.

## 2026-10-05 — PPT Design House 인계 패키지 생성 완료

최신 사용자 요청에 따라 발표자료 자체는 만들지 않고 UTF-8 Brief와 `results/presentation_handoff/20261005_carla_plan_handoff.zip`을 생성했다. Brief 상태는 Draft, 실제 승인 전인 Brief/Prototype/Final Gate는 Pending이다. 전체 권장 S1–S19, 화면 필수 조건, 고정 용어·단위·근거, 19개 미확정/충돌 항목과 제작 단계 TBD를 기록했다. 이전 S1–S4의 색·폰트·좌표·문구는 미승인 제안으로 분리했다.

ZIP 102파일/7,188,139bytes: 원본 사본96개, 파생 source3개, Brief/manifest/검사기록3개. 원본 해시·ZIP CRC·압축 전후 바이트·Brief 상대링크125개·핵심 actual 수치/코드명 대조 PASS(exit0). 최초 문자열 비교의 CRLF/LF 불일치는 원바이트 동일/CRC 정상 증거로 원인을 확인하고 검사식을 수정했다. OBS 영상 파일 Missing/저장·화질 NOT_VERIFIED, 팀명·2인 역할·공식 시간/제출기한·세부 ODD/허용범위 TBD. 새 CARLA·PPTX·설치·commit/push·외부 전송0. 소스 원문은 패키징 시작 시점 스냅샷이며 이 완료기록 이전 상태를 보존한다.

## 2026-10-05 — 1차 계획발표 S1–S4 설계 검토

후속 재확인: 연결된 Notion v4와 Orientation p4–7 원문, 10/3 assessment 및 M1 표지 후보 이미지를 직접 대조했다. S1–S4는 16:9 배치·실제 문구·발표 멘트를 채팅에서 검토하며 PPTX는 아직 제작하지 않았다.

사용자 요청문, Orientation 원본 p4–7, Notion 발표 준비 페이지의 10/5 Storyboard v4, 기존 발표 문서와 실제 인계 기록을 대조했다. 이번 산출물은 채팅의 S1–S4 문구·배치·시각자료 계획·발표 멘트 검토안이다. PPTX 제작과 S5 이후는 사용자 검토 후 진행한다. 기존 14장 초안은 역사 기록으로 보존하며 최신 19장 계획 중심 방향을 적용한다. 실제 기능 완료 범위는 변경하지 않는다.

10/3 주행 재현 assessment는 확인했으나 OBS 파일 저장/화질은 handoff상 NOT_VERIFIED다. Notion의 영상 확보 문구와 구분한다. 실제 CARLA 실행0, 코드 변경0, 설치0, commit/push0. 기존 미커밋 작업 보존.

## 2026-10-02 — Urban ego-only 최종 validation: LIMITED ACTUAL PASS

m3urban-20261002-ego-only-02 = **URBAN EGO-ONLY LIMITED ACTUAL PASS**. Source4613276a88ec9794520aaa08860a603aaa9d2f43, actual 전후source/config/test282파일SHA256변경0. 직선→A RED12.10s정지/GREEN2재출발→90°좌회전·road8진출→B pre-observation/cache→activation에서source5191/age.050000000745s 정상소비→B RED1.000000015s정지. 여유1.997490m,최종sensor/GT0. collision/controlINVALID/ABORT0,command825/825/825,serverexit0/포트해제.

B boundary는 OFFLINE FIX VERIFIED에서 이번limitedactual의실제동작확인으로진전. original ego-only-01 **FAIL preserved**. endpoint **NOT_EXERCISED**(B RED가정상종료조건). GT최고22.040094km/h overshoot **OPEN ISSUE/not tuned**,B UNKNOWN8cycle/SAFETY_STOP·FPS NOT_MEASURED 유지. curve lead **RESEARCH/PAUSED**,M3전체/production/30km/h/다중seed·날씨·교통검증아님. 상세 [최종 actual 보고서](docs/M3_URBAN_EGO_ONLY_CORRECTED_ACTUAL_2026-10-02.md).

Urban ego-only 기능개발은 여기서 종료. 추가actual/튜닝/endpoint시험/연구재개를자동진행하지않고,별도사용자결정에따라프로젝트전체최종정리·평가표·발표/보고서준비로전환한다. 기존 NOT_RUN/승인대기 구간은 당시 기록이며 현재 실행 승인으로 재사용하지 않는다.

## Urban ego-only corrected-actual checkpoint

Original ego-only-01 FAIL; B boundary OFFLINE FIX VERIFIED; corrected actual NOT_RUN. Actual13918 RGB absent/B pre-observation visibility unverified,90-degree completion/B handling/endpoint unverified. Straight overshoot22.040094km/h OPEN, curve lead RESEARCH/PAUSED, M3 not complete. Selected closure snapshot14core tests PASS/47imports/3config loads. No actual/inference/tuning. See docs/M3_URBAN_LIVE_CHECKPOINT.md. Separate approval required before corrected fresh actual1.

## 2026-10-02 — B pre-observation boundary OFFLINE FIX VERIFIED / actual0

원본 ego-only-01 FAIL 보존. A retire후 다음B 관측/cache를 activation과 분리; control activation83.139991892/freshness.25/HSV/Controller/route/profile 불변. 도시전용 static+actor identity와 produced/insertion/consume monotonic 추가. 실제front_s/time 합성regression 수정전ABORT→수정후source13918 age.050000000745 소비, safety경계 유지. 활성화시 YELLOW제약은 계산하지만 cap이request보다커 mode즉시STOP_SIGNAL은 아님; 가까운위치STOP_SIGNAL 별도확인. 28PASS/1지도SKIP/exit0. 실제saved timeline1회구조replay:13918원RGB없어 픽셀재분류NOT_RUN,13919YELLOW를과거입력으로삽입하지않음. actual/추론/튜닝/commit/push/Notion0,staged0. 상세 docs/M3_URBAN_B_BOUNDARY_2026-10-02.md. 다음은사용자검토/별도actual승인대기. overshoot22.040km/h OPEN/90도완주미검증/curvelead연구PAUSED 유지.

## 2026-10-02 — ego-only 도시주행 오프라인 READY / 연구 PAUSED

연구 checkpoint 0d5dee73e12009b3255bcfd6e84f3e332c3d849d를 origin/main에 push/localremote동일/staged0 확인. 78파일 선별, 별도 snapshot15검사와 WSL12모듈 import/config PASS; raw 약1.65GB와 handoff/unrelated 제외. curve lead perception=RESEARCH/PAUSED, control_valid=False, oracle C, production FOLLOW 연결아님. 연구의 과거 next-action은 현재 승인아님.

새 ego-only config/adapter/control/runner 및 session-local2신호 binding, junction188 전체차체 corridor, 기존profile·panel 연결. lead_enabled=False/lead=None, detector/좌측센서0, B2B 쌍 수집 계약상 전방Radar만 유지(제어입력아님). road5→road224 좌회전→road8/213점109.14m,20km/h/회전약10.25km/h. A stop52.318m/B104.267m, B activate83.140m; 실제 RGB/동적회전검증은 NOT_RUN. Windows 신규14+관련10=24PASS(exit0), local carla.Map만 사용/서버RPC0. URBAN_EGO_ONLY_LIVE_READY는 별도 승인된 첫 actual 준비 의미. 코드 미commit/미push, gain/모델/센서연구확장0. 문서 docs/M3_URBAN_EGO_ONLY_2026-10-02.md에 재개 명령/창·종료절차/미검증범위. 사용자 화면준비+freshactual1회 별도승인 전 대기.

## 2026-10-01 — evaluator-only 차폭 대조 C

동일164/200표본에서 정확한 bbox 폭 가정: gap MAE 0.104490→0.125980m, rear-center lateral MAE 0.082967→0.100005m. 현재 두 면 없는36시각은 미평가. frame1513 lateral오차0.308793m 잔존, frame1771은0.525397m로 악화. GT로 선택/heading/표면을 바꾸지 않은 ORACLE_WIDTH_DIAGNOSTIC이며 sensor-only 성능과 구분한다. 사용자 중단 조건에 따라 RGB 폭 관측/형상 유지 NOT_RUN. 다음 우선순위 하나는 rear/side 면 선택과 공통 heading의 독립 일관성 근거. 폭/mask/예측시간 튜닝으로 자동 진행하지 않는다. WSL4PASS/exit0, actual/추론/live/commit/push/Notion0, staged0. 기존 baseline·false validity·공식valid0/선택0 보존. 상세 docs/M3_URBAN_ORACLE_WIDTH_2026-10-01.md.

## 2026-10-01 — 자유 rear-center/lateral 상태 오프라인 B

새 m3_urban_lateral 구현·정상200시각 한 번 replay. rear165/side부분23/예측11/모호1, 숫자199이나 width/identity 전부미식별/control_valid=False. 실측gapMAE.104034/max.317219m, rear lateral max오차.515493m. 동일선택면105대조 MAE .087913→.087777로 거의동일; 중심·폭 gauge해결아님. 기존150/200·baseline보존. WSL11PASS, actual/추론/live/commit/push/Notion0/staged0. 다음필요정보하나:rear좌우끝점/전체폭의독립센서근거. 자동후속실행없음. docs/M3_URBAN_LATERAL_2026-10-01.md와handoff에실패·표·비용기록.

## 2026-10-01 — 시간 연속 표면 수집 COMPLETE / 분석 B

m3urban-20261001-temporal-surface-01 fresh1회. ego고정/NPC약7.066m이동, 관측400ticks/20s, 정상RGB400+startup2장, 누락0/same-frame200쌍각방향. 후면근거150/200시각, front70/left103, 예측16영상은실측제외. 실측MAE .047029/.153884m, 좌측max+.354364m; lateral최대.380789m와명목중심가정편향미해결. causal4+수집10검사PASS. cleanup/복원/postPASS,serverexit0/포트해제. control_valid=False/velocityNone/공식valid0·확정선택0. 다음한가지:저장rear/side시간정보로차체lateral상태식별가능성검토(미승인후속자동실행없음). docs/M3_URBAN_TEMPORAL_2026-10-01.md. commit/push/Notion0.

## 2026-10-01 — 원 Radar 표면 측정 제한된 A

새raw→surface fitting:10장면중8조건부gap,2미출력;MAE .047497m/max .071284m(출력8개). rear-center route가정·평면/mesh·identity미검증으로 control_valid=False/공식valid0·선택0 유지. WSL신규13PASS. 다음정보는시간연속rear/side대응;자동후속실행없음. docs/M3_URBAN_SURFACE_2026-10-01.md. actual/추론/commit/push0.

## 2026-10-01 — 영상 결합 임시 관측: B

실제20영상/188후보 replay 완료. 후보 임시14/미결정3/없음171, source7/3/10. 공식valid0/대상확정0, control_valid=False. 일부극단 개선, 최대abs3.403951m로 gap불충분. 다음 필요한 정보는 차량 후면/방향 영상대응 하나; 추가작업 승인대기. actual/추론/commit/push0. 상세 docs/M3_URBAN_IMAGE_OBSERVATION_2026-10-01.md.

# 2026-10-01 자동 RGB 영역·자세 비교 완료

기존OpenCV없어설치없이SciPy watershed 한방법사용. 대표4장전체후보→유용성확인후나머지16장1회(188후보/136unique ROI). difficult8790 후보8 가까운15.415m coverage30.2–41.5%,먼20.278m74.8–99.0%로저장자세구분에제한적도움(A). mask오분류/높이·폭·도로면가정남음,후면모두REAR_NOT_IDENTIFIED. 기존gap범위/공식유효구간0·확정선택0유지. WSL6PASS. actual/추론/격자재검색/live/commit/push/Notion0. 다음필요기능하나:자동영역의부분누락·배경혼입품질/신뢰도표현. docs/M3_URBAN_IMAGE_REGION_2026-10-01.md와handoff에수치·이미지경로기록. 아래과거기록보존.

---

# 2026-10-01 공통 차체 자세 오프라인 비교 완료

대표4개→같은고정방법나머지16개1회.188후보중17후보에서공통자세발견,원외곽보다직접투영탐색범위가좁음.그러나difficult8790부분bbox에4.862916m차두실행가능자세존재,8810은한격자해만찾아참조미포함(Case C).연속영역/부분집합미탐색으로원외곽보존,공식유효구간0/확정선택0유지.수치what-if만5선택/5모호/10무효;10scene모두어느한방향witness있음. WSL22PASS. actual/추론/튜닝/제어/commit/push/Notion0.다음정보한가지:영상전체차체윤곽·가시후면의위치대응.상세·극단자세수치는docs/M3_URBAN_COMMON_POSE_2026-10-01.md와handoff최상단.과거서버exit0미충족불변.

---

# 2026-10-01 도시 점군·조건부 간격 replay — B

도시전용 point-envelope 및 rear-center 조건부구간 구현/replay완료. 정상20영상(5배치/10시각) 전체188후보,추론/actual0. 계산17구간은근사참조모두포함하지만폭7.624–12.537m로너무넓어VALID0. sensor-only확정선택0(모호10/invalid10). WSL신규15+관련14=29PASS. 기존baseline/직선기본/160후보/원본보존,02서버exit0미충족유지. 다음한작업:저장자료의정확한차체가능pose제약으로외곽근사보수성과관측부족분리. live/actual준비완료아님. 상세 docs/M3_URBAN_POINT_INTERVAL_2026-10-01.md 및핵심표/가정/실패사례는CHATGPT_HANDOFF.md. commit/push/Notion0.

---

# 2026-10-01 split-static-02 최신 결과

Town02 baseline 연결 수정 및 핵심11/11 PASS. 승인된 fresh session1회, 고정 정지배치5/5 수집, 원본30장/오프라인512 추론30회 완료. 회전 구간 left support20–70점으로 방향분할 센서의 제한된 유용성 확인. 그러나 배경 혼입으로 회전 surface/interval은 INVALID 유지, 속도·tracking·도시주행 NOT_RUN. cleanup/복원/post actor0 PASS, 서버는 WM_CLOSE 후 exit−1073741510(0xC000013A), exit0 미충족; 포트해제/강제종료0. 전체 정상 lifecycle PASS 아님. 원본01 FAIL과160°후보 보존. 다음 한 작업: 저장 자료 기반 보수적 간격구간의 배경 혼입·single-body 가정 검증. 추가 actual은 승인 전 금지. 상세 docs/M3_URBAN_SPLIT_STATIC_02_2026-10-01.md 및 CHATGPT_HANDOFF.md. 아래는 당시 기록.

---

# 2026-10-01 방향분할 정지 수집 — FAIL / 성능 미평가

전방기존+좌측yaw−45° RGB90°/Radar80°3500pps 후보 및 독립 collector 추가,관련51PASS. fresh session1회는 초기map Town10HD_Opt→Town02 baseline 준비누락으로 preflight FAIL. 배치/actor/수집/추론0,센서성능 NOT_EVALUATED. PID4044 WM_CLOSE후종료/ports해제,exit−1073741510(정상exit0아님),강제종료0. 원본FAIL보존. 다음한작업:기존Town02 baseline준비연결과잘못된초기map경계offline검증. 재actual별도승인. 상세: docs/M3_URBAN_SPLIT_STATIC_2026-10-01.md

---

# 2026-10-01 도시주행 센서 후보 / 곡선 관측 오프라인 결과

기준 main `6cc37db18153d567f232840220f7b2f2a9b4cacc` 유지. 기존 urban foundation 및 실제 PASS/FAIL 보존. **PARTIAL OFFLINE, URBAN LIVE NOT_READY**.

후보 하나: `config/m3_urban_sensor_candidate.json`, RGB1280×720 HFOV160°, Radar160°/10°/60m/5000pps, 기존 고정 mount 유지. 공용 직선90°/30°/1500pps와 P10/median/live selector/Behavior 수정0. 선택한 road5→224/junction188 좌회전→road8의 이상적 차체 시야3–20m는 확보했으나16–20m에서 예상 support<6 구간이 있고 최소 bbox 약10×9px다. 실제 검출·반사 성능 NOT_RUN.

상세: docs/M3_URBAN_MEASUREMENT_2026-10-01.md

---

# 연속 시내주행 후보 — 부분 오프라인 준비 (2026-10-01)

기존 RED512 시연 LIMITED ACTUAL PASS 및 main 6cc37db18153d567f232840220f7b2f2a9b4cacc 유지. Town02 road5/lane1 → junction188 road224/lane1 좌회전 → road8/lane1, 신호 XODR467→461 후보를 로컬 Map으로 생성/검증. 213점/109.140m, 최소반경8.107m. 신규 신호 전환·곡률 speed profile·실제 제한 표시·offline apply_control/writer 경계 구현; 관련55/55 PASS. actual/Client RPC/추론/설치/commit/push/Notion0. 기존 코드/gain/추정기/config 불변.

20km/h actual 준비는 아직 미완료: Radar±15° 대비 gap8m 후면중심 최대44.827°로 회전 앞차 측정 문제, 두 signal stop/lamp binding 미확인, live junction-body/TM adapter 미구현. 현재 후보는 실행용 완성 시나리오가 아니다. [상세](docs/M3_URBAN_FOUNDATION_2026-10-01.md).

---

# RED512 관찰 시연 LIMITED ACTUAL PASS — 2026-10-01

`m3combined-20261001-red512-view-01` fresh actual1회. 창표시확인후기존512실행,정상RED정지6.20s/정지선여유1.997512m,앞차522/522,collision/INVALID0,복원/postactor0/serverexit0/ports해제. 사용자실제관찰구간확인은미수신. 기존제한적PASS유지/M3전체완료아님. 추가자동실행없음. [상세](docs/M3_RED512_VIEW_2026-10-01.md).

---
이하과거기록:

# RED512 checkpoint — 2026-10-01

승인된 GREEN384 및 RED512 LIMITED ACTUAL PASS를 분리 보존. 공용384 유지, 명시적512는 이번 RED 구성에만 검증됨. M2 COMPLETE/앞차·신호 기존 제한적 완료 유지, M3 전체·production 미검증. 별도 Git snapshot 핵심52/52 PASS, 추가 actual/추론/튜닝0. [checkpoint·재개법](docs/M3_RED512_CHECKPOINT_2026-10-01.md).

---
이하 과거 기록이며 당시 next-action은 현재 승인이 아님:

# RED + 움직이는 앞차 / detector512 LIMITED ACTUAL PASS — 2026-09-30

`m3combined-20260930-red-moving-lead-512-01`, fresh actual1회. 기본384·모델생성384 유지, 이번predict512만변경. 관측506/506, 정상독립신호감속witness7samples/.300s,앞차변위.060059m,정상RED정지6.20s/예정제동후hold1.05s. MinGTgap5.589118/final6.562417m,정지선여유1.997512m. Collision/freshness/ABORT/GTdecision0(초기missing3은startuphold). Cleanup/복원/postactor0/exit0/ports0. 기존PASS·과거FAIL보존,production/M3전체완료아님. [상세](docs/M3_COMBINED_RED_512_2026-09-30.md).

---
이하 과거 기록:

# RED + moving lead actual FAIL 보존 — 2026-09-30

`m3combined-20260930-red-moving-lead-01`, actual1회. GREEN2 후6.000s에 frame10419 fresh lead selection이valid absence, control10420에서require_observed_lead 안전중단. STARTUP636/NORMAL0, RED접근·독립감속·정상정지 NOT_EXERCISED. Freshness/renderer실패아님, 후보탈락세부원인은저장자료부족으로NOT_CONFIRMED. Windows/WSL핵심각고유75PASS. Collision0, cleanup/복원/postactor0/서버exit0/ports0. M2·앞차limited·신호단독·기존GREEN통합PASS유지. Runtime소스재수정/재실행/commit/push없음. [상세](docs/M3_COMBINED_RED_ACTUAL_2026-09-30.md).

---
# RED 조합 최소 오프라인 준비 완료 — 2026-09-30

GEOMETRY FEASIBLE / TIMING FEASIBLE_WITH_ASSUMPTIONS / OFFLINE CONNECTION VERIFIED / ACTUAL NOT_RUN. 이전자연GREEN에서lead1m/s, freshRED에서ego정상출발·lead.2m/s×16s 후보. Canonical인지route만road15 s1까지연장,ego경로불변. 신규10/관련고유75PASS. 실제검출/저속동역학/시간여유는미검증; actual별도승인. 기존GREEN통합/앞차/신호/M2판정과원본FAIL보존. [설계·표·검증](docs/M3_COMBINED_RED_PLAN_2026-09-30.md).

---
# RED 조합 설계 재검토 — 2026-09-30

기존 통합 LIMITED ACTUAL PASS 유지. 로컬 XODR상 정지선은 road15 끝보다11.716m 앞이므로 lead의 선 이후 이동이 junction 진입을 반드시 뜻하지 않음을 확인했다. road15 내부 선행 이동을 우선 검토하되 시간창/인지 route 연장/가림 조건 미확정으로 actual READY 아님. 설계만 수행, source/config/test/actual/commit/push 변경 없음. [설계](docs/M3_COMBINED_RED_PLAN_2026-09-30.md).

---
# 승인된 앞차 + 신호 통합 checkpoint — 2026-09-30

M2 COMPLETE·앞차 LIMITED FIRST INTEGRATION COMPLETE·신호단독 LIMITED ACTUAL PASS 유지. GREEN+정지앞차보호2.000s/센서재출발2.165743m ACTUAL PASS. 시도/반환/완료647, STARTUP4/NORMAL643. MinGTgap2.982772m·final3.266706m, finalsensor.055545/GT.035078m/s: 기존정지기준충족이나exact0아님. Originalcombined01FAIL보존, RED+movinglead OFFLINE_ONLY/M3전체완료아님. 이번checkpoint actual0/tuning0. [보존/실행법](docs/M3_COMBINED_CHECKPOINT_2026-09-30.md).

---
아래는 당시 기록:

# 앞차 + RGB 신호 동시 통합 — 2026-09-30

**LIMITED ACTUAL PASS**, `m3combined-20260930-lead-signal-02`, actual1회. 호출계약수정/실제runner회귀59 Windows·WSL각PASS. 명령647반환/647완료(Startup4/Normal643), GREEN+정지앞차보호2.0s, sensor-only재출발GT2.165743m. MinGTgap2.982772m, egoline12.380887m/leadline4.214697m. 정상INVALID/ABORT/collision/GTdecision0, cleanup/복원/postactor0/exit0/ports0. 최종GTspeed.035078m/s는기존≤.2m/s≥1s정지기준PASS이며exact0미검증. Originalcombined01FAIL유지. RED+movinglead는OFFLINE_ONLY, M3전체완료아님. M2/앞차limited/신호단독PASS유지. [상세](docs/M3_COMBINED_CORRECTED_2026-09-30.md).

---
아래는 이전 기록:

# 앞차 + 신호 첫 통합 actual — 2026-09-29

**FAIL — 새 runner가 `apply_control()` 대신 없는 `apply()`를 호출.** `m3combined-20260929-lead-signal-01`: 첫 startup runtime tick11435 후 명령적용 전 중단, 정상주행/앞차정지보호/재출발 NOT_EXERCISED. RGB/Radar31각각, warmup10, detectorprocessed0. 기존 M2 COMPLETE·앞차 LIMITED FIRST INTEGRATION COMPLETE·신호단독 LIMITED ACTUAL PASS 유지. Windows/WSL 관련349/349각각 PASS이나 정상runner 첫cycle 계약검사 누락. Collision0, cleanup/복원/postactor0/serverexit0/ports0. Actual1회/자동수정·retry·commit·push·Notion0. [상세](docs/M3_COMBINED_LEAD_SIGNAL_2026-09-29.md).

---
아래는 이전 기록:

# 승인된 신호 LIMITED ACTUAL PASS checkpoint — 2026-09-29

M2 COMPLETE, 앞차 LIMITED FIRST INTEGRATION COMPLETE 유지. `m3signal-20260929-control-01`의 RGB 수집·이동ROI·정상RED정지·GREEN재출발은 단일접근로 LIMITED ACTUAL PASS. RED정지여유1.997588m와 GREEN후endpoint최종여유.745649m를 구분한다. 초기hold/첫GREEN확인대기/정상신호정지/endpoint정지는 별도다. 교차로통과·앞차+신호동시·다중신호/날씨/반복성·production·일반실시간 미검증, M3전체완료 아님. 과거FAIL 및 RenderThread exactrootcause NOT_CONFIRMED 유지. [checkpoint/실행법](docs/M3_SIGNAL_CHECKPOINT_2026-09-29.md).

---
아래는 이전 기록이며 과거 next-action은 현재 승인 아님:

# RGB-derived RED stop / GREEN restart — 2026-09-29

**LIMITED ACTUAL PASS**, `m3signal-20260929-control-01`, actual1회. RGB1356pairs, normal RED정지≥1s/여유1.997588m, GREEN distinct2→재출발1.251861m, 최종정지선여유.745649m/속도0. Collision/INVALID/ABORT/GTdecision0, cleanup/복원/postactor0/exit0/ports0. Policy고정, mutation0, movingROI/기존Behavior/Controller 실제연결. M2/앞차 기존완료 유지; production신호주행/교차로통과/반복성 미검증. 과거FAIL/rootcause미확정 유지. [상세](docs/M3_SIGNAL_CONTROL_2026-09-29.md).

---
Historical records — 아래는 당시 기록:

# B2B signal natural-cycle stationary collection — 2026-09-29

**B2B-based signal RGB acquisition / natural-cycle color collection / sensor-pose ROI / temporary same-run HSV / lifecycle PASS.** `m3signal-20260929-b2b-natural-01`, actual1회, road15/lane1. RGB1230/1230(관측1200/1200), nominal60s, gap0. 신호 mutation0, 자연 RED920/YELLOW61/GREEN219(관측만), ROI1200/1200 및 대표lamp 시각정렬 확인. 임시HSV S≥.5/V≥.3, calibration587/587·holdout588/588 label일치. 같은run시간분할이며 exact server-state timing 독립입증/production 검증 아님. Collision/crash/timeout0, cleanup/복원/postactor0 PASS, PID11808 exit0/ports0. 기존 known-good 수집 경로/구성 유지, SignalRecoveryAdapter lifecycle 사용0. RED stop/GREEN restart closed-loop NOT_RUN, 과거 FAIL과 원인미확정 유지. [보고서](docs/M3_SIGNAL_B2B_NATURAL_2026-09-29.md).

---
Historical records — 아래는 당시 기록:

# Empty-road Front RGB positive control PASS — 2026-09-29

`m3rgb-20260929-empty-road-positive-01`: 실제 B2B 성공 경로(M3FrontAdapter/RawWriter)를 재사용해 stationary startup30 + observation200 ticks 완료. RGB230/230, 관측200/200, gap0, nominal10s(실제 simulation10.000000149s). 첫 전체 BGRA frame15786부터 즉시 보존 및 preview 확인. Collision0, cleanup/restoration/post actor0 PASS, PID17084 정상 exit0/ports0. Actual1회, 신규4/관련195 PASS. 제한된 RGB known-good baseline 확보; 과거 신호 crash/hang 원인 미확정과 모든 FAIL은 유지. 과거 PID8144는 별도 승인 종료 완료. M2/앞차 완료 유지. 신호 RGB/HSV/RED-GREEN 검증으로 확대 해석하지 않는다. [보고서](docs/M3_RGB_EMPTY_ROAD_POSITIVE_2026-09-29.md).

---
Historical records — 아래 상태는 당시 관측:

# Road15 canonical route / RGB recovery — 2026-09-29

**Canonical 생성 경계 수정: offline9/9 및 실제 서버9/9 full route PASS. RGB 운용복구: FAIL/미달성.** Fresh세션2/2사용. road15-rgb-01은 추가 사전검사의 map 초기화 누락으로 freeze/actor 전FAIL(정상exit0). 수정 후 road15-rgb-02는 settling20/20, RGBcallbacks5/동일frame연결4 후 runtime7번째 tick에서10s timeout. RED/YELLOW/GREEN 평가frame0/0/0, calibration/holdout0, 원본PNG미저장(ROI값3frame만보존). CleanupFAIL/복원·postactor0미확인. **20:55:07 KST 현재 PID8144/ports2000–2002 잔존, 정상종료요청불응; 강제종료미실시.** 새crashartifact없음, 정확원인미확정. 관련90/90PASS, source172/과거329hash불변, commit/push/Notion없음. M2/앞차완료와 과거실패보존. [보고서](docs/M3_SIGNAL_ROAD15_CANONICAL_RGB_2026-09-29.md).

---
Historical records — 아래 next-action은 현재 승인이 아님:

# RGB recovery record-only — 2026-09-28

**RGB 복구 미달성.** 이번 승인 actual2회: recovery02는 full prepare/settling20 후 RGB0·runtime2, RenderThread1 Pure-virtual Assert/exit3. Startup RHI미확인, crash artifact에는 D3D11 기록. recovery03은 road15/lane1 canonical s gate에서 생성 전FAIL; offline 재현 s차이1.245768µm > 기존1µm. Cleanup/restore24signals/postactor0/exit0 PASS. 양 서버 종료/ports0. Offline64/64 PASS, 추가actual 없음. 과거 recovery01BLOCKED·모든 과거FAIL/PASS 및 M2/앞차완료 유지. [보고서](docs/M3_SIGNAL_RGB_RECOVERY_RECORD_ONLY_2026-09-28.md).

---
Historical records — 아래 next-action은 현재 승인이 아님:

# Signal RGB recovery — 2026-09-28

**BLOCKED — actual RHI UNVERIFIED.** Fresh DX11-requested session1회(PID19460), stdout에 selected-RHI 근거 없음. DLL 로드를 active RHI로 과장하지 않고 prepare 전 중단. RGB/색상 수집 NOT_RUN, 조건부 시험2 NOT_RUN. 독립 actor0, mutation0, 정상 serverexit0/portsreleased. Offline signal60/60, launcher26 assertions PASS. M2/앞차 완료 상태와 과거 실패 보존. [보고서](docs/M3_SIGNAL_RGB_RECOVERY_2026-09-28.md).

---
Historical records — 아래 next-action은 당시 기록이며 현재 실행 승인 아님:

# RGB spawn/no-listen02 — 2026-09-28

**M3 SIGNAL RGB-SPAWN-NO-LISTEN ISOLATION FAIL.** RGB139/listen0/callback0 confirmed; settling20/runtime2 then RenderThread1 null EXECUTE crash. Telemetry/result saved. Active listen NOT NECESSARY for reproduction; root cause NOT_CONFIRMED. cleanupFAIL/postunverified/server0xC0000005/portsreleased. [보고서](docs/M3_SIGNAL_RGB_NO_LISTEN02_2026-09-28.md).

---
Historical records:

# RGB no-listen telemetry fix — 2026-09-28

**RGB NO-LISTEN TELEMETRY FIX = OFFLINE VERIFIED.** Existing listening helper reused; primitive metadata + failure persistence. 신규6/신호53 PASS, actual0. Original no-listen01 FAIL/runtime0/20/render NOT_EVALUATED 유지. [보고서](docs/M3_SIGNAL_RGB_TELEMETRY_FIX_2026-09-28.md).

---
Historical records:

# Signal RGB spawn/no-listen — 2026-09-28

**M3 SIGNAL RGB-SPAWN-NO-LISTEN ISOLATION FAIL.** RGB139 spawned/listen0, settling20/20; new telemetry stored callable is_listening in JSON → TypeError before runtime (0/20). Final result serialization also failed. No render crash, serverexit0/postactor0; signal restoration values NOT_SAVED. Experiment question unresolved, prior RGB-absencePASS/history unchanged. [보고서](docs/M3_SIGNAL_RGB_NO_LISTEN_2026-09-28.md).

---
Historical records:

# Signal RGB-absence isolation — 2026-09-28

**M3 SIGNAL RGB-ABSENCE ISOLATION PASS.** Actual1회, RGB actor0/callback0, settling20/20 + runtime20/20, GNSS/IMU pair20/20, crash/timeout0, cleanup/restoration/postactor0/serverexit0. RGB/render-capture가 더 강한 의심 경로이나 root cause NOT_CONFIRMED. 과거 FAIL 유지; RGB/HSV/RED-GREEN은 아직 미검증. [보고서](docs/M3_SIGNAL_RGB_ABSENCE_2026-09-28.md).

---
Historical records:

# Signal Shadow03 — 2026-09-28

**M3 TRAFFIC-SIGNAL RGB SHADOW FAIL.** Shadow03 fullsensorpreparePASS/settling20/skip21 후 첫RGB수신전 RenderThread2 readaccessviolation. 기존과유사하나identicalsignature아님. RGB0/HSVNOT_RUN,cleanupFAIL/postunverified/serverexit3. Ownershipfix실제생성경로통과,원FAIL유지. [report](docs/M3_SIGNAL_SHADOW03_2026-09-28.md).

---
Historical records:

# Signal output ownership — 2026-09-28

**SIGNAL SENSOR-OUTPUT OWNERSHIP FIX = OFFLINE VERIFIED.** Signal adapter만 sensors child전달;exclusivecreation유지. 신규4/신호42/M3회귀727PASS,actual0. Shadow02FAIL/RGB·HSV NOT_RUN유지. [report](docs/M3_SIGNAL_OUTPUT_OWNERSHIP_FIX_2026-09-28.md).

---
Historical records:

# Full Signal Shadow 02 — 2026-09-28

**M3 TRAFFIC-SIGNAL RGB SHADOW FAIL.** shadow02 base settling20/20/skip20 후 SensorTap.mkdir의 existing result root 충돌(FileExistsError). GNSS/IMU/RGB 및 PhaseA/B/HSV NOT_RUN. Servercrash없음,cleanup/restoration/postactor0/exit0. 기존FAIL/PASS 이력유지. [report](docs/M3_SIGNAL_SHADOW02_2026-09-28.md).

---
Historical records:

# Signal prepare isolation A — 2026-09-28

**M3 SIGNAL PREPARE ISOLATION A PASS.** settling follow-view만OFF;20/20ticks8670–8689,skip20,spectatorRPC0,cleanup/restoration/postactor0/exit0. 새crash0. 원인미확정/timingconfound유지;signalRGB/HSV/RED-GREEN NOT_RUN. [report](docs/M3_SIGNAL_PREPARE03_ISOLATION_A_2026-09-28.md).

---
Historical records:

# Prepare02 actual result — 2026-09-28

**M3 SIGNAL PREPARE-ONLY SMOKE FAIL.** prepare02 static preflightPASS/group28,29,30/freezeSUCCESS; tick5432–5434,completeiterations2/20,3rdget_spectator10stimeout. PID24496 RenderThread2 accessviolation0x0/exit3;cleanupFAIL/postunverified. No retry;originalfailurespreserved. [report](docs/M3_SIGNAL_PREPARE02_2026-09-28.md).

---
Historical records:

# Static target structure fix — 2026-09-28

**PREPARE-SMOKE HARNESS FIX = OFFLINE VERIFIED.** list/tuple 구조만 정규화; 숫자·identity·필드비교유지/tolerance0. 신규6/prepare8/신호34/M3회귀719PASS. 원prepareFAIL/이전RenderThreadcrash유지,actual0. [report](docs/M3_SIGNAL_STRUCTURE_FIX_2026-09-28.md).

---
Historical records:

# Prepare-only smoke 결과 — 2026-09-28

**M3 SIGNAL PREPARE-ONLY SMOKE FAIL** — runner JSON/native tuple-list static-target comparison defect; prepare0/20ticks0/groupfreeze0/actors0. Server8900 normalexit0/postTown02asyncnullactor0. Previous RenderThread path not exercised; no retry. [report](docs/M3_SIGNAL_PREPARE_SMOKE_2026-09-28.md).

---
Historical records:

# Latest signal Shadow attempt — 2026-09-28

**M3 TRAFFIC-SIGNAL RGB SHADOW FAIL.** Actual attempt1 m3signal-20260928-shadow-01;Town02 road5/lane-1/light28 geometry selected. Prepare settling spectator RPC10s timeout,server PID14900 exit3. RGB/PhaseA/B0,HSV/holdout NOT_RUN;cleanup FAIL/post restoration NOT_VERIFIED. No retry. Foundation checkpoint78dc12d pushed;new9+signal17 tests26/M3 regression711PASS. M2 COMPLETE/lead limited integration unchanged. [report](docs/M3_SIGNAL_SHADOW_2026-09-28.md).

---
Previous records preserved:

# 최신 오프라인 결과 — 신호 관측 최소 기반

**Front RGB traffic-signal ROI/color foundation = OFFLINE VERIFIED (synthetic). Actual signal perception / RED stop / GREEN restart = NOT_RUN.** 기존TrafficSignalObservation/WorldState/Behavior/Camera packet/Route projection재사용,explicit ROI+HSV policy만신규구현;production thresholds없음. 신규17/M3관련702PASS. 실제저장single-lead image는신호calibration근거없음. Missing/UNKNOWN과validabsence분리/GTstate입력0. D2checkpointdb918fe push완료,앞차LIMITED FIRST INTEGRATION COMPLETE 및exact0/production한계유지. 이번코드/문서미commit,CARLA/Notion0. [상세](docs/M3_SIGNAL_OFFLINE_2026-09-28.md).

---
아래는 이전 기록이다.

# 앞차 기능 사용자 승인 — 제한된 1차 통합 완료

**M3 lead-vehicle function = LIMITED FIRST INTEGRATION COMPLETE.** 현재 ODD에서 sensor-only detection/selection, temporary gap/relative speed, CRUISE→FOLLOW, sustained FOLLOW, stopped-lead response actual verified. Normal stop은기존 sensor/GT≤0.2m/s 연속≥1s 기준이며 actual hold2.85s. Normal exact0 미도달(last0.0386m/s). Production following/estimators/selector, exact standstill, general real-time guarantee, multi-vehicle/occlusion/multiple-seed robustness NOT_VERIFIED. D2세FAIL보존. 다음범위는 Front RGB traffic-signal offline foundation이며 actual은자동실행하지않는다.

---
이전 기록:

# 최신 실제 결과 — M3-D2 no-catch-up pacing PASS

**M3-D2 SENSOR-BASED STOPPED-LEAD RESPONSE PASS.** Actual1회 `m3d2-20260927-stopped-lead-04`,18초완료/FOLLOW275/CRUISE82,exact tick<50ms0,observation RTF0.990463. Maxage0.150000002s/5tick0/6tick0/INVALID0. Lead exact0+11.65s,ego≤0.2 +14.95s/normal hold2.85s,normal exact0 NOT_REACHED(last0.038635m/s,target0.104557). 기존≤0.2m/s·≥1s 정지기준PASS이며 finalization 제동후0과구분. Min/finalGTgap3.136827/3.136949m,collision0/GTfallback0/drain/cleanup/복원actor0/serverexit0. Pacer8/M3 685/Windows1083PASS. Retry03 checkpointff78f54 push;신규수정/결과미commit. D2세FAIL180hash보존/sustainedFOLLOW PASS/M2 COMPLETE유지. [범위·수치·한계](docs/M3_D2_NO_CATCH_UP_2026-09-27.md).

---
아래는 이전 기록이다.

# 최신 실제 결과 — D2 retry03

**M3-D2 retry03 FAIL / runtime ABORTED.** Actual1회 m3d2-20260923-stopped-lead-03, +10.700s/frame4408/source4402 age0.300000004470s로INVALID. 5tick허용1회/6tick거부1회. Early consume source갱신은ABORT전102회로실제작동했지만실제지연은남았다. FOLLOW124/CRUISE86,정상lead/ego정지NOT_REACHED. Min/finalGTgap6.213182/6.222846m,collision0/GTfallback0/stop hold1s/drain/cleanup/복원actor0/serverexit0. Checkpoint048fcc4 push,관련96/Windows1075PASS,원두run120hash보존. 추가수정·재시도없음. SustainedFOLLOW PASS/정지응답NOT_VERIFIED/M2 COMPLETE유지. [보고서](docs/M3_D2_RETRY03_2026-09-23.md).

---
아래는 이전 기록이다.

# 최신 오프라인 진단 — D2 completed-result handoff

**D2 critical-path ordering fix offline verified; actual revalidation NOT_RUN.** 1628 결과는 다음 tick1630 시작28.082ms 전에 이미 완성됐지만 기존 runner는 tick/수집 후에만 관측을 조립했다. 316.517ms는 생성→assembly 시작 구간이며 단일 lock/IO 원인은 미확정이다. FOLLOW cycle 입구에 완료 결과 poll을 추가하고 기존 제어 전 poll도 유지했다. timestamp/source/freshness0.25s 불변. 신규2/관련96/M3 677PASS. run01 FAIL(float경계+delay)/run02 FAIL(6tick실제지연)/sustainedFOLLOW PASS 유지. Checkpoint faab0df push 완료, 새 순서 수정은 미commit. [진단](docs/M3_D2_CRITICAL_PATH_2026-09-23.md).

---
아래는 이전 기록이다.

# 최신 실제 결과 — corrected D2 실제 지연으로 안전 중단

**M3-D2 CORRECTED SENSOR-BASED STOPPED-LEAD RESPONSE FAIL / runtime ABORTED.** Corrected actual1회 `m3d2-20260923-stopped-lead-02`. Frame1633/source1628 age0.250000003725s는허용됐고,1634의6ticks/0.300000004470s는정상INVALID→ABORT. RGB1630 arrival287.333ms,다음결과는abort보다5.846ms늦어실제pipeline지연이다. FOLLOW123/CRUISE87,정상lead/ego정지NOT_REACHED;ABORT후stop hold1s/collision0/GTfallback0/cleanup복원actor0/serverexit0. Original60hash보존. Freshness checkpointbf15cfd push완료,관련94/Windows1073PASS. 추가완화·재시도없음. SustainedFOLLOW PASS유지,stopped-leadNOT_VERIFIED/M2 COMPLETE. [보고서](docs/M3_D2_CORRECTED_STOPPED_LEAD_2026-09-23.md).

---
아래는 이전 기록이다.

# 최신 오프라인 결과 — D2 freshness 경계

**D2 freshness boundary offline correction verified.** Frame3226→3231은5ticks이고age0.250000003725s는5×float32(0.05)다. 기존inclusive0.25s 경계의수치구현문제를국소수정했다. 단RGB3227 arrival186.8ms/ingress지연 및3228추론58.7ms도실측되어순수FLOAT_BOUNDARY로단정하지않는다. Timestamp기준/약3.725ns표현오차만허용,0.30s완화없음. 신규포함관련19/M3 674PASS,원60hash불변. OriginalD2FAIL/ABORTED·stopped-leadNOT_VERIFIED·sustainedFOLLOW PASS유지. CARLA/commit/push/Notion0. [진단](docs/M3_D2_FRESHNESS_DIAGNOSIS_2026-09-23.md).

---
아래는 이전 기록이다.

# 최신 실제 결과 — M3-D2 stopped-lead response

**M3-D2 SENSOR-BASED STOPPED-LEAD RESPONSE FAIL / runtime ABORTED.** Actual1회 m3d2-20260923-stopped-lead-01. Lead 감속 중 window+10.650s/frame3231에서 frame3226 관측age0.250000003725s가 기존0.25s를 초과해 INVALID→ABORT. Target4.795→2.606m/s/ego4.423→2.031m/s 감속은 확인했으나 lead정지 및 정상FOLLOW정지는 미완료다. Final/minGTgap6.295465/6.285480m,collision0,ABORTbrake1/stop hold1s,drain/cleanup/복원actor0/serverexit0. 새로운gain/threshold조정·재시도없음. [원인·원본·수치](docs/M3_D2_STOPPED_LEAD_2026-09-23.md).

Sustained FOLLOW는 승인된 actual PASS로 유지한다. 현재ODD lead detection verified, gap/relative speed Shadow verified, sensor-only observation 및 CRUISE→FOLLOW/sustained actual verified; production car-following NOT_VERIFIED. Undershoot/여러seed반복은M5로유보. Sustained checkpoint a079634 push완료;D2새변경미commit. Lead-vehicle 전체1차완료는 아직 보류, M2 COMPLETE 유지.

---
아래는 이전 기록이다.

# 최신 실제 결과 — M3-D sustained FOLLOW

**M3-D SUSTAINED SENSOR-BASED FOLLOW PASS.** Actual1회, requested gap10m/실제9.997271m, observation10.000000149s. CRUISE82/FOLLOW115/startupwait3; 최장 연속FOLLOW109주기/5.400000080s. Validlead99/99, age최대0.15s<0.25s, stale/INVALID/GTfallback/collision0. 최소GTgap9.586026m, target4.429180–5.555556m/s. Stop/drain/cleanup/settings-weather-spectator복원/actor0/serverexit0. 신규·관련13/Windows전체1062PASS. 기존Behavior/Controller/Perception 불변; first-run checkpoint55aa525 push완료. 이번시나리오·결과 미commit.

FOLLOW의 M3 1차 통합 완료로 처리 가능; **production car-following NOT_VERIFIED**. Sustained구간 undershoot최대1.409238m/s를 숨기지 않는다. 반복seed검증은M5로유보. M2 COMPLETE/M3전체미완료. [보고서](docs/M3_D_SUSTAINED_FOLLOW_2026-09-23.md).

---
아래는 이전 기록이다.

# 최신 실제 결과 — M3-D first FOLLOW

**M3-D FIRST SENSOR-BASED FOLLOW CLOSED-LOOP PASS.** Actual1회8초,CRUISE120→FOLLOW37cycles(frame6152/elapsed6.15s),validlead79/79,controlvalid157+startupwait3,stale/invalid/collision0. 기존Behavior/Controller불변,target5.5556→4.9144m/s,egoFOLLOW시작5.1608→마지막4.4198m/s. 정지포함minGTgap10.209499m,stop/drain/cleanup복원actor0/serverexit0. 신규9/전체1058PASS,원B4G두run126hash불변. B4Gcheckpoint e2cbbd7 push완료;M3-D미commit. FOLLOW37주기/undershoot관측으로production/장기안정성미검증. [보고서](docs/M3_D_FIRST_FOLLOW_2026-09-23.md).

---
아래는 이전기록이다.

# 최신 실제 결과 — B4G corrected Shadow

**M3-B4G CORRECTED SENSOR-ONLY LEAD OBSERVATION SHADOW PASS.** Support6만runtime추가,actual1회8초/valid79/absence0/invalid0. GapMAE0.027588/RMSE0.036261/P950.071404/max0.139268m,relativeMAE0.033143m/s,maxgapjump0.530523m. 355candidate reject/GT overlap79;collision0/cleanup복원actor0/serverexit0. 관련651PASS,original63hash보존. Temporary support6 actual1회/production NOT_VERIFIED/FOLLOW NOT_RUN. Local checkpoint0068794;push자동승인차단/새변경미commit. [보고서](docs/M3_B4G_CORRECTED_SENSOR_ONLY_LEAD_2026-09-23.md).

---
아래는 이전 기록이다.

# 최신 오프라인 결과 — B4G minimum support 추천

**Temporary Shadow minimum Radar support = 6 (offline recommendation).** Baseline/≥2~6만저장79frame재생. ≥6은validlead79/absence0/overlap79유지,frame7289오차−3.832208→+0.017353m. GapMAE0.028157/RMSE0.039953/P950.066222/max0.210600m. Frame7153은lanefilter없이기존정상선택유지. 신규7포함관련135PASS,original63hash불변. Gate는analysisutility에만존재/runtime미연결/correctedactual NOT_RUN/production NOT_VERIFIED. Duplicate suppression 및point-level lane relevance는insufficient로runtime미적용. OriginalB4GFAIL/M2 COMPLETE/B4F PASS유지.

[분포·2~6비교·추천한계](docs/M3_B4G_MIN_SUPPORT_2026-09-23.md).

---
아래는 이전 분석 기록이다.

# 최신 오프라인 결과 — B4G point-level lane relevance

**point-level lane relevance insufficient.** 기존lane폭4m/±2m와sensorEgoState/Route projection만재사용한79frame비교. Frame7289 nearhit의route offset−0.763361m는corridor내부여서유지되고far-tail만제거돼P10오차−3.832208→−4.579127m로악화. Frame7153에도새6.435956m오차발생. Filter MAE0.165463/RMSE0.889480m,correctedselector미선정/actual준비보류. 신규5포함관련133PASS,original63hash불변,production/CARLA/inference/commitpush0. Duplicate suppression=rejected as fix. Original B4G FAIL/M2 COMPLETE/B4F PASS유지.

[점별5+15표·79frame비교](docs/M3_B4G_POINT_LANE_REPLAY_2026-09-23.md).

---
아래는 이전 분석 기록이다.

# 최신 오프라인 결과 — B4G duplicate suppression 비교

**Duplicate suppression 0.3/0.5/0.7 replay 완료; 유효한 corrected selector 미선정.** 저장79frame baseline 전체selection동일 재현. 문제candidate10과GT-bestcandidate1의bbox IoU0.047401, 다른모든candidate와도max0.080552여서세threshold모두문제후보유지. Gap maxerror3.832208m해소실패,corrected actual준비보류. 신규8/관련275PASS,productionselector/P10/median변경0,CARLA/inference0. OriginalB4GFAIL/인프라20/20PASS/원run63hash보존. Temporary corrected selector=INSUFFICIENT_EVIDENCE, production=NOT_VERIFIED. M2 COMPLETE/B4F PASS유지.

[79frame비교·원인·범위](docs/M3_B4G_DUPLICATE_REPLAY_2026-09-23.md).

---
아래는 이전 실제 실행 기록이다.

# 최신 실제 결과 — M3-B4G sensor-only lead Shadow

**M3-B4G SENSOR-ONLY LEAD OBSERVATION SHADOW FAIL.** Actual1회/8.000000119s/79 same-frame, valid lead79/absence0/invalid0. GT bbox overlap79/79이지만 frame7289의 혼합 Radar 지지 후보 선택으로 gap max error3.832208m/maxjump3.951513m; 안정적인 lead 선택 PASS 아님. Gap MAE0.075827/RMSE0.432960m, relative-speed MAE0.033145m/s. Runtime infrastructure20/20·collision/INVALID/fallback0·stop/drain/cleanup/restoration/postactor0/serverexit0은 PASS이며 원본 status를 덮어쓰지 않았다. 신규15/관련267/WindowsWSL1011 PASS. B4Fcheckpoint f6165c7 push완료; B4G미commit/staged0. Production estimators NOT_VERIFIED / FOLLOW NOT_RUN. M2 COMPLETE 및 curve1회PASS 유지.

[실패 frame·수치·GT 격리·원본 보존](docs/M3_B4G_SENSOR_ONLY_LEAD_2026-09-23.md).

---
아래는 이전 단계 기록이다.

# 최신 실제 결과 — M3-B4F gap + relative-speed Shadow

**M3-B4F ACTUAL GAP + RELATIVE-SPEED SHADOW PASS.** Actual1회/8.000000119s/79 Camera=Radar=exact GT. P10 gap MAE0.027558/RMSE0.033897/P950.064769/max0.114139m; median relative-speed MAE0.033151/RMSE0.052912/P950.104473/max0.207109m/s, 부호79/79. Same-frame ego/lead GT velocity 벡터 평가 전용 기록. Collision/INVALID/GTfallback0, Sensor/GTstop1.000000015/1.050000016s, drain/cleanup/restoration/postactor0/serverexit0 PASS. 신규9/관련252/WindowsWSL996 PASS. B4Echeckpoint2a58354 push완료; B4F미commit. Production추정기NOT_VERIFIED/FOLLOW NOT_RUN, M2 COMPLETE유지.

[전체 결과·세션·범위](docs/M3_B4F_ACTUAL_GAP_RELATIVE_SPEED_2026-09-23.md).

---
아래는 이전 단계 기록이다.

# 최신 상태 — M3-B4E relative-speed offline 검증

**M3-B4E minimal relative-speed interpretation offline validation PASS.** 저장 B4D corrected 79 frame만 분석. Temporary gap=P10 유지; temporary relative-speed=eligible bbox raw radial velocity median. Scalar proxy MAE0.033187/RMSE0.052929/P950.104485/max0.207110m/s, 부호79/79. 실제 순간 GT velocity vector 미저장: scalar proxy와 position-derived interval reference를 분리했으며 production=NOT_VERIFIED/actual relative-speed Shadow=NOT_RUN. 신규11/관련243 PASS(exit0), CARLA/inference/Notion0. B4D checkpoint17e3307 main push 완료, B4E미commit.

[수치·GT 한계·원본 보존](docs/M3_B4E_RELATIVE_SPEED_2026-09-23.md).

---
아래는 이전 단계 기록으로 보존한다.

# 최신 실제 결과 — B4D corrected gap Shadow (2026-09-23)

**M3-B4D CORRECTED ACTUAL GAP SHADOW PASS.** 새6m/s speed guard만제거(다른숫자교체없음),동일ego20/lead15조건actual1회8.000000119s완료. Processed79/GT79/Radar79/네후보79유효. Gapinitial29.997273→final26.182461m,min26.182461/max33.373403m. Collision/INVALID/GTfallback0,Sensor/GTstop1.000000015/1.050000016s,drain/cleanup/restoration/postactor0/serverexit0PASS.

Minimum은frame9030에서−0.772536m과소추정/maxjump1.201775m으로채택보류. **Temporary Shadow 추천=P10 longitudinal clearance**(MAE0.027550/RMSE0.033880/P950.064769/max0.114139m),production=NOT_VERIFIED. 같은run평가용GT-bestbbox기준이며제어/leadselection연결없음. Originalgap-01FAIL/ABORTED/45frame기록62개hash보존. 관련102/WindowsWSL976PASS,이번수정3source파일만,미commit/staged0/Notion0. [전체비교·근거](docs/M3_B4D_CORRECTED_GAP_2026-09-23.md).

---
아래는최초FAIL및이전상태로보존한다.

# 최신 실제 결과 — M3-B4D gap Shadow (2026-09-23)

**M3-B4D ACTUAL GAP SHADOW FAIL / runtime ABORTED / actual1회.** 이번에추가한ego>6m/s safety supervisor가4.600000069s/frame15701에서6.028863942m/s를감지해중단. 당시gap30.255255m/collision0/INVALID0/association정상으로gap부족실패가아니다. 기존B4B성공run도max6.109467m/s였으므로기존과도응답을고려하지못한이번harness준비조건오류다. 기준수정·재주행없음.

Same-frameGT/association45/45확보. 부분minimumMAE0.019951/RMSE0.025612/P950.052585/max0.078689m이나30m이상거리만확보되어temporary=INSUFFICIENT_EVIDENCE/production=NOT_VERIFIED. Cleanup/restoration/independentactor0/serverexit0PASS; 실제1s정지유지는미검증. 신규8포함관련102/Windows·WSL976PASS. B4Ccheckpoint2852c7bpush완료;B4D변경미commit/staged0. M2 COMPLETE/B4B PASS유지. [보고서](docs/M3_B4D_ACTUAL_GAP_2026-09-23.md).

---
아래는B4D실행전기록이다.

# 최신 상태 — M3-B4C minimal gap offline calibration (2026-09-23)

**INSUFFICIENT_EVIDENCE — same-frame GT gap 0/79, temporary estimator 미선정.** 기존79frame의 min/P10/P25/median clearance는79/79 계산 가능하나 lead 3D GT가 저장되지 않아 정확도 bias/MAE/RMSE/P95/max는 미측정이다. Initial29.997m를79frame GT로 재사용하지 않았다. UNIQUE-only1/79. 계산 기반 신규18/M3관련570/Windows·WSL각968 PASS(exit0). Actual CARLA/새 inference0. [결과와 누락 근거](docs/M3_B4C_GAP_CALIBRATION_2026-09-23.md).

B4B checkpoint `2f5faef37a4fa2067418d92bc0d04d95b5f57146` push완료. B4B actual association PASS 유지; B4B57/B3B4원본55/unrelated53 hash불변. B4C 미commit/미push/staged0. M2 COMPLETE/curve1회PASS 유지. Actual gap Shadow 및 production gap estimator 미검증.

---
아래는 B4C 분석 전 기록이며 미commit/다음 행동 표현은 당시 상태다.

# 최신 실제 결과 — M3-B4B Radar-camera association (2026-09-23)

**M3-B4B ACTUAL RADAR-CAMERA ASSOCIATION SHADOW PASS.** Actual1회 / processed79 / same-frame Radar79 / missing0. GT-visible79 중 best positive-IoU candidate79개 모두 Radar evidence 있음(79/79); IoU≥0.5의73frame도73/73. 단 lead-matched bbox 내부824point 중822ambiguous/2unique로, production identity/gap/relative speed 정확도 검증은 아니다. Candidate0.10/raw0.05 유지.

B4A checkpoint `85c79796380bb689a85e595e5d1d99f2b9ae2ba9` push/localremote일치. 신규시험0, 기존950 Windows/WSL sourcehash일치. Runtime18/18 PASS/exit0; INITIALIZING1/READY191/INVALID0/GTfallback0/collision0. Sensor/GT stop1.000000015/1.050000016s. Front/detector drain·새livecleanup exactowned8개absence·restoration·independentactor0·serverexit0. 원run57/기존B3B4원본55/unrelated53hash불변. M2 COMPLETE/curve1회PASS 유지. [수치·해석·overlay](docs/M3_B4B_ACTUAL_ASSOCIATION_2026-09-23.md). 이번결과미commit/미push/Notion0.

---
아래는 B4A 및 이전 단계 기록이다.

# 최신 상태 — M3-B4A minimal association (2026-09-23)

**M3-B4A minimal Radar-camera association offline foundation PASS. Actual Radar-camera association Shadow = NOT_RUN.** Same-frame / polar→Cartesian / 정적 Radar→Camera 투영 / bbox 내부·겹침 AMBIGUOUS / bounded Radar64frame / B2D 원 startup eligibility 보존을 구현했다. Association 입력만 confidence0.10, detector raw0.05 유지. 기존 runner의 선택형 `--association` 및 final drain 로그 연결까지 mock 검증했다.

신규36/M3관련552/Windows·WSL각950 PASS(exit0). GT 독립성 추가 fixture의 session 이름 차이 실패1개를 테스트에서 수정했고 최초 실패 로그를 보존했다. B3B4 원본55/unrelated53 hash 불변. M2 COMPLETE/curve1회PASS 유지. gap/상대속도/clustering/Behavior/과거 replay 없음. 미commit/미push/staged0, CARLA/API0. [최소 구현·검증·다음 actual 연결](docs/M3_B4A_MINIMAL_ASSOCIATION_2026-09-23.md).

---
아래는 B4A 구현 전 B3B5 기록이며, threshold 미적용은 당시 상태다.

# 최신 상태 — M3-B3B5 confidence offline analysis (2026-09-23)

**M3-B3B5 detector confidence calibration offline analysis PASS. Production detector confidence threshold = NOT_VERIFIED.** 기존B3B4 immutable79frame/4795candidate만분석, CARLA/API/새inference0. IoU0.3/0.5/0.7 baseline lead frames78/73/64. 임시Shadow confidence **0.10 추천(미적용)**: 동일matchable frame집합유지, 후보1468개(69.385%감소), mean/P95/max18.582/28/33. Unmatched를FP로단정하지않는다. Same-run calibration이며holdout/production성능은미검증.

신규33/M3관련516/Windows·WSL각914 PASS(exit0), 독립sweep45/45검산PASS. [분포·누락frame·범위](docs/M3_B3B5_DETECTOR_CONFIDENCE_CALIBRATION_2026-09-23.md). B3B4코드3b72885323d6d558e08b4e09e7d0f566c648479a/문서79fcd294f7eaaea71778b3fb45729a0bbd6cd39b push완료. B3B5는미commit/staged0. Original B3B4 FAIL / corrected cleanup PASS / infrastructure CORRECTED PASS / positive YES / new live cleanup NOT_RUN 유지. M2 COMPLETE/curve1회PASS 유지.

---
아래는 B3B5 분석 전 상태다.

# 승인된 B3B4 상태 / B3B5 offline analysis 진입 (2026-09-23)

- Original B3B4 runtime/overall verdict = **FAIL** (internal window state COMPLETED_WINDOW와 구분).
- Corrected cleanup re-audit = **PASS**.
- B3B4 infrastructure verdict = **CORRECTED PASS**.
- Positive vehicle detection observed = **YES**, visible processed79/79.
- New cleanup verifier actual CARLA validation = **NOT_RUN**.
- Production detector accuracy = **NOT_VERIFIED**.

B3B4 구현+cleanup 보완 코드/tests11개 checkpoint `3b72885323d6d558e08b4e09e7d0f566c648479a` push 완료. 원본FAIL/report/manifest/evidence55개와 unrelated53개는 보존한다. 다음 승인 범위는 저장된79frame/4795candidate의 B3B5 confidence·unmatched candidate 분석이며, CARLA/새 inference/production threshold 적용은 하지 않는다.

---
아래는 checkpoint 이전 기록이다.

# 최신 해석 — M3-B3B4 cleanup corrected offline re-audit (2026-09-23 KST)

**Original overall FAIL preserved; corrected cleanup / infrastructure re-audit PASS.** 원본 `m3b3b4-20260923-single-lead-01` 55/55 hash 불변. 독립 post enumeration의 owned8개/잔존0, detector·sensor drain, intentional stop, collision0, restoration/server exit0를 재확인했다. lead139/child140 destroy bool은 원본에 직접 저장되지 않아 당시 실행 source/error log에 근거한 추론임을 명시한다.

새 cleanup은 action과 world enumeration을 분리하고 독립 post도 요구한다. 신규30/M3관련483/lifecycle134/Windows·WSL각881 PASS, corrected audit25/25 PASS(exit0). **새 live cleanup verification actual CARLA = NOT_RUN**, 이번 API/재주행0. Actual positive detector79/79 관측은 유지하되 후보4795개의 FP/threshold 및 production accuracy는 미검증이다. 원본FAIL 보고서/JSON은 덮어쓰지 않았다. [상세·한계·증거](docs/M3_B3B4_CLEANUP_REAUDIT_2026-09-23.md).

M2 COMPLETE / curve1회PASS 유지. 새 변경 미commit/미push, staged0, unrelated 보존.

---
아래는 원본 실행 당시 FAIL 기록이며 그대로 보존한다.

# 최신 실제 결과 — M3-B3B4 single-lead detector Shadow (2026-09-23 KST)

**M3-B3B4 SINGLE-LEAD DETECTOR SHADOW FAIL. Positive vehicle detection observed = YES.** Actual1회, warmup10회와8.000000119s 관측/안전정지 완료. RGB/Radar 각222frame 정상수신, window159RGB /eligible79/processed79/superseded0/failure0. GT VISIBLE79/positive79. INITIALIZING1/READY191/INVALID0/GTfallback0/collision0. 정확도/production confidence·IoU PASS는 아니다.

전체FAIL 직접 조건은 신규lead cleanup 확인의 `get_actor(id) is None` 결과(`lead_absent=false`)다. 기존 actor cleanup·Front/detector drain·settings/weather/view restoration은PASS, 별도SessionObserver는Town02/async/null/rendered/actor0을 실제확인했다. CARLA0.9.16의actor-description cache를 생존검사로 오해한 경로가 source-supported 원인후보다. 원본FAIL을 바꾸거나 actual재시도/수정하지 않았다. 전용PID25676 정상종료exit0/port0.

신규40/관련453/Windows·WSL전체각851 PASS 후 한 번만 실행. Perception venv에carla0.9.16만추가/project venv불변. B3B3문서 `b86c42c9b29c28dbc118e922e64d64e65321829f` commit/push완료; B3B4코드·결과미commit/staged0. M2 COMPLETE/curve1회PASS 유지. [사전기준·실행수치·실패분석](docs/M3_B3B4_SINGLE_LEAD_SHADOW_2026-09-23.md).

---
아래는 B3B4 전 설계 상태로 보존한다.

# 최신 설계 — M3-B3B3 single-lead Shadow runner preflight (2026-09-23 KST)

**설계 정리 완료; unified environment import preflight BLOCKED: perception venv에 carla 미설치. Actual single-lead vehicle detection Shadow = NOT_RUN.** 동일 source의 프로젝트/torch/torchvision/rfdetr import 및 CUDA 가시성은 확인했고, 추가 의존성은 carla0.9.16 한 개로 좁혔다. 설치/모델 생성·추론/CARLA/API/새테스트0. A안 단일process, exact lead allowlist, actual static RGB warm-up10회, GT2D projection/동일frame평가, bounded 결과저장/종료를 설계했으며 아직 미구현이다.

기존90m Route를 사용하는 첫 detector 관측은 lead가 road12 끝까지 진행하는 문제를 피하도록8초 window를 추천한다. 90m 완주나 FOLLOW 검증이 아니며 실행 전 사용자 검토 대상이다. B3B2 코드 `7fb7622c7c62592535db74b6be58f6d8fea29f99`, 문서 `aa0ad72c8335a7c5beba28bcd30a1910f090c8c3` commit/push 완료, 기존41/446/Windows·WSL811 PASS sourcehash일치. 새 B3B3 문서는 미commit/미push. [설계·환경·시나리오 제약](docs/M3_B3B3_SINGLE_LEAD_SHADOW_RUNNER_PREFLIGHT_2026-09-23.md).

---
아래 B3B2 미commit 표현은 당시 기록이다.

# 최신 구현 — M3-B3B2 detector scheduler offline foundation (2026-09-23 KST)

**M3-B3B2 detector scheduling/latest-frame offline foundation PASS. Actual single-lead vehicle detection Shadow = NOT_RUN.** Camera every-frame20Hz는 그대로 두고 armed measurement frame 기준 stride2의 nominal10Hz eligibility, 단일 비동기 worker와 pending1개 latest-frame 교체, 원 frame/time 보존, bounded 결과/진단, warm-up 분리 및 제한시간 shutdown/seal을 구현했다. 실제 adapter 연결·association·production confidence 확정은 하지 않았다.

신규41/41, 관련446/446, Windows Python3.12.14·WSL Ubuntu22.04.5/Python3.10.12 전체각811/811 PASS(exit0). fake backend 오프라인 검증이며 actual CARLA 동시 처리율을 증명하지 않는다. B1은 pairing 후 payload를 제거하므로 향후 Radar frame F association에는 별도 bounded retention이 필요하다. 첫 actual 환경은 perception venv runner+worker(A안)를 추천하며 아직 설치·연결하지 않았다.

B3B1 코드 `d2de46fed046038d8f6764b45b837841968c0cd8`, 문서 `4360cfed610404f036d38c0fb0bf0bbd6e23ec87` commit/push 완료. 새 B3B2는 미commit/미push·staged0. M2 COMPLETE/curve1회PASS/B2B raw actualPASS 유지. 이번 CARLA/API/모델다운로드/실제추론/Notion0. [정책·테스트·환경 비교](docs/M3_B3B2_DETECTOR_SCHEDULER_OFFLINE_2026-09-23.md).

---
아래 B3B1 미commit 및 scheduler 미구현 표현은 당시 상태다.

# 최신 검증 — M3-B3B1 RF-DETR Nano offline benchmark (측정 2026-09-22 / 기록 09-23 KST)

**RF-DETR Nano offline inference benchmark PASS. CARLA vehicle detection accuracy NOT_VERIFIED.** 별도 WSL Python3.10.12 venv에 rfdetr1.10.1/torch2.10.0+cu128/vision0.25.0+cu128를 설치하고 공식Nano weight1개를 검증했다. RTX4060Ti CUDA:0 FP32 actual inference, 기존 empty-road BGRA22/22장→B3A conversion PASS, 총105calls/exception0. 실제 input384×384, bbox원1280×720/frame/time보존. CARLA/API/new scene/Behavior/Notion0.

신규22/관련424/Windows·WSL전체각770/770 PASS(exit0). 22장×2 steady 전체 평균24.200/P95 50.042/max58.044ms, 최초1517.785ms, peak allocated160.441MiB/reserved186MiB. collection threshold0.05에서 차량후보253개와 배경 오탐 확인; production confidence NOT_DEFINED. CARLA 동시 VRAM/20Hz 성능·positive detection accuracy는 미검증이며 production detector 확정은 아니다.

B3B0 Markdown4개 checkpoint `9e939361c2600a5ec62b5c5f68dcb450ed61ebf1` commit/push 완료. B3B1 코드/통합script/테스트/기록은 미commit·미push·staged0. 기존source114/unrelated53/과거B2Bevidence74개 hash불변, 기존 project venv freeze불변. M2 COMPLETE/curve1회PASS/B2B raw actualPASS 유지. [환경·수치·최초 보조 실패·오탐·한계](docs/M3_B3B1_RFDETR_NANO_BENCHMARK_2026-09-22.md).

---
아래 B3A 및 이전 NOT_RUN/미commit 문구는 당시 기록이다. B3A checkpoint는 코드107c1c8b071dfb6d909d6f6fa07a23d7df53d902 / 문서9d4c932a68dd5fda717ce48949de930c3df25de1로 보존됐다.

# 최신 구현 — M3-B3A Front RGB 2D 차량 후보 인터페이스 (2026-09-22)

**M3-B3A Front RGB vehicle-candidate detection interface offline foundation PASS.** 기존 Camera raw 계약을 재사용하고 immutable BGRA→별도 RGB/BGR, 원영상 bbox/identity/frame/time, 명시적 class/confidence, SUCCESS/FAILURE와 정상 후보0 구분을 구현했다. fake backend 신규55/관련369/Windows·WSL전체각748/748 PASS(exit0). 저장된 실제BGRA22개는 shape/channel/hash만 확인했으며 detector를 호출하지 않았다.

**Actual vehicle detector inference = NOT_IMPLEMENTED / NOT_RUN.** 실제 성능/association/gap/speed/Behavior/live 연결은 미검증이다. Actual Radar longitudinal relative-speed accuracy=NOT_VERIFIED, B2D offline PASS/B2B actual raw PASS/M2 COMPLETE/curve1회PASS 유지.

B2D 코드 `f970486a0a1b044b86ba4b1d09960417d47134ce`, 문서 `66d818b76a3ba6d5eb150446f1b44d636aaf2737` commit/push 완료. B3A는 미commit/미push·staged0, 이번CARLA/API/모델설치·다운로드/Notion0. [계약·검증·한계](docs/M3_B3A_VEHICLE_DETECTION_INTERFACE_OFFLINE_2026-09-22.md).

---
아래는 B2D 최초 보고 당시의 기록이며 미commit 표현은 당시 상태다.

# 최신 구현 — M3-B2D Radar startup validity 오프라인 기반 (2026-09-22)

**M3-B2D Radar startup velocity validity offline foundation PASS.** 기존 raw packet/finite velocity/geometry 유효성과 startup-derived eligibility를 분리했다. 같은 session·sensor·config에서 더 작은 frame/time의 accepted Radar measurement가 없으면 STARTUP_NO_PREDECESSOR로 파생 관측을 보류한다. 첫 raw packet 삭제·clamp 없음, 늦은 RGB pairing에도 원래 판정을 유지하고 재생성 시 새 instance로 초기화한다.

신규39/관련330/Windows Python3.12.14·WSL Ubuntu22.04.5/Python3.10.12 전체각693/693 PASS(exit0). 실제 원본457 Radar packet replay에서 첫1개 보류/후속456개 eligible, raw 판정·값 불변. **Actual Radar longitudinal relative-speed accuracy = NOT_VERIFIED.** live ingress 연결/실제 B2D 통합은 NOT_RUN이며 Perception/association/Behavior 미구현이다. 기존 B2B actual raw PASS/M2 COMPLETE/curve1회PASS 유지.

B2C 문서 checkpoint `b961e3ab20c5e5eeb4d5316db317415afc82e3f1` commit/push 완료. 이후 B2D는 미commit/미push·staged0, 이번 CARLA/API/actor0·Notion0. [규칙·검증·한계](docs/M3_B2D_RADAR_STARTUP_VALIDITY_2026-09-22.md).

---
아래는 B2C 분석 당시의 기록이며 미구현/미commit 표현은 당시 상태다.

# 최신 분석 — M3-B2C Radar startup velocity 의미 검토 (2026-09-22)

**M3-B2B ACTUAL RAW SENSOR BRING-UP PASS 유지. M3-B2C Radar startup velocity semantics reviewed offline; root cause unconfirmed.** 성공 기록4개는 `7babf32245993e134a3ca314052c2cbeadace02b`로 commit/push했다. 기존457 Radar packet/19,606detections 분석에서 수천 m/s는 frame13461/time18.691299077123404s의 첫40개에만 존재한다. 이후456packet 범위 -6.127133~0.000980m/s. 정지GNSS/phase와 공식 위치차분 구현은 startup transient 가설을 지지하지만 Radar measurement transform/서버 PrevLocation 미기록으로 원인 확정 불가.

Raw 필터/값변경/추가actual/API/WSL/새테스트/Perception 구현 없음. Velocity만 startup validity를 분리하는 방향은 **제안**이며 미구현이다. 이번 분석 문서/파생자료는 미commit/미push. M2 COMPLETE/curve1회PASS 유지. [B2C 분석·분포·근거](docs/M3_B2C_RADAR_VELOCITY_REVIEW_2026-09-22.md).

---
아래는 B2B 성공 당시의 기록이다.

# 최신 실제 검증 — M3-B2B raw Shadow bring-up PASS (2026-09-22)

사용자 승인 후 성공 run의 경량 보고/상태만 `Record M3-B2B actual raw sensor bring-up` checkpoint로 보존한다. 아래 미commit 표현은 최초 보고 당시 상태다. 다음 단계는 원본만 읽는 M3-B2C Radar startup velocity 의미 분석이며 구현/실제 재실행은 포함하지 않는다.

**M3-B2B ACTUAL RAW SENSOR BRING-UP PASS. Actual Front RGB/Radar raw Shadow collection verified.** `m3b2b-20260922-front-empty-geometry-03` 실제1회에서 Camera view/ego sensor control426cycles,Front각457accepted/457pairs/19,606Radar detections/정상FINAL을 검증했다. raw depth>60m303개 모두 forward range검사PASS,reject0. BGRA22개81,100,800bytes 집계일치/cleanup·독립Town02 async/null/rendered/actor0 복원/전용serverexit0. 두 과거BLOCKED 원본 유지.

Radar 계약 코드 `7c9e76faa6cd350c0677f6fa9add6124373bc76c`, 문서 `e445899367b7bfcbbf70b809bdb7e4ac455a4e3e` push 완료. 기존654 PASS sourcehash일치 확인, 이번 suite재실행 없음. 새 actual결과 미commit/미push. 첫 Radar packet velocity 과도값은 원본 보존·원인미확정으로 별도 기록한다. detector/신호인지/association/gap/longitudinal relative speed/환경센서Behavior는 미검증이며 이번 PASS로 확대하지 않는다. M2 COMPLETE/curve1회PASS 유지. [실제 수집 결과](docs/M3_B2B_GEOMETRY_BRINGUP_2026-09-22.md).

---
아래는 actual 재검증 전의 기록이다.

# 최신 오프라인 보완 — M3-B2B-V Radar depth 계약 (2026-09-22)

**M3-B2B Radar depth validation contract corrected and offline verified.** CARLA0.9.16의 radial depth와 forward range를 구분하여 전방 성분 상한 검사로 수정했다. actual tuple regression 포함 신규23/관련307/Windows·WSL전체각654/654 PASS(exit0). 진단/PARTIAL/cleanup 경로 및 제어·측위·경로·센서 사양 변경 없음.

**Actual Front RGB/Radar raw collection remains NOT_VERIFIED.** 두 실제 BLOCKED/제어0 원본은 그대로 보존한다. 이번 actual/API/actor0, 미commit/미push·staged0. M2 COMPLETE/curve1회 PASS 유지. [새 계약과 검증](docs/M3_B2B_RADAR_DEPTH_CONTRACT_2026-09-22.md).

---
아래는 새 계약 적용 전의 실제 진단 기록이다.

# 최신 실제 진단 — M3-B2B diagnostic rerun BLOCKED (2026-09-22)

**M3-B2B ACTUAL RAW SENSOR BRING-UP BLOCKED; actual driving NOT_RUN.** 승인된 진단 재실행1회 `m3b2b-20260922-front-empty-diagnostic-02`에서 static frame14316의 Radar depth60.1226119995m가 기존 range60m contract를 위반했다. 제어0회. primary/raw tuple·PARTIAL·callback38/38 보존, 이전 TypeError 재발 없음. 정상 FINAL 미완료 및 secondary finalization 항목2개는 유지한다. actor 제거/독립 Town02 async/null/rendered/actor0 복원 PASS, 전용server exit0.

코드 checkpoint `41ff4357e1bdc48cd39a7fa83ebcf26d482bc2d6`, 첫 BLOCKED/복구 문서 `390a974ce89aa0cd01530582b91a6e49bc2ee39a` push 완료. 기존 Windows/WSL631 PASS source hash 일치 확인; 새 테스트 실행 없음. 이번 rerun 결과는 미commit/미push. 최초 원본 불변, validator/사양 변경 없음. M2 COMPLETE/curve1회 PASS 유지. [진단 재실행 보고](docs/M3_B2B_DIAGNOSTIC_RERUN_2026-09-22.md).

---
아래는 진단 재실행 전까지의 기록이다.

# 최신 구현 — M3-B2B-R 오프라인 진단/실패 종료 보완 (2026-09-22)

**M3-B2B recovery diagnostics and failure-finalization offline foundation PASS.** Radar 거부 field/value/index·원 frame/time의 strict-JSON 진단, primary/secondary failure 구분, 정상 FINAL과 실패 PARTIAL 및 cleanup 의미 분리를 구현했다. 기존 packet-level 거부·범위 기준·mount/spec/queue/window/제어 알고리즘 유지. 신규33/33, B2A66/B1 61/M3-A50 및 관련회귀, Windows/WSL전체각631/631 PASS(exit0).

**Actual Front RGB/Radar raw collection remains NOT_VERIFIED.** 최초 frame17892의 offending value는 미기록이라 여전히 미확정. 최초 BLOCKED/제어0/secondary TypeError 원본 보존. 이번 CARLA/API/재실행0, commit/push0, staged0. [복구 결과](docs/M3_B2B_RECOVERY_2026-09-22.md). M2 COMPLETE/curve1회 PASS 유지.

---
아래는 최초 B2B actual 시도 결과이며 판정을 변경하지 않는다.

# 최신 실제 시도 — M3-B2B Front raw bring-up BLOCKED (2026-09-22)

**M3-B2B ACTUAL RAW SENSOR BRING-UP BLOCKED; actual driving NOT_RUN.** Front RGB/Radar actor 생성·각19 callback, 각18 packet/18 pair 수신 후 정지 준비 frame17892에서 INVALID_RADAR_DETECTION으로 중단했다. 제어0회/재시도0회. 거부값 세부 field는 미기록이며 원인 미확정. collector finalization 미완료와 후처리 TypeError를 보존했다. actor 제거/독립 Town02 async/null/rendered/actor0 복원 성공, 전용 server exit0. 인지 검증 PASS가 아니다.

B2A checkpoint 코드 `f538f21b1ef496fcfacb0e99dd9a675e1c6b0d76`, 문서 `1dfd2d2450abe8f9628e49c39357b19db72729a9` push 완료. 이후 B2B 신규23/관련321/Windows·WSL전체각598 PASS 뒤 실제 시도1회. B2B 코드·문서·결과는 미commit/미push. M2 COMPLETE/curve 실제1회 PASS 유지. [B2B 결과와 실패 경계](docs/M3_B2B_RAW_BRINGUP_2026-09-22.md).

---
아래 B2A 시점의 NOT_RUN/미commit 문구는 당시 기록이다.

# 최신 구현 상태 — M3-B2A callback/ingress/drain 오프라인 기반 (2026-09-22)

**M3-B2A callback / ingress / shutdown-drain offline foundation PASS**

순수 Python bridge, count/byte bounded ingress, 단일 consumer, final-frame/late-window, in-flight callback quiescence, 선택 RGB writer handoff/accounting을 구현했다. 신규66/66·B1/M3-A/관련255/255·Windows Python3.12.14 및 WSL Ubuntu22.04.5/Python3.10.12 전체각575/575 PASS(exit0). 기존 M1/M2/M3-A/B1 알고리즘·기대값 변경 없음. **Actual Front RGB/Radar CARLA collection = NOT_RUN**; 실제 actor/RPC/파일 writer·detector/association 미구현, actual Camera/Radar timing tolerance NOT_YET_DEFINED. fake writer receipt 검증을 실제 파일 저장 PASS로 표현하지 않는다. [B2A 결과](docs/M3_B2A_SENSOR_INGRESS_DRAIN_OFFLINE_2026-09-22.md).

B2 문서3개 checkpoint `ace8edc8cc6b566780f8e0088e7c5006d0a8d36e` push 완료. 이후 B2A 변경은 미commit/미push·staged0으로 사용자 검토 대기다. M2 COMPLETE 및 Town04 mild curve 실제1회 PASS 유지.

---
아래는 B2A 이전 단계의 기록이다.

# 최신 구현 상태 — M3-B1 raw Shadow collector 오프라인 기반 (2026-09-22)

**M3-B1 Front RGB/Radar raw Shadow collector offline foundation PASS**

원 frame/timestamp와 별도 arrival time, same-frame late pairing, bounded history/퇴거·중복·공백복구 진단, image persistence 분리를 순수 Python으로 구현했다. 신규61/61·관련255/255·Windows Python3.12.14 전체509/509·WSL Ubuntu22.04.5/Python3.10.12 전체509/509 PASS(exit0). 추가 경계검토 중1 FAIL은 B1 시간순서 보존 scalar로 보완했고 원 실패 로그를 보존했다. **Actual Front RGB/Radar CARLA collection = NOT_RUN**, actual perception NOT_RUN/NOT_IMPLEMENTED, actual timing tolerance NOT_YET_DEFINED. M3-A/M2/Curve 결과 유지. [B1 결과](docs/M3_B1_SHADOW_COLLECTOR_OFFLINE_2026-09-22.md). B0 문서 checkpoint push 완료. B1 결과는 사용자 승인되었고 코드 checkpoint d2a1bf6081b07330c6d65d95a49dc89be04a3c34 push 완료, 문서/상태는 별도 checkpoint로 보존한다.

---
아래는 M3-B1 이전 단계의 기록이다.

# 최신 구현 상태 — M3-A 오프라인 기반 (2026-09-21)

**M3-A observation contract and lane-relative WorldState offline foundation PASS**

신규50/50, 관련187/187, Windows Python3.12.14 전체448/448, WSL Ubuntu22.04.5/Python3.10.12 전체448/448 PASS. 기존 자료형과 Behavior를 재사용하는 별도 조립 경계에서 부재/실패·차선 slot·출처/GT 격리·명시적 age/skew 정책을 검증했다. **Actual RGB/Radar perception = NOT_RUN / NOT_IMPLEMENTED**; 실제 runner 연결/차선변경 판단은 미구현이다. M2 COMPLETE와 Town04 mild curve 실제1회 PASS 유지. [M3-A 상세](docs/M3_A_OFFLINE_2026-09-21.md).

---
아래는 M3-A 구현 전까지의 공식 상태 및 이력이다.

# 공식 현재 상태 — M2 정의 범위 완료 (2026-09-21)

**M2 — Sensor-based Ego-State / Localization closed-loop validation COMPLETE**

사용자 승인된 별도 상태: **CURVE SMOKE PASS — actual CARLA curved-road closed-loop validation completed once**. **Actual mild curved-road driving: verified once on Town04.**

최신 별도 Curve Smoke(2026-09-21 22:20 KST): **CURVE SMOKE PASS**, `curve-20260921-Town04-N0-02` 실제1회. 정적검사를 road/lane/s canonical XODR 중심선 비교로 수정(0.15m 유지), Windows/WSL398/398 PASS 후 기존61점/기존Controller·Localization·Route로 주행했다. lateral RMSE0.017424m/max0.025765m,endpoint0.248094m,Sensor/GT정지각1.000000015s,충돌0. 292PNG/125,533,392bytes 최종집계·cleanup/독립복원PASS,전용server exit0. M2완료유지/M3미착수/추가주행0. [새 결과](docs/CURVE_SMOKE_RETRY_2026-09-21.md). 아래 첫시도FAIL/NOT_RUN은 당시 기록으로 보존한다.

별도 확장 Curve Smoke(2026-09-21): **CURVE SMOKE FAIL — prepare / Route map mismatch; actual driving NOT_RUN**. Town04 road45/lane-4,127.578m/27.568도 후보를 정했지만 차량 생성 전 기존 지도 왕복조회 거리검사에서 중단됐다. 실행 진입1회/제어0회/재시도0회. cleanup/독립복원PASS,전용서버exit0. M2 완료 상태와 과거결과는 유지한다. [별도 보고](docs/CURVE_SMOKE_RESULT_2026-09-21.md).

사용자가 C6 결과와 현재 M2 완료 범위를 승인했다. Town02 약90m 거의 직선/20km/h에서 GNSS+IMU sensor-derived 폐루프 N0 정상3/3, N0±0.5m2/2, N1서로다른seed3/3, 단일 GNSS packet loss의 INVALID→ABORT 안전중단을 실제 검증했다. C6 runtime ABORTED / test PASS18/18, GT정지1.000000015s,충돌0. 새 live final counter는 C6에서73장/33,537,084bytes 실제일치 PASS,cleanup/복원/전용server정상종료PASS.

| 단계 | 공식 상태 |
|---|---|
| M0 | ✅ 완료 |
| M1 | ✅ GT-based Route/Controller validation |
| M2 | ✅ Sensor-based Ego-State / Localization closed-loop validation |
| M3 | ⬜ Signal / lead / Route-driven lane-change Perception & Behavior 설계, 구현 전 |
| M4 | ⬜ ROS2 / OpenSCENARIO 미완료 |
| M5 | ⬜ repeated evaluation / reproducibility / final submission 최종마감 전 |

M5 관련 반복시험/기록은 누적해 왔으나 최종제출단계 완료는 아니다. 현실GNSS성능/heading noise/모든fault/일반 곡선·일반도로/실차/Level3는 주장하지 않는다. 최초C1 FAIL,retry01의0.95초,C5 R3 runtimePASS/최초auditFAIL/재감사PASS와 PID11004 원인미확정세션사건을 보존한다.

N1±0.5m,별도M2 Ctrl+C,curve,N2 actual closed-loop,multiple dropout types는 **out of M2 completion requirement / optional·future extension**이다. NOT_RUN 사실을 완료로 바꾸지 않으며 M2 마감의 미충족 필수요건으로 다루지 않는다.

2026-09-21 후속 사용자 결정으로 **GNSS+IMU 유지 + 전방 RGB + 전·좌·우·후방 Radar**를 M3 기본 설계로 채택했다. Route 수행용 인접 1개 차선변경과 이후 좌/우회전·moderate traffic은 최종 Core, 단일 차선 roundabout은 Strong Goal(필수 아님)이다. **Planned / M3 구현·실제 검증 NOT_RUN**이며 사양·알고리즘·gap 기준은 미정이다. 다음 구현 후보는 M3-A 관측/WorldState 계약의 오프라인 기반 하나다. 이번에는 문서만 갱신했다. [새 설계](docs/M3_SCOPE_MULTI_RADAR_2026-09-21.md), [M2 공식 마감](docs/M2_COMPLETE_2026-09-21.md).

---
아래는 당시 기록이며 소급 변경하지 않는다.

# 현재 상태 — M2-C6 실제 센서 가용성 상실 안전중단 PASS (2026-09-21)

**M2-C6 sensor availability loss → INVALID/ABORT actual CARLA validation PASS**

**new live final capture accounting actual CARLA validation PASS**

N0/seed2042에서 정확히1회 실행. READY99회 후 cycle101 GNSS packet1개 차단 → 같은 cycle INVALID→ABORT, GT fallback0. 고정 throttle0/brake1/steer0 적용 후 GT 연속정지1.000000015s/최종0m/s/충돌0. runtime ABORTED와 safety test18/18 PASS를 구분하며 정상 완주 FAIL 표기를 그대로 보존한다.

신규12/12,Windows/WSL369/369 PASS. 실제 live final counter/ledger/inventory/PNG가73장·33,537,084bytes로 일치, final drain/JSON/cleanup/settings/weather/spectator복원 PASS. 독립post Town02/async/null/rendered/actor0, 전용PID25964 정상종료exit0/포트해제. 추가주행0,commit/push/Notion0.

C5 N1 3-seed3/3 PASS 및 R3 최초audit FAIL/재감사PASS,PID11004 원인미확정session사건 보존. M2 전체 완료는 사용자 검토 대기다. 별도 M2 Ctrl+C NOT_RUN/optional,N1편차optional,곡선현재범위밖. [실제 결과](docs/M2_C6_SENSOR_LOSS_2026-09-21.md).

---
아래는 작성 당시 기록이며 소급 변경하지 않는다.

# 현재 상태 — C5 선별 checkpoint 보존 (2026-09-21)

**M2-C5 N1 synthetic-noise sensor closed-loop 3/3 PASS across distinct seeds**. M2 전체 완료는 아직 확정하지 않는다.

R3 original runtime `FIRST_RUN_PASS` / original auxiliary audit `FAIL` / corrected offline re-audit `PASS`를 모두 보존한다. **new live final capture counter actual CARLA validation = NOT_RUN**. PID11004 unexpected sync·복구 불일치·UI hang 후 수동 종료는 원인 미확정 session incident이며 성능 FAIL과 분리한다.

9/17 검증 코드·테스트 87개 해시 일치와 기존 15/15·72/72·Windows/WSL357/357·재감사48/48 PASS 기록을 읽어 확인했다. 새 테스트·WSL·CARLA 실행 없이 코드 checkpoint `bcfedb58bdf5084ad43fbb1ba03c2b6daa27a916`를 commit/push했다. 코드·결과 문서는 별도 checkpoint로 보존한다. 다음은 **M2 완료 기준 검토 및 추가 검증 필요 여부 결정**이다. [선별 기록](docs/M2_C5_CHECKPOINT_2026-09-21.md).

---
아래는 작성 당시 기록이며 소급 변경하지 않는다.

# 최신 상태 — C5 final-capture 오프라인 재감사 완료 (2026-09-17)

**M2-C5 N1 synthetic-noise sensor closed-loop 3/3 PASS across distinct seeds**

R1 seed2042 / R2 seed3042 / R3 seed4042를 확정한다. R3 원본 runtime FIRST_RUN_PASS 및 최초 auxiliary audit FAIL은 그대로 보존했다. cycle byte와 final-drain byte 집계를 분리한 corrected offline re-audit48/48 PASS, PNG/inventory225/225·최종107,143,770bytes·budget PASS·종료 이후 frame0·원본hash불변을 확인했다.

신규15/15,관련72/72,Windows/WSL357/357 PASS. R3 당시 live final counter는 미기록이므로 재감사 장부는 불변PNG에서 오프라인 재구성한 값임을 명시한다. 새 live counter/finalizer는 **실제 CARLA NOT_RUN**, 이번 접속/주행0. M2 전체 완료 아님. 이전 session incident는 원인 미확정으로 분리 유지한다. commit/push/Notion 없음. [재감사 보고](docs/M2_C5_FINAL_CAPTURE_REAUDIT_2026-09-17.md).

---
아래는 당시 기록을 보존한다.

# 최신 상태 — C5 R3 전용 세션 실행 / 사후 감사 보류 (2026-09-17)

R1(seed2042), R2(seed3042)에 이어 R3(seed4042)를 **실제 1회** 수행했다. R3 runtime `FIRST_RUN_PASS`, Sensor/GT 연속 정지 1.000000015s/1.050000016s, Entry Gate·주행·PNG/inventory·cleanup·복원 PASS. 그러나 사후 감사 39개 중 `final_drain_no_extra_bytes` 1개 FAIL: 종료 frame8100 PNG 1장(480,477 bytes)이 final drain에서 저장돼 마지막 cycle의 `capture_bytes`와 최종 합계가 다르다. **C5 전체 3/3 최종 PASS는 아직 확정하지 않는다.** 원본 runtime PASS와 audit FAIL 모두 보존.

SessionObserver snapshot id/frame/time 관측만 보완; 신규3/3, Windows/WSL342/342 PASS. Controller/Localization/Route/Gate 불변. 전용 CARLA PID29180은 독립 사후 async/null/rendered/actor0 확인 후 정상 종료(exit0), 포트 해제. 추가 주행·수정 재시도·commit/push·Notion 없음. M2 전체 완료 아님.

기존 PID11004 unexpected sync/in-place recovery 불일치 및 21:07KST UI hang 후 사용자 수동 종료는 별도 session incident(원인 미확정)로 유지. 상세: [R3 보고서](docs/M2_C5_R3_ISOLATED_2026-09-17.md).

---
아래는 당시 기록을 보존한다.

# C5 재개 확인 — 2026-09-17 15:35:53

시작 상태 sync=true / fixed_delta=.05가 유지되어 준비 FAIL. 추가 주행0, R2/R3 NOT_RUN. 기존 audit/Windows·WSL339 PASS 코드 해시 불변 및 local/remote8fa8e16 일치 확인. 설정을 변경하지 않았으며 원인 주체는 미확정이다.

---
아래는 당시 기록을 보존한다.

# M2-C5 준비 차단 / R2·R3 NOT_RUN — 2026-09-17

C4 checkpoint 8fa8e16 정상FF push 및 local/remote일치. audit/seed13 PASS, Windows/WSL339/339 PASS. 실제R2준비에서Town02/actor0이나sync=true,delta=.05확인→시작검사FAIL. 추가주행0,설정변경0,원인미확정. 기존N1 R1 PASS만유지. M2-C5 3/3 PASS아님. docs/M2_C5_N1_BLOCKED_2026-09-17.md 참조.

---
아래는 당시 기록을 보존한다.

# C4 결과 승인 / C5 실행 준비 — 2026-09-17

C4 N1 첫 주행 PASS 유지. audit 범위 수정 및 seed 전달 준비 검증 완료: Windows/WSL339/339 PASS. C5 R2 seed3042 / R3 seed4042는 사전 고정, 현재 NOT_RUN. 상세 docs/M2_C5_PREFLIGHT_2026-09-17.md.

---
아래는 당시 기록을 보존한다.

# 최신 상태 — M2-C4 N1 최초 센서 폐루프 (2026-09-17)

**M2-C4 first N1 synthetic-noise sensor closed-loop run PASS; repeated N1 validation NOT_RUN**

- N1 canonical B2 설정·holdout Gate 재확인,seed2042는C2와동일. profile전달/허용목록/표기만최소연결,Windows/WSL333/333 PASS.
- actual1회/exit0,INITIALIZING1/READY434/invalid0/GTfallback0. 순항MAE0.396179m/s,횡RMSE0.001206m,종점0.249077m,충돌0.
- Sensor정지1.000000015s/GT1.350000020s,PNG227/107705888bytes,저장·cleanup·복원PASS,잔존actor0.
- 보조역사해시검사는승인된m2_readiness profile변경1건으로FAIL. 원본검사를보존하고읽기대조로raw증거불변/실행후코드불변을확인. [상세](docs/M2_C4_N1_FIRST_RUN_2026-09-17.md).
- N1한번의가능성확인뿐이며반복/heading잡음/실제fault/Ctrl+C/곡선미검증. M2전체완료아님. commit/push/Notion0.

---
아래는당시상태기록을그대로보존한다.

# 최신 안내 — 팀 공유 milestone / C3 보존 (2026-09-17)

**M2-C3 N0 ±0.5m sensor closed-loop recovery 2/2 PASS 유지. M2 전체 완료 아님.**

- C3 관련9파일 checkpoint `aeed1e0c351b356d04559e85859a25e681fc2c8f` / `M2-C3 validate N0 lateral offset recovery`, 정상FF push 후 local/remote main 일치.
- Windows/WSL326/326 PASS 로그와 시험 당시 코드·테스트 해시 일치를 확인했다. 이번 안내 작업에서 코드/테스트 수정·테스트 재실행·CARLA/WSL 실행·Notion수정0.
- README와 docs/00~06에 팀원용 안내 계층을 추가했다. 기존 상세 기록/FAIL/PASS/원본을 보존하고,새 clone에 로컬 raw 증거가 없다는 한계를 명시한다.
- 현재 요약은 [CURRENT_STATUS](docs/03_CURRENT_STATUS.md),처음 읽기는 [START_HERE](docs/00_START_HERE.md).
- 다음 기술 검증: **N1 synthetic noise 조건에서 정상 offset0 sensor closed-loop 1회**. 아직 NOT_RUN. 현재 N0 고정 진입점의 최소 연결 범위와 중단 조건을 먼저 확인해야 한다. 이번에는 구현·실행하지 않았다.

---
아래는 당시 상태 기록을 그대로 보존한다.

# 최신 상태 — M2-C3 N0 ±0.5m 복구 2/2 PASS (2026-09-17)

**M2-C3 N0 ±0.5m sensor closed-loop recovery 2/2 PASS**

- C2 경량5파일 checkpoint1940813 / normal FF push 완료. C2 checkpoint의 실행코드는77c3523과 동일.
- offset0 고정 진입점을 기존 spawn-offset 기능에 최소 연결한 뒤 관련38/Windows326/WSL326 PASS. Controller/Route/Localization/평가/센서설정 불변. 두 실제run 동일 코드,각1회PASS/exit0,재시도0.
- 실제 GT와 sensor 초기 ±0.5m를 별도 확인. 5초 이내 band 진입/연속1초 이상/완주까지 유지. sensor·GT 독립 정지≥1초,충돌0,저장·cleanup·복원PASS,잔존actor0.
- C3 변경/결과 미commit·미push. 최초FAIL/retry01/C2 원본해시 보존. N1/N2/fault/Ctrl+C/곡선/Notion0. M2 전체완료 아님.
- [상세 비교·수치](docs/M2_C3_N0_OFFSET_VALIDATION_2026-09-17.md). 다음1개: C3 결과를 검토하고 N1 진입 전 위험과 다음 검증 범위를 결정한다.

---
아래는 당시 상태 기록을 그대로 보존한다.

# 최신 상태 — M2-C2 N0 반복 센서 폐루프 3/3 PASS (2026-09-17)

**M2-C2 N0 sensor closed-loop repeated validation 3/3 PASS**

- checkpoint `77c3523a49637405115e2685adc1b1aacfa2e7c0` 코드/조건 유지. 기존 retry02=R1 보존 후 R2/R3를 각각1회 실행하여 둘 다 PASS/exit0. 추가 실행2회,재시도0.
- 각 INITIALIZING1/READY426/invalid0/GTfallback0,progress89.760490m/segment44/427cycle. Sensor·GT 각각1.0000000149011612초 정지.
- 세 run의 순항MAE0.394492799m/s,횡RMSE0.001288763m,종점0.248092725m,최종속도0/충돌0. N0 고정조건 내 핵심 run 간 변동0,현실환경 일반화 금지.
- 각 PNG223/목록일치/200MiB이내/JSON저장/cleanup/복원PASS/잔존actor0. R2→R3 상태비교PASS,새 process·provider·hint·timer,센서ID분리확인.
- 최초FAIL/retry01FAIL/R1PASS 원본 해시 보존. 이번commit/push/Notion0,실행코드변경0. [비교 보고서](docs/M2_C2_N0_REPEATED_VALIDATION_2026-09-17.md).
- 다음1개: N0 3/3 결과를 검토하고 다음 센서 폐루프 검증 범위 하나를 결정한다. ±편차/N1/fault/Ctrl+C 자동진행 없음. M2 전체완료 아님.

---
아래는 당시 상태 기록을 그대로 보존한다.

# 최신 상태 — C1 N0 retry02 elapsed-time 실제 검증 PASS (2026-09-17)

**M2-C1 N0 retry02 PASS with elapsed-time stop validation; repeated validation NOT_RUN**

- checkpoint17파일 `77c3523a49637405115e2685adc1b1aacfa2e7c0`, normal FF push/local remote일치. Windows/WSL322/322재확인. unrelated/과거run증거제외.
- 실제retry02정확히1회/exit0/종합RETRY_PASS. INITIALIZING1/READY426/invalid0/GTfallback0,progress89.760490m,segment44,427cycle종료.
- sensor와독립GT각각21샘플·**1.0000000149011612s**,elapsed기준충족후종료. speedMAE0.394493m/s,lateralRMSE0.001289m,endpoint0.248093m,finalspeed0,collision0.
- PNG223/inventory223/105,231,063bytes,저장/cleanup/복원PASS,잔존actor0,Town02/async/rendered유지. finalizer기존큐drain은유지되며추가bytes0.
- 최초FAIL472개/retry01원본236개보존. 이번결과·보고서는미commit/미push,Notion0,추가주행0. [상세](docs/M2_C1_RETRY02_2026-09-17.md).
- 다음1개: retry02결과를검토하고동일N0반복검증범위를결정한다. M2전체완료가아니다.

---
아래는 당시 상태 기록을 그대로 보존한다.

# 최신 상태 — C1 elapsed-time 정지 기준 통합 (2026-09-17)

**M2-C1 elapsed-time stop criterion integrated and offline validated; actual retry NOT_RUN**

- sensor EgoState timestamp 연속≥1초로 종료, 독립 GT elapsed 평가. 기존 threshold/종점/Controller/Localization/Route/센서 조건 유지.
- 신규12개 포함 정지·semantics32/32, recovery22/22, Windows322/322, WSL collection322/실행322 PASS(exit0).
- retry01 재평가: sensor/GT 모두20샘플·0.9500000141561031초 → 새 stop-duration FAIL. 과거 runtime/assessment 원본 수정0. 최종검사719/720 동일, 기존 서버 감시로그1개에 종료 관측 append(원인 미확정). 최초 FAIL472개/실제 retry 원본 동일.
- 실제 CARLA 접속/재주행0, commit/push/Notion0. [상세 보고](docs/M2_C1_STOP_DURATION_INTEGRATION_2026-09-17.md).
- 다음1개: elapsed-time 통합 결과를 검토한 뒤 동일 N0 조건 실제 C1 retry 1회의 범위를 승인한다.

---
아래는 당시 상태 기록을 그대로 보존한다.

# 최신 상태 — C1 validation semantics 오프라인 보완 (2026-09-17)

**M2-C1 retry physical run preserved; validation semantics corrected offline; repeated validation NOT_RUN**

- 같은 raw에서 합산만 순차 누적으로 바꾸면 Windows 결과도 WSL 저장값과 정확히 일치함을 확인. 지표 재계산은 abs_tol1e-15/rel_tol1e-14, 재계산 진행률만 abs_tol1e-13m. frame/status/failure kind/기록 control 등은 exact 유지.
- elapsed-time 정지 후보 StopDuration 구현·오프라인 검증 완료. 현재 live C1의 20샘플 종료 조건은 아직 변경하지 않음. 후보의 실제 경로 채택/연결은 후속 검토 사항.
- retry01의 sensor/GT 정지20샘플 duration0.950000014s, 뒤따르는 raw 없음. 20샘플 PASS 및 연속1초 미충족을 구분. 과거 runtime FIRST_RUN_PASS/assessment FAIL은 변경하지 않음.
- 신규20/20, Windows310/310, WSL Ubuntu22.04.5/Python3.10.12 310/310 PASS. 양쪽 후처리·legacy replay PASS. 실제 CARLA 접속/재주행0, commit/push/Notion0.
- [상세 보고](docs/M2_C1_VALIDATION_SEMANTICS_2026-09-17.md). 최초472개 및 retry 기록을 합친720파일 보존 대조.
- 다음1개: elapsed-time 후보를 M2-C 센서 종료 및 독립 GT 평가에 연결하는 최소 변경 범위를 검토한다. 실제 재주행은 아직 하지 않는다.

---
아래는 당시 상태 기록을 그대로 보존한다.

# 최신 상태 — C1 N0 retry01 실행 종료 / 사후 검증 미완료 (2026-09-17)

**M2-C1 N0 retry runtime PASS preserved; postrun verification incomplete; repeated sensor closed-loop validation NOT_RUN.**

- 실제 retry1회, 코드/조건 변경0. raw top-level FIRST_RUN_PASS, run COMPLETED, exit0. sensor READY425/426, invalid0, GT fallback0. progress89.760490m/segment44,426cycle에서 sensor termination.
- 20cycle 정지 기준 PASS, 종점0.248093m, 속도0, 충돌0. PNG223/inventory223/105,133,083bytes, 예산·저장·cleanup·독립 복원 검사 PASS. Town02/비동기/렌더링 및 actor잔존0.
- 보조 Windows 사후 재계산의 exact float 비교가 실패(최대차2.78e-16, 판정 항목은 동일). 코드 수정/재실행 없이 1차 진단 후 중지. 정지20cycle의 명목1s와 실제 첫/마지막 관측span0.95s를 구별하며 연속≥1s 실측은 확인하지 못함.
- 종합 retry-assessment는 FAIL/POSTRUN_VERIFICATION_INCOMPLETE. raw 주행 PASS를 덮어쓰거나 Controller 실패로 분류하지 않음. recovery 오프라인 완료와 최초 FAIL472개 해시는 유지.
- 서버1회 시작(PID23632), 추가 주행/재시도0. commit/push/Notion0. [이번 실행 보고](docs/M2_C1_RETRY01_2026-09-17.md).
- 다음1개: 사후 수치 비교 오류와20주기정지/연속1초실측의 판정 차이를 검토한다. 추가 주행·코드 수정은 아직 수행하지 않는다.

---
아래는 당시 상태 기록을 그대로 보존한다.

# 최신 상태 — C1 recovery 오프라인 검증 완료 (2026-09-17 최종 후속)

**M2-C1 first run FAIL preserved; termination/evidence recovery offline validated; retry NOT_RUN**

- 보조 probe만 JSON 직렬화 후 비교로 수정. 순서·길이·값·status·failure kind를 유지하며 production/설정/기존 테스트75파일 해시 불변.
- probe PASS → recovery8/8 PASS → Windows290/290 PASS → WSL Ubuntu22.04.5/Python3.10.12 290/290 PASS, 모두exit0.
- raw replay는426cycle/frame6643에서 sensor progress89.760490m,20cycle 정지 종료. GT evaluator hint399회 변경에도 sensor control trace와 종료 결과 동일. 종료 이후 save_images 호출0.
- 과거 PNG 중 종료 프레임까지223장/105,422,026bytes(200MiB 이내). 새 촬영은 없음. 과거 cleanup 및 before/after 복원 결과를 출처와 함께 저장했고 probe top-level JSON 생성/parse/전체 값 비교 PASS. 실제 카메라 queue drain·물리 종료/복원 재검증은 NOT_RUN.
- 최초 FAIL 보호472파일 해시 모두 일치. 최초450PNG와 예산초과/중단 기록은 그대로. 과거 probe 실패도 보존.
- 자료: results/m2/m2c1-recovery-20260917-03 및 [누적 recovery 보고](docs/M2_C1_RECOVERY_2026-09-17.md).
- 실제 CARLA 실행/접속0, commit/push/Notion0. **다음1개: M2-C1 최초 FAIL의 termination/evidence 복구 결과를 검토한 뒤, 동일 N0 조건의 C1 retry1회를 수행한다. 이번 작업에서는 실행하지 않았다.**

---
아래는 당시 상태 기록을 그대로 보존한다.

# 최신 상태 — C1 recovery 회귀 PASS / 추가 replay 검증 중단 (2026-09-17 후속)

**M2-C1 first run FAIL preserved; Windows/WSL 290/290 PASS; baseline raw replay PASS; supplemental replay probe incomplete; retry NOT_RUN.**

- 이전 실패5개는 recovery 테스트 기대값/JSON 비교만 수정하여5/5 PASS. recovery 신규8/8, Windows Python3.12.14 및 WSL Ubuntu22.04.5/Python3.10.12 각각290/290 PASS, exit0.
- 기존 실행 코드·설정56파일 해시 불변. 원본 보호 manifest472개 해시 모두 일치, 최초 run FAIL 유지.
- 기본 raw replay:426cycle, sensor progress89.760490m, 종점거리0.248093m,20cycle 정지, COMPLETED. 원본 제어명령과 최대차6.35e-13. 실제 재주행 결과가 아님.
- 추가 GT hint 교란 replay도426cycle 종료 및 sensor control trace 동일. 그러나 보조 검증 코드가 메모리 tuple/저장 JSON list를 직접 비교해 실패(exit1). 후속 촬영 호출 중단·top-level 저장 probe assertion은 NOT_RUN. 자동 수정/재실행 없이 중지하므로 recovery 전체 완료로 표시하지 않는다.
- 자료: results/m2/m2c1-recovery-20260917-02. 실제 CARLA 실행/접속0, commit/push/Notion0.
- **다음1개: 추가 replay 보조 검증의 직렬화 비교 오류와 미검증 assertion부터 재개한다. 실제 C1 retry는 아직 수행하지 않는다.**

---
아래는 당시 상태 기록을 그대로 보존한다.

# 최신 상태 — C1 recovery 미완료 / 종료 인계 (2026-09-17)

**최초 C1 FAIL 보존. termination/evidence 수정 저장, Windows285/290 PASS·5 FAIL. WSL/replay NOT_RUN. actual retry NOT_RUN.**

- sensor 종료는 C0 sensor hint, GT평가는 독립 hint를 사용하도록 보완. 예산초과 controlled FAIL 및 사후 중단 top-level JSON 저장 경로 추가.
- 새 테스트의 정확한0 기대1건·JSON tuple/list 비교4건에서 실패해 추가 수정/재시험 없이 중지. 기존282개 PASS. Localization/2D/Controller/Route/Gate 불변.
- 최초 FAIL 원본·보고서 등472개 해시 일치, PNG450/inventory450/JSON parse 확인. 새 자료는 results/m2/m2c1-recovery-20260917-01에 분리.
- CARLA PID26344 정상 종료(exit0), 감시프로세스 종료, WSL은 Stopped. 실제 재주행/추가 API접속0회.
- commit/push/stash/Notion/설치 없음. main/c783acb 기준 유지.
- [Recovery 인계 보고](docs/M2_C1_RECOVERY_2026-09-17.md).
- **다음1개: 현재 recovery 실패/미검증 지점부터 재개한다. 실제 C1 retry는 아직 수행하지 않는다.**

---
아래는 과거 상태 기록이다.

# 최신 상태 — M2-C1 최초 N0 시험 FAIL (2026-09-17)

**M2-C1 first N0 sensor closed-loop attempted once; FAIL; repeated validation NOT_RUN.**

- C0 Windows/WSL268/268 PASS 후 관련16파일 checkpoint c783acb223831e1967a336135d5fae248cbfcb41 및 정상FF push/remote일치. 과거 C0 WSL NOT_RUN은 후속 검증으로 해소됨.
- C1 신규14개 포함 Windows/WSL282/282 PASS 후 실제 N0 센서제어1회. INITIALIZING1/READY880, invalid0, GT fallback 없음. 실제 종점거리.248093m/속도0/충돌0.
- 새 C1 종료·GT로그 투영의 segment hint 누락: progress18m에 고정되어 종료조건 불성립. 촬영 지속→200MiB 예산초과로 run FAIL. 중단 요청 SIGINT는 cleanup 후 PNG검사에 도착해 outer결과저장누락. 이후 코드수정/재주행0.
- cleanup/settings/weather/spectator 및 독립 after비교 PASS. Town02/async/rendered/자기actor잔존0. 원본·450PNG·실패 보존.
- C1 미commit/미push. Controller/Route/M1/C0 provider/readiness/Gate 불변.
- 다음1개: C1 종료·기록 hint 및 사후 결과 저장의 최소 수정안 검토.
- [첫 실행 보고](docs/M2_C1_FIRST_RUN_2026-09-17.md) / [작은 증거](docs/M2_C1_EVIDENCE_2026-09-17.json).

---
아래는 당시 상태 기록으로 보존한다.

# 최신 상태 — M2-C0 Closed-loop Readiness Implementation (2026-09-17)

**M2-C0 closed-loop readiness implemented; actual sensor closed-loop NOT_RUN.**

- M2-B2 관련16파일만 `67cf6a750c32f65d1fb3ac22ce57aed5bdaf9dce` checkpoint 및 정상FFpush 완료. Windows/WSL228/228 재확인 후 기존 unrelated 변경을 제외했다.
- 실제 Localization은 수평2D 차분 속도로 전환. z 위치와 원 timestamp/frame, 초기화·유효성 계약 유지. 과거3D 결과·B2 Gate 수치/파일 불변.
- READY Gate 및 offline control dry-run 구현. INITIALIZING은 출발 금지, 첫 invalid는 같은 cycle에 INVALID→ABORT, 정상센서 복귀 후에도 ABORT 유지. stale EgoState cache/GT fallback/가짜환경관측 없음.
- 기존 M1과 같은 throttle0/brake1/steer0 제동 후보만 생성. 실제 apply_control/CARLA 접속0회. 기존 Controller/Route/M1 runner·adapter/평가·경로·M1 테스트는 수정하지 않았다.
- 신규40개 포함 Windows **268/268 PASS**. WSL은 요약 명칭 수정 전 **267/267 PASS**. 최종268은 자동승인검토 `Selected model is at capacity`로 명령 실행 전 차단되어 **NOT_RUN**, 우회/재시도 없음.
- 최초 조건은 Town02/기존90m/20kmh/빈 도로/GNSS+IMU/동기20Hz/every-frame/N0. N1은 N0 반복 후 별도 승인, N2 제외. 실제 월드·센서 제동·정리 접합은 후속 미검증 항목이다.
- 현재 C0는 미stage/미commit/미push, Notion·설치·CARLA 조작 없음. 다음1개: 변경 없는 현재 코드로 WSL 최종268회귀 확인.
- [구현 보고](docs/M2_C0_READINESS_2026-09-17.md) / [검증 증거](docs/M2_C0_OFFLINE_EVIDENCE_2026-09-17.json).

---
아래는 M2-B2 완료 당시 기록이며 그때의3D/미커밋 상태를 소급 수정하지 않는다.

# 최신 상태 — M2-B2 Robustness Shadow / Gate Freeze (2026-09-17)

**M2-B2 robustness shadow and M2-C entry gate validation 수행 완료. M2-C 진입 제안 CONDITIONAL. 센서 폐루프 및 M2 전체 완료 아님.**

- M2-B 독립14파일 checkpoint `0d1e94dd46f37c893f0eff8c71ab89b5ac12b9ab`, 정상 FF push 및 remote 일치. 당시 Windows/WSL 각각216/216 PASS. unrelated 변경은 제외했다.
- N0 기존 원본 재사용, N1/N2 calibration 정지·주행 각1회, seed1042 holdout N0 +.5m/N1 -.5m/N2 0m 각1회. 새 실제7회(정지2+GT제어5), sensor제어0회. 수집·GT주행·cleanup·복원 모두 성공, collision0, 자기actor 잔존0, Town02 유지.
- 한국시간00:03:02에 Entry/Completion 기준 별도 freeze 후 holdout 평가1회씩. **추천2D 기준 N0/N1 PASS, N2 위치·속도 FAIL**. Holdout speed MAE .019052/.066697/.593770m/s. threshold 재조정·재시험 없음.
- 2D baseline 추천. 현재 provider는3D 그대로이며 2D 선택 구현/회귀와 M2-C READY·invalid·abort 경로가 선행되어야 한다. N2 및 실제 heading noise/현실 GNSS/곡선은 검증범위 밖.
- Windows/WSL 최종 오프라인228/228 PASS, 신규12개 포함. 오류주입10종 상태차단/속도기준 재초기화 PASS. Controller 민감도는 한단계 분석이며 종점 부근 취약 가능성을 남겼다.
- M2-B2 변경은 미stage/미commit/미push, Notion·설치 없음. Controller/Route/기존M1runner·adapter/평가/localization/경로 불변. M0/M1 완료범위와 모든 과거 기록 유지.
- [최종 보고](docs/M2_B2_ROBUSTNESS_2026-09-17.md) / [전 조건 실측 표](docs/M2_B2_MEASUREMENTS_2026-09-17.md) / [고정 기준](config/m2_entry_gates_v1.json).

---
아래는 M2-B 완료 당시 기록이며, 당시 미정/미커밋 상태를 소급 수정하지 않는다.

# 최신 상태 — M2-B 실제 센서 수집·Shadow 검증 완료 (2026-09-16)

**M2-B actual GNSS/IMU capture and shadow validation completed. M2-C sensor closed-loop NOT_RUN; M2 전체 완료 아님.**

- M2-A 전용16파일 commit `9e6b800974f523308204367d9240f43cb545cc35`, 정상 fast-forward push 후 remote main 일치 확인. 기존 일일문서31줄/STATUS 야간2줄/untracked43파일은 제외했다.
- WSL Ubuntu22.04.5/Python3.10.12: M2-A39/전체196 PASS. M2-B 최종 전체 **216/216 PASS**. Windows 전체216 PASS도 확인.
- Town02 정적6위치 교차검증 PASS. 실제 GNSS/IMU 수집: 정지01 누락으로 FAIL 보존 → sensor_tick=0.0 매frame 설정 → 정지02 100쌍 계약PASS → **M1 GT제어 Shadow 정상주행1회 완료**.
- Shadow: GNSS/IMU430쌍, READY429/초기화1, 누락·중복·역순0, 20Hz. 위치RMSE8.382039e-10m, 기존3D speed MAE.018451548m/s, max.507483724m/s. **무잡음·거의 평탄한90m 개발자료이며 현실 측위 성능을 뜻하지 않는다.**
- 기존 GT 주행 PASS: cruise MAE.102470148m/s, 횡RMSE.001073284m, 종점.247238221m, 최종속도0, collision0, 촬영225장. 차량/모든자기센서 cleanup·settings/weather/spectator 복원 PASS, Town02/false/null/rendered/잔존actor없음.
- Sensor EgoState는 평가로그 전용. Controller/Route/Behavior/기존adapter/평가/config/M2-A estimator 불변; runner는 기본M1을 보존한 선택적adapter주입만 추가. M0/M1 과거완료범위 유지.
- Performance Gate와2D/3D선택은 미확정. 센서추가후 실제Ctrl+C·유잡음·다중조건·센서제어는 NOT_RUN. M2-B 변경은 미커밋/미push, 설치·Notion수정 없음.
- 다음1개: **M2-C 성능 Gate·운영조건·별도검증 데이터 계획 결정**. [실제 결과/실패/재현 보고](docs/M2_B_SHADOW_2026-09-16.md).

---
아래는 M2-B 수행 전 기록을 그대로 보존한다.

# 최신 상태 — M2-A 오프라인 기반 구현 (2026-09-16 후속)

체크포인트 전 추가 확인: 기존 WSL Ubuntu22.04.5/Python3.10.12에서도 신규39/39·전체196/196 PASS, exit0. 기본 sandbox E_ACCESSDENIED 후 승인된 권한으로 실행했으며 소스 수정 없음. 아래 WSL NOT_RUN은 최초 구현 당시 기록이다. 실제 센서 검증은 아직 NOT_RUN.

**M2-A sensor contract/offline foundation implemented; actual CARLA sensor validation NOT_RUN.**
- M0/M1 완료 결과 유지. M2 전체 완료·Perception 완료가 아니다.
- M2는 GNSS+IMU 자기 상태/측위 폐루프 범위로 확정. 실제 RGB/LiDAR 환경 인지와 Behavior 연결은 M3.
- 센서 계약·정적 좌표/yaw/장착 변환·차분 속도·sensor EgoState·별도 GT observer 구현. 실제 수집/주행 harness는 아직 없음.
- Windows Python3.12.14 신규 **39/39**, 전체 **196/196 PASS**, exit0. WSL Python3.10 및 실제 CARLA 센서 시험은 NOT_RUN.
- Contract Gate 채택. 성능 수치/노이즈/반복 수는 미정이며 Shadow 분석 후 최종 폐루프 시험 전에 freeze.
- 다음1개: 정적 지도 변환 교차검증과 첫 센서 capture/Shadow 준비 범위 정리. 설치된 Town02와 좌표 프로파일 일치는 아직 미검증.
- Controller/Route/Behavior/기존 adapter·runner/평가/config·기존 tests 불변. commit/push·Notion 수정 없음.

[구현과 시험 기록](docs/M2_A_OFFLINE_2026-09-16.md). 아래는 이번 구현 전의 상태 기록이다.

---


# 최신 상태 — M1 완료 보존 / M2 센서 기반 최소 폐루프 설계 (2026-09-16)

- **실제 검증:** M0 완료. M1은 Town02 약 90m 거의 직선·20km/h·Ground Truth 기반 Route/Controller 폐루프 검증이다. 정상 3/3, 초기 ±0.5m 편차 2/2, 촬영 보완 후 실제 Ctrl+C 1/1 PASS를 유지한다.
- **현재 기준점:** 문서 갱신 시작 시 main HEAD는 `ba576cbe718f010590ea700585cfaf87afd84424`다. 기존 `c9ca5d5` 및 정상 반복 `c237fd0` 이력과 실패 결과를 보존한다.
- **우리 설계 결정:** M2 이후는 Sensor-first. 기본 목표는 센서 기반 인지·판단·제어 → ROS2 → OpenSCENARIO / ScenarioRunner → 평가·재현성 마감이다. Level 3-like는 Stretch Goal, Autoware는 핵심 범위 밖이다.
- **현재 다음 단계:** **M2 센서 기반 최소 폐루프 설계 — 센서 입력 계약 및 최소 검증 기준 확정.**
- **미구현:** 실제 센서 기반 Perception / Localization과 sensor-derived WorldState 경로. 기존 RGB 촬영과 충돌 센서가 이 계층의 구현을 의미하지 않는다.
- **미검증:** 곡선 경로, 실제 신호·전방 차량 대응, ROS2, OpenSCENARIO, ODD/Takeover/Fallback. M1 완료를 전체 자율주행 완료로 표현하지 않는다.
- **후보/미정:** GNSS+IMU·RGB·LiDAR의 선택과 순서, 인지 알고리즘, 반복 횟수, ODD 수치. 반복 10회는 확정 기준이 아니다.

이번 작업은 승인된 로컬 문서 갱신만 수행한다. 코드·설정 변경, CARLA/WSL/테스트 실행, 설치, commit/push, Notion 수정은 하지 않는다. 기존 85/85 등 테스트 수치는 과거 실행 결과이며 이번에 다시 실행한 결과가 아니다.

근거 구분과 상세 계획: [9/16 로드맵](docs/ROADMAP_SENSOR_FIRST_2026-09-16.md), [M2 계약 초안](docs/M2_SENSOR_CONTRACT_PLAN.md). 실제 M1 수치와 소스 버전별 검증 경계는 [M1 최종 보고](docs/M1_FINAL_VALIDATION_2026-09-15.md)를 유지한다.

---

# 2026-09-15 마감 상태와 후속 관측 — 과거 원문 보존

아래는 기존 기록이며 이번 문서 전환으로 삭제하거나 수정하지 않는다. 당시의 다음 단계 표기는 현재 NEXT_ACTIONS의 9/16 항목으로 이어진다.


# 최신 상태 — M1 정의 범위 검증 완료 (2026-09-15)

23:32 야간 읽기 확인(cutoff 2026-09-15T23:32:02+09:00): main/HEAD ba576cbe718f010590ea700585cfaf87afd84424, 시작 시 staged/unstaged0·untracked43·Git lock0. 기존 Notion의 같은 커밋 정상 push 완료 기록을 확인했다(이번 원격 재조회/commit/push 없음). 새 주행 결과는 없지만 로컬 서버 관찰 파일에 PID7764의20:13:17 EXIT_OBSERVED, ExitCode=-1073740791이 추가되어 있었다. 종료 사유·주체는 이 파일만으로 미확정이며 crash/사용자 종료로 단정하지 않는다. 별도 PID23936의 사용자 종료 사실과 구분한다. M1의18:25:34 복원 PASS는 유지하며 현재 서버 생존을 추정하지 않는다. 상세 docs/DAILY_PROGRESS_2026-09-15.md 야간 후속. 이번 자동화는 읽기와 Markdown/Notion 기록만 수행했다.

M1 정의 범위 검증 완료: 정상3/3·초기 ±0.5m 편차2/2·실제 Ctrl+C1/1 PASS. Town02 약90m 거의 직선 경로·20km/h·Ground Truth·capture=true 범위이며 전체 자율주행 프로젝트 완료가 아니다. 곡선·신호·앞차·ROS2·OpenSCENARIO는 미검증이다.

사용자 수동 ctrlc-02의 outer PASS/run INTERRUPTED/interrupt_check PASS/errors[] 확인. 로그141개·정상 PNG80장/목록80개 일치, evidence·cleanup·독립 restoration PASS, 충돌0. 마지막 사후 관측 Town02/false/null/rendered/자기 actor 없음. ctrlc-01의 핵심 중단 PASS·PNG90/목록89 outer FAIL은 보존한다. 실제 중단 시도2회 중 보완 후 필수검증1/1 PASS다.

원본 재계산: ±편차 모두1.750000s 진입, +19.35s/-19.30s 완주까지 유지. 정상/편차5회 기존 평가와 일치. 신규19/전체85개 오프라인 PASS는 직전 작업 기록이며 이번 재실행 없음. 정상·편차는 보완 전 코드, Ctrl+C02는 보완 후 코드 검증이라는 경계를 유지한다. Controller/PID·Route·평가·config 불변. 상세 [최종 보고](docs/M1_FINAL_VALIDATION_2026-09-15.md), [발표 자료](docs/evidence/m1-final-2026-09-15/README.md).

이번 마감은 기존 증거 읽기·CSV/그래프·문서·선별 백업이며 추가 CARLA/WSL 실행·기능 수정 없음. 이전 known-good c9ca5d5와 정상3/3 c237fd0을 보존한다. 아래 기록은 각 시점의 상태다.

# 과거 상태 — Ctrl+C 촬영 일관성·사후 복원 보완 / 오프라인85개 PASS (2026-09-15)

현재 main 기준 c237fd0을 보존하고 승인된 촬영 파일/목록 중단 처리와 evidence 실패 후 restoration 독립 확인만 수정했다. 신규19/19 및 기존66개 포함85/85 PASS(WSL Python3.10.12, exit0). 실제 CARLA 재시험/접속/서버 조작/설치/commit/push 없음. Controller/PID·Route·Behavior·주행 평가·config·합격 수치는 유지했고 runner는 촬영 목록 전달 두 곳만 변경했다. 상세 docs/M1_CTRLC_CAPTURE_FIX_2026-09-15.md.

사용자 수동 manual-20260915-ctrlc-01: INTERRUPTED/핵심중단·제동호출·cleanup PASS, 로그161개/PNG90장/목록89개, 02326678.png 미등록으로 outer FAIL. runner 내부 복원 PASS이나 outer 사후 복원 조회는 evidence 오류 때문에 미실행이었다. 기존 FAIL 결과는 그대로 보존하며 Ctrl+C 전체1/1 PASS로 인정하지 않는다. 새 코드의 실제 검증은 NOT_RUN. 정상3/3 기존 증거와 수동 -0.5m PASS 결과는 보존하며 -0.5m 원본 횡오차 재계산/공식 편차 기록 마감은 이전 보류 항목이다. M1 전체 미완료.

# 과거 상태 — -0.5m 서버 준비 PASS 후 주행 명령 승인 차단 / NOT_RUN (2026-09-15 17:38 KST)

세 번째 사용자 승인 요청에서 기존코드불변 및 현재서버API읽기1회PASS(exit0): Town02/false/null/rendered/차량센서없음. initial JSON저장. 이어진 주행명령은 Selected model is at capacity 자동승인검토오류로실행전거부되어 runner/차량센서생성/주행0,성능미측정. 이전두차단은읽기도0이지만이번읽기조회는실행됐다는차이를보존한다. 추가시도/코드설정변경/commit/push없음. 정상3/3·편차1/2·-0.5m NOT_RUN·Ctrl+C0/1 유지.

# 과거 상태 — -0.5m 준비 명령 자동 승인 검토 차단 / 주행 NOT_RUN (2026-09-15)

후속 재개 승인에서도 동일한 자동 승인 검토 모델 용량 오류가 실행 전에 재발했다. 이번 후속 요청 CARLA접속/주행0이며 추가시도 없이 NOT_RUN 유지. 프로젝트/CARLA/Controller/Route/WSL 실패로 분류하지 않는다. 정상3/3·편차1/2·Ctrl+C0/1 유지.

정상3/3 및+0.5m PASS 소스/설정/테스트 해시 동일 확인. WSL의 CARLA 읽기 명령이 실행 전 자동 승인 검토에서 Selected model is at capacity 오류로 거부됐다. 셸 종료코드나 CARLA/Controller 오류가 아니며 현재서버미조회, CARLA접속/주행0, 새CSV/실측JSON미생성. 재시도/우회/코드설정수정/commit/push없이중지. 상세 docs/M1_OFFSET_MINUS05_PREPARATION_BLOCKED_2026-09-15.md. 정상3/3·편차1/2·실제Ctrl+C0/1 유지.

# 과거 상태 — +0.5m 편차 복구1회 PASS (2026-09-15 17:25 KST)

정상3/3 기준점 c237fd0 코드/설정/합격기준 유지. 기존Town02서버에서 final-20260915-offset-plus05 20km/h/capture=true 실제1회PASS(exit0). 최초샘플+0.500000m, |횡오차|≤0.25m 최초관측1.750000s, 완주21.1s까지19.35s 연속유지. 내부개발기준PASS(수업공식기준아님). MAE0.14514310511102238m/s, 횡RMSE0.12935524464351458m, 종점0.2483868629910594m, 최종속도0/1초정지/충돌0. 226PNG·JSON·로그저장/cleanup/설정날씨시점복원PASS. 종료Town02/false/null/rendered. 전체횡오차CSV와복귀요약저장. 상세 docs/M1_OFFSET_PLUS05_2026-09-15_RESULT.md.

정상3/3, 편차1/2(+0.5m만), 실제Ctrl+C0/1. -0.5m/중단/최종증거마감미완료·곡선미검증. 코드수정/재시도/추가주행/commit/push없음. M1전체완료아님.

# 과거 상태 — N3 정상1회 PASS / 정상 반복3/3 PASS (2026-09-15 16:28 KST)

기존 서버 API 준비 Town02/false/null/rendered/actor부재 PASS 후 설정 덮어쓰기·지도재로드 없이 final-20260915-N3 정상1회PASS(exit0). 20km/h/기존경로/편차0/capture=true, MAE0.15164052227183447m/s, 횡RMSE0.0011465962358197634m, 종점0.24880615989319976m, 최종속도0/1초정지PASS, 충돌0. 226PNG/108069587bytes, 주행일치211장. JSON/로그저장·cleanup·설정/날씨/시점복원PASS. 종료Town02/false/null/rendered/actor부재. N1/N2/N3 코드·config일치 및 기존사전기준3/3 PASS. 상세 docs/M1_N3_2026-09-15_RESULT.md.

기존N2 준비FAIL/설정변화미확정은보존. 코드·파라미터수정/추가시험/서버시작/commit/push 없음. ±0.5m/실제Ctrl+C 미실행, 곡선미검증, M1전체완료아님. N3 이후추가주행없이중지.

# 과거 상태 — 새 서버 N2 재시도 정상1회 PASS (2026-09-15 16:20 KST)

사용자 정정: PID23936의16:06:28 종료는 작업 관리자를 통한 사용자 직접 종료다. crash/원인 미확정 종료로 추적하지 않는다. N1 종료false/null→이전N2 준비true/0.05 변화는 별도 미확정 유지.

production32파일/직접 테스트 N1 해시 유지, 고정 서버1회 시작PID7764. 최초Town10HD_Opt/false/null/rendered 확인 후 기존 Town02 load1회, 준비 후false/null/rendered 확인, 20km/h/편차0/capture=true N2 주행1회PASS(exit0). 실행ID final-20260915-N2-retry1. MAE0.20888095843919868m/s, 횡RMSE0.0011308887633574897m, 종점0.24749022318909206m, 최종속도0,충돌0. 227PNG/108152964bytes, 주행일치212장. 저장/cleanup/설정·날씨·시점복원PASS, 종료Town02/false/null 유지. 추가시도/코드·설정파일 수정/설치/commit/push 없음. 상세 docs/M1_N2_RETRY1_2026-09-15_RESULT.md. 정상2/3PASS, 이전 준비FAIL 보존, N3/편차/중단미실행, M1미완료.

# 과거 상태 — N2 설정 차이 원인 미확정 / 현재 서버 조회 timeout (2026-09-15 16:12 이후)

N1 종료 후 별도 API 관측 false/null과 N2 준비 true/0.05 차이를 확인했다. 현재 진입점의 N1 cleanup 이후에는 true를 적용하는 경로가 없으며 N2는 runner/지도로드0. 변경 주체는 기존 증거로 미확정. 현재 CARLA 프로세스 없음, 기존PID23936 종료관측16:06:28/exit1, 현재 API 읽기1회는 server_version에서30초 timeout/exit1. 현재 settings 미확인. 조건 미충족으로 코드·설정 수정/회귀 시험/N2 재시도/서버 시작·재시작/commit/push 없이 중지. production32파일 N1 해시 동일. 상세 docs/M1_N2_SETTINGS_DIAGNOSIS_2026-09-15.md. 정상1/3 PASS 유지, M1 미완료.

# 과거 상태 — N2 준비 FAIL / 주행 NOT_RUN (2026-09-15 15:27 KST)

N1 당시 production32파일/직접 테스트 해시 유지 후 N2 직접 진입점1회 실행(exit1). API/버전/Town02/actor부재 관측 성공, 기존 validate_snapshot에서 synchronous_mode=true로 차단(ValueError: Session must be asynchronous and rendered). N1 종료 관측은 false/null, N2는 true/0.05였다. 변경 주체/원인 미확정. 주행/차량센서생성0, 지도로드0, 재시도0. 결과 results/m1/final-20260915-N2/recovery-result.json 보존. 코드·설정 변경/테스트/서버 조작/commit/push 없음. 상세 docs/M1_N2_2026-09-15_RESULT.md. 정상1/3 PASS 유지, 이후 시험 중지. M1 전체 완료 아님.

# 과거 상태 — 최종 정상 N1 1회 PASS (2026-09-15 14:48 KST)

오프라인 66/66 PASS 코드 유지 후 final-20260915-N1 정상1회 PASS(exit0), 재시도0. 20km/h/기존 약90m 경로/편차0/capture=true. 초기 Town10HD_Opt에서 Town02 API load1회 후 지도 확정·기준 저장·주행·결과 저장·정리·복원 모두 PASS. MAE 0.10152602990836657m/s, 횡RMSE 0.0010950958758172919m, 종점0.24943991342758715m, 최종속도0, 충돌0. 225장/107181859bytes 저장, 주행과 frame/시각 일치210장. 차량·센서 부재 및 settings/weather/spectator 복원, Town02 유지 확인. 실행 전후 production32파일 및 직접 진입점 테스트 해시 동일. 코드 수정/설치/시스템 설정 변경/commit/push 없음. 상세 docs/M1_N1_2026-09-15_RESULT.md.

M0 완료 유지. M1 최종 정상1/3 PASS이며 N2/N3·편차±0.5m·실제 Ctrl+C는 NOT_RUN. M1 전체 완료 아님. 이번 승인 범위 N1만 수행하고 추가 주행하지 않았다.

# 과거 상태 — 테스트 stat 대역 보완 후 오프라인 66/66 PASS (2026-09-15)

이번 코드 수정은 tests/test_m1_direct_recovery.py의 용량 초과 테스트 대역뿐이다. 실제 stat_result를 바탕으로 대상 PNG의 st_size만201MiB로 바꾸고 디렉터리/다른 파일 stat은 그대로 반환한다. 단독1/1 PASS(0.006s,exit0) 후 기존 WSL 관련66/66 PASS(7.701s,exit0). production(src/config/scripts)는 작업 전후 SHA256 전체 일치. 이전 오류 기록은 보존하며 이번 CARLA/N1/설치/시스템 변경/commit/push 없음. 실제 최종 검증은 여전히 NOT_RUN.

# 과거 상태 — 최종 진입점 보완 후 오프라인 시험 오류로 중지 (2026-09-15)

known-good main c9ca5d5 보존. 직접 진입점/관련 테스트2파일에 촬영·편차·수동 중단 구분과 증거 확인을 보완했다. Controller/Route/runner/평가/경로/합격 수치 불변. WSL 관련66개 시험 중65개 성공/1개 오류(exit1): 용량 초과 테스트의 Path.stat Mock이 st_mode 정수를 제공하지 않아 pathlib.glob에서 TypeError. 전체 회귀 PASS 아님. 실패 후 수정/재시험 없이 중지했으며 N1/N2/N3/편차/Ctrl+C 전부 NOT_RUN, CARLA 조회·시작·접속0. 상세 docs/M1_FINAL_ENTRY_OFFLINE_2026-09-15.md. commit/push/설치/시스템 변경 없음.

# 과거 상태 — 직접 주행 경로 복구 시험 1회 PASS (2026-09-14 22:52 KST)

23:30 기록 후속: 사용자 별도 승인으로 known-good c9ca5d5911b29b2323f18b3c79f614fb42ef0069를 GitHub main에 정상 push한 기록을 확인했다(origin/main reflog 23:23:47 KST, 앞선 원격 재조회 해시 일치). 현재 로컬 HEAD/origin/main도 동일하다. 이번 자동화는 원격 재조회·push·코드 수정·새 테스트·CARLA 실행 없이 문서만 갱신했다. 상세 docs/DAILY_PROGRESS_2026-09-14.md의 후속 절 참조. 최종 M1 검증 상태는 아래와 동일하다.

후속 계획 정리: 정상 최종0/3·편차0/2·실제 수동 중단0/1을 남은 검증으로 유지한다. 복구 PASS를 최종 N1에 합산하지 않는다. 현 복구 진입점의 촬영off/편차0/정상 판정 고정 때문에 최종 검증용 최소 연결 준비가 먼저 필요하다. docs/M1_REMAINING_AFTER_DIRECT_RECOVERY.md에 정리했으며 이번에는 문서만 변경, 코드/테스트/WSL/CARLA/서버 조회·조작/commit/push 없음.

M0/1A/1B/1C 완료 유지. M1 직접 복구 시험 direct-recovery-20260914-01은 PASS이며 최종 N1과 구분한다. 신규 Python 진입점/관련 테스트 2파일 추가, 기존 Controller/Route/runner/평가/합격 기준/서버 시작 스크립트는 변경하지 않았다. WSL Python 관련 오프라인17개 PASS(exit0). 기존 서버/포트 없음 확인 후 고정 시작 스크립트로 서버PID19024 시작1회, Python 복구 실행1회(exit0). Town10HD_Opt → load_world('Town02') 1회 → Town02 확인 → 기준 상태 저장 → 20km/h 동일 경로/capture=false → 현재 runner → 결과/복원 확인 모두 통과했다.

속도 MAE 0.14895135197661208m/s, 종점 거리0.2494585287075275m, 최종속도0, 충돌0,420샘플. 결과 저장/자기 actor 삭제/설정·날씨·시점 복원 PASS. 마지막 관찰 Town02 유지. 재시도0, 최종 N1/설치/시스템 설정 변경/commit/push 없음. 상세 docs/M1_DIRECT_RECOVERY_2026-09-14.md 및 results/m1/direct-recovery-20260914-01/recovery-result.json. 반복 안정성과 최종 M1 완료는 아직 주장하지 않는다.

# 과거 상태 — 준비 명령 변수 충돌로 N1 미실행 (2026-09-14)

현재 구현의 실제 N1 승인 후 코드40파일 비교와 Windows 환경조회 다음, 진단 $mode='NEW'가 dot-source한 시작 스크립트의 Mode ValidateSet(PlanOnly,Start)와 충돌했다(exit1). Codex 진단 명령 구성 오류이며 프로젝트 코드 오류로 확정하지 않는다. 서버 신원검사/WSL/CARLA 연결/지도로드/주행/새서버시작에 도달하지 않았다. 사용자 실패 즉시 중지 조건대로 재시도0, 코드/설정 변경·설치·commit/push 없음. 상세 docs/M1_N1_MODE_PREFLIGHT_BLOCKED_2026-09-14.json. Town02 준비 로직의 실제 검증과 N1은 NOT_RUN 유지.

# 과거 상태 — Town02 API 준비 구현·오프라인 검증 PASS (2026-09-14)

adapter/세션호출/테스트3파일만 변경. 현재 Town02면 로드0, 아니면 load_world('Town02') 최대1회 후 새 지도 확인, 확정 뒤 기준 상태 저장. 실패 시 runner/차량/센서 생성 차단. 종료 관찰은 읽기 전용이며 다른 지도로 복귀하지 않는다. Windows/WSL Python 전체119개 PASS, PowerShell120+23검사 PASS. 나머지 코드37파일 불변. 실제 CARLA/서버조작/N1/설치/설정변경/commit/push 없음. 상세 docs/M1_TOWN02_API_PREP_RESULT.md, 다음 코드 기준 docs/M1_TOWN02_API_PREP_EVIDENCE.json의 new_baseline_sha256. N1 NOT_RUN 유지.

# 과거 상태 — CARLA 연결 성공, 실제 지도 불일치로 N1 주행 전 중지 (2026-09-14)

준비 통과 후 새 서버PID27484를 Town02 인수로1회 시작. Windows 관리 세션1회 실행/종료 코드1. Windows→WSL 및 CARLA API 읽기는 성공했고 양쪽 버전0.9.16, 실제 지도는 Town10HD_Opt였다. Town02 조건 불일치로 before_snapshot 단계 중지: 주행/차량생성/촬영0, N1 NOT_RUN, 세션FAIL. 22:15:47 KST 사후 서버 신원PASS. 서버는 마지막 관찰 지도 Town10HD_Opt로 유지하며 지도전환/재시작/추가시험 없음. 코드40파일 유지, 설정변경/설치/commit/push 없음. 원본 results/m1/n1-fresh-20260914-01/session/worker/session-result.json 및 windows-session-result.json. 시작 인수의 지도 미반영 원인은 미확정이다.

# 과거 상태 — 기존 서버 PID2008 부재로 N1 준비 차단 (2026-09-14)

-S를 제외한 준비 재개 승인 후, 코드40파일/출력 경로 확인 통과. Get-Process -Id 2008에서 프로세스 없음/종료 코드1로 중지했다. WSL 호출0/CARLA 접속0/주행0/N1 NOT_RUN. 서버 부재 시 중지 조건을 적용하여 새 서버 시작·추가 조회·재시도 없음. 서버 소멸 시점/원인 및 다른 서버 존재 여부는 조사하지 않았다. 코드/설정 변경·설치·commit/push 없음. 상세 docs/M1_N1_SERVER_ABSENT_2026-09-14.json.

# 과거 상태 — N1 준비 명령의 -S 옵션으로 차단 (2026-09-14)

사용자 기존 서버 재사용/정상1회 승인 후 준비 확인에서 코드40파일 및 Get-M1ServerEvidence 통과. 이어진 진단 Python 명령에 Codex가 잘못 추가한 -S 옵션 때문에 site 초기화가 생략되어 carla 패키지 메타데이터 조회가 PackageNotFoundError/종료 코드1로 실패했다. 실제 운영 스크립트에는 이 -S 옵션이 없다. 패키지 제거/설치 손상으로 단정하지 않는다. 실패 시 중지 조건에 따라 재시도 없이 종료. Windows 세션 관리 실행0/CARLA 접속0/주행0/N1 NOT_RUN. 서버 시작·종료·재시작·코드/설정 변경·설치·commit/push 없음. 상세 docs/M1_N1_SITE_PREFLIGHT_BLOCKED_2026-09-14.json. 다음에는 실제 운영과 동일한 Python 옵션으로 준비 명령을 구성해야 한다.

# 과거 상태 — 기존 Windows 서버 신원 비교 PASS (2026-09-14)

22:03:40 KST 읽기 조회에서 기존 시작 기록과 현재 PID2008·생성 시각 2026-09-14T12:22:54.1647760Z·실행 경로·포트2000 소유자(PID2008)가 일치했다. 새 PowerShell7의 실제 Get-M1ServerEvidence 종료 코드0. 시작 기록 해시도 조회 전후 유지. 서버 조작·CARLA 접속·WSL 호출·N1·코드/설정 변경·설치·commit/push 없음. 실제 지도/API 응답/주행은 미검증이며 N1 NOT_RUN. 상세 docs/M1_WINDOWS_SERVER_IDENTITY_2026-09-14.json. 이번 PASS는 조회 시점의 서버 신원에 한정한다.

# 과거 상태 — Windows→WSL 호출 사전 점검 PASS (2026-09-14)

Windows 서버 확인 분리 구현 후, 새 PowerShell 7.6.5/RemoteSigned에서 파일 로딩·구문 검사 통과. 기존 Ubuntu 22.04.5/Python 3.10.12의 읽기 진단과 한글·공백·리터럴 인수 전달은 종료 코드 0. 코드 40파일은 직전 구현 및 Windows/WSL 간 해시 일치. 공간 C59.16/D133.01/WSL953.35 GiB로 기준 충족. 첫 진단 문자열 구성 오류(exit1)는 명령만 고쳐 통과. 서버 조회·CARLA import/접속·N1·코드/설정 변경·설치·commit/push 없음. N1 NOT_RUN. 상세 docs/M1_WINDOWS_CALL_PREFLIGHT_2026-09-14.md 및 JSON. 다음 후보는 별도 승인된 기존 서버 신원 읽기 확인이다.

# 과거 상태 — Exec format 직접원인 WSLInterop 부재 확인 (2026-09-14)

읽기진단에서성공환경WSLInterop등록존재/실패환경항목부재확인. 실패환경단순출력·check_server·절대경로모두errno8,binfmt마운트/status는정상. 등록소실의근본원인미확정(systemd-binfmt조건skip만기록). 이전호출방식만의설명정정. 상세 docs/WSL_INTEROP_REGISTRATION_DIAGNOSIS_2026-09-14.md 및JSON. 서버조작/CARLA접속/N1재시도/코드설정설치commitpush없음,38파일불변.

# 최신 상태 — 새서버 실행 중에도 Exec format 차단 (2026-09-14)

사용자 새시작 승인 후PID2008 서버1회시작/포트2000확인. 셸경유 세션1회는powershell.exe Exec format/exit1.21:23:46서버응답확인,따라서CARLA종료만으로오류설명불가. API/주행0,N1 NOT_RUN. 서버유지/38파일불변/추가시도없음. 상세 docs/M1_N1_REOPEN_RESULT_2026-09-14.md.

# 최신 상태 — 기존 서버 재사용 준비 Exec format 오류 (2026-09-14)

기존PID22860/생성시각/경로/포트일치,38파일해시/환경/공간통과. 세션명령1회가 check_server의PowerShell실행에서Errno8 Exec format error/exit1. API접속/runner/주행0,N1 NOT_RUN. 새서버시작/종료/재시작/재시도없음. 이전단순호출성공과이번파일실행실패차이원인미확인. 상세 docs/M1_N1_EXEC_FORMAT_BLOCKED_2026-09-14.md. 코드/설정/설치/commit/push없음.

# 최신 상태 — 기존 서버 재사용 N1 범위 정리 (2026-09-14)

docs/M1_N1_EXISTING_SERVER_RESUME_SCOPE.md 작성. 마지막PID22860의 영수증과 현재소유권이 일치할 때만 재사용 제안. 서버없음/불일치/다른점유는 중지, 새시작/종료/재시작 제외. 새38파일 해시 일치, 실제서버현재조회/CARLA접속/조작/N1재시도 없음. 준비통과시 정상1회/성공후Town02유지 계획이며 아직 실행승인 아님.

# 최신 상태 — 시각 처리2파일 수정·Python3.10 검증 완료 (2026-09-14)

실제7자리 입력 ValueError/exit1 재현 후 UTC초+7자리정수 비교 구현. WSL Python3.10.12 전체105개 OK/12.202초/exit0, Windows105개 OK/2.959초/exit0. 승인2파일만 변경/나머지36파일 불변. 상세 docs/M1_TIMESTAMP_FIX_RESULT.md, 새해시 M1_TIMESTAMP_FIX_EVIDENCE.json. 서버조회/조작/CARLA접속/N1재시도/설치/설정/commit/push없음. 기존서버현재상태 미조회, N1 NOT_RUN.

# 최신 상태 — 서버 시각 최소 수정·회귀 시험안 정리 (2026-09-14)

docs/M1_TIMESTAMP_FIX_PLAN.md 작성. 예정 변경2파일(run_m1_session.py/test_m1_session.py), UTC초+7자리 소수부 정수로 정밀도 보존 비교 제안. PID/경로/포트 검사 유지, 실제Windows7자리 입력과 Python3.10 T01~T12 회귀 및 전체시험 계획. 이번 코드수정/시험/WSL명령/CARLA조작/N1재시도 없음.38파일 불변, 기존 서버 현재상태 미조회.

# 최신 상태 — N1 서버 시작 후 시각 형식 오류로 차단 (2026-09-14)

Town02 인수로 서버1회 시작 PID22860/포트2000 확인. 세션 명령1회 exit1: Python3.10 datetime.fromisoformat이 Windows7자리 소수초 문자열 거부. server_check 단계라 API접속/차량생성/주행0, N1 NOT_RUN.21:03:30 PID Responding=true, 실제 지도 NOT_VERIFIED, 종료/재시작 없음.38파일 불변. 상세 docs/M1_N1_TIMESTAMP_BLOCKED_2026-09-14.md 및 results/m1/n1-20260914-01. 다음은 CARLA 없는 시각처리 수정안 검토.

# 최신 상태 — PowerShell 호출 방식 진단 완료 (2026-09-14)

wsl --exec basename만 exit1 재현. 절대경로/Ubuntu셸/기존가상환경Python subprocess는 고정문자출력 exit0. 앞선 N1 차단은 준비 점검 호출 방식에서 발생, 실제 프로젝트 subprocess 방식은 기본 실행 성공. 이번 문제만으로 코드/설정 변경·설치 불필요 판단. 실제 서버 조회권한/판정/Town02/N1은 미검증. 상세 docs/WSL_POWERSHELL_PATH_DIAGNOSIS_2026-09-14.md 및JSON.38파일 불변, CARLA/N1재시도/설정/설치/commit/push 없음.

# 최신 상태 — N1 재개 준비 중 Windows 명령 경로 차단 (2026-09-14)

허용된 권한으로 Ubuntu 시작/22.04.5/Python3.10.12/carla0.9.16/주소/공간 확인 통과. 기존 서버·포트0,38파일 해시 일치. wsl --exec powershell.exe 직접 실행이 execvpe/No such file or directory(exit1)로 실패하여 추가 시도 없이 중지. CARLA시작0/접속0/주행0/N1 NOT_RUN. 셸 command -v에서는 경로가 발견되어 진입 방식 차이 원인 미확인. 상세 docs/M1_N1_INTEROP_BLOCKED_2026-09-14.md 및JSON. Ubuntu는 시작했지만 종료/재조회하지 않음. 코드/설치/설정/commit/push 없음.

# 최신 상태 — WSL 조회 권한 경계 진단 완료 (2026-09-14)

동일 wsl --list --verbose가 제한환경 exit4294967295/E_ACCESSDENIED, 샌드박스 밖 exit0으로 비교 확인. Ubuntu-22.04 Stopped/WSL2 등록 확인, WslService는 기존 Running. 도구 실행 권한 경계 관련 열거 실패로 좁힘. 정확한 내부 접근 검사/배포판 실행 건강성 미검증. WSL/CARLA 시작·접속/설정변경/설치/N1재시도/코드수정/commit/push 없음. 상세 docs/WSL_ACCESS_DIAGNOSIS_2026-09-14.md 및JSON. N1 NOT_RUN 유지.

# 최신 상태 — N1 준비 차단 (2026-09-14)

PlanOnly에서 기존 CARLA/포트 점유0, C/D 공간 기준 및38파일 해시 통과. WSL 목록 조회 Wsl/EnumerateDistros/Service/E_ACCESSDENIED로 사용자 조건에 따라 추가 시도 없이 중지. CARLA 시작0/접속0/주행0/WSL시작0, N1 NOT_RUN. WSL 권한 오류의 발생 계층 미확인. 상세 docs/M1_N1_PREPARATION_BLOCKED_2026-09-14.md 및JSON. 코드/설정/설치/commit/push 없음. M1 최종 미완료.

# 최신 상태 — N1 실제 실행 승인 범위 정리 (2026-09-14)

docs/M1_N1_APPROVAL_SCOPE.md 작성. 기존 WSL 시작+새 Town02 서버 최대1회+준비 통과 시20km/h 최종 정상 첫1회만 제안. 기존 서버/포트 점유 시 무조작 차단, 성공 후 Town02 열람 유지, 실패 시 추가 시도/재시작 없음. 현재 실행 승인 아님. 기존33파일 및 준비5파일 해시 일치, 이번 문서만 변경. CARLA 실행/접속·WSL기동·테스트·코드수정·설치·commit/push 없음.

# 최신 상태 — Town02 준비 구현·오프라인 검증 완료 (2026-09-14)

승인 신규5파일 구현, Python92개(기존63+신규29) OK/2.177초, PowerShell23검사 PASS. 기존33파일 C해시 동일, Controller/경로/평가/기존 runner 유지. 상세 docs/M1_TOWN02_PREFLIGHT_RESULT.md 및 TEST_EVIDENCE.json. 실제 CARLA/WSL기동/접속/설치/commit/push 없음. Town02 직접 시작/실제 Ctrl+C/최종6회 미검증, M1 최종 미완료. 다음 실제 실행 범위 별도 확인.

# 최신 상태 — Town02 실행 전 준비안 구체화 (2026-09-14)

docs/M1_TOWN02_PREFLIGHT_PLAN.md 작성. 신규5파일(Windows 시작/세션 실행/읽기 adapter/시험2개)과 P01~P12를 제안했으며 미구현. 기존 본체 유지, Town02 직접 시작/실제 Ctrl+C 전달은 미검증. 실제 수동 중단 상태 INTERRUPTED와 자동주입 EXPECTED_INTERRUPT를 구분하도록 문서 정정. 문서만 갱신, 코드/설정/테스트 실행/CARLA 접속/설치/commit/push 없음. M1 최종 미완료.

# 최신 상태 — 2026-09-14 D0 반영·Town02 전용 운영 계획

D0에서 C 서버 PID33056의18:52:06 crash(EXCEPTION_ACCESS_VIOLATION, 주소0) 확인. 정확한 실패 API/근본 원인은 미확인. docs/M1_TOWN02_OPERATION_PLAN.md에 전용 Town02 시작·주행별 정리/설정/날씨/시점 복원·종료 지도 재로드 생략 계획을 정리했다. 아직 운영 적용/실행 승인 아님. C 주행 PASS/세션 FAIL/RECOVERED 보존. 남은 최종 정상3회·편차2회·수동 중단1회 및 증거 마감, 곡선 미검증. 지도 왕복 진단은 필수 선행에서 제외하고 필요 시 별도 검토. 이번 문서만 갱신, 코드/설정/테스트 실행/CARLA/설치/commit/push 없음. main HEAD fa7a84e 유지, 기존 미커밋 보존.

# 최신 상태 — 2026-09-14 C 복원 실패 기존 증거 분석·종료 방침 제안

docs/M1_MAP_RESTORE_ANALYSIS.md 작성. 객체 정리 후 복원 구간의 timeout/서버exit3은 확인되지만 호출별 기록이 없어 정확한 실패 API·근본 원인은 미확인이다. 기존 문서의 'load 단계' 표현을 이 한계로 보완. Town02 전용 세션에서 주행별 정리/시점 복원 후 불필요한 종료 지도 재로드를 생략하는 방침을 제안(미적용). 다음은 D0 기존 로그 보강, 필요 시 별도 승인된 빈 월드 왕복1회 D1. 이번에는 기존 파일 읽기·문서 작성만 했고 CARLA 접속/시험·코드 수정·설치·commit/push 없음. C PASS/세션 FAIL/RECOVERED 기록 보존.

# 과거 상태 — 2026-09-14 C 주행 PASS·세션 복원 FAIL·재시작 복구 완료

승인된10km/h 촬영 주행1회 PASS(exit0):724표본, 속도MAE0.043415m/s, 종점0.249504m, 충돌0, 객체 정리/주행 설정·시점 복원 PASS. PNG377장171.43MiB 확보·362장 주행 frame/시각 일치. 이후 Town10HD_Opt 지도 복원에서30초 timeout 및 서버exit3으로 최초 세션 FAIL. 서버1회 재시작 후 추가 주행 없이 저장된 시작 지도·설정·날씨·시점 복구 RECOVERED(exit0). 최초 실패를 덮어쓰지 않음. 상세 docs/M1_C_2026-09-14_RESULT.md 및 SUMMARY.json. 마지막 확인 서버PID2408, 원인 미확인. 최종 반복/설치/commit/push 없음, 본체 코드 불변. 다음은 지도 전환 실패와 세션 종료 방침 검토이며 M1 최종 완료 아님.

# 과거 상태 — 2026-09-14 M1 C 전 보강·회귀 시험 완료

승인 범위 소스3개(runner/Adapter close/CLI) 보강·신규 시험2파일 추가. 수정 전47개 중 실패5/오류2를 대역으로 재현, 수정 후 최종63개 PASS/0.775초/exit0. 지연 충돌·정리/저장 실패를 최종 FAIL에 반영하고 진단/입력 검사 및 중단 구분 검증. Controller/경로/평가 수치/기존 테스트/과거 결과 보존. 실제 CARLA/WSL 실행·설치·commit/push 없음. 상세 docs/M1_PRE_C_FIX_RESULT.md 및 시험 증거 JSON. 다음은 B 읽기 준비 확인 범위 검토, C 실측 미실행·M1 최종 미완료.

# 과거 상태 — 2026-09-14 M1 C 전 보강안 구체화

docs/M1_PRE_C_FIX_PLAN.md에 지연 충돌 최종 판정·진단 유효성 조건·정리/저장 실패 처리·CLI 입력/종료 코드와 회귀 시험 R01~R14를 제안했다. 예정 소스3개/신규 테스트2개, Controller/경로/평가 기준 보존. 이번에는 문서만 작성했고 코드/테스트 실행/CARLA/설치/commit/push 없음. 기존34개 PASS는 A 당시 결과. 다음은 이 계획의 구현 범위 확인이며 B/C는 아직 보류한다.

# 과거 상태 — 2026-09-14 M1 재개 A 확인 완료

기존 Windows 번들 Python으로 scripts/run_tests.py 실행:34개 PASS,0.233초,exit0. 코드/설정/기존 테스트 수정·CARLA 실행·설치·commit/push 없음. runner/CLI 직접 시험 공백, finally에서 새 충돌 수신 시 PASS 유지 가능 경로, 진단 증거 기록과 판정 조건의 차이, 정리/결과 저장 예외 및 실제 인자 기록 보완 항목을 정적 검토로 확인했다. 실제 장애 재현은 하지 않았다. 상세 docs/M1_RESUME_A_RESULT.md. A 조사 완료지만 B/C로 자동 진행하지 않으며, 최소 수정/회귀 시험안 구체화를 다음으로 권장한다. M1 최종 미완료 유지.

# 과거 상태 — 2026-09-14 M1 재개 범위 정리

사용자가 복원 이력을 확인했다. docs/M1_RESUME_SCOPE.md에 CARLA 없는 준비 검증 → 실행 조건 고정 →10km/h 개발 확인 →20km/h 정상3회 →편차2회 →중단1회 →증거 마감 순서를 제안했다. 다음은 A(기존 단위 시험·미검증 변경 검토)부터 권장하며 아직 실행하지 않았다. 거의 직선 범위와 곡선 미검증, 수동 중단과 예외 주입, 지도 복원 범위를 구분했다. 코드/설정/테스트/CARLA/commit/push 없이 문서만 정리. M1 최종 미완료 상태 유지.

# 과거 상태 — 2026-09-14 M1 개발 이력 복원·개발 일시 중단

M0 완료 / 1A PASS / 1B PASS / 1C PASS 유지. **M1 최소 본체 구현·개발 시험 진행, 최종 M1 완료 아님.** 현재 코드·Git diff·원본 결과·이전 도구 기록을 대조했다. 10km/h는 주행 로그723개가 있으나 결과 JSON 저장 실패; 20km/h 첫 개발 시험은 순항 MAE0.501891m/s와 시점 복원 FAIL, 수정 후 개발1회는 MAE0.147175m/s·종점0.249642m·정리 PASS. 별도 의도적 접촉 센서 진단 PASS는 정상 주행 성공으로 합산하지 않는다.

최종 정상3회/편차±0.5m/중단 시험/성공 실행의 저장 렌더링 증거는 미완료. 현재 runner는 마지막 주행의 해시와 다르고, 이후 스크립트·테스트 보강도 있어 현재 코드 전체 검증 완료로 보고하지 않는다. 당시31개/32개 unittest PASS는 이전 도구 출력으로 확인, 현재34개 시험의 실행 기록은 없다. 원래 지도 최종 복원과 초기 서버 종료 원인 미확인. 상세 [M1 개발 이력 복원](docs/M1_DEVELOPMENT_RECONSTRUCTION_2026-09-14.md), [사후 증거 목록](docs/M1_HISTORY_EVIDENCE_2026-09-14.json).

이번 작업은 읽기 감사·문서 정리만 수행. 소스/설정/시험 원본 수정, unittest 재실행, 추가 CARLA 시험, 설치/시스템 변경, commit/push 없음. HEAD fa7a84e 유지, M1 변경은 로컬 미커밋. 현재는 사용자 이력 검토가 우선이며 자동으로 개발을 재개하지 않는다. 아래 미착수 표기는 해당 시점의 과거 상태다.

# 과거 상태 — 2026-09-13 M1 최소 범위·합격 기준 v1 작성

docs/M1_MINIMUM_PLAN.md에 실제 고정 경로 추종·종점 정지·원본 로그·렌더링 증거 범위와 제안 합격 기준을 구체화했다. 경로80~120m/순항20km/h, 횡오차RMSE≤0.5m·최대≤1m, 순항속도MAE≤0.5m/s, 종점1m/속도0.2m/s 이하1초 유지, 정상3회+편차2회+중단1회 제안. 수치는 시험 전 목표이며 미달성/NOT_RUN. 실제 경로 좌표는 미확인. M0/1A/1B/1C 완료, M1 구현·실행 미착수 유지. 이번 문서만 수정, 기존 렌더링 서버 조작·설치·코드·테스트·push 없음.

# 과거 상태 — 2026-09-13 렌더링 창 열람

사용자 요청으로 기존 CARLA0.9.16을 보이는1280×720/Low 창으로 실행(PID10672). API exit0: Town10HD_Opt, frame640, no_rendering_mode=False. 실제 창 캡처에서 도시 렌더링 확인. 사용자가 볼 수 있도록 서버를 실행 상태로 남겼다. 새 차량 제어/M1 실행은 하지 않았으며 설치·시스템 설정 변경 없음. 다음 시험 전 기존 서버 확인 후 중복 실행하지 않는다. 빨간 항목은 정확한 문구가 특정되지 않아 개별 판정 보류; 최근 CRLF 경고와 과거 해소된 실패를 구분해 설명. 이번 기록 로컬, push 없음.

# 과거 상태 — 2026-09-13 작업 환경 정정·M1 계획 재개

사용자 전달: 월요일~수요일에도 원격제어로 데스크톱 사용 가능. 이전 사용 불가 전제를 정정하며 문제 해결 항목에는 기록하지 않는다. 원격제어 자체의 성능/연결을 이번에 시험한 것은 아니다. M0/1A/1B/1C 완료, M1 직접 경로 추종 미착수 유지. 다음은 기존 Windows CARLA+WSL Python에서 M1 최소 구현 범위·검증 기준 구체화. 이번에는 계획 재확인과 문서 정정만 수행, 코드/설치/CARLA 실행/commit/push 없음.

# 과거 상태 — 2026-09-13 노트북 인계 게시 완료

사용자가 승인한16개 파일만 ca5518f 커밋으로 생성하고 origin/main push exit0. 사전 원격 main은 f1c04a3으로 로컬과 일치했다. 앞선 HTTPS helper 오류는 허용된 실행 환경에서 조회하여 해소했으며 설치/설정 변경 없음. M0 완료 / 1A PASS / 1B PASS / 1C PASS / M1 직접 경로 추종 미착수 유지.9/16까지 노트북 작업 예정. 다음은 노트북에서 최신 main과 필수 문서를 확인하고 실제 Python으로 작은 테스트부터 검증하는 일이다. 전체 프레임/PNG·CARLA/WSL은 Git 제외·데스크톱 로컬 보존. 이 완료 기록도 승인된 파일 안에서 후속 커밋으로 게시한다.

# 과거 상태 — 2026-09-13 노트북 인계 준비·커밋/push 확인 대기

**M0 완료 / 1A PASS / 1B PASS / 1C PASS / M1 직접 경로 추종 미착수.** 사용자는9/16까지 데스크톱을 사용할 수 없어 노트북에서 이어가기로 결정했다. 현재는 Git 인계 정리만 승인, 새 M1 기능/설치 없음. README의 오래된1C 미실행 표기를 수정했다. 전체1C 프레임 JSON과 results 원본은 로컬 보존·Git 제외, 작은 D1_1C_SUMMARY.json으로 결과/설정/원본 해시를 인계한다. 상세 docs/GIT_HANDOFF_REVIEW.md. stage/commit/push 미실행, 사용자 검토 대기. 원격 조회 exit128(HTTPS helper 부재), 현재 원격 HEAD 미확인.

# 과거 상태 — 2026-09-13 Notion 정리·장비 이동 결정 대기

Notion 과목 아래 진행 총정리05/장비 이동 판단06 작성 및 재조회, 허브와 과거02~04 후속 링크 갱신. 상세 docs/HANDOFF_2026-09-13.md. M0/1A/1B/1C 완료 유지, M1 미착수. 다음 작업 중심(데스크톱 실제 M1 vs 노트북 문서/Python) 사용자 선택 대기. 1C/발표 방침은 아직 미커밋, results 원본22개 약2.32MiB는 별도 인계 대상. 오늘 원격 Git 조회는 HTTPS helper 부재로 실패하여 최신 원격 상태 미확인. 새 개발/시뮬레이션/설치/설정 변경/commit/push 없음.

# 과거 상태 — 2026-09-12 1C 최소 연결 시험 PASS

사용자 승인으로 WSL Python carla0.9.16 설치 및 Windows↔WSL 실제 제어·카메라 시험 완료. 300tick×3회, 의도적50tick 중단 정리, 서버 재시작 후300tick PASS. 초기 설정 문자열 비교 FAIL1회는 보존하고 실제 설정 속성 비교로 수정·재검증했다. 기존 단위 테스트25개 PASS. RGB 이미지16장/프레임 로그 확보, GUI 영상은 미확보. 서버 종료, 방화벽/시스템 설정 변경 없음. D1 우선 유지·최종 확정 보류, M1/ROS2/SR 미실행. 상세 docs/D1_1C_RESULT.md 및 D1_1C_EVIDENCE.json. 이번 변경은 로컬이며 commit/push 없음. 아래는 과거 기록이다.

# 과거 상태 — 2026-09-12 발표용 시각자료 기록 방침 반영

사용자 제안에 따라 docs/PRESENTATION_EVIDENCE_PLAN.md에 우선순위·M0~M5 확보 시점·렌더링 촬영·영상/로그 연결·실패/결측 보존·설계/구현/검증 구분을 기록했다. 기존 AGENTS/PROJECT/ARCHITECTURE/TEST_PLAN에 연결. 현재1C는 논의·실행 보류, M0/1A/1B 완료 유지. 이번은 문서 변경이며 도식/영상/GUI/그래프 제작·CARLA 실행·설치·설정 변경 없음. 현재 발표용 주행 영상 확보 증거 없음. 이번 변경은 로컬이며 commit/push하지 않았다.

# 최신 상태 — 2026-09-12 GitHub 첫 코드 업로드 완료

비공개 저장소 https://github.com/thk0631/Programming-Project 에 코드·설정·진행 기록·실제 검증 증거54개 파일을 업로드했다. 사용자가 만든 초기 커밋2768862를 보존하고 첫 코드 커밋7ee5301을 추가, git push exit0. origin/main 추적 설정 완료. 작성자는 기존 원격 커밋의 thk0631 및 GitHub noreply 이메일을 확인해 이 저장소에만 설정했다. 전역 작성자 변경 없음. 업로드 전25개 테스트 PASS, 설치 파일·수업 원본 제외 확인. 현재 M0/1A/1B 완료·1C 미실행은 유지. 자동/지속 업로드는 설정하지 않았으며 후속 작업의 로컬 변경은 별도 커밋과 push가 필요하다.

# 과거 기록 — 2026-09-12 GitHub 첫 업로드 준비

사용자가 비공개 저장소 생성 및 현재 프로젝트 첫 커밋 업로드를 승인했다. 요청 이름 Programming Project는 GitHub 저장소명 Programming-Project로 정규화할 계획. 계정 로그인 대기이며 저장소 생성·커밋·push는 아직 하지 않았다. 로컬 작성자 정보와 remote 없음. 업로드 전 단위 테스트25개 PASS(0.219초), 토큰/개인 키 대표 패턴 검사 발견 없음(완전한 비밀 정보 부재 보증은 아님). README에 1A/1B 결과를 반영하고 MSI/WSL/VHD 제외 규칙 보강. GitHub 로그인 후 계정·저장소 중복 여부를 확인해 이어간다. 지속 자동 업로드는 설정하지 않았다.

# 최신 상태 — 2026-09-11 1B 완료

재부팅 후 Ubuntu22.04.5 x86_64를 D:\WSL\Ubuntu-22.04에 WSL2로 설치(exit0). WSL2.7.13/VMP활성, D:4GiB스왑 실제 활성, 기본 일반 사용자 taeho(UID1000) 및 로컬 비밀번호 설정 상태P 확인. 비밀번호 수집 없음. /home/taeho/.venvs/carla-project의 Python3.10.12/pip22.0.2/pip check PASS, 사용자 소유권 확인. 마감 C:63.739/D:133.419GiB. 1B 완료,1C 미승인·미실행. ROS2/SR/방화벽 변경 없음. D1 최종 확정 보류. 상세 docs/D1_1B_RESULT.md. 아래는 과거 기록이다.

# 최신 상태 — 2026-09-11 1B 재부팅 대기

1B 승인에 따라 WSL2.7.13 설치 exit0, VirtualMachinePlatform 활성화 exit3010(재부팅 필요). D: 스왑4GB 설정 저장, 실제 적용은 WSL 실행 후 검증 예정. Ubuntu22.04.5 이미지는 D: 다운로드·공식 SHA256 검증 완료, 배포판 설치는 아직 미실행. 사용자 직접 재부팅 후 기존 승인 범위로 계속한다. 1B 전체 완료 아님. 마감 C:64.258/D:135.184 GiB. 상세 docs/D1_1B_RESULT.md 및 D1_1B_WINDOWS_RESULT.json. 1C/ROS2/SR/방화벽 변경 없음, D1 최종 확정 보류.

# 최신 상태 — 2026-09-11 11:12 공간 기준 통과

C:65.337/D:135.763 GiB 재측정. 1B 예산 차감 후59.337/95.763 GiB로 잔여 기준 모두 통과. 공간 부족 보류 사유 해소, 1B 설치 승인은 대기. 사용자 공간 확보 알림을 설치 승인으로 해석하지 않음. 상세 docs/D1_1B_PREAPPROVAL.md 후속 기록 참조. 설치/시스템 변경 없음.

# 최신 상태 — 2026-09-11 1B 승인 전 재점검

[1B 변경 항목과 공간 예산](docs/D1_1B_PREAPPROVAL.md) 작성. C:21.790/D:135.763 GiB 실측. 추가 예산 C:6/D:40 GiB 적용 시 C:15.790으로 기존20 GiB 잔여 기준 미달 → 설치 보류. C: 최소26 GiB 필요(현재 약4.210 GiB 부족). WSL 기능 비활성, 배포판 위치/.wslconfig 없음. 1B는 환경 설치, 연결 시험은1C로 구분. 설치/설정 변경 없음, D1 최종 확정 보류.
# 최신 기록 — 2026-09-11 Notion 상세 문서화 완료

기존 Notion 「내 대시보드 / 대학생활 / 수강과목 / 프로그래밍프로젝트」 아래 상세 문서 4개(목표·설계, 호환성·실측·공간 예산, 개발 연대기·1A 실패/최종 결과, 다음 단계·D2 전환·GitHub 기록 운영)를 작성했다. 과목 페이지의 진행 현황·다음 할 일·개발 로그도 갱신하고 2026-09-07 기록과 과목 속성은 보존했다.

[Notion 진행 기록](https://app.notion.com/p/3ce5985bbc7d81969642dac929cfc928)

실행 근거는 2026-09-10 기록이며 이번에 하드웨어를 재측정하거나 CARLA를 재실행한 것은 아니다. 1A PASS와 두 차례 삭제 판정 FAIL, 미실행 WSL/ROS2/SR를 구분했다. D1은 우선 선호이며 최종 확정 아님. 1B 설치·재부팅·시스템 변경은 미승인 상태를 유지한다. GitHub 생성/commit/push 없음.

# 최신 상태 — 2026-09-10 23:04 D1 1A 완료

사용자 승인한1A만 수행:공식 CARLA0.9.16 ZIP 다운로드/해제, D:격리 Python3.12.14+carla0.9.16, Windows 내부 실제 연결·차량 가속/정지·정리·설정 복원 PASS. docs/D1_1A_RESULT.md 및 JSON 증거 참조. ZIP7.276GiB, 해제18.066GiB, 마감 C:27.23/D:136.00GiB 여유. 시험 서버 종료.
초기2회 삭제 판정 FAIL 보존. snapshot/차량목록과 get_actor 조회 차이를 실측해 판정 수정 후 최종exit0. 실제 Town02에서140개 연속frame, 이동0.501m, 최종0m/s. 이는 사전 정의 제어명령 연결 진단이며 M1 직접 경로추종 완료 아님. M0 단위테스트25개PASS/exit0. WSL/ROS2/SR 및1B/1C NOT_RUN, 미승인. D1최종 확정 아님. 아래 과거 NOT_RUN 표기는 이1A 실측 결과와 구분.

# 최신 상태 — 2026-09-10 D1 1차 설치 전 점검

D1 우선 후보 유지, 최종 확정/설치 승인 없음. docs/D1_PREFLIGHT_CHECKLIST.md와 D1_PREFLIGHT_METADATA.json에 설치 목록·공식 크기·변경 범위·미확정 항목 기록. 재조회 C:27.28 GiB/D:161.45 GiB, VirtualMachinePlatform/WSL 선택 기능 비활성, 기본 포트 대기0. WSL MSI/Ubuntu/양쪽 client 포함 확인 다운로드7.889 GiB(추가 apt/OS 전송 별도). D:1차90 GiB/C:6 GiB 예산 제안 및 D:스왑4GB 제안; 실제 설치 크기 상한 보장 아님.
CARLA ZIP Range 조회가200으로 반환되어 헤더에서 중단(exit1). 해제 크기는 승인 후 ZIP 목록으로 확인할 미확정 항목. 설치/설정 변경/프로젝트 복제 없음. 코드와 테스트 변경 없음, CARLA/ROS2/SR/단위테스트 NOT_RUN. 다음 행동은 체크리스트 검토 후 1A 착수 승인 여부 결정. 아래 과거 계획의 여유 수치/다음 행동은 이 항목으로 갱신.

# 최신 상태 — 2026-09-10 D1 우선 검증 계획

M0 완료 유지, M1 실제 실행 미착수. 같은 대화에서 집 데스크톱 사양과 디스크/드라이버/WSL 미설치를 실측 확인했다. C:28.37 GiB, D:166.27 GiB 여유는 그 시점 값이다. 사용자는 D1을 우선 선호하되 최종 확정하지 않고 중대한 Windows↔WSL CARLA 문제 확인 시 D2 전환 검토를 요청했다.
설치 위치·최소 연결/제어/반복 검증·D2 전환 조건을 docs/D1_VALIDATION_PLAN.md에 기록. 설치/설정 변경 승인 없음. 이번 변경은 문서만이며 단위 테스트/CARLA/ROS2/SR는 NOT_RUN. 다음은 1차 설치 범위와 실제 용량을 확인하는 승인 전 체크리스트 작성.
아래는 보존한 과거 기록이며 '장비 실측/선호 대기'는 이 최신 항목으로 갱신한다.

# 현재 상태

계획 갱신 2026-09-10T18:18:13.423939+09:00: M0 완료 유지, M1 호환 후보 조사 완료, 실행 장비/조합 선정 대기. A 방향과 조교 답변을 문서에 반영했다. 기존 단위 테스트 증거를 보존하고 실제 주행·ROS2·OpenSCENARIO는 NOT_RUN이다.

마지막 코드 검증: 2026-09-06 23:57:53~23:57:56 +09:00. 문서 포함 마감 검사: 2026-09-07 00:00:26 +09:00.

후속 확인: 2026-09-07. 학생 제공 PowerShell 화면에서 `Ran 25 tests in 0.382s`, `OK`와 프롬프트 복귀를 확인. 화면에 종료 코드와 실행 시각은 표시되지 않아 별도로 추정하지 않았다. M1 준비 사항 정리 완료, 실제 구현/설치는 미착수.

**M0 완료: 로컬 파일 생성, 환경 점검, 순수 Python 테스트 PASS. M1~M5 미착수.**

## 완료

- 연결된 빈 로컬 Codex 폴더를 루트로 사용. 기존 프로젝트/저장소/미커밋 변경은 시작 시 없었음. 타 작업자 파일/lock 흔적은 확인 범위 내 없었음. 동시 실행 작업 전체를 조사한 것은 아님.
- 요청 문서·코드·JSON·scripts·tests·results 구조 생성. 기존 코드 삭제나 덮어쓰기 없음.
- 자기 상태/관측/경로/목표/명령 자료형, 제약을 결합하는 작은 behavior 함수, 수치 지표, 설정 검증, adapter 명시적 미구현 처리.
- 수업 PDF31쪽 텍스트 및 관련 페이지 시각 확인. PPTX 원본은 발견 못함. 필수 도구와 예제, 일정 눈금과 발표 설명을 구분해 기록.
- Windows/CPU/RAM/GPU/디스크 조회. 일반 PATH와 Codex 번들 Python/Git를 구분. 설치 조합은 미선정.
- 로컬 Git main 초기화. 커밋 없음, 신규 파일은 untracked(아직 이력에 넣지 않은 파일). remote 없음. 작성자/전역 설정/push 없음.
- .gitignore의 원본 수업자료·비밀 파일·대용량 결과/실행 파일 제외 확인.

## 검증 증거

실행기 Python3.12.14: `C:\Users\thk06\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`

| 실행 | 결과 |
|---|---|
| -X utf8 -S scripts/run_tests.py | PASS: 25 tests, failures0/errors0/skipped0, exit0 |
| 같은 테스트 실행기를 프로젝트 밖에서 절대 경로로 호출 | PASS: 25 tests, 0.559 s, exit0 |
| -X utf8 scripts/doctor.py | PASS: root_read_write=true, exit0; CARLA 적합 판정은 아님 |
| -X utf8 scripts/check_config.py --draft | PASS: 초안 구조 유효, exit0 |
| -X utf8 scripts/check_config.py | EXPECTED_BLOCK: 미설정 지도/경로/spawn/검증 표시 및 신호/앞 차량 설정, exit2 |
| Git status/check-ignore/remote | PASS: main/no commits, 무시 규칙 적용, 원격 없음 |
| 실제 CARLA/ROS2/OpenSCENARIO 통합 | NOT_RUN |
| 학생 본인 PowerShell 재실행 (2026-09-07 이미지 확인) | PASS: 25 tests, 0.382 s, OK; 종료 코드 미표시 |

정확한 명령·작업 경로·출력·종료 코드·검증한 코드/설정 SHA256는 `docs/m0_verification.txt`에 저장했다. `docs/m0_environment.json`은 그 시점 환경 스냅샷이며 이후 문서 추가분은 당시 Git 목록에 없을 수 있다. 현재 코드 식별은 커밋 대신 이 해시 목록을 사용한다.

## 미완료/제약

CARLA 서버 설치 위치/실행 적합성, 검증 지도/경로/좌표, controller/Safety Guard 실행부, logger/evaluator, ROS2, OpenSCENARIO 실제 실행 전부 미완료. results에는 README만 있고 실제/가짜 주행 결과가 없다.
GPU 명칭8GB와 CIM 메모리 약2GiB 불일치, 초기/후속 디스크 여유 변화 원인은 미확정. 일반 PATH의 Python/Git 부재는 번들로 M0를 진행했으므로 M0 차단이 아니다. 큰 설치/시스템 변경을 하지 않았다.

## 요구사항 확인 상태

사용자 전달 조교 답변 수신 및 직접 구현 목표 확인 완료. 기본 추진 방향 A: CARLA + Python 직접 구현 + ROS2 + OpenSCENARIO. 목표와 스택 방향을 선택한 것이며 호환 버전·OS·설치 방식이나 실제 통합 성공을 확정한 것은 아니다.
초기 Ground Truth 판단·제어 검증은 긍정 답변, Humble은 권장이다. CARLA 서버/클라이언트/Python 조합, ROS2 연결 방식, ScenarioRunner/OpenSCENARIO 지원 조합, OS/설치 방식, 실행 장비, 최종 센서 인식 및 Ground Truth 사용 범위, 실제 제출 날짜·평가 세부 사항·AI 사용/공개 규정은 미정이다. 수치 합격 기준도 미정이다. 이전 학교 문의 전송과 학생 테스트 재실행은 완료된 과제다. 설치 없는 A 호환 후보 조사는 완료했다. 다음은 실행 장비 정보를 확보한 뒤 조합/OS를 선정하는 일이다.

## 2026-09-07T00:32:15.711296+09:00 후속 마감 검사

코드/설정18개 해시 일치, 변경 문서5개 재읽기 통과. Git main/no commits, remote/lock 없음. 문서만 변경하여 이번 세션 unittest 재실행은 NOT_RUN. 학생 이미지 PASS는 위에 별도 기록.

## 2026-09-08T09:21:06.413366+09:00 프로젝트 경로 변경 확인

현재 루트: `C:\Users\thk06\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex`. 이전 상위 폴더 이름이 프로그래밍프로젝트-Codex로 변경됨. 이 경로를 명시한 터미널 실행과 문서 쓰기/재읽기로 접근을 확인했다. 세션의 기본 작업 경로는 여전히 이전 위치여서 명시적 workdir가 필요했다. 새 경로가 세션의 기존 쓰기 허용 목록에 반영되지 않아 이 문서 갱신 명령에 한정한 권한 승인을 사용했다. 앱의 기본 경로나 지속 권한 설정을 변경한 것은 아니다.

README/NEXT_ACTIONS/ENVIRONMENT의 현재 경로를 갱신했다. 과거 m0_environment.json/m0_verification.txt의 경로는 당시 증거로 유지. 기존 코드/설정 18개 해시 일치. 코드 변경 없음, 단위 테스트 및 CARLA 실행은 이번 작업에서 NOT_RUN.

마감 검증 2026-09-10T18:18:13.911399+09:00: 문서13개 쓰기/재읽기 PASS. M0 코드/설정18개 해시 일치, 소스/스크립트/테스트/설정/과거 증거 변경 없음. 새 테스트 실행 없음.

## 2026-09-10T18:31:11.177759+09:00 호환 후보 조사

공식 출처 비교를 docs/COMPATIBILITY_RESEARCH.md에 저장. 0.9.16/Python3.10/Humble/SRv0.9.16/XML1.0을 우선 검증 후보로 제안했으며 채택하지 않았다. native ROS2와 자체 통신 계층, 이전0.9.15의 제약을 분리했다. 코드/설정18개 기존 해시 일치. Git main/no commits, 신규 파일 untracked, 확인 범위 lock 없음. 단위 테스트 재실행 및 CARLA/ROS2/SR 실행 NOT_RUN. 설치 없음.

## 2026-09-10T19:20:54.365739+09:00 집 데스크톱 검토

M0 완료 유지. 집 데스크톱 제공 사양 기반 실행 환경 선택안 작성 완료, 실측/채택 대기. 현재 다음 행동은 해당 데스크톱에서 프로젝트 폴더를 연결해 읽기 전용 점검 요청. 학교 장비 문의는 선행 조건 아님. D1 Windows+WSL2, D2 Ubuntu 단일환경 비교 및 기존 A1 버전/통신계층 제안 유지. 코드/설정18개 해시 일치, 문서만 갱신, 테스트/통합실행 NOT_RUN.
