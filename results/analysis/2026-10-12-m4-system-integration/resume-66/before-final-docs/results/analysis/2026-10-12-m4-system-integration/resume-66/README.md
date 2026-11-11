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
