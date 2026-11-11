## 2026-10-30 — M4 재개66 실제 종료: 전달 PASS / 정상 0/3 / Abort 제동 CONFIRMED

**LIVE3_ACTUAL_PARTIAL_OR_FAILED**. 사용자의 직접 대화 승인으로 앞선 자동승인 차단을 해소하고 새 Run `m4sr-live3-4b7565b050c047f6834d46e8a993668a`을 1회 실행했다. 준비 1회·재전달 0회·WSL 신규 1회·UAC Apply/Restore 각 1회(exit0)·서버/SR 각 1회·peer/core Context 각 1·인지 worker 1. 전달 helper 6개와 운영 284파일의 고정 해시 유지, 실제 Bash 및 peer/core import PASS. 앞선 승인 대기 구간은 당시 기록으로 보존한다.

ActorPreparation **1.300000019 simulation초 PASS**, GNSS/IMU/RGB/Radar callback 각4. 실제 RGB108859 추론1회/저장 warmup0, 초기 PREPARE **1.881564744초**, 최초 응답 **1.515767265초**로 두 기존2초 관측 기준 충족. 첫 정상 요청108860(request-1)은 core callback까지 도착했으나 **CYCLE_DEADLINE**으로 step/consume/정상apply/readback 각0·ACK2(PARK/BEGIN)·END0, 정상 **0/3**. 준비 행 `normal_frames=29`를 정상 완료로 세지 않는다.

Abort→full-brake 다음 frame108861 readback **10.540232ms CONFIRMED**, 양의 최종 throttle0. 동일 SR PID에서 worker close는 제동 확인보다 **1.339734069초 뒤** 시작, worker exit0/강제종료0. 이번 실제는 DDS deadline 실패이며 인지실패 경로 전체를 실증한 것은 아니다. 정지차량의 명령 확인이며 이동차량 물리정지시간 보장도 아니다.

core exit1을 정상 cleanup PASS로 바꾸지 않는다(`DDS_CLEANUP_NOT_CONFIRMED`, `LIVE3_CORE_PROOF_NOT_MATCHED` 보존). core/peer IO·Context 닫힘, core alive=false/forced=false, 인지worker exit0, 최종 신규Actor0/friction단일정리, A~E World **13745125027081098829** 동일·Town02·지도load/reload0·settings/weather/view 복원 PASS. 서버exit0/프로세스·포트0, Windows 두규칙/WER 독립 원복 PASS. holderSTOP LF/exit0, 즉시Running 이후 **01:20:56 KST 독립조회 Stopped**. 전체 정상정리와 자원반납을 구분한다.

다음 하나: **request 수신→source 전체해시 검증→process_once 경계의 오프라인 지연 원인분석**. `run_core`는 수신큐가 비어 있지 않을 때 284파일을 동기 검증한 뒤 계산에 진입한다. 코드 경로는 CONFIRMED, 이번 해시검사의 시작/종료 시간은 미기록이므로 deadline 원인 확정은 UNKNOWN. 검증 삭제·기한완화·즉시 재시험은 하지 않는다. 이번 실제 진입 뒤 운영 변경/재시도0, 승인 소진·재사용금지. M4 INCOMPLETE, 재개62/65 실패·기존 성공/원본·V1/과거본문 보존, Git/Notion/설치0.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-66/assessment.json`, `ACTUAL_RESULT.md`, timing/sensor-control/cleanup-derived, `first-blocker.json`, `preservation.json`. 실제 raw는 `results/m4/m4sr-live3-4b7565b050c047f6834d46e8a993668a/`와 `-checks/`, `-server/`.

---

# M4 재개66 — 전달 오류 수정 / 실제 실행 직접 승인 대기

**DELIVERY_OFFLINE_FIXED_ACTUAL_APPROVAL_BLOCKED.** 바이트 보존 복사와 공식 진입점의 전달 검사를 구현했고 집중25검사를 통과했다. 실제 실행 도구 요청은 자동 승인 검토가 CreateProcess 전에 차단했다. 준비 시도0·재전달0, WSL/UAC/CARLA/SR/DDS/추론/차량명령 모두0, 정상0/3·초기2초NOT_RUN·AbortNOT_EXERCISED. 실행한 자원이 없어 정리·원복은 NOT_REQUIRED/NOT_RUN이다. 현재 WSL 상태는 조회하지 않았으며 과거 Stopped를 현재값으로 재사용하지 않는다.

사용자는 이번 화면 관찰 준비를 확인했다. 하지만 자동 검토가 **재개66의 구체적인 관리자 변경 및 실행 범위에 대한 직접 대화 승인**을 별도로 요구하여 해당 질문을 전달했다. 관찰 준비 확인을 관리자 실행 승인 답변으로 대체하지 않았다. 차단 후 우회 실행/자원 생성 없음. 현재 새 Run은 실행 미사용이며 예산·holder 수명은 아직 시작되지 않았다. 직접 승인 후에는 먼저 현재 소스·helper 해시가 이 고정값과 동일한지 확인한다.

## 완료한 변경

- `scripts/m4_live3_delivery.py`: 실제 `deliver_helpers` writer/copy, `validate_bash`, `verify_delivery`, `claim_preparation`. 단순 바이트복사와 의도한 동적3파일 UTF8/noBOM/LF를 구분하고 최종6helper의 원시 해시를 승인에 고정한다.
- `scripts/invoke_m4_live3_preparation.ps1`: 기존 승인·source·profile·Launcher disk 검사 유지. `Assert-Live3Delivery`를 WSL 전, peer/core import 전, UAC 전 연결했다.
- per-run `import-only.py`: 기존 import 전 동일 `/mnt/c` 파일 해시를 확인한다. 기존 Bash 3개 인자·지정 Python·setup 경로를 유지한다.
- 새로운 검사 `tests/test_m4_live3_delivery.py`, `tests/check_m4_live3_delivery.ps1`. 기존 entry PowerShell9검사 재사용.

상세 원인·정책 변경 전후·복구 예산은 `DELIVERY_REPAIR.md`. R65의 일회성 텍스트 복사였던 writer를 영속 함수로 바꿨으며 과거 실패 helper를 고친 것이 아니다. 최초 원문3행은 set -eo pipefail이고 과거 -euo 요약 차이는 원문을 기준으로 정정 설명만 남겼다.

## 검사 및 보존

Python12 PASS, 공식 준비함수 PowerShell4 PASS, 기존 승인/인자 PowerShell9 PASS. 최초12 setUp 오류는 기본 Windows 임시폴더 권한 문제였으며 원본로그를 보존했다. 테스트 전용 임시 경로만 프로젝트 내부로 고쳐 검사했다. 표준 WindowsApps bash alias는 WSL을 기동할 수 있어 실행하지 않았고 로컬 Git Bash는 확인한 경로에 없었다. 대상 Bash 실제 실행은 승인된 환경 준비 단계에서 확인해야 한다.

새 운영 manifest284파일: 이전283 중 preparation 스크립트1개 변경·전달 모듈1개 추가. R65의 제동/기능 profile·Controller·센서/인지·시간계약 소스 불변이므로52 PASS/중첩18을 다시 돌리지 않았다. 전체289/threaded163/C7 actual 반복0. Git commit/push·Notion·설치·시스템 변경0.

`assessment-before-direct-approval.json`은 이 시점의 판정이며 이후 실제 응답·진입이 있다면 별도 원본으로 누적한다. `prepare-attempt-01/automatic-review-rejection.json`은 실제 준비 실패가 아닌 사전 승인 차단이다. 새 단일 runtime claim/승인 소진 영수증은 만들지 않았다. 재개65·62 및 과거 성공/실패는 그대로이며 M4 INCOMPLETE.
