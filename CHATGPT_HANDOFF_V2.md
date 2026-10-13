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

## 2026-10-14 — M4 재개22: M3 실제 ClearNoon 고정·SR 적용 후 게이트 / OFFLINE PASS

**공식 SR의 초기 환경 완료 및 실제 날씨 readback을 확인한 뒤 센서 준비·FOLLOW를 허용하는 경계를 구현했다. 오프라인 PASS이며 실제 CARLA 적용·주행은 NOT_RUN이다.**

기준은 M3 Urban `m3urban-20261002-ego-only-02`와 정지선행차 `m3d2-20260927-stopped-lead-04`의 동일한 14필드 실제값이다. `config/scenarios/m4_m3_clear_noon.json`에 전체값·두 원본 경로/SHA256 저장. 공식 SR 파서는 fog_distance0.75→fog_density100, wind30을 만들므로 XOSC만으로는 정확한 M3 날씨를 표현할 수 없다. **실행 사본에 명시적 환경을 넣고, `PacedWorld.set_weather`에서 검증된 공식 OSCWeatherBehavior의 최초 호출 하나만 완전한 M3 값으로 변환한다. 별도 사전 set_weather는 없다.** 이 실행 사본을 Adapter 없이 단독 SR에 넘겨 동일 환경이라고 가정하면 안 된다.

`WeatherGate`: InitialWeather/InitialEnvironmentSettings 완료 플래그, 공식 호출 코드·클래스·경로, animation=false, 동일 World를 확인하고 적용 직후 14필드 readback을 비교한다(절대오차1e-5, float32 반올림만 허용). 초기→SR 적용 후→센서 생성 직전→매 readiness/FOLLOW 직전→정상 명령 직전→복원 후 기록. 누락/비유한값/예외/후속 날씨 호출/값 불일치는 WEATHER_NOT_VERIFIED로 고정하고 가속 차단·기존 안전제동/정리로 연결한다. 환경 사전검사 실패로 분류한다. 종료 시 기존 lifecycle이 **해당 실행의 초기 날씨**를 복원하며, 추가 readback으로 확인한다.

검증: 신규15 + 관련48 = **서로 다른 unittest63개 PASS**(중복 실행 합산 아님). 공식 XSD·실제 공식 환경 parser/InitialEnvironmentSettings→ChangeWeather→OSCWeatherBehavior와 대역 World 연결 PASS. 최초 검사58개 중 기존 마찰 테스트의 새 필수 게이트 누락으로 ERROR2(본문+해제 오류)가 발생했으며 로그를 보존하고 fixture 연결을 보완했다. 공식 전체 runtime parser/서버/실제 센서·추론·UAC는 NOT_RUN. 설치된 CARLA API ClearNoon과 M3 값은 float32 범위에서 일치한다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-22/verification-summary.json`, `official-completion/result.json`, `weather-readbacks.jsonl`(해당 official-completion 폴더), 검사 로그. 상세: `docs/M4_SYSTEM_INTEGRATION_2026-10-12.md` 최상단. V1·기존 V2 이력·원본 XOSC·공식 SR·기존 코어와 미커밋 M3/M4 작업 보존. HEAD 유지, commit/push/Notion0.

**기존 판정 유지:** 재개19 FOLLOW NOT_PASSED / 명령 readback64/64 PASS / 18초 만료 actual 미검증, 재개20 차량→suitcase 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN·새 추론 NOT_RUN. 날씨와 오분류 인과 UNKNOWN, 재개12 timeout·재개06/08 Unreal 원인 OPEN. M4 미완료.

**다음 하나:** 새 실행 승인·새 Run ID로 기존 M4Town02 단일 시험에서 모든 날씨 단계와 초기값 복원을 실측한다. 승인 범위에 따라 BRAKE_ONLY/FOLLOW를 구분하고, 최초 gate 불일치 시 가속 없이 종료한다. 이번 작업은 여기서 종료하며 과거 승인 재사용·자동 재실행 없음.

---

## 2026-10-14 — M4 재개21: 날씨 지정·실측 공백 / 조건부 RGB 재추론 NOT_RUN

**재개19 실제 FOLLOW가 ClearNoon/합의된 맑은 주간이었다는 근거는 NOT_VERIFIED.** 초기·Actor생성전·종료복원은 sun altitude30°, azimuth250°, cloud10/fog10/비0으로 동일하나, M3 실제ClearNoon의45°/−1°/cloud5/fog2와 다르다. **주행 중 weather readback은 미기록(UNKNOWN)**이며 초기·복원값을 주행값으로 사용하지 않는다. 사진만으로 야간이라고 판정하지 않는다.

원본·실행XOSC 모두 EnvironmentAction0. 공식SR의 `get_weather_from_env_action`은 날씨 지정이 없으면 `Weather(carla.WeatherParameters())`를 반환하고, InitialEnvironmentSettings→ChangeWeather→OSCWeatherBehavior의set_weather 경로가 있다(CONFIRMED). 따라서 초기 날씨를 기본값으로 덮어썼을 가능성은LIKELY, 실제 적용 수치/시점·분류변화의 인과관계는UNKNOWN. **World날씨복원PASS는 ClearNoon적용PASS가 아니다.**

맑은주간 일치 조건 미충족으로 저장RGB216/218/219/220 **새추론0/NOT_RUN**. 모델·안전기준·소스/config변경0. 저장 JSON/XML 정합성검사exit0, M3 두실행14필드일치·M4초기/Actor생성전/복원일치 확인. 다음 하나: 새승인 후 **SR초기환경 처리 이후 명시적ClearNoon 적용·readback 및 센서/FOLLOW 차단 게이트 최소 보완**. 이번 구현/actual/UAC0, commit/push/Notion0. 재개19NOT_PASSED/readback64PASS·재개20분류소실분석·과거원본/V1/미커밋 보존, 원인OPEN 유지.

근거: [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-21/weather-evidence.json`. 재개20의 재추론 권장은 이번 조건부 승인 게이트로 보류됐다.

---

## 2026-10-14 — M4 재개20: RGB 차량 영역 분류 변화·연결 소실 오프라인 확인

**CONFIRMED:** 114220 큰 차량 영역 bbox는 `suitcase` class33/0.556560(IoU218상자와0.963236)로 저장되어 차량 클래스 필터에서 제외됐다. 나머지 차량10개도 모두0.1미만이라 RGB–Radar 연결입력0→LeadSelection exists=false→READINESS_LOST_AFTER_START. 최대차량0.071740은 선행차 전체가 아닌 다른 작은 상자; 차체상단 car는0.060903이다. .05 출력 자체가 빈 것은 아니며 83개 중 클래스제외73/차량10/연결0.

- 원본218/219/220에 차량은 계속 보이고 잘림 없음. 219는 RGB원본은 있으나 stride2로 새추론없음/218관측age.05s. 216 car0.835795→218 0.582010→220 차량클래스약화·큰상자suitcase. 왜 모델분류가 바뀌었는지는UNKNOWN; 어두운영상·작은픽셀변화·학습환경 차이 가설을 사실로 단정하지 않는다.
- 220 Radar70점 raw/frame/time/startup/투영 정상, 실제연결0. 제외된 큰상자 안54점/깊이4.897~5.655m는 독립기하참고이며 lead로 재채택하지 않았다. 영상·근거리점이 선행차에 대응한다는 근거는LIKELY, 각점actor identity는미확정. GT는독립투영참고만 사용,220 GT상세 미기록·보간0.
- 저장출력5프레임으로 기존필터/연결 재현, 집중7PASS/exit0. 실제모델추론·CARLA·Client/RPC·UAC0. 실행소스/설정/임계값수정0. 분석스크립트의 Linux/Windows 삼각함수 최하위 반올림 차이(최대1.137e−13)만 구분하고 운영판정은불변. 원본194해시/관련소스11개 actual manifest일치, V1·과거V2·미커밋보존.
- 재개19 정상명령64(CRUISE40/FOLLOW24)readback64/64·안전제동·정리PASS 유지, 정상정지/전체FOLLOW NOT_PASSED·18초만료actual미검증·M4미완료. 재개12timeout/06·08Unreal 원인OPEN 유지.

다음 하나: **별도 승인 후 저장 RGB4개(216/218/219/220)의 고정 조건 검출 재현 검사**로 원본tensor·클래스 점수를 확인하고 인지개선 방향 결정. 이번에는새추론/actual없음. 임계값완화·suitcase차량허용·이전lead임의유지·Radar단독/GT판단 금지. 상세 [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-20/analysis.json` 및 `images/`. commit/push/Notion0.

---

## 2026-10-13 — M4 재개19: 정상 명령 readback 실제 PASS / 선행차 소실로 FOLLOW NOT_PASSED

새 Run `m4sr-20261013-town02-follow-19`, 승인·dispatch 사전검사12Python PASS + PowerShell/공식parser PASS 후 서버1/FOLLOW1, Apply1/Restore1 각exit0. M4Town02·동일World·warmup0을 새FOLLOW ID에 연결한 최소 선택 수정만 했다. Controller/센서/안전/공식SR·원본XOSC 불변, 추가실행0.

- 정상 센서 명령64개(유효lead CRUISE40/FOLLOW24), 양의throttle64, 다음 SR frame readback64/64 PASS. 요청114156~114219→확인114157~114220, 불일치0·확인 전 다음 명령0. 불일치 안전중단 actual은 미발생·미검증.
- FOLLOW_ACTIVE frame114156/270.168692s → frame114220/273.368692s, **3.20s에서 `READINESS_LOST_AFTER_START` 안전중단**. 다음frame114221 마지막 fullbrake readback 확인 후 정상정지 아닌 NOT_PASSED로 종료. FOLLOW시계 원점·중단연결은 확인, 18초 만료·정상완료 actual은 미도달. XOSC 세 hold조건 parserPASS/레거시 조기종료 관측없음.
- 중단 frame114220: 추론SUCCESS/0.079336s, 최대 차량confidence0.071740<기존연결0.1, 후보0·Radar70점·유효한 `exists=false`. 직전114218 confidence0.582010. callback/측위오류·STALE·timeout으로 단정하지 않는다. 신뢰도 급락 원인OPEN. 실제추론33회/첫1.521784s, 저장warmup0.
- 초기gap9.997271m, 마지막 정상전진4.954606m/제동확인 시5.024568m. FOLLOW GT최고8.736363km/h·센서8.704471km/h. 최종/최소관측GTgap4.966257m로 허용2.5~4.5 밖, 정상연속정지0s. 제동확인 GT0.019453m/s이지만 센서속도·1s유지 미검증. 충돌0/GTgap<2m0/GTveto0. **정상FOLLOW·전체시험 NOT_PASSED**, runtime·상위exit1.
- Actor안정화1.30s PASS, 4종callback 각67. worker426 EOF/exit0·kill0. friction116 단일destroytrue→부재, 초기111=최종111 ID/type동일/신규0·누락0. A~E World`7627392895731390231`/Town02 동일, load/reload0, settings/weather/view복원PASS. 서버PID21872/exit0·강제종료false·프로세스/포트0·새충돌관측없음. 방화벽2규칙·WER 독립원복PASS.

다음 하나: **저장 frame114218→114220의 RGB 검출 신뢰도·Radar 연결·선행차 소실 경계를 오프라인 분석**. 이번 추가구현·추론·재실행 없음. 다음 작업은 사용자 지시 후. M4전체/ROS2–CARLA 통합 미완료, 재개12RGBtimeout·06/08Unreal 근본원인OPEN 및 속도제어PAUSED 유지.

근거: [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-19/actual-assessment-final.json`, raw `results/m4/m4sr-20261013-town02-follow-19/`와 `-checks/`, `-server/`. 첫 파생집계의FOLLOW24는 CRUISE40 누락이므로 최종64집계를 사용한다. 원본194파일 SHA256과 첫집계 모두보존. V1·과거V2·실제원본·미커밋보존, commit/push/Notion0.

---

## 2026-10-13 — M4 재개18: FOLLOW 실행경계 오프라인 PASS / actual NOT_RUN

정상명령을 다음 기존 SR frame에서 readback(throttle/brake/steer·flag) 확인한 뒤에만 다음가속/평가를 허용하도록 보완했다. 불일치·예외·stale frame은 즉시제동, 다음tick 제동미확인은 PASS차단. FOLLOW_ACTIVE에서 한 번 시작하는18초 단일 종료owner와 조기정지후보/timeout/abort 분리, 실행XOSC사본의 레거시18초3경로 제거를 구현했다. 신규24+관련60=84PASS/exit0; 공식schema/parser/Act·Event·Story트리 및 manager종료/cleanup 대역PASS. 실제CARLA/Client/RPC/추론/UAC0.

재개16 BRAKE_ONLY actualPASS·재개17 PREFLIGHT_BLOCKED·V1/과거V2·실제원본 유지. 다음은 새승인 후 M4Town02/warmup0/동일World 경로를 새정상FOLLOW ID에 연결하는 사전검사와 단일actual 검토. 기존승인ID별분기 때문에 Legacy 경로로 자동진입하지 않도록 확인 필요. 정상FOLLOW NOT_RUN/M4미완료, RGBtimeout/Unreal근본원인OPEN. 상세 [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-18/`.

---

## 2026-10-13 — M4 재개17: FOLLOW 사전조건 미충족으로 실제 실행 차단

**ScenarioRunner 센서 기반 FOLLOW의 정상 접근·정지는 이번에 확인하지 못했다. 실제 실패 주행이 아니라 PREFLIGHT_BLOCKED / 실제 FOLLOW NOT_RUN이다.** 새 사용자 지시의 필수조건 중 정상 명령 readback·불일치 중단과 FOLLOW 활성화 기준 관측창 연결이 현재 코드에서 충족되지 않아, 지시7절의 사전검사 실패 시 주행 금지 조건을 적용했다. UAC/서버/Client·RPC/추론/Actor/실제throttle/정상주행 모두0회, Windows 변경·원복 작업0회다.

- 예정 Run `m4sr-20261013-town02-follow-17`과 이번 지시 해시를 `resume-17/request-scope.json`에 새로 기록했다. 실행허가·준비완료 영수증을 허위로 생성하거나 이전 실행예산을 재사용하지 않았다. 실제dispatch는 하지 않았다.
- **명령확인 조건 FAIL:** `ScenarioActuation.step()`의 `get_control()`과 불일치 중단은 `brake_only` 분기 안에만 있다. 기존 정상경로 대역에 유효센서 입력과 요청 throttle0.2/steer0.1, 불일치 readback throttle0.9/steer0.8을 준비해도 get_control 호출0, 정상명령적용 반환true, abort_reason=null이었다. 실제 CARLA 명령이 어긋났다는 증거가 아니라 확인·중단 경계가 없다는 오프라인 근거다.
- **관측창 원점 조건 FAIL:** 기존 XOSC Act/Storyboard StopTrigger는 각 SimulationTimeCondition(18,greaterThan)이며 공식 timer는 initialise의 GameTime을 기준으로 한다. `ProposalLoop.normal_start`는 최초ready에서 저장될 뿐 종료조건에 사용되지 않는다. 공식 timer 클래스만 실행한 합성 예: timer0초/FOLLOW1.4초→timer18.05초에서 종료조건SUCCESS지만 FOLLOW경과16.65초. 실제 재개17 주행시간 측정값은 아니다. 무조건18초를 더하거나 공식시계를 초기화하지 않았다.
- 이번 실행용 코어/Controller/안전감독/센서/모델/공식SR/XOSC/런타임 소스 변경0. 기존 테스트 대역과 고정 공식timer를 사용한 작은 재현 스크립트만 작성했다. 재현절차 exit0은 두 필수조건 PASS를 뜻하지 않는다. 전체회귀/실제재시도0.

다음 하나는 **FOLLOW 실행경계의 최소 오프라인 보완**이다: 정상 명령의 요청·적용·readback 일치 검사/불일치 즉시기존안전정지, 명시적 FOLLOW_ACTIVE 전이와 해당시각 기준18초 종료 연결을 한 범위로 정리한다. 기존XOSC원본의 독립18초 트리거와 새시계가 중복 종료하지 않도록 실행사본/Adapter의 정확한 수정범위를 먼저 확정해야 한다. 기준완화·PI튜닝·무조건시간연장·GameTime조작은 제안하지 않는다. 이번에는 해당보완과 실제시험을 수행하지 않았다.

재개16 BRAKE_ONLY 제한actualPASS와 과거06/08/12/14 NOT_PASSED 그대로 유지. 정상FOLLOW NOT_RUN/M4미완료/재개12RGBtimeout·Unreal근본원인OPEN. V1·과거V2/문서·미커밋 및 실제원본 보존, commit/push/Notion0. 근거: [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-17/preflight-result.json` 및 `preflight-check.log`.

---

## 2026-10-13 — M4 재개16: 마찰 Actor 단일 정리·전체 World 복원 실제 PASS

**예. 실제 CARLA에서 공식 마찰 Actor를 정확히 한 번 제거했고 전체 신규 Actor 잔존 0, 실제 센서 준비, 동일 World 복원, 서버 정상 종료를 모두 확인했다. 이번 PASS는 BRAKE_ONLY 단일 진단에 한정한다. 정상 FOLLOW는 NOT_RUN이며 M4 전체는 미완료다.**

- 새 Run `m4sr-20261013-town02-brake-only-16`, 서버1회/PID19856, 무가속 시나리오1회. Apply1/Restore1 각 exit0, runtime·supervisor·최상위 exit0. 추가 실행/재시도0.
- 공식 `ChangeRoadFriction.update()`(고정 SR atomic_behaviors.py:309)가 반환한 `static.trigger.friction` Actor116, World`2958089363121415066`를 이번 세션 소유로 등록했다. 초기111개 및 Provider pool112/113에 미포함임을 확인했다. ID는 이번 실제 반환값이며 재개14/12와 같은 객체라는 뜻이 아니다.
- manager START→RETURN→등록 핸들 destroy START 1회→RETURN true→최종 World readback ABSENT. 초기111개→최종111개, 초기 ID/type 집합 일치, 신규잔존0/초기누락0; 차량·보행자·센서도 각각0. 중간120개/PENDING_FINAL_READBACK은 보존하며 최종111개와 구분한다.
- 두 차량 안정화1.30 simulation초/연속1.00초 PASS. GNSS/IMU/RGB/Radar 각2 callback(frames118145/118146), 4-origin·front readiness PASS, Radar60/67점. 실제 RGB 요청1 왕복1.403661279초<2초, predict1.343494804초. warmup0, worker421 EOF→wait→exit0/kill0. 센서 물리값 전부나 정상 FOLLOW 인지성능 검증은 아니다.
- 양의 throttle0: full brake API31회·실제 제어 readback29회 모두 throttle0/brake1. FOLLOW0. 초기 Town02, A~E World`2958089363121415066` 동일, 제공된 프로젝트/SR Client의 load/reload 시도·전달0, 복원load0. settings/weather 일치·view오차0, 서버 종료 전 RPC 확인 PASS.
- 서버 exit0/강제종료false, 관련 프로세스·포트0. 해당 구간 Application Error/WER 기록0, 앱별 새 덤프0으로 이번 충돌 관측 없음. 방화벽2개 ActiveStore/PersistentStore와 WER 독립 원복 확인 PASS.

이번 소스 변경은 새 `m4-resume16`/Run ID/예산 연결(`scenario_runtime.py`, `invoke_m4_scenario_session.ps1`)뿐이다. 재개15 PacedWorld 구현 불변 및 기존25 PASS를 재사용하고 새 Python 승인경계·PowerShell dispatch/parse 검사만 통과했다. 공식SR/XOSC/코어/PI/센서/2초/ActorPreparation 불변. 실제 `result.json`의 외부정리 대기 상태 원문은 그대로 두고 후속 종료영수증을 합친 별도 `actual-assessment.json`으로 제한 PASS를 판정했다.

다음 하나: **새 사용자 승인 후 동일 Town02에서 정지 선행차에 센서 기반 FOLLOW 단일 시험을 검토**한다. 요청상한10km/h(기존 FOLLOW가 추가 제한), 초기gap10±0.5m, 정상접근≥1m, 목표gap3m/최종GT2.5~4.5m, GTgap<2m 안전중단, 센서·GT≤0.2m/s 연속1초, lead준비2초/관측18초, 안전감독 개입은 정상 성공 제외. 이번에는 실행하지 않는다.

재개06·08·12·14 NOT_PASSED 유지. 재개12 RGB timeout 및 재개06·08 Unreal 근본원인 OPEN. V1/과거V2/실행원본·덤프/기존미커밋 보존, commit/push/Notion0. 근거: [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-16/actual-assessment.json`, `results/m4/m4sr-20261013-town02-brake-only-16/`와 `-checks/`, `-server/`.

---

## 2026-10-13 — M4 재개15: 확인된 마찰 Actor 소유권·단일 정리 오프라인 보완

**공식 ChangeRoadFriction이 현재 세션에서 생성한 반환 핸들만 별도 등록하고 manager 정리 시도 이후 한 번 정리하도록 수정했다. 기존 소유권 및 최종 전체 신규Actor 검사는 유지했다. 오프라인25 PASS/exit0, 실제 CARLA 적용은 NOT_RUN이다.** 재개14 actual 전체NOT_PASSED를 소급 변경하지 않는다.

- 변경은 `src/autonomy/adapters/scenario_runtime.py`와 신규 `tests/test_scenario_resume15.py`. `bind_friction_owner`는 고정 공식클래스/소스경로·세션/World·초기Actor목록을 묶는다. `spawn_actor`는 실제 caller code와 인스턴스 클래스가 공식 update와 일치하고 현재세션/World/Actor World 및 Provider 미등록을 확인한 뒤 실제핸들을 `_owned_friction`에 저장한다. ID116/type만으로 소유권을 추정하지 않는다.
- `cleanup_manager_once`는 정리 직전 Provider ID를 보존하고 공식 manager cleanup의 `finally`에서 `cleanup_friction_once`를 호출한다. 정상·일반예외 모두 단일정리를 시도하며 manager timeout이면 추가 Actor RPC를 차단하고 실패를 남긴다. cleanup시 세션/World를 재확인하고 Provider 소유권이 겹치거나 불명확하면 삭제하지 않는다.
- 기존 manager guard + 별도 friction cleanup guard로 재호출/오류 후 재삭제0. 이미 제거된 핸들은 ALREADY_REMOVED, destroy false/예외/소유권불명은 실패. destroy 반환 true도 최종World readback까지 성공으로 세지 않는다. `scenario_lifecycle.py`와 전체신규Actor잔존 gate는 원문불변이다. 새tick/sleep/광범위삭제/공식SR수정0.
- 최종 신규18+관련7=25PASS. 공식 update 메서드만 실제 소스에서 추출해 비활성 대역에 연결했으며 CARLA/SR 전체실행이 아니다. 정상/예외/timeout정리, 초기·타소유Actor보존, 세션/World불일치, API성공후잔존FAIL, 중복destroy방지 및 Runner의 실제 연결 경계를 검사했다. 최초 대역좌표누락·검사선택명오류는 수정하고 실패로그도 보존했다.

다음 하나는 **새 사용자 실행 승인 후 M4Town02 동일World·BRAKE_ONLY 단일 실제진단에서 등록→manager정리→해당핸들destroy 1회→최종전체신규Actor0을 실측**하는 것이다. 새Run/승인·정식Windows준비/원복·기존사전검사 필요. 이번에는 실행승인분기를 추가하지 않았고 서버/Client/RPC/시나리오/추론/UAC/주행0, 정상FOLLOWNOT_RUN/M4미완료다. 첫RGB2초·warmup0·worker종료·ActorPreparation·PI/코어/센서/안전 불변. 재개12timeout과 재개06/08UE원인OPEN, 과거실패원본/V1/과거V2/미커밋보존, commit/push/Notion0.

근거: [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-15/`의 tests-final.log/runtime-change.diff/preservation-check.json.

---

## 2026-10-13 — M4 재개14: 첫 live RGB 성공 / 마찰 Actor 정리 누락 실측 확인

**첫 실제 RGB는 warmup0에서 요청1/frame119734의 predict·응답·부모 검증까지 성공했다(왕복1.385971495s<2s). 이번 timeout은 재현되지 않았으므로 재개12의 초과 단계·원인은 UNKNOWN이다.** **이번 최종 신규잔존 Actor116은 실제 `static.trigger.friction`이며 공식 `ChangeRoadFriction.update()` 직접 생성→Provider 미등록→cleanup 후 잔존을 같은 Run에서 확인했다.** 과거 재개12의 숫자116 정체를 소급 확정하지 않는다.

- 새 `m4sr-20261013-town02-brake-only-14`, 서버1회 PID15728, warmup0/live1/재시도0/FOLLOW0/양의throttle0. Runtime·상위exit1/전체NOT_PASSED는 `ALL_NEW_ACTOR_CLEANUP_NOT_PASSED`이며 추론 실패가 아니다.
- worker420: 모델 import7.435671s/load3.325191s 후 READY(predict0). 첫 live predict1.325228s, 계측 inference구간1.341660s, worker 응답 elapsed1.344163s, 부모1.385971s. 모두 해당 프로세스 monotonic 차이이며 순수 GPU 시간이나 이전 timeout의 소요시간이 아니다. READY→부모 첫요청2.189703s에는 시나리오/Actor 준비가 포함된다.
- GNSS/IMU/RGB/Radar 각각2 callback, frames119733/119734, Radar60/67점, 기존4-origin·front readiness PASS. Actor 안정화1.30s/연속1.00s PASS. 명령경계31회 fullbrake API반환, 실제29회 throttle0/brake1 readback. 정상FOLLOW/센서물리값 전체검증 아님.
- worker는 EOF→wait→exit0/forced=false로 정상종료. kill0. 프로젝트센서6개 및 SR차량2개 최종제거, 초기111개→최종112개(신규116 하나). 생성 직후/정리 직전 SR pool은 [112,113]뿐. 미확인Actor임의삭제0. settings/weather/view PASS와 전체Actor복원 FAIL을 분리한다.
- 초기 Town02, A~E World ID `343718626765867280` 동일, 공급한 프로젝트/SR Client 지도API시도·전달0/복원load0. settings/weather 일치·view오차0. 서버exit0/강제종료false/프로세스·포트0, 이번충돌관측없음/WER덤프0. Apply1/Restore1 각각exit0, 방화벽 Active/Persistent·WER 독립원복PASS.
- 실행 전 최소 보완은 새 승인/Run/예산 연결, 부모 session_id, spawn반환후 frame/time·Provider목록 및 cleanup직전 typed pool 기록/기록실패시cleanup유지다. 관련5검사+추가2대역PASS 및 Python/PowerShell 승인경계PASS; 전체회귀·모델워밍업0. 코어/PI/센서·2초·ActorPreparation·공식SR/XOSC 불변.

다음 하나: **새 지시 후 `scenario_runtime.py`의 `PacedWorld.spawn_actor`/`cleanup_manager_once` 경계에서 확인된 ChangeRoadFriction 생성 핸들의 소유권 등록·한 번 정리만 보완**. 광범위 static삭제/하드코딩116/공식SR수정 금지. 첫 RGB timeout은 미재현·원인OPEN으로 보존하고 이번에 warmup/timeout/정리정책을 변경하지 않는다. 정상FOLLOW NOT_RUN/M4미완료/재개06·08·12 NOT_PASSED/Unreal원인OPEN 유지.

실제 원본 `results/m4/m4sr-20261013-town02-brake-only-14/` 및 `-checks/`, `-server/`; 분석·영수증 `results/analysis/2026-10-12-m4-system-integration/resume-14/actual-assessment.json`. 상세 [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md). V1·과거V2·원본/덤프·기존미커밋 보존, commit/push/Notion0. 승인된 단일진단 종료, 추가실행 없음.

---

## 2026-10-13 — M4 재개13: RGB timeout·Actor116 원인 구분 및 최소 계측

**오프라인 분석/최소 수정 완료. 첫 실제 RGB 지연의 내부 원인 UNKNOWN, 부모 failure→즉시 kill에 따른 worker-9 CONFIRMED, Actor116 실제 타입·생성자·정리 책임 UNKNOWN.** CARLA 서버/Client/RPC/추론/주행/UAC/시스템변경0. 정상 FOLLOW NOT_RUN/M4 미완료/Unreal 원인 OPEN 유지.

- READY는 모델 로딩·CUDA sync 완료지만 predict0회. 재개08 저장 warmup10회 합계3.088666s 후 live37.66ms/왕복66.81ms, 재개12 warmup0/첫live frame118851 응답2초 timeout. 개별 단계 시각 부재로 warmup 생략의 인과는 미확정. callback→최초센서정리2.298965934s는 순수추론시간이 아니다.
- 기존 실패분기는 협조적 EOF 이전에 즉시 kill한다. 정상 종료는 EOF/최대3초/fallback kill. 이 동작·실시간2초 기준을 유지하고 실제 EOF/wait/kill 이유와 시각을 기록한다. 강제종료를 정상PASS로 세지 않는다.
- 공식SR은 이 XOSC에 명시 EnvironmentAction이 없어도 기본friction1.0 Actor를 생성하며 pool에 미등록한다(코드/대역 확인). 역사적116과의 직접 대응은 LIKELY 가설. 임의destroy 없이 생성호출부·타입/ID와 최종 전체Actor목록을 기록하고 신규잔존/증거누락을 전체성공 차단에 반영했다. settings/weather/view 복원은 별도 판정.
- 변경: scenario_detector_process/worker의 단계 sidecar·READY 의미, scenario_lifecycle의 typed inventory, scenario_runtime의 spawn 계측·전체Actor gate. 코어/PI·센서·ActorPreparation·World/tick·모델·공식SR/XOSC 불변. warmup 자동추가0, 2초완화0.
- 최종 **44 PASS(신규10+관련34), exit0**, CARLA/ML 없는 IPC/대역 검사. 첫 기록 pid 충돌(errors18)과 수정,42PASS,추가IO보호후44PASS 로그를 모두 보존했다. 오프라인PASS가 actual 장애 해결은 아니다.

다음 하나는 **새 지시에 따른 동일World 무가속 계측 진단**이다. 첫 추론 단계와 실제 마찰Actor 생성/정리 책임을 식별하며, 전체 정리 문제가 해결됐다고 가정하지 않는다. 새 Run/정식 환경준비·기존 안전게이트 필요, FOLLOW는 차단한다. 이번에는 추가 실행하지 않는다.

재개12의 초기Town02/동일World/안정화/settings-weather-view/서버exit0/Windows원복 PASS와 전체NOT_PASSED, 재개06/08 실패 원본을 그대로 유지한다. V1 원문·과거V2·미커밋·actual/덤프 보존, Git HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. 상세: [기존 M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-13/`.

---

## 2026-10-13 — M4 재개12: 종료코드 수정·동일 Town02 World 복원 PASS / 센서 준비·전체 Actor 정리 미완료

**PowerShell 반환 오류는 실제 경로에서 해결됐다. 초기 Town02와 A~E 동일 World, 차량 안정화, settings/weather/view 복원, 서버 정상 종료 및 Windows 원복은 PASS. 실제 센서 준비와 전체 신규 Actor 정리는 미완료여서 전체 NOT_PASSED다.** 정상 FOLLOW NOT_RUN/M4 미완료 유지.

새 `m4sr-20261013-town02-brake-only-12`, Apply1/Restore1 각각exit0·독립readback PASS, 서버1회 PID24488/exit0·supervisor0·프로세스/포트0. Runtime1/상위1은 실제 `DETECTOR:BACKEND_TIMEOUT` 실패 전달이며 이전 미정의 `$LASTEXITCODE` 오류가 아니다. 재시도·양의throttle·정상주행0. 실제map `Carla/Maps/Town02`, A~E 모두 World ID `10247883297819353136`, 프로젝트/SR Client map API 시도·전달0/복원load0.

ActorPreparation1.30s/안정연속1.00s PASS·수평변위0. GNSS/IMU/RGB/Radar 각각2 callback(frame118850/118851), Radar60/67점. 첫 실제RGB 추론이 기존2s 응답제한을 초과해 센서readiness FAIL/4-origin 최종readiness 미확인, 저장RGB warmup0. 워커420은 종료-9/forced_kill, alive=false로 종료됐지만 정상정리FAIL. 센서·명시소유 차량/충돌센서8개는 제거, vehicle/walker/sensor 최종0. 다만 초기없던 **Actor116이 최종목록에 남아 전체 신규Actor잔존0 FAIL**. 타입·소유권 실측 미기록이며 공식 ChangeRoadFriction이 static.trigger.friction을 직접 spawn하는 코드와 관련 가능성만 있다(가설).

중간목록 차량2/센서6은 PENDING으로 보존하고 뒤 최종범주0과 구분했다. settings/weather 일치·view 위치/각오차0·같은World RPC readback은 PASS지만 모든 환경Actor 복원 완료로 확대하지 않는다. 이번 서버 충돌 관측없음·WER덤프0, 재개06/08 NOT_PASSED 및 Unreal 근본원인OPEN 유지.

실제 `resume-12/invoke-admin.ps1` 성공시exit0/실패자식code보존, `run-once.ps1`은 별도 PowerShell 자식의code를 직접수집. 실제helper/parent 대역8PASS 및 새승인분기PASS; 전체회귀·저장RGB재추론0. runtime/supervisor는 새승인·Run/예산 바인딩만 추가, 코어·PI·센서·Launcher기본/공식SR/XOSC/렌더/수치 불변. V1·과거V2·actual/덤프·미커밋 보존, commit/push/Notion0.

다음 하나: **저장 근거로 첫 실제RGB 응답 timeout과 추가Actor116의 생성·정리 소유권을 오프라인 점검**. 한 번 더 실행하거나 timeout/센서기준을 완화하지 않는다. 정상FOLLOW 재개는 아직 보류. raw `results/m4/m4sr-20261013-town02-brake-only-12/` 및 `-checks/`, `-server/`; 파생판정/검사/Windows영수증/보존대조 `results/analysis/2026-10-12-m4-system-integration/resume-12/`. 상세는 기존 M4 시스템통합 보고서 상단.

---

## 2026-10-13 — M4 재개11: UAC Apply·Restore PASS / 실행 보조 종료코드 전달 오류 / CARLA NOT_RUN

**이번에는 UAC를 통과했지만 실제 초기 Town02·동일 World 유지·Actor 정리·World 설정복원·서버 정상종료는 확인하지 못했다(NOT_RUN).** 새 `m4sr-20261013-town02-brake-only-11`의 Apply 관리자 프로세스 exit0/설정 적용·내부 readback PASS 후, 상위 스크립트가 미정의 `$LASTEXITCODE`를 읽다가 중단했다. 관리자 작업 실패가 아니라 성공 반환 전달 오류다. 정식 Restore도1회/exit0으로 완료하고 별도 독립 readback PASS를 확인했다. 서버·Client/RPC·Actor·센서·추론·양의throttle·정상FOLLOW·자동재시도0.

새 승인ID/Run/예산 연결만 runtime·supervisor에 추가; 재개10의 World/센서/안정화/제동 로직 및 Launcher 기본값 그대로. 새 승인 분기와 금지 범위 검사 PASS, 기존5PASS는 재실행 없이 재사용. 성공 helper의 명시적 `exit 0` 누락→StrictMode 오류를 작은 별도 PowerShell 대역으로 재현하고 `exit 0` 추가 시 반환 성공을 확인했다. 실제 호출 원본은 보존했으며 수정 대역으로 UAC/서버를 다시 호출하지 않았다.

방화벽 두 규칙은 양 저장소에서 원래 Any·DeferToUser 등 모든 필드 복원, 앱별 WER 키 제거, 관련 프로세스·포트0 독립확인. 새 덤프폴더의 쓰기 확인 파일은 보존. 상위 `execution-closed.json`의 ApplyExit/RestoreExit null은 전달 오류이며 실제 관리자 자식 exit0과 구분한다. 준비 완료 approval·서버 예산·runtime 원본은 생성되지 않았다.

다음 하나: **다음 실행 보조 스크립트에 성공반환 `exit 0`을 적용한 뒤 새 승인·새 기록으로 동일 무가속 진단**. 이번에는 추가 UAC/서버 재시도 없이 종료. 재개06/08 NOT_PASSED·Unreal 원인 OPEN·정상FOLLOW NOT_RUN/M4미완료 유지. V1·과거V2·raw/덤프·미커밋 보존, commit/push/Notion0. 재개10의 OS 취소 메시지는 직접 취소자나 창 표시 여부의 증거가 아니며, 사용자가 창을 놓쳤을 가능성도 미확정이다. 이번 UAC 통과를 모든 원격접속 방식의 호환성 증명으로 해석하지 않는다. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-11/`, 상세 보고서 상단.

---

## 2026-10-13 — M4 재개10: UAC 취소로 실제 진단 NOT_RUN

**실제 초기 Town02·동일 World·센서 준비·정리·설정 복원·서버 종료는 이번에 확인하지 못했다.** Windows 권한 요청이 `사용자가 작업을 취소했습니다`로 종료되어 설정 적용 전 차단됐다. 새 계획 Run `m4sr-20261013-town02-brake-only-10`, UAC Apply 요청1회, 상위 실행 exit1/`DIAGNOSTICS_APPLY_FAILED`; 서버·Client/RPC·Actor·센서·추론·정상주행·양의 throttle·자동 재시도 모두0. 서버 exit은 없음(NOT_RUN).

사후 독립 readback PASS: 방화벽 두 규칙의 PersistentStore/ActiveStore 모두 원래 Any·DeferToUser와 일치, CARLA WER 키·이번 덤프폴더 없음, 관련 프로세스·TCP/UDP 포트0. 설정을 적용하지 않았으므로 원복 호출도 NOT_RUN이며, 이를 실제 원복시험 PASS로 부르지 않는다.

실행 전 최소 보완: A~E의 서버 World.id·지도·frame·simulation time 기록과 동일성 검사, 공급한 SR/프로젝트 Client의 지도 변경 API 시도 기록·호출 전 차단, 재개10 저장 RGB 워밍업 생략, 새 승인·Run ID·서버1회 예산 분리. 관련 Python5PASS/exit0 및 PowerShell 구문·승인 분기 PASS. 코어·ActorPreparation·BRAKE_ONLY 최종 경계·센서 기준·Launcher 기본값 불변. 실제 적용효과는 미검증이다.

다음 하나: **새 재개 지시가 있을 때 정식 UAC부터 같은 무가속 M4Town02 진단을 새 기록으로 수행**. 현재 권한창 반복 요청·서버 실행0, 정상 FOLLOW 준비완료 판정 불가. 재개06/08 NOT_PASSED·World복원 NOT_VERIFIED, Unreal 원인 OPEN, M4미완료 유지. V1·과거V2·실제 원본·기존 미커밋 보존, commit/push/Notion0. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-10/`의 `preparation-assessment.json`, `admin-apply-result.json`, `execution-closed.json`, `post-cancel-readback.json`, `boundary-tests.log`, `preservation-check.json`.

---

## 2026-10-13 — M4 재개09: Town02 초기 실행 구조 준비 / native 충돌 원인 OPEN

**A안 준비: 실제 초기 Town02 → 공식 SR 같은 World → Actor·센서 정리 → 지도 재로딩 없이 초기 settings/weather/view 복원. 적용/crash회피 NOT_RUN, 근본원인 OPEN.** 기존 Legacy 기본값과 복원 판정 유지. 새 M4Town02 명시 profile은 run별 Engine INI 사본의 두 기본 map key만 변경하여 UE4 EngineIni 인자로 전달하고, 첫 실제 지도 Town02 및 초기/시나리오/종료 World ID를 엄격히 확인한다. 다르면 시나리오 차단·fallback load 없음. 설치 파일/렌더/코어/PI/센서 기준 수정0.

재개06/08 동일PDB·offset0x2331d26·지형렌더링함수/PCallStack, 접근주소는 다름. 복원 START 뒤 RETURN없음은08 직접근거이고06 실패API는 미확정. Ego135 즉시경고와 약55.9ms뒤 최종목록0 모두 보존. 개별destroy/조회frame/is_alive는 과거NOT_RECORDED. 새 코드는 중간PENDING와 최종잔존을 분리하고 map/WorldID/조회 전후frame/is_alive 기록; 최종잔존·서버소실은 계속 차단/NOT_VERIFIED. 추가tick/sleep/destroy0.

최종 scoped Python17PASS(신규9+기존8), PS신규13/Legacy26 assertions PASS, exit0. 최초기존대역 manager누락·XML UTF16 분석오류와 수정 로그 보존. 실제CARLA/RPC/추론/UAC/시스템변경0. V1 SHA256 fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94/519340bytes·과거V2·raw/덤프·미커밋 보존. HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0.

다음 하나: **새 승인 후 M4Town02 초기 지도 적용·무가속 정리/설정복원 단일진단**. 초기map불일치면중단, 기존08승인/예산재사용금지. B기존두전환은Legacy유지/비권고, C서버종료대체는계약변경이므로미구현·별도승인필요. 재개06/08 NOT_PASSED/World복원NOT_VERIFIED·정상FOLLOW NOT_RUN/M4미완료 유지. DDS기존PASS·속도제어PAUSED/C1–C3FAIL/C4actual미검증·환경B CLEAR/EXECUTE NOT_READY 유지. [상세](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md) 상단, 근거 `results/analysis/2026-10-12-m4-system-integration/resume-09/`.

---

## 2026-10-13 최신 — M4 재개08 무가속 안정화·실제 센서 PASS / 초기지도 복원 중 재충돌

**전체 NOT_PASSED. Actor 안정화 PASS, 실제 센서 준비 PASS. 프로젝트 센서·워커 정리 PASS/지도복원 직전 Actor목록0 확인. World복원 NOT_VERIFIED·정상서버종료 FAIL. 정상 FOLLOW NOT_RUN/M4 미완료.**

새 `m4sr-20261013-brake-only-08`, 서버1회/PID22756, 정상주행0·throttle양수0·재시도0. 명시적 BRAKE_ONLY로 기존 코어 미시작, 최종 적용0/1·실제명령29회 readback 확인, fullbrake32회 API반환(생성시1+경계31). 원래ActorPreparation 그대로: frame55090/t4.082524→55116/t5.382524, 준비1.30s에두차량3D≤.2m/s연속1s 달성. 안정구간시작55096/t4.382524, 수평변위둘다0. 이후 GNSS140/IMU141/RGB142/Radar143 각2/2(frame55117/55118), 4-origin READY, Radar반사점60/67. 실제RGB RF-DETR1회 SUCCESS(37.66ms/왕복66.81ms), 저장RGB warmup10회와분리. 기존lead선택 gap10.01816m·지원점37·ambiguity_present=true. 정상FOLLOW 성능 검증은 아님.

프로젝트센서6개 stop/destroy 오류0·worker408 exit0. SR cleanup 직후 Ego135잔존 readback 경고는 유지하고, 뒤 최종vehicle/walker/sensor0을 별도 확인. 멱등close재호출≠중복Actor삭제. 초기 `Carla/Maps/Town10HD_Opt`/settings/weather/view/Actor원값 저장 후 Town02공식 로딩. `RESTORE_LOAD_INITIAL_MAP` UTC10:39:10.590 START 뒤 RETURN없음, runtime139/서버3. 초기지도·설정복원RPC readback NOT_RUN → NOT_VERIFIED; 프로세스·포트0으로 대체PASS금지.

새 Unreal CrashGUID27A4880443DC2E1100E73EB5D366F448_0000, PID22756/TID24304, 0xC0000005 read0xffffffffffffffff. 재개06과같은PDB/offset0x2331d26 → FLandscapeRenderSystem::FGetSectionLODBiasesTask::AnyThreadTask+0x76. 근본원인OPEN; 이번Clienttimeout기록없음/native139, 충돌선후정밀시각미확정. 새600062byte덤프·CrashContext별도해시보존. WER덤프0/Application이벤트0과구별. Windows Apply/Restore각UAC1회exit0, 양방화벽저장소 원래Any/DeferToUser·WER키제거 독립PASS, 프로세스/포트0.

관련오프라인20PASS, 최초fixture/사후분석RGB채널hash오류보존. 변경: scenario_actuation/session/sensors/runtime·invoke_m4_scenario_session·test_scenario_resume08(무가속진단/기록/서버1회경계만). 코어·PI·기존센서/안전기준·XOSC불변. 상세 [M4_SYSTEM_INTEGRATION_2026-10-12.md](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md) 상단. 실제raw `results/m4/m4sr-20261013-brake-only-08/` 및-checks/-server, 파생assessment/새crash/검사/원복/보존대조는 `results/analysis/2026-10-12-m4-system-integration/resume-08/`.

다음하나: **새 충돌원본으로 World지도복원 native crash 및 즉시Actor readback 경고를 오프라인 검토**. 지금추가실행금지/정상FOLLOW재개보류. 재개06NOT_PASSED·M4미완료·DDS기존PASS/실제경로미경유·속도제어PAUSED/C1–C3FAIL/C4actual미검증·환경B CLEAR/EXECUTE NOT_READY유지. V1원문·과거V2·기존미커밋·actual원본보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce/commit·push·Notion0.

---

## 2026-10-13 최신 — M4 재개07 오프라인 수정 / 지형 렌더링 충돌 유발 원인 OPEN

**새 서버/Client·RPC/tick/센서·주행/UAC/시스템변경0. 재개06 NOT_PASSED, 정상 FOLLOW NOT_RUN, Actor전체정리·World복원 NOT_CONFIRMED 유지.**

확인된 준비문제: 공식 z0.5+0.2 spawn 후 `ProposalLoop.step(WAITING_FOR_FIRST_TICK)→record→ScenarioActuation.step/_supervise`가 안착확인 없이 lead3D속도1.47m/s를 정지위반으로 차단했다. t_sim4.20s는 Actor나이가 아니다. M4 actual Runner에 ActorPreparation을 필수연결: fullbrake 중 두차량3D≤0.2m/s 연속1s/제한2s, 기존배치·도로범위/수평이동·유한값 검사, 이후 센서생성→기존ReadinessGate→lead준비→core. SR tick 단일소유/추가tick0, GT는 준비감독만. 정상 STATIONARY_LEAD_MOVED·FOLLOW/Baseline/센서·평가기준 불변.

새 덤프분석: 로컬 PDB GUID/Age가 덤프와 일치. 0xC0000005 read0x1000002e0, exe+0x2331d26 = **FLandscapeRenderSystem::FGetSectionLODBiasesTask::AnyThreadTask+0x76**, thread16828 TaskGraphThreadNP4/PID15136. 저장된 RenderThread도 지형 렌더링 경로. 발생함수는 확정, 최초 잘못된 참조를 만든 원인은 OPEN. cleanup/World전환 인과·OOM/GPU오류 미확정, 이전0xC0000409와 별개. 새설치/심볼다운로드/덤프외부전송 없음.

정리수정: SR manager/provider1회, Provider가두차량삭제 단일소유, cached Ego2차삭제 차단 및 Actor재조회. 프로젝트는 센서/워커만 정리. World최종복원 runtime단일소유/지도로드뒤World재취득/기존비교필수. 각호출 UTC·monotonic·PID·thread START/RETURN/FAIL 기록. 서버응답소실은 RESTORE_NOT_VERIFIED_SERVER_UNAVAILABLE, native abort result부재는 INCOMPLETE_NO_RESULT로 별도 기록(과거raw수정0). 프로세스/포트0≠World복원PASS.

최종 **Python17PASS + PowerShell복원판정3/3PASS·구문PASS**, 명시적 대역/새actual검증아님. 최초fixture오류도 보존, 전체76반복0. 수정: scenario_preparation/lifecycle 신규, scenario_actuation/session/runtime, invoke_m4_scenario_session, 관련tests. 보고서 [M4_SYSTEM_INTEGRATION_2026-10-12.md](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md) 상단. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-07/`의 dump-analysis.json/inspect_dump.py/tests-final-17.log/supervisor-tests.log/보존대조. 실제원본은 resume06/동일Run의-checks/-server 및 unreal-crash 그대로.

다음 하나: **새 승인 전 무가속 Actor안정화→센서준비→정리·World복원 단일진단 범위 검토**. crash해결/정상FOLLOW재개가능으로 선언하지 않음. 이번지시로추가실행금지. V1 SHA256 fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94/519340bytes, 과거V2·기존미커밋·raw/FAIL 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce/commit·push·Notion0. DDS기존PASS·실제경로미경유/M4미완료·속도제어PAUSED/C1–C3FAIL/C4actual미검증/환경B CLEAR·EXECUTE NOT_READY 유지.

---

## 2026-10-12 최신 — M4 재개06: Town02 진입 / 준비중단·서버충돌 / World복원 미확인

**전체통합 NOT_PASSED. 공식 Town02 지도·Actor/센서 생성까지 실행했지만 정상 센서 FOLLOW 주행은 NOT_RUN.** 새 `m4sr-20261012-stopped-lead-06`, 서버1회(PID15136), 양의throttle 적용에 따른 주행시도0, 추가실행0. 실제관찰 NOT_CONFIRMED. 초기raw `Carla/Maps/Town10HD_Opt`→공식 XOSC 로딩후 `Carla/Maps/Town02`, 양쪽버전0.9.16/검사PASS. 초기 World 원값은 이번세션에서 저장했다.

Ego135/lead136·GNSS139/IMU140/RGB141/Radar142·collision137/138 생성. 초기gap9.9972709269m. frame54625/t4.2025186755s `WAITING_FOR_FIRST_TICK`에서 lead속도 `[0,0,-1.4700001478]m/s`로 기존 `STATIONARY_LEAD_MOVED` 안전중단. Ego도 `[0,0,-2.4500002861]`로 수직낙하 중이었다. 수평속도0이며 정상주행이 아니다. 준비 안정화 전 감독 진입 문제, 기준 완화0. fullbrake4회 API반환, throttle양수0. GNSS/IMU callback0·전방관측0행, 워커는 저장RGB warmup만PASS/실시간인지·LeadSelection·정상Behavior/Controller NOT_RUN. 접근·최종gap·정지속도/시간은 미측정, INVALID/STALE 미평가.

프로젝트센서cleanup 오류없음·worker PID402 exit0. 이후 정리/복원구간에서 같은 서버PID의 Unreal ACCESS_VIOLATION(23:28:39)과 Client TimeoutException/native exit134(23:28:47), 서버exit3 발생. 충돌유발함수는 미확정. `world-after`/복원비교/runtime result 미생성: Actor전체정리·초기World복원 NOT_CONFIRMED, 정상서버종료 FAIL. 사후프로세스/포트0. Windows Apply/Restore 각UAC1회·exit0 및 양쪽저장소/원래주소·포트·DeferToUser/WER제거 독립PASS. **재개04 World복원 미확인 유지.**

WER덤프0이나 Unreal 자체미니덤프595343bytes+CrashContext75102bytes+ini를 동일PID/시간으로 확인하고 해시대조 복사보존했다. `resume-06/unreal-crash/`. 원인 미확정 충돌/World복원 미확인이므로 2번째서버 금지조건에 따라 중단했다. runtime파일 부재를 가짜result로 채우지 않고 `partial-actual-assessment.json`에 부분근거 NOT_PASSED를 별도 기록. supervisor의 기본runtime_status NOT_RUN은 파일부재 표시이며 실제 지도/Actor생성을 부정하지 않는다.

실행전 수정: 새 승인 예산 분리, worker종료를 공식Actor정리/World복원 앞으로 이동. 관련2PASS/승인·예산구문PASS; 기존76/10/저장RGB근거 재사용. 실행후 기준·제어코드 수정0. 다음 하나는 **저장로그·덤프로 초기 Actor 안정화와 정리/복원 장애 오프라인 분석**이며 추가 실행은 새 지시를 기다린다. [보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), raw `results/m4/m4sr-20261012-stopped-lead-06/` 및 -checks/-server, 분석 `results/analysis/2026-10-12-m4-system-integration/resume-06/`. V1·과거V2·기존미커밋·actual/FAIL 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. DDS미경유/M4미완료/속도제어보류·환경B차단 유지.

---

## 2026-10-12 최신 — M4 재개05: 지도 로딩 전 Town02 검사 오류 재현·최소 수정

새 승인 읽기진단1회 `m4sr-20261012-session-diagnostic-05`: 실제 client/server 모두 `0.9.16`, raw map `Carla/Maps/Town10HD_Opt`, 기대 Town02. **MAP_MISMATCH 재현; 공식 XOSC의 지도 로딩 전 Town02를 검사한 순서 문제 확인.** 버전 불일치/표기만의 차이 아님. 재개04 자체 원값은 유실 상태로 유지하며 이번 값으로 소급 채우지 않는다. Launcher의 Town02 인자가 초기 지도를 선택하지 못한 내부 원인은 미확정/Launcher 변경0.

원값·모듈·인터프리터·기대값·phase·Run/session·시각·수집오류를 검사 전 저장. 초기 World는 기존 버전/빈Actor/설정 검사를 유지하며 복원 기준으로 보존하고, 공식 XOSC 지도 로딩 후 Actor·base settings/tick 전에 Town02를 엄격히 검사하도록 M4 경계만 수정했다. 공통 validate_snapshot/PI/센서/평가기준 불변. 최종 관련10 PASS/exit0; 최초 fixture 예상 오류1건·수정내용 보존. 수정후 실제 지도 로딩/주행/복원 NOT_RUN.

서버1회 PID10396·diagnostic/runtime/server/supervisor exit0, 강제종료0·프로세스/포트0. 실제 Client/RPC 조회만 수행; load_world/World쓰기/tick/Actor·센서/추론/명령/주행0. Apply/Restore 각UAC1회·exit0, 두 규칙 양쪽저장소/주소·포트·DeferToUser 및 WER제거 독립확인 PASS. 미복원0, 덤프/해당Windows오류0. 사용자관찰 NOT_CONFIRMED. **재개04 World복원 미확인은 그대로 유지**하며 이번 읽기진단을 복원PASS로 바꾸지 않는다.

다음 작업 하나: 새 승인 후 초기 World 복원근거→공식 Town02 로딩→최종 지도/버전 검사→기존 정지lead 단일시험→Actor/World/서버/Windows 원복 실검증. 자동 추가실행 없음. [상세](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), raw `results/m4/m4sr-20261012-session-diagnostic-05/`, `-checks/`·`-server/`, 분석 `results/analysis/2026-10-12-m4-system-integration/resume-05/`. V1·기존미커밋·actual/FAIL 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. M4 실제통합 NOT_RUN/DDS미경유/전체미완료.

---

## 2026-10-12 최신 — M4 재개04 방화벽 준비/원복 PASS, 실제 주행 전 버전·지도 검사 차단

**사용자 승인 범위 안의 실행에 대해 대화상 준비·관찰 여부를 재질문하지 않는다. 시작 전 알림 후 기술적 준비 조건과 정식 OS·도구 권한 절차에 따라 진행한다. 실제 사용자 관찰 여부는 확인하지 않은 사실로 남긴다.**

새 `m4sr-20261012-stopped-lead-04`: 승인된 기존CARLA 두 규칙을 Block→주소/포트 제한으로 적용하고 양쪽 저장소/앱WER/쓰기권한 readback PASS. 기존 서버 준비 게이트와 창 표시 PASS. **서버1회/주행시도0.** 실제 WSL RPC의 SessionObserver가 반환한 초기 상태를 기존 validate_snapshot으로 검사하던 중 `Session version/map mismatch`로 중단했다. 당시 초기 상태를 검증 뒤에 저장하도록 되어 있어 client_version/server_version/map 중 무엇이 달랐는지는 **미확정**이다. Town02 불일치라고 단정하거나 검사를 완화하지 않는다.

공식 ScenarioRunner 객체 생성과 별도 RF-DETR worker READY·저장RGB 워밍업은 실행됐다. 공식 XOSC 런타임 파서/시나리오Actor/실제센서/LeadSelection/차량명령/정상접근·정지는 NOT_RUN. 저장RGB 워밍업은 새 실시간 센서 인지가 아니다. 서버 PID6600 exit0, worker PID409 exit0, runtime exit1; 남은 차량·보행자·센서 목록 및 관련 프로세스·포트0. World 복원 실증은 false/미확인으로 유지한다.

종료 후 주소/포트→DeferToUser→앱WER 제거 순서 Restore exit0, 독립 Active/Persistent 백업 대조 PASS. 미복원 설정 없음, 덤프 폴더 보존/덤프0. 종료 집계 중 `supervisor-exit.json` 파일명 충돌도 발생해 원본 집계의 supervisor_exit_code는 null이고 finalize **NOT_PASSED/exit1**이다. 이는 주행 성능 FAIL이 아니다. 서버 exit0 원본과 집계 오류를 구분한다.

실행 종료 후 원본을 보존하고 기록 경계만 수정: 초기 snapshot은 검증 전에 저장(기존검사 유지), 부모의 supervisor 종료파일은 supervisor-process-exit.json으로 분리. 각각 오프라인1검사 PASS. 방화벽 순서/부분실패/동시변경5사례 대역PASS, 기존76 PASS·저장RGB2장 실제추론 근거 재사용. 두 번째 서버는 원인 미확정/World 복원 미확인 상태에서 시작하지 않았다. 소스 수정 후 재실행0.

다음 작업 하나: 실제 초기 client/server 버전·지도값을 먼저 보존하는 제한된 연결 진단으로 불일치 항목을 확인하고 동일 Town02 준비 경로의 최소 수정 여부를 결정한다. 새 실행은 해당 범위의 사용자 지시가 필요하며 일반적인 준비 질문은 하지 않는다. [보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), raw `results/m4/m4sr-20261012-stopped-lead-04/`, Windows `...-checks/`·`...-server/`, 준비/원복 `results/analysis/2026-10-12-m4-system-integration/resume-04/`. V1·기존미커밋·actual/FAIL 보존. DDS 미경유/M4 미완료, commit/push/Notion0. 아래 과거 원문 보존.

---

## 2026-10-12 최신 운영 지침 및 M4 재개03 결과

**사용자 승인 범위 안의 실행에 대해 대화상 준비·관찰 여부를 재질문하지 않는다. 시작 전 알림 후 기술적 준비 조건과 정식 OS·도구 권한 절차에 따라 진행한다. 실제 사용자 관찰 여부는 확인하지 않은 사실로 남긴다.** 이번 사용자는 이전 원격 접속 중 다른 작업을 하느라 관리자 창을 확인하지 못했다고 설명했다. 과거 취소 반환을 의도적인 취소나 창 미표시 증거로 해석하지 않는다. 아래 과거 관찰 재질문 방침은 최신 지시로 대체됐다.

새 `m4sr-20261012-stopped-lead-03` 승인으로 준비 적용 UAC1회가 허용되어 스크립트가 실제 실행됐다. 그러나 기존 CARLA 두 방화벽 규칙의 `EdgeTraversalPolicy=DeferToUser`와 추가 주소/포트 조건의 제약으로 첫 주소 변경이 거부됐다. Apply exit1, WER 앱별 키/덤프 폴더만 부분 생성. **기술적 준비 차단 / CARLA·RPC·주행0 / actual NOT_RUN.** 관리자 준비 검사가 EdgeTraversalPolicy를 사전에 확인하지 못한 누락이며 자율주행 성능 실패가 아니다.

승인된 Restore를 별도 정식 UAC로 실행(exit0)하고 독립 읽기로 검증했다. WER 앱별 키 없음, 두 규칙 Active/Persistent 값 원래 Any와 DeferToUser 유지, 관련 프로세스·포트0. 덤프 폴더에는 41byte 쓰기검사 파일만 보존; 충돌 덤프 없음. 미복원 설정 없음. 적용 재요청0, 서버0/주행0이라 runtime/finalize 미실행이다.

실제 관찰 확인을 위조하지 않도록 Python/PowerShell 승인 경계에 같은 Run ID·사용자 지시 해시를 가진 명시적 면제만 추가했다. `observation_ready:false`, `observation_status:NOT_CONFIRMED`; 실행·수치·진단·세션·센서·안전 게이트 유지. 기존76 PASS/저장RGB2장 추론 재사용. 변경 경계 Python2검사 및 PowerShell14사례 PASS/exit0, 코어·센서·모델·평가기 불변.

다음 작업 하나: 기존 정확한 CARLA TCP/UDP 두 규칙만 `EdgeTraversalPolicy`를 시험 중 `Block`으로 변경하고 종료 시 원래 `DeferToUser`까지 복원하는 추가 범위를 확정한 뒤, 준비 스크립트의 사전검사/백업/원복을 함께 수정한다. 이번에는 해당 속성 변경을 적용하지 않았고 동일 Apply를 반복하지 않는다. 주소172.29.80.1↔172.29.86.81·로컬2000–2002/기존 시험수치는 유지한다. 현재 스크립트를 그대로 반복 실행하지 않는다.

[보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-system-integration/resume-03/`: `admin-apply-result.json`, `diagnostics-settings/apply-error.json`, `partial-apply-readback.json`, `admin-restore-result.json`, `post-restore-readonly.json`, `execution-closed.json`. V1·기존 M3/M4·actual 원본·FAIL 보존, commit/push/Notion0. DDS 미경유/M4 전체 미완료. 아래 기록은 과거 원문이다.

---

## 2026-10-12 21:20 KST 최신 — M4 재개 준비 / Windows 관리자 취소 반환, actual NOT_RUN

새 재개 지시와 현재 관찰·WER/방화벽 변경·원복 승인을 받았으나, 정식 Windows 관리자 확인 1회가 21:19:25 KST에 “사용자가 작업을 취소했습니다”를 반환했다. 이것은 Windows 반환값이며 사용자가 창을 직접 취소했는지 또는 다른 이유인지는 확인하지 않았다. 같은 창 재요청·우회 없이 이번 실행을 종료한다. **서버0/Client·RPC0/센서·추론·명령 적용0/주행 시도0. 실제 통합은 NOT_RUN이며 자율주행 성능 FAIL이 아니다.**

새 Run ID `m4sr-20261012-stopped-lead-02`. 보류 이후 실행 코드·설정 변화가 없어 기존 핵심76 PASS와 저장RGB2장 실제 추론을 재사용했다. 이번 코드 변경은 `scripts/prepare_m4_diagnostics.ps1`의 명시적 RunId 인자·해당 덤프 경로 분리뿐이며 구문/읽기 Plan PASS. 관리자 실행은 시작되지 않았다. 취소 후 재확인: 앱별 WER 키 없음, 기존 두 규칙의 Active/Persistent 값 유지, 새 덤프/설정영수증/실행 폴더 없음, 관련 프로세스·포트0. **원복 불필요(적용0)를 읽기로 확인했으며 실제 Restore 실행 PASS로 기록하지 않는다.**

[상세 보고](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), 근거 `results/analysis/2026-10-12-m4-system-integration/resume-02/`의 `admin-apply-result.json`, `post-uac-readonly.json`, `execution-closed.json`. 원본 runtime/result가 없으므로 finalize는 미실행. 다음은 사용자 재지시 후 Windows 관리자 확인 완료 가능 여부를 확인하고 같은 단일시험을 재개하는 것이다. 이번 승인파일·관찰 답변을 무인 후속 실행에 재사용하지 않는다. 기존 V1·M3/M4·actual 원본·이전 보류/UAC 기록·FAIL 보존, commit/push/Notion0. DDS 미경유이며 M4 전체 완료 아님.

---

## 2026-10-12 최신 결정 — 사용자 요청으로 실제 실행 보류

사용자가 **“이번에는 실행 보류·현재 결과 저장”**을 선택했다. 관리자 권한 확인창을 다시 열지 않고 CARLA 서버·Client/RPC·주행을 수행하지 않는다. 기존 승인·관찰 준비 답변은 보류 이후의 새 실행에 재사용하지 않는다. 추후 실제 실행은 새 재개 지시와 관찰 준비 확인 이후에 검토한다.

완료된 코드·핵심76 PASS·저장RGB2장 실제 추론 결과를 보존한다. 실제 CARLA 통합/정상 정지는 NOT_RUN이다. 직전 읽기 확인에서 WER/방화벽 변경 없음, 서버·관련포트0이며 이번 답변 이후 설정·코드 변경과 추가 시험도 없다. 아래의 권한창 재요청 대기 문구는 과거 상태다.

---

## 2026-10-12 최신 — M4 실행 경로 구현·실제 저장 RGB 추론 완료 / Windows 관리자 확인 차단

센서→별도 실제 인지 worker→기존 FOLLOW/Behavior/Baseline→독립 안전감독→단일 actuation→평가·정리·World 복원·소유 서버 종료를 코드로 연결했다. 기본 actuation은 비활성이고 새 상위 진입점/같은 session/승인 및 Windows 준비 영수증이 있어야 켜진다. 기존 XOSC/성공 설정은 유지한다. 실제 SR 주행에 DDS는 포함하지 않는다.

- 기존/신규 핵심 **76 PASS/exit0**, 공식 XSD/ActorControl hook PASS(명시적 대역). 실제 SR import와 기본 비실행 Plan PASS. **전체 runtime parser·실제 CARLA 센서/명령 적용/정상 정지 NOT_RUN**.
- 별도 M3 환경에서 기존 D2 RGB2장 실제 RF-DETR 추론·반환2/2 PASS. 원본 frame/time/센서/해시와 좌표 보존, worker exit0. 실제 주행 근거로 해석하지 않는다.
- 사용자에게 요청10km/h, 초기gap10±0.5m, 정상접근≥1m, 목표gap3m/최종GT2.5–4.5m, 최소GT2m중단, 양쪽속도≤.2m/s·1초, lead준비2초/관측창18초와 관찰준비를 **이번 답변으로 확인**했다. 기존 기본20km/h·PI/감속/센서 기준은 유지한다.
- CARLA 전용 WER+기존방화벽2개 제한 및 종료후원복도 승인받았다. 그러나 Windows UAC가 취소를 반환해 **설정 적용0·서버0·Client/RPC0·주행0**. `diagnostics_ready:false`. 동일 권한 확인 창을 다시 열지 사용자 답변을 기다린다. 과거 승인이나 취소를 우회하지 않는다. 읽기 재확인에서 앱별키 없음/기존규칙 그대로/프로세스·포트0 확인.
- 단독 CLI의 준비 게이트 우회, 오래된 결과, 준비중INVALID/STALE 숨김, 종료후 callback 유입을 차단했다. GT는 독립 평가/veto만. 초기정지·준비/예외/안전제동은 정상 FOLLOW 성공이 아니다.

보고서 [M4_SYSTEM_INTEGRATION_2026-10-12.md](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), 근거 `results/analysis/2026-10-12-m4-system-integration/`. 진입점 `scripts/invoke_m4_scenario_session.ps1`, `scripts/run_m4_scenario.py`; 종료후 `scripts/finalize_m4_scenario.py`로 원본을 바꾸지 않고 판정 병합. 서버최대2/정상주행1 예산은 아직 소비0. 다음은 **취소된 Windows 관리자 확인을 재시도할지 사용자 응답**이며 임의 추가 실행은 하지 않는다.

V1·M3/M4 원본·미커밋 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. 속도제어PAUSED/C1–C3 FAIL/C4 actual 미검증/overshoot OPEN/환경B CLEAR·EXECUTE NOT_READY 유지. 설치·commit/push·Notion0. 아래 기록은 과거 상태이며 소급 수정하지 않는다.

---

## 2026-10-12 최신 — M4 격리 SR 환경·공식 Ego hook 오프라인 연결

**새 WSL Python3.10 환경 준비, 핵심50 PASS/exit0, 공식 controller hook·XSD PASS. 실제 SR runtime parser/센서/추론/주행은 NOT_RUN이며 현재 실제 주행 진입점은 NOT_READY다.**

`/home/taeho/.venvs/m4-scenario-runner-0916`에 공식 v0.9.16 요구와 Linux CARLA0.9.16을 격리 설치했다. numpy1.24.4, py-trees0.8.3, xmlschema1.0.18 및 pip check/import PASS. 기존 Windows Python·WSL ROS2·M3 인지 환경 변경 없음. 새 venv 파일합계577,157,888bytes. 공식 SR 소스94ff3b8a 유지.

같은 Town02 정지lead XOSC의 AssignControllerAction→공식 ActorControl→프로젝트 ScenarioController→ScenarioSession/센서 lease→기존 SensorFollowControl/Behavior/Baseline Controller를 연결했다. World/Actor/센서/모델 대역으로 공식 등록·호출·reset을 검사했다. Client/RPC/tick/apply_control0, borrowed Ego 제거0, 소유센서4개 정리. 명령은 applied:false로 계산·기록만 한다. SR은 World/차량/tick을 소유하고 프로젝트는 GNSS/IMU/RGB/Radar만 부착·정리한다.

실제 SensorEgoProvider가 이전·현재 GNSS/IMU의 origin4개를 만드는 것과 기존 bridge의2개 가정이 다른 점을 수정했다. 이전39 PASS를 실제 연결 PASS로 소급하지 않는다. READY 전 가속 차단, GT/INVALID/STALE/중복tick/중복제어 차단과 중간실패 정리를 검증했다. 정지 평가기는 실제 전진·접근, 센서/GT≤.2m/s 연속1초, 충돌/차체/명령/정리 증거를 요구한다. 접근1m·최종GT간격3m는 새 제안이며 승인false가 기본이다. 초기정지/시간종료는 성공이 아니다.

**남은 조건:** M3 numpy2.2.6 인지 스택과 새 SR 환경의 최소 추론 worker 전달(현재 Backend 주입 계약만 구현), 같은 프로세스의 명시적 session 등록 supervisor, 실제 파서·센서 검증, 독립 안전감독/명령적용 및 GT 평가 수집·World 복원 연결. 모델 worker/actuation/복원을 완료한 것으로 읽지 않는다. 원본 RGB 저장과 NO_CATCH_UP wall pacing도 실제 경계에서 확인해야 한다. 단독 CLI는 UNREGISTERED로 차단된다.

다음은 새 시나리오/추가 정책 대신 서버 덤프 준비·보호 검사와 위 잔여 연결을 포함한 **동일 단일 정지lead 실제시험 준비**를 별도 승인 범위로 진행하는 것이다. 준비 게이트와 새 관찰 확인 전 주행 금지. 이번 CARLA/Client/RPC/추론/주행/commit/push/Notion0. V1·기존 M3/M4 미커밋·actual 원본 보존. DDS5사례PASS, 환경B CLEAR/EXECUTE NOT_READY, Radar 인프라실패/검출미평가, 속도제어PAUSED·C1~C3FAIL·C4actual미검증·overshootOPEN 유지.

[구현·검사·남은 실제시험 조건](docs/M4_SCENARIO_HOOK_OFFLINE_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-scenario-hook/`. 아래는 당시 상태를 보존한 과거 기록이다.

---

## 2026-10-12 최신 — M4 ScenarioRunner 최소 오프라인 인터페이스

**신규·관련39검사 PASS/exit0 + 공식 OpenSCENARIO1.0 XSD PASS. 실제 ScenarioRunner/CARLA 실행은 NOT_RUN이다.** 공식 `v0.9.16` 태그/커밋 `94ff3b8af752bad2b9d464ad5105868906aa34c0`을 `results/dependencies/scenario_runner-v0.9.16/`에 분리 확보했다. 해당 이름 브랜치는 없으므로 릴리스 태그로 고정했다. 패키지 설치0. 기존 M3 인지 환경 numpy2.2.6과 SR 요구1.24.4가 달라 격리환경이 필요하며 runtime import 호환성은 미검증이다.

Town02 road12/lane−1, MKZ2020 두 대와 기존90m 경로를 재사용한 `config/scenarios/m4_town02_stationary_lead.xosc`/JSON을 추가했다. 실제 D2 run04 frame5455의 x/y/yaw·범퍼간격9.99727m를 근거로 삼았고, 새 시험은 **처음부터 정지한 lead**라 과거 감속 lead PASS와 다르다.18초 종료는 성공 판정이 아니다.

`adapters/scenario_bridge.py`는 센서 READY EgoEstimate/LeadSelection→기존 SensorFollowControl/Behavior/Baseline Controller→명령 proposal을 구현했다. GT·stale·invalid·누락·비연속tick 실패와 자동재개 차단, 소유센서 정리 계약을 검사했다. World/차량/tick은 SR 단독 소유, 명령 `applied=False`. **이 버전은 --agent와 --openscenario 병용 불가**: external_control 경계를 사용하며 실제 OSC callback/borrowed-Ego 센서 lease/안전감독·복원 연결은 NOT_READY다. 기존 M3 runner와 SR을 동시에 시작하면 안 된다.

공식XSD를 기존 WSL lxml로 검사했으며 Client/World를 요구하는 공식 runtime 파서는 미실행이다. 최초 테스트 모듈명 오류와 Windows/WSL 줄바꿈 검사의 차단은 기록을 남기고 검사 호출만 수정했다. [상세 결과/다음 실제시험 조건](docs/M4_SCENARIO_INTERFACE_OFFLINE_2026-10-12.md), 원본 `results/analysis/2026-10-12-m4-scenario-offline/`.

다음 작업은 별도 지시에 따른 격리 SR 환경 및 센서/OSC hook·안전/정리 연결이다. 이후 서버 정상화·새 실행승인과 관찰준비를 받은 단일 정지lead 시험을 제안한다. 이번 CARLA/Client/RPC/센서생성/추론/주행/설치/commit/push/Notion0. 기존 DDS5사례PASS, M3 환경B 미커밋, Radar 인프라실패/검출미평가, CLEAR/EXECUTE NOT_READY, 속도제어PAUSED·C1~C3FAIL·C4미검증·overshootOPEN 유지. V1과 아래 과거 기록을 보존한다.

---

## 2026-10-12 최신 — M4 Humble 설치 및 실제 DDS 통신 PASS

**실제 통신 계층 검증 완료. M4 전체/CARLA 통합은 미완료다.** 승인된 WSL Ubuntu22.04.5에 공식 ros2-apt-source와 Humble ros-base/rclpy/std_msgs/Fast DDS 및 의존성을 설치했다. 저장소 포함 신규301개·기존4개(libc6/libssl3/libexpat1/libsqlite3-0) 최소 업데이트·삭제0, systemd/udev 변경0. ROS 패키지 다운로드70,911,610bytes+저장소4,538bytes+apt 목록31.7MB(반올림), 패키지 설치 순증309,515,264bytes(dpkg 기준)로 승인 상한 이내. Windows/다른 WSL/쉘 시작 파일 변경0.

**실제 DDS:** 사례마다 독립 프로세스2개·새 session/Controller, 정상24개와 오류 준비8개를 합해 32개 명령이 기존 direct Baseline과 완전 일치했다. 합성 GNSS/IMU→SensorEgoProvider→실제 rclpy/Fast DDS→기존 Behavior/Controller→실제 DDS 결과 수신이다. World38/38·Clock37/37 원문/순서 보존. INVALID·STALE·Clock 누락·Publisher 종료 모두 기대한 정지 판정. 누락 후 정상 자료를 재전송해도 자동 재개하지 않았다. Publisher 종료 사례의 마지막 정상 출력→timeout0.244159699초, 이후 가속0/전제동/invalid·적분0 유지. 단일 실측이며 최대 지연/차량 안전 보장은 아니다.

모든 소유 프로세스10개 exit0, 사후 PID/관련 UDP listener0. 첫 ROS 경로 덮어쓰기 오류는 호출 수정으로 해결하고 원본 보존(재설치0). 첫 출력이 step 전 적분0이라는 사후검사의 잘못된 가정도 새 Baseline 재계산 대조로 바로잡고 최초 실패를 보존했다. 실제 DDS suite는1회,5사례PASS. 기존 Node 관련 오프라인16PASS/exit0.

**코드:** `scripts/check_m4_dds.py` 추가, `ros2_node.py`에 선택적 수신/출력 event_sink 로깅만 연결. 기존 코어/ros2_thin/ros2_contract·M3·기본 Baseline·watchdog 임계값 불변. 실제 actuator 경로 없음, M3 신호/곡률/종점/안전감독의 ROS 통합은 아직 미완료다.

**다음:** 별도 지시로 ScenarioRunner/OpenSCENARIO 최소 실행 구조 확인→CARLA 비의존 코어/시나리오 인터페이스→서버 안정성 확보와 별도 승인 실제 통합→환경A/B 잔여 기능. 이번 추가 기능/실험은 하지 않는다. CARLA 서버/Client/RPC·Radar·주행0, commit/push/Notion0. V1·기존 미커밋·actual 원본 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. 속도제어PAUSED/C1~C3FAIL/C4actual미검증/overshootOPEN, 최종A/B·35km/h·90% 유지.

[실제 설치·DDS 결과](docs/M4_ROS2_DDS_ACTUAL_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-dds-actual/`. 아래는 과거 시점의 대기/NOT_RUN 기록이며 삭제하거나 소급 수정하지 않는다.

---

## 2026-10-12 최신 — M4 Humble 환경 점검 완료 / 설치 승인 대기

실제 WSL Ubuntu22.04.5 LTS·amd64·Python3.10.12를 확인했다. /opt/ros·ros2·rclpy·설치 ROS 패키지와 ROS apt 저장소는 없다. Ubuntu universe 및 UTF-8는 이미 준비돼 있고 dpkg audit/hold 이상은 없었다. systemd/udev 설치3.17과 캐시 후보3.22 차이는 설치 전 모의 의존성 검사 대상으로 남긴다. WSL 저장 위치 D:/WSL/Ubuntu-22.04, 호스트 D: 여유 약181.6GiB.

**호환성:** 동일 핵심30개를 WSL Python3.10에서 새로 실행해 30PASS/FAIL·ERROR·SKIP0/exit0. ROS/DDS 실제 시험은 NOT_RUN이며 이전 오프라인 코드를 실제 통신 PASS로 승격하지 않는다. 소스·테스트 변경0.

**다음은 사용자 설치 승인이다.** WSL 안의 공식 ros2-apt-source 등록, apt 목록 갱신, ros-humble-ros-base/rclpy/std_msgs/Fast DDS 및 필수 의존성 설치·최소 버전 정합 업데이트를 요청한다. 모의 계산에서 삭제·무관한 변경·대규모 충돌이면 중단한다. 다운로드1GiB/추가설치3GiB는 제안 상한이며 정확한 크기는 승인 후 메타데이터 확인 때 산정한다. 전체 upgrade/Desktop/Windows 변경은 하지 않는다.

승인되면 같은 작업에서 두 독립 프로세스의 정상20개 이상·INVALID/STALE/누락·publisher 종료·timeout·자동 재개 방지를 실제 rclpy/DDS로 확인한다. 기존 monotonic watchdog과 simulation freshness를 구분하고 실제 actuator는 연결하지 않는다. 이번 sudo/설치/저장소 등록/apt update/CARLA·DDS 실행0, commit/push/Notion0. V1·기존 M3/M4·과거 결과 보존. 설치 문제 반복 시 OPEN으로 남기고 다음 CARLA 비의존 ScenarioRunner 인터페이스 작업을 제안한다.

[설치 승인 범위와 DDS 시험 계획](docs/M4_ROS2_ENVIRONMENT_PLAN_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-ros2-environment/`. 아래는 과거 기록이며 새 설치 승인으로 재사용하지 않는다.

---

## 2026-10-12 최신 — M4 ROS2 Thin Wrapper 최소 구현 / 실제 ROS 실행 대기

**우선순위 전환:** CARLA 장애는 덤프 수집 준비로 한정하고 M4 통신 계층을 구현했다. Windows 작업 Python과 WSL Ubuntu22.04에서 사용 가능한 ROS2를 찾지 못했다. 설치·레지스트리 변경·CARLA 서버/Client/RPC는 수행하지 않았다.

`ros2_contract.py`의 엄격한 변환, `adapters/ros2_thin.py`의 frame/time 결합·통신 소실 정지, `adapters/ros2_node.py`의 선택적 publish/subscribe 노드를 추가했다. EgoState를 기존 WorldState 관측·경로와 함께 전달하고 기존 decide/Baseline Controller.step을 호출한다. GT·기본 MOCK 거부, synthetic 세션 분리, 오류는 invalid/full brake와 원인을 유지하며 자동 재개하지 않는다. 관측 부재를 CLEAR로 채우지 않는다.

**검증:** 신규16+기존 Behavior11+Controller 핵심3=30 PASS, FAIL/ERROR/SKIP0, exit0. 합성 GNSS/IMU→기존 SensorEgoProvider→메시지 변환→기존 코어 출력과 Node callback/publish 대역 연결 확인. 실제 ROS2/DDS 왕복 NOT_RUN, CARLA–ROS2 통합 NOT_RUN, M4 전체 미완료다. M3 신호 GREEN2·안전감독·곡률/종점 cap은 이 최소 Node에 이식하지 않았으며 실제 차량 적용 경로는 열지 않았다. 이후 연결 시 기존 감독/속도제약과 수신측 watchdog을 유지해야 한다.

**CARLA:** 호출스택용 앱별 WER LocalDumps 설정안을 작성했다. ProcDump는 확인한 경로에 없고 WER 적용도 별도 권한 승인 전이다. 수집 설정/덤프 획득 NOT_RUN, 추가 PID 역할/충돌 유발 원인 UNKNOWN 및 보호 차단 유지. Radar 실패로 해석하지 않는다.

**다음 우선순위:** ROS2 최소 환경 범위 승인·준비 → CARLA 없는 실제 합성 메시지 왕복/오류 정지 → ScenarioRunner/OpenSCENARIO 연결 준비. 서버 수집 준비 정상화 후 별도 승인 정지 Radar, 실제 관측/안전 근거 이후 환경 B 차선변경. 이번 작업은 여기서 종료하며 추가 설치·실험을 시작하지 않는다.

[M4 구현·검증·재개 절차](docs/M4_ROS2_THIN_WRAPPER_2026-10-12.md), [덤프 수집 준비](docs/CARLA_CRASH_CAPTURE_PREPARATION_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-ros2-thin-wrapper/`. V1 원문·기존 미커밋 M3·actual 원본 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. 속도제어 PAUSED/C1~C3 FAIL/C4 actual 미검증/overshootOPEN, A/B·35km/h·90% 목표 불변. 아래는 이전 시점 기록이며 과거 승인을 재사용하지 않는다.

---

## 2026-10-12 최신 — 환경 B 서버 종료 진단 / 재실행 보류

**추가PID12804 역할미확정,서버PID12884의fatal app exit확인,근본원인UNKNOWN.** Windows Application Error1000/WER1001에서같은서버PID·생성시각·경로/Report ID,오류모듈ucrtbase.dll10.0.26100.9444/offset0xa527e,예외c0000409·데이터7을확인했다. 코드7은FAST_FAIL_FATAL_APP_EXIT분류와일치하지만호출스택이없어유발CARLA함수·GPU/메모리/네트워크원인은미확정이다. WER Report.wer는확보,이벤트의임시덤프/메타데이터는조회시없었다.

추가PID는부모12884/생성16:51:41.082만확인,경로null/명령줄미기록. 정상자식오탐으로확인되지않아기존UNEXPECTED_RELATED_PROCESS차단유지. 원서버Application Error기록16:51:41.162는차단관찰16:51:41.600보다앞선다. observer는종료를호출하지않으므로검사가서버를죽였다는근거없음. 비로컬TCP소유PID12884/연결1건은확인됐으나원인·위협여부미확정.

최근정상3세션과executable경로/작업폴더/서버인자(실행별로그경로제외)동일. Launcher/준비도구도실패당시동일. 별도Unreal.log부재는정상세션에도있었음. 이번은observer의CARLA명령줄·null조회상태기록만추가,판정/차단조건불변. 관련기존66+신규2=**68PASS,exit0**,저장실패6표본차단재현.

**정지Radar 즉시재개NOT_READY.** 예외직전로그/호출스택확보방법·접속범위와새실행범위를먼저확정해야한다. 기존승인은종료됐고새승인/관찰준비/Run ID/manifest필수. 기존4장면위치·Radar배치·판정기준불변. 이번서버/Client/RPC/Actor/주행0,방화벽/드라이버/전역변경0,commit/push/Notion0.

[진단과다음실행조건](docs/M3_LANE_SERVER_DIAGNOSIS_2026-10-12.md). 근거 `results/analysis/2026-10-12-lane-server-diagnosis/`. V1·과거actual·미커밋보존,HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. Baseline/속도제어PAUSED/C1~C3FAIL/C4미검증/overshootOPEN유지. 아래는과거기록이다.

---

## 2026-10-12 최신 — 환경 B 정지 Radar actual 시도 / 준비 중 서버 비정상 종료

**BLOCKED_PRECHECK(인프라 실패), Radar 관측 NOT_RUN.** 이번 사용자 준비 답변 후 서버1회 시작(PID12884,16:49:58 KST), 약103초 관찰에 추가 동명 프로세스PID12804가 나타나 `UNEXPECTED_RELATED_PROCESS` 차단. 서버는16:51:45경 exit−1073740791(0xC0000409), supervisor/preparation exit1로 종료됐다. 추가프로세스의역할·비로컬TCP연결1건과종료의인과관계는미확정이다.

우리Client/RPC·Town06전환·Runner·Actor/Radar생성·주행·차선변경0, 재시작0. A빈공간/B전방/C측면/D후방모두NOT_RUN, 수신률N/A, RISK/UNKNOWN/검출판정NOT_EVALUATED. 센서실패나성공으로판정하지않는다. 화면Show단계도도달하지않았다.

사후관련프로세스0/포트0, Actor미생성으로cleanup/World복원NOT_EXERCISED. **포트해제확인과정상서버종료는별개이며정상종료PASS아니다.** 원본로그·실패보존,226개실행소스hash변경0. 기존핵심오프라인29PASS/과거PIhash검사1FAIL도보존한다.

**다음:** 저장된시작·OS·종료근거의좁은진단과로컬접속범위/서버안정성확인계획. 이번에는추가실행·네트워크설정변경없이종료. 새정지관측은별도승인대상이고실제차선변경/CLEAR허용은NOT_READY유지.

[실제 시도 결과 및 준비 기록](docs/M3_LANE_RADAR_STATIC_ACTUAL_2026-10-12.md), 근거 `results/m3/m3lane-20261012-radar-static-01-checks/final-assessment.json`. V1/과거actual/기존미커밋보존,HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce,commit/push/Notion0. 속도제어PAUSED,C1~C3성능FAIL,C4actual미검증,overshootOPEN. 아래는과거시점기록이다.

---

## 2026-10-12 최신 — 환경 B 실제 Radar 정지 관측시험 준비 / 이번 관찰 준비 답변 대기

**PREPARED, actual NOT_RUN.** 사용자가 정지관측1세션을 승인했고, 새 화면 관찰 준비 답변 이후에만 서버 시작하도록 조건을 정했다. 이번 답변은 아직 확인되지 않아 서버/Client/RPC/주행/차선변경0이다. 과거 준비 답변을 재사용하지 않았다.

한 Ego/full brake와 Radar2개를 유지하고 A빈공간→B전방s80→C측면s60→D후방s40 표적을 하나씩 관측하는 얇은 실행 진입점·소유 표적 Adapter를 추가했다. 장면당 준비20+관측60frame, 총320frame; GT는 독립평가·정지감독 전용이다. 기존 session/launcher/창표시/cleanup을 별도 정지 scope로 재사용하며 서버/Runner각1회 한도다. CLEAR와 실제 차선변경 허용은 계속NOT_READY.

핵심최종29 PASS/exit0. 기존session 포함 초기47검사는46PASS/1FAIL/exit1: 실패는10/11 과거PI소스hash와 현재4파일의불일치이며 이번시작대비4파일변경0을확인했다. 원검사·FAIL보존, 전체PASS로표현하지않는다. 실제data/수신률/FRONT·SIDE·REAR검출/정리·서버종료는모두NOT_RUN.

예정Run `m3lane-20261012-radar-static-01`, checks에226실행파일manifest·UserReady=false 준비서식 저장. 실제시작예산0, raw/server미생성. **다음은이번관찰준비답변→기존사전검사→정지1세션→정리/서버종료확인**이다. 새주행·반복시험·튜닝은하지않는다.

상세: [정지시험 준비·검사·남은 조건](docs/M3_LANE_RADAR_STATIC_ACTUAL_2026-10-12.md). V1/과거actual/기존미커밋보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. commit/push/Notion0, 속도제어PAUSED·C1~C3 FAIL·C4 actual미검증·overshootOPEN 유지. 아래는과거시점기록이다.

---

## 2026-10-12 최신 — 환경 B 센서 위험 관측·Adapter 오프라인 연결

**구현 완료 범위:** 실제 CARLA Radar 측정 형식의 callback→수집→관측 생성→차선변경 차단→기존 Behavior/Baseline Controller 연결. 합성/대역 검증 **80 PASS, FAIL/ERROR/SKIP0, exit0**. 신규12+기존 차선변경12+직접 관련56. 실제 센서 생성/수신·CARLA 서버/Client/RPC/주행은 NOT_RUN이다.

- Town06 road40/lane−3→−4는 **차량 기준 오른쪽3.5m**다. 기존 전방30° Radar 및 과거 좌측−45° 배치로 측후방을 충족하지 못한다. 새 설정은 오른쪽 차체 밖(0,1.018360,.8)m에 yaw+45°/+135°, 수평120°/수직10°/range60m Radar2개. 기존 정적 차체 설정 사용, 이번 실제 재측정/센서 설치 없음. 초기27개 점의 명목 시야는27/27이나 실제 가시성·점밀도·가림 보증이 아니다.
- `lane_change_sensors.py`가 raw sensor identity/frame/time·고정 mount·동일 frame 센서 EgoState·age를 보존하고 FRONT/SIDE/REAR의 목표차선 반사체 위험을 생성한다. source/ID/시간/FOV 위반은INVALID, age>.1초는STALE, 빈 검출/누락/가림/다른차선/불명확함은UNKNOWN. 반사체를 차량으로 확정하지 않으며 **CLEAR는 생성하지 않는다**.
- 원시 radial velocity를 차선방향 속도로 바꾸지 않는다. 차량 `longitudinal_relative_speed_mps`/`ttc_s`는None. 3개 연속 단일반사점의 변화율·점 도달시간은 불확실한 진단값으로 별도 기록하고 위험/허용 판단에는 사용하지 않는다. 후방 반사체 자체가 RISK이므로 속도 추정이 없어도 차단한다.
- `LaneChangeSensorAdapter`는 기존 M2ControlAdapter의 GNSS/IMU·단일tick·cleanup을 재사용한다. 실제 구성은 RISK_ONLY_COLLECTION, MOCK 입력 거부, full brake 전용이다. 기존 `assess_safety`에 SENSOR_RISK_ONLY 차단 연결만 추가했으며 실제 CLEAR/EXECUTE 허용은 계속 **NOT_READY**다. 이동 중 위험의 경로방향 유지 제동은 보존했고 실제 안전성은 미검증이다.
- 첫 검사 fixture의 .15 vs3*.05 시각 차이로1FAIL, import된 기존 테스트12개 중복 수집이 있었다. fixture/수집만 수정, freshness 완화 없음. 초기 로그와 수정 결과 모두 보존했다.

**다음:** 별도 승인 후 ego road40/lane−3/s60 정지 상태에서 센서 수신→lane−4 앞s80/옆s60/뒤s40 표적을 각각 관측한다. 빈 공간UNKNOWN, 지정 표적RISK, 누락/가림차단을 먼저 확인한다. 후방 접근의 차량속도/TTC와 자유공간·이동 중 전체시야는 추가 근거가 필요하다. 정지 수집용 설정/Adapter API는 준비됐지만 session/launcher에 연결하는 얇은 실행 진입점과 실제 종료 검증이 남아 있다. 센서 검증만으로10km/h 차선변경을 허용하지 않는다.

기존 경로·설정·Baseline/신호/Urban/종점 소스·V1·실제 원본과 미커밋 작업 보존. HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, 이번commit/push/Notion수정 없음. 속도제어PAUSED, C1~C3 actualFAIL/C4 actualNOT_VERIFIED, overshoot/anti-windupOPEN, 최종A/B·35km/h·90% 목표 유지.

상세: [센서 관측 및 Adapter 구현·검증·정지 시험계획](docs/M3_LANE_SENSOR_ADAPTER_OFFLINE_2026-10-12.md). 근거 `results/analysis/2026-10-12-lane-sensors-offline/`. 아래는 과거 시점 기록이며 실행 승인으로 재사용하지 않는다.

---

## 2026-10-12 최신 — M3 체크포인트 저장 완료 / 환경 B 첫 오프라인 구현

**저장 완료:** 코드 `e99788835ff2b39ba2391293acfcf555d6285eb7`, 문서 `3fab800880613b4078c5a4f3629f2e76c90996cc`, V1 바이트 보존 보완 `1a41596742b8e3f911b3768eb3d0894581fc3fce`. 기존 GitHub main에 일반 push 완료, 실제 원격 main과 마지막 HEAD 일치 확인. Notion 기존 프로젝트 루트·목표·다음 단계 3페이지 최신화 및 재조회 확인. raw/영상/weights/환경/임시물과 무관한 이력은 로컬 보존이며 GitHub 백업 범위가 아니다. V1 519340bytes/SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94` 유지, 최종 Git blob도 원문 동일.

**환경 B 새 작업:** Town06 road40 / section0 / lane−3→−4, 같은 방향 점선 허용 구간 s40→170m. 5차 연결 경로(횡이동70→120, 안정화120→145), 초기 목표10km/h. Route·Behavior·Baseline Controller와 SensorEgoProvider 출력 계약을 재사용했다. 로컬 OpenDRIVE/Map 대조10점 통과, 좌표 최대오차0.000016002m. 새 기능12+기존 관련50=62 오프라인 PASS/exit0. 기본 임시폴더27ERROR는 원본 보존 후 프로젝트 내부 경로에서 동일 검사를 통과했다. 기하/합성 입력 결과이며 실제 폐루프 주행 성공이 아니다.

**아직 NOT_READY:** 목표차선 앞/옆/뒤의 검증된 센서 여유 판정 producer가 없어 실제 차선변경은 기본 차단된다. 명시적 MOCK 안전 입력만 오프라인 실행 허용. UNKNOWN/INVALID/STALE/위험은 차단하고 이동 중 위험은 경로 방향을 유지하며 제동·중단한다. 자동 복귀 없음. 현재 COMPLETE는 차선 안정화이며 실제 종점/cleanup 성공을 뜻하지 않는다. actual Adapter·센서 범위/가림·접근속도/시간범위·실제 추종과 긴급제동 검증이 다음 최소 작업이다.

**속도제어 PAUSED 유지:** C1/C2/C3 actual 성능 FAIL, C4 offline 완료·actual NOT_VERIFIED, overshoot 및 anti-windup OPEN, 기본 Baseline. M0/M1/M2 정의된 범위 완료, M3 부분 완료, M4/M5 미완료. 기존 Urban/Endpoint actual PASS 보존. 최종 환경A/B·35km/h·정상 IN_ODD90% 목표 유지.

새 다차선 코드와 이 최종 기록은 위 체크포인트 이후 **미커밋 작업으로 분리**했다. 이번 서버·Client·RPC·실제 주행·센서 배치·튜닝은 실행하지 않았다. 다음 실제 실행은 별도 승인과 센서/Adapter 선행조건 확인 뒤 계획한다.

상세: [다차선 구현·계약·검증·다음 계획](docs/M3_LANE_CHANGE_OFFLINE_2026-10-12.md), [저장 체크포인트](docs/M3_CHECKPOINT_2026-10-12.md). 아래는 과거 시점 기록이며 실행 승인으로 재사용하지 않는다.

---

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
