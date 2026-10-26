## 2026-10-27 — 오늘 개발 종료: B 제한 실제검증·누적 Git/GitHub/Notion 동기화 확인

**B 단일시험 EXPECTED_FAIL_CLOSED·정리 PASS.** 정상4개(frame112727~112730), publish/step5·consume4. 5번은기한전계산됐으나peer STREAM_TIMEOUT으로미소비, 이후158개미발행. 원본163전체재생성공아님. 만료후신규계산/정상소비·자동재개0, WSL Stopped·소유잔존0. 추가B/C/CARLA실행·튜닝없음.

**누적 저장 확인:** 시작로컬/실제원격main `d5ee2cd3da9906111880d63cc96d5e5c07f30a13` → 기술체크포인트 `c8de74bd9f7a5b4c476eeb271dc80673decf73c0`, 선별115파일 정상commit/push·독립원격SHA/파일/V1blob확인PASS. 재개23~39를누적반영했고M3및재개22이전은기존포함내용과대조했다. 정확한시험기간은추정하지않고10/14·10/26·10/27실제기록을사용했다.

**Notion PASS:** 루트·01·04의10/12내용, 02·03의9/11상세/9/13후속내용을각각기준으로누적누락반영. 기존5페이지갱신+M4상세1페이지생성,6개재조회완료. 기존본문전체·참조33개·링크33개보존. 상세 https://app.notion.com/p/4055985bbc7d81ecbdd9c62ad4530565 . 기술링크는검증된c8de74b에고정하며,이번종료문서후속커밋의최종SHA는최종보고/로컬영수증으로분리해자기참조갱신을하지않는다.

raw/RGB/영상/dump/model/env/백업/실행승인영수증·Notion원문은LOCAL_ONLY. 원본유지·분류완료,미분류/검토필요/저장서비스차단0. 로컬raw없이GitHub clone만으로전체회귀/actual재현가능하다고표현하지않는다. OneDrive등외부백업완료미확인. V1바이트·과거V2·FAIL/actual원본보존.

**다음작업하나: 별도지시로 C장애주입시험의오프라인준비.** Cactual·CARLA–ROS2 NOT_RUN, M4전체미완료. 재개36A163은당시소스actual이고재개38보호수정actual로소급하지않는다. M3속도PAUSED/Baseline·C1~3FAIL/C4미검증·환경B CLEAR NOT_READY·Unreal/RGB/overshoot OPEN·35km/h/IN_ODD90%미달성목표유지. 오늘추가개발/실험/자동예약없이종료한다.

근거: `docs/GIT_CHECKPOINT_2026-10-27.md`, `docs/checkpoints/2026-10-27-m4-resume39/SYNC_STATUS.json`, CUMULATIVE_DELTA.md, 로컬 `results/analysis/2026-10-12-m4-system-integration/resume-39/sync/`(technical-github-receipt.json, notion/completion.json, final-receipt.json). 아래의PENDING/과거현재상태는각작성당시이력이다.

---

## 2026-10-27 — M4 재개39 Phase2: 실제 B 예상 안전중단 PASS / 누적 저장 진행

실제 Scenario DDS B를새승인으로1회수행했다. **정상응답4개(frame112727~112730), 요청publish5/step5/consume4, EXPECTED_FAIL_CLOSED·cleanup PASS.** 요청5는core-local기한전에계산·응답했으나peer STREAM_TIMEOUT으로정상소비차단. 이후158개미발행(미완료suffix159). 원본163전체재생PASS가아니며 정상prefix·발행간격4개만검증했다.

peer anchor12.414817305→deadline12.614817305→latch12.614851575초. 만료후신규계산/결과소비·자동재개0. RTT4개평균14.063071ms/최대14.585422ms, 발행간격오차최대5.129906ms≤10ms, 누적drift15.043474ms별도. 사례3.723212362초. 실제ROS2자식2개/core·peer exit0/강제종료0/소유잔존0, STOP LF정리와WSL Stopped원복확인. 운영소스변경0, CARLA/추론/차량명령/UAC/설치/시스템변경0.

이번새승인으로Git/GitHub/Notion누적저장을진행한다. 로컬main·실제원격main의시작SHA는둘다`d5ee2cd3da9906111880d63cc96d5e5c07f30a13`(재개22까지체크포인트). 소스·문서누적미반영은재개23~39중심. Notion은페이지내용별마지막반영점이달라9/13~10/12이후누락을각각확인한다. 현재이구간작성시점의commit/push/Notion쓰기완료는아직PENDING이며검증후종료구간에추가한다. 약2주시험기간은사용자설명이며시작·종료일/무변경을추정하지않는다.

**다음하나: C장애주입오프라인준비.** 별도지시전실행0. Cactual·CARLA–ROS2통합NOT_RUN, M4미완료. 재개19FAIL/28직접FOLLOW/35smoke/36A163당시소스PASS·37최초FAIL·38수정·기타OPEN유지. 기존35/36 actual에38보호코드검증을소급하지않는다. 환경B다차선과DDS B는별개다.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-39/phase2/README.md`, assessment/timing-summary/per-request-verification/execution-closed/preservation-check 및실제raw. 경량저장과최종동기화는 `docs/GIT_CHECKPOINT_2026-10-27.md`, `docs/checkpoints/2026-10-27-m4-resume39/` 참조. V1·과거본문·raw·미커밋원본보존.

---

## 2026-10-14 — GitHub 누적 코드·문서 저장 확인 / raw 원격백업 미확인

통합 커밋 `13979d9020ab876ad9f46b040a1918740ea104aa` (`checkpoint: preserve M3/M4 integration through resume22`)을 기존 GitHub main에 정상 fast-forward push했다(exit0). 독립 ls-remote 및 fetch 결과 같은 SHA, 원격 tree5,958파일=선별 집합, 신규5,347/변경15=5,362파일 확인. V1 519,340bytes/SHA256 유지, 기존 V2 원문·작업 원본 보존, 재개19 194개 및 재개06/08 덤프 대조 일치. 미분류0. Git 제외 원본은 삭제하지 않았으며, 프로젝트 LOCAL_ONLY_EVIDENCE **16,309파일/9,053,374,225bytes**(이번 백업 작업의 원본·기록29개 포함). 외부 환경/모델은 별도 목록이고 원격백업 NOT_VERIFIED.

**코드·문서 체크포인트와 GitHub 반영 PASS / 전체 데이터 백업 PARTIAL**이다. 세부 파일 목록·그룹별 수·보존 근거: `docs/GIT_CHECKPOINT_2026-10-14.md`, `docs/checkpoints/2026-10-14/completion-source.json`. 이 완료 기록은 별도 문서 커밋으로 보존하며 최종 ref는 push 후 다시 확인한다. 기능 테스트/실제 실행/추론/UAC/설치/Notion0, 과거 성능 FAIL·NOT_RUN 및 재개22 offline63PASS/actual NOT_RUN 상태 불변.

다음은 **별도 새 승인 이후 M4 재개23 ClearNoon 단계별 readback·초기날씨 복원 단일 actual 검증**. 이번 백업 승인으로 실행하지 않는다.

---

## 2026-10-14 개발 종료 — 재개22까지 누적 Git 체크포인트

마지막 공통 main `1a41596742b8e3f911b3768eb3d0894581fc3fce` 이후 M3 환경B·M4 ROS2/SR·공통 실행도구와 전체 문서·작은 재현 근거를 조사해 저장한다. 상세 분류·원본 보존·복원 조건은 `docs/GIT_CHECKPOINT_2026-10-14.md`와 `docs/checkpoints/2026-10-14/` 참조. push 결과는 후속 영수증으로 별도 확인하며, raw/모델/설치본은 LOCAL_ONLY 또는 EXTERNAL_DEPENDENCY/원격백업 NOT_VERIFIED이다. 과거 문서·실험 원본·V1 그대로 보존, 새 기능·실험·추론·시스템 변경 없음.

최신 개발 상태: 재개22 WeatherGate **오프라인63 PASS / 실제 ClearNoon NOT_RUN**. 재개19 readback64/64 PASS·전체 FOLLOW NOT_PASSED, 재개20 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN, RGB timeout·Unreal 근본원인 OPEN. ROS2 DDS 제한 PASS/CARLA–ROS2 통합 미완료, M3 부분완료·속도제어PAUSED/C1~3 FAIL/C4 actual NOT_VERIFIED·환경B NOT_READY 유지. 기본Baseline과 최종A/B·35km/h·90% 목표 불변.

다음 하나: **M4 재개23 — ClearNoon 적용 후 단계별 readback과 초기 날씨 복원을 단일 실제시험으로 검증**. 새 승인 이후에만 진행하며 이번에는 실행하지 않는다.

---

## 2026-10-12 최신 — M4 실제 DDS 통신 검증 완료

WSL Humble 설치 및 합성 센서 입력을 사용한 실제 두 프로세스 DDS 통신5사례PASS. 정상32명령·frame/time/source/validity 보존, 오류·소실 정지 확인. M4 전체와 CARLA–ROS2 통합은 미완료다. 다음은 별도 지시에 따른 ScenarioRunner/OpenSCENARIO 실행 구조·CARLA 비의존 시나리오 인터페이스 준비. 기존 M3/속도제어 보류 및 A/B·35km/h·90% 목표 유지. [실제 결과](docs/M4_ROS2_DDS_ACTUAL_2026-10-12.md), [활성V2](CHATGPT_HANDOFF_V2.md). 아래 과거 이력 보존.

---

## 2026-10-12 최신 우선순위 — M4 통신 계층 개발

CARLA 장애 대응은 호출스택 수집 준비로 한정한다. M4 ROS2 thin wrapper 최소 코드와 오프라인30PASS 완료, ROS2 로컬 사용 불가로 실제 메시지 왕복/CARLA 통합은 NOT_RUN. 다음은 별도 승인한 ROS2 최소 환경 준비 및 CARLA 없는 통신 시험이다. ScenarioRunner/OpenSCENARIO 준비를 이어갈 계획이며 M4 전체 완료는 아니다. 기존 M3/속도제어 보류와 최종 A/B·35km/h·90% 목표 유지. 최신 상세는 [활성 V2](CHATGPT_HANDOFF_V2.md)와 [구현 보고서](docs/M4_ROS2_THIN_WRAPPER_2026-10-12.md) 참조. 아래 과거 이력 보존.

---

## 2026-10-12 최신 — 속도제어 보류 / 환경 B 개발로 우선순위 전환

사용자 결정: C4 actual 비교와 추가 속도제어 개발은 **PAUSED**, 완료가 아니다. C1/C2/C3 실제 성능FAIL, C4 오프라인92PASS·actual NOT_VERIFIED, overshoot OPEN, 기본Baseline 유지. 최종35km/h·대표환경A/B·정상IN_ODD 성공률90% 목표 유지. M0/M1/M2는 정의된 범위 완료, M3부분완료, M4 ROS2/ScenarioRunner·M5반복평가 미완료다.

기존 Urban ego-only 신호/회전 및10/10 Endpoint 실제PASS를 보존한다. 다음은 **환경B 인접 같은방향 차선변경 경로·측후방 관측 유효성 기반 허용/거부의 최소 오프라인 구현**이다. 측후방 관측 미구현이면 NOT_READY로 actual 차선변경을 차단한다. 이번CARLA 서버/Client/RPC/실제주행·센서실배치·튜닝은 승인되지 않았다.

코드 체크포인트 `e99788835ff2b39ba2391293acfcf555d6285eb7`: 관련56개 소스/설정/테스트 선별커밋. HEAD 아카이브와 선별파일로 만든 별도 복원 작업사본에서 핵심62PASS/exit0, 커밋 내용과 검사사본 일치 확인. C4를 정식 성능PASS로 승격하지 않았다. 경량근거 `docs/checkpoints/M3_CHECKPOINT_2026-10-12.json`. GitHub main 사전조회는 기존HEAD8f9914a와일치했으며 아래 문서커밋 후 정상push 결과를 별도 기록한다. raw/영상/모델/환경/임시물은 로컬보존이며GitHub백업범위가 아니다. 새다차선코드는 이체크포인트와분리한다.

아래는 이전시점의계획·상태이며C4 actual 실행승인으로재사용하지않는다.

---

# 활성 인계 전환 — 2026-10-11

최신 재개 문서는 [CHATGPT_HANDOFF_V2.md](CHATGPT_HANDOFF_V2.md)다. V1 `CHATGPT_HANDOFF.md`는 원문 과거 이력 보존용이며 새 결과를 누적하지 않는다. Candidate2 opt-in 구현·핵심 오프라인141PASS, 기존1,119명령/stamp동일; actual 성능 미검증/기본Baseline 유지. 현재20km/h는 최종35km/h 목표를 향한 중간검증이다. [이번 구현 결과와 실행 대기 계획](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md). 아래 문서는 작성 당시 내용을 보존한 이력이며 최신 상태는 V2/STATUS/NEXT_ACTIONS 상단을 우선한다.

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

# 2026-10-10 최신 상태 — Endpoint 종료 조건 오프라인 구현 완료

사용자가 승인한 임시폴더 오류 재확인과 Endpoint 종료 조건 분리를 완료했다. 동일29개 재검사는28PASS/0FAIL/0ERROR/1SKIP(exit0), 구현 후 관련72개는71PASS/0FAIL/0ERROR/1SKIP(exit0)다. 선택적 설치 지도 검사는 미실행이다.

기존 B-stop 설정/판정과 제어·센서 정책은 유지한다. 별도 Endpoint 설정은 B 정지만으로 성공하지 않으며 A/B 통과, 센서/평가GT 종점거리 각각≤0.5m, 양쪽 속도≤0.2m/s ≥1s, 명령 적용·차체·정리/복원을 요구한다. 위치값은 평가 조건이며 Controller를 수정하지 않았다. 현재는 **OFFLINE VERIFIED / ACTUAL NOT_RUN**이다.

기존 10/2 Urban ego-only LIMITED ACTUAL PASS는 B 적색 정지까지다. Endpoint actual은 NOT_RUN, overshoot GT22.040094km/h는 OPEN, curve lead는 RESEARCH/PAUSED다. 원본 FAIL/result/설정/기존 테스트는 보존했다. actual0/모델 추론0/설치0/제어기 튜닝0/commit0/push0/Notion0.

최종 개발 목표2환경·정상IN_ODD90% 이상·파일럿 후 반복수 확정은 유지한다. 다음은 별도 Endpoint actual 단일 실행계획 검토다. [구현·검증 및 actual 계획](docs/M3_URBAN_ENDPOINT_OFFLINE_2026-10-10.md). 아래는 이전 시점의 상태이며 미승인/다음 행동 문구는 당시 기록이다.

---

# 2026-10-10 현재 목표 — 재개 점검 및 로드맵 검토 단계

사용자가 이번 대화에서 재확인한 목표는 **동일 코어를 사용하는 2개 대표 환경(A 도시형 복합 상호작용/B 다차선), 정상 IN_ODD 성공률90% 이상, 파일럿 후 본 평가 전 반복 횟수 확정**이다. 10/8 발표 후 새 기능·Core·정량 목표 변경을 확정한 것은 아니다. 아래 역사적 3환경/99%/100회 계획과 달리 현재 작업은 이 최신 사용자 지침을 따른다. clear 최대35km/h는 미달성 목표이며 collision0/적색신호 위반0/중대 센서고장 후 불안전 지속0은 별도 목표다.

Core는 목적지 기반 경로, lead/signal, 경로 기반 차선변경·측후방 확인, 교차차량 양보, 비신호 횡단보도 단일 보행자 감속·정지·이탈 확인 후 재출발, 목적지 정지, ODD/fault, ROS2 thin wrapper, ScenarioRunner/OpenSCENARIO 실제 연계, 반복평가다. 동적 재탐색·악천후 확대·공격적 gap acceptance는 확장, LiDAR는 Core 제외. 센서 수/배치와 Town15는 미확정이다.

M0/M1/M2 완료 범위와10/2 Urban ego-only LIMITED ACTUAL PASS를 유지하며 M3전체/M4/M5는 미완료다. endpoint NOT_EXERCISED,20km/h 요청 대비GT max22.040094km/h overshoot OPEN,curve lead RESEARCH/PAUSED를 유지한다. 10/3은 시연 재현이다.

현재 파일 기준은 성공 당시와 일치하지만 재개 오프라인 검사29개 중16PASS/12환경ERROR/1SKIP(exit1)로 일부 미완료다. 다음 권장안은 ERROR12 재확인 후 **endpoint 종료 경로 분리의 오프라인 구현**이며 아직 미승인이다. actual·설치·튜닝·commit/push 승인 없음. [점검·파일별 로드맵·12/10 내부 목표 일정](docs/DEVELOPMENT_RESUME_2026-10-10.md)을 참조한다.

아래 본문은 작성 당시 기록이며 과거 중지/next action/실행 승인을 현재 지시로 재사용하지 않는다.

---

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
