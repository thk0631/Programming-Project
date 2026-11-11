# 전체 M4 실행·준비·평가 근거 인덱스

이 표는 실제 주행 횟수나 성공률 표가 아니다. 같은 Run에 실제 원본·준비 결과·후속 평가가 여러 행으로 남는다. 원본 상태를 성공으로 재분류하지 않았다. `UNKNOWN`은 실행 여부나 범위를 해당 작은 결과파일만으로 확정할 수 없다는 뜻이다.

- 현재 원격 조회: Git DNS 실패 / 연결된 GitHub 저장소404. 신규 게시0.
- 과거 게시 영수증: e905c75dc44f44325c549273e84308286c946217의 당시 원격 일치 확인. 현재 최신 원격 여부는 미확정.
- cached R80 이전 Run도 비교 맥락 및 누락 방지를 위해 포함했으며 신규 실제시험 수로 합산하지 않는다.
- 근거 행 350개, 고유 Run ID 71개, Run 미지정 준비/평가 경로 150개.
- 3MiB 초과 JSON 19개는 새로 해석하지 않고 원본 경로 목록으로 보존했다. 큰 센서 데이터·실험을 재실행하지 않았다.
- CSV의 status/time/frame 필드는 원본 JSON 키 경로와 값을 함께 기록한다. simulation timestamp와 UTC를 합치지 않았다.
- 문서의 모든 evidence_path는 저장소 루트 기준이다. 게시 보류 원본은 전체 evidence inventory의 NOT_UPLOADED 행을 확인한다.

## Run별 원본 판정 위치

|Run 또는 준비 식별자|근거 범위|대표 결과 경로|
|---|---|---|
|UNASSIGNED:2026-11-11-integrated-system|SYNTHETIC_E2E_ACTUAL_NOT_RUN|`results/analysis/2026-11-11-integrated-system/result.json`|
|UNASSIGNED:attempt-20261111T0355150288163Z|DEPENDENCY_PREFLIGHT_ACTUAL_NOT_RUN|`results/analysis/2026-11-11-integrated-entry-preflight/attempt-20261111T0355150288163Z/result.json`|
|UNASSIGNED:f01-debug-live-01/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-debug-live-01/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-debug-live-02/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-debug-live-02/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-live-02/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-live-02/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-live-03/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-live-03/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-resume20-live-02/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-02/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-resume20-live-03/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-03/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-resume20-live-04/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-04/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-resume20-live-05/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-05/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-resume20-live-06/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-06/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-road19-live-02/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-road19-live-02/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-road19-live-03/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-road19-live-03/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-road19-live-05/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-road19-live-05/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-road19-live-06/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-road19-live-06/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-road19-live-07/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-road19-live-07/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-road19-live-08/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-road19-live-08/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-road19-live-09/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-road19-live-09/prepare-attempt-01/network-result.json`|
|UNASSIGNED:f01-road19-live-10/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-road19-live-10/prepare-attempt-01/network-result.json`|
|UNASSIGNED:p1a-20kmh-01/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1a-20kmh-01/prepare-attempt-01/network-result.json`|
|UNASSIGNED:p1a-low-speed-02/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1a-low-speed-02/prepare-attempt-01/network-result.json`|
|UNASSIGNED:p1c-live-01/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1c-live-01/prepare-attempt-01/network-result.json`|
|UNASSIGNED:p1c-natural-live-02/final/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-02/final/prepare-attempt-01/network-result.json`|
|UNASSIGNED:p1c-natural-live-03/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-03/prepare-attempt-01/network-result.json`|
|UNASSIGNED:p1e-live-01/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1e-live-01/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-18|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-18/result.json`|
|UNASSIGNED:resume-18/official-manager-02|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-18/official-manager-02/result.json`|
|UNASSIGNED:resume-18/official-manager-03|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-18/official-manager-03/result.json`|
|UNASSIGNED:resume-18/official-parser-01|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-18/official-parser-01/result.json`|
|UNASSIGNED:resume-18/official-parser-02|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-18/official-parser-02/result.json`|
|UNASSIGNED:resume-19/official-parser|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-19/official-parser/result.json`|
|UNASSIGNED:resume-22/official-completion|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-22/official-completion/result.json`|
|UNASSIGNED:resume-22/official-final|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-22/official-final/result.json`|
|UNASSIGNED:resume-22/official-first|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-22/official-first/result.json`|
|UNASSIGNED:resume-24|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-24/execution-closed.json`|
|UNASSIGNED:resume-25|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-25/network-result.json`|
|UNASSIGNED:resume-26|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-26/network-result.json`|
|UNASSIGNED:resume-27|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-27/assessment.json`|
|UNASSIGNED:resume-28|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-28/network-result.json`|
|UNASSIGNED:resume-29|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-29/assessment.json`|
|UNASSIGNED:resume-29/review-2026-10-26|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-29/review-2026-10-26/assessment.json`|
|UNASSIGNED:resume-30|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-30/assessment.json`|
|UNASSIGNED:resume-31|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-31/assessment.json`|
|UNASSIGNED:resume-32|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-32/assessment.json`|
|UNASSIGNED:resume-34|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-34/assessment.json`|
|UNASSIGNED:resume-35|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-35/assessment.json`|
|UNASSIGNED:resume-35/actual-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-35/actual-01/assessment.json`|
|UNASSIGNED:resume-36/phase2|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-36/phase2/assessment.json`|
|UNASSIGNED:resume-36/phase2/actual-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-36/phase2/actual-01/assessment.json`|
|UNASSIGNED:resume-37|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-37/assessment.json`|
|UNASSIGNED:resume-37/ps-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-37/ps-01/result.json`|
|UNASSIGNED:resume-38|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-38/assessment.json`|
|UNASSIGNED:resume-39|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-39/assessment.json`|
|UNASSIGNED:resume-39/phase2|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-39/phase2/assessment.json`|
|UNASSIGNED:resume-39/phase2/actual-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-39/phase2/actual-01/assessment.json`|
|UNASSIGNED:resume-39/ps-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-39/ps-01/result.json`|
|UNASSIGNED:resume-40|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-40/assessment.json`|
|UNASSIGNED:resume-40/ps-b-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-40/ps-b-01/result.json`|
|UNASSIGNED:resume-41|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-41/assessment.json`|
|UNASSIGNED:resume-42|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-42/assessment.json`|
|UNASSIGNED:resume-42/phase2/actual-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-42/phase2/actual-01/assessment.json`|
|UNASSIGNED:resume-42/ps-b-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-42/ps-b-01/result.json`|
|UNASSIGNED:resume-43|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-43/assessment.json`|
|UNASSIGNED:resume-43/ps-b|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-43/ps-b/result.json`|
|UNASSIGNED:resume-43/ps-batch|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-43/ps-batch/result.json`|
|UNASSIGNED:resume-44|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-44/assessment.json`|
|UNASSIGNED:resume-44/ps-b|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-44/ps-b/result.json`|
|UNASSIGNED:resume-44/ps-batch|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-44/ps-batch/result.json`|
|UNASSIGNED:resume-44/ps-remaining|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-44/ps-remaining/result.json`|
|UNASSIGNED:resume-45|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-45/assessment.json`|
|UNASSIGNED:resume-46|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-46/assessment.json`|
|UNASSIGNED:resume-47|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-47/assessment.json`|
|UNASSIGNED:resume-48|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-48/assessment.json`|
|UNASSIGNED:resume-49|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-49/assessment.json`|
|UNASSIGNED:resume-50|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-50/assessment.json`|
|UNASSIGNED:resume-51|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-51/assessment.json`|
|UNASSIGNED:resume-52|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-52/assessment.json`|
|UNASSIGNED:resume-53|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-53/assessment.json`|
|UNASSIGNED:resume-54|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-54/assessment.json`|
|UNASSIGNED:resume-55/phase1|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-55/phase1/assessment.json`|
|UNASSIGNED:resume-55/phase2|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-55/phase2/assessment.json`|
|UNASSIGNED:resume-56|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-56/assessment.json`|
|UNASSIGNED:resume-56/actual-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-56/actual-01/assessment.json`|
|UNASSIGNED:resume-57|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-57/assessment.json`|
|UNASSIGNED:resume-59|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-59/network-result.json`|
|UNASSIGNED:resume-61/test-run-01|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-61/test-run-01/summary.json`|
|UNASSIGNED:resume-62|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-62/network-result.json`|
|UNASSIGNED:resume-65/actual|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-65/actual/network-result.json`|
|UNASSIGNED:resume-66/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-66/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-67/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-67/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-68/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-68/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-69/focused-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-69/focused-01/summary.json`|
|UNASSIGNED:resume-69/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-69/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-69/regression-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-69/regression-01/result.json`|
|UNASSIGNED:resume-70/m5-derived|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-70/m5-derived/summary.json`|
|UNASSIGNED:resume-70/passive-regression-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-70/passive-regression-01/result.json`|
|UNASSIGNED:resume-70/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-70/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-70/rpc-tests-02|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-70/rpc-tests-02/summary.json`|
|UNASSIGNED:resume-70/rpc-tests-03|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-70/rpc-tests-03/summary.json`|
|UNASSIGNED:resume-71/m5-derived|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-71/m5-derived/summary.json`|
|UNASSIGNED:resume-71/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-71/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-71/window-offline-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-71/window-offline-01/summary.json`|
|UNASSIGNED:resume-72/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-72/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-72/window-final|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-72/window-final/summary.json`|
|UNASSIGNED:resume-73/execution/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-73/execution/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-73/final-consumer-tests|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-73/final-consumer-tests/summary.json`|
|UNASSIGNED:resume-73/final-consumer-tests-02|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-73/final-consumer-tests-02/summary.json`|
|UNASSIGNED:resume-73/post-execution-rpc-regression|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-73/post-execution-rpc-regression/summary.json`|
|UNASSIGNED:resume-73/post-execution-window-regression|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-73/post-execution-window-regression/summary.json`|
|UNASSIGNED:resume-73/post-execution-world-id-tests|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-73/post-execution-world-id-tests/summary.json`|
|UNASSIGNED:resume-73/restore-only-02|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-73/restore-only-02/result.json`|
|UNASSIGNED:resume-73/rpc-window-final|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-73/rpc-window-final/summary.json`|
|UNASSIGNED:resume-74|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/assessment.json`|
|UNASSIGNED:resume-74/continuation-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-01/assessment.json`|
|UNASSIGNED:resume-74/continuation-01/context-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-01/context-01/summary.json`|
|UNASSIGNED:resume-74/continuation-01/rehearsal-07|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-01/rehearsal-07/summary.json`|
|UNASSIGNED:resume-74/continuation-01/rehearsal-08-waiver|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-01/rehearsal-08-waiver/summary.json`|
|UNASSIGNED:resume-74/continuation-02|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-02/assessment.json`|
|UNASSIGNED:resume-74/rehearsal-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/rehearsal-01/summary.json`|
|UNASSIGNED:resume-74/rehearsal-02|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/rehearsal-02/summary.json`|
|UNASSIGNED:resume-74/rehearsal-03|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/rehearsal-03/summary.json`|
|UNASSIGNED:resume-74/rehearsal-04|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/rehearsal-04/summary.json`|
|UNASSIGNED:resume-74/rehearsal-05|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/rehearsal-05/summary.json`|
|UNASSIGNED:resume-74/rehearsal-06|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/rehearsal-06/summary.json`|
|UNASSIGNED:resume-75|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-75/preparation-exit.json`|
|UNASSIGNED:resume-75/execution/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-75/execution/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-76|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-76/preparation-exit.json`|
|UNASSIGNED:resume-76/execution-final/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-76/execution-final/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-77|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-77/FIRST_ERROR.json`|
|UNASSIGNED:resume-77/execution-final/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-77/execution-final/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-78|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-78/FIRST_ERROR.json`|
|UNASSIGNED:resume-78/execution-final/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-78/execution-final/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-79|ACTUAL_EXPLICIT, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-79/FIRST_ERROR.json`|
|UNASSIGNED:resume-79/execution-final/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-79/execution-final/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-80|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-80/FIRST_ERROR.json`|
|UNASSIGNED:resume-80/execution-final/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-80/execution-final/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-81|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-81/preparation-exit.json`|
|UNASSIGNED:resume-81/execution-final/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-81/execution-final/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-82|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-82/FIRST_ERROR.json`|
|UNASSIGNED:resume-82/continuation-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-82/continuation-01/FIRST_ERROR.json`|
|UNASSIGNED:resume-82/execution-final/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-82/execution-final/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-83|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-83/FIRST_ERROR.json`|
|UNASSIGNED:resume-83/continuation-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-83/continuation-01/FIRST_ERROR.json`|
|UNASSIGNED:resume-83/execution/prepare-attempt-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-83/execution/prepare-attempt-01/network-result.json`|
|UNASSIGNED:resume-84|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-84/assessment.json`|
|UNASSIGNED:resume-84/continuation-01|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/assessment.json`|
|UNASSIGNED:resume-85|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-85/assessment.json`|
|UNASSIGNED:resume-85/continuation-04|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-04/assessment.json`|
|UNASSIGNED:resume-85/continuation-05|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-05/assessment.json`|
|UNASSIGNED:resume-85/continuation-06|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-06/assessment.json`|
|m4sr-20261012-session-diagnostic-05|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-05/execution-closed.json`|
|m4sr-20261012-stopped-lead-02|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-02/execution-closed.json`|
|m4sr-20261012-stopped-lead-03|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY|`results/analysis/2026-10-12-m4-system-integration/resume-03/execution-closed.json`|
|m4sr-20261012-stopped-lead-04|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-20261012-stopped-lead-04/final-result.json`|
|m4sr-20261012-stopped-lead-06|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-06/execution-closed.json`|
|m4sr-20261013-brake-only-08|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-08/execution-closed.json`|
|m4sr-20261013-town02-brake-only-10|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-10/execution-closed.json`|
|m4sr-20261013-town02-brake-only-11|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-11/execution-closed.json`|
|m4sr-20261013-town02-brake-only-12|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-12/execution-closed.json`|
|m4sr-20261013-town02-brake-only-14|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-14/execution-closed.json`|
|m4sr-20261013-town02-brake-only-16|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-16/execution-closed.json`|
|m4sr-20261013-town02-follow-19|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-20261013-town02-follow-19/final-result.json`|
|m4sr-20261014-town02-clearnoon-brake-only-23|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-23/execution-closed.json`|
|m4sr-20261014-town02-clearnoon-brake-only-26|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-26/execution-closed.json`|
|m4sr-20261014-town02-clearnoon-follow-28|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-20261014-town02-clearnoon-follow-28/final-result.json`|
|m4sr-live3-0b317a7bb45648abace761132d928625|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-80/FINAL_ASSESSMENT.json`|
|m4sr-live3-0c842c46f8b143a084f90d36ba054801|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-82/continuation-01/FINAL_ASSESSMENT.json`|
|m4sr-live3-0cf2c84881aa4f2b8dd9595c5392970a|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-02/final/assessment.json`|
|m4sr-live3-0eab3edcdebf4de3bf3b878c7d86db74|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-67/assessment.json`|
|m4sr-live3-12455ac5c84b4f479c706096dad93bb5|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-71/assessment.json`|
|m4sr-live3-12dcf6ae6f864246b0584a21c967a485|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-road19-live-02/prepare-attempt-01/execution-closed.json`|
|m4sr-live3-168e5806ed0641079afca30ee6a69456|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-83/continuation-01/FINAL_ASSESSMENT.json`|
|m4sr-live3-17ddf64de48e418da429303a1242a7aa|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/assessment.json`|
|m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e/final-result.json`|
|m4sr-live3-20637a813efa4889b254b36de4bdf238|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-83/FINAL_ASSESSMENT.json`|
|m4sr-live3-28e911310ecc43df8e6ed46887614f33|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1e-live-01/assessment.json`|
|m4sr-live3-29c992c79f63409db8841aee9bcfebfa|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-29c992c79f63409db8841aee9bcfebfa/final-result.json`|
|m4sr-live3-2a35ad833bd14f33a572e0c957cc4379|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-77/FINAL_ASSESSMENT.json`|
|m4sr-live3-2d90fa5cc7434a65a74010e9ff8a3ef5|ACTUAL_EXPLICIT, NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-79/FINAL_ASSESSMENT.json`|
|m4sr-live3-2fed114eee4741c3ac2338e038b15b4d|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-69/assessment.json`|
|m4sr-live3-3872de9e2f694931a9c1821e842e9f4a|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1a-low-speed-02/assessment.json`|
|m4sr-live3-3db62883c45648fe85a06abddd62f009|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-02/prepare-attempt-01/execution-closed.json`|
|m4sr-live3-443628aa4f2447a58379adb4bb37b665|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-70/assessment.json`|
|m4sr-live3-459060134e8440b1b9df1ec3a20f19f8|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-73/assessment.json`|
|m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e/final-result.json`|
|m4sr-live3-4b7565b050c047f6834d46e8a993668a|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-66/assessment.json`|
|m4sr-live3-4c3651fb6ba34cacb6bec31eaf2da21e|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/assessment.json`|
|m4sr-live3-4df0c5bf05ef436787611c32f3439570|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-4df0c5bf05ef436787611c32f3439570/final-result.json`|
|m4sr-live3-4e95b6f8bbf14540a2753572652e1789|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-4e95b6f8bbf14540a2753572652e1789/final-result.json`|
|m4sr-live3-4ed30fa37b8645f4a4ffda05ecc0c9a7|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-03/assessment.json`|
|m4sr-live3-5745cedcc4544274bd533f31939cbb78|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-81/FINAL_ASSESSMENT.json`|
|m4sr-live3-580f949a847c44f5aa3d63d29b79a4e2|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-62/assessment.json`|
|m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa/final-result.json`|
|m4sr-live3-5cf38f461dac4398b312085fe799a319|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-5cf38f461dac4398b312085fe799a319/final-result.json`|
|m4sr-live3-5e473b51dedf4c3d8830c7b4f473a6d5|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-75/assessment.json`|
|m4sr-live3-6075b106a94e44338b65035ed2f03dae|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-6075b106a94e44338b65035ed2f03dae/final-result.json`|
|m4sr-live3-69555df531f64ad49b4ed20abd43bf57|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1a-20kmh-01/assessment.json`|
|m4sr-live3-69adc78ee1a344d9901827464ec681fa|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-69adc78ee1a344d9901827464ec681fa/final-result.json`|
|m4sr-live3-78e4a307865b44cfbc5818e6fb0583bb|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-78/FINAL_ASSESSMENT.json`|
|m4sr-live3-818f0a8904964965a2dee17af95b6c7a|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-03/assessment.json`|
|m4sr-live3-8229d92fe8b64a79acbc2538b41bf023|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-8229d92fe8b64a79acbc2538b41bf023/final-result.json`|
|m4sr-live3-83261e2b1c4049008a8518c152c37362|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-68/assessment.json`|
|m4sr-live3-854a05b0ef924b2b8a15ecf8d426c21c|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02/assessment.json`|
|m4sr-live3-8a0f8d70a13346f18a7b1d1b4248247b|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/execution-binding.json`|
|m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361/final-result.json`|
|m4sr-live3-914627acdbaf4fa69bcbd0190ef37497|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-82/FINAL_ASSESSMENT.json`|
|m4sr-live3-97d74f453bc44d30b6d0b000b1060309|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-03/prepare-attempt-01/execution-closed.json`|
|m4sr-live3-98206cb35afb4accaa260a10ca17fd71|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/assessment.json`|
|m4sr-live3-a4c85851ea22483697cb1671f979b000|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-59/assessment.json`|
|m4sr-live3-aea13825ee9e4349b848e83e114eb813|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-76/assessment.json`|
|m4sr-live3-b350938b39074e1b9993b04701de7d69|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/assessment.json`|
|m4sr-live3-b72c88deedc7499380155eba410cb7c2|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-b72c88deedc7499380155eba410cb7c2/final-result.json`|
|m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809/final-result.json`|
|m4sr-live3-c706cc96f62e4a0484037a6d3c24cb49|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-05/trial-01/assessment.json`|
|m4sr-live3-d4b09cb142814f8ba64c31f0ba64af2a|ACTUAL_RUNTIME_RECORD_EXECUTION_EXTENT_UNKNOWN, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/trial-01/execution-binding.json`|
|m4sr-live3-d8166738b3094779908ad7b9252b8999|NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/p1c-live-01/assessment.json`|
|m4sr-live3-dd03a5daaec64769be063d3f3065bc54|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-72/assessment.json`|
|m4sr-live3-df2e388dc09e429a937ce0e2b0fa3a40|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-05/assessment.json`|
|m4sr-live3-e1b742dbb257432698dc14631d196b8f|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-65/actual/execution-closed.json`|
|m4sr-live3-fcaec198ed694bc5b524e1975aacc2d6|ACTUAL_CONTROL_RECORDED, UNKNOWN_ENTRY_OR_ASSESSMENT|`results/m4/m4sr-live3-fcaec198ed694bc5b524e1975aacc2d6/final-result.json`|
|m4sr-live3-fe396f8c7cda4f519443539eb520e0e7|UNKNOWN_ENTRY_OR_ASSESSMENT|`results/analysis/2026-10-12-m4-system-integration/resume-76/execution-binding.json`|

## 판정 제한

- F01 live10 `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`는 주행 기능 성공이나 공식 원본 `DEBUG_INCOMPLETE / formal_pass=false`를 유지한다.
- one-shot은 첫 안전 재출발 완료 뒤 새 사람/재진입에 대한 보행자 전용 정지를 비활성화한다. 일반 보행자 안전성 PASS가 아니다.
- full-07은 236.888461m 계획 경로,1651제어/readback,4953ACK,236.67368891144528m 합성 진행이며 실제 통합 NOT_RUN이다.
- 준비 Run·승인·소진·manifest 존재만으로 실제 차량 제어가 있었다고 추정하지 않는다.
- 오프라인 검사 숫자는 테스트 수이고, cycle/ACK는 계약 메시지 수다. 실제 시험 횟수가 아니다.

## 크기 때문에 원본 경로만 유지한 결과 JSON

- `results/m4/m4sr-live3-0c842c46f8b143a084f90d36ba054801/result.json`
- `results/m4/m4sr-live3-168e5806ed0641079afca30ee6a69456/result.json`
- `results/m4/m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e/result.json`
- `results/m4/m4sr-live3-3872de9e2f694931a9c1821e842e9f4a/result.json`
- `results/m4/m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e/result.json`
- `results/m4/m4sr-live3-4c3651fb6ba34cacb6bec31eaf2da21e/result.json`
- `results/m4/m4sr-live3-4df0c5bf05ef436787611c32f3439570/result.json`
- `results/m4/m4sr-live3-4e95b6f8bbf14540a2753572652e1789/result.json`
- `results/m4/m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa/result.json`
- `results/m4/m4sr-live3-6075b106a94e44338b65035ed2f03dae/result.json`
- `results/m4/m4sr-live3-69555df531f64ad49b4ed20abd43bf57/result.json`
- `results/m4/m4sr-live3-69adc78ee1a344d9901827464ec681fa/result.json`
- `results/m4/m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361/result.json`
- `results/m4/m4sr-live3-b350938b39074e1b9993b04701de7d69/result.json`
- `results/m4/m4sr-live3-b72c88deedc7499380155eba410cb7c2/result.json`
- `results/m4/m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809/result.json`
- `results/m4/m4sr-live3-c706cc96f62e4a0484037a6d3c24cb49/result.json`
- `results/m4/m4sr-live3-df2e388dc09e429a937ce0e2b0fa3a40/result.json`
- `results/m4/m4sr-live3-fcaec198ed694bc5b524e1975aacc2d6/result.json`

`NOT_RUN_FIELD_RECORDED_SEE_STATUS_KEY`는 원본 actual 또는 actual_driving 등의 해당 필드가 NOT_RUN/false라는 뜻이다. 특히 actual_driving=false는 주행 미실행만 의미할 수 있으며 CARLA 서버나 준비 자원 시작까지 0이라고 단정하지 않는다.
