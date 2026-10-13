## 2026-10-14 — 재개22: 명시적 ClearNoon 및 공식 SR 환경 완료/readback 게이트

**구현 완료 / 오프라인 검증 PASS / 실제 CARLA 날씨 적용·주행 NOT_RUN.** 공식 초기 환경 처리를 확인한 뒤 실제값을 검증하도록 연결했다. 실제 적용 성공을 이번 결과로 소급 선언하지 않는다.

### 기준값과 출처

`config/scenarios/m4_m3_clear_noon.json`은 M3 두 실제 성공 result의 `environment.weather`를 완전히 옮기고 원본 SHA256을 포함한다. 로드할 때 두 기록과 14필드가 일치하는지도 검사한다. 출처는 `results/m3/m3urban-20261002-ego-only-02/result.json`, `results/m3/m3d2-20260927-stopped-lead-04/run/result.json`.

| WeatherParameters 필드 | 기록값 |
|---|---:|
| cloudiness | 5 |
| precipitation | 0 |
| precipitation_deposits | 0 |
| wind_intensity | 10 |
| sun_azimuth_angle | -1° |
| sun_altitude_angle | 45° |
| fog_density | 2 |
| fog_distance | 0.75 |
| fog_falloff | 0.1 |
| wetness | 0 |
| scattering_intensity | 1 |
| mie_scattering_scale | 0.03 |
| rayleigh_scattering_scale | 0.0331 |
| dust_storm | 0 |

기존 WSL CARLA0.9.16 API의 ClearNoon도 위 값과 float32 반올림 범위에서 일치했다. preset 이름으로 실행값을 추정하지 않으며 저장된 실측값이 기준이다.

### 한 곳의 적용 책임과 실행 순서

- `scenario_weather.py:load_weather_contract/add_runtime_environment`: 실행용 `scenario.xosc`에 Init/GlobalAction/EnvironmentAction을 추가한다. Sun/Fog/Precipitation/TimeOfDay(animation=false), RoadCondition1.0 및 전체 14필드 ParameterDeclarations를 넣는다. 날짜는 OSC 문법용 비애니메이션 메타데이터로 M3 시각 실측값이 아니다. 마찰1.0은 이전 무지정 SR 기본값 유지. 원본 XOSC는 변경하지 않는다.
- **XOSC의 표현 한계:** pinned SR parser는 wind30, fog_density100을 만들며 fog_falloff/scattering 등의 값도 M3와 다르다. 지원하지 않는 Weather 속성을 발명하지 않는다. 실행 사본을 프로젝트 Adapter 없이 독립 실행하면 정확한 M3 환경이 되지 않는다.
- `scenario_runtime.py:PacedWorld.bind_weather_owner/set_weather`: 공식 `OSCWeatherBehavior.update`의 정확한 클래스·메서드 코드·파일 경로를 확인한다. SR `InitialWeather`와 `InitialEnvironmentSettings` 완료 플래그가 모두 true여야 한다. 해당 시점의 **최초 호출 하나**를 완전한 14필드 WeatherParameters로 변환하여 underlying World에 전달한다. SR 시작 전 별도 날씨 적용 없음. 애니메이션/두 번째 호출/다른 호출자는 거부한다. 공식 SR 소스와 원래 Action 코드는 수정하지 않는다.
- 공식 순서: XOSC Init 파싱 → InitialEnvironmentSettings 내부 ChangeWeather가 Blackboard에 기록 → 다음 SR tree 순회의 OSCWeatherBehavior가 호출 → Adapter 단일 적용·readback → 기존 ActorPreparation 완료 후 센서 생성 → 기존 readiness/판단/제어. SR tree의 완료 플래그 전에는 적용 성공으로 인정하지 않는다. 별도 tick·sleep 없음.
- `scenario_session.py:ProposalLoop._start_sensors/step/record`: 센서 생성 직전, 매 readiness 처리 전, 첫 FOLLOW_ACTIVE 및 각 정상 명령 적용 직전 재검사. Gate는 Run ID/World ID에 묶인다. 일반 오프라인 Session 대역과 달리 실제 IntegratedRunner는 gate 없는 실행을 차단한다.

### readback·실패·복원

`weather-readbacks.jsonl`에 Run ID, World ID, frame, simulation time, 실제시각/PID, 기대/실제14필드와 비교 결과를 남긴다. 단계: INITIAL_WORLD → AFTER_SR_ENVIRONMENT → BEFORE_SENSOR_PREPARATION → BEFORE_SENSOR_READINESS → BEFORE_FOLLOW_ACTIVE/BEFORE_NORMAL_COMMAND → RESTORED_INITIAL. SR_WEATHER_DISPATCH에는 공식 호출 위치·완료 플래그·시각을 따로 기록한다.

모든 필드를 유한성/범위 검사 후 절대오차1e-5로 비교한다. 이 값은 float32 직렬화 오차 허용이며 날씨/ODD 허용범위 완화가 아니다. API 요청 반환만으로 PASS하지 않는다. 값 누락·NaN/inf·readback 예외·World 변경·초기 처리 미확인·후속 호출/실제값 변화는 WEATHER_NOT_VERIFIED로 고정한다. 정상 명령 전달을 막고 기존 full brake·다음 프레임 확인·SR stop/cleanup 경로를 사용한다. runtime/final assessment는 환경 사전검사 실패와 성능 미평가를 표시한다.

초기 날씨와 실험 목표는 별개다. 기존 `scenario_lifecycle.restore_world` 구현은 그대로 유지했으며, 저장한 원래 settings/weather/view를 정리 후 복원한다. runtime은 복원 성공 후 원래 날씨와 추가 비교하여 RESTORED_INITIAL을 기록한다. 서버 불응 또는 복원 실패 시 PASS로 기록하지 않는다. A~E 동일 World, 지도 load/reload0, 최종 신규Actor0, friction 단일정리 및 서버/Windows 독립판정을 유지한다.

### 검사와 보존

- 신규 `tests/test_scenario_resume22.py`: 15 PASS. 전체 기준 로드/실행사본, 공식 update 호출, 적용반환 후 불일치, 비유한/누락/예외, 후속 호출, 환경완료 미확인, World 변경, 센서/FOLLOW 미검증 차단, 실제 프로젝트 루프의 안전제동·확인·정리, BRAKE_ONLY, 초기값 복원 확인.
- 직접 관련48개 기존 검사 PASS: friction 소유권/예외 cleanup, BRAKE_ONLY, 명령 readback·종료 경계, finalization. **서로 다른63개 PASS**. 전체 프로젝트 회귀는 하지 않았다.
- 최초58개 검사에서 기존 friction-only fixture가 새 필수 gate를 제공하지 않아 ERROR2(본문과 미닫힌 ticks 파일 cleanup)가 발생했다. `tests-first.log` 보존. `tests/test_scenario_resume15.py`의 해당 연결 fixture만 새 의존성을 공급하도록 보완했으며 기존 마찰 소유권 단언을 유지했다. 후속58 PASS, 추가 게이트 통합/완료플래그 검사까지 통과했다.
- `scripts/check_m4_weather_boundary.py`: 기존 WSL 격리환경에서 **공식 XSD, 실제 공식 환경 parser/InitialEnvironmentSettings/ChangeWeather/OSCWeatherBehavior**를 대역 World와 연결해 PASS. 환경완료 전 대기→최초 적용1회→14필드 readback 확인. CARLA Client는 호출 즉시 실패하도록 막았으며 RPC0/tick0/모델추론0. 마찰 spawn은 명시적 대역, 전체 OpenScenarioConfiguration 및 실제 CARLA NOT_RUN.
- 증거 폴더: `results/analysis/2026-10-12-m4-system-integration/resume-22/`. 집계 `verification-summary.json`, 공식 최종 `official-completion/result.json`, 당시 요청/변환/readback `official-completion/weather-readbacks.jsonl`, 테스트 로그와 변경 전 사본·범위 diff를 보존한다.
- 수정: runtime.py, session.py, 관련 friction 테스트 fixture. 추가: scenario_weather.py, m4_m3_clear_noon.json, test_scenario_resume22.py, check_m4_weather_boundary.py. Behavior/Controller/인지/추론/freshness/정지평가/PI 불변. lifecycle.py·원본XOSC·공식SR 불변. V1 원문 및 기존 문서 이력 보존, Git HEAD/기존 미커밋 작업 보존. commit/push/Notion/시스템변경0.

검사 명령 출처: Windows `D:/CARLA/client-check/Scripts/python.exe -X utf8 -B -m unittest -v`에 위 신규·관련 테스트를 지정했다(PYTHONPATH=src;tests, TEMP/TMP=resume-22/tmp, 프로세스 한정). 공식 검사는 기존 WSL `/home/taeho/.venvs/m4-scenario-runner-0916/bin/python -B scripts/check_m4_weather_boundary.py --output <새 증거폴더>` 사용. 각 최종 검사 exit0. 설치/UAC 없음.

### 다음 실제시험 조건·유지할 판정

새 사용자 실행 승인·새 Run ID가 선행한다. 기존 M4Town02 전용 시작, 승인된 BRAKE_ONLY 또는 FOLLOW 범위, 새 source/config manifest, SR pin, 동일 World 및 단일tick을 확인한다. 최초 환경완료/14필드 readback 전 센서준비·FOLLOW 금지, 실행 중 날씨 변화 즉시 차단, 종료 시 **실제 초기값** 복원·전체Actor0·서버/Windows 종료를 별도 확인한다. 아직 실제 엔진 날씨 적용과 RGB 검출 개선을 확인하지 않았으며, 날씨와 오분류의 인과는 UNKNOWN이다.

재개19 FOLLOW NOT_PASSED/readback64/64 PASS/18초 만료 actual 미검증, 재개20 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN 및 재추론 NOT_RUN을 유지한다. 재개12 RGB timeout·재개06/08 Unreal 원인 OPEN, 정상 FOLLOW 및 M4 전체 미완료. 이번 결과를 실제 성공으로 소급 적용하지 않는다. 추가 실행 없이 종료한다.

---

## 2026-10-14 — M4 재개21: 시험 날씨 지정·실측 공백 확인 / 조건부 RGB 재추론 NOT_RUN

**1. 재개19가 ClearNoon 또는 합의된 맑은 주간 조건이었는가? UNKNOWN / NOT_VERIFIED.** 초기·시나리오 Actor 생성 전·종료 복원 날씨는 저장돼 있지만, 실제 FOLLOW 중 weather readback은 저장되지 않았다. 초기와 복원값이 M3 ClearNoon과 다른 것은 CONFIRMED이며, 그것만으로 주행 중 날씨값까지 확정하지 않는다. 명시적인 날씨 지정과 적용 확인이 없다는 시험환경 관리 공백이 확인됐다.

**2. 저장 RGB4장의 추론 결과를 재현했는가? NOT_RUN.** 사용자의 선행조건인 맑은 주간 일치 근거가 확보되지 않아 114216/218/219/220 모두 재추론을 보류했다. 모델 로딩·CPU/GPU 추론·tensor 생성도 수행하지 않았다. 당시114219 새추론없음과 재개20 결과는 그대로 유지한다.

**3. car→suitcase 원인을 추가 확인했는가?** 환경 지정 누락과 공식 ScenarioRunner의 기본 날씨 적용 경로는 CONFIRMED. 이 경로가 당시 주행 날씨를 변경했을 가능성은 LIKELY이나, 당시 적용값·정확한 변경frame 및 분류 변화와의 인과관계는 UNKNOWN. 사진만으로 야간이라고 판정하지 않는다.

### 실제 저장 날씨와 M3 비교

M3 비교 원본 두 개의 실제 `environment.weather` 값이 14항목 모두 일치했다: `results/m3/m3urban-20261002-ego-only-02/result.json` 및 `results/m3/m3d2-20260927-stopped-lead-04/run/result.json`. 기존 `m1_adapter.py` prepare 경로는 `set_weather(WeatherParameters.ClearNoon)` 후 `get_weather()` 값을 metadata에 저장한다. 이름에서 기대한 임의 기본값을 사용하지 않고 이 실제 readback을 비교했다.

M4 아래 초기 열은 `world-before.json`과 `world-after-map-loading.json`이 동일하다. 후자는 **AFTER_SCENARIO_MAP_LOADING_BEFORE_ACTORS** 시점이며 이름과 달리 같은 World에서 지도 재로딩0, 아직 시나리오 날씨 Action 실행 후의 기록이 아니다. 종료 열은 `RESTORE_WEATHER` 호출 이후 `world-after.json`이다.

| weather 항목 | M3 실제 ClearNoon | M4 초기 / Actor 생성 전 | M4 FOLLOW 중 실제값 | M4 종료 복원 |
|---|---:|---:|---|---:|
| cloudiness | 5 | 10 | UNKNOWN | 10 |
| precipitation | 0 | 0 | UNKNOWN | 0 |
| precipitation_deposits | 0 | 0 | UNKNOWN | 0 |
| wind_intensity | 10 | 10 | UNKNOWN | 10 |
| sun_azimuth_angle | -1 | 250 | UNKNOWN | 250 |
| sun_altitude_angle | 45 | 30 | UNKNOWN | 30 |
| fog_density | 2 | 10 | UNKNOWN | 10 |
| fog_distance | 0.75 | 60 | UNKNOWN | 60 |
| fog_falloff | 0.1 | 0.9 | UNKNOWN | 0.9 |
| wetness | 0 | 0 | UNKNOWN | 0 |
| scattering_intensity | 1 | 1 | UNKNOWN | 1 |
| mie_scattering_scale | 0.03 | 0.03 | UNKNOWN | 0.03 |
| rayleigh_scattering_scale | 0.0331 | 0.0331 | UNKNOWN | 0.0331 |
| dust_storm | 0 | 0 | UNKNOWN | 0 |

표의 소수는 표시를 위해 반올림했다. 전체 float·시각·원본 SHA256은 `results/analysis/2026-10-12-m4-system-integration/resume-21/weather-evidence.json`에 보존한다. sun azimuth −1은 M3 preset/readback에 저장된 원문값이며 방위각을 추정 보정하지 않았다.

- 초기: 2026-10-13 **23:53:40.728+09:00**, `world-before.json`.
- 시나리오 Actor 생성 전: **23:53:53.292+09:00**, `world-after-map-loading.json`, vehicle/sensor 없음.
- FOLLOW: frame114156→114220, 3.20 simulation초. 이 구간과 실패114220의 수치 weather readback 없음. 초기30도나 아래 기본 생성자의 값을 실제 주행값으로 채우지 않았다.
- 종료 복원 readback: **23:54:05.580+09:00**, `world-after.json`. 초기14필드와 동일, 기존 `world-restoration.json.weather=true` 유지. 이 PASS는 초기값 복원만 증명하며 ClearNoon 적용 PASS가 아니다.

### World / XOSC / ScenarioRunner 경로

1. 원본 `config/scenarios/m4_town02_stationary_lead.xosc`와 실제 실행사본 `results/m4/m4sr-20261013-town02-follow-19/scenario.xosc` 모두 **EnvironmentAction/Environment/Weather/Sun/TimeOfDay/CatalogReference 0개**. ClearNoon을 명시한 시험 설정이 없다.
2. 실행 당시와 동일한 공식 SR commit `94ff3b8af752bad2b9d464ad5105868906aa34c0`, 현재 공식 소스 작업트리 clean 확인. `srunner/tools/openscenario_parser.py:458`의 `get_weather_from_env_action()`은 EnvironmentAction이 없으면 `Weather(carla.WeatherParameters())`를 반환한다(:475). **현재 World 날씨를 그대로 가져오는 분기가 아니다.** 이 생성자의 수치 기본값을 과거 actual 값으로 추정 기입하지 않았다.
3. `srunner/scenarios/open_scenario.py:227`의 `_initialize_environment`는 pass지만, 이것이 날씨 변경이 없다는 뜻은 아니다. `_create_environment_behavior`(:233)는 Init에 날씨가 없어도 ChangeWeather를 구성하고 `_create_behavior`(:520)가 InitialEnvironmentSettings로 실행 트리에 넣는다.
4. `ChangeWeather.update()` (`atomic_behaviors.py:254`)는 CarlaWeather blackboard(행동 트리 사이의 공유 상태)에 기록한다. `OSCWeatherBehavior.update()` (`weather_sim.py:125`)는 이를 읽어 `CarlaDataProvider.get_world().set_weather(...)`를 호출한다(:152). 기본 Weather는 animation=False이며 임의 시각을 태양각으로 바꾸는 동적 날씨가 이 기본경로에서 켜지지 않는다.
5. 프로젝트 `scenario_runtime.py`는 실행 전 초기 settings/weather/view를 저장하고 `scenario_lifecycle.restore_world()`는 종료 때 원래 날씨를 다시 적용한 뒤 readback한다. 실행 중 `set_weather` 호출인자/반환 또는 후속 get_weather는 별도 계측되지 않았다. 따라서 공식 경로상 초기 날씨가 기본 weather로 덮어써졌을 가능성은 높지만, **시나리오 적용 실측값과 해당 호출 성공의 직접 기록은 UNKNOWN**이다.

### 이번 결론과 다음 최소 보완안 — 구현하지 않음

모델·안전정책 변경에 앞서 **명시적 맑은 주간 적용과 시나리오 초기화 이후 readback을 필수 준비 게이트로 만드는 것**을 다음 하나로 제안한다.

- 기존 M3의 실제 ClearNoon 값을 기준으로 환경 계약을 명시하고, XOSC/SR의 초기 Environment 처리와 프로젝트 적용의 단일 책임·순서를 정의한다. 서버 시작 직후만 적용하면 SR의 기본 Action에 다시 덮일 수 있으므로 그것만으로 준비 PASS를 주지 않는다.
- SR 초기 환경 Action 처리 후, 최초 평가 RGB와 정상 제어를 허용하기 전에 동일 World에서 명시적 적용 및 전체14필드 readback을 보존한다. SR tick 소유권 유지, 별도 tick이나 자동재시도 추가 없음. 잘못된 값/미기록이면 full brake 상태에서 시험 차단.
- 적용 의도와 실제값, frame/simulation time/World ID를 함께 기록하고 첫 RGB·FOLLOW_ACTIVE·실패frame·복원 직전에도 확인한다. 초기 원래값과 시험 적용값, 종료 복원값을 분리한다. 현재 보존되는 camera postprocess/노출 설정도 같은 실행 근거에 연결한다.
- 변경 후보는 프로젝트 `scenario_runtime.py`의 준비 경계와 `scenario_session.py`의 최초 센서/FOLLOW 허용 경계 및 명시적 환경 설정이다. 공식 SR 원본, 모델/가중치, confidence0.1, 기존 안전·정리 계약은 유지한다. 구체 구현은 후속 승인 범위이며 이번에는 소스/XOSC/config를 수정하지 않았다.

맑은 주간을 적용한 향후 한 시험이 잘 되더라도 그것만으로 과거 suitcase 분류가 조명 때문에 발생했다고 확정하지 않는다. 현재는 비교조건 미확인으로 재추론도 승인 조건을 만족하지 않았으며, 임계값 완화·suitcase 차량 인정·Radar 단독 FOLLOW·관측 재사용 확대는 하지 않는다.

### 검증과 보존

`resume-21/check_weather_evidence.py`는 표준라이브러리로 저장 JSON/XML/소스만 읽는다. M3 두 실제값 일치14필드, M4 초기/Actor전/복원14필드 일치, 두XOSC 환경요소0, M3대비 차이6항목, 복원 호출START→RETURN, 관련 프로젝트3소스 actual manifest일치를 확인했다. **최종 검사 exit0 / 저장근거 정합성 PASS**, actual 환경 일치 PASS나 모델 재현 PASS는 아니다. 최초 분석 스크립트의 legacy M3 JSON `environment` 중첩 경로 착오(KeyError)와 수정 후 결과는 `check.log`/`check-final.log`로 보존했다. 전체회귀는 하지 않았다.

CARLA 서버·Client/RPC·주행·새 추론·UAC·시스템변경0, 운영 소스/config/XOSC수정0, Git commit/push·Notion0. 재개19 FOLLOW NOT_PASSED·readback64/64/안전제동·정리PASS, 재개20 직접 분류/필터 소실 분석,18초만료actual미검증, M4미완료 및 재개12timeout/과거Unreal 근본원인OPEN 유지. V1·과거V2/보고서·미커밋·실제 원본 보존. 다음 실행은 새 지시 이후에만 가능하다.

---

## 2026-10-14 — M4 재개20: 저장 RGB 분류 변화·연결 후보 소실 원인 분석

**CONFIRMED: 114220에서는 선행차 전체와 겹치는 큰 상자가 `suitcase`(class 33, 0.556560)로 출력되어 차량 클래스 필터에서 제외됐고, 남은 차량 후보 10개도 모두 연결 기준 0.1 미만이어서 `RadarCameraShadow._associate()`의 입력 필터에서 0개가 됐다.** Radar 점 부족이나 frame/time 오류로 후보가 제거된 사건은 아니다. 왜 해당 영상에서 모델의 클래스 점수가 바뀌었는지는 **UNKNOWN**이다. 재개19 결과는 정상 명령 readback64/64 PASS·안전제동 PASS, 전체 FOLLOW NOT_PASSED 그대로 유지한다.

분석 대상은 `m4sr-20261013-town02-follow-19`의 저장 원본이다. 새 CARLA/Client/RPC/주행/모델추론/UAC/시스템 변경은 모두 0회. 실행 소스·설정·임계값 변경 0, 분석 스크립트와 문서만 추가·갱신했다. WSL에서는 기존 RF-DETR Python 소스 파일을 읽기만 했으며 모델을 import/실행하지 않았다.

### 1. 실제 frame 비교

아래 raw 수는 **RF-DETR predict의 score > 0.05 후 저장된 출력**이며, 네트워크 전체 logits나 그 이전의 모든 후보를 뜻하지 않는다. 괄호의 후보 수는 `raw → 차량 클래스/.05 후보 → 연결 .1 후보`다.

| RGB frame | simulation time(s) | 저장 출력/차량/연결 | 최대 차량 confidence | 큰 차량 영역 출력 | Radar 수 | 최종 lead |
|---|---:|---:|---:|---|---:|---|
| 114212 | 272.968692165 | 72→7→4 | 0.725486 | car | 70 | true |
| 114214 | 273.068692166 | 110→20→3 | 0.741888 | car | 72 | true |
| 114216 | 273.168692168 | 106→20→3 | 0.835795 | car | 73 | true |
| 114218 | 273.268692169 | 65→10→2 | 0.582010 | car 0.582010 / truck 0.144201 | 72 | true |
| 114219 | 273.318692170 | 새 추론 없음 | 미측정 | 기존 stride2로 114218 관측, age 0.050000001s | 74 | 이전 원본 관측 true |
| 114220 | 273.368692171 | 83→10→0 | 0.071740 | suitcase 0.556560 / train 0.105097 등 | 70 | false |

114219 원본 RGB는 실제로 저장되어 있다. 다만 worker 요청·응답은 없고 `NOT_PRODUCED_THIS_FRAME` / `REUSED_ORIGINAL_OBSERVATION`이다. 당시 존재하던 stride2 동작을 설명하는 것이며, 이번에 관측 재사용 정책을 추가하거나 변경하지 않았다. 114212~216은 confidence가 상승했고 218부터 하락한 뒤 다음 추론220에서 급락했다. 중간219의 추론값은 추정하지 않는다.

### 2. 이미지·bbox·전처리·왕복 검증

- 원본은 모두 **1280×720 BGRA8, 3,686,400bytes**. 6개 원본을 SHA256 확인 후 같은 크기의 PNG로 무손실 해제했다. 5개 추론 프레임은 BGRA→RGB 채널 변환 후 SHA256이 worker 요청/응답 payload hash와 일치하고, source/sensor/config/frame/time도 일치했다. 원본 목록·각 해시는 `resume-20/analysis.json`에 있다.
- 육안으로 218/219/220의 선행차는 중앙에 계속 보이며, 전체 후면이 화면 가장자리에서 잘리거나 차량이 시야 밖으로 벗어난 징후는 없다. 어두운 차체와 그림자·거친 영상 질감은 관찰되나 이들이 오분류의 원인이라는 실증은 없다.
- 218 선택 car bbox `[551.1951,392.7622,728.4586,541.4708]`: **177.263×148.709px**, 면적26360.599px², 중심(639.827,467.117), 화면 경계 최소여유178.529px.
- 220 큰 suitcase bbox `[551.4052,394.7388,727.4597,544.0734]`: **176.054×149.335px**, 면적26291.024px², 중심(639.432,469.406), 경계여유175.927px. 218 상자와 IoU(두 상자의 겹침 비율) **0.963236**. 비정상적인 상자 확대·축소나 화면 잘림의 증거가 없다. 서로 같은 모델 query/actor ID라고 추적한 것은 아니다.
- **220 최대 차량점수 0.071740은** bbox `[594.5081,355.9160,611.1306,369.5134]`의 작은 car(class3)로, 위 큰 차체 상자와 겹치지 않는다. 차체 상단 일부와 겹치는 car는 **0.060903**, bbox `[564.8889,397.0273,704.9701,445.1714]`. 큰 차체 영역의 허용 차량 클래스는 저장된 >.05 출력에서 사라졌지만, 그 공간의 검출 자체가 완전히 없었던 것은 아니다.
- 큰 상자에 suitcase33/train7/couch63 등이 중복 출력됐다. 현재 차량 매핑은 **car/motorcycle/bus/truck**이므로 이들은 클래스 필터에서 제외하는 것이 계약대로다. car3/truck8 등은 worker의 기존 COCO ID 사전으로 변환되며 프레임별 ID 재매핑 코드는 없다.
- 프로젝트 전처리는 BGRA→RGB만 수행하고 crop/ROI/letterbox/padding을 하지 않는다. 실제 hook 로그는 매번 **[1,3,384,384] float32**, 원본 bbox 크기[1280,720]이다. 현재 설치된 `RFDETR.predict` 소스는 384×384 resize(`antialias=False`)→normalize→원본 크기로 postprocess 경로이며 padding/crop 없이 가로0.3·세로0.533333 배율로 변환한다. 이 경로는 모든 비교 프레임에서 동일하고 **전처리 오류의 증거가 아니다**. 당시 tensor 픽셀/logits 및 패키지 파일 hash는 미기록이므로 당일 내부 수치 전체의 동일성은 NOT_VERIFIED.
- worker 218 요청32 / 왕복 **0.076648s**, 220 요청33 / 왕복 **0.079336s**, 모두 SUCCESS/2초 이내. project 처리 전체 시간은 각각0.084314/0.086908s로 다른 시간구간이다. 동일 frame Radar와 결합되며 age0; timeout·STALE·원본 바꿔치기 증거 없음.

### 3. Radar → RGB → LeadSelection: 제거 단계

| 단계 | 114218 | 114220 |
|---|---:|---:|
| raw returns / raw 수치 계약 통과 | 72 / 72 | 70 / 70 |
| 원본 frame/time/source·세대·startup 유효 | PASS | PASS |
| Radar 전방 x>0 / 카메라 화면 내 투영 | 72 / 72 | 70 / 70 |
| 차량 클래스 필터에서 제외 | 55 / 65 | 73 / 83 |
| .05 차량 후보(추가 malformed/confidence 제외) | 10 (0/0) | 10 (0/0) |
| .1 RGB 연결 입력 후보 | 2 | **0: 10개 모두 CONFIDENCE_FILTERED** |
| 실제 채택 bbox에 걸린 고유 Radar 점 | 53 | **0** |
| 실제 point 상태 | AMBIGUOUS53 / UNMATCHED19 | UNMATCHED70 |
| LeadSelection eligible / selected | 2 / car index0 | **0 / None** |
| observation | exists=true, gap5.106494m | valid=true, exists=false, gap=None |

- Radar 원점을 `(2.539902,0,0.8)m`, RGB 원점을 `(1.5,0,2)m`로 이동하고 기존 pinhole(핀홀 카메라 투영)로 bbox 포함 여부를 검사한다. 이 단계에는 별도의 '5m 표적 거리 필터'가 없으며, bbox 연결 이후에 P10 거리·6점 support·경로 전방/차선 검사를 수행한다. 220은 연결 입력0이므로 이 후속 거리·경로 검사에서 거부된 것이 아니라 **검사할 후보 자체가 없다**.
- 별도 오프라인 기하 계산: 220의 **제외된 suitcase 상자 안에는 54/70점**, radial depth **4.897180~5.655280m**, 중앙값4.970903m가 있다. raw radial velocity 중앙값−1.026707m/s는 참고 원시값이며 독립적인 차선 방향 상대속도로 승격하지 않았다. 상단의 작은 car 상자에는 2점만 기하학적으로 포함된다. 이 계산에서 상자를 후보로 다시 넣거나 .1을 낮추지 않았다. 실제 생산 연결은 여전히0이다.
- 독립 GT 참고: 218 범퍼간격5.092686m, 219는5.039833m. 저장 Ego 자세·lead 8개 차체 꼭짓점을 투영한 218 예상 영역은 `[542.596,388.214,737.453,570.132]`로 선택 상자/영상과 부합한다. **220 동일 frame GT 상세 DECISION은 중단 전에 기록되지 않았다**. 221 제동확인 GT와 섞거나 220을 보간해 만들지 않았다.
- **LIKELY:** 큰 상자와 근거리 Radar 점 군집은 실제 선행차에 대응한다는 공간 근거가 강하다. **UNKNOWN:** 각 반사점의 실제 actor identity, 모델이 클래스를 바꾼 내부 원인. Radar 수신만으로 차량 정체성·유효 lead·자유공간을 증명할 수 없다.

### 4. 안전중단의 코드·로그 일치

`FrontPipeline.update` → `detect_candidates`(차량 매핑/.05) → `RadarCameraShadow._associate`(.1 입력 필터) → `select_lead`(입력후보0) → `ScenarioCoreBridge.observe` / `SensorFollowControl.step`(VALID_ABSENCE) → `ProposalLoop.step`(ready=false) → `ScenarioActuation.step`의 `not ready and started` 검사 → **READINESS_LOST_AFTER_START** 순서다.

220의 selection은 fresh하고 형식상 유효한 '후보 없음'이다. 실제 도로에 차가 없다는 증명은 아니다. 정지 lead 시험은 시작 후 이 상태에서 정상 가속을 허용하지 않는다. 220에는 정상 APPLICATION이 없고 throttle0/brake1의 LATCHED_EMERGENCY만 있으며 221에서 다음 SR frame 확인 후 NOT_PASSED 종료했다. 7번째 오프라인 검사는 기존 actuation 코드와 명시적 대역으로 동일 readiness loss 시 추가 가속 없이 제동하는 경계를 재현했다. 따라서 이번 안전중단은 기존 계약과 일치하며 완화할 근거가 없다.

### 5. 확정·미확정 및 최소 다음 작업

- **CONFIRMED:** 큰 차량 영역의 저장 출력 분류 변화, 클래스 제외73개, 남은 차량10개 .1 미달, 연결0, 정상 source/frame/time, 70점 수신, 안전중단. 0.071740을 선행차 전체 상자의 confidence라고 해석하면 안 된다.
- **LIKELY:** 영상에서 계속 보이는 선행차 영역을 모델이 suitcase로 오분류했다. 같은 위치/크기/영상·GT 투영이 이를 지지하지만 모델 query 추적이나 Radar actor 정체성까지 확인한 것은 아니다.
- **UNKNOWN:** 어두운 차체/그림자·렌더링 질감·384 resize의 작은 픽셀 차이·학습 데이터 차이 각각의 기여. 저장된 출력만으로 특정 원인, GPU 비결정성, 모델 결함이나 입력 전처리 버그를 확정하지 않는다. 원본 tensor/logits/동일 이미지 반복추론은 이번에 수집/실행하지 않았다.

**운영 코드 수정은 하지 않았다.** `detect_candidates`, `_associate`, `select_lead`의 필터는 현재 계약대로 작동한다. suitcase를 차량으로 추가하거나 이전 lead 유지·Radar 단독 FOLLOW·GT 대체를 제안하지 않는다.

다음 하나로 **별도 승인 후 저장 RGB 114216/218/219/220만 이용한 고정 조건 검출 재현 검사**를 권장한다. 같은 weights/버전/전처리/임계값을 유지하고 당시 기록을 대체하지 않는 새 결과로 단일 입력 재현 여부와 차량 영역 클래스 점수를 확인한다. 필요 기록은 실제 전처리 tensor hash·범위, 전체 차량 영역의 상위 클래스 점수, package/source hash, 기존 원본·request hash와 stage별 후보 탈락 이유다. 이번 재개20에서는 새로운 추론을 수행하지 않았다. 관측 손실의 처리 경계는 확인됐으므로 추가 CARLA 실패 재현보다 이 제한된 검사로 인지 개선 방향을 먼저 결정한다.

다음 actual 전에는 차량 영역 검출의 안정성과 후보 기준 충족을 설명할 근거, 실패프레임의 현재 EgoState/ready/후보탈락 trace 기록 계획, 기존 정지·센서·안전 및 정리 게이트 유지가 필요하다. `RadarCameraShadow.candidate_trace_sink`와 `select_lead(trace=...)`는 이미 존재하므로 기록 보완이 승인되면 `FrontPipeline`에서 연결하는 작은 수정으로 충분하다. 현재는 분석 재계산을 실제 당시 trace라고 표시하지 않는다.

### 6. 검증·실행·보존

- 새 폴더: `results/analysis/2026-10-12-m4-system-integration/resume-20/`. `analysis.json`에 전체 raw detection 목록·상자 면적/위치·원본 hash·frame 연결·Radar 기하·독립 GT 참고 및 재계산 결과를 저장. 원본 PNG는 `images/114218.png`, `114219.png`, `114220.png` 등6개.
- `analyze_saved.py`: 저장된 worker 출력을 읽는 대역만 사용하여 **5프레임의 실제 차량 필터·Radar 투영/연결을 재현**. 후보·상태·원시값은 동일. Windows/Linux 수학 라이브러리의 삼각함수 반올림 차이 최대1.137e−13을 별도 기록한다. 이는 분석 동등성 허용오차이며 운영 평가기준 변경이 아니다.
- 첫 분석 두 실행의 엄격한 부동소수점 전체일치 assert 실패는 `analysis-run-01/02.log` 보존. 이 원인을 확인하여 이산 판정/원시값은 정확히 비교하고 계산 기하만 오차를 보고하도록 분석 스크립트 수정. 최종 `analysis-run-03.log` exit0. Pillow 부재로 원본 해제는 표준라이브러리를 사용했고 설치0.
- `test_saved.py`: **집중7 PASS/exit0**, 원본/64개정상명령·필터재현·분류변화·Radar 기하·219 미추론·빈후보 selector·readiness 제동 대역을 검사. 빈후보 selector 대역의 EgoState/경로는 명시적인 합성값이며 실제220 측위 재현으로 주장하지 않는다. 전체회귀0.
- 재개19 원본 **194개 SHA256 일치**, 관련 실행 소스11개가 actual source-manifest와 일치. V1 원문·과거 V2/보고서·실행원본·미커밋 보존. HEAD `1a41596742b8e3f911b3768eb3d0894581fc3fce` 유지. V1 SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94` 유지.
- 재개19 정상명령64=CRUISE40+FOLLOW24/readback64/64·마지막 제동·Actor/World/서버/Windows 정리PASS 유지. 정상정지·전체FOLLOW NOT_PASSED,18초만료 actual 미검증, M4미완료. 재개12RGB timeout·06/08Unreal 근본원인OPEN, C1~C3성능FAIL/C4actual미검증·속도제어PAUSED 유지. commit/push/Notion0. 추가 실제 실행은 새 지시 후에만 가능하다.

---

## 2026-10-13 — M4 재개19: 실제 readback 64/64 PASS / 선행차 관측 상실로 정상 FOLLOW NOT_PASSED

**부분 검증이다. 정상 명령의 다음 SR frame readback과 FOLLOW_ACTIVE 시작·안전중단 종료 연결은 실제 확인했다. 3.20 simulation초에 선행차 유효 관측이 사라져 정상 접근·정지는 완료하지 못했다. 18초 만료 경계와 정상 완료 경계는 이번 actual에서 미도달/미검증이다.** 전체 NOT_PASSED이며 실패를 준비 인프라 장애나 시간창 만료로 분류하지 않는다.

새 Run `m4sr-20261013-town02-follow-19` / 승인 `m4-resume19`. 새 지시문 해시와 이번 관찰 준비 답변을 `resume-19/request-scope.json`에 기록했다. Apply1/Restore1 각각 exit0, 서버1/PID21872/exit0, FOLLOW 시도1, 추가 실행·자동재시도0. Runtime·상위·사후 평가 exit1은 기능 실패 전달이며 서버 충돌이 아니다.

### 사전검사와 수정 범위

- `scenario_runtime.py`: `validate_approval`에서 이번 FOLLOW/Run/정확한 조건·1회 예산·warmup0을 고정. `same_world_session`으로 기존 M4Town02 Client 차단, World A~C 기록, 초기 생성제동, batch 기록, 저장 RGB 워밍업 생략을 새 정상 FOLLOW 승인에 연결했다. `runner_type`의 기존 ActorPreparation·센서·actuation·종료 콜백을 재사용했다.
- `invoke_m4_scenario_session.ps1`: 새 승인·프로필·수치조건 검증, 독립 `resume-19/execution-budget`, 서버1회 소비 후 재시작 차단. 새 `run-once.ps1`은 사전 PASS와 소스해시를 확인하고 정식 UAC Apply/Restore 및 독립 readback을 기존 방식으로 수행했다.
- 신규4+관련8=12 Python PASS/exit0. PowerShell 새 dispatch/INI 생성/구문 PASS, 잘못된 선택8개 거부·소비된 서버예산 차단. 공식0.9.16 schema/조건parser 및 Act/Event/Story 트리에서 세 hold 조건 PASS. 기존84개 전체회귀·모델 워밍업은 반복하지 않았다.
- Controller/Behavior/센서/안전/ActorPreparation/마찰정리/종료시계 구현과 공식 SR·원본 XOSC는 변경하지 않았다. 설치·튜닝·commit/push·Notion0. 소스 변경 diff 및 실행 소스 manifest 보존.

### 실제 결과

| 항목 | 실제 근거와 판정 |
|---|---|
| 정상 명령·readback | **64/64 PASS**, 양의 throttle64. 유효 lead가 있는 CRUISE40 + FOLLOW24. 요청114156~114219 → 확인114157~114220, 모든 확인은 다음 명령 전. throttle 최대 수치차2.715e-8, steer6.701e-12, brake0으로 기존1e-7 허용범위 내; flags 일치. 불일치 중단 actual은 NOT_EXERCISED |
| 준비 단계 | ActorPreparation frame114128/268.768692s → 114154/270.068692s, 1.30s 내 안정 연속1s PASS. 첫 센서 READY·유효 lead·FOLLOW_ACTIVE frame114156/270.168692s |
| 종료 시계 | frame114220/273.368692s 안전중단 요청, FOLLOW 경과3.200000048s. frame114221/273.418692s 마지막 throttle0/brake1 readback 후 프로젝트 종료 콜백. 초기 SR B=268.518692s. 18초 만료까지 진행하지 않았음 |
| XOSC 종료 | 실행별 사본의 hold 조건3개, 공식 runtime parser PASS. 이번 종료는 `FOLLOW_TERMINATION_STOP_SR`이며 레거시 조기종료 관측없음. 실제 18초 이후 유지 성능을 검증한 것은 아님 |
| 초기·이동·최고속도 | 초기 GTgap9.997271m. 마지막 정상 전진4.954606m, 마지막 제동 확인 시 관측 전진5.024568m. FOLLOW 구간 GT최고8.736363km/h/센서8.704471km/h(frame114181), 당시 throttle0.298115/brake0. 요청10km/h 초과 관측없음 |
| 최종 정지 | 마지막 정상 GTgap5.039833m; 제동 확인 시 최종/최소 관측gap4.966257m, GTspeed0.019453m/s. 허용2.5~4.5m 밖, 정상 연속정지0s, 제동 후 센서속도 유지 미측정. **정상정지 FAIL**. GTgap2m 미만·충돌0, 독립 GT veto0이나 센서 유효성 안전중단1 |
| 센서/추론 | GNSS/IMU/RGB/Radar 각67 callbacks, localization duplicate/out_of_order/missing/error0. 실제추론33회 성공; 첫/최대1.521784s, 마지막0.079336s, 저장warmup0. timeout·STALE·INVALID 관측없음. 마지막은 유효한 '대상 없음'이므로 정상 가속 차단 |
| 소유권·정리 | worker426 EOF→exit0/kill0, 프로젝트센서·충돌센서 및 SR차량 제거. 등록 friction116 destroy1/true 후 최종 부재. 초기111→최종111 ID/type 집합 동일, 신규잔존0·초기누락0 |
| World/서버/Windows | A~E 모두 Town02/World`7627392895731390231`. 제공 Client load/reload 시도·전달0/복원load0. settings/weather 일치, view오차0, 서버 종료 전 RPC 확인 PASS. 서버exit0/강제종료false/프로세스·포트0, 해당 오류이벤트·새앱덤프0. 두 방화벽 규칙 Active/Persistent와 WER 독립 원복 PASS |

### 중단 원인: 확인과 미확정 구분

frame114218의 최고 차량 confidence0.582010, 선택된 선행차 gap5.106494m(센서값), 114219에서는 같은 원본 관측 age0.05s를 재사용했다. frame114220의 RF-DETR 응답은 SUCCESS/신선한 동일 frame이며 최대 차량 confidence0.071740였다. 기존 RGB/Radar 연결 threshold0.1을 넘는 후보0, Radar raw70점, 선택 결과 `exists=false`, `coverage_valid=true`, `invalid_reason=null`이다. 정상 앞차 제어 준비 조건이 사라져 `ScenarioActuation.step`의 `READINESS_LOST_AFTER_START` → 즉시제동 → 다음 SR tick readback → NOT_PASSED 종료로 이어졌다. GNSS/IMU 유효성 오류나 추론 timeout으로 단정하지 않는다. 왜 confidence가 급락했는지는 **OPEN**이다.

초기 파생 집계가 `NORMAL_SENSOR_FOLLOW` 이름만 세어24개를 출력한 것을 발견해 유효 lead 상태의 `NORMAL_SENSOR_CRUISE`40개를 포함한64개로 바로잡았다. 첫 파생 집계도 보존했으며 **최종 근거는 `actual-assessment-final.json`**이다. 원본 명령·결과·평가기준 변경0.

### 보존과 다음 하나

원본: `results/m4/m4sr-20261013-town02-follow-19/`, `-checks/`, `-server/`. 파생 판정·194개 실제 근거 파일 SHA256·수정 전 파일·새 승인·사전검사·UAC/원복 영수증은 `results/analysis/2026-10-12-m4-system-integration/resume-19/`. 같은 실행의 손실 없는 RGB 원본은 `sensors/rgb/`에 저장했다. 별도 영상 촬영 성공을 주장하지 않는다.

다음 하나는 **저장 frame114218→114220의 RGB 검출 신뢰도 급락·Radar 연결·선행차 소실 처리의 오프라인 원인 분석**이다. 새 실행·모델 추론·임계값 완화·자동 재개는 수행하지 않는다. 이번 정상 명령 readback PASS와 정상 FOLLOW NOT_PASSED를 분리한다. 재개16 제한 actualPASS/17BLOCKED/18오프라인PASS와 과거 실패, 재개12RGBtimeout·재개06/08Unreal 근본원인OPEN, M4전체/ROS2–CARLA 통합 미완료 유지. V1·과거V2·기존 미커밋·실험원본 보존.

---

## 2026-10-13 — M4 재개18: 정상 명령 readback·FOLLOW_ACTIVE 종료 경계 오프라인 보완

**두 경계를 구현하고 오프라인 검증했다. 정상 FOLLOW의 다음-frame 명령 확인/불일치 제동과 FOLLOW_ACTIVE 기준 최대18 simulation초 종료가 프로젝트 코드 및 공식 SR 대역 경로에서 PASS다. 실제 CARLA 보장은 아직 NOT_VERIFIED, 정상 FOLLOW actual은 NOT_RUN이다.** 이번 서버·Client/RPC·실제추론·UAC·시스템변경·주행·Git commit/push·Notion 변경 모두0. 재개16 BRAKE_ONLY actualPASS, 재개17 PREFLIGHT_BLOCKED와 과거 실패를 그대로 유지한다.

### 구현과 명령 확인

- `src/autonomy/adapters/scenario_actuation.py`: `_apply`가 요청frame/시각/명령을 pending으로 보관하고, `confirm_previous`가 **ScenarioRunner의 다음 기존 tick(n+1, +0.05s)**에서 `get_control`을 비교한다. 앞뒤 World snapshot이 동일해야 하며 session/World/Actor/writer를 재검사한다. 같은frame의 정상 가속 확인·중복정상명령, 누락frame, 조회예외, NaN/Inf, 값/flag 불일치는 차단한다. arm 직후 같은frame에는 준비제동만 허용한다.
- CARLA0.9.16 `Vehicle::GetControl`은 episode ActorSnapshot의 control을 반환한다. 즉 apply 직후 호출만으로 확인할 수 없다. [공식 Vehicle.cpp](https://github.com/carla-simulator/carla/blob/0.9.16/LibCarla/source/carla/client/Vehicle.cpp)와 [VehicleControl.h](https://github.com/carla-simulator/carla/blob/0.9.16/LibCarla/source/carla/rpc/VehicleControl.h)를 근거로 다음frame 검사를 선택했다. cache 일치는 제어값 확인이며 차량의 물리적 정지/가속 성공 자체가 아니다.
- throttle/brake/steer 비교는 CARLA 조향 부호 변환 이후 **절대오차1e-7, 상대오차0**(float32 직렬화 정밀도), hand_brake/reverse/manual_gear_shift는 정확히 false. 자동 변속 gear는 요청한 수동기어가 아니므로 값만 기록하며 임의로0과 같다고 요구하지 않는다. 실제 mismatch 로그는 expected/actual/flags와 실패frame을 남긴다.
- 직전 정상명령 확인 전 다음 양의 throttle은 허용하지 않는다. 평가 StopSample도 해당 명령의 다음frame 확인 후에만 누적한다. 불일치·센서실패는 즉시 기존 full brake 요청으로 대체하고, 다음 **기존 SR tick 하나**에서 이 제동을 확인한다. 제동 미확인·조회실패는 NOT_PASSED, 자동재시도/추가tick/sleep 없음. 기록 IO 실패도 제동 요청을 막지 않도록 finally로 보호했다.
- `normal_stop_candidate`는 기존 접근·moving·센서/GT≤0.2m/s 연속1초·최종gap 조건/오류없음과 명령확인을 모두 요구한다. `check_terminal_safety`는 마지막 제동확인 tick에서 기존 GT 안전검사를 다시 사용하고 늦게 도착한 충돌도 수거한다. 제동 readback 성공과 안전성공을 구분한다. 정상 BRAKE_ONLY 경로와 friction/Actor/World 소유권은 유지했다.

### FOLLOW_ACTIVE·단일 종료 책임

- `src/autonomy/adapters/scenario_session.py`: ActorPreparation→센서/인지 ReadinessGate→유효lead→기존 core/독립안전검사/명령요청 성공 후 **FOLLOW_ACTIVE**를 한 번 기록한다. `normal_start`와 새 `FollowTermination.start`는 동일 clock이다. 낮은 요청상한 때문에 Behavior enum이 CRUISE여도 유효lead와 lead_gap_limit를 유지한 정상 센서제어 진입이 원점이며, 정지 성공은 계속 FOLLOW를 요구한다.
- 새 `src/autonomy/adapters/scenario_termination.py`의 `FollowTermination`이 유일한 종료 판정 책임자다. `elapsed_follow=current_sim_time-start`이며 준비시간은 제외한다. 미진입이면 시계 없음/FOLLOW NOT_RUN; 기존 Actor2초·센서초기화·lead2초 제한은 유지한다. 중복 activate는 원점을 바꾸지 않는다.
- 정상정지 조건 충족→`NORMAL_STOP_CANDIDATE`; 시작+18초에 미충족→`TIME_WINDOW_EXPIRED/NOT_PASSED`; sensor INVALID/STALE·명령불일치→`SAFETY_ABORT/NOT_PASSED`. stop candidate는 아직 전체 PASS가 아니며 Actor/World/서버/Windows 복원 gate가 모두 필요하다. 정상 관측창 만료 tick에서 제동을 요청하고 **다음0.05초 tick은 제동확인 전용**으로 사용한다. 관측창을18.05초로 연장하거나 그때 정상명령을 생성하지 않는다.
- 제동 확인 뒤 `ScenarioManager.stop_scenario()`를 정확히 한 번 호출한다. 공식 manager run loop가 끝나 기존 manager.cleanup→시나리오 terminate/provider cleanup 및 프로젝트의 기존 소유권별 정리로 연결된다. 공식 GameTime reset/수정·추가tick 없음. 서버 또는 World 소실로 확인 불가능하면 FAIL/미확인으로 보존한다.

### 원본 XOSC와 공식 종료 코드 대조

- `scenario_runtime.prepare_xosc(..., follow_window=True)`는 정상 FOLLOW 실행의 **run-local 사본만** 수정한다. Act Stop18초·Storyboard Stop18초뿐 아니라 **Event Start18초→KeepLeadStopped Action완료→Story완료** 경로도 존재하므로 세 조건을 모두 처리했다. 원본 XOSC/공식SR 바이트 불변.
- 실행사본의 정수 ParameterDeclaration `projectExternalTerminationHold=0`과 `ParameterCondition ==1`로 세 레거시 조건을 false에 고정한다. 값을 바꾸는 ParameterAction은 금지하며 실제종료는 위 프로젝트 owner의 공식 manager.stop뿐이다. Act 시작조건0초/lead 초기정지/Actor배치/제어기/기타조건은 유지. BRAKE_ONLY 사본에는 이 변경을 적용하지 않는다. 30/60초 임의연장 없음.
- **공식0.9.16의 세부 의미:** Act Stop과 Maneuver 완료는 SUCCESS_ON_ONE로 경쟁한다. 일반 Storyboard Stop은 `_create_test_criteria`에서 `criteria_` 이름 조건만 채택하므로 이 시나리오의 `TimeoutNotSuccess`가 독립 종료조건으로 실행된다고 단정할 수 없다. 재개17의 ‘두 타이머’ 설명을 실행가능한 공식 트리 수준으로 좁혀 확인한 것이며, 과거 원문은 삭제하지 않는다. 실행사본은 세 선언 모두 일관되게 처리한다.
- `execute`의 정상경로가 새 사본과 종료callback을 사용하고 `finalize_result`가 정상명령 전부 확인·마지막제동확인·단일 정상종료 증거를 필수로 요구한다. 기존 평가/안전 임계값을 완화하지 않았다. launcher/실행허가/새 Run ID는 이번에 생성·변경하지 않았다.

### 검증과 실패 기록

- 신규24+직접관련60 = **84 PASS, FAIL0/ERROR0, exit0** (`test-final-02.log`). 정상값·각축불일치·flag·NaN·조회예외·cache frame·중복명령·BRAKE_ONLY·기존Actor준비/cleanup·센서fail-close·기존core 연결, 조기성공후보/시간초과/안전중단 및 제동미확인 PASS차단을 포함한다. 전체프로젝트회귀는 실행하지 않았다.
- 기존 WSL 격리환경의 실제 `xmlschema`, 고정 SR `94ff3b8af752bad2b9d464ad5105868906aa34c0`의 ParameterDeclaration 등록·공식 조건parser·Act/Event/Story 트리를 사용했다. 스키마 및 세 조건파싱 PASS; 18.05/19.4/20.0초에도 실행사본 공식트리는 RUNNING. 비교용 원본18초 atomic은 SUCCESS. 실제 전체 OpenScenarioConfiguration/물리 Init/Actor·RPC 실행은 NOT_RUN이다.
- 공식 `ScenarioManager.run_scenario/_tick_scenario/stop_scenario/cleanup`과 실제 프로젝트 ProposalLoop/Behavior/Baseline Controller를 **합성World/센서/차량**에 연결: FOLLOW1.4s/frame28, 18.05s 미종료,19.4s/frame388 만료→frame389 제동확인→공식stop/terminate/provider cleanup 각1회 PASS. 추가 프로젝트tick0, carla.Client 생성은 예외로 금지. `official-manager-03/result.json`, 합성 commands/actuation/termination/cleanup 원본 보존. 이는 actual 주행/실제RPC 검증이 아니다.
- 첫 실패 `test-01.log`(1FAIL/6ERROR): 새 대역이 원래 센서초기화0.2초를 넘겨 기다린 문제·기존 대역의 새callback 누락·arm frame변경 기대값을 수정했다. 기준을 완화하지 않았다. `test-final.log`의1FAIL: 마지막 충돌은 검출됐으나 반환 error가 이전 worker reason에 가려져 terminal reason을 별도로 반환하도록 보완했다. 두 최초로그 유지.
- 공식 manager 첫 검사 exit1은 **테스트의 부동소수점 완전동등 비교**(19.400000000000002 vs19.4) 때문. frame388은 그대로 요구하고 시각비교 절대1e-12로 수정했다. 실행타이머/합격기준 완화가 아니다. 첫 실패 설명·tool 출력·후속결과는 `resume-18/failure-notes.txt`, `official-final-execution.json`에 보존. 첫 WSL sandbox 접근거부 후 허용된 호스트 권한으로 기존 환경만 사용했으며 설치/UAC/시스템변경은 없다.

검증 명령 출처: `scripts/check_m4_follow_boundaries.py --case parser|manager --output <새 증거폴더>`는 기존 WSL Python `/home/taeho/.venvs/m4-scenario-runner-0916/bin/python -B` 사용. Windows 핵심검사는 `D:/CARLA/client-check/Scripts/python.exe -X utf8 -B -m unittest test_scenario_resume18.Resume18Tests test_scenario_actuation test_scenario_resume08.BrakeOnlyTests test_scenario_runtime test_scenario_resume07 test_scenario_hook -v`; PYTHONPATH=src;tests, TEMP/TMP=resume-18/tmp. 이 명령들은 오프라인검사이며 실제 실행명령이 아니다.

### 보존 및 다음 단일 작업

V1 519340bytes/SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94` 유지. Git HEAD `1a41596742b8e3f911b3768eb3d0894581fc3fce` 유지, 원격상태 새검증/commit/push0. 시작시743파일 해시와 Git상태 저장 후 직접 변경분만 비교했다. 재개16 actual 원본127파일은 기존해시와 일치; 재개17 근거/이전 실패·덤프 보존. Behavior/Controller/PI/센서/ActorPreparation/lifecycle/공식SR/XOSC원본 불변. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-18/result.json`, `preservation.json`.

**다음 하나:** 새 사용자 실제시험 승인 후, 새Run/새진단준비 및 기존 M4Town02 동일World·warmup0·단일tick·fullcleanup 경로를 새 **정상 FOLLOW 허가와 명시적으로 연결**하고 사전검사를 통과한 뒤 정지선행차1회를 검토한다. 현재 런타임 동일World 진단 선택에는 이전 BRAKE_ONLY 승인ID별 분기가 있으므로 새FOLLOW ID가 Legacy/warmup10 경로에 들어가지 않는지 반드시 확인해야 한다. 이 실행허가 확장은 이번 두경계 수정에 포함하지 않았다. 실제 cache가 n+1에서 확인되는지, 각정상명령·최종제동확인, FOLLOW원점/만료, 기존간격·접근·센서/GT정지 및Actor/World/서버/Windows복원을 같은실행 증거로 판정해야 한다. 예상과 다르면 가속차단/NOT_PASSED이며 즉석허용오차확대·재시도금지. 재개12 RGBtimeout·06/08 Unreal근본원인OPEN, 정상FOLLOW NOT_RUN/M4전체미완료 유지. 이번추가실행0.

---

## 2026-10-13 — M4 재개17: 정상 FOLLOW 실행 전 계약 검사 차단

**아직 확인하지 못했다. ScenarioRunner 센서 기반 FOLLOW 실제시험은 사전검사에서 차단돼 NOT_RUN이다. 정상 접근·안전정지 성능 FAIL로 해석하지 않는다.** 최신 직접 전달 지시의 정상명령 readback/불일치 중단 및 FOLLOW 활성화 기준18초 계약이 기존실행코드와 맞지 않았다. 사용자 지시7절 **“사전검사 실패 시 정상 FOLLOW를 시작하지 않습니다.”**를 적용해 UAC와 서버 시작 전에 멈췄다.

### 1. 실행 상태

| 요청한 결과 | 상태/근거 |
|---|---|
| 새 Run ID | 예정 `m4sr-20261013-town02-follow-17`, 이번지시 해시·예산 새기록. 실행dispatch/준비완료영수증 없음 |
| 서버/정상주행 횟수 | 각각0; UAC Apply/Restore0, Client/RPC0, 실제추론0, 실제throttle0 |
| 초기지도/World/GT간격 | NOT_RUN — 이번실측 없음. 이전실측 재사용하지 않음 |
| ActorPreparation/센서readiness | NOT_RUN |
| FOLLOW활성화/실제적용명령 | NOT_RUN/0 |
| 최고속도/전진거리/최소간격/충돌 | NOT_RUN — 실측치 없음, 안전PASS 아님 |
| 최종간격/센서·GT속도/정지유지 | NOT_RUN |
| 실제 INVALID/STALE/timeout/감독개입 | NOT_RUN — 이번사전검사는 저장코드·대역만 사용 |
| 인지worker/Actor정리 | NOT_RUN — 생성하지 않음 |
| World복원/서버종료코드 | NOT_RUN — 서버exit0을 생성하지 않음 |
| Windows원복 | NOT_RUN — 시스템변경 없음, 원복할 이번변경 없음 |
| 종합 | PREFLIGHT_BLOCKED; 실제단일시험/성능판정 NOT_RUN |

### 2. 확인된 첫 번째 차이 — 정상 제어 readback 없음

실제파일 `src/autonomy/adapters/scenario_actuation.py`의 `ScenarioActuation.step()`은 `if self.brake_only:` 내부에서만 `ego.get_control()`을 읽고 BRAKE_ONLY 명령일치를 검사한다. `_apply()`의 정상경로는 `apply_control()` API반환을 기록하지만 적용값 readback 비교는 없다. 양의throttle가 가능한 정상경로에서 사용자4절의 요청·적용·readback 기록 및5절의 불일치 중단을 충족하지 않는다.

`tests/test_scenario_actuation.py`의 명시적 차량대역/유효센서 입력을 재사용하고 이번승인값(approach1m, final2.5~4.5m, safe2m, initial9.5~10.5m)을 전달했다. 요청 throttle0.2/steer0.1과 다른 readback throttle0.9/steer0.8을 반환하도록 대역에 설정했다. 정상 `step(ready=True)`는 **get_control 호출0**, api_returned=true, normal_sensor_control=true, abort_reason=null이었다. 즉 API성공과 실제적용일치가 구분되지 않는다. 실제 CARLA 오작동을 재현했다는 뜻이 아니며 이번필수안전경계가 없는지 확인한 작은 오프라인 사례다.

다음보완 대상은 `ScenarioActuation._apply`/`step` 및 필요한 명령계측이다. 정상명령과 해당frame의 CARLA 제어좌표(steer 부호변환 포함)를 비교하고, 불일치/읽기실패 시 기존 emergency_stop에 연결해야 한다. API의 값반영 시점과 수치표현오차를 오프라인 계약으로 확인한 뒤 실제검증해야 한다. 기존PI·차량거동성공 여부를 readback만으로 주장하지 않는다.

### 3. 두 번째 차이 — FOLLOW 시작과 종료 시계 연결 없음

원본 `config/scenarios/m4_town02_stationary_lead.xosc`의 Act StopTrigger `WindowEndNotSuccess`와 Storyboard StopTrigger `TimeoutNotSuccess`는 각각 `SimulationTimeCondition value=18 rule=greaterThan`을 사용한다. 공식 v0.9.16 고정commit `94ff3b8af752bad2b9d464ad5105868906aa34c0`의 `srunner/scenariomanager/timer.py:SimulationTimeCondition.initialise/update`는 조건초기화의 GameTime을 저장하고 그차이를 비교한다. 공식 `open_scenario.py`는 초기설정과 Story를 병렬로 만들며 프로젝트의 센서준비/최초FOLLOW전이를 이시계에 연결하지 않는다.

`scenario_session.py:ProposalLoop.normal_start`는 None초기화 및 첫ready에서의 할당 외에 종료판단에 사용되지 않는다. 승인JSON의 observation_s=18 검사도 실제시계 연결이 아니다. 공식timer 클래스만 AST로추출해 py_trees/GameTime 대역에서 실행했다. 조건초기화0초, 합성FOLLOW활성화1.4초, 조건평가18.05초이면 공식조건SUCCESS지만 FOLLOW경과는16.65초다. 이는 원점불일치의 예시이며 실제17의 시각이나 가용window를 실측한 값이 아니다.

수정한다면 명시적 FOLLOW_ACTIVE 시각과 센서준비를 구분하고 그시각 이후 최대18초를 보장하는 프로젝트 실행경계를 연결해야 한다. 현재XOSC 그대로의 조기종료와 중복되지 않게 원본보존·실행사본/Adapter 변경범위를 정해야 한다. 원본XOSC유지 지시가 있으므로 이번에 시간조건을 임의수정하거나 준비시간을 추정해 상수를늘리지 않았다. GameTime초기화/별도tick/관측창연장도 하지 않았다.

### 4. 수행·보존 및 다음 하나

신규작성은 `resume-17/check_preflight.py`와 새 요청·재현·문서 기록뿐이다. CARLA/SR runtime import/Client/RPC가 없는 실행이며 기존대역의 정상명령 호출과 공식timer 계산만 사용했다. 재현스크립트 exit0, **두필수조건은 FAIL/실제dispatch BLOCKED**다. 정상실행가능 검사를 PASS로 바꾸지 않았다. 전체회귀나 새로운동역학모델 없음.

다음 한 작업: **정상 FOLLOW 실행경계의 readback 안전정지 및 활성화 기준18초 연결을 최소 오프라인 보완**. 원본코어/PI/센서계약/공식SR/기존XOSC 보존하에 정확한실행사본 변경범위를 확인하고, 정상·불일치·준비실패·window종료 및 기존정리 불변을 검사한 뒤 새actual지시로 이어간다. 이번승인으로 조건을바꾼 재시험을 자동진행하지 않는다.

V1 SHA/이전문서bytes·미커밋파일·재개16actual127파일 보존검사는 `preservation-check.json`. 최신문서만 상단추가/개발일지누적한다. 재개16무가속PASS/과거06·08·12·14 NOT_PASSED/정상FOLLOW NOT_RUN/M4미완료/첫RGBtimeout·Unreal근본원인OPEN/속도개발PAUSED 유지. commit/push/Notion0. 새실측수치·종료영수증·성능PASS를 만들지 않았다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-17/`의 current-instruction.txt, request-scope.json, check_preflight.py, preflight-check.log, preflight-result.json, preflight-closure.json. 기존actual파일은 수정하지 않았다.

---

## 2026-10-13 — M4 재개16: 마찰 Actor 단일 정리 및 전체 World 복원 실제 검증

**예. 공식 마찰 Actor 단일 제거, 전체 신규 Actor 잔존0, 센서 준비, 동일 World 복원, 서버 exit0을 실제 CARLA에서 확인했다. 제한된 BRAKE_ONLY 진단 PASS이며 정상 FOLLOW NOT_RUN/M4 전체 미완료를 유지한다.**

### 1. 실제 결과

| 항목 | 판정 | 실제 근거 |
|---|---|---|
| 새 세션/예산 | PASS | `m4sr-20261013-town02-brake-only-16`; 서버1회/PID19856, 무가속 시나리오1회, 재시도0 |
| 마찰 Actor 생성 | PASS | Actor116, `static.trigger.friction`, 공식 `ChangeRoadFriction.update()`/atomic_behaviors.py:309; 반환후 frame118118/time268.820544105s |
| 소유권 등록 | PASS | 실제 반환 핸들 등록; session `m4sr-20261013-town02-brake-only-16`/World`2958089363121415066` 일치, 초기목록 미포함, 생성후·정리직전 Provider pool[112,113] 미포함 |
| 단일 정리 | PASS | manager cleanup START/RETURN 후 friction DESTROY_STARTED 정확히1회, DESTROY_RETURNED=true |
| 전체 Actor 최종확인 | PASS | 최종 readback에서 friction 없음. 초기111→최종111, ID/type 집합 일치. 전체 신규0/초기누락0 |
| 차량·보행자·센서 | PASS | 최종 세 범주 각각0, 프로젝트 소유 센서6개·SR 차량2개 제거. 임의 전체Actor 삭제 없음 |
| 초기 안정화 | PASS | frame118118→118144, 1.300000019s; frame118124부터 연속1.000000015s, 양쪽3D속도≤0.2m/s(안정구간 최대각0.185553074) |
| 실제 센서 준비 | PASS | GNSS117/IMU118/RGB119/Radar120 각2 callback, frames118145/118146, source/time/freshness·4-origin·front readiness 통과. Radar60/67점 |
| 실제 RGB 추론 | PASS | 요청1/frame118146, 부모 왕복1.403661279s<2s, predict1.343494804s, inference계측구간1.359231045s; 저장RGB warmup0 |
| 인지 워커 | PASS | PID421, 협조적 EOF→wait→exit0, forced_kill=false, 오류0 |
| 무가속 경계 | PASS | full brake API31회, 실제제어 readback29회 throttle0/brake1; 양의throttle0, collision/감독veto기록0 |
| World 동일성 | PASS | 초기/최종 `Carla/Maps/Town02`, A/B/C/D/E 모두 `2958089363121415066`; 프로젝트/SR Client load/reload 시도0/전달0, 복원load0 |
| 설정·최종 RPC | PASS | 서버 종료 전 실제 readback: settings/weather 동일, view 위치·각도오차0, 최종Actor목록 확인 |
| 서버 정상 종료 | PASS | 서버/runtime/supervisor exit0, 강제종료false, 소유WSL종료 확인 |
| 프로세스·포트 해제 | PASS | 서버 종료 후 별도OS확인: 관련 프로세스0/포트0 |
| 이번 충돌 관측 | PASS | 정상exit0, 지정시간 Application Error/WER/.NET CarlaUE4 이벤트0, 앱별덤프0. 과거 충돌원인 해결 판정 아님 |
| Windows 원복 | PASS | Apply1/Restore1 각각exit0. 방화벽2개 × Active/Persistent 4개 비교일치, WER 앱키 최초부재→종료후부재 |
| 정상 FOLLOW / M4 전체 | NOT_RUN / 미완료 | normal_follow 미실행, ROS2 제어경로 미포함; 주행성능 평가하지 않음 |

### 2. 실제 정리 순서와 잔존 검사

동일 부모PID389에서 기록된 UTC 순서:

1. 13:38:06.520247 spawn 반환, 13:38:06.523556 PROJECT_FRICTION REGISTERED.
2. 13:38:09.469802 manager/provider cleanup START, 13:38:10.879673 RETURN.
3. 13:38:10.882814 friction DESTROY_STARTED(1회), 13:38:10.886621 DESTROY_RETURNED true. 이 단계는 `PENDING_WORLD_READBACK`이며 아직 최종제거 판정이 아니다.
4. 13:38:10.939972의 중간 SR_CLEANUP_READBACK은 Actor120개 및 friction을 보여 PENDING으로 유지했다. 이것을 최종잔존0으로 바꾸지 않았다.
5. SR_RUNNER_CLEANUP RETURN 이후 13:38:11.043128 최종 전체Actor 관측/13:38:11.047173 반환에서111개, 신규0/초기누락0 확인. 추가destroy/tick/sleep 없이 기존 lifecycle 진행으로 확인했다.
6. settings/weather/view 적용·readback 및 단계E 13:38:11.154917 확인 후 서버 종료. 원본 pending 경고와 최종 판정을 구분한다. 중간 캐시/반영 지연의 내부원인을 이번 근거만으로 확정하지 않는다.

`all_new_actor_cleanup.automatic_destroy=false`는 최종 목록검사 함수가 미확인 Actor를 자동삭제하지 않는다는 의미다. 앞선 검증된 핸들의 단일destroy와 모순되지 않는다. spawn기록의 `cleanup_owner=NOT_ASSUMED` 이후 별도 REGISTERED 이벤트로 소유권이 확정된다. 이번 숫자116을 역사적 Actor116과 동일 객체로 취급하지 않는다.

### 3. 실행 연결 및 검증 범위

재개15 25PASS의 마찰 처리 구현은 AST(코드 구문구조) 동일함을 확인했다. 이번 변경은 `src/autonomy/adapters/scenario_runtime.py`의 approval/same-world 분기 및 `scripts/invoke_m4_scenario_session.ps1`에 새 재개16/정확한Run/독립예산을 연결한 것이다. 공식SR 0.9.16 commit `94ff3b8af752bad2b9d464ad5105868906aa34c0`/XOSC/코어/센서/PI/추론2초/ActorPreparation 변경0. 전체회귀 및 추가워밍업0.

Python 승인검사(새정상/준비미완료/이전Run/잘못된안전범위) 및 PowerShell scope/budget/profile·금지5조건/parse 검사 PASS. 실제 명령은 `resume-16/run-once.ps1`이며 Apply→독립readback→상위session→서버정리→Restore→독립readback을 한 번 수행했다. Apply/Session/Restore와 최상위 프로세스 모두exit0. 실행전 승인·Run·시작영수증은 새로 생성했다.

`result.json`의 `RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP`, server/ports 외부확인대기, generic `normal_frames=29`는 원문보존한다. 29개는 BRAKE_ONLY cycle이며 정상주행이 아니다. 후속 supervisor/Windows 영수증과 최종Actor목록을 결합한 별도 `actual-assessment.json`에서 제한actualPASS를 판정했다. 저장원본 대조 스크립트 exit0; 실제추가실행이 아니다.

센서 PASS는 기존 callback·origin·front readiness와 첫RGB응답 범위다. raw IMU 가속도·Radar 속도 등 모든 물리측정 품질 또는 정상 FOLLOW 인지성능을 검증한 것은 아니다. 추론계측은 각 프로세스 monotonic 차이이며 순수GPU시간으로 해석하지 않는다. 재개12timeout/재개06·08Unreal근본원인은 OPEN으로 남긴다.

### 4. 다음 작업 하나 — 별도 승인 후 정지 선행차 FOLLOW 1회

실행계획만 제안하며 이번에는 가속/추가실행0이다. 동일M4Town02/World·정식Windows준비/원복·단일SRtick·기존센서/Baseline을 유지한다. 요청상한10km/h(기존FOLLOW 추가제한), 초기범퍼gap10±0.5m, 정상접근≥1m, 목표gap3m/최종GT허용2.5~4.5m, GTgap<2m 안전중단, 센서·GT≤0.2m/s 연속1초, lead준비2초/관측18초를 제안한다. 안전감독 개입·센서실패·충돌·정리실패는 정상FOLLOW성공으로 세지 않는다. 새 승인에서 실행예산과 정상제어 허용을 명시해야 하며 이번BRAKE_ONLY승인을 재사용하지 않는다.

### 5. 근거와 보존

- 실제 원본: `results/m4/m4sr-20261013-town02-brake-only-16/`(lifecycle-stages, result, world-before-full-identity, world-restoration, 센서·워커 원본), `m4sr-20261013-town02-brake-only-16-checks/`, `m4sr-20261013-town02-brake-only-16-server/`.
- 승인/실행/정리·원복: `results/analysis/2026-10-12-m4-system-integration/resume-16/`의 approval.json, run-once.log, execution-closed.json, applied/restored-readback.json.
- 분석: actual-assessment.json, assessment-check.log, actual-evidence-sha256.json(새실행127파일), preservation-check.json. 재개15오프라인25PASS 및 새승인경계 검사근거 별도보존.
- V1 원문·과거V2/문서·실행원본/덤프·기존미커밋 보존. 과거06/08/12/14 NOT_PASSED 유지. Git commit/push/Notion0, 정상FOLLOW0/M4미완료/속도제어PAUSED/환경B미확장. 단일 진단 종료 후 추가실행 없음.

---

## 2026-10-13 — M4 재개15: 확인된 마찰 Actor 소유권·단일 정리 오프라인 보완

**예. 공식 ChangeRoadFriction이 현재 시나리오에서 생성한 것으로 확인된 마찰 Actor만 등록하고, 단일 정리 시도를 수행하도록 프로젝트 경계를 수정했다. 기존 차량·센서 소유권과 최종 전체Actor 잔존 검사는 유지했다.** 단, 이번 결론은 **오프라인 대역25 PASS**이고 실제 CARLA 정리 성공은 NOT_RUN이다. 실제 재개14 NOT_PASSED를 유지한다.

### 1. 근거와 수정 파일

재개14 원본 `m4sr-20261013-town02-brake-only-14/lifecycle-stages.jsonl`: 공식 `ChangeRoadFriction.update()`→spawn 반환 Actor116/type static.trigger.friction, World343718626765867280; 생성직후·정리직전 pool112/113; 최종 신규잔존116. `result.json`의 전체Actor정리FAIL과 공식 v0.9.16 commit94ff3b8af752bad2b9d464ad5105868906aa34c0 소스를 대조했다. 과거 재개12 Actor116의 정체는 여전히 UNKNOWN이다.

| 실제 수정 파일/함수 | 변경 |
|---|---|
| `src/autonomy/adapters/scenario_runtime.py`: `PacedWorld.bind_friction_owner` | 검증된 공식 Action 클래스·소스경로, run_id, World ID, 초기Actor ID목록과 현재 세션확인 함수를 결합 |
| 같은 파일: `PacedWorld.spawn_actor`, `_register_friction` | 직접 caller의 code object와 인스턴스 클래스를 공식 update와 대조. spawn 반환 핸들의 ID/type/World와 현재세션/World, 초기Actor 여부, Provider 소유 중복을 검사한 후 별도 보관 |
| 같은 파일: `cleanup_friction_once`, `_friction_record` | 등록핸들만 한 번 처리, 재식별·ALREADY_REMOVED·destroy START/RETURN/FAIL 기록. 로그오류가 핸들 유실이나 정리 중단을 만들지 않으며 전체 오류는 유지 |
| 같은 파일: `runner_type`/`_load_and_wait_for_world`, `cleanup_manager_once`, `execute` | 실제 공식클래스 전달·World 연결에서 owner bind, manager 정리 직전 pool capture 및 정리 시도 후 finally 연결 |
| `tests/test_scenario_resume15.py` | 신규18개 집중검사. CARLA/ML imports·RPC 없이 공식 메서드와 비활성 대역 사용 |

`scenario_lifecycle.py`, 공식 ScenarioRunner, XOSC, Launcher, 센서/모델/Controller/기존 테스트는 수정하지 않았다. CARLA 객체는 Adapter 내부에서만 보관한다. 새 실행승인 ID나 서버 실행 경로는 추가하지 않았다.

### 2. 소유권·정리 순서

1. 기존 실행 진입점의 공식SR commit/dirty 검사, 승인/시나리오/output 연결을 유지한다. 실제 `_load_and_wait_for_world`가 만든 PacedWorld에 공식 Action 타입과 현재 runner 세션/World를 바인딩한다.
2. 이름 문자열만으로 인정하지 않는다. 직접 caller의 `f_code is ChangeRoadFriction.update.__code__`, 실제 인스턴스 클래스 동일성, 클래스모듈/공식소스경로를 확인한다. 현재 runner의 run_id/World와 Actor.get_world().id가 일치해야 한다.
3. 초기부터 존재했던 ID, 기존 등록핸들, Provider pool 소유 ID는 별도 소유로 등록하지 않는다. 다른 경로의 friction은 REGISTRATION_BLOCKED와 진단오류를 남긴다. 정상 Ego/lead/sensor는 대상 자체가 아니다.
4. manager 정리 직전 pool을 기록한다. 공식 manager의 기본 차량·시나리오 정리 **시도가 종료된 후**, `finally`에서 별도 등록핸들을 처리한다. manager가 일반 예외를 내도 기존 실패를 유지하면서 소유핸들 정리를 시도한다. 서버 timeout이면 추가 Actor RPC 없이 실패로 보존한다.
5. 세션/World 일치와 중복소유 여부를 다시 확인한다. `is_alive=false`는 ALREADY_REMOVED로 기록하고 destroy하지 않는다. 나머지는 destroy START→RETURN 또는 FAIL을 기록한다. 모든 처리 시작 전에 한 번만 수행한다는 guard를 설정해 재호출이나 API 실패 후에도 자동으로 destroy를 반복하지 않는다.
6. destroy가 true를 반환해도 최종제거는 `PENDING_WORLD_READBACK`이다. 기존 `restore_world`의 전체 신규Actor 목록 검사와 `finalize_result`를 그대로 사용한다. 신규Actor가 하나라도 남거나 destroy/소유권/기록 오류가 있으면 전체 성공 불가다. World 변경·소유권 불명확한 경우 무리하게 삭제하지 않는다.

정상 SR 경로에서 manager가 먼저 cleanup을 호출하거나, 예외 종료에서 프로젝트 `_cleanup`이 호출하더라도 manager guard와 friction guard가 중복작업을 막는다. 기존 프로젝트센서/워커→SR차량·시나리오→최종World복원 책임은 유지한다. ID116 하드코딩, 모든static삭제, 전체World삭제, 추가tick/sleep, 잔존검사 완화는 없다.

### 3. 변경 전후와 검증

| 사례 | 이전 | 이번 오프라인 확인 |
|---|---|---|
| 공식 직접생성 마찰 Actor | 관측로그만 기록, 별도 owner 없음 | 확인된 실제 반환핸들 등록·정확히1회 destroy |
| 미생성/None/생성예외 | 등록 없음 | 등록·불필요destroy 없음 |
| 동일 cleanup 재호출 | manager 단일호출 | manager/마찰핸들 모두 단일처리 |
| 기존/다른소유/불명Actor | 임의삭제 금지 | 계속 금지, 신규불명객체 잔존 시 FAIL |
| destroy false/예외 | 별도마찰destroy 없음 | 실패 기록·자동재시도 없음·전체PASS 차단 |
| destroy true이나 World잔존 | 전체잔존검사 FAIL | 그대로 FAIL |
| 이미 제거됨 | 명시처리 없음 | ALREADY_REMOVED, destroy0; 최종목록 별도확인 |
| 세션/World/경로 불일치 | 자동소유 없음 | 자동등록/삭제 차단·근거기록 |
| manager 일반예외/timeout | 기존오류 유지 | 일반예외시 finally정리, timeout시 추가RPC차단 |

**최종25 PASS / FAIL0 / ERROR0 / SKIP0 / exit0 = 신규18 + 직접관련7.** Runner load→binding→공식메서드spawn→manager hook→단일destroy까지 대역으로 연결했다. 기존 미확인Actor잔존 판정, World별초기ID비교, 기록실패시핸들보존, worker-before-manager, manager단일정리/timeout 후RPC차단, 기존코어전달 경계도 통과했다. 기존 전체 프로젝트 회귀는 실행하지 않았다.

검사 실행: Windows 기존 `D:/CARLA/client-check/Scripts/python.exe -X utf8 -B -m unittest -v`에 신규 모듈과 관련7개 메서드를 지정했다. PYTHONPATH=src;tests, TEMP/TMP는 이번프로세스의 프로젝트내 resume-15/tmp만 사용했다. 전역환경 변경0.

최초 `tests-first.log`:34개 중 ERROR15(대역 Location의 x/y/z 누락); RuntimeTests 클래스를 직접 import해 기존17개도 수집된 것을 모듈참조로 바꿨다. 대역수정 후 신규17PASS(`tests-second.log`). 연결검사 추가시 `tests-related.log`25개/ERROR4(대역API의 __file__ 누락1, 선택 검사명 오류3)를 수정했다. 기존 기준이나 실제 구현을 완화하지 않고 최종25PASS(`tests-final.log`). 최초 실패로그 모두 보존한다.

### 4. 미검증과 다음 단일 실제 진단 조건

실제 CARLA 서버/Client/RPC/시나리오/추론/UAC/주행은 **모두0/NOT_RUN**이다. 실제 destroy의 반환시간·실제Actor소멸·World잔존0·성공후서버/Windows복원은 이번 코드로 확인하지 못했다. 대역의 제거를 actual PASS로 표현하지 않는다.

새 사용자 실행지시·새Run/승인/예산, 기존 Windows 준비/원복 및 실제사전검사 통과 후 **M4Town02 같은World BRAKE_ONLY 1회**를 검토한다. warmup0/추론2초/기존ActorPreparation·센서·안전조건 그대로, REGISTERED(정확한새ID/type/World)→공식manager cleanup→해당핸들destroy 단1회→독립최종신규Actor0을 확인한다. 미등록/식별불일치/destroy실패/잔존이면 실패를 유지하고 임의 재시도·기준완화하지 않는다. settings/weather/view와 Actor복원·서버exit·Windows원복도 각각 확인해야 한다. 이번에는 승인분기 추가나 실제 실행하지 않았다.

재개14 NOT_PASSED, 정상FOLLOW NOT_RUN/M4미완료, 재개12timeout 및 재개06/08 Unreal근본원인OPEN 유지. V1 원문·V2/보고서 과거바이트·기존미커밋·actual/충돌덤프 보존. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-15/`의 before/runtime-change.diff/검사로그/preservation-check.json. Git commit/push·Notion0.

---

## 2026-10-13 — M4 재개14: 첫 live RGB 성공 / 마찰 Actor 정리 누락 실측 확인

**질문1 — 첫 실제 RGB는 어디까지 진행했고 어디에서 초과됐는가?** 이번에는 요청 수신→RGB 변환→`model.predict()`→CUDA sync→결과 송신→부모 검증까지 모두 성공했다. 기존 2초 안에 반환됐으므로 **초과 단계 없음/timeout 미재현**이다. 재개12의 지연 내부 원인은 여전히 UNKNOWN이고 워밍업 생략의 인과·장애 해결을 선언하지 않는다.

**질문2 — 잔존 Actor의 실제 정체와 누락된 책임은?** 이번 Run의 Actor116은 `static.trigger.friction`이다. 공식 `srunner/scenariomanager/scenarioatomics/atomic_behaviors.py:309`, `ChangeRoadFriction.update()`의 생성호출과 반환116/타입, 관리 pool 미등록, 최종잔존116/타입이 직접 연결됐다. 생성 핸들을 보관·Provider에 등록하지 않아 정리 책임이 빠진 경로다. 이전 Run의 116과 같은 숫자라는 이유로 역사적 정체를 확정하지 않는다.

### 실행과 전체 판정

새 Run **m4sr-20261013-town02-brake-only-14**, 서버시작1/PID15728, BRAKE_ONLY1, warmup0/live추론1, 양의throttle0/정상FOLLOW0/재시도0. **전체 NOT_PASSED**: 실제 runtime `FAILED_OR_INCOMPLETE`/exit1의 오류는 `ALL_NEW_ACTOR_CLEANUP_NOT_PASSED` 하나다. 서버와 Windows 원복은 정상이며 이 실패를 PASS로 덮어쓰지 않는다.

### 첫 RGB 실제 타임라인

시각은 2026-10-13 UTC이며 한국시각은 +9시간이다. parent PID388, worker PID420, session은 위 Run, request1/frame119734(센서119, sim270.476018626s). 공통 ID와 입력 SHA256 `6b34875a661aae80caa9654449c4732ccbe7fb2e74ffbb4dcb27743c8aa23c3a`가 송·수신·응답에 일치한다.

| 단계 | 실제 UTC | 근거/같은 프로세스 내 측정 |
|---|---|---|
| 워커 생성 요청/반환 | 13:02:44.718634 / .726702 | parent 기록, worker420 |
| 모델 import | 13:02:44.988513→52.424179 | worker7.435671s |
| 모델 load | 13:02:53.352828→56.678017 | worker3.325191s; 기존 CUDA준비 포함 |
| 부모 READY | 13:02:56.694891 | 로딩완료/predict0회, 실제센서준비 아님 |
| 실제RGB callback | parent monotonic26.233078620s | frame119734, callback UTC 없음; 부모 요청까지46.676288ms |
| 부모 요청준비/2초 deadline | 13:02:58.884591 / .888507 | deadline은 parent monotonic28.282020758s |
| IPC 쓰기 반환 | 13:02:58.902254 | deadline측정 시작부터15.395249ms |
| 워커 header/payload/요청완료 | 13:02:58.895587 / .903753 / .906217 | 동일 request1/frame/hash |
| 추론 시작 | 13:02:58.908662 | 실제 이번 RGB 입력 |
| RGB 변환 | 13:02:58.911113→.913788 | worker2.674877ms |
| model.predict | 13:02:58.916603→13:03:00.241825 | worker1.325228350s |
| 기존 CUDA synchronize | 13:03:00.244705→.247506 | worker2.800163ms |
| 추론 반환 | 13:03:00.250320 | START→RETURN1.341660489s, 성공 |
| 결과 직렬화·쓰기 완료 | 13:03:00.256629 / .262133 | RESULT request1 |
| 부모 pipe/queue/검증 | 13:03:00.269547 / .271865 / .275514 | 저장 parent_elapsed1.385971495s, 검증로그시 deadline여유0.611351338s |
| 부모 EOF/worker EOF | 13:03:00.419562 / .420469 | 협조적 종료 요청·수신 |
| 부모 wait 반환 | 13:03:01.791792 | worker exit0, kill0/forced=false |

worker 응답에 기록한 elapsed1.344162798s와 단계 START→RETURN1.341660489s는 측정 경계가 조금 다르므로 혼동하지 않는다. 모델 predict 구간이 이번 응답시간의 대부분이지만 GPU kernel만 분리한 시간이 아니다. 단계 로그 비용도 포함한다. **프로세스 사이 monotonic를 직접 빼지 않았다.** READY→부모요청2.189703251s에는 Actor/센서 준비가 들어가며 추론 지연으로 세지 않는다. 과거 재개12의 2초 초과 구간은 당시 세부계측이 없고 이번 미재현이므로 여전히 확정 불가다.

실제 worker RESULT와 4-origin readiness까지 PASS. GNSS117/IMU118/RGB119/Radar120 각2 callback(119733/119734), Radar60/67점 수신. 이는 기존 수신·origin·front producer 계약의 성공이며, 전체 물리 센서값·주행 안전·FOLLOW 성공을 뜻하지 않는다. raw IMU 가속도와 Radar 첫 프레임 속도에 큰 값이 그대로 기록되어 있다. 이번 진단에서 물리적 의미나 원인은 분석·확정하지 않았으며 정상값으로 정정하지 않았다.

### Actor 소유권과 정리

- 초기 Actor111개. Ego112/lead113은 공식SR Provider pool에 등록; 프로젝트 충돌센서114/115와 GNSS/IMU/RGB/Radar117~120은 프로젝트 소유. friction116은 공식SR 직접 spawn으로 생성됐다.
- friction 생성 반환 UTC13:02:57.374088, frame119706/sim269.076018605s, World343718626765867280. 이것은 **spawn 반환 후 관측 snapshot**이며 엔진 내부 정확한 생성시각으로 주장하지 않는다. 호출파일·함수·클래스·반환ID/type은 실제 계측이다. friction 기본1.0은 고정 XOSC/공식 파서의 코드 근거이며 이번 spawn 로그에 attribute readback이 별도로 있지는 않다.
- 생성 직후 pool `[112,113]`; cleanup직전 UTC13:03:00.298512 typed pool도 MKZ2020 두 대뿐. 공식 manager cleanup START13:03:00.301791→RETURN13:03:01.830075, 이후 runner cleanup도 반환했다. 공식 pinned 코드에서 manager→scenario.terminate→Provider cleanup이 연결된다. **개별 ChangeRoadFriction terminate 시각은 별도 기록하지 않아 NOT_RECORDED**다. inherited terminate는 로그만 남기며 별도 핸들 정리를 하지 않는 코드가 확인된다.
- 프로젝트 stop/destroy·worker EOF 종료 완료, SR 차량정리 완료. 중간 차량2/센서6은 `PENDING_FINAL_READBACK`으로 남기고 최종 vehicle/walker/sensor0과 구분한다. 최종 전체112개 중 신규잔존은 **[116:static.trigger.friction]** 한 개다. 자동삭제0이며 전체신규Actor정리FAIL. 개별116 destroy 요청/반환은 **NOT_RUN**이다.
- 따라서 `world_restoration.ok=true`와 기존 `actor_cleanup_status=FINAL_EMPTY`는 settings/weather/view 및 기존 vehicle/walker/sensor 범주를 가리킨다. 새 `all_new_actor_cleanup.status=FAIL`이 전체 판정을 막았으며 **모든 Actor 복원 PASS가 아니다**.

### 안정화·무가속·복원

ActorPreparation frame119706/sim269.076018605→119732/sim270.376018625, **1.30s** 내 READY. 119712부터 두차량3D≤0.2m/s **연속1.00s**; 기준/제한2초 변경0. 기존 명령경계 fullbrake API반환31회, 실제제어 readback29회 모두 throttle0/brake1; 추가 초기 spawn hook brake는 별도경로이며 이31에 합산하지 않는다. normal_frames29는 루프 표본수이고 정상FOLLOW 프레임수가 아니다.

| 확인 | 실제 결과 |
|---|---|
| 초기지도 / World A~E | Carla/Maps/Town02 / 모두343718626765867280 |
| 공급한 SR·프로젝트Client load/reload | 시도0·전달0; 복원load0 |
| 차량 안정화 / 실제센서준비 | PASS / PASS |
| 프로젝트센서·워커 / SR차량 | 최종정리PASS / 최종정리PASS |
| 모든 신규Actor 잔존0 | FAIL: friction116 하나 |
| settings/weather/view RPC readback | PASS, settings/weather 일치, 위치·각오차0, 동일World |
| 서버 종료 | exit0, 강제종료false, supervisor0, runner1/상위1 |
| 충돌/프로세스·포트 | 이번충돌관측없음, Application관련이벤트0/WER덤프0, 관련프로세스·포트0 |
| Windows | Apply1/Restore1 각각exit0, 두규칙 Active/Persistent 원래Any/DeferToUser, 앱WER키없음 독립readback PASS |

이번 정상 서버종료는 재개06/08 Unreal 충돌 근본원인 해결 증명이 아니다. 미니덤프 부재만으로 무충돌을 판정한 것이 아니라 소유 서버exit0/비강제종료와 로그를 함께 사용했다.

### 이번 변경·검사·보존 및 다음 하나

실행 전 `scenario_runtime.py`/`invoke_m4_scenario_session.ps1`에 새승인·Run/예산 바인딩, `PacedWorld.spawn_actor`의 반환후frame/time·pool목록 및 `cleanup_manager_once`의 typed pool기록/기록실패시정리계속, `scenario_detector_process._trace`의 session_id를 최소추가했다. 공식SR/worker모델/코어/센서/2초/PI/안전/ActorPreparation 수정0. 준비복사본은 새Run 영수증만 생성하며 과거 승인/PID/예산 재사용0.

실행 전 관련 unittest5 PASS(exit0), 추가2개 대역PASS, Python·PowerShell 승인/범위/실패차단 검사PASS. 추가대역 최초 호출에서 PYTHONPATH 누락으로 ModuleNotFoundError가 났고 실행환경만 고친 뒤 통과했다(`check-invocation-error.txt` 보존); UAC/실제실험 재시도가 아니다. 실행후 검증은 저장 원본 간 정합성 assertion만 수행했다. 전체회귀0.

다음 작업 하나는 **프로젝트 `src/autonomy/adapters/scenario_runtime.py`의 `PacedWorld.spawn_actor`와 `cleanup_manager_once` 경계에서 이번 공식 ChangeRoadFriction 호출로 생긴 정확한 핸들의 등록·단일 정리 책임을 추가하고 오프라인 확인**하는 것이다. 공식SR 파일 수정, 무차별 static삭제, 숫자116 하드코딩은 피한다. **이번에는 구현하지 않았으며 후속 지시가 필요하다.** RGB timeout은 재현되지 않은 OPEN항목으로 유지하고 warmup조건비교/timeout변경/추가실행0으로 종료한다.

증거: `results/m4/m4sr-20261013-town02-brake-only-14/`의 worker/parent-stages·worker-stages·requests, lifecycle-stages, sensor원본, result/world-restoration, 같은Run-checks/-server. 파생: `results/analysis/2026-10-12-m4-system-integration/resume-14/actual-assessment.json`, `actual-evidence-sha256.json`(127파일), UAC/원복영수증, 실행전검사/보존대조. V1/과거V2/실패원본·덤프/기존미커밋·공식SR pin 보존. 정상FOLLOW NOT_RUN/M4미완료/재개06·08·12 NOT_PASSED/Unreal원인OPEN. Git commit/push·Notion0.

---

## 2026-10-13 — M4 재개13: 첫 RGB timeout·워커 강제 종료·Actor116 오프라인 분석

**첫 RGB 지연 원인 UNKNOWN, 부모의 즉시 워커 kill 경로 CONFIRMED, Actor116의 실제 타입·생성자·정리 책임 UNKNOWN.** 이번은 저장 근거 분석·최소 계측/판정 수정·오프라인 검사만 수행했다. CARLA 서버/Client/RPC/실제 추론/주행/UAC/Windows 설정 변경 0회. 재개12의 제한된 PASS와 전체 NOT_PASSED, 정상 FOLLOW NOT_RUN, M4 미완료, Unreal 충돌 근본 원인 OPEN을 유지한다.

### 1. 최초 RGB timeout: 확인된 경로와 기록 한계

재개12 `worker/cleanup.json`은 `TimeoutError:WORKER_RESPONSE_TIMEOUT`이다. 기존 `_exchange()` 순서상 RGB 전체 write/flush가 반환된 뒤 응답 대기에서 제한을 넘었다. **WRITE_TIMEOUT은 아니지만 IPC 시간이 짧았다는 뜻은 아니다.** 부모가 2초 안에 응답을 확보하지 못했음을 입증하며, 모델 연산 자체가 2초 이상 걸렸다는 측정값은 없다.

`load_backend()`는 가중치 검증, 모델 생성, CUDA 배치/eval, `torch.cuda.synchronize()`, 입력 어댑터 생성 후 READY를 반환한다. 이때 **predict 호출은 0회**다. 따라서 모델 로딩 완료는 확인되지만 첫 실제 추론 준비 완료는 미검증이다. 모델 로딩 미완료라고 표현하지 않는다. 최초 실행의 지연 초기화·전처리·추론·결과 변환/전송 중 어디에 시간이 소요됐는지는 UNKNOWN이다.

| 단계 | 재개12 저장 근거 | 판정/한계 |
|---|---|---|
| 워커 생성 | invocation의 실제 Python/인자, cleanup PID420 | 생성 시각 미기록 |
| 모델 로딩 | stderr 로컬시각 21:09:07, 21:09:09 가중치 메시지 | 단계별 완료시간 미기록; 로그 자체에 시간대 없음 |
| READY | requests.jsonl의 실제 READY·환경·모델 식별값 | UTC/monotonic 미기록; 첫 추론 완료 아님 |
| 첫 RGB callback | 실제 frame118850, sim271.147660930; producer=EGO_INITIALIZING | 아직 추론 요청 아님 |
| 추론 대상 RGB callback | frame118851, sim271.197660930; RGB119, monotonic_ns26741256175 | 실제 저장 관측 |
| 요청 식별·송신 | 첫 detect, warmup0; request ID는 코드상1 | ID1은 코드 재구성값이며 실제 요청 로그에는 없음. 직렬화/송신 시간 미기록 |
| worker 수신·추론 시작/완료·응답 | 21:09:13 모델 미최적화 경고, 성공 RESULT0 | 경고를 GPU 실행 시작·완료 시각으로 취급하지 않음. 수신·연산·응답 단계 시간 UNKNOWN |
| 2초 응답 제한 | 기존 response_timeout_s=2.0; WORKER_RESPONSE_TIMEOUT | 정확한 deadline/kill 시각 미기록 |
| 최초 센서 정리 | COLLISION_STOP:115 STARTED UTC12:09:15.958622, monotonic_ns29040222109 | 위 RGB callback부터 **2.298965934s**; 전체 구간이며 순수 추론시간 아님 |
| 이후 close 재호출 | RESOURCE_CLOSE:ScenarioDetectorProcess UTC12:09:16.035190→.038372; PROJECT_WORKER_CLOSE .122962→.126954 | 이미 closed인 객체의 재호출. 이 구간을 최초 kill 시각으로 해석하지 않음 |

`ScenarioSession.step()`은 `lease.read()`의 실시간 추론 성공 이후에 4-origin readiness gate를 호출한다. frame118851에서 read가 예외를 내므로 최종 gate/readiness는 완료되지 않았다. callback 수신과 센서 준비 성공은 다르다.

### 2. 재개08 대조

| 항목 | 재개08 | 재개12 |
|---|---|---|
| 모델·환경 | RFDETRNano384 FP32 eager, 동일 weights/metadata | READY의 numpy/torch/rfdetr/Python/GPU 문자열까지 동일 |
| 준비 순서 | 워커 준비·저장 RGB warmup 후 시나리오 준비 | 실제 초기 Town02 확인 후 워커 준비, 저장 warmup 없음 |
| warmup | 요청1, 저장 frame5435, 10회 합계 worker3.088666s / 왕복3.111691s | NOT_RUN |
| 첫 live | 요청2, frame55118, worker37.663910ms / 왕복66.812812ms | 코드상 요청1, frame118851, 2초 응답 timeout |
| 정상 종료 | EOF 종료, exit0/forced=false | 부모 kill, exit-9/forced=true |

warmup 10회 **합계**만 있으며 첫 회차 시간은 없다. 성공한 이후37.66ms를 첫 회차에 적용하거나 10회 합계를 첫 회차 지연으로 대체하지 않는다. warmup 생략에 따른 최초 실행 비용은 가능한 가설이나 비교 두 건만으로 인과관계를 확정할 수 없다. 초기 지도/준비 순서도 다르다. **warmup 복구·timeout 연장·FP16/모델 최적화는 이번에 하지 않았다.**

### 3. exit-9: 확인된 부모 종료 정책

기존 `_exchange()`가 timeout을 failure로 고정하고 `close()`를 호출한다. `close()`는 failure가 있고 워커가 살아 있으면 **stdin EOF보다 먼저 process.kill()** 한다. 당시 forced=true/-9와 정확히 일치한다. 취소 메시지/협조적 종료 요청/유예 대기는 이 분기에서 수행되지 않았다. 이후3초 wait는 이미 kill한 프로세스 회수용이다. 워커가 종료 요청을 거부했거나 CUDA가 영구 정지했다는 증거가 아니다.

정상 close는 stdin EOF→최대3초 wait, 종료하지 않으면 kill→최대3초 회수다. 이 정책과 failure 즉시 kill은 그대로 유지했다. live 실패 반환 경로에 새 유예 대기를 넣으면 바깥 emergency_stop 전달까지 늦출 수 있으므로 이번에 협조적 재시도를 추가하지 않았다. 종료 요청 방식·대기 제한·kill 이유·실제 반환코드를 새 로그로 구분한다. **강제 종료는 정상 정리 PASS가 아니다.**

### 4. Actor116: 실제 식별과 공식 코드 문제를 분리

재개12 최초 전체 Actor111개(ID1–111), 최종 전체목록에 새 ID116만 잔존했다. 중간/최종 readback에는 ID만 있고 type/생성 stack/등록 소유권 기록이 없다. vehicle/walker/sensor 최종0이지만 모든 신규 Actor0은 FAIL이다. **116의 실제 타입·생성자·정리 책임은 UNKNOWN**을 유지한다. 다른 run의 동일 숫자는 사용하지 않았다.

공식 SR commit `94ff3b8af752bad2b9d464ad5105868906aa34c0`에서 다음은 CONFIRMED다.

- 이 XOSC에는 EnvironmentAction/RoadCondition이 없다. 그래도 `OpenScenario._create_environment_behavior()`가 `ChangeRoadFriction`을 만들며 `OpenScenarioParser.get_friction_from_env_action()`은 기본값1.0을 반환한다.
- `ChangeRoadFriction.update()`는 `World.spawn_actor(static.trigger.friction, …)`를 직접 호출하고 반환 핸들을 보관하거나 Provider pool에 등록하지 않는다. 액션 자체에 teardown이 없고 부모 `AtomicBehavior.terminate()`는 로그만 남긴다.
- `ScenarioManager.cleanup()`→`scenario.terminate()`→`CarlaDataProvider.cleanup()`에서 Provider는 `_carla_actor_pool`의 Actor만 destroy batch에 넣는다. BasicScenario의 other_actors 정리와 Runner의 Ego 정리도 이 마찰 Actor를 직접 소유하지 않는다.
- 해당 공식 update 메서드를 **CARLA 없는 대역**에서 실행하면 마찰 Actor를 하나 만들지만 pool은 빈 상태다. 코드상 정리 등록 누락은 확인됐다. 하지만 역사적116과의 직접 대응은 **LIKELY 가설**이다.

따라서 이번에는 자동 destroy를 추가하지 않았다. 다음 계측에서 실제 생성 호출부/반환 ID/타입이 일치하면, 공식 파일을 바꾸지 않는 프로젝트 실행 경계에서 **그 호출로 생성된 핸들만 등록해 한 번 정리**하는 후속 변경을 검토한다. 이번에는 미확인 ID116 삭제나 모든 static.* 삭제를 하지 않는다.

### 5. 최소 변경

| 파일·함수 | 변경 |
|---|---|
| `src/autonomy/adapters/scenario_detector_process.py`: `read_request`, `__init__`, `_exchange`, `_read_responses`, `close` | 별도 parent-stages 기록: 생성, 요청 origin/ID/hash, 직렬화/쓰기, 원래2초 deadline, 응답 pipe/queue, 검증, 실패, EOF/wait/kill/회수. failure 즉시 kill 및 정상3초 대기 불변 |
| `scripts/scenario_detector_worker.py`: `main`, `load_backend` | 별도 worker-stages 기록: import/load/READY, 헤더·payload, RGB 변환, predict/기존 CUDA sync, 추론·직렬화·응답. READY에 MODEL_LOADED_FIRST_INFERENCE_NOT_RUN/실제 readiness 미검증 명시 |
| `src/autonomy/adapters/scenario_lifecycle.py`: `LifecycleJournal`, `actor_removal_readback`, `restore_world` | 기존 기록기 재사용, IPC 기록은 flush만/기존 lifecycle fsync 유지. 최종 타입 추가, 같은 World 초기 전체ID와 비교한 `all_new_actor_cleanup` 독립 판정. 미확인 객체 자동삭제0 |
| `src/autonomy/adapters/scenario_runtime.py`: `PacedWorld.spawn_actor`, `execute`, `finalize_result` | 실제 spawn 호출 파일/함수/클래스·반환ID/타입 기록. 신규Actor잔존/증거없음이면 전체 성공 차단. settings/weather/view 복원과 전체Actor 정리를 별도 판정 |
| `tests/test_scenario_resume13.py`, 기존 runtime/resume07 테스트 대역 | 신규10검사, 기존 대역에 전체목록 영수증/type_id 제공. 기존 안전·timeout·정리 기준 완화 없음 |

진단 로그는 stdout 프로토콜/응답 큐에 섞지 않는다. UTC/monotonic/PID/request ID로 연결하며 새 GPU 동기화·tick은 추가하지 않았다. 기록 비용은 실제 timeout/왕복 측정 안에 포함되고 기존 숫자와 동일한 측정 비용이라고 주장하지 않는다. flush-only 로그는 OS 장애 시 마지막 행 보존을 보장하지 않는다. 부모 기록 실패가 kill을 막거나 spawn 기록 실패가 반환 핸들을 유실시키지 않도록 처리하며, 기록 실패는 별도 오류로 남겨 전체 성공을 차단한다.

### 6. 검사와 보존

**최종 관련44 PASS / FAIL0 / ERROR0 / SKIP0, exit0**: 신규10 + 기존 관련34. 실제 Windows Python subprocess/pipe와 비활성 대역을 사용한 오프라인 IPC이며 CARLA/RF-DETR 실제 실행이 아니다. 모델 초기화 실패→READY 미발행, READY와 live 구분, warmup이 live origin/readiness를 만들지 않음, 실제2초 timeout 유지, 실패 즉시 kill과 정상 EOF/3초 fallback, 기록장애 시 자원 정리, 공식 friction spawn의 미등록, unknown 자동삭제0/잔존FAIL, 기존 단일정리·무가속·동일World 보호를 확인했다.

첫 실행42검사는 errors18/exit1이었다(서브테스트 및 teardown 오류 포함). 신규 close 기록의 자식 `pid`가 공통 기록의 부모 `pid`와 충돌한 TypeError가 원인이고, 후속 파일 핸들 정리 오류가 동반됐다. cleanup을 별도 하위 객체에 저장하도록 수정 후42 PASS. 이후 기록 IO 오류가 정리를 막지 않는 보호2검사 추가, 관련44 PASS. 최초 로그 `tests-first.log`와 후속 `tests-final.log`, `tests-final-44.log` 모두 보존한다. 기존 actual 실패를 고친 결과로 소급하지 않는다.

파생 근거는 `results/analysis/2026-10-12-m4-system-integration/resume-13/`의 `saved-evidence-analysis.json`, `analyze_saved.py`, before/보존 대조 및 검사 로그다. 재개12 source manifest와 작업 전 관련4소스 SHA가 모두 일치함을 확인해 당시 종료경로 해석에 사용했다. V1/과거V2/기존보고서 원문·실험/덤프·미커밋 유지, official SR 변경0, commit/push/Notion0.

### 7. 다음 단일 진단의 선행조건

새 사용자 지시 전 실제 실행하지 않는다. 새 Run/승인/정식 환경 준비가 필요하며 M4Town02·동일World·BRAKE_ONLY·단일tick·2초응답·기존 센서/ActorPreparation 기준을 유지한다. 먼저 새 부모/워커 단계 로그의 생성·쓰기 가능 여부와 공식SR pin을 확인하고, warmup은 자동 복구하지 않는다. 다음 무가속 진단은 **원인 분리용 계측**이며 장애 해결을 전제한 성공 시험이 아니다.

첫 live frame의 request/deadline→worker predict/응답→parent 수신과, 실제 friction spawn 호출·반환타입/ID→Provider 정리→최종 전체목록을 같은 run에서 연결한다. 미확인 Actor 자동삭제는 계속 차단한다. timeout/잔존/강제종료는 그대로 FAIL이고 FOLLOW를 열지 않는다. 실제 warmup 효과, 최초 CUDA/전처리/추론/IPC 지연 배분, Actor116의 역사적 정체, 새 계측의 실제 오버헤드 및 Unreal 근본원인은 미확정이다.

---

## 2026-10-13 — M4 재개12: 종료코드 수정·동일 Town02 World 복원 PASS / 센서 준비·전체 Actor 정리 미완료

**PowerShell 종료코드 오류는 해결했고 실제 Town02의 동일 World와 차량 안정화·설정 복원·서버 정상 종료를 확인했다. 그러나 센서 준비 실패와 추가 Actor 잔존 때문에 전체 진단은 NOT_PASSED다.** 정상 FOLLOW는 실행하지 않았다.

### 1. 수정·검사 및 실제 준비

실제 실행한 `results/analysis/2026-10-12-m4-system-integration/resume-12/invoke-admin.ps1`의 성공 반환에 명시적 `exit 0`을 추가했다. `EXIT_OBSERVED`가 아니거나 자식 code가 없으면1, 실제 자식 비영 code는 그대로 반환한다. `run-once.ps1`은 이 helper를 별도 `pwsh -NoProfile -File` 프로세스로 실행하고 즉시 `$LASTEXITCODE`를 수집한다. 성공을 임의0으로 바꾸지 않는다. Apply/Restore 결과를 별도 파일에 저장한다.

실제 helper 바이트 복사본에 Start-Process 대역을 주입한 성공Apply/성공Restore/실패7/실패9/승인거부1 검사와, 실제 parent 바이트에 비활성 자식 대역을 연결한 정상/Apply실패차단/Restore실패 전달 검사의 **8사례 PASS**. 실제 UAC·서버·설정 변경 없는 검사다. 새로운 승인 분기 검사도 PASS. 전체 회귀·기존5검사·저장RGB warmup은 반복하지 않았다. `test-exit-contract.ps1`, `exit-contract-tests.json/log`, `check-dispatch.ps1`, `check_dispatch.py` 참조. 과거11 호출 원본은 수정하지 않았다.

`scenario_runtime.py` 및 `scripts/invoke_m4_scenario_session.ps1`은 새 `m4-resume12`·Run `m4sr-20261013-town02-brake-only-12`·독립 예산 선택만 추가했다. 기존 M4Town02 프로필, World 기록/차단, ActorPreparation, 센서, 최종BRAKE_ONLY, Baseline, 공식SR/XOSC, Launcher 기본값, 렌더링과 임계값은 변경하지 않았다.

UAC는 정식 RunAs로 Apply1회/Restore1회, 각각 exit0. 실제 준비·원복 모두 독립 readback PASS. 상위 execution-closed의 ApplyExit0/RestoreExit0이 확인돼 반환 오류가 실제 경로에서도 해소됐다. RuntimeExit1/SessionExit1은 아래 센서 준비 실패의 정상 전달이며 숨기지 않았다.

### 2. 실제 World 동일성

서버PID24488, 생성 UTC12:04:39.0821813, client/server0.9.16. 새 run별 `M4-Engine.ini`를 명시 전달했다. 실제 최초 RPC 지도는 **Carla/Maps/Town02**다. 설치 DefaultEngine.ini는 수정하지 않았다.

| 단계 | World ID | frame | simulation time(s) |
|---|---|---:|---:|
| A 최초RPC | 10247883297819353136 | 113907 | 256.421257306 |
| B 공식SR초기화 | 동일 | 118818 | 269.547660906 |
| C Ego·lead 생성 | 동일 | 118822 | 269.747660909 |
| D 정리 후 | 동일 | 118870 | 271.347587533 |
| E 설정복원 후 | 동일 | 118930 | 271.509422630 |

**동일 World PASS.** 공급한 SR/프로젝트 Client의 load_world/reload_world/generate_opendrive_world 시도0·전달0, 복원map_load_calls0. 엔진 내부 호출 전체 감청은 아니며 A~E 실제 서버World ID와 함께 판단한다. 초기와 최종map은 Town02, Legacy fallback0. 공식SR의 초기 batch/tick과 manager의 단일tick 경계를 유지했고 추가tick/sleep/teleport로 성공을 만들지 않았다. 초기 비동기 World라 A~B의 많은frame을 dt0.05 구간으로 해석하지 않는다.

### 3. 무가속 준비·센서 결과

- Ego112/lead113. ActorPreparation frame118823→118849, **1.300000019s**, stable118829→118849 **1.000000015s**. 마지막 3D속도 Ego0.00225317/lead0.00408615m/s, 두 차량 수평변위0. 기존 제한2s·0.2m/s·1s 기준 PASS.
- 실제 GNSS117/IMU118/RGB119/Radar120 각각 **2 callback**, frame118850/118851 및 simulation timestamp/source SENSOR 기록. GNSS/IMU collector missing/duplicate/out_of_order/callback_error0. Radar 실제 반사점60/67개, 실제RGB2장 원본 압축보존. callback수신 PASS는 인지·센서계약 전체PASS와 다르다.
- 첫 실제RGB 추론에서 **DETECTOR:BACKEND_TIMEOUT**, 기존 응답제한2.0s. 성공 RESULT0, sensor-readiness 최종영수증 없음/4-origin 최종gate NOT_VERIFIED. 워커READY는 모델생성 완료이며 실제추론 완료가 아니다. 저장RGB warmup0. 반환된 성공 지연값이 없으므로 실제 추론 완료시간은 미측정이다. 워밍업 생략/첫실행 초기화 영향은 가설이며, 이를 확정 원인으로 삼거나 timeout을 늘리지 않았다.
- 2번째 raw IMU에는 큰 가속도값도 기록돼 있으므로 수신 사실만으로 수치의 물리적 정상성을 주장하지 않는다. 원본은 보존하고 이번에는 센서 기준 변경·추가분석시험을 하지 않았다.
- 최종 경계 fullbrake31회 API반환 + 생성시fullbrake1회, 실제제어 readback28회 모두 throttle0/brake1. 정상센서코어 호출0/양의throttle0. 이것은 정상 FOLLOW 성공이 아니다.

### 4. 정리·복원·서버 종료의 독립 판정

**프로젝트 소유 4센서 및 충돌센서2개 정리 오류0**, 공식SR 차량112/113도 최종없음. 즉시 SR cleanup readback에서 차량2/센서6 및 Ego is_alive=true가 있어 PENDING_FINAL_READBACK으로 보존했다. 이후 frame118880–118885 최종조회에서 vehicle/walker/sensor는 각각0이다. 명시적으로 소유한8개 Actor는 모두 제거됐다. 추가destroy/tick 또는 중복 정리로 결과를 바꾸지 않았다(기록된 START 단계 중복0).

그러나 초기 ActorID 목록과 최종 전체ID를 비교하면 **새 ID116 하나가 남았다. 전체 신규Actor잔존0은 FAIL**이다. 최종목록에는 type_id가 없어 타입·소유권은 NOT_RECORDED. 공식 `srunner/scenariomanager/scenarioatomics/atomic_behaviors.py:ChangeRoadFriction.update`는 static.trigger.friction을 World.spawn_actor로 직접 생성하며 이 시나리오 환경 초기화에 연결돼 있으나, 이번 ID116과의 직접 대응은 아직 가설이다. raw result의 remaining_actors[]는 세 범주만 확인한 값이며 전체Actor0으로 해석하지 않는다.

인지 워커PID420은 timeout 이후 기존 종료경로로 **forced_kill=true/exit-9/alive=false**. 프로세스가 남지는 않았지만 정상 워커 정리는 FAIL이다. 서버 프로세스의 정상 종료와 구분한다.

**World settings/weather/view readback PASS**: synchronous_mode=false, fixed_delta_seconds=null 등 기존 비교값 일치, weather 일치, spectator 위치오차0m/각도오차0도, 같은World/지도 및 RPC 응답 유지. 서버 종료 전 확인했다. raw `world-restoration.json`은 기존 비교 기준에서 RESTORE_VERIFIED이며 그대로 보존한다. 추가ID116 때문에 전체 환경Actor 상태까지 완전히 복원됐다는 주장은 NOT_VERIFIED로 별도 제한한다.

서버 **exit0**, supervisor exit0, WM_CLOSE 정상 경로, 프로세스·포트0. 이번 서버충돌 관측없음/관련Windows오류 이벤트0/WERdump0. 워커-9를 서버충돌로 해석하지 않는다. 한 번의 정상종료는 재개06/08의 Unreal 근본원인 해결을 입증하지 않는다.

Windows Apply UTC12:03:57.868→12:04:32.024, Restore12:09:20.345→12:10:08.560, 모두0. 독립 readback에서 두규칙의 PersistentStore/ActiveStore 원래 Any/DeferToUser 및 전체필드 일치, 앱별WER키제거 PASS. 새 덤프폴더·쓰기확인 파일 보존. 새설치/전역보안우회/자동재시도0.

### 5. 결과와 다음 하나

전체 **NOT_PASSED**: 센서readiness FAIL, 워커 정상정리FAIL, 전체신규Actor0 FAIL. 초기Town02/동일World/Actor안정화/명시소유차량·센서제거/settings-weather-view복원/서버정상종료/Windows원복은 각각 제한된PASS. 정상FOLLOW NOT_RUN/M4미완료, 재개06/08 NOT_PASSED/Unreal 원인OPEN, 속도제어PAUSED/C1~C3FAIL/C4actual미검증·환경B차단·기존DDSPASS 유지.

다음 하나는 **저장로그를 이용한 첫 실제RGB timeout 및 추가Actor116 생성·정리 소유권의 오프라인 점검**이다. 모델 변경·센서timeout 완화·자동워밍업 추가·서버재시작은 이번에 하지 않는다. 이번 실행예산은 종료됐다.

raw `results/m4/m4sr-20261013-town02-brake-only-12/` 및 -checks/-server. 파생 `results/analysis/2026-10-12-m4-system-integration/resume-12/actual-assessment.json`(원본판정을 덮어쓰지 않음), `actual-source-evidence-hashes.json` 124파일, 종료코드검사·실제invocation·Windows영수증·독립readback·보존대조. V1 519340bytes/SHA256 fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, 기존미커밋·과거V2·actual/덤프 보존. commit/push/Notion0.

---

## 2026-10-13 — M4 재개11: UAC Apply·Restore PASS / 실행 보조 종료코드 전달 오류 / CARLA NOT_RUN

**UAC Apply 승인은 통과했다. 그러나 실제 초기 Town02에서 동일 World 유지·Actor 정리·설정 복원·서버 정상 종료까지 확인하지 못했다. CARLA 진단 전체 NOT_RUN이다.**

### 1. 이번 실행과 독립 판정

새 Run `m4sr-20261013-town02-brake-only-11`, 새 승인 `m4-resume11`. 현재 사용자 지시의 범위 요약을 별도 기록하고, 기존 helper 구현만 재사용했다. 과거 승인 파일·영수증·PID·예산은 사용하지 않았다. 사용자 요청 문구를 알린 직후 정식 RunAs/UAC를1회 호출했고 추가 채팅 준비 답변을 요구하지 않았다.

| 항목 | 실제 근거 / 판정 |
|---|---|
| UAC Apply | 20:50:54 KST 요청 → 20:51:14 완료, EXIT_OBSERVED/exit0, PASS |
| 준비 설정 | 기존2규칙 Block·승인주소/포트, 앱별WER 적용 및 내부 readback PASS; 상위 독립 적용검사 진입 전 오류 |
| 상위 실행 | exit1, `$LASTEXITCODE` 미정의 StrictMode 오류 |
| 서버 시작 / Client·RPC | 0회 / 0회 |
| 초기 실제 지도 / A~E World ID | NOT_RUN / 모두 미측정 |
| load_world/reload_world | 호출0: Runtime 미진입이며 동일 World 검증이 아님 |
| ActorPreparation / 실제 GNSS·IMU·RGB·Radar / RF-DETR | 모두 NOT_RUN |
| 양의 throttle / 정상 FOLLOW | 0회 / NOT_RUN |
| 중간 Actor 경고 / 최종 Actor 수 | NOT_RUN / 미측정 |
| World settings/weather/view 복원 비교 | NOT_RUN |
| 서버 정상 종료 / exit code / 이번 충돌 | NOT_RUN / 없음 / 서버 미실행 |
| UAC Restore | 20:51:14 요청 → 20:51:30 완료, EXIT_OBSERVED/exit0, PASS |
| Windows 독립 원복 확인 | 20:52:20 KST PASS, 방화벽 양 저장소·WER 확인 |
| 사후 CARLA 프로세스·관련TCP/UDP 포트 | 모두0; World 복원 성공 근거로 사용하지 않음 |
| 다음 정상 FOLLOW 준비 | NOT_READY: 동일 World 무가속 actual 진단 필요 |

시간은 2026-10-13 KST이며 원본에는 UTC가 있다. Apply1/Restore1 외 UAC 재요청0, 서버 자동재시도0. `diagnostics-settings/applied.json`과 관리자 `admin-apply-result.json`에 실제 적용 성공이 있고, `restored.json`/`admin-restore-result.json` 및 별도 `restored-readback.json`이 원복 성공을 입증한다. 새 실행 폴더·최종 approval·서버 예산 파일 없음. 이번 새 덤프폴더 `D:/CARLA/diagnostics/dumps/m4sr-20261013-town02-brake-only-11`의 쓰기확인 파일은 유지한다.

### 2. 실제 오류 원인과 최소 조치

원인 확인: 재사용한 `invoke-admin.ps1`은 관리자 자식의 `ExitCode=0`을 JSON에 저장했지만 성공 경로에서 명시적으로 `exit 0` 하지 않고 반환한다. `run-once.ps1`은 StrictMode 상태에서 이를 호출한 직후 `$applyExit=$LASTEXITCODE`를 수행한다. `Start-Process` 자식의 종료코드는 `$p.ExitCode`에 있으며 부모 PowerShell의 `$LASTEXITCODE`를 자동 설정하지 않는다. 새 프로세스에서 그 변수가 없으므로 서버 진입 전에 예외가 발생했다. finally에서 실제 Restore는 성공했지만 같은 읽기 오류가 반복되어 상위 RestoreExit도 null로 남았다. 이는 원복 실패가 아니며 원본 null 값은 수정하지 않았다.

작은 별도 PowerShell 성공 반환 대역으로 **원본 오류 재현 PASS / 명시적 exit0 추가 시 성공 전달 PASS**를 확인했다. UAC·서버·시스템 변경 없는 격리 검사이며 새 CARLA 검증이 아니다. 원본 실행 helper와 run-once는 그대로 보존했다. 다음 실행 helper의 마지막 성공 경로에 `exit 0` 한 줄을 추가하는 것이 최소 수정안이다. 이번 실제 예산을 재개하거나 Apply를 재요청하지 않았다. `reproduce_exit_contract.ps1`, `exit-fixture/`, `exit-contract-reproduction.log` 참조.

이번 source 변경은 새 승인 식별값 연결뿐이다: `scenario_runtime.py`의 validate_approval 및 기존 same-world 경로에 `m4-resume11`/새 Run을 연결했고, `invoke_m4_scenario_session.ps1`에 새 정확한 scope/Run 검사 및 resume-11 독립 예산을 연결했다. 지도변경 차단·World 기록·BRAKE_ONLY·ActorPreparation·센서·Baseline/PI·Launcher 기본값·수치/판정은 불변이다. 변경한 승인 분기만 Python 및 PowerShell로 검사하고(준비미완료/이전Run/Legacy/FOLLOW/예산증대/양의throttle 거부), 구문 검사 PASS. 재개10의 관련5PASS와 재개09 검사 근거를 재사용했으며 전체 회귀와 저장RGB 워밍업0.

실제 orchestration은 `resume-11/run-once.ps1` 1회/exit1, UAC child는 기존 `scripts/prepare_m4_diagnostics.ps1 -Action Apply` 및 `-Action Restore`(새 RecordDirectory/Run/ApprovalId, `-UserApproved`) 각각1회/exit0. 사후 독립 명령은 `resume-11/readback.ps1 -Mode Restored`와 OS 읽기 조회이며 exit0. 새 실제 실행 호출은 하지 않았다.

### 3. 보존·현재 상태·다음 작업

재개10에서 사용자가 직접 취소했거나 권한창이 표시되지 않았다고 단정하지 않는다. OS 오류 문구만 확인됐으며 사용자가 창을 놓쳤을 가능성도 미확정이다. 이번에는 실제 관리자 작업이 수행됐으므로 UAC 통과가 확인됐지만 모든 원격접속/UAC 방식의 호환성을 확인한 것은 아니다.

기존 재개06/08 NOT_PASSED·World복원 NOT_VERIFIED, Unreal 유발원인 OPEN 유지. 정상 FOLLOW NOT_RUN, M4전체 미완료, 기존 DDS PASS·속도제어 PAUSED·C1~C3 FAIL/C4actual미검증·환경B 실행차단 유지. 새 서버 충돌·Radar 기능 실패로 해석하지 않는다.

V1 519340bytes/SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94`, Git HEAD `1a41596742b8e3f911b3768eb3d0894581fc3fce` 및 기존 미커밋·과거 실제 원본/덤프를 보존한다. V2/상태/보고서 상단 추가, 개발일지 누적. commit/push/Notion0. 다음 하나는 **검증한 성공 반환 수정을 다음 helper에 적용하고, 새 승인·기록으로 같은 무가속 M4Town02 진단**이다. 이번에는 추가 실행 없이 종료한다.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-11/`: `run-once.log`, `execution-closed.json`, `admin-apply-result.json`, `admin-restore-result.json`, `diagnostics-settings/`, `restored-readback.json`, `os-after-restore.json`, `preparation-assessment.json`, 승인분기 검사·exit 대역 재현 로그, `preservation-check.json`. assessment는 파생 판정이며 존재하지 않는 CARLA result.json을 만들지 않았다.

---

## 2026-10-13 — M4 재개10: UAC 취소로 실제 진단 NOT_RUN

**실제 초기 Town02에서 동일 World 유지·무가속 센서 준비·Actor 정리·설정 복원·서버 종료까지 확인하지 못했다. 전체 actual NOT_RUN이며, 준비 단계 UAC 취소로 중단했다.**

### 실행 경과와 판정

새 계획 Run ID는 `m4sr-20261013-town02-brake-only-10`이다. 재개10 현재 승인문을 별도 보존했고 이전 승인·예산·영수증은 재사용하지 않았다. 2026-10-13 20:32:30 KST(11:32:30Z) 정식 UAC Apply 요청을 했지만 20:34:32 KST에 OS가 `사용자가 작업을 취소했습니다`를 반환했다. 관리자 프로세스 PID/exitcode는 없으며 helper와 상위 orchestration은 exit1이다. CARLA 서버 종료코드와 혼동하지 않는다. 자동 승인 심사 거절이 아니라 Windows UAC/프로세스 시작 오류다. 재요청·우회·서버 시작 없이 종료했다.

| 요구 항목 | 이번 결과 |
|---|---|
| 실제 초기 Town02 / World ID | NOT_RUN / 값 없음 |
| A 최초RPC, B SR초기화, C Actor생성, D 정리, E 복원 ID | 전부 NOT_RUN |
| 지도 load/reload API | 실행0, Runtime 미진입; 동일 World 증거가 아님 |
| ActorPreparation / GNSS·IMU·RGB·Radar / live RF-DETR | 전부 NOT_RUN |
| 정상 FOLLOW / 양의 throttle | 시도0 / 적용0; BRAKE_ONLY actual 검증 아님 |
| 중간 잔존 경고 / 최종 Actor 수 | NOT_RUN / 미측정(0으로 대체하지 않음) |
| 초기 settings/weather/view 복원·비교 | NOT_RUN |
| CARLA 서버 시작 / 정상 종료 / 종료코드 | 0회 / NOT_RUN / 없음 |
| Windows 준비 설정 적용 | FAIL: UAC_OR_LAUNCH_FAILED |
| Windows 기존 상태 유지 | 독립 readback PASS |
| Windows 원복 호출 | NOT_RUN: 적용된 변경 없음 |
| 다음 정상 FOLLOW 준비 가능 여부 | NOT_READY: 실제 동일 World 진단 필요 |

20:37:02 KST 읽기 확인에서 방화벽 두 규칙이 PersistentStore와 ActiveStore 모두 사전 값과 일치했다(주소·포트 Any, EdgeTraversalPolicy DeferToUser 및 다른 필드 포함). WER app key·새 덤프폴더 없음, CARLA/CrashReport 프로세스와 관련 TCP/UDP 포트0. 준비 백업·설정 영수증·최종 approval·실행 예산 및 이번 runtime/checks/server 폴더가 생성되지 않았다. `approval-pending-diagnostics.json`은 diagnostics_ready=false인 계획으로 유지한다. Windows 설정 원복 성공이나 차량 정리 성공으로 승격하지 않는다. 기존 WSL은 주소 확인을 위해 기동했지만 CARLA Client나 서버를 실행하지 않았으며 다른 WSL 작업을 끄지 않았다.

### 실행 전 최소 보완과 핵심 검사

- `scenario_lifecycle.py`: `record_world_boundary`가 실제 서버 World.id, 지도, frame, simulation timestamp를 A~E에 기록·검사한다. `SameWorldClient`가 전달된 공식 SR/프로젝트 Client의 load_world/reload_world/generate_opendrive_world 시도를 저장하고 API 전달 전에 차단한다. 엔진 내부 호출 전체를 감청한다는 뜻은 아니며 실제 경계 ID를 함께 확인해야 한다. `restore_world`는 D/E 비교가 있어야 성공한다.
- `scenario_runtime.py`: 새 `m4-resume10` 승인·명시 M4Town02·BRAKE_ONLY만 허용. A 최초조회 후 Town02/ID gate를 통과해야 워커·시나리오로 진행. 공식 SR 초기화·Ego/lead 생성 후 B/C 기록. 이번 승인에서 금지된 저장 RGB 워밍업은 생략하고 실제 센서 경로는 그대로 둔다.
- `invoke_m4_scenario_session.ps1`: 새 Run/승인과 서버1회 예산을 별도 연결. Legacy 자동 전환·정상 FOLLOW·추가 재시도 없음.
- `tests/test_scenario_resume10.py`: 새4검사 + 기존 최종 BRAKE_ONLY 경계1검사 **5PASS, FAIL0/ERROR0, exit0**. 전체 회귀는 반복하지 않았다. PowerShell 구문과 실제 승인 분기 추출 검사도 PASS. 재개09의 Python17/PS13+26은 기존 근거로 재사용했으며 이번 새 실행 수에 합산하지 않는다.

실제 오프라인 명령: `D:/CARLA/client-check/Scripts/python.exe -X utf8 -B -m unittest -v test_scenario_resume10 test_scenario_resume08.BrakeOnlyTests.test_final_boundary_forces_brake_and_rejects_ready_or_other_writer` (`PYTHONPATH=src;tests`, 임시 경로는 이번 evidence/temp). 실제 준비 명령은 `resume-10/run-once.ps1` → `invoke-admin.ps1 -Action Apply`; UAC 취소 후 supervisor를 호출하지 않았다. 사후 `check-unchanged.ps1`은 읽기 전용이며 exit0. 작은 준비 스크립트는 이번 evidence에 저장했다. 실행 조건/코어/PI/센서/안정화/평가기준은 변경하지 않았다.

### 보존과 다음 경계

이 결과는 새 CARLA 충돌이나 Radar/센서 성능 실패가 아니다. 초기 Town02 적용·World 동일성·충돌 회피 효과는 여전히 NOT_VERIFIED, 재개06/08의 NOT_PASSED와 Unreal 근본원인 OPEN은 그대로다. 정상 FOLLOW NOT_RUN/M4 미완료, DDS 기존 PASS, 속도제어 PAUSED/C1~C3 FAIL/C4 actual 미검증, 환경B CLEAR/EXECUTE NOT_READY 유지.

V1 519340bytes/SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94` 보존. V2·보고서·상태 문서는 기존 바이트를 뒤에 그대로 두고 최신 구간만 추가, 개발일지·결정은 누적. Git HEAD `1a41596742b8e3f911b3768eb3d0894581fc3fce` 및 기존 미커밋/actual·crash 원본 보존(대조는 preservation-check.json). commit/push/Notion/추가실행0.

권한창 취소 이후 자동 재요청하지 않는다. 다음 사용자 재개 지시가 있을 때 새 Run ID/영수증/예산과 정식 UAC로 같은 무가속 진단을 수행하고 A~E·최종Actor0·설정복원·서버종료를 확인해야 한다. 이번 미실행 결과로 정상 FOLLOW를 허용하지 않는다.

근거 폴더: `results/analysis/2026-10-12-m4-system-integration/resume-10/`. `admin-apply-result.json`과 `run-once.log`는 OS 오류 원문, `execution-closed.json`은 ApplyExit1/SessionExit null, `post-cancel-readback.json`은 독립 상태 확인, `preparation-assessment.json`은 이 근거의 파생 판정이다. 존재하지 않는 runtime result.json을 만들지 않았다.

---

## 2026-10-13 — M4 재개09: Town02 초기 실행 구조 준비 / native 충돌 원인 OPEN

**권고는 A안: 실제 초기 Town02 → 같은 World에서 공식 ScenarioRunner → Actor·센서 정리 → 지도 재로딩 없이 초기 설정·날씨·시점 복원이다.** 복원 요구를 유지하면서 두 번의 지도 전환을 제거하는 구조다. M4 명시 선택 설정과 엄격한 초기 지도/World ID 검사까지 구현했다. 초기 Town02 적용과 crash 회피 효과는 **NOT_RUN / NOT_VERIFIED**, Unreal 근본 원인은 **OPEN**이다. 이번 서버·Client/RPC·World/Actor·추론·tick·UAC·시스템변경·실주행 0. 새로운 실제 실행 승인이나 영수증을 생성하지 않았다.

### 1. 두 충돌의 공통점·차이

| 원본 | 재개06 | 재개08 |
|---|---|---|
| Run | m4sr-20261012-stopped-lead-06 | m4sr-20261013-brake-only-08 |
| CrashGUID suffix | 8102DD4F46C03CE35B9E64981CEA4468_0000 | 27A4880443DC2E1100E73EB5D366F448_0000 |
| PID / TID | 15136 / 16828 | 22756 / 24304 |
| 예외 / 읽기 주소 | 0xC0000005 / 0x1000002e0 | 0xC0000005 / 0xffffffffffffffff |
| dump header UTC(초 해상도) | 2026-10-12 14:28:39 | 2026-10-13 10:39:17 |
| Client / 서버 종료 | 134 / 3; timeout 원문 있음 | 139 / 3; timeout 원문 없음 |
| 최종 Actor / 복원 단계 | 최종 readback·단계 journal 없음 | 최종 vehicle/walker/sensor 0; LOAD_INITIAL_MAP START 뒤 RETURN/FAIL 없음 |

공통 PDB GUID `4d1d5fa3-51de-469f-99b3-cddee0ccb5dd`, Age1, 모듈 offset `0x2331d26`, 기존 일치 PDB 해석 `FLandscapeRenderSystem::FGetSectionLODBiasesTask::AnyThreadTask+0x76`. Unreal 보고 PCallStack의 exe 오프셋 7개도 동일: `2331d26 → 233c69c → 1071353 → 1072028 → 107501c → 120e07b → 120bce1`. 예외 스레드는 양쪽 `TaskGraphThreadNP 4`. RenderThread1에 Landscape BeginRenderView, PersistentView UniformBuffer, RenderPrePass/Render_CARLA 경로가 공통이다. 이미 해석된 주소만 재사용했고 새 심볼/도구 설치·전체 덤프 재분석은 하지 않았다.

동일 충돌 위치는 확인됐지만 **동일 근본 원인이나 Python load_world의 직접 메모리 손상은 입증되지 않았다.** 재개06에는 정확한 실패 호출 journal이 없으므로 재개08과 동일 호출에서 충돌했다고 소급 확정하지 않는다. 렌더 작업과 지도 전환 중 참조 수명 경합은 가설이며 GPU/메모리 부족·Actor 정리의 직접 원인설 역시 미확정이다. 파생 비교: `results/analysis/2026-10-12-m4-system-integration/resume-09/crash-comparison.json`.

### 2. 실제 코드와 지도·tick 소유권

현재 원본의 순서는 Launcher positional Town02 요청(실제 초기 Town10HD_Opt) → runtime 초기 상태 저장 → 공식 `OpenScenarioConfiguration._set_carla_town`의 Town02 로딩 → `ScenarioRunner._load_and_wait_for_world(reloadWorld=False)` → 시나리오 → 정리 → runtime `restore_world`의 초기 Town10HD_Opt 로딩이다. 재개08 마지막 로딩 호출은 시작만 남았다.

공식 ScenarioRunner v0.9.16 commit `94ff3b8af752bad2b9d464ad5105868906aa34c0`에서 `_set_carla_town`은 실제 map basename이 Town02이면 load_world를 호출하지 않는다. `_load_and_wait_for_world`의 무조건 로딩은 reloadWorld=True일 때만이며 이 프로젝트는 False다. 동일 지도 분기의 공식 메서드를 AST로 그대로 추출해 대역에서 호출하여 load/tick 없는 분기도 검사했다. 공식 소스 수정 0. [공식 OSC 코드](https://github.com/carla-simulator/scenario_runner/blob/94ff3b8af752bad2b9d464ad5105868906aa34c0/srunner/scenarioconfigs/openscenario_configuration.py), [공식 Runner](https://github.com/carla-simulator/scenario_runner/blob/94ff3b8af752bad2b9d464ad5105868906aa34c0/scenario_runner.py).

ScenarioRunner가 시나리오 tick/차량을 소유하고 프로젝트가 센서·워커를 소유한다. runtime은 별도로 초기 World 값 저장과 최종 복원을 소유한다. Windows 상위 도구는 서버/OS 설정 정리를 소유한다. 새 tick·sleep·destroy·복원 소유자를 추가하지 않았다. CARLA `LoadEpisode`는 새 episode ID 수신을 기다리고 동기 모드에서 내부 tick cue도 사용할 수 있으나, 이를 렌더 TaskGraph 완전 종료 보장으로 해석할 수 없다. 외부 tick은 추가하지 않는다. [CARLA0.9.16 구현](https://github.com/carla-simulator/carla/blob/0.9.16/LibCarla/source/carla/client/detail/Simulator.cpp#L79).

### 3. A/B/C 비교와 채택 범위

| 안 | 판단 | 위험·계약 |
|---|---|---|
| A: 처음부터 Town02 | **다음 단일 진단 구조로 채택·오프라인 준비** | 실제 초기 지도·동일 episode 확인이 선행. 설정이 무시되면 시나리오 차단. crash 해결 미확정 |
| B: 두 번 지도 전환 유지 | Legacy 경로 보존, 우선 시험안으로 비권고 | Provider 단일 정리·fresh World 재취득은 유지/강화. Python에서 신뢰할 render fence를 찾지 못했으며 sleep/tick 증가는 근거 없음 |
| C: 소유 서버 종료로 대체 | **제안만, 구현하지 않음** | 일회성 서버에는 단순하지만 초기 World RPC 복원 평가를 충족하지 못함. 계약 변경과 별도 사용자 승인 필요 |

A 설정: M4 승인 파일의 `initial_map_profile="M4Town02"`를 상위 도구→Launcher에 전달한다. 기존 기본값 `Legacy`와 기존 인자는 유지한다. 설치 `DefaultEngine.ini`를 읽고 **실행별 신규** `-server/M4-Engine.ini` 사본에서 GameDefaultMap/ServerDefaultMap 두 항목만 `/Game/Carla/Maps/Town02.Town02`로 변경하여 `-EngineIni="<절대경로>"`로 전달한다. 설치 파일·레지스트리·렌더링 플래그는 변경하지 않는다. source/생성 INI hash와 실제 invocation은 Launcher 영수증에 남는다. EditorStartupMap/TransitionMap 및 나머지 설정 텍스트는 보존한다.

근거는 [Epic UE4 공식 INI 파일 대체 인자](https://dev.epicgames.com/documentation/en-us/unreal-engine/command-line-arguments?application_version=4.27)와 [CARLA0.9.16 기본 지도 설정](https://github.com/carla-simulator/carla/blob/0.9.16/Unreal/CarlaUE4/Config/DefaultEngine.ini)이다. 이 배포본은 CrashContext상 UE4.26.2이며 Shipping 파일의 `%sINI=` 파서 문자열도 오프라인 읽기로 확인했다. **공식 방법이라는 것과 이 배포본에서 지도 선택이 실제 적용됐다는 것은 다르다.** 문자열 존재는 성공 증거가 아니며 config 계층/생성 캐시가 값을 덮어쓸 가능성도 다음 실제 초기 지도 readback으로 판별한다. 근거가 부족한 `-ini:Engine:...` 단일 속성 문법이나 새 CARLA 전용 map 스위치는 사용하지 않는다. 기존 positional 인자가 무시된 내부 원인은 여전히 미확정이다.

### 4. Actor 경고와 최소 코드 수정

재개08 UTC 순서: manager/provider cleanup 10:39:08.743974 START → 10:39:10.491702 RETURN → 첫 목록 10:39:10.514981 RETURN / Ego135 경고 10:39:10.518657 → 공식 Runner async 설정 정리 RETURN 10:39:10.543440 → 최종 목록 10:39:10.570832 RETURN(vehicle/walker/sensor0) → 초기지도 로딩 10:39:10.590787 START, 반환 없음. 첫 목록과 최종 목록 사이 약55.9ms. 개별 destroy 요청/응답, 각 조회 frame·Town02 World ID·handle is_alive는 당시 저장되지 않아 **NOT_RECORDED**다. 초기 Town10HD_Opt World ID와 마지막 센서 frame을 조회 시점 값으로 대신 쓰지 않는다.

공식 Provider는 apply_batch_sync(DestroyActor 배열)를 한 번 호출하고 풀을 비운다. 반환 응답을 별도 검사하지 않으며 일부 timeout은 삼킨다. World.get_actors는 episode 상태를 사용하는 경로이므로 batch 반환과 목록 변화의 동시성을 보장하는 원문 근거가 없다. 중간에 공식 Runner가 async로 되돌리므로 지연 반영 가능성은 있지만 해당 실행의 정확한 원인은 **미확정**이다. 첫 경고를 오탐으로 지우거나 영구 누수로 확정하지 않는다. [공식 Provider](https://github.com/carla-simulator/scenario_runner/blob/94ff3b8af752bad2b9d464ad5105868906aa34c0/srunner/scenariomanager/carla_data_provider.py), [CARLA World](https://github.com/carla-simulator/carla/blob/0.9.16/LibCarla/source/carla/client/World.cpp#L106), [episode 연결](https://github.com/carla-simulator/carla/blob/0.9.16/LibCarla/source/carla/client/detail/Simulator.h#L318).

- `scripts/m4_initial_map.ps1`: `Get-M4Town02EngineConfig` 신규. 위 두 map key의 유일성 확인·사본 구성.
- `scripts/start_m1_town02.ps1`: `Get-M1LaunchPlan`/`Invoke-M1Launcher`의 M4 선택 분기와 새 INI 경로·hash 기록. Legacy 기본 보존.
- `scripts/invoke_m4_scenario_session.ps1`: 승인 파일의 명시적 profile 전달·source manifest에 helper 포함. 새 실행 승인/예산은 만들지 않음.
- `scenario_runtime.py`: 승인/준비 영수증 profile 일치, 실제 초기 Town02 gate, reloadWorld 금지 및 초기/시나리오 World ID 일치 확인. `_cleanup`의 즉시 잔존은 `PENDING_FINAL_READBACK`으로 따로 보존. 추가 Ego destroy 없음.
- `scenario_lifecycle.py`: `actor_removal_readback`은 World ID/raw map/조회 전후 frame·simtime/목록/is_alive를 구분 기록(비원자적 조회임을 명시). `restore_world`가 같은 World에서 최종 잔존 판정. 남으면 복원 차단, 응답 소실이면 NOT_VERIFIED. 같은 지도는 재로딩0, Legacy 다른 지도는 원래 복원 호출1회 뒤 World 재취득·새 ID/정확한 map 검사 후 설정 적용. M4Town02는 종료 때 episode가 바뀌어도 차단. 기존 최종 snapshot 비교 유지.

### 5. 최소 오프라인 결과와 보존

최종 Python **17 PASS / exit0**(신규9 + 기존 lifecycle6 + 기존 지도경계2), PowerShell 신규 **13 assertions PASS / exit0**, 기존 Launcher **26 assertions PASS / exit0**. 실제 설치 파일로 만든 설정 preview도 두 map key만 대상으로 읽었으며 서버는 시작하지 않았다. 전체76/17/20 테스트 묶음 반복 없음. 처음 Python은16PASS/1ERROR: 기존 지도검사 대역이 manager 속성을 누락한 것을 manager=None으로 보완했다. 기존 lifecycle 대역에 실제 readback에 필요한 map/frame/ID를 추가하고 중간 상태 기대값을 변경했으며 최종 잔존 차단 검사를 유지했다. 별도 원본 XML 분석 첫 오류는 UTF-16 바이트와 XML 선언 불일치였고 올바르게 디코딩하여 해결; raw 수정 없음. 최초 오류 로그 모두 보존.

검사 원문·before/after·diff는 `results/analysis/2026-10-12-m4-system-integration/resume-09/`. V1 bytes519340/SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94` 유지, 기존 V2/보고서 내용은 접두 추가 뒤 원바이트 보존. 과거 raw/dump 248개와 시작 전 Git 파일을 끝에서 대조. HEAD `1a41596742b8e3f911b3768eb3d0894581fc3fce`, commit/push/Notion0. 코어·ActorPreparation·센서/안전/PI·XOSC 및 기존 M3 작업 불변. 재개06/08 NOT_PASSED와 World복원 미확인은 그대로다.

### 6. 다음 별도 승인 단일시험의 조건

1. 새 Run/승인/실행예산·진단 준비/원복 영수증을 생성한다. 이번 작업은 실행 승인이 아니며 기존 resume08 전용 BRAKE_ONLY 예산/승인 ID를 재사용하지 않는다. 다음 승인에 맞는 상위 scope 갱신은 그때 수행한다.
2. M4Town02 INI 실제 인자·원본/사본 hash 보존. **첫 RPC raw map이 Town02인 경우에만** 공식 시나리오 진행. 다르면 차단하고 설정 미적용으로 기록하며 같은 실행에서 Town02로 fallback load하거나 재시작하지 않는다.
3. reloadWorld=False, 초기/공식 parser 후/종료 World ID 동일, lifecycle map_load_calls=0을 확인한다. 공식 설정·시나리오 외 추가 tick 없음. 재개08과 같은 무가속 ActorPreparation·센서 준비·throttle양수0 범위가 우선이다. 정상 FOLLOW는 별도 승인.
4. 프로젝트 센서/worker→SR Provider 차량→Runner async→runtime 최종목록0→초기 settings/weather/view readback 모두 확인한다. 중간 경고와 최종 상태를 함께 보존하고 snapshot 비교 원기준을 충족해야 복원 PASS다.
5. World복원 PASS와 서버 정상종료/프로세스·포트0/Windows 독립원복을 각각 판정한다. 응답 소실·충돌이면 NOT_VERIFIED/FAIL을 유지하고 원본 보존 후 추가 시작 없이 종료한다. 한 번 정상 종료해도 Unreal 근본 원인 해결로 선언하지 않는다.

M4 전체 미완료·정상 FOLLOW NOT_RUN 유지. 기존 DDS PASS(이 실제 경로 미경유), 속도제어 PAUSED/C1–C3 FAIL/C4 actual 미검증, 환경B CLEAR/EXECUTE NOT_READY 유지.

---

## 2026-10-13 — M4 재개08 실제 무가속 준비·복원 진단

**차량 초기 안정화와 실제 센서 준비는 PASS. 센서·워커 정리 및 지도 복원 전 최종 Actor 잔존 0은 확인. 초기 World 복원은 NOT_VERIFIED, 서버 정상 종료 FAIL. 전체 진단 NOT_PASSED / 정상 FOLLOW NOT_RUN.**

### 단일 실행과 준비 경계

새 Run `m4sr-20261013-brake-only-08`, 서버 **1회**, 정상 주행0, 양의 throttle0, 재시도0. 새 승인·해시·준비 영수증 사용. 사용자의 이번 준비확인 생략 지시를 기록했으며 실제 관찰 상태는 NOT_CONFIRMED로 보존했다. UAC Apply/Restore 각각1회·exit0. 기존 두 방화벽 규칙만 EdgeTraversalPolicy Block 및 Windows172.29.80.1↔WSL172.29.86.81/2000–2002로 임시 제한, CARLA 전용 WER만 적용했다.

WSL은 처음 Stopped여서 사전 검사 WINDOWS_WSL_ADDRESS_CHANGED가 발생했다. 기존 Ubuntu를 시작한 뒤 원래 승인 주소가 그대로 확인됐다. 네트워크 설정 변경 없음. 서버 PID22756, 시작 UTC10:34:24.411. 기존 240초 관찰·프로세스/포트 소유권 게이트 PASS. WSL 런타임 PID389, 인지 워커408. 초기 지도 원문 `Carla/Maps/Town10HD_Opt` → 공식 XOSC `Carla/Maps/Town02`. 초기 settings(비동기, fixed_delta_seconds=None), 날씨·시점·전체 Actor 목록을 지도 전환 전에 저장했다.

### 실제 안정화 PASS

Ego135/lead136, 초기 범퍼 gap9.9972709269m. Ego spawn 반환 관측 frame55085/t3.8325240724s, lead batch 첫 실제 snapshot frame55089/t4.0325240754s. 이는 API 반환/최초 관측 프레임이며 엔진 내부 생성 시각을 임의로 추정하지 않는다.

ActorPreparation frame55090/t4.0825240761s 시작: Ego z0.381500125m·수직속도−2.450000286m/s, lead z0.582400024m·수직속도−1.470000148m/s. 실제 낙하 관측을 보존하고 가속 없이 기다렸다. 두 차량의 3D속도≤0.2m/s 최초 연속구간은 frame55096/t4.3825240806s. frame55116/t5.3825240955s에서 **연속1.000000015s**, 준비 시작 후 **1.300000019s**로 PASS(2초 제한 불변). 완료 시 Ego/lead 3D속도0.00225317/0.00408615m/s, z0.214941904/0.214642823m. 기록된 준비 구간 수평위치 변화는 둘 다0m. 27개 준비 프레임의 위치·3D/수평/수직속도는 raw와 파생 assessment에 보존. 충돌0, 감독 개입0.

### 실제 센서 준비 PASS — 2개 프레임의 제한된 근거

안정화 이후 GNSS140/IMU141/RGB142/Radar143 생성. frame55117·55118 (t5.4325240962·5.4825240970s) 각각 callback **2/2**, 이 관측 구간 누락0. GNSS/IMU collector duplicate/out_of_order/missing/callback_error 모두0. 이전/현재 GNSS·IMU의 네 origin, source=SENSOR, frame/time 대응 및 기존 ReadinessGate READY 확인. 실제 센서 추정속도0m/s.

RGB 두 장의 원본 BGRA를 lossless zlib로 저장. 저장 원본→기존 RGB 채널 변환→워커 입력 SHA256 일치 확인. 저장 과거 RGB warmup 요청1/10회와 **이번 실제 RGB 요청2/frame55118 추론1회 SUCCESS**를 구분했다. RFDETRNano-384-fp32-eager/cuda:0, 순수 worker37.66ms·부모 왕복66.81ms. 25개 차량 후보(25대 실제 차량이라는 뜻 아님). Radar callback2회에 반사점60/67개 수신. 기존 결합 관측은 lead exists/on_route=true, 추정 gap10.018158734m, 지원점37, confidence0.800979, ambiguity_present=true. 이번 한 프레임의 유효 관측을 정상 FOLLOW나 지속적인 인지 성능 PASS로 확대하지 않는다.

### 무가속·정리·복원 판정

| 항목 | 실제 결과 |
|---|---|
| Ego 명령 | **PASS**: 생성 직후 full brake1회 + 최종 경계31회 API 반환, throttle양수0. 실제 get_control29회 모두 throttle0/brake1. 기존 독점 제어자 검사 유지. |
| 정상 코어 | **NOT_RUN**: bridge.start/observe 미호출, Behavior/PI 출력 적용0. 센서 준비 후 SR stop_scenario만 호출, 프로젝트 추가tick0. |
| 프로젝트 센서·워커 | **PASS**: collision137/138 및 GNSS/IMU/RGB/Radar 각각 stop→destroy 반환, 오류0. 늦은 callback 폐기 경계 유지. worker408 exit0/강제종료false. |
| SR Actor 정리 즉시 확인 | **NOT_VERIFIED**: manager/provider cleanup 반환 후 UTC10:39:10.518의 조회에 Ego135가 남아 있었음. `SR_PROVIDER_EGO_REMOVAL_NOT_CONFIRMED` 경고를 보존. 비동기 삭제/관측 갱신 지연 가능성은 가설이며 확정하지 않음. |
| 지도복원 직전 최종 Actor 조회 | **PASS(이 조회 범위)**: UTC10:39:10.570 vehicle/walker/sensor 목록 모두0. 중간 경고를 소급 삭제하지 않음. |
| 중복 처리 | 동일 기록 stage 반복START0, SR manager/provider1회, World복원1회. loop/worker.close의 멱등 재호출은 있었으나 실제 센서 destroy/프로세스 종료를 반복하지 않음. 프로젝트의 Ego destroy0. |
| 초기 World 지도·설정·날씨 복원 | **NOT_VERIFIED**: `RESTORE_LOAD_INITIAL_MAP` START까지만 기록, RETURN 없음. 이후 설정·날씨 적용/최종RPC readback **NOT_RUN**. |
| 서버 정상 종료 | **FAIL**: 새 Unreal crash, server exit3, runtime exit139, supervisor exit1. raw result.json 미생성/INCOMPLETE_NO_RESULT. |
| Windows 원복 | **PASS**: 두 규칙 원래 주소·포트 Any/EdgeTraversalPolicy DeferToUser, PersistentStore·ActiveStore 일치, 이번 WER키 제거. 관리자 종료0 및 별도 restored-readback PASS. 프로세스/포트 각각0. 덤프 보존. |

### 이번 충돌 원본과 시간 관계

UTC10:39:10.590787에 초기 지도 `Town10HD_Opt` load_world 호출 START. 이후 반환/파이썬 예외/Client timeout 문자열 없이 runtime native exit139(외부 관측10:39:17.527). 같은 서버PID22756의 새 Unreal dump header10:39:17, CrashContext 파일기록17.732, WM_CLOSE반환19.071, server exit3 관측10:40:18.272. **파일 기록시각과 초단위 dump시각만으로 Client/서버의 실제 충돌 선후를 확정할 수 없다.** 이번에는 Client TimeoutException 기록이 없으며 재개06의 timeout134와 구별한다.

새 CrashGUID `UE4CC-Windows-27A4880443DC2E1100E73EB5D366F448_0000`, 예외 **0xC0000005 read0xffffffffffffffff**, TaskGraphThreadNP4/TID24304. exe+0x2331d26, PDB GUID/Age가 재개06과 동일하여 이전 정확한 PDB 매핑의 **FLandscapeRenderSystem::FGetSectionLODBiasesTask::AnyThreadTask+0x76**와 일치한다. 새 덤프600062bytes/SHA256 `9a5467c65f776a1cb2e4af69bbf8b6b09cbf0543dd87c9063dddc9d35733a1a0` 및 CrashContext/ini를 별도 보존·해시 대조. WER폴더 덤프0, 해당 Application 이벤트0은 Unreal 충돌 부재를 뜻하지 않는다. **World 지도복원 호출 중 같은 함수 위치 충돌 재관측; 최초 잘못된 참조를 만든 근본 원인은 OPEN.** 렌더링 설정 변경·재시작·추가 RPC·튜닝 없음.

### 최소 구현·검증·보존

수정은 `scenario_actuation.py`(_apply/step의 BRAKE_ONLY·명령 readback·정리 단계 기록), `scenario_session.py`(기존 readiness 이후 실제 추론 확인→full brake→SR종료), `scenario_sensors.py`(callback/raw·실제 추론 출처·정리 기록), `scenario_runtime.py`(명시적 scope·생성 제동/관측·독립 진단결과), `invoke_m4_scenario_session.ps1`(새 승인/서버1회 예산), 신규 `tests/test_scenario_resume08.py`. 코어·PI·센서·ActorPreparation 기준·기존 XOSC 불변.

관련 **20 PASS/exit0**, 전체 회귀 반복 없음. 최초 테스트1FAIL은 중단된 fixture를 재사용해 CLOCK_GAP이 먼저 발생한 문제로 독립 fixture로 수정(운영코드 완화0). 사후 분석 최초 SHA 비교는 저장 BGRA와 워커 RGB를 직접 비교한 분석 오류였으며 기존 채널 변환을 적용해 정합성 확인; 실제 raw/모델 결과 변경0. 최초 오류도 별도 파일 보존.

실제 원본: `results/m4/m4sr-20261013-brake-only-08/` 및 `-checks/`, `-server/`. 요약·검사·새 충돌원본: `results/analysis/2026-10-12-m4-system-integration/resume-08/`의 `actual-assessment.json`, `summarize_actual.py`, `tests-final.log`, `unreal-crash/`, `restored-readback.json`, `os-after-restore.json`, `preservation-after.json`. raw result를 사후 생성하지 않았고 assessment는 별도 파생 문서다. 같은 실행의 센서 RGB 원본·frame·추론·수치는 확보됐으며 정상 주행 영상으로 표현하지 않는다.

**다음 우선순위:** 새 원본을 근거로 `RESTORE_LOAD_INITIAL_MAP`의 native crash와 즉시 Actor readback 경고를 오프라인에서 검토. 무가속 준비는 실제로 진전했지만 정상 FOLLOW 재개 게이트는 아직 열지 않음. 이번 예산 종료/추가실행0. 재개06 NOT_PASSED·M4전체미완료·DDS기존PASS(실제제어경로미경유)·속도제어PAUSED/C1–C3FAIL/C4actual미검증·환경B CLEAR/EXECUTE NOT_READY 유지. V1 및 과거 raw·FAIL/기존 미커밋 보존, commit/push/Notion0.

---

## 2026-10-13 재개07 — 초기 안정화 경계 수정 / 지형 렌더링 충돌 함수 확인, 유발 원인 OPEN

**오프라인 조사·최소 수정만 수행했다. 서버·Client/RPC·tick·Actor·실제 추론/주행·UAC·시스템 변경 0.** 재개06 `NOT_PASSED`, 정상 FOLLOW `NOT_RUN`, Actor 전체 정리·World 복원 `NOT_CONFIRMED`는 그대로다. 아래는 10월12일 실제 원본을 10월13일까지 분석한 결과이며 새로운 actual 결과가 아니다.

### 먼저 답할 두 질문

1. **안착 전 정상 선행차 검사가 시작되는 연결 문제는 확인됐다.** 공식 `ChangeActorControl.__init__ → ActorControl → ScenarioController.__init__ → claim_session → ProposalLoop.__init__`에서 actuator를 arm하고 바로 센서를 생성한다. 이후 `ScenarioManager._tick_scenario → scenario_tree.tick_once → UpdateAllActorControls.update → ActorControl.run_step → ScenarioController.run_step → ProposalLoop.step`의 최초 `WAITING_FOR_FIRST_TICK → record → ScenarioActuation.step → _collect → _supervise`가 센서 READY 이전에도 lead 3차원 속도를 검사했다. frame54625의 수직속도 −1.47m/s가 기존 0.2m/s 경계를 넘어 중단됐다. 별도의 물리 안정화 확인이 없었던 것이 직접 연결 원인이다.
2. **서버 충돌의 발생 함수·스레드는 특정했지만 최초 유발 원인은 미확정이다.** 덤프와 일치하는 로컬 PDB로 `FLandscapeRenderSystem::FGetSectionLODBiasesTask::AnyThreadTask+0x76`을 확인했다. Actor 제거·World 로딩 함수가 직접 faulting 함수라는 증거는 없다. 특정 cleanup 호출, 지도 전환, 객체 수명/경합, GPU/메모리 문제 중 무엇이 이 잘못된 참조를 만들었는지는 OPEN이다. 이 부분을 해결 완료로 기록하지 않는다.

### 저장 원본에서 복원한 사건 순서

| Windows UTC / KST | simulation frame·시각 | 호출·소유권·반환 근거 |
|---|---|---|
| 10/12 14:23:54.125Z / 23:23:54.125 | 해당 없음 | Launcher가 서버 PID15136 생성. 이후 프로세스 하나의 생명주기 |
| 14:28:25.659Z / 23:28:25.659 | frame54521 / 265.373546168s | WSL runtime PID385의 초기 snapshot: Town10HD_Opt, World1907679408203587711, 빈 Actor. Windows wsl.exe PID23424와 구분 |
| 14:28:29.741Z / 23:28:29.741 | frame54612 / 3.786713067s | 공식 지도 로딩 뒤 Town02, World6738867297824399007, 빈 Actor; client/server0.9.16 PASS. 지도 변경 전후 simulation time은 이어 붙이지 않음 |
| 정확한 wall 시각 미기록; 위 로딩 뒤 | 공식 tick 반환54621,54622,54624,54625 | Ego135 생성 뒤 공식 request_new_actor tick, ego준비 tick. lead136 batch의 do_tick 단계는 pacer 파일 밖(54623), 이어 provider tick54624/basic scenario tick54625. 개별 spawn RPC 응답시각은 없음 |
| 정확한 wall 시각·Linux thread ID 미기록 | frame54625 / 4.202518675476313s | arm→full brake, collision137/138 및 GNSS139/IMU140/RGB141/Radar142 생성. 처음부터 sensor lease와 동일 frame이라 WAITING_FOR_FIRST_TICK. lead속도 [0,0,−1.4700001478], ego [0,0,−2.4500002861], gap9.9972709269m. 감독차단, brake API반환 총4회/양의throttle0 |
| 정확한 wall 시각 미기록; 로그·제어흐름 순서만 확정 | 다음 정상 제어 frame 없음 | ProposalLoop 예외제동→close, 프로젝트 센서정리 오류0, worker PID402 exit0. manager/provider 정리 뒤 Runner의 Ego135 destroy가 다시 호출될 수 있는 경로 및 `actor not found` 확인. 완료 Actor 목록 없음 |
| 14:28:39.115~.335Z / 23:28:39 | Unreal crash시 simulation frame 미기록 | PID15136, native thread16828, TaskGraphThreadNP 4. CrashContext/덤프 생성. 서버 로그의 [634]를 CARLA frame으로 취급하지 않음 |
| 14:28:47.896Z / 23:28:47.896 | 미기록 | runtime stderr: 10000ms Client TimeoutException, native exit134. 요청을 시작한 정확한 시각·API는 없음 |
| 14:28:49.295Z / 23:28:49.295 | 해당 없음 | 소유 서버 창 Close 반환true. 당시 PID/리스너가 남아 있었으므로 ‘서버 프로세스가 이미 종료됨’이라고 표현하지 않음 |
| 14:29:39.842Z / 23:29:39.842 | 해당 없음 | 서버 exit3, 이후 supervisor exit1/프로세스·포트0. World 복원 성공 근거 아님 |
| 14:30:40Z 이후 / 23:30:40 이후 | 해당 없음 | 재개06 Windows 원복 및 독립 readback PASS. 이번 작업에서는 재실행하지 않음 |

원본 `observed_at`·UTC·동일 PID로 Windows 시각을 대조했다. pacer의 Linux monotonic ns는 Windows clock과 직접 동기화한 자료가 없어 절대 wall 시각으로 변환하지 않았다. 센서/cleanup 파일 내용에 없는 thread/시각은 임의 보충하지 않았다. native crash 기록이 Client native 종료보다 먼저라는 점은 확인되지만, timeout 요청 시작과 충돌의 인과는 확정할 수 없다. `world-after`/`world-restoration`/runtime result 부재로 실제 복원 호출 진입 여부조차 확정되지 않는다.

### Actor 높이·물리·준비 순서

XOSC는 `CARLA:` 설명에 의해 CARLA 좌표계를 사용한다. Ego (136.501373291,105.449432373,0.5), lead (121.611724854,105.439300537,0.5), yaw −3.140912482rad. 공식 단일 spawn와 batch spawn 모두 비보행 차량 z에 **+0.2m**, 따라서 요청 높이는 **0.7m**다. `physics=off` 없음, 초기 속도0, 새 Ego에는 waitForEgo 분기의 transform/target_velocity/기본control 초기화가 실행되지 않는다. lead는 공식 NpcVehicleControl의 목표0 경로이며 프로젝트가 lead actuator를 소유하지 않는다. Ego의 첫 명시적 제어는 arm의 full brake이고 hand_brake는 지정하지 않았지만, 브레이크가 중력 낙하를 없애지는 않는다.

공식 source와 ticks의 대응으로 Ego 생성 후 동기 step5개(약0.25s), lead batch 생성 후3개(약0.15s)를 재구성할 수 있다. 이는 관측 낙하속도2.45/1.47m/s와도 일치하나 **실제 spawn 시각을 직접 측정한 영수증은 아니다.** t_sim4.20s 전체를 Actor 안착시간으로 보지 않는다. 첫 표본의 Ego/lead z0.381500/0.582400m, 차체 아래 꼭짓점 z0.385207/0.586106m는 저장된 road12 평면 z0 위에 있었다. 정확한 wheel 접촉·충돌 mesh 높이는 이번 raw에 없으므로 접지 완료를 주장하지 않는다.

동일 XY/yaw의 과거 M3 `m3d2-20260927-stopped-lead-04`, frame5455에서는 두 차량 z0.214756429m와 lead속도0이 기록됐다. `m1_adapter.prepare`는 Ego full brake 후20tick, 기존 M3 front startup은 lead 생성 후30개 정적 tick을 거쳤다. M4는 이 대기 구조를 재사용하지 않고 공식 생성 직후 바로 감독했다. **정상 안착 중이었을 가능성은 강하지만, 좌표 오류/지면 오류 또는 물리 엔진 결함을 덤프 없이 수직속도만으로 확정하지 않는다.** 좌표·물리·시나리오는 수정하지 않았다.

### 미니덤프 분석 — 함수명은 추측이 아님

`resume-06/unreal-crash/inventory.json`의 크기/SHA256를 재검증했다. dump595343bytes, CrashContext75102bytes, ini112bytes 모두 그대로다. 덤프 SHA256 `c223fa46d998e8fe1c98591e0cd2546be2acf678aaa1c7c599ea309b21b04697`. CrashContext의 UTF16 원본을 디코딩만 했고 수정하지 않았다.

PATH/일반 SDK 위치에서 cdb/WinDbg/dumpchk/lldb 실행파일은 확인하지 못했다. 대신 이미 설치된 `C:/Windows/System32/dbghelp.dll`과 CARLA 옆 **838332416byte PDB**를 사용했다. 새 설치·symbol download·서버 실행·live attach·외부 업로드 없음. 덤프 CodeView와 PDB stream1의 GUID `4d1d5fa3-51de-469f-99b3-cddee0ccb5dd`, Age1을 독립적으로 일치 확인했다. 심볼 경로는 그 로컬 폴더만 명시하고 exact-symbol 옵션으로 조회했다.

- exception **0xC0000005**, 읽기 대상 **0x00000001000002e0**.
- exception instruction **0x00007ff7ab281d26**, exe base **0x00007ff7a8f50000**, offset **0x2331d26**.
- crash thread **16828 / TaskGraphThreadNP 4**, PID15136, seconds since start275.
- Unreal가 저장한 PCallStack: `FLandscapeRenderSystem::FGetSectionLODBiasesTask::AnyThreadTask+0x76 → TGraphTask<…>::ExecuteTask+0x1cc → FTaskThreadAnyThread::ProcessTasks → ProcessTasksUntilQuit → FTaskThreadBase::Run → FRunnableThreadWin::Run/GuardedRun`.
- 같은 CrashContext의 RenderThread1 주소는 `FLandscapeRenderSystem::BeginRenderView`, `FLandscapePersistentViewUniformBufferExtension::BeginRenderView`, `FDeferredShadingSceneRenderer::RenderPrePass/Render_CARLA`로 해석됐다. GameThread는 `GameThreadWaitForTask/FEngineLoop::Tick` 대기 경로다.

이는 **저장된 Unreal 스택을 심볼화한 결과**이며 전체 메모리를 새로 unwind하거나 포인터의 생성·해제 이력을 복원한 결과가 아니다. 지형 렌더링 작업에서 잘못된 읽기가 발생한 사실까지 확정한다. 현재 자료로 Actor 제거, 지도 복원 또는 센서 callback 종료를 최초 유발 원인으로 지정할 수 없다. 메모리 통계만으로 OOM/드라이버 오류를 확정하지 않는다. 이전 환경B `0xC0000409/ucrtbase.dll` 사건과 별개다.

분석 코드·전체 주소/함수 대응은 `resume-07/inspect_dump.py`, `dump-analysis.json`에 보존. 형식/API 근거: [Microsoft MINIDUMP_EXCEPTION_STREAM](https://learn.microsoft.com/en-us/windows/win32/api/minidumpapiset/ns-minidumpapiset-minidump_exception_stream), [MINIDUMP_MODULE](https://learn.microsoft.com/en-us/windows/win32/api/minidumpapiset/ns-minidumpapiset-minidump_module), [SymFromAddr](https://learn.microsoft.com/en-us/windows/win32/api/dbghelp/nf-dbghelp-symfromaddr). 사용자 덤프 내용은 웹으로 전송하지 않았다.

### 실제 수정 범위

| 파일·함수 | 변경과 불변 경계 |
|---|---|
| `src/autonomy/adapters/scenario_preparation.py:ActorPreparation.observe` | 새 작은 M4 준비 guard. ACTOR_CREATED→PHYSICS_SETTLING→PRE_DRIVE_READY. 기존 정지기준 **두 차량 3D속도≤0.2m/s 연속1s**(dt0.05에서21표본), 기존 준비예산 **2s**를 제한으로 사용. 안정 표본이 끊기면 유지시간 재시작. 위치 연속성≤0.2m는 v_stop×hold이며 수평이동 예산은 기존 초기배치±0.5m를 각 차량에 적용. 수평속도>0.2, 비유한값, road12/lane−1 차체 이탈, 저장된 지면0~공식 spawn0.7m 범위 이탈은 준비실패. 이 높이 범위는 접지 센서/실제 안전 검증이 아님 |
| `scenario_actuation.py:step/_supervise/_collect/_record` | live 준비 guard가 있는 동안만 3D lead정지 검사를 별도 준비검사로 대체. 충돌·차체·최소gap·불필요 traffic 검사는 계속 활성. 준비 완료 후 기존 STATIONARY_LEAD_MOVED 그대로 적용. ready 제안으로 준비단계를 우회하면 중단. full brake/기존 normal core 불변. UTC/monotonic/PID/thread/원본 pose·속도와 준비상태 기록 |
| `scenario_session.py:ProposalLoop.__init__/step/_start_sensors/close` | 안정화 중 센서생성·센서 read를 미뤄 다음 SR tick을 기다리는 교착 방지. 매 호출 fullbrake 후 반환, 추가tick/sleep0. 안정화 완료 시 센서를 생성하고 그 시각으로 **기존 ReadinessGate를 그대로** 시작. 이어 SENSOR READY→기존 lead 준비→정상 core. 준비중 중단은 센서 NOT_CREATED로 구분. 준비 정지는 정상 FOLLOW 성공 표본0 |
| `scenario_runtime.py:runner_type/_cleanup/execute` | 실제 Runner가 준비 guard를 반드시 주입(실제 승인 JSON으로 끄는 옵션 없음). manager/provider cleanup을 정상/예외 경로에서1회만 수행. Provider가 Ego/lead 삭제의 단일 소유자이며 Runner의 2차 Ego삭제 목록 제거. fresh Actor조회에 Ego가 남거나 응답이 없으면 미확인 오류 기록, 재삭제/지도변경 성공 추정 금지. 반환없음에 대해 cleanup 무한재시도 없음 |
| `scenario_lifecycle.py:LifecycleJournal/restore_world` | 정리/복원 STARTED·RETURNED·FAILED를 UTC/monotonic/PID/thread와 함께 flush/fsync. 최종 map/settings/weather/view 복원 소유자는 project runtime 하나. SR의 async 전환은 기존 cleanup 역할, Supervisor는 World RPC 없음. 지도 로딩 후 World 재취득, 초기값은 값 객체만 보관, 잔여Actor가 있으면 load 금지, 기존 compare_snapshots 재조회 성공만 RESTORE_VERIFIED. 이전 cleanup timeout이면 추가 RPC 없음. timeout은 RESTORE_NOT_VERIFIED_SERVER_UNAVAILABLE |
| `scripts/invoke_m4_scenario_session.ps1` | future native abort로 result가 없으면 consumed receipt를 보고 INCOMPLETE_NO_RESULT. 별도 external 복원판정 생성; 프로세스·포트0을 복원PASS로 간주하지 않음. raw result를 만들지 않음 |
| `tests/test_scenario_resume07.py`, `tests/test_scenario_runtime.py` | 준비·정리 두 경계 집중 대역검사 및 actual Runner의 준비정책 주입 assertion 추가 |

공식 ScenarioRunner source/commit은 그대로다. borrowed Ego·lead를 프로젝트 actuator/sensor lease가 직접 destroy하지 않는다. callback close flag→stop→owned sensor destroy를 유지하며 기존 late callback 검사도 통과했다. 다만 원본은 callback in-flight 전부의 종료나 wheel 접지를 증명하는 자료가 아니고, 이번 대역검사도 이를 actual PASS로 대체하지 않는다. 모든 소유 센서·worker 정리는 차량정리/지도복원보다 앞선다. manager의 terminate→ScenarioController.reset→ProposalLoop.close는 idempotent이며 ScenarioSession.close는 등록만 해제한다. 복원 후 남아 있는 예전 World 참조에 새 API를 호출하지 않고 pacing 파일만 닫는다. Client는 같은 runtime 소유이며 새 Client/재접속 경로를 추가하지 않았다. native abort 시 Python finally 자체가 실행되지 않을 수 있으므로 상위 프로세스의 미확인 판정이 필요하다.

### 검증·보존·한계

최종 Python **17 PASS / exit0**(신규 경계11 + 선택한 기존회귀6), PowerShell 구문 및 외부 복원판정 **3/3 PASS / exit0**. 낙하중제동, 연속안정/재이동차단, timeout·위치·비유한 실패, sensor 생성 지연/기존 readiness→core 연결, 중복/예외정리, 응답소실과 새World 재취득, cleanup 미확인 성공금지를 확인했다. 원본 76개 전체는 반복하지 않았다. 모두 명시적 테스트 대역이며 실제 복원·주행 실증이 아니다. 작은 첫 오류들은 `tests-first/second/third.log`에 그대로 보존했다: 테스트 EgoEstimate 생성자 순서/인수와 불변 tuple 직접수정 오류, 첫 실행의 import된 unittest class11개 중복수집을 바로잡았다. 제품 계약이나 판정기준을 바꿔 통과시킨 것이 아니다. 최종명령/전체결과 `tests-final-17.log`, 상위검사 `check-supervisor.ps1`/`supervisor-tests.log`.

새 실제 실행0. 지형 렌더링 crash 유발 원인 OPEN, 수정효과 실제검증 NOT_RUN. 18s 시나리오 종료·2s lead준비·freshness·최소/최종gap·평가기준 그대로이며 물리준비는 그18s 안의 별도 선행 단계다. 이를 더 긴 정상 주행 평가창으로 변경하지 않았다. GT는 준비와 독립감독에만 사용한다. Baseline/Behavior/FOLLOW·ROS2·PI·환경B·시나리오/센서설정은 변경하지 않았다. V1/기존 V2 원문·과거actual/덤프 보존은 `preservation-after.json`과 `document-preservation.json`으로 대조한다. HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce 유지; commit/push/Notion0.

### 다음 실제 실행 전 조건과 다음 작업 하나

**현재 바로 정상 FOLLOW 시험을 재개할 준비가 됐다고 판정하지 않는다.** 새 실행은 별도 지시가 필요하다. 다음 작업 하나로 **양의throttle을 닫은 Actor 안정화→센서준비→정리·World 복원 단일 진단의 범위 검토**를 권한다. 확인된 준비순서 수정과 새 단계영수증으로 어느 단계가 반환됐는지 확인하는 목적이며 crash가 해결됐다는 가정에 따른 재시도가 아니다. 이번 작업에서는 그 진단 실행부 추가나 실제 실행도 하지 않았다.

그 전에 기존 소유권/프로세스/포트/버전·지도·새승인 게이트, 정확한 소스manifest, 기존 장애수집·원복 준비가 충족돼야 한다. 실행 시 두 Actor 연속안정·위치와 새센서 frame/time·최초READY를 먼저 확인하고, 센서/worker→SR Provider 단일삭제→Actor목록→지도 복원 START/RETURN→새World 재조회 비교를 전부 남겨야 한다. 비정상 서버종료/복원 미확인은 즉시중단·원본보존이며 성능시험으로 넘어가지 않는다. 지도/렌더링 설정 임의 변경이나 새 crash 반복 수집을 자동 수행하지 않는다.

---

## 2026-10-12 재개06 — Town02 진입, 준비 중 안전중단 / 서버 충돌·World 복원 미확인

**수정된 지도 검사로 실제 Town02 시나리오에는 진입했지만, 센서 기반 FOLLOW 주행과 전체 복원에는 성공하지 못했다.** 새 Run `m4sr-20261012-stopped-lead-06`. 서버1회, 실제 양의 가속명령 적용에 따른 주행시도0회, 추가 서버/시험0. 사용자 관찰 NOT_CONFIRMED. 전체 결과 **NOT_PASSED**, 정상 FOLLOW 성능은 NOT_EVALUATED다.

### 실제 통합 도달 범위

| 단계 | 이번 원본 근거 |
|---|---|
| 초기 World | client/server `0.9.16`, raw `Carla/Maps/Town10HD_Opt`. 빈 vehicle/walker/sensor 목록·World settings·날씨·view·simulation snapshot을 새 실행에서 저장 |
| 공식 지도 로딩 | 공식 XOSC 설정 처리 후 raw `Carla/Maps/Town02`; 로딩후 버전/지도/빈Actor/설정 검사 통과. 새 World를 받아 사용 |
| 공식 시나리오 | ScenarioManager 실행 진입. MKZ2020 Ego135·lead136, road12/lane−1, 초기 범퍼gap **9.9972709269m**로 9.5~10.5m 게이트 2회 통과 |
| 실제 센서 | GNSS139·IMU140·RGB141·Radar142와 collision137/138 생성·listen 및 소유권 기록. GNSS/IMU collector callback0, front-observations0행; 실측 관측 수신 성공으로 판정하지 않음 |
| 인지 워커 | PID402 READY, 기존 저장RGB warmup SUCCESS. 실제 새 RGB 추론·LeadSelection0, 저장영상 워밍업과 구분 |
| 제어 | `WAITING_FOR_FIRST_TICK`, Sensor READY 이전. 준비/안전/정리 full brake4회 API 반환, throttle 양수0. 정상 Behavior/Baseline Controller FOLLOW 호출·적용 NOT_RUN |
| 첫 안전중단 | frame54625, simulation **t=4.202518675476313s**, `STATIONARY_LEAD_MOVED`. 정상제어 시작 기준 상대시간은 정의하지 않음 |
| 복원/종료 | 프로젝트센서 및 워커 정리 근거는 있음. ScenarioRunner Actor전체 정리와 World 복원 최종 비교는 미확인. WSL runtime exit134, 서버exit3, supervisor exit1. 사후 관련프로세스·포트0 |
| Windows | Apply/Restore 각 정식UAC1회·exit0. 기존 두 규칙 Active/Persistent 원본 주소/포트/DeferToUser 및 앱별WER 제거 독립 readback PASS. 미복원 Windows설정0 |

### 최초 차단 원인과 뒤이은 충돌

첫 감독표본의 lead 속도벡터 `[0,0,-1.4700001478]m/s`, Ego `[0,0,-2.4500002861]m/s`였다. 수평성분은 모두0이고 z는 각각0.582400024m/0.381500125m다. 기존 `_supervise`는 lead의 3차원 속도 크기 `1.47m/s > 0.2m/s`를 정지 표적 조건 위반으로 차단했다. 즉 정상 전진이 아니라 **spawn 직후 수직 낙하 중 준비 감독이 시작된 사실**을 확인했다. 감독을 해제하거나 속도를 수평값으로 바꾸거나 기준을 완화하지 않았다. 준비가 안정되지 않았다는 원인이며 정상 FOLLOW 성공/실패 성능 비교와 다르다.

이후 공식 로그는 `Destroying ego vehicle 135` 및 중복 정리 중 `actor not found`를 남겼다. 최종 Actor 목록은 저장되지 않아 전체 정리 PASS로 해석하지 않는다. 워커는 exit0/강제kill false, 센서 cleanup 오류 없음. 정리·복원 구간에서 서버 PID15136이 **23:28:39 KST `EXCEPTION_ACCESS_VIOLATION reading address 0x00000001000002e0`**를 기록했다. WSL에는 `carla::client::TimeoutException` 10000ms 후 native 종료(exit134, 23:28:47)가 남았다. 이 순서는 서버 충돌이 Client 종료보다 먼저였음을 보여주지만 충돌을 유발한 정확한 함수·내부 원인은 미확정이다. World 복원 호출 중인지 다른 정리 작업인지 Python 단계별 종료 기록만으로 확정하지 않는다. 메모리 사용량 로그만으로 OOM을 단정하지 않는다.

소유창 Close 이후 서버 exit3(23:29:39), supervisor exit1. 프로세스·포트 해제는 확인됐지만 **정상 서버 종료는 실패**다. `world-after.json`/`world-restoration.json`/runtime `result.json`이 생성되지 않았다. 초기지도 복원 성공을 추정하지 않는다. 재개04 World복원 미확인도 그대로 유지한다. 원인 미확정 서버충돌/World복원 미확인 중단조건에 따라 허용상한2회 중1회만 사용하고 재실행하지 않았다.

### 성능 수치의 한계

초기/유일한 감독 gap9.9972709269m, GT progress0m, 해당 표본의 충돌목록0. 이는 전체 주행의 최소/최종gap 또는 정상 접근거리 기록이 아니다. 정상 접근거리·주행 최소/최종gap·센서/GT 최종 정지속도·연속 정상정지시간은 **미측정**이다. StopDuration 원본은 samples0/statusFAIL이며 정상정지0초 성공으로 바꾸지 않는다. INVALID/STALE은 센서제어 표본이 없어 NOT_EVALUATED. 안전감독 개입1종류/준비중단은 확인됐고 이를 정상 FOLLOW 정지로 세지 않는다.

runtime result가 없으므로 기존 `finalize_m4_scenario.py`는 필수 입력 부족으로 미실행. `supervisor-result.json`의 runtime_status NOT_RUN은 결과파일 부재에 따른 기본값이고 지도/Actor 실행 자체가 없었다는 뜻이 아니다. 원본은 수정하지 않고 분석폴더의 `partial-actual-assessment.json`에 단계별 실제 근거와 **NOT_PASSED**를 별도 기록했다. 가상의 runtime result/성능표본을 생성하지 않았다.

### 수정·검증·보존

실행 전 변경은 새 `m4-resume06` 승인 예산을 별도폴더로 분리한 `scripts/invoke_m4_scenario_session.ps1`, 그리고 프로젝트센서/제어 종료→인지워커 close→공식 Actor cleanup→World 복원 순서로 맞춘 `scenario_runtime.IntegratedRunner._cleanup`뿐이다. 기존 worker close는 idempotent이며 이번 actual exit0을 확인했다. 관련 신규/기존2검사PASS·PowerShell 승인/예산/구문 검사PASS. 기존 핵심76/재개05 10/저장RGB 추론 근거 재사용; 전체회귀·별도추론검사 반복0. PI/FOLLOW/센서/모델/시나리오/평가기준 변경0. 실행 후 제어·복원 코드를 추측으로 수정하지 않았다.

WER 지정폴더 덤프0, 해당 시간 Application/WER 이벤트0. 그러나 Unreal 자체 `UE4CC-Windows-8102DD4F46C03CE35B9E64981CEA4468_0000`에서 같은 PID·시각의 CrashContext(75102bytes), UE4Minidump(595343bytes), ini(112bytes)를 찾아 `resume-06/unreal-crash/`로 복사·SHA256 대조 보존했다. 덤프 확보와 원인분석 완료는 구분한다. CrashContext 원본은 UTF-16 BOM/UTF-8 XML선언 불일치여서 분석기 최초parse오류가 발생했고 BOM으로 디코딩하도록 로컬 요약스크립트만 수정했다. 원본 바이트는 그대로다.

근거: `results/m4/m4sr-20261012-stopped-lead-06/`의 initial/loaded identity, world-before, world-after-map-loading, sensors/actuation-evaluation.jsonl·commands.jsonl·sensor-ownership.json·cleanup.json, worker/cleanup.json. Windows 원본은 같은 ID `-checks/`와 `-server/`. 준비/원복·부분평가·덤프·소스manifest는 `results/analysis/2026-10-12-m4-system-integration/resume-06/`. V1 SHA256/바이트·V2 과거원문·기존미커밋/실험/FAIL 보존, commit/push/Notion0.

### 다음 작업 하나

**저장 원본과 새 Unreal 덤프로 M4 초기 Actor 안정화·정리/복원 장애를 오프라인 분석한다.** 정지 Actor가 안정되기 전에 준비감독이 시작되는 경계(`scenario_runtime._prepare_ego_vehicles`, 공식 Actor 생성/초기화 순서)를 검토하고 기존 감독·센서 기준은 유지한다. 서버충돌은 `scenario_runtime.execute`의 공식 cleanup/지도 복원 구간과 덤프로 호출 지점을 확인해야 한다. 원인 확정 전 추가서버나 새실주행을 자동 계획하지 않는다. 이번 결과는 제한된 지도/Actor 생성 경로 실증이고 DDS는 미경유, M4전체·A/B·35km/h 미완료다. 속도제어PAUSED/C1–C3 FAIL/C4 actual미검증/환경B CLEAR·EXECUTE NOT_READY 유지.

---

## 2026-10-12 재개05 — 초기 Town10HD_Opt를 Town02 로딩 전에 검사한 순서 문제 확인

**이번 동일 경로 진단에서 MAP_MISMATCH를 재현했고, 원인은 공식 지도 로딩보다 앞선 Town02 검사였다. 버전 문제나 지도 이름의 단순 표기 차이가 아니다.** 원인에 직접 해당하는 검사 시점과 기록만 수정했다. 실제 지도 로딩·수정 후 주행은 NOT_RUN이다. 재개04 원값은 유실되어 복구할 수 없으므로 이번 원값으로 과거 파일을 채우지 않았다.

### 실제 반환값과 비교

Run `m4sr-20261012-session-diagnostic-05`, 23:06:05 KST 조회. `client.get_client_version()` = **`0.9.16`**, `get_server_version()` = **`0.9.16`**. `world.get_map().name` = **`Carla/Maps/Town10HD_Opt`**; 공식 SR와 같은 마지막 경로 요소는 `Town10HD_Opt`. 설정은 버전 `0.9.16`, 지도 `Town02`.

Python `/home/taeho/.venvs/m4-scenario-runner-0916/bin/python`, 실제 모듈 `/home/taeho/.venvs/m4-scenario-runner-0916/lib/python3.10/site-packages/carla/__init__.py`. 수집 오류 없음. 검사 시점 `BEFORE_SCENARIO_MAP_LOADING`. 실제 원본은 `results/m4/m4sr-20261012-session-diagnostic-05/identity.json`, 단계별 `identity-00..04.json`, `world-before-validation.json`, `original-guard-error.json`에 보존했다.

기존 비교 `('0.9.16','0.9.16',observed_map)==('0.9.16','0.9.16','Town02')`에서 지도만 불일치. `observer.snapshot → validate_snapshot → runner.run` 순서였다. 공식 고정 커밋 `94ff3b8af752bad2b9d464ad5105868906aa34c0`의 `ScenarioRunner._run_openscenario → OpenScenarioConfiguration._set_carla_town`은 현재 지도가 다를 때 `load_world(self.town)`을 호출한다. 그 후 `_load_and_run_scenario → _load_and_wait_for_world → _prepare_ego_vehicles`로 이어진다. 원인 분류는 **VALIDATION_ORDER_OR_FORMAT_ISSUE(검사 순서)**이며 관측 불일치 분류 MAP_MISMATCH와 구분한다.

Launcher의 기존 Town02 실행 인자는 그대로였으나 초기 World는 Town10HD_Opt였다. 실행 인자가 초기 지도를 선택하지 못한 엔진 내부 이유는 미확정이며 Launcher를 추측으로 바꾸지 않았다. Town10HD_Opt를 Town02로 정규화하거나 모든 지도를 최종 통과시키지 않는다.

### 최소 수정

- `src/autonomy/adapters/session_identity.py`: API 원문·인터프리터·모듈·기대값·phase·Run/session·시각·부분 오류를 판정 전에 단계별 저장. 버전/지도/동시/자료불완전 구분. 읽기 전용 진단은 고정 새 승인과 Windows 준비 영수증을 요구하고 실제 제어 승인은 false.
- `scripts/run_m4_scenario.py`, `scripts/invoke_m4_scenario_session.ps1`: 기존 Launcher/안정화/소유권/창/정리를 재사용하는 읽기 전용 분기만 추가. 별도 1회 서버 예산과 소비 영수증, 기본 실행 비활성. ScenarioRunner·모델 워커·Actor·차량명령 진입 없음.
- `src/autonomy/adapters/scenario_runtime.py`: `record_session_phase`로 initial 원값 저장·검사 후 초기 World/설정/날씨/시점을 복원 기준으로 보존. 초기 지도는 관측값을 기준으로 검사하되 버전·빈 Actor·비동기/렌더링 조건은 기존 그대로. 공식 지도 로딩 후 `IntegratedRunner._load_and_wait_for_world` 입구에서 Town02·버전·Actor·설정을 **base의 설정/tick 및 시나리오 Actor 생성 전에** 엄격히 재검사한다. 기존 World 복원 경로는 초기 지도로 돌아가 비교하도록 그대로 유지. 기본 `validate_snapshot` 수정0, PI/센서/평가기준 변경0.

### 실행·검사·원복

서버1회 PID10396, 23:01:53 KST 시작. 기존 준비 게이트 PASS; 읽기 Client만 실행하고 원래 guard의 MAP_MISMATCH를 저장했다. 진단·서버·부모 supervisor 모두 exit0, 강제종료0, 남은 관련 프로세스/포트0. 지도 로딩0, World 설정 쓰기0, Actor·센서0, 명시 tick0, 추론0, 제어·주행0. 서버 자체의 비동기 시간 진행과 클라이언트 World 변경은 구분한다. **재개04 World 복원 미확인 상태 유지.** 이번 읽기 진단을 World 복원 실증 PASS로 세지 않는다.

Apply/Restore 각각 정식 UAC1회·exit0. 두 규칙 Active/Persistent 원본 주소·포트·DeferToUser와 앱WER키 제거를 독립 readback 확인. 미복원 설정 없음. 덤프 폴더/원본 보존, 덤프0·해당 Windows 오류이벤트0. 관찰 여부 NOT_CONFIRMED. 관리자 준비 스크립트 수정0.

직접 관련 최종 **10 PASS/exit0**: 원문·부분 오류 보존, 분류, 진단 승인 경계, 초기 지도와 최종 지도 분리, 버전/Actor/설정 차단 유지, 공식 mutation 전에 차단, 기존 세션 연결·cleanup·준비 영수증 회귀. 실행 전 소규모5 PASS와 진단 승인 PowerShell 분기 검사도 보존하며 합산해 부풀리지 않는다. 최초 post-fix 검사는 9 PASS/1 FAIL: 버전과 지도 모두 다른 대역에 버전 단독 오류를 기대한 fixture 오류. 버전 단독 사례의 지도를 Town02로 바꿨고 생산 기준 완화0. 별도 초기 Plan 호출에서 `.py` 직접 실행이 Windows 접근거부였으며 지정 Python으로 Plan 실행 exit0, Client0. 로그 원본 모두 보존.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-05/`의 `diagnosis.json`, `diagnostic-source-manifest.json`, `offline-01/02/03.log`, `admin-apply-result.json`, `admin-restore-result.json`, `applied-readback.json`, `restored-readback.json`, `os-after-restore.json`; 실제 생명주기는 같은 run의 `-checks/lifecycle.json`, `supervisor-result.json`, `-server/server-observation.json`. 진단 당시 소스와 이후 검사순서 수정 소스는 별도 manifest로 구분한다.

### 다음 단일 actual의 조건

새 사용자 승인 이후 기존 같은 Town02 정지lead 시험만 검토한다. 새 Run ID/원복 가능 준비/소유권·포트·정상 버전/초기 빈 World의 복원 snapshot 확보 → 공식 XOSC Town02 로딩 → Town02 최종 검사 → 기존 센서·인지·안전 게이트 → 승인된 단일주행 → Actor정리/초기지도·설정복원 검증/서버exit0/Windows원복 순서다. 이번에는 파서·지도 로딩·센서·주행·World 복원을 실증하지 않았다. M4 실제 통합은 계속 NOT_RUN, DDS 미경유. 추가 서버0·commit/push/Notion0; 속도제어PAUSED/C1–C3 FAIL/C4 actual미검증/환경B CLEAR·EXECUTE NOT_READY 유지.

---

## 2026-10-12 재개04 — 방화벽 준비 PASS / 초기 세션 검사 차단 / 설정 원복 PASS

**방화벽 준비는 통과했다. 실제 센서·인지·판단·제어·정지까지는 연결되지 않았다.** Run ID `m4sr-20261012-stopped-lead-04`. 주행 전 기술적 준비 차단이며 자율주행 성능 FAIL로 해석하지 않는다. 실제 사용자 관찰 여부는 NOT_CONFIRMED다.

| 경계 | 이번 실측 결과 |
|---|---|
| 관리자 준비 | Apply 정식UAC1회/exit0. 기존 정확한TCP·UDP 두 규칙 DeferToUser→Block 확인 후 local172.29.80.1/remote172.29.86.81/localport2000–2002 적용. Active/Persistent 일치와 원래 Action/프로그램/방향/프로필 유지 |
| WER | 앱별 DumpType1/Count2/Folder 새04 및 값형식 확인. 관리자와 실제 서버사용자 쓰기probe 성공. 덤프 확보 자체는 별도이며 이번덤프0 |
| 서버/준비 | 서버1회 PID6600, 22:34:34 KST 시작. 기존 안정화게이트 PASS, 소유창 표시 PASS. RPC 이전 보호 우회 없음 |
| 실제 연결 | WSL SR PID390에서 CARLA RPC의 버전/지도/Actor/settings/weather/view/snapshot 조회까지 반환. 이후 validate_snapshot의 버전·지도 비교에서 ValueError |
| 최초 차단 | `scenario_runtime.execute`→`m1_session_adapter.validate_snapshot`: `Session version/map mismatch`. client/server0.9.16 및 Town02 기대값 중 적어도 하나 불일치. 개별 반환값은 미보존으로 미확정 |
| 공식 파서/차량/센서 | ScenarioRunner 객체는 생성. `runner.run()` 전 실패하여 공식XOSC runtime parser·시나리오Actor·센서생성·LeadSelection·차량명령·Ego주행은 NOT_RUN |
| 인지 worker | PID409 READY, 저장D2 RGB frame5435를 이용한 기존 warmup 요청1 SUCCESS(실행코드 iterations10). 새 실시간 센서 추론은 아님. 정상close/exit0/강제종료false |
| 성능 수치 | 접근거리·최소/최종gap·정지속도·연속정지시간·주행충돌·센서오류·안전개입은 미측정. 0값/PASS로 채우지 않음 |
| 자원/World | cleanup 후 vehicle/walker/sensor 목록 없음, WSL runner 종료. World snapshot 복원/비교 경로는 완료하지 못해 raw world_restored:false 유지 |
| 서버 종료 | 기존소유창 Close, server-observation ExitCode0, 사후CARLA/CrashReport프로세스·포트0. 서버충돌 증거/해당Application오류 이벤트0, 덤프0 |
| 종료 집계 오류 | 자식과 부모가 supervisor-exit.json을 중복 생성하려 해 부모 집계 실패. 자식 원본 ExitCode0, 부모 supervisor_exit_code:null. 이를 원문대로 보존 |
| Windows 원복 | Restore 정식UAC1회/exit0. 원래 주소·포트 확인→DeferToUser 확인→앱WER 제거. 독립 readback에서 양쪽저장소가 백업과 일치, WER키 없음. 미복원설정 없음 |
| 최종 병합 | 원복 실확인 후 기존finalize 실행 exit1/NOT_PASSED. actual NOT_RUN 및 평가자료없음·기록오류 때문이며 새 주행성능 FAIL이 아님 |

### 이번 수정과 관련 검사

- 실행 전 `prepare_m4_diagnostics.ps1`: EdgeTraversalPolicy 포함한 원본과 양쪽저장소 기록, Block readback 후scope제한, 원복시scope→Edge순서, 부분실패 finally rollback, 독립 Restore 유지, 다른설정변경 발견시중단. `invoke_m4_scenario_session.ps1`도 Block 실제값을 확인.
- 명시적 Windows정책 대역5사례PASS: 정상 적용/복원 순서, 첫규칙후 두번째오류, WER만 부분적용, 두규칙+WER부분실패의실제Apply finally, 동시다른변경거부. 첫 테스트는 대역의 Action 변수 누락으로 실패했고 변수만 보완해 통과; 최초출력보존. 실제Windows적용PASS는 별도readback 근거다.
- 실행 종료 후 원본을 보존하고 두 기록 오류만 최소수정했다. `record_initial_snapshot`은 검증 전에 원값을 저장하고 원래 validate_snapshot 검사는 유지(관련1검사PASS). `Finish-Owned` 부모 영수증은 supervisor-process-exit.json으로 분리해 자식 supervisor-exit.json을 보존(대역1검사PASS). 과거 raw와 판정 수정0, 이수정후actual0.
- 기존76 PASS/저장RGB2장 실제추론 근거 재사용. 코어·PI·FOLLOW·센서·모델·freshness·시나리오·승인수치·평가기준 변경0. 실제 준비의 worker warmup은 기존실행경로의 단계이며 반복적인오프라인추론 재검증이 아니다.

### 한계와 다음 작업

초기 snapshot을 검증 이후에 기록했던 순서 때문에 최초 차단의 개별 원값을 남기지 못했다. 이전 성공 세션의 지도·버전을 이번 값으로 대체하지 않는다. 지도 준비 누락/버전 차이 중 어느 것이 실제 원인인지는 아직 확인하지 못했다. 원인 미확정과 World복원 미확인 상태에서 두 번째 서버를 추측으로 시작하지 않았다. 허용2회 중 사용1회, 주행시도0회.

다음은 수정된 기록 경계로 실제 client_version/server_version/map을 먼저 확보하는 제한된 연결 진단 하나다. 해당 원값에 따라 기존Town02 준비 경로의 최소 수정 여부를 결정하며, 현재검사 통과값을 강제로 지정하지 않는다. 이번 방화벽 충돌은 적용·원복실측으로 해결됐으므로 준비 구조를 다시 만들지 않는다. DDS는 이번경로에없고 M4전체완료 아님.

원본 `results/m4/m4sr-20261012-stopped-lead-04/`: exception.txt, result.json, final-result.json, source-manifest.json, worker/requests.jsonl·cleanup.json. Windows 근거는 같은 이름의 -checks/ 및 -server/. 준비/원복/검사는 `results/analysis/2026-10-12-m4-system-integration/resume-04/`: applied-readback.json, diagnostics-settings/, post-restore-readonly.json, offline-policy-02.log, snapshot-record-test.log, receipt-test.log, execution-closed.json, preservation-after.json. 실제 실행 소스와 종료후수정 소스를 구분하기 위해 *.actual-source 사본도 보존한다. V1·기존미커밋·actual원본·FAIL 보존, commit/push/Notion0. 아래 과거 기록은 유지한다.

---

## 2026-10-12 재개03 — 관리자 실행 허용, 방화벽 속성 충돌, 원복 실확인

**실제 센서·추론 입력부터 ScenarioRunner 차량의 정상 접근·감속·정지 및 종료까지 연결됐는가? 이번에도 준비 단계에서 차단되어 actual NOT_RUN이다.** 준비 오류는 자율주행 성능 FAIL과 구분한다. 이전 UAC 취소와 달리 이번에는 관리자 스크립트가 실행됐다.

### 승인 경계와 최소 변경

새 지시(첨부102305ed)의 실행·적용/원복·단일시험 승인을 사용했다. 실제 사용자 시청 여부는 확인하지 않았다. `observation_ready:false`, `observation_status:NOT_CONFIRMED`, `observation_confirmation_waiver:{authorized:true,run_id:이번ID,instruction_sha256:이번첨부SHA}`를 분리했다. 같은 Run ID/명시적 부울/해시/상태를 갖춘 면제만 기존 관찰 확인의 대안이며 실행·수치·진단·준비 영수증·센서·안전 검사는 그대로다.

수정: `scenario_runtime.validate_approval`, PowerShell `Read-Approval`, `run_m4_scenario.py`의 Plan 안내, `tests/test_scenario_runtime.py`의 관련 검사. 기본 비실행·기존 확인 방식 유지. Python 승인 검사2개(기존1+신규1), PowerShell 실제 Read-Approval 함수14사례 PASS/exit0. 기존 핵심76 PASS와 저장RGB2장 실제추론 재사용. 모델 추론/전체 회귀 재실행0. 코어·기준·배치 변경0.

### 실제 준비와 원복

Run ID `m4sr-20261012-stopped-lead-03`.

| 단계 | 결과 |
|---|---|
| 적용 UAC/스크립트 | 정식 요청1회, 관리자 실행됨. 22:04:29→22:04:40 KST, exit1 |
| 부분 적용 | 앱별 WER DumpType DWORD1/Count DWORD2/Folder REG_EXPAND_SZ 및 새덤프 폴더 생성 |
| 실제 오류 | prepare_m4_diagnostics.ps1 117행 첫 Set-NetFirewallAddressFilter: “사용자가 결정' 설정은 프로그램 경로와 TCP/UDP 프로토콜이 추가 조건 없이 지정된 방화벽 규칙에만 사용할 수 있습니다.” |
| 읽기 확인 | 지정 TCP/UDP 모두 ActiveStore/PersistentStore에서 EdgeTraversalPolicy=DeferToUser, 주소·포트 Any 유지 |
| 원복 | 승인된 Restore 정식 관리자 요청1회, 22:06:05→22:06:29 KST, exit0 |
| 원복 실검증 | 앱별 WER 없음, 백업과 두 규칙 값 일치, DeferToUser 유지, 관련 프로세스·TCP포트0 |
| 보존 폴더 | D:/CARLA/diagnostics/dumps/m4sr-20261012-stopped-lead-03/ — 쓰기검사41bytes만, 충돌덤프0 |
| 실제 실행 | 서버0/Client·RPC0/파서0/Actor·센서0/추론0/명령0/주행시도0 |

상위 준비 검사는 EdgeTraversalPolicy를 원래 기록·사전검사하지 않았고 이 호환성 오류를 Apply 전에 차단하지 못했다. 원본 before/current-plan은 그대로 두고 별도 `partial-apply-readback.json`에 실제 속성을 보존했다. 방화벽 첫 변경에서 거부되어 주소/포트 변경은 없었다. 원복 전후 속성 동일과 코드의 해당 속성 쓰기 없음으로 확인했다.

일반 준비 확인 질문을 추가하지 않았고 Apply 재요청0. 실제주행 자료가 없으므로 접근거리·최소/최종gap·센서/GT정지속도·연속정지시간·충돌/센서오류/안전개입은 모두 미측정이다. 0이나 PASS로 채우지 않는다. World 미생성으로 World 복원은 해당 없음, 서버 미시작으로 서버 정상종료 PASS도 해당 없음. Windows 설정 원복은 실제 실행 및 읽기 확인 PASS다. raw runtime/result가 없어 finalize 미실행.

### 다음 수정 범위 한 가지 — 아직 미승인/미적용

동일한 기존 CARLA TCP/UDP 두 규칙만 EdgeTraversalPolicy를 임시 Block으로 바꾸고 원래 DeferToUser로 돌리는 방안을 제안한다. Microsoft 문서의 Block은 NAT 경계를 넘어오는 비요청 인터넷 트래픽 차단을 뜻한다. 이번 오류가 보여준 DeferToUser의 조건 제약을 피하려는 최소 변경안이며 실제 WSL 접속 성공을 증명한 것은 아니다. [공식 Set-NetFirewallRule 문서](https://learn.microsoft.com/en-us/powershell/module/netsecurity/set-netfirewallrule#-edgetraversalpolicy).

대상 이름은 `current-plan.json`의 두 Name 그대로다: TCP Query User{168C81A7-7FE9-41E5-8C01-78F831656C62} 및 UDP Query User{E6216C22-3922-4B70-80C0-2B8255CE17A0}, 각각 뒤에 동일 CARLA exe 절대경로가 붙는다. 기존 Allow/Public/Inbound/Enabled/프로그램/프로토콜을 유지하고 주소172.29.80.1↔172.29.86.81·로컬포트2000–2002만 제한한다. 원격 접속 프로그램·다른 규칙은 변경 대상이 아니다.

추가 범위 확정 후 준비 스크립트가 EdgeTraversalPolicy까지 사전 기록하고 승인값을 검사하도록 해야 한다. Apply는 Block→주소/포트 제한, Restore는 원래 주소/포트→원래 DeferToUser 순서로 처리하고 동시 변경을 거부하며 두 저장소를 재확인한다. 이번 작업에서는 EdgeTraversalPolicy 변경과 Apply 재시도 없이 종료했다. 현재 Apply를 그대로 수동 반복하도록 안내하지 않는다.

원본 묶음: `results/analysis/2026-10-12-m4-system-integration/resume-03/`. `before.json`, `prepared-source-manifest.json`, `approval-tests.json`, `trial-approved-pending-settings.json`, `admin-apply-result.json`, `diagnostics-settings/before.json`, `diagnostics-settings/apply-error.json`, `partial-apply-readback.json`, `admin-restore-result.json`, `diagnostics-settings/restored.json`, `post-restore-readonly.json`, `execution-closed.json`, `preservation-after.json`. V1/과거 기록/미커밋·actual 원본 보존, commit/push/Notion0. 아래 이력은 수정하지 않는다.

---

## 2026-10-12 21:20 KST 재개 결과 — 관리자 취소 반환으로 실제 시험 미진입

**실제 센서·추론 입력부터 ScenarioRunner 차량의 정상 접근·감속·정지와 종료까지 연결됐는가? 이번에는 실제 실행하지 못해 확인하지 못했다.** 새 사용자 확인은 받았지만 Windows 관리자 절차가 취소를 반환했다. 사용자의 의도적인 클릭인지 원인을 단정하지 않는다.

- 새 Run ID: `m4sr-20261012-stopped-lead-02`; 실제 서버0, Client/RPC0, 센서/추론/Actor/차량명령0, 주행 시도0. 예산 미소비를 이유로 자동 재요청하지 않았다.
- 승인된 동일10km/h/간격/정지/18초 조건 유지. 실제 접근거리·최소/최종 간격·정지속도·연속정지시간·충돌·센서오류·안전감독 개입은 모두 **NOT_RUN/미측정**. 0m나 충돌0의 actual 근거로 채우지 않았다.
- `Start-Process -Verb RunAs -WindowStyle Hidden`으로 기존 준비 스크립트 Apply를 1회 요청. 21:17:23→21:19:25 KST; Windows 반환문 “사용자가 작업을 취소했습니다”. 관리자 자식 프로세스 종료코드는 null(미시작), 호출 셸은 exit1. `diagnostics_ready:false` 유지.
- 승인 경로는 `scripts/prepare_m4_diagnostics.ps1 -Action Apply -RunId m4sr-20261012-stopped-lead-02 -RecordDirectory <resume-02/diagnostics-settings> -ApprovalId user-20261012-m4-resume-02-settings-and-restore -UserApproved`. 미시작이므로 Apply 성공으로 기록하지 않는다.
- 취소 후 동일 스크립트 `-Action Plan` 읽기 확인 exit0: 앱별 WER 키 없음, 지정 TCP/UDP 두 규칙의 ActiveStore/PersistentStore 원래 Any 주소·포트와 정책 유지. 새 덤프 폴더·설정 영수증·서버/검사/raw 출력 폴더 없음. CARLA/CrashReport 관련 프로세스와 TCP2000–2002 연결0. **부분 적용 없음 / Restore 불필요**. 실제 복원 명령을 실행했다고 주장하지 않는다.
- 변경은 준비 스크립트의 필수 RunId와 해당 덤프 경로 분리뿐이다. 변경 전 사본 보존, PowerShell 구문과 읽기 Plan PASS. 코어/모델/센서/평가 기준 불변. 기존76 PASS와 저장RGB2장 실제추론 근거 재사용, 전체 검사 재실행0.
- runtime/result가 생성되지 않아 `finalize_m4_scenario.py`는 실행하지 않았다. 단계별로 Windows 준비=BLOCKED, actual 전체=NOT_RUN, 설정보존 읽기확인=PASS이며 전체 통합 PASS/FAIL로 확대하지 않는다. DDS 미경유.
- 다음 작업은 사용자 재지시에 따른 관리자 확인 완료 가능 여부 확인과 동일 단일시험 재개 하나다. 이번 승인 상태를 종료 기록과 함께 보존하며 추가 UAC/서버/실험 없이 종료한다.

원본: `results/analysis/2026-10-12-m4-system-integration/resume-02/`의 `resume-before.json`, `trial-approved-pending-settings.json`, `admin-apply-result.json`, `post-uac-readonly.json`, `execution-closed.json`, `preservation-after.json`. 아래 기존 보류 결정·검사·구현·승인 기록은 과거 원문 그대로 유지한다.

---

## 2026-10-12 최신 결정 — 사용자 요청으로 실제 실행 보류

사용자가 **“이번에는 실행 보류·현재 결과 저장”**을 선택했다. 관리자 권한 확인창을 다시 열지 않고 CARLA 서버·Client/RPC·주행을 수행하지 않는다. 기존 승인·관찰 준비 답변은 보류 이후의 새 실행에 재사용하지 않는다. 추후 실제 실행은 새 재개 지시와 관찰 준비 확인 이후에 검토한다.

완료된 코드·핵심76 PASS·저장RGB2장 실제 추론 결과를 보존한다. 실제 CARLA 통합/정상 정지는 NOT_RUN이다. 직전 읽기 확인에서 WER/방화벽 변경 없음, 서버·관련포트0이며 이번 답변 이후 설정·코드 변경과 추가 시험도 없다. 아래의 권한창 재요청 대기 문구는 과거 상태다.

---

# M4 단일 정지 선행차 실행 연결 — 2026-10-12

## 현재 판정

**실제 센서부터 차량 적용·정상 정지까지의 코드 연결은 구현했고, 실제 CARLA 폐루프 성공은 아직 확인하지 않았다.** 20:05 KST 기준 서버/Client/RPC/실제 주행 0회. 새 시험 조건·화면 관찰 준비·CARLA 전용 WER/방화벽 변경과 원복은 이번 사용자 답변으로 승인됐다. 그러나 Windows 관리자 확인이 취소되어 설정 스크립트가 시작되지 않았다. 변경 0, 서버 예산 소비 0이며 보호 검사를 우회하지 않는다.

이번 증거 묶음: `results/analysis/2026-10-12-m4-system-integration/`. 이전 결과와 FAIL은 그대로 둔다. 실제 시행 시 독립 Run ID는 `m4sr-20261012-stopped-lead-01`이다.

## 구현한 단일 경로

`scripts/invoke_m4_scenario_session.ps1` → 기존 Launcher/준비검사/소유 창 표시 → WSL `scripts/run_m4_scenario.py` → 같은 프로세스의 `ScenarioSession` 등록 → 공식 AssignControllerAction/ActorControl/ScenarioController → borrowed Ego의 GNSS/IMU/RGB/Radar → 별도 M3 추론 프로세스 → 기존 FrontPipeline/LeadSelection → ScenarioCoreBridge/Behavior/Baseline Controller → ScenarioActuation 안전감독·단일 적용 → 독립 평가 → 센서/워커·SR Actor 정리·World 복원 → Windows 서버 종료 → `scripts/finalize_m4_scenario.py`의 근거 병합.

ROS2/DDS는 이 제어 경로를 거치지 않는다. 기존 별도 DDS PASS는 유지하며 CARLA–ROS2–SR 전체 통합으로 부르지 않는다.

| 파일 | 실제 연결/책임 |
|---|---|
| `src/autonomy/adapters/scenario_detector_process.py`, `scripts/scenario_detector_worker.py` | SR NumPy1.24.4와 기존 M3 NumPy2.2.6 환경 사이의 실제 RGB 전달. 바이트·원본 frame/time/센서·요청/session·체크포인트 해시 검증, 2초 응답 제한, 오류 후 재개 차단 |
| `src/autonomy/adapters/scenario_runtime.py` | 공식 SR subclass, Ego 생성 후 hook 전에 세션 등록, 승인·같은 실행 준비 영수증·일회 소비 확인, run-local XOSC, 기존 NO_CATCH_UP, 원상태 보존·복원·판정 병합 |
| `src/autonomy/adapters/scenario_session.py`, `scenario_controller.py` | 기본 명령 적용 비활성. 같은 승인 세션에서만 적용 경계 연결. 첫 tick 준비 브레이크, 기존 Ego readiness, 최초 lead 준비 한도, 오류 즉시 정지·정리 |
| `src/autonomy/adapters/scenario_sensors.py` | 기존 SensorEgoProvider/검출/Radar 결합 재사용. 원본 BGRA 무손실 저장과 frame/time 연결, GNSS/IMU 포함 종료 후 callback 폐기 |
| `src/autonomy/adapters/scenario_actuation.py` | GT는 독립 gap/차체/충돌/배치·정지 평가 및 veto(차단)만. 제안 명령·최종 명령·적용 시도/API 반환·다음 물리 관측 분리. 소유 충돌 센서만 정리 |
| `src/autonomy/m3_follow.py`, `adapters/scenario_bridge.py` | 기존 검증 조건을 공유 함수로 추출하고 요청속도만 선택적으로 BehaviorConfig에 전달. 기본20km/h·Baseline PI·원래 감속/정지식·freshness 불변 |
| `scripts/prepare_m4_diagnostics.ps1` | 승인된 앱별 WER/기존 방화벽2개만 Apply/Restore. 기본 Plan. 실제 적용 아직 안 됨 |

기존 XOSC/JSON/route는 변경하지 않는다. 해당 실행에만 XOSC의 session과 actuation을 명시적으로 설정한다. 승인 JSON만으로 독립 CLI를 실행할 수 없으며 Windows 준비 통과·표시·서버 PID/생성시각에 묶인 영수증이 필요하다. 세션 일회 소비와 신규 출력 경로로 과거 준비 기록의 재사용을 막는다.

SR만 World tick을 호출한다. 정상 Manager tick은 기존 pacing을 통과한다. 공식 초기 준비 tick과 Actor batch tick까지 모두 같은 pacing을 거쳤다고 주장하지 않는다. callback·워커는 추가 tick을 하지 않는다. 시뮬레이션 시각은 센서 정합성에, 같은 프로세스의 monotonic 시각은 timeout에 사용한다.

## 이번에 확정된 시험 수치

| 항목 | 사용자 확인값 |
|---|---|
| 환경/배치 | CARLA0.9.16 / Town02 road12 lane−1 / 기존 MKZ2020 Ego·정지 lead / 초기 GT 범퍼 간격9.5–10.5m |
| 요청속도 | 10km/h 상한. 기존 FOLLOW가 더 낮게 제한할 수 있음. 기존 기본20km/h 변경 아님 |
| 정상 접근 | 센서 READY/유효한 lead 이후 센서·GT 전진/접근 각각≥1m, 실제 이동 필요 |
| 정지 | 기존 목표 간격3m, 독립 GT 최종 허용2.5–4.5m. 센서·GT≤0.2m/s 연속1초 |
| 안전 | GT gap<2m, 충돌, 차체/경로 이탈, 예상 밖 차량/보행자/신호, lead 이동, 입력/추론/세션 오류는 중단 |
| 준비/종료 | 기존 Ego 센서 준비 계약 그대로. 첫 lead 확인까지 최대2초/전제동. 공식 시나리오 관측창18초이며 단순 시간 종료는 PASS 아님 |

이전20km/h 요청에서는 gap10m에서 FOLLOW 초기 상한 약16.8km/h. 관측 age0.25s 동안 이동+2m/s² 이상적 감속거리+목표gap3m를 합하면 약9.61m로, PI/차량 지연을 빼고도 여유가 약0.39m였다. 승인된 요청10km/h를 같은 단순 계산에 넣으면 약5.62m다. **이 계산은 시험 요청속도 선정 근거일 뿐 검증된 제동거리나 실제 안전 보장이 아니다.**

준비 중 유효한 absence(대상 없음)는 가속하지 않고 기다린다. INVALID/STALE/GT 출처는 준비 대기로 숨기지 않는다. 시작 뒤 소실은 정지·재개 차단. 초기 요청 상한이 더 낮아 Behavior가 CRUISE일 때도 유효 lead/lead_gap_limit를 계속 요구한다. 최종 정상 정지 유지시간에는 FOLLOW 및 낮은 목표속도를 요구한다. 준비 브레이크/GT veto/예외 정지는 정상 FOLLOW 성공이 아니다.

## 검사와 실제 추론 근거

- `core-checks-01.log`: 기존 hook/bridge/FOLLOW/freshness/handoff **38 PASS, exit0**.
- `integration-final.log`: runtime14 + actuation17 + worker7 = **38 PASS, exit0**. 합계 서로 다른76개 검사이며 반복 실행을 합산하지 않았다.
- `official-hook-new/official-hook.json`: 공식 XSD, get_controller→ActorControl→ChangeActorControl/UpdateAllActorControls PASS. World/센서/모델은 명시적 대역. Client/tick/차량 적용0. **전체 runtime parser NOT_RUN**.
- `runtime-import.json`: 실제 WSL 격리 환경의 공식 ScenarioRunner와 새 진입점 import/default Plan PASS. Client 생성은 검사에서 금지했다.
- `worker/actual-stored-02/actual-worker-result.json`: 기존 D2 run04 RGB frame5435/5436의 **실제 RF-DETR 추론 2/2 PASS**, 검출113/117개. Nano384 FP32, 기존 weights SHA/원본1280×720 좌표와 RGB 변환 확인. 원래 frame/time/센서ID 보존. SR 호출자와 기존 인지 환경을 분리했고 워커exit0/잔존0/강제종료0.
- 실제 추론 왕복 약0.0368/0.0749초. 50ms를 넘은 표본이 있으므로 NO_CATCH_UP가 필요하다. 저장 입력 결과는 이번 CARLA 센서 수신이나 정상 FOLLOW 성공이 아니다.
- PowerShell 준비/세션 스크립트 구문 및 세션 기본 Plan PASS. Apply/Restore/실제 CARLA 경로는 아직 미실행이다.

최초 Windows TEMP 접근 오류, 워커 메타데이터 키 불일치, 테스트 대역 frame 자료형·Behavior 기대값 오류, 종료 후 GNSS/IMU callback 유입 재현은 각각 원본 로그를 보존했다. 워커 키/lease-local callback guard/테스트 연결만 수정하고 관련 검사로 확인했다. 소스 리뷰에서 warmup 파일 경로와 부분 실패 시 정리 예외 격리도 수정했다. 기존 실제 FAIL이나 평가 기준을 변경하지 않았다.

## 실제 실행 차단 상태와 다음 실행

`trial-approved.json`에 이번 승인값을 기록했으나 `diagnostics_ready:false`다. 관리자 변경 승인 자체는 받았지만 `Start-Process -Verb RunAs`가 Windows UAC 취소를 반환했다. `diagnostics-uac-attempt-01.json`에 이 사실을 기록했다. 바깥 셸은 오류 뒤 null 프로세스를 참조하며 exit0을 반환했지만 **이는 설정 성공이 아니다**. Apply의 before/applied 파일과 변경 폴더가 생성되지 않았다. 동일 권한 확인 창을 다시 열지 사용자 답변을 기다린다.

허용받은 설정은 CARLA 실행파일 하나의 WER 미니덤프(Type1/Count2/새 D: 폴더)와 기존 TCP/UDP 규칙을 Windows172.29.80.1↔WSL172.29.86.81/2000–2002로 한정하는 변경뿐이다. 완료 후 원래 두 규칙/앱별 키 상태로 복구하고 덤프는 남긴다. WER 설정은 덤프 확보를 보장하지 않으며 이전0xC0000409 근본 원인은 미확정이다.

설정 적용/검증 후에만 `execution-approval.json`을 준비하고 `invoke_m4_scenario_session.ps1 -Execute -ApprovalPath <해당 파일>`로 한 번 진입한다. 원인 불명 추가 프로세스·충돌은 기존 준비검사로 차단한다. 실제 runtime 결과와 외부 종료 기록을 `finalize_m4_scenario.py --run-id m4sr-20261012-stopped-lead-01`로 병합한다. 정상 주행1회·서버최대2회 예산, 주행 성능 재시도 금지이며 현재 예산소비0. wrapper는 더 보수적으로 runtime 진입 자체1회를 소모한다. 실패를 숨기려고 반복 실행하지 않는다.

## 보존

시작 HEAD `1a41596742b8e3f911b3768eb3d0894581fc3fce`; 시작 상태·716개 파일 SHA는 `before.json`에 기록했다. V1 원문 SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94`를 유지한다. 원본 M3/M4·기존 실제 결과·미커밋 코드, 기본 Baseline, 속도제어PAUSED/C1–C3 FAIL/C4 actual 미검증/overshoot OPEN, 환경B CLEAR/EXECUTE NOT_READY를 보존한다. commit/push/Notion/설치0. 새 실제 성공을 아직 기록하지 않는다.
