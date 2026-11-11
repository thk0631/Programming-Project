# 재개56 실제 C7 결과 — 2026-10-29

재개55 환경 진입 차단에 대한 최소 수정 결과는 실제 진입·환경검사 PASS이며, 신규 C7 실제 DDS 시험은 C7_ACTUAL_7_OF_7_PASS, 수행 7/7·미수행 0/7입니다.

## 환경과 실행
기존10 PASS는 재실행하지 않았다. 운영153 manifest 중 승인된 환경검사1파일의 해시만 변경되고,
그 이후 추가 운영 변경은 없다. 현재 /usr/bin/python3 3.10.12·Ubuntu22.04.5·Humble rclpy·FastDDS·Clock import PASS.
기존 공식 Windows→WSL --exec→Bash→Python 경로로 실행, 실제 cwd 일치. BASH_ENV/WSLENV 추가 주입0.
SR venv의 import-only 검사도 PASS이나 CARLA 통합환경 전체 호환성 PASS는 아니다.
새 approval/entry 및 공식 batch가 생성한7개 독립 Run/Session 사용; 이전 소진승인 재사용0.

## 7사례 실제 결과
| 사례 | step/consume/END/ACK | 최초 차단 이유 | core/peer exit | 제동 대역 확인(ms) | 결과 |
|---|---|---|---|---:|---|
| C01 | 3/2/2/8 | CYCLE_DEADLINE | 0/0 | 3.980 | PASS |
| C05 | 3/2/2/8 | CYCLE_DEADLINE | 0/0 | 3.953 | PASS |
| C09-PREPARE | 2/2/2/6 | IO:DDS_PEER_GRAPH_CHANGED | 7/0 | 4.196 | PASS |
| C09-REQUEST | 2/2/2/8 | IO:DDS_PEER_GRAPH_CHANGED | 7/0 | 3.902 | PASS |
| C10 | 3/2/2/8 | CYCLE_DEADLINE | 0/0 | 3.613 | PASS |
| C11 | 3/2/2/8 | CYCLE_DEADLINE | 0/0 | 3.649 | PASS |
| C12 | 2/2/2/8 | CYCLE_DEADLINE | 0/0 | 3.147 | PASS |


각 사례 HELLO_READY/정상prefix2·정확한 주입·기한 후 정상소비 차단·원본 command/target/direct state·
TestWorld throttle0/full brake/readback·소유 정리가 기존 판정 기준을 통과했다.
C09는 IO:DDS_PEER_GRAPH_CHANGED를 먼저 관측했으며, 정확한 의도주입과 소유 core exit7을 독립 확인했다.
worker EXIT_FAILED/exit7 및 DDS_CLEANUP_NOT_CONFIRMED 원문을 지우지 않았다. 사례 분류상 기대된 종료이며
실제 IO·guard·core 정리 성공/강제종료0/잔존0을 별도로 확인했다.

정상prefix14주기의 BEGIN→END ACK 소비 최대 80.785ms.
최초localAbort→TestWorld API 제동확인 3.147~4.196ms, 모두 고정200ms 이내.
의도된 CYCLE_DEADLINE5개의 감지 지연 0.054~4.486ms는 deadline 초과 이후 감지 지연이며,
예산 연장 또는 실제 차량 물리 정지시간으로 해석하지 않는다. 모든 계산은 동일 peer의 monotonic 값만 사용했다.
step총18/consume14/END14/ACK54. 오류 사례에서3번째 정상소비0, 양의 적용0, 자동재개·fallback0.

## 종료 및 보존
ROS자식14개: peer7개 exit0/core5개 exit0+의도exit7 두개. 환경·Windows감독기·holder exit0.
STOP LF/OWNER_STOP, 강제종료0, Linux/Windows 소유잔존0·관련Linux잔존0.
초기UbuntuStopped, holder종료 전Running, 종료후 별도 Windows 조회Stopped. 종료 직후 상태는 별도 미관측이며
이전 재개55의 즉시Running 관측을 이번 결과로 재사용하지 않는다. 신규기동1/순차7/재시도0.
CARLA/RPC/실제센서·차량/추론/UAC/설치/시스템변경/Git/Notion0.
55 원본100파일·기존56 산출물·V1·과거V2·미커밋·과거실패 보존. 새 결과는 actual-01에만 누적했다.
재개54 원본간격NOT_PASSED는 그대로이며 최신 CARLA–ROS2/물리제동 NOT_RUN, M4 INCOMPLETE.

## 다음 하나
새 센서3주기·가속0 CARLA–ROS2 최소 통합을 위한 실제 runtime/child/수명 연결 차이만 확인한다.
현재 차단과 정확한 코드 경계는 CONNECTION_DELTA.md에 기록했다. 이번에 이를 수정하거나 CARLA를 실행하지 않았다.
