# P1A 저속 원격 경로·목적지 정지 — 2026-11-07

**P1A_ACTUAL_PARTIAL_OR_FAILED. 실제 주행·Controller.step·consume·apply/readback 모두 0회 / NOT_RUN.** 새 승인 단일 준비 시도는 관리자 Apply 자식 exit 1로 CARLA 진입 전에 끝났다. 실제10km/h·20km/h 성공을 주장하지 않는다. 추가 UAC·WSL·실제시험 재시도는 하지 않았다.

## 원인과 종료 상태

- Run `m4sr-live3-c13423a0ab36413ebf73b3bc2e729468`, 프로필 `remote_prepared_endpoint_v1`, 스코프 `REMOTE_PREPARED_ENDPOINT`. 신규 직접 승인문은 `USER_ACTUAL_APPROVAL.txt`, 실제 소진/종료는 `execution/prepare-attempt-01/`에 있다.
- WSL 신규1회·Plan exit0·peer/core import-only exit0(Context0). UAC Apply1회, PID30000, 2026-11-07 21:04:54~58 KST에 `EXIT_OBSERVED`/exit1. 취소 반환으로 기록되지 않았다. 실제 표시·사용자 클릭은 추정하지 않는다.
- **CONFIRMED:** 준비 폴더를 새 분석 경로 아래에 생성했으나 `prepare_m4_diagnostics.ps1`은 `results/analysis/2026-10-12-m4-system-integration/` 내부만 허용한다. Plan은 이 검사 이전에 반환하여 누락을 놓쳤다. 당시 실제 소스의 비교식으로 `RECORD_PATH_OUTSIDE_THIS_TASK`를 오프라인 재현했다. **실제 관리자 자식의 최초 예외는 NOT_VERIFIED:** stderr가 기존 도구에 기록되지 않았으므로 이 문자열을 실제 오류 원문으로 바꾸지 않는다.
- CARLA/SR/DDS/센서/인지worker/차량 제어0. 실제 속도·종점 위치·ACK·readback·Actor/World 복원은 NOT_RUN. native tick 약1.232초 원인은 UNKNOWN, 실제 Abort 제동은 NOT_VERIFIED 유지.
- Windows 방화벽 두 규칙의 PersistentStore/ActiveStore 전후 동일, WER 앱키 없음. 설정 백업/적용 폴더가 생성되지 않았고 변경이 없어 Restore는 **NOT_NEEDED / 0회**다. 실행한 원복으로 PASS를 만들지 않는다.
- holder는 STOP LF → OWNER_STOP → exit0. import-only 두 프로세스 exit0, CARLA 프로세스/연결0. 종료 직후 Ubuntu Running, 별도 읽기 전용 조회 21:06:30 KST에서 Stopped. 제한된 도구 권한의 첫 상태 조회 오류도 원본 보존했다. 배포판 재기동·강제종료0.

## 구현과 집중 검증

첫 실제 연결: `scenario_endpoint.py`/신규 `remote_prepared_endpoint_low_speed_v1.json`(road12/lane−1 약40m·10km/h·60초·1201요청), 기존 Launcher/delivery/authority/runtime/ROS2 분기에 명시적 opt-in만 추가했다. prepared route·단일 remote Controller·SR sole apply·다음frame readback·END ACK·endpoint termination을 연결했다. 시작 제동 확인, 지도/차로 결속, 속도/위험/소유권 감독과 마지막 정지 확인을 요구한다. SR 정차 monitor는 목적지 약40m 뒤이며 가상 lead 및 FOLLOW gap 성공 판정은 사용하지 않는다.

종점은 위치 센서/GT 각각0.5m 이내·속도 각각0.2m/s 이하 연속1초, 정상 명령/readback, 실제 이동≥1m·peak>0.2m/s, 최종제동 및 정리 모두 필요하다. timeout/Abort는 성공이 아니다. 기존 Controller/센서 및 R75/R78/R84/R85 선택 경로, P0 tick_returned/PacedWorld.tick, 정상/Abort0.2초·guard0.05초·회복tick최대1은 보존했다. 변경 전 원문 `before/`, 시도 당시 diff `implementation.diff`, 실행 판본 `actual-source/`.

집중 고유 **23 PASS**(신규Python15·PowerShell6·기존 직접관련2), 공식XOSC XSD PASS. 실패한 fixture/잘못된 클래스명 실행 원본은 보존했다. 전체68/25/85/163/threaded를 반복하지 않았다.

실패 후 **최소 수정 2파일**: `prepare_m4_diagnostics.ps1:Assert-M4RecordPath`로 기존 허용경로식을 그대로 재사용하고 `-ValidateRecordPathOnly`로 자원 없는 검사 제공. `invoke_m4_live3_preparation.ps1:Invoke-Live3PreparationGate`가 그 실제 consumer를 WSL/claim/UAC 전에 호출한다. 허용경로·방화벽·WER 정책을 확대하지 않았다. 추가 고유 **7 PASS**: 원래비교식/유효경로/실패경로/경로이탈/공식gate성공·실패/호출순서. 첫 path 대역 오류는 동적 AST의 PSScriptRoot 미설정이며 테스트만 보완, 원본 `post-failure/path-tests-01.log` 보존. **총 고유30 PASS는 오프라인 근거이며 새 실제 성공이 아니다.** 사후 코드·diff·manifest는 `post-failure/`에 별도 보존했고 실제 실행에는 사용되지 않았다.

## 실제 호출과 다음 한 작업

이번에 실행한 명령(실패한 Run의 원본 기록, **재실행 금지**):

```powershell
& 'C:/Users/USER/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/powershell/pwsh.exe' -NoProfile -File scripts/invoke_m4_live3_preparation.ps1 -RecordDirectory results/analysis/2026-11-07-p1a-live-entry/execution/prepare-attempt-01 -Execute
```

예산 소진·소스 변경으로 기존 승인/manifest/helper는 재사용할 수 없다. 다음 한 작업은 **기존 허용 루트 아래 새 최종 준비 폴더와 사후 수정 manifest를 결속한 P1A 저속 단일시험을 새 승인으로 수행**하는 것이다. 새 Run·승인서는 이번에 추가 발급하지 않았다. P1B·다른 기능·20km/h시험은 보류다.

Git HEAD/branch/index 및 기존 raw/실패/성공/미커밋을 보존했다. 최종 `preservation-final.json`, `assessment.json`과 범주별 ZIP `delivery/BUNDLE_INDEX.json`을 참조한다. 원본의 실제 실행판과 사후 수정판을 혼합하지 않는다. 03_SENSOR_DATA/04_DDS_CONTROL/05_SCENARIO 실제 자료는 생성되지 않았으며 빈 성공 패키지를 만들지 않는다.
