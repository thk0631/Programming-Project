# P1C 자연 RED 위상 확보 및 새 저속시험 준비 — 2026-11-08

**P1C_NATURAL_PHASE_GATE_OFFLINE_CONNECTED / ACTUAL_NOT_RUN.** 차량 생성 전 동일 SR 소유 경로의 제한된 자연 주기 대기를 구현했다. 새 Run `m4sr-live3-0cf2c84881aa4f2b8dd9595c5392970a`은 **미승인 초안**이며 실제 자원·claim·Windows 변경·Git 명령에 의한 변경·ZIP은0이다.

## 구현과 소유권·예산

- `src/autonomy/scenario_signal_trial.py:natural_cycle_budget/load`와 P1C전용 config: `PRE_EGO_NATURAL_SIGNAL_PHASE_GATE`를 명시한다. 실제 그룹3·서로 다른 controller·G10/Y3/R2·동결false를 검증한다. 다른 값은 이번 승인 후보 밖이므로 차단한다. 명목45초 + strict `>` 단계별 최대1프레임×9 + 재확인2프레임 = **911틱/45.55simulation초**. 2/45는 모델 시간비율이며 실측 통과확률이 아니다.
- `scenario_phase_runtime.py:InitializationTicks.natural_signal_scope/call`: 기존 SR thread/InitializationClient에 P1C용 일회성 별도 예산을 연결한다. 기존 초기8회는 별도로 그대로 유지한다. 다른profile/재진입/BATCHcue/다른thread/inflight/이미 활성phase는 거부한다. native 호출 진행불명 후 기존 inflight를 유지해 다음 tick을 금지한다.
- `scenario_runtime.py:IntegratedRunner._load_and_wait_for_world/_acquire_natural_signal_phase`: 공식 SR의 초기 동기 .05초 tick 뒤, **같은 wrapped World와 소유 SR thread**에서 진행한다. 별도 thread/client/ticker/wait/sleep0. Ego/센서 및 phase runtime bind/ROS context/core 생성 전이다. PREPARE2/.2CYCLE/.2Abort/.05guard를 소비하거나 연장하지 않는다. 기존 owner lease wall기한을 tick전후 확인한다. 위상이 없으면 차량 생성 없이 상한에서 차단한다.
- `adapters/scenario_signal_trial.py:NaturalSignalEnvironment.begin_phase_acquisition/phase_advanced/_validate_phase_sample/confirm_red`: World·frame+1/time+.05·group/신호ID·설정/동결·활성controller·G→Y→R 및 controller전환을 검사한다. actorID 정렬을 순서로 쓰지 않으며 관측 successor도 기록/검증한다. 동일 그룹 순환 구조상 나머지 controller가 각각 실행된다는 공식 계약을 사용하며 미관측 pole순서를 추측하지 않는다. 유효 자기RED(elapsed>0·다음frame여유) 획득 뒤 **다음 SR frame**에 RED지속·잔여시간을 재확인한다.
- 첫 정상명령의 실제 fresh RGB RED/잔여RED≥20.3초, 접근·RED정지 상한20초, 자연GREEN대기35초를 유지한다. 환경색은 진단/차단 전용이고 Controller에는 RGB만 전달한다. 기존 RED정지1초·fresh GREEN2·재출발·종점·Controller/DDS/apply/readback/ACK 재사용.
- `scenario_live3_authority.py:scope_for`, `invoke_m4_scenario_session.ps1:Assert-Live3Approval`: 새 gate·911tick·45.55초·총120초 필드를 정확히 요구한다. 기존 sealed 권한과 source/Run 결속은 유지한다.
- 신호 setter/freeze/reset0. 자체변경 또는 관측된 예상밖 설정/위상 변경이 없을 때만 복원 `NOT_NEEDED`; 발견 시 `NOT_VERIFIED`로 남기며 임의 원복하지 않는다. 과거 actual 신호복원FAIL은 유지한다.

공식 근거: [CARLA0.9.16 Controller](https://github.com/carla-simulator/carla/blob/0.9.16/Unreal/CarlaUE4/Plugins/Carla/Source/Carla/Traffic/TrafficLightController.cpp), [그룹 순환](https://github.com/carla-simulator/carla/blob/0.9.16/Unreal/CarlaUE4/Plugins/Carla/Source/Carla/Traffic/TrafficLightGroup.cpp). 공식 SR 소스 불변. 검사는 저장된 공식 `_load_and_wait_for_world` 함수 AST를 그대로 외부 API 대역과 실행했다.

## 집중 검사 및 원본 보존

Python **고유9/9 PASS**(신규6·직접영향3), 실제 PowerShell 승인함수 **고유3/3 PASS**. 별도로 최종 argv 기록대역·저장경로·helper6 바이트/인코딩/문법·최종337소스 해시 확인. 기존9/14/16 전체, P0·다른profile전체·actual을 반복하지 않았다.

첫9메서드는6PASS/3메서드ERROR(7subcase). 임시폴더 삭제 뒤 assertions가 기존 로그에 기록하려던 **테스트 대역 수명 오류**였다. `test-01.log` 보존, 후속 관측만 메모리로 옮긴 뒤 실패3개만 `test-02.log` PASS. 예상밖 위상변경을 NOT_NEEDED로 표시하지 않는 보강 뒤 영향1개만 `test-03.log` PASS. 총 Python13회/고유9/중복4. 대역 결과는 실제 위상획득·주행 PASS가 아니다.

검사 범위: 임의 GREEN/다른controller YELLOW/대상RED말기에서 float32·strict `>` 순환과 제한획득, 최대911tick/timeout, stale·World전환·frame역행·snapshot누락·identity·동결·설정/전환불일치, wall만료·native불명 후 재호출금지, RED20.3 직전/정확/부족, total120상한. 대기 중 Ego생성/ROS자식/Controller/DDS/apply0. 정상 RGB RED/GREEN/GREEN 원격core3요청과 실제finally cleanup순서도 유지. P1A/P1E 초기8틱은 불변.

운영7파일·기존검사1파일 수정. `before/`, `before.json`, `implementation.diff`, `verification.json`에 전후 근거를 보존한다. 기존 미커밋 상태와 HEAD/index/branch는 보존; 기존 clean이었던 `scenario_phase_runtime.py`만 이번 수정으로 Git status에 추가된다. 최초 문서보존 검사의 이 예상차이 오류는 별도기록했고 운영코드를 바꾸지 않았다. P0 phase/Controller/sensor/session/DDS/ROS2 알고리즘·P1A/P1E프로필 해시 유지. 과거 raw·승인·보고서에 쓰지 않았다.

최초 읽기전용 Launcher/CIM은 도구 읽기권한 제한으로 실패해 기록했다. 읽기권한으로 확인한 결과 프로세스0·포트0·C/D reserve충족·방화벽양Store/WER baseline일치다. OS UAC 요청 또는 실제 준비 실행이 아니다. Linux IP/ROS import·현재신호/RGB/차체 readback은 새 승인 후 필수 검사다.

## 최종 준비 및 신규 승인 범위

- Run `m4sr-live3-0cf2c84881aa4f2b8dd9595c5392970a`, profile `remote_route_signal_live10_v1` / `REMOTE_PREPARED_ENDPOINT`.
- 최종 준비: `C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-02/final/prepare-attempt-01/`.
- 최종 초안: `C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-02/final/approval-draft.json`, 해시: 같은곳 `source-manifest.json`. `execution_authorized=false`, `criteria_confirmed=false`, `diagnostics_ready=false`. actual pending/claim/소진/UAC알림 영수증 없음.
- 첫 미승인 준비폴더는 1파일의 cleanup판정 보강 전 해시 상태로 보존·`DRAFT_SUPERSEDED.json`에 최종 경로표시. 실제시도/재시도0이며 첫폴더는 실행하지 않는다. 최종 helper6은 최초와 바이트동일, 공식 생성/검증함수 재사용.
- Town02/ClearNoon road5/lane1 약30m, Ego≤10km/h와 종점뒤 정차monitor1대. RED정지→자연GREEN/RGB2→재출발→목적지정지.
- **PRE_EGO≤45.55sim초/911tick**, **정상≤60sim초/1201요청** 별도. **제어구간 전체120sim초**를 첫 PRE_EGO snapshot부터 정상명령 허용까지 감시한다(차량/센서준비 포함·종료후복원 제외). 120초 주행허용이 아니며 정상60을 연장하지 않는다. 기존600wall초·정리20초예약과 먼저 도달하는 상한 우선.
- WSL/CARLA/SR 각최대1회, peer/core/인지worker 각1, 자동재시도0. 유효위상 없으면 차량생성/주행 없이 종료.
- 정식 UAC Apply/Restore 각최대1회: 기존 CARLA TCP/UDP 두 규칙만 Windows172.29.80.1↔WSL172.29.86.81·포트2000–2002·EdgeTraversalBlock, 앱WER Type1/Count2. 주소불일치 시 확대금지. Actor·World/settings/weather/view·Windows·WSL 독립원복. 신호 설정 변경은 수행하지 않는다.
- 기존 .2제어/.2Abort/.05guard·단일 Controller/tick·센서유효성·first-fault 유지. 실행중소스/helper동결·READY전/정리후 해시검사(순간변경 탐지보장 없음).

**준비상 코드 blocker 없음; 신규승인과 actual환경·group/phase/RGB readback은 미검증.** 이전 P1C환경차단/신호복원FAIL, P1A10/P1E과거PASS·P1A20정속미달·P1D미완료·R85보류·M4미완료 유지. 위 범위 신규 직접승인을 요청하고 이번에는 실행하지 않는다.
