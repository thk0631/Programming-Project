## 2026-11-08 P1C 실제 1회 — 신호 환경 적용 확인 차단

**P1C_ACTUAL_ENVIRONMENT_BLOCKED / 주행 NOT_RUN.** Run `m4sr-live3-d8166738b3094779908ad7b9252b8999`. 실제 Town02 RPC·61점 정적 경로·신호467/그룹8·9·10 결속까지 통과했으나 차량 생성 전 `SignalEnvironment.arm`의 `P1C_RED_APPLY_READBACK`으로 중단했다. freeze/set_state 직후 확인이 실패한 사실은 CONFIRMED; 어느 field/actor의 값이 달랐는지 미기록이므로 적용 자체 실패와 관측 갱신 시점 중 근본 원인은 UNKNOWN이다. 호출~실패 6.229ms는 **준비 단계** 시간이며 정상 제어 지연이 아니다.

적색 정지 위치/시간·GREEN2·재출발·목적지 정지·최고속도·이동거리·제어지연은 NOT_RUN. 차량/프로젝트센서0, 요청/원격Controller.step/consume/apply/다음frame readback/ACK 모두0. SR/peer호스트1(종료1), 원격core/ROS Context0. 인지worker1은 모델로딩만 수행·추론0/exit0. `ros2_in_control_path:true`는 구성 선택 표시이며 실제 DDS 성공이 아니다. 정상 CYCLE/Abort제동은 진입 전이므로 검증되지 않았다.

**신호그룹 복원 확인 FAIL**: 원상복원 요청 뒤 8/9/10 각각 READBACK_MISMATCH. 이를 다른 World 복원 PASS로 덮지 않는다. 동일World `12457799215659757253` settings/weather/view 복원PASS·초기111 Actor보존·신규0·load/reload0. ClearNoon 적용 게이트는 NOT_VERIFIED(초기 날씨로의 복원과 구분). 서버exit0/강제종료0·잔존프로세스/포트0. Windows UAC Apply1/Restore1 exit0·양Store/WER 독립원복PASS. holder STOP LF/exit0·즉시Running→후속UbuntuStopped. Windows 복구 추가승인은 필요없으나 신호 복원 성공은 입증되지 않았다. 서버 종료로 현재 CARLA 세션은 없으며 같은 Run 재실행 금지.

WSL/서버/SR각1회·재시도0. 소스337개와 실행snapshot 일치, 운영코드/설정 수정0·검사반복0·Git변경0. 원본·기존 P1A/P1E 성공·P1C 준비·P1D보류·R85 보존. 다음 최소 작업은 **신호 적용 및 원복의 readback 시점을 기존 SR 진행/갱신된 snapshot과 올바르게 결속**하는 수정이며 이번에는 수정/추가시험을 하지 않았다.

원본: `assessment.json`, `results/m4/m4sr-live3-d8166738b3094779908ad7b9252b8999/exception.txt`, `signal-environment.jsonl`, `signal-environment-restored.json`, `world-restoration.json`, `independent-final-state.json`. 실행코드 `actual-source/`, 원본 전체색인 `actual-original-manifest.json`. 범주별 압축 결과는 `delivery/BUNDLE_INDEX.json`/`delivery/TABLE.md`에 제공한다. 센서·DDS 자료는 미생성 상태로 색인하며 만들어 채우지 않는다.

---

# P1C 신호 실제시험 최소 준비 — 2026-11-08

**P1C_ACTUAL_READY_AWAITING_APPROVAL / ACTUAL_NOT_RUN.** 새 Run `m4sr-live3-d8166738b3094779908ad7b9252b8999`. 승인 초안은 `execution_authorized=false`, `criteria_confirmed=false`, `diagnostics_ready=false`. 실제 실행·승인 소진 0. 이 문서와 준비 폴더는 실행 승인이 아니다.

## 시험과 승인 대상

- `remote_route_signal_live10_v1` / `REMOTE_PREPARED_ENDPOINT`, Town02/ClearNoon **road5/lane1 약30m**. SR 소유 Ego1대·종점9m 뒤 정차 monitor1대. Ego 최대10km/h, 전역20 정책 및 기존10/20 endpoint 프로필 불변.
- RGB 신호467 RED 접근 → 앞범퍼 정지선 상류에서 센서/GT속도≤0.2m/s·1초 정상 정지 → 시험 환경 소유자가 해당 그룹을 RED 동결한 상태에서467만 GREEN → 실제 RGB의 **신선한 서로 다른 GREEN2** → 재출발 → 종점 오차≤0.5m·속도≤0.2m/s·1초 정상정지. 중간 RED정지는 종점 완료가 아니다.
- 신호 조작은 시험 환경 연출이다. 조작색/GT는 Controller에 주입하지 않고 RGB 픽셀 생산기→기존 versioned SignalRequest→단일 원격 Controller→정상 consume→SR apply→다음frame readback/END ACK로 판정한다. UNKNOWN/YELLOW/old/duplicate/잘못된 plan·차로·ROI는 GREEN2 증거가 아니다.
- 신호그룹의 최초 state/frozen/각색시간을 변경 전에 저장하고 종료 시 복원·readback한다. 이 신호환경 변경을 새 승인 범위에 명시한다. 지도·현재467정지선/등체·실제카메라속성/부모/장착 설정·차체가 불일치하면 출발 금지.
- WSL/CARLA/SR 각최대1회, ROS2 peer/core·인지worker 각1개, 정상요청최대1201·제어창60초simulation·전체600초wall/정리20초예약, 실제재시도0. 제어/Abort0.2초·guard0.05초·기존 P0·단일tick·원복 계약 불변.
- 정식 UAC Apply/Restore 각최대1회. 기존 CARLA TCP/UDP 두 규칙만 Windows172.29.80.1↔WSL172.29.86.81·포트2000–2002·EdgeTraversal Block, 앱별 WER Type1/Count2. 종료 후 Actor·신호그룹·World·Windows·WSL 독립 복구. 주소 불일치 시 확대 없이 차단.

## 실제 연결

`scenario_signal_trial.py:load/signal_plan`(명시적 저속 선택) → `scenario_runtime.py`(공식 SR 실행 사본/현재 지도·신호 결속/환경 소유) → `scenario_sensors.py:BorrowedSensorLease`(기존 GNSS/IMU/RGB/Radar·RGB 색 생산기) → `scenario_session.py` → `scenario_dds.py:ScenarioDdsPeer` → `scenario_ros2_node.py`의 같은 plan을 가진 단일 core → 기존 `ScenarioCoreBridge`/`Controller.step` → `SignalTrialActuation`/기존 `EndpointActuation` → readback/ACK → 순차 종료. 환경 복원은 SR 정리 후 World 복원 전에 수행한다.

기존15개 운영파일의 변경 전 원문은 `before/`, 최소 diff는 `implementation.diff`. 새 운영파일은 `config/scenarios/remote_route_signal_live10_v1.json`, `src/autonomy/scenario_signal_trial.py`, `src/autonomy/adapters/scenario_signal_trial.py`. 공통 Controller/Behavior/codec 알고리즘, R85 보류파일 및 기존 P0는 수정하지 않았다. 기존 source334 중319바이트 동일, 변경15+새3으로 현재337개 manifest. 검사는 `tests/test_scenario_signal_live_entry.py`, `tests/check_p1c_live_entry.ps1`.

## 집중 확인과 최초 오류

Python 고유11·공식 PowerShell5 = **고유16개 최종PASS**. 전체 기존검사 재실행 없음. Python 메서드 실행16회/고유11/중복5; 최초 오류·수정 영향 재확인만 수행. 초기 actual 프로필 진단 allowlist 누락1건을 운영 경계에 추가했고, 나머지 실패는 대역의 core중복소유/codec기대binding누락/중간경로hint0 fixture였다. `test-01`~`07.log` 원문과 초기 대역 소스를 보존했다. 단일core RED/GREEN/GREEN에 step각1, 실제 producer/codec/반환 검증은 대역이며 actual DDS PASS가 아니다.

공식 XOSC 스키마 통과(원본 불변), 저장Town02의 로컬 `carla.Map` 파서에서61점오차0/successor·차로일치. Client/RPC 없음. 경로30.000m, 정지선progress27.318110m, 앞범퍼2.439902m. 시작·RED정지예상지점·종점의 등체 투영 ROI가1280×720 안에 있음. 이것은 기하상 시야이며 실제 RGB색·실제 차체·현재World readback은 승인 후 확인한다. `geometry-check.json` 참조.

공식 PowerShell 실제 함수로 프로필/속도/예산·미승인 차단·해시변경 거부·dispatch 선택·WSL argv 대역5PASS. 최종 실제 사용 폴더 `prepare-attempt-01/` helper6/metadata/hash/문법 확인, 기존 diagnostics path gatePASS. Launcher 읽기 전용 Plan: 프로세스0·포트0·디스크충분. 방화벽두규칙 양Store/앱WER 이전 초기상태일치. 최초 제한 환경의 포트조회 AccessDenied 원문 후, 도구의 읽기 전용 권한으로 확인했다. OS UAC 요청은0.

## 남는 경계와 P1D

P1C 준비상 blocker 없음. 현재 Linux 주소·ROS import·실제 신호/차체/카메라 readback과 센서/제동readiness는 **새 승인 이후 기존 fail-closed 실행 경계의 필수조건**이며 지금 NOT_VERIFIED. 실제 안전성·조향·Abort 성공을 이 준비 결과로 선언하지 않는다.

P1D LEFT/RIGHT는 **BLOCKED**, 상세 `p1d-preparation.json`. 기존213점LEFT(5/1→224/1→8/1)·124점RIGHT(4/−1→232/−1→8/1), route hash·곡률/차체/codec 구현은 보존. LEFT의 실제 세션467/461 연결·종점 뒤monitor, RIGHT의 실제 governing signal(신호없음 미확인)·monitor 결속과 각각의 sealed 실제 선택이 남아 있다. 미완료 binding을 P1C 권한으로 우회하지 않았고 이번에는 회전 actual을 열지 않았다. 사용자 요청대로 P1C 승인 요청에서 멈춘다. 이후 LEFT→RIGHT 순 별도 승인·별도Run이며 자동 진행 금지.

P1A10/P1E 실제PASS, P1A20 도달·종점성공이나정속3초미달전체NOT_PASSED, P1C/D 오프라인완료·actual NOT_RUN, R85보류·M4미완료·과거tick지연원인UNKNOWN·일반비상Abort NOT_VERIFIED 유지.

**ROS2_DDS_NOT_RUN / CARLA_NOT_RUN / NO_UAC_EXECUTION / NO_GIT_COMMIT_PUSH.** WSL시작0, 모델추론0, 설정변경0, 승인claim0, ZIP0. Git HEAD/branch/index 보존. 다음은 이 Run의 단일 P1C 실행에 대한 새로운 직접 승인뿐이다.
