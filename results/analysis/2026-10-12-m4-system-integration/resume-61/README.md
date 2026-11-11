# M4 재개61 — Launcher 사전검사 순서 보완

2026-10-29 KST. **LIVE3_PREFLIGHT_ORDER_FIXED** (운영 연결 구현 및 집중 오프라인 검증). CARLA–ROS2 actual **NOT_RUN**, M4 **INCOMPLETE**.

- 수정: `scripts/invoke_m4_scenario_session.ps1`의 Read-Approval 준비 경계, Get-M4LauncherPreflight, Invoke-Live3LauncherPreflight, supervisor 오류/영수증 대기 구분.
- 추가: `scripts/invoke_m4_live3_preparation.ps1`의 상위 준비 gate. 기존 재개59 holder/UAC의 상대 순서를 보존하면서 그보다 앞에 승인/manifest/PlanOnly 검사 배치.
- 원본 `scripts/start_m1_town02.ps1` SHA256 동일. PlanOnly와 최종 Start reserve 재검사를 그대로 사용; C22GiB/D25GiB·비교 연산 불변.
- 검사: 신규 `tests/check_m4_launcher_preflight.ps1`, 첫 실행 고유23 PASS/0 FAIL, exit0. 추가 기본 비활성 CLI2건 PASS/exit0. 재시도/전체 회귀 없음.
- 운영 manifest282→283: 기존281 동일, 기존session1 변경, 새상위준비1 추가. tests는 운영manifest집합 밖이므로 diff/별도해시로 보존.
- 실제 WSL·CARLA·DDS·UAC·추론·차량 명령·설치·시스템 변경·Git commit/push·Notion 모두0. 새 actual 승인/Run 영수증0.

최초 재개59 `LIVE3_PREFLIGHT_BLOCKED` 및 disk오류/timeout 원문은 그대로 보존한다. 재개56 `C7_ACTUAL_7_OF_7_PASS`, 재개58 `LIVE3_OFFLINE_EXECUTION_READY`는 각 당시 범위의 이력이며 이번 실제 통합 성공을 뜻하지 않는다. C:공간129.471GiB는 재개60 관측값이며 이번 테스트의 실측 값이 아니다.

호출순서·검사한계: PREFLIGHT_ORDER_VERIFICATION.md. 다음 별도 승인 범위: NEXT_ACTUAL_PROPOSAL.md. 운영변경 diff: implementation.diff. 무결성/기존 원문 보존: preservation.json. 원본검사: test-run-01/summary.json 및 test-run-01.log.
