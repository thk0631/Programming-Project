# 재개73 최종 결과 — 실제0/3·RPC 정수 경계 차단, Windows 원복 미완료

2026-11-02. Run `m4sr-live3-459060134e8440b1b9df1ec3a20f19f8`. **LIVE3_PREFLIGHT_BLOCKED / 전체 NOT_PASSED / M4 INCOMPLETE**.

- 실제 정상 **0/3**, 원격 Controller.step·consume·apply·readback·phase ACK 각각 **0**.
- 기능진단10초/strict0.2초 **NOT_RUN**. CYCLE_DEADLINE과 R67 해시검사 이동의 actual 효과 **NOT_VERIFIED**.
- 실제 알림 전달 PASS, UAC Apply exit0, CARLA 서버1회, 공식 읽기전용 RPC 응답 PASS. 이후 PowerShell의 World ID 자료형 검사 FAIL로 SR/DDS/인지/센서/차량제어 진입0.
- 서버 exit0·강제종료0, holder STOP LF exit0, 최종 Ubuntu Stopped, 소유PID/서버관련프로세스/포트 잔존0.
- **Windows 원복은 미완료**. 최초 Restore와 별도 직접승인 Restore가 각각 OS 취소 반환(관리자 자식PID/exitcode 없음). 승인된 요청 각1회 소진. 두 방화벽 제한 및 앱별 WER가 실제로 남아 있음. 사용자 조작/창 표시 여부 UNKNOWN. 추가 UAC 요청·재시험 없음.

## 실제 진행과 실패

최종 폴더 `execution/prepare-attempt-01/`의 공식 writer가 만든 알림을 실제 consumer가 WSL 이전과 UAC 직전에 동일 SHA로 검증했다. `notification-pre-wsl.json`, `notification-before-uac.json`에 기록. 운영소스290/helper6 동결이 종료 이후까지 유지됨.

WSL holder WindowsPID14884, Ubuntu 초기Stopped. import-only peer/core2회는 Context/DDS 참여자0. UAC Apply 06:08:50 UTC 요청, 관리자PID356 exit0. 서버PID24796, 생성06:09:16.3840705 UTC. 기존240/300초 준비창을 유지했다.

`results/m4/m4sr-live3-459060134e8440b1b9df1ec3a20f19f8-checks/preparation-invocation/rpc-child-108.json`: 실제 RPC child exit0, closed=true, client/server0.9.16, map `Carla/Maps/Town02`, World ID **17857865849068118606**, elapsed **0.0442669109999656초**, mutation_calls=[]。 이 숫자는 PowerShell JSON에서 `System.Numerics.BigInteger`로 보존된다. 기존 `Invoke-M4RpcPreparation`은 `[long]`만 허용해 `RPC_RESPONSE_BINDING_INVALID`로 거부했다. **직접 원인 CONFIRMED**. 서버 연결 실패·DDS 실패·제어시간 초과가 아니다. Window Show도 동일한 잘못된 정수 검사를 가지고 있었으나 actual은 앞 gate에서 차단됐다.

감독기 runtime NOT_RUN, normal_run_entered=false. `server_identity_matched=false`는 runtime 직전 검사를 실행하지 못한 결과이며 외부 서버를 발견했다는 뜻이 아니다. supervisor/server exit0과 전체 preparation exit1을 구분한다. `network-result.json`의 SYSTEM_STATE_READBACK_CHANGED는 원복 실패 후 설정차이를 감지한 종료결과이며 최초 RPC 차단원인과 별개다.

## 이번 구현

1. `scripts/m4_live3_delivery.py:write_uac_notification`: 공식 `--notify-uac`, 정확한9필드/승인·source·helper SHA 결합, 배타적 생성. 준비완료/관리자승인 자체를 생성하지 않으며 WSL 전 실제 최종 위치에서 검증 가능.
2. `scripts/invoke_m4_live3_preparation.ps1:Read-Live3UacNotification`: 같은 consumer를 WSL 전/실제환경준비 후 UAC 직전에 사용. UTF8/BOM/필수필드·자료형·경로·결합을 검사하고 `ConvertFrom-Json -DateKind String`으로 UTC 문자형 보존. UAC 직전에는 별도 실제 readiness/holder 증거를 필수로 요구.
3. **실행 종료 후 별도 수정** `scripts/m4_rpc_preparation.ps1:Test-M4RpcWorldId, Invoke-M4RpcPreparation` 및 `scripts/m3_pi_window.ps1:Assert-M4WindowRpcEvidence`: uint64 범위의 정확한 정수만 허용하는 공통 판정. null/bool/string/float/decimal/음수/범위초과를 거부하고 원래 숫자는 변환하지 않는다. Run/PID/버전/지도/시각/포트소유/변이호출 차단은 유지. 공식 [World::GetId 선언](https://carla.org/Doxygen/html/dd/d5b/World_8h_source.html)은 uint64_t이다. 실제0.9.16 원본의 큰 정수와 일치하며 이 문서 자체를 로컬실행 증거로 대체하지 않았다.

운영코어·Controller·phase/시간계약·인지/WeatherGate·직접FOLLOW·공식SR/XOSC 불변. 실제동결 manifest와 종료후 manifest를 별도 보존했다. 수정된 경로의 actual은 재실행하지 않았다.

## 집중 검증과 원본

- 알림 writer Python3 + 실제 consumer13 + 기존 Window13 + 신규 World ID18 + 관련 RPC18 = 최종 고유 **65 PASS**.
- 총 실행91·중복26·최초FAIL1. 최초 consumer UTC 자동DateTime 변환 오류를 수정하고 최종13 PASS로 확인. 첫 음성검사의 다른 원인 거부 가능성을 기록하여 최종 실행만 해당 계약 근거로 사용한다.
- 종료후 World ID18/RPC18/Window13 = **49 PASS**. 실제 RPC 응답의 수정전 거부를 재현, 수정후 실제 함수→gate JSON→Show consumer→Python JSON의 값 보존 확인. 0/Int64경계/UInt64최대와 비정상값, 기존 소유권·timeout·Run/버전/지도 검사 포함. Window native 호출은 대역이며 새 RPC/WSL/CARLA0.
- `implementation-final.diff`는 실제 실행본, `post-execution-implementation.diff`는 종료후 두 운영파일 변경. `source-manifest-final.json`과 `source-manifest-post-execution.json` 구분.
- 최초 후보 d709...는 자원기동 전 UTC 검사로 폐기했고 실제 Run459...만 기동했다. 최초 자동승인검토 거절은 자원0 상태였으며 사용자의 별도 직접 승인 후 실제 호출1회.
- R71 raw332/R72 raw51 해시 불변. 수집 스크립트가 R71의 {bytes,sha256} 값을 문자열과 비교한 첫 집계오류는 schema를 맞춰 수정했으며 raw변경은 없었다.

## 정리와 남은 조치

서버/감독기 exit0, readonly RPC child exit0, import2 exit0, holder exit0/OWNER_STOP. 최종 독립조회 15:22:08 KST Ubuntu Stopped, 관련PID/포트0. 프로젝트/SR Actor생성0이며 World/settings/weather/view/Actor 복원과 실제 차량제동은 **NOT_RUN**으로 둔다. ClearNoon/동일World A~E도 이번 actual에서는 NOT_RUN.

최초 Restore 06:13:21~06:15:23 UTC와 별도 승인 Restore 06:19:02~06:21:05 UTC 모두 UAC_OR_LAUNCH_FAILED(OS 취소반환). 승인 요청별 원본을 보존했고 실패코드를0으로 바꾸지 않았다. `final-independent-readback.json`에 Persistent/ActiveStore 두 규칙의 제한 및 앱별WER 잔존 확인.

**우선 Windows 대화형 관리자 PowerShell에서 기존 백업을 사용한 원복과 독립 readback을 완료해야 한다.** 정확한 명령은 `WINDOWS_RESTORE_REQUIRED.md`. 이후 새 별도 실행승인으로 수정된 정수 경계를 포함한 센서→원격Controller3주기를 검증한다. 이번 Run/승인은 재사용 불가. 추가 기능·자동 재시험·Git/Notion/설치0. 과거 R19 FAIL/R28 directFOLLOW PASS/R56 C7 PASS, M3/M5 미완료를 보존한다.
