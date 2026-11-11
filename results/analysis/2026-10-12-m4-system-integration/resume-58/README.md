# M4 재개58 — LIVE3_OFFLINE_EXECUTION_READY

2026-10-29. 실제 상위 수명·sealed live 권한·core 자식/Context·공식 dispatch를 구현하고 집중 오프라인 검증을 완료했다. **실제 WSL/ROS2/DDS/CARLA/RPC/센서/추론/차량/UAC는 모두 NOT_RUN.** 새 actual 승인/완료영수증0. CARLA–ROS2 NOT_RUN / M4 INCOMPLETE 유지.

## 변경 파일·함수
| 파일(프로젝트 상대) | 실제 변경 |
|---|---|
| src/autonomy/adapters/scenario_live3_authority.py (신규) | validate/verify_sources/Lease/LiveAuthority/RuntimeOwner/claim_runtime/claim_core/finalize_live3 |
| src/autonomy/adapters/scenario_live3_process.py (신규) | ContextOwner/environment/assemble_live_child/CoreProcessFactory/run_core |
| scripts/run_m4_live3_core.py (신규) | 정확한 core CLI/cwd/script entry |
| scripts/invoke_m4_scenario_session.ps1 | Read-Approval/Assert-Live3Approval/Grant-Live3Lease 및 opt-in dispatch/single-use/timer |
| scripts/m4_scenario_dds_bootstrap.bash | approved-live3만 고정 경로·16인자검사; 기존smoke보존 |
| scripts/run_m4_scenario.py | live cwd/경로/PID 기록; 기존execute 호출 |
| src/autonomy/adapters/scenario_runtime.py | validate_approval/runner_type/execute/finalize_result 분기; 정상FOLLOW평가와분리 |
| src/autonomy/adapters/scenario_live3_runtime.py | ActualLive3Runtime 생성/bind/Context/core/session/close |
| src/autonomy/adapters/scenario_phase.py, scenario_ros2_node.py, scenario_dds.py, scenario_session.py, scenario_diagnostic.py | TestWorld와분리된live권한 검사·공통조립·실제World허용경계; 알고리즘/기한불변 |
| src/autonomy/adapters/scenario_termination.py | 실제선택의DIAGNOSTIC_COMPLETE와대역표현구분; FOLLOW성공아님 |
| tests/test_scenario_live3_execution.py, tests/check_m4_live3_entry.ps1 (신규) | 실제 생성자/factory/운영Parser·argv와 external API 대역 |

운영기존11+신규3, 신규테스트2. 기존Controller/Behavior/인지/센서임계값/phase전이/메시지/원본XOSC/공식SR 변경0. 같은파일의과거미커밋변경은before기준diff로구분한다.

## 수명·권한·프로세스
600초는기존SRruntime영역이며환경·server시작·WindowsRestore전체가아니다. 기존20초정리값을그안에예약하고정상최대580/cleanup600으로한번전파한다. 다른monotonic시계는요청전anchor+상위remaining으로연결; 자식새600초없음. 기존startup8/coreclose5의근거를명시적승인계약으로고정. 실제권한은새UUID/run-session/source282파일/World/Ego/config/단일사용결합. 원격core1+SRpeer1, Context각1·기존인지worker분리. C7authority/40초재사용없음.

## 집중 검사
- **고유 58 메서드 최종 PASS**, 총 101 실행/중복 43. PASS실행 89, assertionFAIL0, 오류event12(원본보존). 신규20/관련기존38. 전체289/threaded163/163재생/C7 actual 재실행0.
- 첫43PASS에는 import한 기존TestCase30개가 함께수집됨. 중복수집을피하도록module alias로수정; 실패제외아님.
- test-run-02의12ERROR: 신규atomic기록hardlink가Windows작업폴더에서WinError5. OS권한변경없이독점writer marker+완성파일rename으로수정. 후속영향검사18/13/2/1 PASS. partialfixture의ticks정리경고도원본에보존.
- 공식PowerShell AST/실제함수·dispatch 호출식9개내부검사PASS(메서드수에중복합산안함). 기본Windows/Python Plan2개 DISABLED/exit0. Python AST12파일PASS. 실제Bash/WSL해석NOT_RUN.
- 새syntheticframe201–203: step3/consume3/apply3/readback3/ACK9, 양의APIthrottle0, 정상terminal/단일child start·stop·Contextclose. 실제센서·차량증거아님. 핵심원본 `live3-three-cycle-evidence.json`, test-run-05 pipeline.
- expiry/reuse/source/profile/foreignbinding/duplicatereply/timeout/coreexit/unknownnative/cleanup실패차단. 실제runtime이없으면BaseClient생성전거부. 기존direct/FOLLOW기본 및C7sealed경계검사PASS.

## 보존 및 다음 조건
HEAD main `987261d0b15b31b66ab7511c5124231ab39844e8` 유지; Git/Notion0. before.json과before원문·implementation.diff·source-manifest·preservation을대조. V1 및55전환전/56/57보호404파일불변; 과거V2본문바이트보존. resume56 C7actual7/7,57PARTIAL,54원본간격NOT_PASSED,19FAIL/28directPASS를이번actual로소급하지않음.

다음은 `NEXT_ACTUAL_PROPOSAL.md`의 **새센서3주기·가속0 단일실행에대한새승인**이다. 실제SRvenvContext/WSL argv/IO/명령readback/World·Windows·WSL복원은그실행에서확인해야한다. 기존성공이그실행의통과를보장하지않는다. 이번추가실행없음.
