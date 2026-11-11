# F01 20km/h 관리자 Apply 최소 복구

**ADMIN_RECOVERY_FOCUSED_PASS / MANUAL_ENTRY_CONDITIONAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.** F01 주행 기능은 변경하지 않았다. 기존24검사/합성563·ACK1689는 재실행하지 않고 보존했다. 새 Run은 `m4sr-live3-97d74f453bc44d30b6d0b000b1060309`, source353/helper6, OBSERVE 미게시·claim/WSL/UAC/CARLA0이다.

## 확인된 원인과 UNKNOWN

실패 Run `m4sr-live3-3db62883c45648fe85a06abddd62f009`: 2026-11-10 08:15:22.626 KST 관리자 PID25872 시작, 08:15:23.626 exit1. 예외 원문/자식 stdout/stderr가 없어 최초 원인은 **UNKNOWN**이다. diagnostics-settings 백업 생성 전 중단됐고 SessionExit=null, CARLA/SR 주행 호출 전이다. 과거 기록은 수정하지 않았다.

기존 `Assert-NoCarla`는 remote port만2000~2002인 임의 TCP 연결도 차단했다. 이는 로컬 서버 포트 보호와 다른 조건으로, 재현 입력에서 과잉 차단임을 확인했다. 그러나 실패 원본 PID22784의 두 행은 **local2000**, remote0/443, State=null/1이고 주소/상태 타입/프로세스 생성 시각이 없다. 이를 원격 포트만 일치한 경우나 Closed로 재해석하지 않는다. 과거 실제 오류를 이 결함 때문이라고 확정하지 않았다.

사용자가 개발 중 Windows 재부팅을 보고했다. 이번 읽기 전용 조회(2026-11-10 08:27:59 KST)에서는 Boot/PID22784/TCP/UDP/IPv4/방화벽 CIM 접근이 거부됐다. 동일 조회 재시도·권한 상승·다른 API 우회는 하지 않았다. WER 키 없음만 읽었다. 마지막 부팅 시각·현재 PID 실행파일/명령줄/소유자/생성 시각·현재 포트와 방화벽은 **UNKNOWN**이다. 실패 당시 저장된 `address-comparison.json`은 Windows172.29.80.1/20, Ubuntu172.29.86.81/20, NAT/동일 서브넷/게이트웨이 일치를 기록한다. 이는 실패 준비 당시 근거이며 현재값이나 재부팅 원인 여부를 대신하지 않는다.

원본: `windows-current.json`, `read-current.ps1`, 실패 Run의 `admin-apply-result.json`, `address-comparison.json`, `network-result.json`. 조회 스크립트 최초 괄호 오타는 OS 조회 전 parser에서 중단됐고 `read-current-initial.ps1.txt`로 보존 후 수정했다. CIM 거부 후에는 재조회하지 않았다.

## 최소 수정

- `scripts/prepare_m4_diagnostics.ps1`: 프로세스/포트/설정 적용 단계 기록. local Listen/Bound/활성 바인딩·TIME_WAIT·unknown/미형식 상태 및 UDP 로컬 바인딩은 계속 차단한다. remote-only 연결과 명시적인 Closed 상태만 구분한다. 실제 CARLA/CrashReport 프로세스와 조회 실패도 계속 차단한다. 포트 행은 protocol/local+remote주소/포트/명시 상태/PID/판정, 소유자 행은 파일/명령줄/생성 시각/GetOwner 결과를 남긴다. 조회 중 PID 소멸은 별도 상태이며 허가로 쓰지 않는다. 설정 적용 오류를 기록하기 전에 첫 예외를 보존하고 기록 실패가 기존 finally rollback을 막지 않게 했다.
- 신규 `scripts/invoke_m4_diagnostics_logged.ps1`: 같은 UAC 자식 프로세스 안에서 기존 prepare 스크립트를 호출한다. 별도 관리자 실행/WSL 실행을 추가하지 않는다. 설정 백업 생성 전부터 stdout/stderr, 사건 JSONL, 최초 ErrorRecord/InnerException/발생 파일·줄·stack·단계·변경 시작 여부 및 종료 코드를 남긴다. 원복 경로는 기존 스크립트다. 로그 실패는 제어/원복 예외를 덮지 않으며 사용한 로그는 덮어쓰지 않는다. Run/OBSERVE·본체와 wrapper 소스 해시를 실행 전 확인한다.
- `scripts/m4_live3_delivery.py`: 기존 helper6/manifest 방식에서 `invoke-admin.ps1`의 대상과 해시 검사키만 새 기록용 wrapper로 생성한다. `-Verb RunAs`, Apply/Restore 각1회, 기존 finally/readback 구조는 유지한다.
- 신규 검사 `tests/check_f01_admin_recovery.ps1`, `tests/check_f01_admin_handoff.ps1`. 운영 기존350파일 바이트 동일, 기존 운영2수정/신규1이다. Git index 불변. F01 정책/센서/Controller/속도/시나리오 변경0.

TCP 상태 이름은 [Microsoft Get-NetTCPConnection 문서](https://learn.microsoft.com/powershell/module/nettcpip/get-nettcpconnection)의 구분을 사용한다. 과거 JSON 숫자1을 .NET 또는 CIM의 다른 enum으로 임의 매핑하지 않는다. 로컬 바인딩/재사용이 불명확한 상태는 서버 실행이라고 단정하지 않으면서도 출발을 허가하지 않는다. kill/방화벽 제한 해제/검사 제거0.

## 직접 영향 검사

고유26사례 최종PASS: 포트/초기 오류/로그 실패/중복 기록15, 기존 정책 대역 Apply·부분실패 rollback5, 실제 delivery writer/hash1, 사용자 읽기 전용 gate5. `verification.json`, `focused-02/result.json`, `rollback-01.log`, `delivery-01.log`, `handoff-01.json`. 실제 Windows 설정 변경을 이용한 검사가 아니라 외부 OS 대역/순수 파일·공식 운영 함수 검사다. 기존24개 F01 검사를 다시 돌리지 않았다.

수정 전후 remote-only 및 Closed 입력의 과잉 차단을 재현했고 Listen/Bound/local active/TimeWait/unknown/untyped1/UDP/CARLA 프로세스/조회 실패 차단을 확인했다. 첫 예외의 메시지·타입·파일·줄·InnerException·stdout/stderr·exit, 로그 기록 실패 중 첫 오류/정리 finally 유지, 기존 증거 재사용 차단을 확인했다. 최초 검사 중 PowerShell 배열 결합 괄호 오류가 발견돼 수정했다. `focused-01` 실패 원본을 보존하고 해당 검사를 재실행했다.

## 새 사용자 실행 인계

폴더: `results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-03/`.

`POWERSHELL_COMMAND.txt`의 한 줄은 기존 `observe-once.ps1`을 호출한다. 신규 부분은 **OBSERVE 전** 읽기 전용 `capture-current.ps1`이다. Windows 마지막 부팅 시각과 실패 시각, PID22784 생성 시각/현재 정체, TCP/UDP/IPv4, 방화벽 양 store/WER를 수집하고 `prepare-attempt-01/current-environment.json`에 일회성 저장한다. 현재 PID 생성 시각이 실패 이후거나 현재 마지막 부팅이 실패 이후면 같은 과거 PID로 취급하지 않는다. 현재 연결이 재부팅을 넘어 유지됐다고 가정하지 않는다.

조회 실패·방화벽 기준 불일치·WER 존재는 **OBSERVE/WSL/UAC 전에 차단**한다. 조회 스크립트와 과거 방화벽 기준 파일도 새 준비 해시에 결속했다. 사용자 정상 PowerShell의 결과가 실제 현재 상태를 채우기 전까지 여기서 현재 Windows 준비 완료라고 선언하지 않는다. 이 사용자 실행 경로는 요청된 정식 인계이며 Codex 권한 거부를 다른 도구로 우회해 실행하지 않는다.

읽기 전용 gate 통과 → OBSERVE → 새 승인 게시 → 기존 Launcher/WSL holder/필수 환경 검사 → UAC Apply1 → 동일 F01 20km/h 단일시험1/재시도0 → Q 또는60sim초 → 기존 종료 제동/Actor·World·spectator·소유 프로세스 정리 → UAC Restore1/독립 readback/평가기. 실제 포트 점유나 네트워크 변경이 있으면 공식 guard에서 차단하며 해당 최초 예외가 새 로그에 남는다. Q는 PowerShell 콘솔 포커스에서 사용하고 Restore 완료 전 창을 닫지 않는다.

정확한 과거 Apply 원인/재부팅 인과/현재 Windows 상태는 잔여 UNKNOWN이며 실제 주행 성공은 미검증이다. 이번 작업은 **관리자 기록 결손·확인된 포트 판정 오류 보완 및 조건부 새 진입 준비**까지다. 이전 소진 Run/승인은 재사용하지 않았다. 실제 자원 실행0, 기존 원본/미커밋/Git index 보존.
