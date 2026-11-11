# M4 재개34 — 실행 인자 경계 오프라인 보완 (2026-10-26)

**OFFLINE_ENTRY_FIXED / 실제 WSL·Scenario DDS NOT_RUN.** 추가 셸 해석으로 Python 실행 파일 인자가 비는 현상을 로컬 대역에서 재현했고, 이를 제거하는 진입점을 검증했다. 재개33 당시 정확한 B/C/D 인자 원본은 없으므로 역사적 원인의 확정 수준은 **LIKELY**, 해당 시점의 정확한 변형 단계는 **UNKNOWN**이다.

## 확인된 오류와 재현 범위

| 경계 | 재개33 근거 | 이번 확인 및 한계 |
|---|---|---|
| A Windows 구성 | `../resume-33/phase2-invocation.json`, `run_phase2.ps1`: .NET ArgumentList, UseShellExecute=false, `-- /bin/bash ... -c ... "$1"`, dummy `$0=resume33`, 올바른 파일 경로 | 구성 CONFIRMED. script와 cwd를 바꿔 넣은 코드가 아님 |
| B wsl.exe native 전달 | 실제 GetCommandLineW 기록 없음 | 같은 .NET 방식의 **로컬 Python 기록기**로 argv/raw command line 확보(`ps-03/native-legacy-argv.json`). 당시 WSL 수신 원본은 아님 |
| C 기본 셸 → Bash | 재개33 `$0/$1` 기록 없음 | 기록기의 raw remainder를 외부 Bash에서 해석한 대역은 Python 인자 `[-u,-B,""]`; 추가 셸 없이 직접 Bash argv를 전달한 비교는 올바른 스크립트 유지 |
| D Python | 실제 stderr `can't find '__main__' module in '<project>/'`, exit1, Python 진입 표식 없음 | 로컬 Python에도 빈 실행 인자 `""`를 전달하면 동일 유형 오류 재현. **stderr의 디렉터리 표시는 디렉터리 문자열을 argv로 직접 전달했다는 증명은 아니다** |

공식 [WSL WslClient.cpp](https://raw.githubusercontent.com/microsoft/WSL/master/src/windows/common/WslClient.cpp)의 공개 소스에서는 `--`가 인자 구분만 하고, `--exec`가 기본 셸 사용을 끄며, 기본 경로는 셸 `-c`를 거친다. 이는 현재 공개 구현의 참고 근거이며 설치된 WSL 빌드와 동일함을 이번에 실측하지 않았다. 위 대역에서 외부 셸이 `$1`을 먼저 확장하면 빈 값이 된다. **추가 해석 + 중첩 인용이 가장 강한 원인 가설**이며 ROS setup의 당시 영향 등 다른 역사적 세부 사항은 미확정이다.

로컬 재현은 Windows Git Bash 5.2.37 / PowerShell 7.6.5 / Windows Python을 사용했다. `/bin/bash`, ROS setup, Python을 기록 대역으로 치환했고 MSYS 경로를 사용했다. Windows→실제 WSL→Ubuntu 전체 실행, ROS source 및 실제 Linux Python 호환성을 검증한 것은 아니다. 한글·공백 자체의 손상은 새 native argv 및 Bootstrap 대역에서 재현되지 않았다.

## 최소 변경

기존 `resume-33/` 실행 파일·원본은 수정하지 않았다. 기존 감독기를 새 운영 진입점으로 옮기고 전달/검증 부분만 보완했다. 기존 DDS 감독기 `scripts/check_m4_scenario_dds.py`와 `src/autonomy/`는 이번 변경 없음.

| 추가 파일 | 함수/경계와 역할 |
|---|---|
| `scripts/m4_dds_entry.ps1` | `ConvertTo-DdsWslPath`, `Assert-DdsFile`, `New-DdsEntryPlan`, `Assert-DdsEntryArguments`, `New-DdsEntryProcess`: 파일/절대경로/옵션 순서/새 승인·EntrySession·소스해시/예산 검증. Process 객체는 생성만 함 |
| `scripts/invoke_m4_scenario_dds.ps1` | 최상위 실행 경계, `State`, `Create-Owned`, `Record`, `finally`: 기본 Plan 전용, 새 승인+명시적 ExecuteApproved 필요. 기존 단일 holder/STOP LF/종료 기록 유지. 기동 시도 표식과 승인 소진 표식으로 오류 뒤 재진입 차단 |
| `scripts/m4_scenario_dds_bootstrap.bash` | 고정 파일 진입. 16개 named 인자 순서·일반 파일·정규화 경로 검증. ROS source 전에 readonly 변수로 보존. 실제 실행 대상 기록 후 quoted `exec` |
| `scripts/run_m4_scenario_dds_environment.py` | argparse/초기 계약 및 `main`: 명시적 output/approval/entry-session, `sys.argv[0]` 파일 검사, 이전 승인 사용 차단. 기존 환경검사→단일 supervisor 호출 재사용 |
| `tests/check_m4_dds_entry.ps1` | Windows 계획, native argv, 실제 finally 블록의 소유 프로세스 대역 검사 |
| `tests/test_m4_dds_entry.py` | 로컬 Bash→Python 진입 대역, 오류 거부, 기존 중첩 셸 메커니즘 재현 |

변경 전 구조(기록된 구성):

```text
wsl -d Ubuntu-22.04 -- /bin/bash --noprofile --norc -c
  'set -e; source <setup>; exec /usr/bin/python3 -u -B "$1"'
  resume33 <script>
```

변경 후 구조(배열의 각 요소로 전달, 문자열 재실행 없음):

```text
wsl -d Ubuntu-22.04 --exec /bin/bash --noprofile --norc <bootstrap-file>
  --python /usr/bin/python3 --script <absolute-regular-python-file>
  --project-root <root> --output <new-output> --approval <new-output/approval.json>
  --entry-session <new-entry-id> --setup /opt/ros/humble/setup.bash --mode approved-smoke
bootstrap: exec <python> -u -B <script> --output ... --approval ... --entry-session ...
```

WSL 기동 전에 Windows 파일 존재/일반 파일/기대 파일 경로/drive→mnt 경로/23개 옵션/승인 연결·해시·한도·소진 여부를 검사한다. Ubuntu의 실행 가능 비트, 실제 mount 정규화, setup 파일, `/usr/bin/python3`, rclpy는 **다음 새 승인 세션**에서 확인한다. source가 위치 인자를 바꿔도 실행 변수는 유지된다. `eval`, `shell=True`, 추가 `bash -c` 사용 없음. holder도 `--exec` 직접 Python 인자를 사용한다.

실제 DDS Run/Session은 기존 supervisor가 새 UUID로 생성하고 approval SHA에 묶는다. EntrySession은 Windows/Bootstrap/Python/승인 파일을 잇는 별도 시작 식별자다. 기존 Run ID 접두어 `m4dds-resume33-`는 감독기 명칭일 뿐 UUID나 과거 승인을 재사용하지 않는다. 이번에는 실제 승인/실행 영수증을 생성하지 않았으며 시험 fixture는 OFFLINE로 표시했다.

## 오프라인 검증

| 검사 | 결과 | 근거 |
|---|---|---|
| 기존39 + 신규 로컬 Bash/Python12 | **51 PASS**, FAIL/ERROR/SKIP0, exit0 | `tests-03.json/txt`, `entry-evidence-03.json` |
| Windows 계획/native argv/정리 대역 | **14 PASS**, exit0 | `ps-03/powershell-tests.json`, native 기록 |
| 재개28 저장 입력 | **163개 명령·목표·전체 Controller 상태 일치**, step/consume 각각1 | `saved-evidence-01.json` |
| 기존 ROS2 v1 | **329표본 바이트 동일** | 같은 파일 |
| 운영 Python3.10 문법/PowerShell AST | PASS | `run_checks.py`, PowerShell 검사 |

고유 관련 검사는 합계65개(기존39+신규26). 서로 다른 재실행 횟수를 더하지 않았다. 누락/디렉터리/다른 파일/한글·공백/경로불일치/옵션순서/추가인자/실행파일부재/세션·예산불일치/사용된승인/중복요청/오류후STOP/타소유미접촉을 검사했다. 정리 검증은 실제 launcher의 finally를 대역 핸들로 실행한 것이며 WSL 종료 실측이 아니다.

최초 오류도 보존: `ps-01` 12PASS/2FAIL(기록기 UTF-8 미설정, cleanup fixture의 EntrySession 누락) → 대역 수정 후 ps-02/03 14PASS. `tests-01` 9PASS/2FAIL/1ERROR(로컬 Bash에 readlink 없음, 빈 Python 실행 오류의 한글 stderr 디코딩) → 외부 readlink 대신 Bash `cd -P/pwd -P`+symlink 거부, 기록 Python UTF-8 지정 후 tests-02 12PASS, 최종 tests-03 51PASS. 최초 제한 실행에서 MSYS named-object 접근 오류도 있어 허용된 로컬 Bash 실행으로 검사했으며 UAC/WSL/시스템 설정을 사용하지 않았다. 평가 기준·timeout 완화 없음.

## 보존 / 다음 단계

`preservation-check.json`, `diffs/`에 시작/종료 대조와 실제 변경분을 보존한다. V1 원문, 과거 V2, 재개33 전 파일과 재개28 raw, 기존 src/감독기 모두 보존. V1 519340bytes, SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94`. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13` 유지, 원격 재검증/commit/push 없음.

이번 WSL 호출·신규기동/실제ROS·DDS/CARLA/추론/차량명령/UAC/설치/시스템설정/Notion 모두0. 기존 Phase2 실패는 설치나 DDS 실패로 바꾸지 않는다. 재개28 직접 FOLLOW PASS, 재개19 실패, M4 미완료 유지.

다음 하나: [NEXT_ACTUAL_PLAN.md](NEXT_ACTUAL_PLAN.md)의 **새 승인** 이후 단일 스모크. 현지 Linux 환경은 아직 NOT_VERIFIED, 실제 Scenario DDS는 NOT_RUN. 이번 오프라인 보완만으로 실제 실행 PASS를 보장하지 않는다. 실제 smoke PASS 전 A/B/C 확대 없음.
