# M4 재개56 — 최소 환경검사 수정 및 오프라인 결과

OFFLINE_ENV_ENTRY_FIXED / 관련10 PASS / actual NOT_RUN.
사용자 지시문이 4절 "PASS가 나올"에서 끊겨 후속 조건을 요청했다.
현재 명시된 수정·오프라인 검증을 완료했으며, 지시문 나머지를 확인하기 전 실제 실행은 하지 않는다.
조건부 실제 승인 의사를 부인하는 것이 아니라 누락된 조건을 임의 추정하지 않는 경계다.

## 변경
`scripts/run_m4_scenario_dds_environment.py:main`에 Clock import-only와 오류 기록/차단을 추가했다.
기존 Humble setup 이후의 /usr/bin/python3 프로세스에서 직접 import한다.
`environment-actual.json.clock_import`에 interpreter/status/module/symbol 또는 error를 기록한다.
실패하면 CLOCK_IMPORT_NOT_VERIFIED_NO_RETRY로 기존 supervisor 호출 전에 중단한다.
Context/Node/DDS participant·새 shell·새 Python 프로세스·새 WSL 진입을 추가하지 않았다.

Windows 공식 진입점과 bootstrap은 바이트 동일. 이 경로에는 BASH_ENV/WSLENV 주입이 없다.
재개55 invoke_once/import_gate/clock_probe는 실패 원본으로 보존하며 새 실행에서 사용하지 않는다.
차후 실행은 기존 invoke_m4_scenario_dds.ps1을 직접 사용한다. 외부 BASH_ENV가 발견되면
무단 삭제/변경하지 말고 실행 영향을 확인하기 전 차단한다. 과거 소진승인 재사용 금지.

## 검사
실제 main AST를 외부 OS/ROS API 대역과 실행한 Python6 PASS: 성공, Clock누락,
잘못된 인터프리터, 기존system probe실패, package실패, 공식 실행경로 hook 미포함.
성공 대역 supervisor 호출1, 실패 대역 호출0, 오류원인 저장 확인.
PowerShell4 PASS: 정확한 C7 plan/고정23argv, used승인 거부, source mismatch거부, 미승인 거부.
PowerShell 검사는 New-DdsEntryPlan/Assert 함수만 호출했다. Process.Start/WSL/DDS0.
검사 총10/고유10/재실행0/실패0. 289/threaded163/saved163/C7전체 회귀0.
오프라인 대역 PASS를 실제 Clock import·DDS 성공으로 확대하지 않는다.

## 보존
기존 resume55 pre-transition/phase1/phase2 전체100파일 해시 동일.
55 exit64·C7 0/7·정확한 hook $0/# UNKNOWN·holderexit0/최종WSLStopped 유지.
기존 복원기준점을 재사용하고 이번 변경파일과 문서의 이전바이트만 before/에 보존.
운영 source manifest153개 중 환경검사1개만 변경; Controller/인지/phase/안전/판정 불변.
V1·과거V2·이전raw·미커밋 보존. actual 승인/Run/소진영수증 생성0.
