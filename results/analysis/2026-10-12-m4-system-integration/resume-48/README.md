# M4 재개48 — 기본 비활성 phase DDS 전송 준비

2026-10-28. 이번 작업은 오프라인 코드 구현과 외부 API 대역 검사다. 실제 WSL·rclpy/DDS·CARLA·추론·UAC를 실행하지 않았다. 최종 판정/검사 수는 `assessment.json`, `test-summary.json`, 최초 실행부터의 내역은 `test-history.json`에 기록한다.

## 구현 경계와 API

| 파일 | 실제 함수/클래스와 역할 |
|---|---|
| `src/autonomy/adapters/scenario_phase_dds.py` | `encode/decode/identity`: 독립 wire envelope, 엄격한 구조·binding·상관관계 검사 |
| 같은 파일 | `PhaseChannels`: 기존 ROS Node/executor에 phase 요청·ACK 채널 추가. 유한 callback 큐, 원격 handler, 실패 응답, 종료 |
| 같은 파일 | `DdsPhaseLink.exchange`: 기존 `OfflinePhaseLink.exchange(wire, PhaseWait)` 계약을 구현. SR owner에서 한 ACK만 대기 |
| `src/autonomy/adapters/scenario_dds.py` | `ScenarioRosIO.__init__/receive/pump_once/start/ready/close`, `ScenarioDdsCore.process_once`: 기존 실행기·guard·core 흐름에 연결 |
| `src/autonomy/adapters/scenario_ros2_node.py` | `assemble_phase_child`: 단일 peer/core 조립. `load_scenario_dds_core`가 명시적 guard 정책을 전달 |
| `scripts/check_m4_scenario_dds.py` | `prepare_phase_child/run_child`: manifest 선택→동일 factory; `finalize_phase_child`: 기존 소유 service 정리와 독점 결과 파일; `validate_approval/supervise`: actual 차단·선택 전달 |
| `scripts/m4_dds_entry.ps1` | `New-DdsEntryPlan`: non-legacy 선택은 WSL 시작 전 차단 |
| `tests/test_scenario_phase.py` | 기존 `Harness`에 조립 함수 선택만 추가. 원래 기본값·기존 검사 보존 |
| `tests/test_scenario_phase_dds.py` | 같은 child factory·codec·handler·Session·Tracker·Actuation·PacedWorld를 외부 API 대역과 연결 |

함수별 행 번호는 `source-index.json`, 시작 시점 대비 변경은 `implementation.diff`에 보존한다. `scenario_phase.py`의 상태 전이/기한, Controller, Behavior, sensor, WeatherGate, XOSC, 공식 SR은 변경하지 않았다.

## Wire 계약

기존 PhaseRecord 자체와 기존 Scenario control/v1 codec은 변경하지 않았다. phase 전용 문자열 JSON envelope `scenario_phase_transport_v1`만 추가했다. 설치/build가 필요한 새 ROS interface package 없이 기존 `std_msgs/String`을 사용한다.

| 필드 | 의미 |
|---|---|
| `wire_version` | `scenario_phase_transport_v1` 고정 |
| `time_policy` | `sr_step_bound_v1` 고정 |
| `kind` | `REQUEST` / `ACK` |
| `phase_id` | epoch·PARK/BEGIN/END·frame·control request ID로 결정; 전체 binding과 함께 식별 |
| `ack_for` | ACK가 확인하는 정확한 phase ID. 요청은 빈 문자열 |
| `accepted` | 요청은 null, ACK는 엄격한 bool |
| `reason` | 요청은 빈 문자열, ACK는 1~256자 판정 사유 |
| `record` | 기존 version/binding/epoch/frame/request_id/stage/sender |

`binding`은 기존 Run/Session/World/Ego/core_config_sha256 그대로다. PARK는 control request ID가 비어 있고 BEGIN/END는 비어 있으면 거부한다. ACK는 `ACK_PARK/ACK_BEGIN/ACK_END`, sender core만 허용한다. 누락/추가 키, bool↔int 혼동, nonfinite, duplicate JSON key, 크기 초과, 버전·binding·상관관계 불일치를 거부한다. envelope 상한 8192자, 내부 기존 phase record 상한 4096자다.

epoch/frame/control request ID는 SR가 이미 보관하는 tick receipt·snapshot·apply/readback 증거의 **참조**다. 그 증거나 함수 핸들을 wire에 넣지 않는다. simulation timestamp와 source/validity/origins는 기존 control request에서 유지한다. 서로 다른 프로세스의 monotonic 절댓값/기한은 wire로 보내거나 서로 빼지 않는다.

**ACK는 원격의 유효한 상태 전이만 확인한다.** World가 물리적으로 정지했다거나 실제 차량 명령이 적용·확인됐다는 뜻이 아니다. BEGIN 후 core 계산 완료가 없으면 END를 거부한다. 실제 World/tick/actuation/readback 증거와 최종 승인 책임은 기존 SR owner에게만 있다.

## Topic·큐·실행 소유권

기존 session-bound `scenario_namespace(binding)` 안에 `request/reply`를 그대로 두고 `phase_request/phase_ack`를 분리했다. 기존 제어 wire를 multiplex envelope로 바꾸지 않고 v1/control 호환성을 유지하기 위한 선택이다. 동일 Node·SingleThreadedExecutor·기존 IO thread를 재사용한다.

- 네 topic 모두 기존 QoS: RELIABLE / VOLATILE / KEEP_LAST depth 1.
- 기존 control TX/RX 각 1, phase TX/RX 각 1. 한 phase만 outstanding. 큐 포화는 명시적 latch이며 덮어쓰지 않는다.
- endpoint graph에는 control·phase 각 publisher/subscriber가 정확히 하나 필요하다.
- callback: decode→guard 재확인→상관관계→enqueue. handler/Controller/publish/ACK 대기를 하지 않는다.
- core owner: `process_once`→phase handler→기존 endpoint 계산. BEGIN 처리 전에 큐에 들어온 control을 뒤늦은 BEGIN으로 유효화하지 않는다. END가 앞서 오거나 중복 요청이 오면 fail-closed.
- SR owner: `DdsPhaseLink.exchange`에서 협력적으로 대기한다. guard lock을 잡고 publish, wait, Controller 계산 또는 파일 기록을 하지 않는다.
- guard thread는 endpoint별 기존 독립 감시기 하나이며, 추가 tick·ROS timer·worker를 만들지 않는다.

정상 호출도:

```text
기존 SR tick 반환·명령 readback 증거
  → PhaseContract.prepare (2s 시작, proof 조회 포함)
  → DdsPhaseLink → phase_request → callback queue
  → Core.process_once → RemotePhase.receive(PARK) → phase_ack
  → SR correlation / PhaseContract.accept_ack
  → 기존 센서·인지 준비
  → begin_request (0.2s 시작) → BEGIN/ACK_BEGIN
  → 기존 request/reply → admission → 단일 ScenarioCoreBridge → consume 확정
  → 기존 Actuation → 기존 SR tick → 다음 frame readback
  → END/ACK_END → COMPLETE
```

Control topic과 phase topic의 도착 순서를 보장받는다고 가정하지 않는다. 잘못된 순서는 거부하며 자동 재전송·legacy fallback·기한 재시작이 없다.

## 시간·Abort·정리

| 예산 | 시작점 / 포함 범위 |
|---|---|
| PREPARE 총 2s | SR의 기존 proof 조회 직전부터 PARK codec/queue/전송/ACK·센서·인지까지 |
| 정상 주기 고정 0.2s | BEGIN 전부터 ACK·control 계산·consume·apply·tick·readback·END ACK까지 |
| 제동 확인 고정 0.2s | **최초 SR local Abort**부터 owner 대기 취소·제동 적용·단일 확인 tick/readback까지 |

ACK 수신·중복·재진입·cleanup으로 기한을 갱신하지 않는다. 기존 strict `now > deadline`, 감시 주기 0.05s, 남은시간 1ms 미만 새 확인 tick 차단을 유지한다. 검사 주기는 0.2s 안의 물리정지나 native 취소를 보장하지 않는다.

원격에는 별도의 PhaseGuard/상태/지역 lease가 있다. 그 지역 BEGIN 시각으로 SR deadline을 연장하지 않는다. 최종 소비·적용·tick 허가는 항상 SR의 고정 deadline을 검사한다. 최종 대역 시험은 **독립 값 저장소의 두 clock**에 1000s offset을 준다. 외부 합성 timeline이 각각 경과 시간을 진행시킨다. SR clock만 바꿔도 원격 값이 바뀌지 않는 별도 검사도 있다. shared clock을 분산 시계 검증으로 표현하지 않는다.

현재 phase protocol에는 원격 Abort ACK 단계가 없다. SR local Abort가 먼저 권한을 철회하고 기존 재개47 경로로 제동을 확인한다. 원격이 아직 Abort를 모르거나 publisher가 막혀 있어도 로컬 제동은 기다리지 않는다. 진행 중인 원격 계산·native publish/RPC를 강제 취소했다고 주장하지 않는다.

close는 pending phase 큐를 폐기하고 새 callback admission을 막는다. 늦은 callback은 상태를 전이시키지 않는다. 기존 service→worker/guard/IO 정리 책임을 유지하고, IO thread가 반환하지 않았으면 node를 동시에 destroy하지 않고 FAIL/미종료 근거를 유지한다. 기존 core busy의 NOT_CLOSED, native 진행 불명의 NOT_VERIFIED도 그대로다. 잘못된 요청의 거부 ACK는 best effort이며 이미 끊긴 전송에서 전달을 보장하지 않는다. 로컬 timeout/Abort는 그 전달에 의존하지 않는다.

## 실행 연결과 기본 차단

Windows `New-DdsEntryPlan` → 기존 `--exec` Bootstrap → environment runner의 `validate_approval` → 기존 감독기 manifest → `run_child` → `prepare_phase_child` → `assemble_phase_child`로 선택 관계를 연결했다. explicit `time_contract`가 없으면 기존 legacy다. phase 선택이 실패해도 legacy로 돌아가지 않는다.

actual 승인은 현재 진입점에서 거부한다. child factory에서도 `_test_api`가 없으면 rclpy import/Context/Node/worker start 전에 `ACTUAL_PHASE_PROTOCOL_DISABLED`다. **factory 본체는 구현돼 있으며**, 외부 ROS API를 명시적으로 주입한 동일 함수가 실제 IO/phase/guard/service 객체를 조립하고 163개 통합 검사에서 사용된다. `finalize_phase_child`는 기존 cleanup 결과와 phase 이벤트·step/consume 집계를 전용 결과 경로에 독점 저장한다.

이 상태는 actual 허가가 아니다. 다음 승인 단계에서는 제한된 phase 시험 profile/권한 연결, 현재 Linux 환경·실제 rclpy 호환성과 process 감독을 따로 확인해야 한다. 이번에는 Windows/WSL bootstrap을 실제 실행하지 않았고 실제 Run ID·준비 영수증을 만들지 않았다. `OFFLINE_ENTRY_FIXTURE_NOT_AUTHORIZATION/`의 JSON은 진입점 거부 검사 자료이며 승인 문서가 아니다.

## 검증과 해석

`final-03-phase-dds-evidence.json`이 최신 독립 시계·163개 연결 증거다. 163개 명령/target은 재개28 원본, Controller 상태는 같은 입력의 direct 계산과 비교한다. 과거 raw에 없던 내부 상태를 과거 실측이라고 부르지 않는다. 기존 162개 관측 간격과 stride2 원본 재사용 81개를 유지했다. PARK/BEGIN/END 각각 163회, ACK 포함 phase wire 978개를 처리했다.

합성 비용은 encode 0.1ms/호출, phase 전송 각 방향 1ms, remote handler 0.5ms, IO pump 2ms, apply 1ms, SR tick 5ms다. 이 비용을 예산에서 제외하지 않는다. 실제 DDS 지연 또는 차량 성능 수치가 아니다.

누락 PARK/BEGIN/END, 지연·외부 binding·중복·역행·미요청 ACK, 거부/malformed, queue full/publish 실패/송신 점유, 두 topic 순서, 응답 후 전체 기한 만료, Abort/close 경쟁, dead remote·blocked publisher·독립 clock, 로컬 제동·미종료 cleanup을 검사한다. 집중 회귀는 재개38 admission·41 consume·47 brake, v1 329개, 기존 Scenario codec·direct/legacy만 수행했다. 전체 C actual은 재실행하지 않았다.

최초 실행 28 PASS 이후 검토로 close/abort 이후 enqueue 경쟁, 먼저 도착한 control의 뒤늦은 BEGIN 유효화 방지, 독립 clock 값 저장소, child 결과 수집을 보강했다. 실제 관측 실패가 있었던 것처럼 만들지 않으며 각 검사 실행과 중복 수는 `test-history.json`에 구분한다.

기존 재개19 FAIL·28 직접 FOLLOW PASS, 재개46 PARTIAL·47 오프라인 결과를 소급 변경하지 않는다. B actual 정상 지속성 OPEN, M4 INCOMPLETE. **ACTUAL_PHASE_DDS / ACTUAL_BRAKE_CONFIRMATION / ACTUAL_CARLA_INTEGRATION = NOT_RUN.**

## 다음 별도 승인 후보 — CARLA 없는 최소 phase DDS 시험

실행하지 않은 제안이다. 현재 실제 활성화 차단을 해제할 새 승인 계약·시험 profile을 먼저 검토한다. 환경 미호환이면 설치나 우회 없이 중단한다.

| 순서 | 사례 | 정상 요청 상한 / 의도한 중단 |
|---|---|---|
| 1 | 정상 PARK→BEGIN→control→END 왕복 | 재개28 연속 3개. 외부 World/Actuation 대역, 실제 DDS만 실측 |
| 2 | PARK ACK 1회 누락 | 정상 요청 0. SR PREPARE 2s 만료 |
| 3 | BEGIN ACK 1회 지연 | 정상 요청 0. 고정 0.2s 이후 도착은 재개 불가 |
| 4 | END ACK 1회 누락 | 정상 요청 최대 1. 다음 주기 0, 고정 주기 만료 |
| 5 | 선택 C05 성격: local Abort 뒤 성공 ACK | 정상 요청 최대 1. 정상 소비/적용 재개 0 |

제안 상한: Ubuntu 신규 기동 최대1, 사례별 session1/ROS child2, 동시 child2·전체 최대10, 사례당40s·전체5사례200s, 유지 프로세스 최대300s, 자동 재시도0. 시작 전 기존 프로세스 소유권 확인·신규 namespace/Run/Session·양방향 readiness 확인. 예상한 timeout을 별도 fault PASS로 분류하되 비예상 오류/cleanup 실패는 배치를 중단한다. 정상 3개를 통과하기 전 나머지 사례로 확대하지 않는다. CARLA/Client/RPC/차량 적용/추론/UAC/설치/시스템 변경0. 이 제안은 실행 승인이 아니며 실제 측정 후에만 B 정상 지속성 및 CARLA 무가속 단계로 이동할지 결정한다.

## 기록·재현

- `before.json`, `before/`: 변경 전 미커밋 코드/문서 및 해시.
- `implementation.diff`, `source-index.json`: 이번 변경만 분리.
- `phase-01.*`, `final-02.*`, `final-03.*`, `entry-gate.json`: 원본 검사 결과.
- `saved-regression.json`, `legacy-B-comparison.json`: 기존 저장 입력·v1·legacy 경계.
- `assessment.json`, `test-summary.json`, `test-history.json`, `preservation-check.json`: 최종 판정·고유/중복 수·보존 확인.

사용한 Python은 `D:\CARLA\client-check\Scripts\python.exe -X utf8 -B`다. `check.py`에 결과 label과 표준 unittest 모듈 목록을 전달했다. 실행 로그의 exit code와 실제 DDS NOT_RUN을 구분한다. 테스트 임시 경로는 이 분석 폴더 내부로 격리했고 전역 임시 경로/환경은 수정하지 않았다.
