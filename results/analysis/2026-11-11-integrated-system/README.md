# 여섯 기능 통합 운영 구현 및 오프라인 종단검증

**INTEGRATED_SIX_FEATURE_OFFLINE_E2E_PASS / ACTUAL_ENTRY_BLOCKED / ACTUAL_NOT_RUN / M4_INCOMPLETE**

2026-11-11 KST. 이전 통합 결손을 운영 코드에 연결했다. 단일 Ego·단일 Controller의 236.888461m 통합 흐름은 합성 입력으로 검증됐다. 실제 CARLA 통합 성공이나 실제 DDS 성능 PASS가 아니다. 현재 외부 Windows 조회가 거부되어 새 실제 Run·승인·실행 명령은 발급하지 않았다. CARLA·WSL·UAC 시작은 0회다.

## 1. 확정 경로와 기능

Town02 `4/-1 → 232/-1(우회전) → 8/+1 → 92/+1 → 7/+1 → 351/+1(좌회전) → 19/-1`, 길이236.888461386m.
시작road4 s5 `(8.399082,191.556091)`, 목적지road19 s83 `(135.659302,306.559509)` (CARLA XY).
이전 `../2026-11-11-integrated-demo/candidate-route.json`과 저장Map 연결·475표본 차체 PASS를 재사용했다. 새 파일 `config/routes/integrated_demo_v1.json`은 해당 경로의 해시 고정 복사본이다. 경로를 새로 직선 연결하지 않았다.

| 기능 | 운영 연결 | 이번 검증 범위 |
|---|---|---|
|P1A|기존 route/endpoint·1초 정지·자동 종료|목적지 약0.215m 앞 정지·최종 제동|
|P1B|기존20km/h 목표·25km/h 주의·Controller PI|합성 최고20.843534km/h,25이상0|
|P1C|461 과거 lamp/ROI + 현재 RGB HSV + GREEN2|적색1초 정지→녹색2프레임→재출발|
|P1D|고정Waypoint 경로·기존曲率/조향 상한|232우회전·351좌회전 모두 명령 및 적용 확인|
|P1E|road7 진행90~116m에만 센서 lead 계약|이동2→0.5→0→1.5m/s, Ego 감속·1초 이상 정지·재출발|
|F01|road19 진입153.994646m 이후, 국소heading/횡단좌표|위험 정지·1초 유지·0.5초 확인·one-shot RESUME·목적지|

465/475는 **환경 GREEN 설정 및 매 주기 readback**이다. 센서 인식 성공으로 세지 않는다.461만 RGB 인지 기능 검증 대상으로 연결했다. 실제 진입에서는 동일Map SHA·475Waypoint·신호 stop waypoint·461 lamp8점의 실제Actor 재결속을 요구하며, 녹색 설정 실패/다른 상태/같은 프레임 readback은 차단한다. 전역freeze·추가World tick·재시도는 없다. 실제 신호그룹의 상태 유지 및 복원은 아직 실제 검증되지 않았다.

road7 선행차는 기존 SR SpeedAction/FollowTrajectoryAction으로 움직이며 Ego가116m를 지나면 명시적 DeleteEntityAction으로 시연을 종료한다. 자연스럽게 사라진 차량으로 주장하지 않는다. Actor 제거 이벤트는 온라인 CLEAR/재출발 근거로 전달하지 않는다. 실제 선행차 운동·가림·검출 성능은 미검증이다.

F01은한 명이한 방향으로 횡단하고 돌아오지 않는 live10 조건이다. 첫 정상 RESUME 적용·다음frame readback·END ACK 후 새 사람/재진입까지 포함한 **보행자 전용 제동을 비활성화**한다. 기존 one-shot 정책 원문을 변경하지 않았다. 독립 Depth·freshness·ACK·readback·Abort·목적지 제동은road19에서 유지된다.

## 2. 계약과 안전 범위

새명시 선택 `integration=town02_integrated_demo_v1`, wire `autonomy.scenario.integrated_demo.v1`. 기본설정actual_enabled=false이며 실제 모드는 새sealed approval에 동일선택이 있을 때만 구성된다.

공식 factory/callback→RGB/Radar/Depth 생산기→strict codec→독립 core 계약→기존 단일Controller→SR 적용·다음frame readback·ACK를 사용한다. lead와F01의 적용 구간은 **센서로 산출한 Ego 위치**를 고정route에 투영해 판단한다. GT는 배치/NPC Action/감독·평가에만 사용한다.

기존 직선전용lead 계약을 곡선에 확장하지 않았다. 신호·회전·목적지 상한과 road7 lead 상한, road19 F01 상한이 같은 목표에 누적되고 Controller.step은 요청당1회다. 별도 Ego throttle/brake writer는 없다.

직선 F01의 full-body Depth 해제 조건을 곡선 진입 전부터 강제하면 카메라 내부근거리 시야 밖 영역 때문에27.27m에서 정지하는 것을 확인했다. 이 미관측 영역을 CLEAR로 바꾸지 않았다. F01은 사용자 지정대로road19에만 활성화한다. 앞 구간은 기존P1C/P1D/P1E 정책이며 **곡선 전체에 대한 새 Depth 자유공간 안전성은 주장하지 않는다.** 센서frame/session, detector freshness, 초기Depth calibration 무효 차단은 앞 구간에도 유지한다.

일반주기 diagnostic_only는 기존 F01debug 선택에서만 사용한다.0.2초 freshness/Abort,0.05초guard,유한ACK/I/O·적용/readback 보호는 그대로다. 최대180simulation초/3601요청으로 설정했다. 기존600wall초/정리20초 owner 상한은 늘리지 않았다. 합성 완료82.55simulation초는 실제 실행시간 보장이 아니다.

## 3. 공식 오프라인 결과

최종 `full-07.log` 및 `full-flow-07.json`:

- 정상요청/Controller/apply/readback 각각 **1651**. phase기록(ACK) **4953**.
- readback/END ACK 뒤 통합진단 **1651**개.
- 진행 **236.673688911m**, 목적지 잔여 **0.214772474m**.
- 최초F01 RESUME 입력frame **1353**, one-shot 완료readbackframe **1354**.
- 목적지 1초 정지 **82.7~83.7simulation초**.
- 최종종료 **ENDPOINT_STOP_CANDIDATE**, brake_confirmed=true. 불필요한 다음 일반 제어 없음.
- 센서5개·ownedworker·버스 정리 오류0. 신호환경 복원 별도부정/정상검사 PASS.
- 외부Actor/World/Windows 정리를 이 합성 cleanup으로 PASS 처리하지 않는다.

센서픽셀·Detector결과·외부World/차량운동·ROS API/버스는 합성이다. 경로를 따라 종방향 운동을 적분하는 plant이므로 **실제 조향 동역학/차선유지/실제인지/물리제동/DDS성능/실제충돌0의 증거가 아니다.** 각기능프레임은 `result.json/features`에 있고 모두합성frame이다.

집중고유 **18개 최종PASS** (`focused-tests-final.json`). 신규계약·환경녹색훼손·소스/권한선택·stale/부모/세션·readback누락·Depth무효·road7범위·기존P1A/P1C/P1D/P1E 첫공식요청·4초/위험유지·diagnostic주기/strict주기/ACK/freshness 영향검사만 수행했다. 전체프로젝트 회귀는 하지 않았다.

추가: 변경25소스/설정 compile/import/JSON검사PASS; XOSC XSD `xosc-02.log` PASS; PowerShell3파일구문PASS; 독립core에서carla/numpy/cv2/rclpy import를 금지한구성검사PASS·계획해시동일. 실제 SR전체parser의 Windows import는py_trees부재로실행하지못했다(`sr-import-01.log`). 이것을 실제WSL의존성실패로단정하지않는다. WSL import-only 사전검사는 새실행전에필수다.

## 4. 발견한 결함과 수정

- 통합schema/turn+signal+optional lead+F01 계약과 명시권한 연결 누락: 새선택형계약 연결.
- 독립ROS core에서CARLA Map생성 의존: 해시고정 저장입력의 순수Python 계획구성으로변경, 같은계획해시 확인. 실제Map재결속은SR측.
- F01국소heading/전체route 진행좌표 혼동: road19 anchor·heading으로projection/NPC좌표 결속.
- 곡선에서 직선전용F01Depth를 조기적용: road19 활성화로 범위분리. 미관측공간을안전처리하지않음.
- 신호GREEN setter가readback뒤호출되어 같은frame실패: 기존SR단일tick앞에환경Action요청, 다음frame확인.
- lead퇴장뒤475환경신호의 예상Actor범위가 빠짐: leadretirement와신호검사를 분리,집중검사PASS.
- 기존P1A/P1C직접생성경로에서새 integrated_plan 속성누락: 초기화/선택없음기본값보완,영향2검사재확인PASS.
- 검사대역의 초기tick소유권/Actor형식/lead가시화한frame지연/XOSC Action순서: 해당대역·배치수정. 원본실패로그보존.
- full05는목적지완료후종료된phase에normal_stop_candidate를재질문한검사FAIL. full06은주행assertPASS였지만최종확정함수호출전close로CLEANUP_BEFORE_CONFIRMATION이남았다. 이를전체종료PASS로채택하지않았고 **full07에서최종제동확정→종료→정리를끝까지확인**했다.

실패원본: `startup-01..03.log`, `full-01..06.log`, `full-flow-02..06.json`, `curve-probe-01*`, `stage-fault-trace*`, `xosc-01*`, `contracts-01.log`, `legacy-01.log`. 알려진실패뒤해당부분만수정·재검사했다. 무한대기/자동실제재시도는없다.

## 5. 실제 변경 파일

기존361운영/설정 중 **20수정·341동일**, **5신규**, 현재366개. Controller본체·기존one-shot·PhaseGuard/Abort/ACK구현·센서실장은보존했다.

수정:
- `src/autonomy/adapters/pedestrian_clearance.py`
- `src/autonomy/adapters/scenario_backend.py`
- `src/autonomy/adapters/scenario_bridge.py`
- `src/autonomy/adapters/scenario_dds.py`
- `src/autonomy/adapters/scenario_endpoint_runtime.py`
- `src/autonomy/adapters/scenario_live3_authority.py`
- `src/autonomy/adapters/scenario_live3_runtime.py`
- `src/autonomy/adapters/scenario_observation.py`
- `src/autonomy/adapters/scenario_pedestrian_trial.py`
- `src/autonomy/adapters/scenario_ros2_node.py`
- `src/autonomy/adapters/scenario_runtime.py`
- `src/autonomy/adapters/scenario_sensors.py`
- `src/autonomy/adapters/scenario_session.py`
- `src/autonomy/m3_follow.py`
- `src/autonomy/ros2_contract.py`
- `src/autonomy/scenario_endpoint.py`
- `src/autonomy/scenario_pedestrian.py`
- `src/autonomy/scenario_pedestrian_trial.py`
- `src/autonomy/scenario_signal_trial.py`
- `src/autonomy/scenario_turns.py`

신규:
- `config/routes/integrated_demo_v1.json`
- `config/scenarios/integrated_demo_v1.json`
- `src/autonomy/adapters/scenario_integrated_runtime.py`
- `src/autonomy/integrated_pedestrian_stage.py`
- `src/autonomy/scenario_integrated.py`

검사신규: `tests/test_integrated_demo_flow.py`, `tests/test_integrated_demo_contract.py`. 상세수정은 `operating-changes.diff`, `changes-and-preservation.json`.

## 6. 실제시험 판정 및 정확한 잔여조건

**BLOCKED. 새Run/승인/소진파일/실제시험명령0.**

1. `scripts/start_m1_town02.ps1:Get-M1Environment`의 `GetActiveTcpListeners()` 접근거부. `check-current-environment.ps1:ProcessOwnership`의 `Get-CimInstance Win32_Process` 접근거부. sandbox에서netstat/GetProcess가빈목록을반환해도 전체Windows소유권을입증하지못하므로대체PASS하지않음.
2. `check-current-environment.ps1:WindowsRestore`의방화벽CIM조회거부. 현재방화벽/WER독립원복및잔존worker/DDS/포트정상여부UNKNOWN. 과거live10원복PASS를현재로소급하지않음.
3. C:초기약14.43GiB였으나새조회에서 **89.28GiB**로변경되어현재22GiB기준PASS. 코드가파일삭제한적없음. D:기준도PASS. 디스크부족은현재차단사유에서제외한다.
4. 일반사용자WindowsPowerShell에서읽기전용검사를새로통과한후, WSL필수import-only/실제SR parser·ROS2준비조건·새source/helper/approval결속을완료해야한다. 이환경에서현재권한을변경하거나UAC자동승인하지않음.
5. 실제첫진입시Map/신호Actor/lamp/센서생성/첫정상제동·readback을다시확인한다. 실제신호상태유지·461가림/인지·회전물리·CARLA네이티브크래시·실제DDS/worker종료는오프라인으로보장할수없다.

읽기전용검사파일: `2026-11-11-integrated-system/check-current-environment.ps1` (이문서와같은폴더). 이파일은소스366해시·현재프로세스/포트·디스크·Windows원복만조회하고현재시각의새JSON을만든다. CARLA/WSL시작/UAC/승인소진을수행하지않는다. **실제시험명령이아니다.** `user-environment-*.json`과 `current-environment-gate.log`가이번실패원본이다.

후속실제시험은새단일사용Run, integration명시,180simulation초,normal_cycles/max_positive=3601,traffic_vehicles=2(Ego+lead),walkers=1,diagnostic_only,OBSERVE및UAC Apply/Restore각직접확인으로묶는다. 기존live10명령은절대재사용하지않는다. 기존600wall초/정리20초·재시도0을유지한다.

## 7. 보존·인수인계

- 수정전 `BEFORE_INTEGRATION.zip`: **af5c2e8655931bdb3b004d72d11148be3545da2497108eec9767db82a1f80423**. 621개기준파일과Git index보존,내부해시확인완료.
- 최신366소스manifest `verified-source-final.json`: **c14e9abaf6564cd39db34bdfb5c7fac720de52cff25eea8fb22d2079fba97f23**. 최종full07구동시해시와파일별동일.
- Git index **15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9** 동일. HEAD변경/수정전index변경/commit/push/reset/clean/stash/revert없음.
- `before.json`, `HEAD.txt`, `git-status.txt`, `worktree.diff`, `index.diff` 보존. 기존실측/ZIP을수정·삭제하지않음. 전체대용량원본재해시를무의미하게반복하지않음.
- live10실제성공 `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`와원본DEBUG_INCOMPLETE/formal_pass=false그대로유지.
- 이전통합결손보고 `../2026-11-11-integrated-demo/README.md`는당시이력으로보존. 최신정보는이문서와`result.json`을우선한다.

발표에서주장가능: 기존개별실제성공성과 + 여섯기능의동일운영계약통합및236.89m합성종단PASS. **여섯기능실제CARLA연속완주성공이라고발표할수없다.**
