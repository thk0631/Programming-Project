# TARGET_20_V2 — 비파괴 신규 평가정책 설계

**설계만 작성. 현재 운영코드/JSON/테스트/과거판정 변경 0.** 자유주행목표20km/h,22.x일시초과자체는FAIL도주의도아님,측정속도≥25km/h부터SPEED_CAUTION과원인분석. 25는자동FAIL/ABORT아님. 신호·lead·보행자·곡률·종점·고장대응의더낮은속도/제동의무는동시에유지한다.

## 기존 정책의 위치와 해석

- [src/autonomy/m3_pi_metrics.py::validate_criteria L9](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/src/autonomy/m3_pi_metrics.py:9>)는schema1,target20,peak21,GT>20 ZOH≤1s,도달≤5s 등을정확한타입/값으로고정한다.
- [src/autonomy/m3_pi_metrics.py::window_metrics L50](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/src/autonomy/m3_pi_metrics.py:50>):L65 `v*3.6>target` 에피소드; L63 peak는유효양의길이ZOH cell시작표본의최대값. 마지막closing표본뒤임의시간을붙이지않으며기존peak정의도그대로둔다.
- [src/autonomy/m3_pi_metrics.py::evaluate_rows L97](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/src/autonomy/m3_pi_metrics.py:97>) L153은candidatepeak≤21,다음줄GT초과시간≤1를평가한다. Baseline에는candidate절대gate가직접적용되지않는다. [src/autonomy/m3_pi_metrics.py::compare_runs L195](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/src/autonomy/m3_pi_metrics.py:195>)는동일조건새Baseline쌍에대한추종8개비교까지요구한다.
- [config/m3_pi_straight_criteria.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/config/m3_pi_straight_criteria.json>) L10/L11,target20/peak21; [tests/test_m3_pi_metrics.py](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/tests/test_m3_pi_metrics.py>)는이역사수학의14검사다. 기존검사가통과한것은새25주의정책구현PASS가아니다.
- `m3_pi_straight.MeasurementWindow`는40.1m/15s 기존비교창,신호/lead/curvature개입을혼합하지않는다. endpoint actual22.040094는현재새판단에서단독과속주의/실패로부르지않는다. 다만해당Run의다른판정/센서품질/멈칫은별도다.

검색된구판참조목록(정확한line/text는 [legacy-speed-policy-references.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-11-06-f01-f06-phase0/legacy-speed-policy-references.json>)):

- [config/m3_pi_straight_criteria.json](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/config/m3_pi_straight_criteria.json>)
- [docs/DECISIONS.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/DECISIONS.md>)
- [docs/DEVELOPMENT_LOG.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/DEVELOPMENT_LOG.md>)
- [docs/M3_PI_CANDIDATE2_ACTUAL_2026-10-11.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_PI_CANDIDATE2_ACTUAL_2026-10-11.md>)
- [docs/M3_PI_CANDIDATE4_OFFLINE_2026-10-12.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_PI_CANDIDATE4_OFFLINE_2026-10-12.md>)
- [docs/M3_PI_INTEGRATED_RESPONSE_DIAGNOSIS_2026-10-12.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_PI_INTEGRATED_RESPONSE_DIAGNOSIS_2026-10-12.md>)
- [docs/M3_PI_STRAIGHT_ACTUAL_PILOT_2026-10-11.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_PI_STRAIGHT_ACTUAL_PILOT_2026-10-11.md>)
- [docs/M3_PI_STRAIGHT_CONNECTION_OFFLINE_2026-10-11.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_PI_STRAIGHT_CONNECTION_OFFLINE_2026-10-11.md>)
- [docs/M3_PI_STRAIGHT_OFFLINE_2026-10-10.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_PI_STRAIGHT_OFFLINE_2026-10-10.md>)
- [docs/M3_PI_STRAIGHT_SESSION_REPAIR_ACTUAL_2026-10-11.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_PI_STRAIGHT_SESSION_REPAIR_ACTUAL_2026-10-11.md>)
- [docs/M3_PI_TRACKING_CAUSE_AND_NEXT_POLICY_2026-10-11.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_PI_TRACKING_CAUSE_AND_NEXT_POLICY_2026-10-11.md>)
- [docs/M3_URBAN_PI_INITIAL_A_SIGNAL_SAFETY_STOP_ANALYSIS_2026-10-10.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_URBAN_PI_INITIAL_A_SIGNAL_SAFETY_STOP_ANALYSIS_2026-10-10.md>)
- [docs/M3_URBAN_PI_INTEGRAL_RELEASE_ACTUAL_2026-10-10.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_URBAN_PI_INTEGRAL_RELEASE_ACTUAL_2026-10-10.md>)
- [docs/M3_URBAN_PI_INTEGRAL_RELEASE_OFFLINE_2026-10-10.md](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/docs/M3_URBAN_PI_INTEGRAL_RELEASE_OFFLINE_2026-10-10.md>)
- [src/autonomy/m3_pi_metrics.py](<C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/src/autonomy/m3_pi_metrics.py>)

위문서들은역사정책이며편집/판정치환하지않는다. C1–C3실제FAIL은영구보존, C4offline-only/default미채택유지. 실제미실행을새정책PASS로계산하지않는다.

## 신규 버전 구조 제안

후속승인후 `policy_id=TARGET_20_V2`와독립schema를새criteria파일/평가선택인자에추가한다. 구`validate_criteria()`고정값을바꾸거나기존호출의default를몰래교체하지않는다. 새결과에는policyID·정책SHA·runID·입력logSHA·실행sourceSHA·평가범위·평가시간을고정하고별도경로에쓴다.

분리출력은 다음과 같다.

1. **data_validity**: source/frame/time/유한값/관측누락·순서/단위검증. 무효는성공이아니다.
2. **tracking_quality**: 목표20에대한센서/GT 각각MAE·RMSE·steady구간편향·target도달/유지·정상가감속·불필요제동·oscillation. >20의duration/episode는`above_target`품질지표이며주의/FAILgate와별개. 목표가위험제약으로낮아진구간은그때의commanded_target에대한별도오차와정지의무로평가한다.
3. **speed_caution**: 센서·GT각각원시단위로 `speed_mps>=25/3.6`,최초frame·time·peak·episode·duration·측정근거. 어느한쪽만주의여도그출처를명시하고분석한다. 표시반올림으로24.99를25로만들지않는다.
4. **safety/lifecycle**: 충돌·신호정지선·보행자·leadgap·corridor·제동/기한/권한/복구는기존의독립결함판정. 25미만이라도실제안전위반은FAIL가능;25이상이라고자동FAIL/Abort는아님.
5. **overall**: 위근거와사전합의된품질기준으로평가. 아직정하지않은MAE허용값등은TBD/NOT_EVALUATED이며,25미만이라는이유만으로기능PASS를출력하지않는다. 새로운안전임계값을이번문서로추정하지않는다.

### 시간창·속도 측정

- 내부m/s,출력km/h. GNSS/IMU파생센서속도(이전/현재2쌍4-origin,원래stamp)와GTsnapshot속도는서로다른측정이며독립보존. GT는평가전용;Controller입력금지.
- 기존40.1m·15s·후반10–15s창은구판그대로. 새정책은Run전체와`정상자유주행`, `가속`, `목표유지`, `위험감속/정지`, `종점` 구간을사전정의하고중복합산하지않는다. 필요한비교창은정책에명시;구간없으면NOT_EVALUATED.
- duration은ZOH `[t_i,t_(i+1))`에서창끝clip; 마지막관측뒤가상의꼬리를더하지않는다. frame불연속/긴누락은무효/coverage별도로표시하고누락동안주의가없었다고계산하지않는다.
- 새정책은`sample_peak`(마지막유효관측포함)와`interval_peak`(유효길이cell시작점) 둘다명시. 종단표본만25이면주의event는있고확인duration은0 또는다음관측없음;소실시키지않는다. sensor/GTepisode를합쳐duration을이중계산하지않는다.
- clock은simulationtime로속도유지/주의duration,wallmonotonic으로요청RTT/guard. 요청간격과CYCLE0.2초는같은지표가아니다. 0.05simulationstep을wall20Hz보장으로쓰지않는다.

## 가상 수치 분류 — 실행/재평가 아님

|관측속도 km/h|20목표오차|SPEED_CAUTION|단독FAIL/Abort|해석|
|---:|---:|---|---|---|
|19|−1|아니오|아니오|미달지속시간/가속단계/품질을별도평가|
|20|0|아니오|아니오|해당표본목표일치만;전체성공아님|
|22.04|+2.04|아니오|아니오|일시초과허용해석;진동/제동/문맥별제약은독립|
|24.99|+4.99|아니오|아니오|자유주행주의경계미만;추종품질좋다는뜻아님|
|25.00|+5|예|아니오|sensor/GT출처별주의사건과원인분석|
|26|+6|예|아니오|지속/진동/위험과결합해판단,상한을자동변경하지않음|

표의속도가RED정지영역·보행자RISK·종점에서관측되면더낮은상황제약위반을독립평가한다. 기존R75의10km/h프로필권한도이표로25까지확장되지않는다. 새프로필/실제승인은별개다.

## 후속 최소 구현 및 검사(이번에는 실행하지 않음)

`m3_pi_metrics` 구판연산을보존하고새policy선택·새summary경계만추가한다. quality와caution을분리;구판config는바이트불변. 19/20/22.04/24.99/25/26·최종표본·불연속frame·부동소수반올림·sensor/GT불일치·UNKNOWN·신호제약·두창중복방지·구판C1~C4결과불변을집중검사한다. 임의PI튜닝/제한완화/과거FAIL재분류없음.
