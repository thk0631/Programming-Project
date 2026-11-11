# 재개32 — Scenario 전용 rclpy Adapter 준비

**오프라인 Adapter와 A/B/C 시험계획 준비 완료. 실제 DDS는 NOT_RUN.** 별도 승인 후 WSL/인터프리터 사전검사와 소유 프로세스 시험 드라이버 연결을 마쳐 통신시험을 진행할 수 있다. 실제 CARLA runtime의 remote 선택은 계속 비활성이다. 즉시 차량시험 가능 또는 실제 rclpy 검증 완료라는 뜻이 아니다.

## 1. 실제 변경

| 파일·함수 | 구현 |
|---|---|
| 신규 `src/autonomy/adapters/scenario_dds.py`: scenario_namespace | 전체 binding의 SHA256을 ROS namespace에 사용 |
| SteadyGuard.arm/begin/check/complete/start/abort/close | pending/stream .2초, 독립 Python monotonic 감시 thread, .05초 감시 주기, fault latch |
| ScenarioRosIO.receive/send/take/pump_once/start/ready/close | std_msgs 경계, bounded queue1, callback은 수신 보관만, 별도 single-thread Executor/I/O thread, bounded cleanup |
| ScenarioDdsPeer.start/observe/poll/abort/close | 기존 RequestTracker 사용, 단일 소비, worker 소유권, 로컬 왕복시간, 늦은 응답·실패 차단 |
| ScenarioDdsCore.start/process_once/close | 기존 ScenarioCoreEndpoint 한 개, 계산은 callback 밖의 owner thread에서만 |
| 신규 `src/autonomy/adapters/scenario_ros2_node.py`: create_scenario_io | 실제 Humble Node/Executor/Parameter/QoS/String lazy import. 모듈 import만으로 ROS가 시작되지 않음 |
| load_scenario_dds_core | 기존 설정/route 및 요청10km/h의 SHA 확인 후 기존 ScenarioCoreBridge 생성. 기본 thin의 다른 속도·기하를 사용하지 않음 |
| `scenario_session.py`: ProposalLoop.__init__ | 새 ScenarioDdsPeer의 **명시적 API 대역**만 기존 offline_remote 검사에 허용. 실제 peer의 offline_only=false는 거부 |
| 신규 `tests/test_scenario_dds.py` | 실제 factory·codec·core에 ROS API 대역 연결, 독립 감시와 기존 제동/readback 검사 |

기존 Controller/인지/센서·threshold/codec/v1/Worker lifecycle/Weather/Actuation/직접 backend/runtime/launcher/XOSC/공식 SR은 수정하지 않았다. `PLAN.md`를 구현 전에 기록했고 변경 전27파일 사본/해시를 저장했다. 재개30 백업은 다시 복사하지 않았다.

## 2. 전송과 소유권

```mermaid
flowchart LR
  P[SR 또는 시험 owner / RequestTracker] --> Q[TX queue1]
  Q --> I[전용 I/O thread / rclpy publish]
  I --> D[DDS request]
  D --> C[core ROS callback / RX queue1]
  C --> O[core owner / ScenarioCoreEndpoint 한 개]
  O --> B[기존 ScenarioCoreBridge / Controller 한 개]
  B --> R[TX queue1 / rclpy reply]
  R --> S[peer callback / RX queue1]
  S --> V[identity·순서·deadline / consume1]
  V --> A[기존 안전감독·Actuation / 이번 actual 비활성]
  G[독립 monotonic guard] -. fault latch .-> V
  G -. fault latch .-> I
```

실제 전송 경계에 대응하는 구현도이며, 이번 실행에서 I/D/C/R/S의 ROS API와 네트워크는 명시적 대역이다. 실제 graph/DDS discovery/전송은 미검증이다. World/Actor/tick/apply_control은 Node에 없다. 일반 ThinCore Node는 사용하지 않는다.

- 메시지: 기존 `std_msgs/msg/String.data` 안에 변경 없는 `autonomy.scenario.v1` JSON. 추가 ROS 메시지 패키지/빌드/설치 불필요.
- namespace: `/m4_scenario/s_<sha256(sorted full ScenarioBinding)>`, topic `request`, `reply`. 각 새 Run/Session에서 별도 namespace. hash는 격리/대조용이지 발신자 인증이 아니다.
- QoS: RELIABLE, KEEP_LAST, depth1, VOLATILE. 앱 TX/RX도 각각1개이며 초과 시 fault, 무제한 명령 큐 없음. DDS가 전달한 메시지의 처리/소비를 단일화하며 middleware exactly-once delivery를 주장하지 않는다.
- 양쪽 subscriber/publisher 수가 각각 정확히1이어야 readiness. 활성 후 graph 불일치는 차단. 전체 binding과 request/frame/time은 기존 codec으로 다시 확인한다. 이전 세션 메시지는 namespace와 codec 모두에서 차단된다.
- publish가 middleware에서 막힐 가능성을 전제로 전용 I/O thread에 배치. ROS callback에서 응답 대기/코어 계산/동기 서비스 호출 없음. 앱 owner만 RequestTracker를 변경한다.

## 3. Clock·Executor·감시

| 항목 | 소유자·기준 |
|---|---|
| simulation timestamp/frame | 원본 센서/Scenario 요청. 기존 .05초·freshness 검증 |
| ROS /clock/use_sim_time | Node의 ROS clock에만 영향. 감시의 시간원으로 사용하지 않음 |
| monotonic wall | 각 프로세스 로컬 SteadyGuard. .2초 초과 판정, 독립 .05초 thread |
| 요청→응답 소비 | peer의 같은 시계로 submit(코덱 계산 전)→enqueue→callback→consume 측정 |
| 생산/관측 간격 | 원본 validation-start 차이와 새 발행 간격을 별도 기록. DDS RTT와 구별 |
| worker 계산/queue/publish 시간 | 해당 프로세스 안에서 측정한 duration만 사용 |
| inference/readback | 기존2초 추론 제한/다음 SR frame readback 그대로. 이번 실제 실행0 |

guard lock 안에는 작은 시간·상태 연산만 있고 ROS 호출·코어·로그 I/O를 넣지 않았다. Executor와 publish 및 core owner가 점유돼도 별도 monitor가 fault를 고정한다. late result는 큐/consume 경계에서 다시 검사한다. watchdog fault를 정상 heartbeat로 해제하거나 direct로 fallback하지 않는다.

최종 대역에서 Executor callback과 publish를 반환시키지 않은 상태로 monitor가 각각 **0.25초**에 REPLY_TIMEOUT을 기록했다(`fault-evidence-02.json`). .2초 조건 + .05초 점검 및 OS scheduling이며 **.2초 안에 제동 완료했다는 뜻이 아니다**. simulation clock을 진행하지 않은 no-reply 검사도 통과했다. 장시간 core 계산 후 정상 reply를 내보내지 않는 검사도 통과했다.

OS 전체 정지, GIL을 무기한 점유하는 native 호출, 프로세스 강제중단까지 Python thread로 보장하지 않는다. 실제 지연·최악응답·프로세스 감독은 후속 실측 대상이다. 실제 SR actuation 직전 guard 재확인 및 fault→제동 전달시간도 후속 CARLA 통합 선행조건이다. 현재 실제 peer는 Session에서 거부한다.

## 4. 환경·의존성

이번에는 WSL을 시작하거나 `\\wsl$`를 조회하지 않았다. `environment-evidence.json`은 저장 기록과 현재 Windows Python의 비실행 구문 검사 결과다.

| 항목 | 확인 수준 |
|---|---|
| Windows 검사 Python | 기존 `D:\CARLA\client-check\Scripts\python.exe`, 3.12.14 |
| WSL | 과거 Ubuntu22.04.5 amd64/Python3.10.12, 현재 가용 NOT_VERIFIED |
| 기존 ROS | 과거 Humble rclpy3.3.22, Fast DDS2.6.12, rmw_fastrtps_cpp6.2.10, std_msgs4.9.2 |
| SR Python | 저장 경로 `/home/USER/.venvs/m4-scenario-runner-0916/bin/python`; 현재 rclpy import NOT_RUN |
| Python3.10 문법 | 신규 모듈과 수정 session AST parse PASS. Python3.10 실제 runtime PASS 아님 |
| 새 의존성 | stdlib + 기존 rclpy/std_msgs. CARLA/모델 import 없음. 설치0 |
| 과거 DDS | `2026-10-12-m4-dds-actual/dds-01/summary.json`의5사례/정상24·전체출력32 PASS 보존. 새 Scenario DDS 결과로 대체하지 않음 |

Humble API 대조는 공식 [Node](https://raw.githubusercontent.com/ros2/rclpy/humble/rclpy/rclpy/node.py), [Executor](https://raw.githubusercontent.com/ros2/rclpy/humble/rclpy/rclpy/executors.py), [Publisher](https://raw.githubusercontent.com/ros2/rclpy/humble/rclpy/rclpy/publisher.py)와 [QoS 설명](https://raw.githubusercontent.com/ros2/ros2_documentation/humble/source/Concepts/Intermediate/About-Quality-of-Service-Settings.rst)을 사용했다. 문서 웹사이트가 접근 차단되어 공식 저장소 원문으로 확인했다. 실제 설치된 binary/API 호환성은 다음 WSL 사전검사에서 확인한다.

## 5. 오프라인 검증

- 첫 통합 검사 **106 PASS/FAIL0/ERROR0/SKIP0/exit0** = 기존85 + 신규21 (`tests-01`). 27.062초에 정상 완료됐으며 지연 중간 조회를 실패/교착으로 판정하지 않는다.
- 리뷰에서 요청시간 측정에 codec 시간을 포함하고, 정상 종료 시 core 종료 요청을 peer Node 파괴보다 앞에 두었다. 설정 fingerprint 정상 경로/점유 중 node 파괴 금지/종료 순서3검사를 추가했다.
- 최종 신규 관련 **24 PASS/FAIL0/ERROR0/SKIP0/exit0** (`tests-02`). 기존85를 불필요하게 반복하지 않았다. 고유 관련 검사는85+24=109개다.
- production factory의 mock publish/subscribe, 신원·Request ID·schema/malformed, 순서·중복·stale/late, queue overflow, callback 지연, 독립 감시, worker exit/단일 cleanup/타 Node 보존, 실제 peer 활성화 차단 검증.
- 기존 ProposalLoop/ScenarioActuation에 새 API 대역을 연결해 no-reply/중복/worker exit에서 full-brake 요청과 **다음 frame readback**을 분리 검증. actual 차량 제동이 아니다. 기존85의 나머지 fault/worker 소유권/직접 경로 검사도 보존.
- 새 ROS API 경로에서 저장163개 실제 코어 재계산: 요청마다 observe1/Controller.step1/consume1. direct와 command·target·Controller 전체 상태 동일, 당시 command/target163개 동일. selection82+재사용81, Scenario 왕복163, 기존 v1 직렬화329표본 바이트 동일. `saved-evidence-02.json`.
- 저장 재계산의 clock/publish/subscribe는 합성 대역이다. 그 RTT를 실제 DDS 성능으로 사용하지 않는다. 모든 검사에서 실제 ROS/CARLA/모델 import 차단, 실제 DDS 프로세스0.

재현 명령(기존 Windows Python, 외부 실행 없음):

```powershell
& 'D:\CARLA\client-check\Scripts\python.exe' -X utf8 -B results/analysis/2026-10-12-m4-system-integration/resume-32/run_checks.py
& 'D:\CARLA\client-check\Scripts\python.exe' -X utf8 -B results/analysis/2026-10-12-m4-system-integration/resume-32/run_checks.py --new-only
& 'D:\CARLA\client-check\Scripts\python.exe' -X utf8 -B results/analysis/2026-10-12-m4-system-integration/resume-32/check_saved_evidence.py
```

## 6. 다음 시험과 보존

[DDS_TEST_PLAN.md](DDS_TEST_PLAN.md)에 A 정상163·B 원래162간격·C13독립fault의 조건/판정·최대15세션30자식·동시2·40초/사례·resource/종료 한도를 확정했다. 이는 제안된 **별도 승인 범위**다. 현재 실제 A/B/C 감독 드라이버와 WSL 상태는 실행 전 준비 대상으로 남아 있다. generic `check_m4_dds.py`를 새 Scenario 시험으로 그대로 사용하지 않는다.

현재 판정은 **OFFLINE_ADAPTER_READY / DDS_PLAN_READY / ACTUAL_DDS_NOT_RUN / CARLA_INTEGRATION_BLOCKED**. 정상 pacing의 DDS PASS만으로 과거 .2초 초과9개 문제가 사라지지 않는다. B가 정책상 중단되면 통신 계약 검증과 차량시험 준비를 분리한다.

`before.json`, `preservation-check.json`과 source diff에 보존 결과를 기록한다. V1/과거 문서 바이트/미커밋20개/재개31 및 재개28·과거 DDS290개 증거를 보존했다. 재개30 주요4개 SHA 확인, 전체백업 재복사0. HEAD 유지·commit/push/Notion0. 재개19 NOT_PASSED, 재개28 실제FOLLOW PASS/163readback, 과거 timeout/Unreal OPEN, M4전체미완료 그대로다.
