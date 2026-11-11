# M4 재개49 — 제한된 phase DDS 실제 5사례

**ACTUAL_PHASE_DDS_5_CASES_PASS.** 새 phase 프로토콜을 사례별 독립 ROS2 프로세스2개 사이에서 검증했고, 정상3요청 및 네 장애사례를 모두 완료했다. 실제 CARLA·차량 제동은 실행하지 않았다.

| 사례 | 실제 준비 | phase 전달·주입 | 계산/소비 | 완료/권한 차단 | 로컬 회복 | 실제 cleanup | 판정 |
|---|---|---|---|---|---|---|---|
| NORMAL3 | PASS | PASS | 3/3 | 3 / 재개 차단 PASS | PASS(대역) | PASS | PASS |
| PARK_MISSING | PASS | PASS | 0/0 | 0 / 재개 차단 PASS | PASS(대역) | PASS | PASS |
| BEGIN_DELAY | PASS | PASS | 0/0 | 0 / 재개 차단 PASS | PASS(대역) | PASS | PASS |
| END_MISSING | PASS | PASS | 1/1 | 0 / 재개 차단 PASS | PASS(대역) | PASS | PASS |
| ACK_AFTER_ABORT | PASS | PASS | 0/0 | 0 / 재개 차단 PASS | PASS(대역) | PASS | PASS |

## 실제 범위와 수치

- WSL Ubuntu-22.04 신규 기동1, 세션5(순차), ROS 자식10, 재시도0. 배치 23.064초. 사례별2.879~4.897초로 상한40초 이내.
- 현재 `/usr/bin/python3` 3.10.12, ROS2 Humble/rclpy, `rmw_fastrtps_cpp` 실제 확인. 기존 SR venv import도 PASS였지만 이 시험은 시스템 Python의 ROS 전용 프로세스에서 수행했다. CARLA 통합환경 실행 PASS는 아니다.
- 정상 frame112727~112729, 계산/소비 각3, 성공 ACK9, 완료3, command/target 저장 원본·Controller상태 direct와 일치. END누락에서도 이미 계산/소비/대역 적용·readback한1건을 유지했다. 총 제어요청4.
- 정상 phase RTT9회 평균 12.253ms, p95 12.762ms, 최대 12.806ms. 제어 RTT3회 평균 13.654ms, 최대 13.738ms.
- BEGIN 전 고정 기한부터 END ACK까지 정상주기 47.498, 44.742, 44.596ms, 0.2초 위반0. 세 표본의 통계는 장기 지속성/최악시간 보장이 아니다.
- PARK누락/Abort후ACK는2초 PREPARE, BEGIN지연/END누락은0.2초 CYCLE에서 실제 local timeout. peer 감지 지연0.094~0.115ms. 이는 owner/IO 검사까지 포함한 이번 실측이며 guard 주기0.05초만으로 같은 상한을 보장하지 않는다.
- BEGIN지연과 Abort후ACK 모두 늦은 ACK의 **실제 DDS callback 각1회** 확인. callback 전후 latch 유지·rx0, 성공 ACK 소비/완료/기한/정상 적용/tick 증가0. node를 미리 없애 도착을 피하지 않았다.
- 로컬 회복 대역: ACK 없이 단일 제동·단일 회복tick·다음frame readback 확인5/5, 최초 local Abort부터2.793~3.291ms. 실제 물리 제동/Actor 정리/World 복원은 NOT_RUN.
- 정상 tick 허가 각3/0/0/1/0, 회복 tick 허가 각1. 양쪽 ROS clock0인 동안 실제 monotonic 감시 동작. 정상 종료의 TEST_NORMAL_END는 시험 정리 취소이며 timeout으로 세지 않는다.
- ROS 자식10개 exit0, 강제종료0·잔존0. Linux/Windows 감독기 및 WSL 유지 프로세스 exit0. STOP LF로 소유 유지 프로세스 종료, 초기/최종 Ubuntu Stopped. 다른 사용자 프로세스 종료0.

## 최소 구현

| 파일 | 실제 변경 경계 |
|---|---|
| `src/autonomy/adapters/scenario_phase_test_authority.py` | `validate_profile`, `claim`, `PhaseTestAuthority`: 소비된 새 승인/해시/Case/binding/PID/role/40초 및 TestWorld 제한 |
| `scenario_phase.py` | `PhaseGuard`, `PhaseContract` 생성·World/Actuation bind에 시험 권한 예외만 추가 |
| `scenario_dds.py`, `scenario_ros2_node.py` | 기존 peer/core/IO factory에 위 권한 전달, 같은 Node/executor 사용 |
| `scenario_session.py` | 기존 offline_remote의 명시적 시험 World만 허용; direct/legacy 기본값 유지 |
| `scripts/m4_phase_test_world.py` | 외부 World/차량 API 대역, 기존 ScenarioSession/PacedWorld/ScenarioActuation 호출 |
| `scripts/m4_phase_dds_suite.py` | `supervise`, `case_supervise`, `run_child`, `AckFault`, `classify`: 5순차 사례·소유 종료·실제 wire/지역시계 증거 |
| `scripts/check_m4_scenario_dds.py` | profile/manifest/child 분기·기존 준비/정리 재사용 |
| `scripts/m4_dds_startup.py` | 기존 고정8초 graph 판정에 phase pub/sub 수 포함 |
| `scripts/m4_dds_entry.ps1`, `invoke_m4_scenario_dds.ps1`, `run_m4_scenario_dds_environment.py` | Windows/Python 양쪽 제한 profile·예산·단일사용 검사 및 기존 배치 진입 |
| `tests/test_scenario_phase_actual_test.py` | 동일 child 함수 5사례 ROS API 대역 및 권한 차단 검사 |

기본 actual phase 차단을 전역 해제하지 않았다. `phase_dds_test5_v1`/`sr_step_bound_v1`와 이번 단일사용 승인, 소스148파일, 독립 case binding이 일치해야 Node 생성 가능하다. 시험 World/API exact type 검사로 CARLA runtime은 계속 차단한다. 구체 명세·예산은 `TEST_SPEC.md`, 변경전후는 `implementation.diff`.

## 오프라인 검증과 첫 오류

Python 고유125 PASS(신규11+관련114), Windows Plan9조건 PASS. Python 실행147회=고유125+반복22. 최초11검사 중 END누락 대역1 FAIL: boundary가 이미 발행한 제동을 종료 계약에 전달하기 전에 시험 대역이 tick했다. `Driver.recover`가 동일frame에서 기존 종료 함수에 연결한 뒤 단일 회복tick을 수행하도록 수정했다. `first-01` 원본 보존, 수정후11 및 최종125 PASS. 운영 안전 기준/Controller/timeout은 변경하지 않았다.

재개38 계산 승인·41 소비 경쟁·47 제동/NOT_CLOSED·48 phase/queue·44 startup 회귀 포함. 저장163개 command/target/direct상태·phase왕복489회·wire978 대역 일치, v1 329표본 바이트 동일. 기존 legacy 원본간격56 후 STREAM_TIMEOUT도 그대로다. 마지막 manifest에 기존 readiness설정·WSL holder·환경probe도 추가 고정했고 실제 시작 전 Windows Plan에서 전체해시를 다시 검증했다.

## 기록 의미와 한계

실제 phase request16 / ACK14를 송신·callback 원문으로 대조했다(ACK2개는 late 거부). 누락은 애플리케이션의 유효 ACK 송신 전 차단이며 DDS 패킷 손실/재전송 성능시험이 아니다. 부모 파일은 소유권·종료·fault 관측 조율에만 사용하고 phase/control wire는 실제 DDS를 통과했다.

`actual-summary.json`에 지역시계별 RTT, 고정 deadline, Abort 감지, permit·전이 횟수, 준비 graph, cleanup을 보존했다. phase RTT는 peer enqueue→consume이며 인코딩 전 생성의 별도 timestamp는 NOT_VERIFIED. 기존 phase event의 local_s는 마지막 guard 검사시각이다. 서로 다른 프로세스 시계는 빼지 않았다. direct 참조 계산/사후 대조는 활성 주기 밖이며 기존 안전 검사·actuation 로그 기록은 기한 안에 유지했다.

실제 argv/cwd/import는 `phase2/phase2-entered.json`, `environment-actual.json`; 각 `phase2/batch/<CASE>/`의 manifest, 양쪽 timeline, phase-result, result, exit, assessment를 참조한다. 승인과 실행 원본은 새 phase2 디렉터리에만 생성했다. 실제 시작 이후 실행 소스 변경·재시도0.

## 보존과 다음 하나

V1 원문, 기존 V2/M4 본문, 재개19 실패·28 직접 FOLLOW 성공·30 체크포인트·이전 DDS 근거와 미커밋을 보존했다. HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지, commit/push·Notion0. `preservation-check.json`에서 기존 파일·문서·참조 raw 해시 확인.

ACTUAL_BRAKE_CONFIRMATION=NOT_RUN, CARLA–ROS2=NOT_RUN, B 전체 정상 지속성=OPEN, M4=INCOMPLETE. 이번 정상3을163 지속성 또는 FOLLOW 실증으로 확대하지 않으며 네 장애를 변경후 C 전체 actual 재검증으로 세지 않는다.

다음 하나: **새 phase 계약의 전체163주기·원본 간격 지속성 실제 DDS 검증 범위 확정**. 추가 actual은 별도 지시 전 실행하지 않는다.
