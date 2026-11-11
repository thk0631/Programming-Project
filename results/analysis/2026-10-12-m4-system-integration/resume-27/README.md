# M4 재개27 — ClearNoon 정상 FOLLOW 오프라인 사전검토

2026-10-14. **BLOCKED — 핵심 FOLLOW 경계는 오프라인 검증을 통과했으나, 다음 새 승인 ID의 동일 World·워밍업 0·단일 실행 예산 연결이 아직 없다.** 이번에는 실제 승인/Run ID를 확정하거나 실행하지 않았다. 이는 새 실제시험의 dispatch(승인에 맞는 실행 경로 선택) 준비 차단이며 인지·주행 성능 FAIL 판정이 아니다.

## 1. 확인한 과거 결과

- 재개19 `actual-assessment-final.json`: 정상 요청/다음 프레임 확인 **64/64**, CRUISE40+FOLLOW24, 마지막 안전제동 다음 프레임 확인 PASS. 3.20초 READINESS_LOST_AFTER_START, 정상 정지/전체 FOLLOW NOT_PASSED. 18초 만료 actual은 미검증.
- 재개20: frame114220 큰 선행차 영역의 suitcase 분류 및 confidence 필터에 따른 유효 차량 소실 CONFIRMED. 차량 최고 confidence .071740은 기존 연결 기준 .1 미달. 114218 .582010, 114219는 기존 stride 재사용이며 새 추론 없음. 분류 변화 근본 원인 UNKNOWN.
- 재개22/26: 14필드 날씨 계약 및 공식 SR 환경 적용 경계 구현. 재개26 실제 BRAKE_ONLY에서 적용·유지·초기 날씨 복원 PASS. 이는 ClearNoon 정상 FOLLOW나 오분류 해결의 증거가 아니다.
- 재개26 최초 Restore의 UAC 취소 반환/전체 FAIL 원본 유지. `restore-recovery-01/final-assessment.json`의 별도 승인 Restore exit0 및 독립 readback PASS를 최신 원복 근거로 사용했다. 성공 기록으로 최초 실패를 덮어쓰지 않았다.

## 2. 운영 경계 검토

| 경계 | 소스/검증 | 결과와 한계 |
|---|---|---|
| 공식 SR 환경 처리 후 ClearNoon | `scenario_weather.py:WeatherGate.apply_initial/check`, `scenario_runtime.py:PacedWorld/runner_type` | 검증된 공식 초기 호출에만 전체14값 적용; World ID·유한값·readback 오차≤1e-5. 추가 set_weather 차단/latch. 오프라인 PASS + 재개26 제한 actual PASS |
| 센서/정상 명령 전 재확인 | `scenario_session.py:_start_sensors/ProposalLoop.record/step` | BEFORE_SENSOR_PREPARATION, BEFORE_SENSOR_READINESS, BEFORE_FOLLOW_ACTIVE, BEFORE_NORMAL_COMMAND 확인. 변경 시 다음 가속 차단 |
| 실제 입력 및 lead readiness | `scenario_sensors.py`, `scenario_detector_process.py`, `scripts/scenario_detector_worker.py`, `scenario_actuation.py:_sensor_lead_valid` | GNSS/IMU origin4, RGB/Radar source/frame/time/freshness, 워커 요청응답 일치, 실제 RGB 전달 경로 유지. raw 수집 .05와 연결 기준 .10 구분; RF-DETR/전처리/2초 제한 불변 |
| 유효 lead 없을 때 | `ProposalLoop.step`, `ScenarioActuation.step` | 시작 전 full brake/lead 준비2초; 시작 후 readiness 소실은 안전중단 latch. 다음 정상 관측이 돌아와도 자동 재개 없음 — 신규 대역 검사 PASS |
| CRUISE/FOLLOW 명령 확인 | `ScenarioActuation.confirm_previous/step` | 다음 기존 SR frame에서 확인 전 다음 정상 가속 불가. 값·flags·frame 오류 제동. 과거 64/64 계약 유지, 신규 actual 아님 |
| 정상 정지/timeout 구분 | `scenario_termination.py:FollowTermination`, `scenario_evaluation.py`, `ProposalLoop.step` | FOLLOW_ACTIVE 최초 시각부터18초. 정상 정지 후보/안전중단/TIME_WINDOW_EXPIRED 구분, 마지막 안전제동 다음 frame 확인 후 SR 종료. 테스트 PASS, 실제18초 만료 미검증 |
| 정리/복원 | `scenario_runtime.py:cleanup_manager_once`, `scenario_lifecycle.py:restore_world` | 센서·워커→SR Actor→등록 friction 단일 정리, 신규 Actor 잔존0, 같은 World의 초기 settings/weather/view RPC 확인. 독립 서버 종료 판정 유지; 재개26 actual 근거 재사용 |
| tick/제어 작성자 | PacedWorld/ScenarioSession/ScenarioActuation | SR만 tick, 단일 차량 명령 작성자, 기존 dt.05/NO_CATCH_UP 유지. 추가 tick/sleep 구현 없음 |

## 3. 차단점: 새 FOLLOW 승인 연결은 아직 준비되지 않음

`scenario_runtime.py:same_world_session`은 과거 명시 ID 목록이다. 재개19는 정상 FOLLOW, 재개23/26은 BRAKE_ONLY 전용이다. 새 ID를 메모리 대역에 넣으면 일반 `validate_approval()`를 통과하지만 `same_world_session=False`가 된다. `execute()`를 실행하지 않고 AST로 분기를 확인한 결과, 해당 선택은 legacy 저장 RGB 워밍업10 경로이며 SameWorldClient 사용 경계도 달라진다.

PowerShell 실제 선택 부분만 추출한 검사에서도 미등록 ID는 공용 `execution-budget`을 선택하고 재개19의 단일 서버 전용 가드가 적용되지 않았다. 다른 진단·영수증·기존 경로 검사는 여전히 존재하므로, 이것을 실제 서버가 무조건 시작되거나 모든 보호가 우회된다는 뜻으로 해석하지 않는다. **선언값 max_server_starts=1 / warmup=0만으로 실행 선택이 보장되지 않는다는 것이 확인된 문제다.**

재개19 ID를 유지하고 Run ID만 바꾸면 엄격한 이전 Run ID 검사에서 거부되고, 이전 실행 경로·예산을 재사용할 수도 없다. 23/26을 FOLLOW로 바꾸는 것도 거부된다. 이번에는 새 실제 ID를 만들거나 운영 소스를 변경하지 않았다.

다음 새 승인 후 필요한 최소 연결: `scenario_runtime.py:same_world_session/validate_approval` 및 `invoke_m4_scenario_session.ps1` 승인·전용 예산 분기에 새 승인/Run ID를 명시하고, FOLLOW/M4Town02/동일 World/저장 RGB warmup0/서버1/주행1/고정 조건을 함께 강제한다. 미등록 ID의 legacy 경로 진입은 새 시험에서 허용하지 않는다. 새 연결을 대역으로 확인한 뒤에만 실제 준비한다.

## 4. Windows/WSL 원복 검토

- 기존 `scripts/prepare_m4_diagnostics.ps1`의 Restore는 유지한다. 해당 실행 `before.json`의 TaskId·앱 키·정확한 규칙2개/소유 변경을 확인하고, 다른 변경이 있으면 덮어쓰지 않는다. CARLA 잔존 시 원복을 진행하지 않는 경계도 유지한다.
- 별도 복구에서 성공한 `resume-26/restore-recovery-01/invoke-restore-once.ps1`은 기존 Restore를 독립 PowerShell `-File`로 실행하고 **Process.ExitCode**를 수집한다. UAC 거부/실행 실패는 비영 반환이며 자동 재요청 없음. 이 패턴을 다음 새 실행 기록에 연결하고 원복 후 독립 readback을 필수로 유지한다. 과거 스크립트의 고정 ID·소진된 영수증 자체를 다시 실행하지 않는다.
- 부분 적용/원복 실패 시 before/applied/실제 종료코드/readback을 보존하고 실패로 보고한다. 추가 UAC 재요청은 새 승인 없이는 하지 않는다. 취소 재발을 기술적으로 방지하거나 원복 성공을 보장한다고 주장하지 않는다.
- WSL은 재개26에서 검증한 제한 수명 foreground 유지 및 LF STOP/exit0 확인 방식을 다음 승인에 맞춰 사용한다. 현재는 목록만 조회했으며 **Ubuntu-22.04 Stopped**. 다음 실행의 실제 Linux IP/라우팅·Plan은 WSL 기동 금지 때문에 이번에 수행하지 않았다.
- 현재 호스트 읽기 조회: CARLA 프로세스0/관련 TCP 연결0, 앱별 WER 키 없음. 기존 TCP/UDP 규칙은 Active/Persistent 총4건 모두 주소·포트 Any, Edge DeferToUser, 기존 Public/Inbound/Allow/Enabled 유지. 과거 독립 readback과 일치한다. 첫 sandbox 조회의 접근거부는 별도 원본 보존 후 호스트 읽기 권한으로 조회 성공했으며 WSL 기동/UAC/설정 변경은 없었다.

## 5. 이번 검증 및 보존

- `check_offline.py`: 기존 Resume18 **24**, Resume19 **4**, WeatherTests **15** + 메모리 새 ID 선택/lead 소실 후 복구 차단 **2** = **45 PASS, FAIL0, ERROR0, SKIP0, exit0**. 프로젝트 내부 격리 임시폴더. 공식 SR update 메서드의 대역 실행 포함, 실제 SR/CARLA 실행 아님.
- `check_dispatch.ps1`: 운영 PowerShell의 순수 선택 부분만 실행하여 과거/미등록 ID **2건 확인, exit0**. 확인 검사 PASS는 준비 READY를 의미하지 않는다. 미등록 ID의 연결 부족을 재현했다.
- 로그: `python-tests.log`, `python-test-result.json`, `python-dispatch-finding.json`, `powershell-dispatch-finding.json`, `current-readonly-state-host.json`. 최초 제한 환경 조회는 `current-readonly-state.json`.
- 운영 소스·설정·모델·공식 SR·원본 XOSC 수정0. 이번 폴더 분석 도구/결과 및 문서5개만 추가 기록. `before.json`의 원본 해시와 최종 `preservation-check.json` 대조. V1 SHA256/크기, 기존 미커밋 운영 파일, 과거 결과 보존. Git HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 유지.
- CARLA/Client/RPC/WSL기동/UAC/ScenarioRunner실행/새추론/실제FOLLOW/시스템변경/commit/push/Notion **모두0**. 실제 Run ID·승인 영수증 생성0.

## 6. 다음 단일 실제시험 제안 — 아직 미승인/NOT_RUN

1. 먼저 새 승인/Run ID로 위 최소 dispatch 및 전체 준비·원복 호출 연결을 확정하고 소규모 오프라인 검사. 이전 승인·준비 답변·영수증 사용 금지. 새 관찰 준비 확인 또는 그 실행에 대한 명시적 면제, 새 source manifest 필요.
2. WSL 단일 유지 세션에서 양쪽 현재 IP/경로와 읽기 전용 Plan 확인; 기존 보호 조건 불일치 시 중단. 새 before.json으로 기존 범위 UAC Apply1회/독립 readback, 종료 Restore1회/독립 readback. 거부 시 자동 재요청0.
3. **서버 최대1회, FOLLOW 시도 최대1회, 자동재시도0**. Town02/같은 World/지도 load·reload0/dt.05/SR tick1주체/ClearNoon14필드/저장 RGB warmup0. 기존 차량·정지 lead 및 경로 유지.
4. 초기 범퍼 gap10±.5m, 요청속도 상한10km/h(실제 최고속도를 보장한다는 의미 아님), 목표gap3m, 접근≥1m, 최종GTgap2.5–4.5m, gap<2m 안전중단, 센서·GT≤.2m/s 연속≥1s, lead준비2s, FOLLOW_ACTIVE부터18s. 정상 명령과 마지막 제동은 다음 기존 SR frame에서 readback.
5. 정상 정지·안전사건0·정상 명령 전수readback·전체 정리/원복 증거 충족 시 제한된 FOLLOW PASS 검토. 인지 소실/안전감독 개입은 정상 완료가 아니고 즉시 latch 제동. 18초 정상 정지 미달은 TIME_WINDOW_EXPIRED/NOT_PASSED. 환경/인프라 실패와 주행 평가를 구분한다.
6. ClearNoon에서도 car→suitcase 소실이 재현되는지 RGB원본/hash·raw검출·source/frame/time·Radar·후보단계·날씨·명령을 같은 실행으로 보존한다. 기준 완화/관측 재사용 확대/재추론으로 원본 대체 금지. 실행 후 Actor/World/서버/Windows/WSL 각각 독립 판정하고 추가 실행 없이 종료한다.

재개19 NOT_PASSED, 재개20 직접 분류소실 CONFIRMED/근본원인 UNKNOWN, 재개21 과거 주행날씨 UNKNOWN, 18초 actual 미검증, 재개12 timeout 및 Unreal 근본원인 OPEN, M4 전체 미완료를 유지한다.
