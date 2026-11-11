# M4 재개65 — 기능 진단 구현·오프라인 PASS / 실제 환경 진입 차단

2026-10-30 KST. **CODE/OFFLINE PASS, actual `LIVE3_ENVIRONMENT_BLOCKED`**. 새 기능 프로필의 실제 정상주기 **0/3, 미수행3/3**. 초기 PREPARE/첫 RGB의 기존 2초 충족 여부와 새 제동 경로의 실제 효과는 NOT_RUN이다. M4 INCOMPLETE.

## 구현과 검증 범위

재개64 산출물은 발견되지 않아 완료로 가정하지 않았다. 변경 전 HEAD `987261d0b15b31b66ab7511c5124231ab39844e8`, 미커밋 상태, 운영283파일 및 관련 검사·문서 총331파일은 `pre-transition/`에 저장했다. 운영 변경11파일, 기존 검사2파일 수정·새 검사1파일 추가. 전체 파일 목록/해시는 `source-delta.json`, `source-manifest.json`, 실제 변경은 `implementation.diff`를 참조한다.

| 파일·함수 | 실제 변경 |
|---|---|
| `scenario_phase.py: PhaseContract.configure_startup / startup_prepare / response_deadline / response_finished / startup_ready` | 명시적 `phase_brake_only_live3_functional_v1`에서만 최초 PREPARE와 첫 실제 RGB 응답 2초를 관측 기준으로 분리. 기존 owner가 정한 고정 normal_until(잔여 최대580초)에 종속. 첫 준비 후 기존2초 복귀. |
| `scenario_phase.py: defer_failure / close_deferred` | 책임을 인수한 SR owner에 Abort를 즉시 전달하고 소유 리소스 정리를 제동 판정 뒤 수행. 첫 Abort deadline 재생성 없음. |
| `scenario_detector_process.py: _exchange / close` | owner 경로의 실패에서 동기 close/kill/wait·상세 로그보다 먼저 실패 전달. owner 없는 기존 호출자는 즉시 정리 유지. |
| `scenario_sensors.py: 생성·read·close 경계` | phase 실패행 저장을 정리 단계로 미룸. 센서·worker 소유권 유지. |
| `scenario_session.py: ProposalLoop 초기화 / _start_sensors / _begin_stop / _termination_record / close` | 실패 owner 등록, SR owner 제동 진입, 실패 로그 지연 저장, 예외에도 소유 정리 시도. |
| `scenario_actuation.py: _record / close` | Abort 제동 판정 전 비필수 파일 flush를 메모리 기록으로 대체하고 뒤에서 저장. |
| `scenario_live3_authority.py`, `scenario_live3_runtime.py`, `scenario_diagnostic.py`, `scenario_runtime.py`, `scripts/run_m4_scenario.py`, `scripts/invoke_m4_scenario_session.ps1` | 새 프로필의 명시적 승인·고정 수명·source/binding·기존 진입점 연결. 기본 direct/기존 프로필 불변. |

긴 최초 대기 전 같은 World/Ego의 full brake/readback·정지 준비 근거를 요구한다. fault/child 종료/잘못된 binding·freshness·상위 만료는 차단한다. 정상 신규3주기와 준비 응답을 구분하며 정상 proposal과 최종 full brake를 분리한다. CYCLE.2/Abortbrake.2/guard.05/strict `>`·단일 SR tick·native 진행 불명 추가 호출 금지 유지. 모델·Controller·인지 임계값·원본 XOSC 변경 없음.

집중 Python **고유52 PASS/0 FAIL**, 실행65개 중 관련 변경 후 중복13개. PowerShell 실제 함수 대역 검사18개는 Python 검사 내 중첩 결과이며 합산하여 독립70개라고 표현하지 않는다. 최초 테스트 선택 오류1회는 잘못된 클래스 경로로 **0개 실행**, 운영 코드 수정 없이 선택만 바로잡았고 원본을 보존했다. `tests-01/02`, `boundary-tests-corrected`, 각 evidence와 `test-summary.json`이 근거다. 후자는 오프라인 단계 당시 `actual: NOT_RUN`이며 최종 actual은 별도 `assessment.json`을 따른다.

느린 정리·로그가 제동 판정 이후 실행됨, 첫 응답3초 합성에서 기존 프로필 차단/새 프로필 고정 상위 기한 내 진행, 후속 엄격 계약 복귀, 대역 정상3주기 step/consume/apply/readback 각3·ACK9, 부족한 예산/미확인 native/readback 누락·불일치/늦은 응답·중복 Abort·END ACK 소실·INVALID/STALE·권한/단일사용을 확인했다. 실제 CARLA 성공이나 원격 차량 추종 성능 근거가 아니다. 대형289검사·threaded163·C7 actual은 반복하지 않았다.

## 새 승인과 실제 첫 실패

새 Run `m4sr-live3-e1b742dbb257432698dc14631d196b8f`, approval `m4-live3-e1b742dbb257432698dc14631d196b8f`. 처음 자동 승인 검토가 첨부만으로는 실제 실행 승인을 인정하지 않아 **프로세스 시작 전 차단**했다. 사용자 직접 대화 승인 이후 같은 미사용 새 Run의 공식 상위 진입점을 1회 실행했다. `actual/direct-user-authorization.json`에 근거를 보존했다. 과거 승인을 재사용하지 않았다.

| 단계 | 실제 결과 |
|---|---|
| 새 profile/운영283해시·WSL/UAC 이전 Launcher reserve 검사 | PASS |
| Ubuntu-22.04 기동/owner holder | 신규1회, Windows PID32292/Linux PID308 |
| Windows–WSL 주소·읽기 전용 Plan | 172.29.80.1/20 ↔ 172.29.86.81/20, Plan1회 exit0 |
| peer import-only 진입 | 1회, Windows PID18308, **Bash exit2** |
| core import 및 실제 Python/ROS2 환경검사 | NOT_RUN |
| UAC Apply/Restore·CARLA·SR·DDS Context·추론·차량 명령 | 모두0회 |
| 실제 step/consume/apply/readback/ACK/END | 각각0 |
| supervisor | exit1, `IMPORT_ONLY_FAILED_peer` |

**CONFIRMED:** 새 실행 폴더의 `import-only.bash`를 Codex가 텍스트로 복사하는 과정에서 원본 LF 줄바꿈이 Windows CRLF로 바뀌었다. Bash 3행 `set -euo pipefail` 뒤의 CR이 옵션에 포함되어 `invalid option name`으로 끝났다. 기존432bytes/LF 원본과 새446bytes/CRLF14개 파일은 CRLF→LF 비교 시 정확히 동일하다. `entry-failure-analysis.json`은 바이트·SHA256·3행 hex를 보존한다. ROS setup/Python import 이전의 실패이므로 ROS2 설치나 DDS·제동 정책 실패로 해석하지 않는다.

오프라인 프로필·제동 검사에는 새 전달용 Bash 파일의 LF 보존 검사가 없었다. 이번 helper 생성 오류를 검사 PASS로 가리지 않는다. 실패한 파일을 고치거나 같은 승인으로 재실행하지 않았다. 실제 준비 진입 전후 운영283파일 해시는 동일하다.

## 정리와 보존

- holder STOP UTF-8 bytes `[83,84,79,80,10]`, 정상 exit0, 강제 종료0. Linux 수명9.230927258초. Plan PID34736 exit0, import PID18308 exit2.
- 종료 직후 Ubuntu Running은 원문 유지. 후속 Windows 목록 독립 조회 **2026-10-30 00:27:54 KST Stopped**. 새로운 기동·shutdown 없음.
- 소유 Windows PID32292/34736/18308은 Get-Process로 잔존0 확인. 첫 CIM 조회는 접근 불가였으므로 `process-final.json`의 빈 배열을 성공 근거로 쓰지 않는다. 오류와 대체 읽기 조회를 별도 보존했다.
- 방화벽 before/after 동일, 앱별 WER 키 absent. Apply 전 차단되어 Restore **NOT_REQUIRED / NOT_RUN**. CARLA Actor/World 복원과 서버 정상 종료는 **NOT_RUN**이며 과거 결과로 대체하지 않는다.
- actual RuntimeAuthority claim/소진 파일까지 미진입했다. 그래도 이번 WSL1회 및 무재시도 예산은 소진되어 **이 승인/Run 재사용 금지**. 새 `execution-closed.json`은 사후 종료 판정 기록이며 runtime 실행·성공 영수증이 아니다.
- V1·기존 V2/상태문서 본문·재개62/63 원본·이전 미커밋 작업 보존은 `preservation.json`. Git commit/push·Notion·설치·시스템 변경0. 재개55 전환 전 및56 actual은 그대로 참조하고 전체 대용량 재감사하지 않았다.

## 다음 하나

`NEXT_ACTION.md`: 새 per-run Bash helper의 바이트 보존과 WSL 기동 전 LF/실행 인자 검사를 최소 보완한다. 먼저 작은 오프라인 검증만 수행하고, actual은 새 사용자 승인·새 Run으로만 진행한다. 이번 작업에서는 오류 원본 수집·정리 후 종료한다. 재개62 정상0/3·Abort NOT_VERIFIED, 재개63 분석8 PASS, 과거 실패 및 기존 엄격 프로필의 판정은 소급 수정하지 않는다.
