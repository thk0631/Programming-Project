# M4 재개60 — DISK_AUDIT_COMPLETE_PREFLIGHT_CHANGE_PROPOSED

**현재 확인한 C: 가용량은 139,019,038,720bytes (129.472GiB),22GiB까지부족분0이다.** 관측시각 `2026-10-29T21:30:36.7927581+09:00`. 조사초반20.559GiB에서132.089GiB로증가한후최신129.471GiB가됐으며, 이번정리작업0이므로변화원인UNKNOWN이다.59실패원인/당시사후20.551GiB는그대로보존한다.

1. **용량:** D 260,512,157,696bytes/242.621GiB,25GiB조건충족. raw숫자와볼륨ID·시간은 disk-space-evidence.json 및독립snapshot.
2. **공간후보:** NVIDIA DXCache 9.794GiB, 휴지통확인가능하한 23.054GiB, 사용자TEMP 0.523GiB. 사용종료·복원필요성미검증이므로 REVIEW_REQUIRED/UNKNOWN; 확정POTENTIAL_RECLAIMABLE0. 현재는삭제불필요.
3. **보호:** 프로젝트할당 10.616GiB; results/raw/실패근거/체크포인트/V1/V2/미커밋 및CARLA충돌원본은자동삭제금지. OneDrive온라인파일hydrate0,전역재귀검색0,대용량해시0. 접근거부영역은UNKNOWN으로남김.
4. **호출문제:** 관리자준비Plan은WSL네트워크와D덤프2GiB만확인한다. 실제서버Launcher의C22/D25검사는Apply뒤ServerWorker에서처음발생한다. 부모의공통SERVER_RECEIPT_TIMEOUT이정확한자식오류를가린다.
5. **수정대상:** 기존 start_m1_town02.ps1에PlanOnly재사용읽기함수 Get-M4LauncherPreflight 추가제안, 다음새상위wrapper의source/scope확인뒤holder이전에호출. invoke_m4_scenario_session.ps1의ServerWorker/receipt대기오류분리제안. 과거59wrapper는수정안함.
6. **계약:**22/25GiB비교는원래Get-M1LaunchPlan1곳에유지하고Start직전검사도그대로둔다. earlyFAIL은WSL/UAC/server/승인소진0,lateFAIL은기존원복/단일사용유지. direct/FOLLOW/Legacy/Live3/안전기준불변을추후8범주대역검사로확인하도록설계. 이번동작검사/actual은0.
7. **우선순위:** 공간정리승인보다 **최소코드수정·집중오프라인검사승인**이먼저다. 현재충분한공간을이유로59승인을재사용하거나actual을진행하지않는다. 다음actual은별도새승인필요.

운영282해시 재개58과동일, patch미적용. git apply --check만exit0(문맥검사,실행검증아님). 큰기존원본복사0. 상태문서5개상단누적. 초기CIM권한/정수overload자료와redirectedTEMP첫조사를보존했고,정확한Win32/실사용자경로로보완했다.

파일삭제/이동/압축/OneDrive변경/StorageSense/휴지통비우기/패키지cache삭제/WSLVHDX작업0; WSL기동/ROS/DDS/CARLA/RPC/추론/차량/UAC/설치/시스템변경/Gitcommit·push/Notion0. 재개59LIVE3_PREFLIGHT_BLOCKED, CARLA–ROS2 NOT_RUN, M4 INCOMPLETE 유지.

산출물: DISK_USAGE_READONLY.md / RECLAIM_CANDIDATES.md / LAUNCHER_PREFLIGHT_ORDER.md / PROPOSED_CHANGE.patch / disk-space-evidence.json / preservation.json. 메타데이터원본은 *-metadata.json 및real-user/; 기존실패출처는59README와checks/supervisor-exit.json(원본stderr0bytes).
