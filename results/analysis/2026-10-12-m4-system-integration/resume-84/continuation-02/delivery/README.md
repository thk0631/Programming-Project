# R84 continuation-02 — depth/v5 연결 구현, 실제시험 중단 및 사후 최소 수정

**자동 재출발 실제 성공 0회 / NOT_RUN. 전체 NOT_PASSED, M4 INCOMPLETE.**
새 Run `m4sr-live3-854a05b0ef924b2b8a15ecf8d426c21c` 1회, 재시도0. 최초 차단 `DEPTH_EXTRINSIC_READBACK` (frame115793, sim266.633282825s). 서버/RPC/SR/ROS2 HELLO→READY/인지 모델 로드는 실행됐으나, depth 생성 직후의 장착 위치 검사에서 중단됐다. 정상 Controller.step/consume/apply/readback/ACK 모두0. result.normal_frames=27은 준비·Abort 틱을 포함하므로 정상 제어27회로 해석하지 않는다. 실제 양의 최종 throttle0, 접근·재출발 거리 측정 NOT_RUN.

## 실제 구현
- R84 한정 depth640×480/FOV110/장착(2.35,0,3.2)m·pitch−65°. 초기1.6m 후보 대신 차체 통과 체적 상단도 시야에 넣는 높이로 설계 변경; RGB/Radar 및 R83 원본 설정 보존.
- `restart_depth.py`: 기본 packed depth 해독, 10cm×600 바닥 셀(내부2.5cm표본), 5cm체적표본, 전체영상 장애점 거부, 유한값/가림/프레임 검증. 실제 정차3프레임 평면 보정 이전 이동 금지. 연속공간의 모든 미세장애물을 보장하는 기능은 아님.
- 기존 M3 RGB HSV신호→현재Run의466/road8/lane−1 고정기하 ROI 연결. GT신호는 거부/평가 전용이고 녹색 허가를 생산하지 않음. 현재 영상에서 실제 신호 가시성·녹색은 아직 NOT_VERIFIED.
- v5 `ScenarioLocalRestartRequest` 및 `LocalRestartConstraint`: 지역2m×3m 통과 공간과 녹색 증거→동일 원격 Controller.step1회→proposal→적용/readback. 전역UNKNOWN은 그대로. 현재RISK 정지 우선, 정상yield만1회 해제, 재위험/관측소실/Abort 후 자동재개 금지.
- APPROACH≤.6m/s, RESTART≤.3m/s, 센서이동.5m 후FINAL_HOLD; 독립GT2m/상류경계/속도 veto. NPC공식Action 출구후정지, 자연녹색대기80simsec/1600요청; NPC횡단40초 및 기존시간기준 유지.

## 최초 오류와 사후 수정
CONFIRMED: 실행본 `_setup_depth`가 spawn 직후 Actor.get_transform 값을 비교하고 수치 기록 전에 예외를 발생시켰다. CARLA getter는 마지막tick 캐시이므로 아직 새Actor를 포함하지 않는 snapshot일 수 있다. 저장원본에 실제 행렬이 없으므로 당시 정확한 값과 캐시가 유일한 원인인지는 UNKNOWN.
공식 API 근거: https://carla.readthedocs.io/en/latest/python_api/#carla.Actor.get_transform
사후에는 spawn 시 pending보정·listen만 하고, **기존 SR의 다음 프레임에서 depth 영상/Ego snapshot/sensor snapshot의 동일frame·World·장착행렬을 검증**한다. 추가tick/sleep/GT관측대체 없음. 실패행렬 및 차이도 로그로 남긴다. 정차 평면3회 확인은 별도 유지한다.
실제코드 비교대역: spawn 캐시identity/다음snapshot정상 입력에서 실행본FAIL_EXPECTED→수정본PASS. 실제 재실행하지 않았으며 `pre-execution-snapshot`과 `post-actual/source`를 혼동하지 않는다.

## 종료·원복
Abort API→다음frame115794 readback 일치, 12.290ms <200ms. 제동명령 확인이며 물리적 정지성능 성공 주장은 아님.
peer exit1(시험실패), core0, 인지worker0, CARLA0, 강제종료false. Sensor121을 포함해 신규Actor0; 동일World6372238421780699204, mapload0, settings/weather/view복원PASS. UACApply0/Restore0 및 독립readbackPASS. holderSTOP LF/exit0, 직후UbuntuRunning→독립조회Stopped. 잔존서버·포트0.
cleanup.json의 센서 `NOT_CREATED_BEFORE_PHYSICS_READY`는 생성자 실패 후 상위lease변수미할당에 따른 기존레이블이다. 실제5개센서 생성/stop/destroy 원본과 최종Actor0 근거를 우선하며 이 원본은 수정하지 않았다.

## 검증 범위
test-summary.json에 고유검사/반복/최초오류 구분. 기존R83 관련핵심시험, 새codec→원격core→실제운영actuator대역70주기 및depth수학/소유권/기한검사. PowerShell운영함수9PASS, 공식XSD PASS. 합성PASS는 실제인지·재출발PASS가 아니다. 이전R84 6개/저장242개/실제R83 반복0.

## 다음 한 작업
사후수정된 동일frame depth 취득 경로로 **새 승인 단일시험**: 정차3프레임 보정→위험yield→실제RGB녹색/지역공간3프레임→.5m 재출발→재정지. 이번 예산은 소진됐고 재시도하지 않는다. 실제depth의축방향/바닥오차·가림/신호ROI·정상주기.2초 충족은 아직미검증이다.

최종 집중검사: Python 고유31/31 PASS(48개 실행행, 중복17; import 수집오류1 별도), PowerShell9/9 PASS. 최초 집계의 loader 오류표본을 검사1개로 세었던 수치는 test-summary-final.json에서 구분 교정했으며 원본 집계도 보존. 사후검사4개+추가 캐시재현은 기존 고유검사의 반복/확장으로 추가 고유개수에 더하지 않음.


| ZIP | bytes | files | SHA-256 |
|---|---:|---:|---|
| [00_SUMMARY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02/delivery/00_SUMMARY.zip) | 1386065 | 92 | `a1bc2b25061de98b61ecef0095b39fdc1f2c051af5b3ae15e8f51871bf2e9302` |
| [01_SOURCE.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02/delivery/01_SOURCE.zip) | 3821036 | 878 | `f06b2e50886cad36dd8c701626e2df6867183a9d85ad7e5b3f8948b58ba030f9` |
| [02_RUNTIME_LOGS.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02/delivery/02_RUNTIME_LOGS.zip) | 124507 | 68 | `26ff5c393426429e93c59f6adfde79502263f8929d6bb18543694cc9e9f78597` |
| [03_SENSOR_DATA.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02/delivery/03_SENSOR_DATA.zip) | 1349 | 4 | `557286f10d3c7058df939991637a78e1667da2d62532b341921d0165a16e4e7c` |
| [04_DDS_CONTROL.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02/delivery/04_DDS_CONTROL.zip) | 57493 | 28 | `c5b3306acd274df82c0b2d082826d1420f6bcff37ce31e3dec5e5c7568f57f29` |
| [05_SCENARIO.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02/delivery/05_SCENARIO.zip) | 90476 | 31 | `afc68f5519af2ff156710248d90da74e10b1df2f996ebc1a87c3f9f0bc9db448` |
| [06_RECOVERY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02/delivery/06_RECOVERY.zip) | 330109 | 270 | `5618f230a419cc452a92eb1bc2876dfb65c3f8cb2815090950c781410383a285` |

BUNDLE_INDEX.json: 모든 원본경로/역할/크기/해시, 누락과 제외, 실행본/사후판본 구분. 03은 callback metadata만 존재하며 실제 depth payload는 미생성.
