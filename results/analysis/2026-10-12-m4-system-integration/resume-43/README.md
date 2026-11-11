# M4 재개43 — C02~C10 실제 PASS, C11 준비 실패로 배치 중단

**C02~C13 중 9개(C02~C10)를 실제 DDS에서 완료했다. C11은 정상 준비의 그래프 검사에서 차단됐고 C12·C13은 배치 중단 후 미실행이다.**

2026-10-27 KST. 이번 지시의 조건부 승인을 사용했다. 기동 전에 `batch-execution-manifest.json`에 사례·순서·주입·기대값·예산·소스 SHA를 고정했다. 실제 중 소스 수정·재시도0. C01 및 A/B actual 재실행0.

| ID | 원본 장애 | 실제 주입 | 계산/소비/정상반환 | 기대·실제 반응 | actual 판정 | 정리 | 근거 |
|---|---|---|---|---|---|---|---|
| C02 | Request ID 불일치 | YES | 3/2/2 | scenario reply/request correlation mismatch | PASS | PASS exit0/0 | [C02](phase2/batch/C02/assessment.json) |
| C03 | 동일 응답 두 callback | YES | 3/3/3 | LATE_OR_UNSOLICITED_REPLY | PASS | PASS exit0/0 | [C03](phase2/batch/C03/assessment.json) |
| C04 | 이전 frame 응답 | YES | 3/2/2 | scenario reply/request correlation mismatch | PASS | PASS exit0/0 | [C04](phase2/batch/C04/assessment.json) |
| C05 | 기한 지난 응답 실제 도착 | YES | 3/2/2 | STREAM_TIMEOUT | PASS | PASS exit0/0 | [C05](phase2/batch/C05/assessment.json) |
| C06 | 다른 World | YES | 3/2/2 | scenario reply/request correlation mismatch | PASS | PASS exit0/0 | [C06](phase2/batch/C06/assessment.json) |
| C07 | 다른 Session | YES | 3/2/2 | scenario reply/request correlation mismatch | PASS | PASS exit0/0 | [C07](phase2/batch/C07/assessment.json) |
| C08 | 다른 Ego | YES | 3/2/2 | scenario reply/request correlation mismatch | PASS | PASS exit0/0 | [C08](phase2/batch/C08/assessment.json) |
| C09 | 소유 core 비영 종료 | YES | 2/2/2 | IO:DDS_PEER_GRAPH_CHANGED | PASS | owned exit7 observed; EXIT_FAILED preserved; resources closed | [C09](phase2/batch/C09/assessment.json) |
| C10 | ROS clock 정지+응답 소실 | YES | 3/2/2 | STREAM_TIMEOUT | PASS | PASS exit0/0 | [C10](phase2/batch/C10/assessment.json) |
| C11 | callback 0.3초 점유 | NO | 0/0/0 | WORKER_EXIT:1 | READINESS_BLOCKED / NOT_EVALUATED | exit1/1; resources closed; worker EXIT_FAILED | [C11](phase2/batch/C11/assessment.json) |
| C12 | core 처리 0.3초 점유 | NO | — | 앞선 배치 중단으로 미실행 | NOT_RUN_AFTER_BATCH_ABORT | NOT_RUN | [C12](phase2/batch/batch-result.json) |
| C13 | malformed 후 정상 재전송 | NO | — | 앞선 배치 중단으로 미실행 | NOT_RUN_AFTER_BATCH_ABORT | NOT_RUN | [C13](phase2/batch/batch-result.json) |

## 실제 관측과 제한

- 총 10세션·ROS2 자식20개·제어요청26·계산26·정상소비/반환19/19. 사례별 최대 요청3(승인상한10). 배치 33.859초, 각 사례40초 이하, 동시1. HELLO/READY 발행19, /clock 발행2, Abort 이후 시험용 negative reply 발행1를 제어요청과 구분한다. C03 중복 reply는 정상 reply 송신 경로에서 한 번 추가 발행됐고 실제 callback2회 확인.
- C05: 보류된 reply가 timeout 후 **실제로 callback에 도착**해 기존 latched ingress에서 거부됨. peer fault→callback 반환 16.749ms. 이는 같은 peer 시계의 차이다. 소비2 유지·자동재개0.
- C09: 현재 세션 core PID604가 시험용 exit7로 종료. 정상 STOP 대체가 아니며 finally 리소스 정리 후 비영 코드 반환이다(강제 kill/OS crash 주입 아님). peer의 최초 감지는 **IO:DDS_PEER_GRAPH_CHANGED**였고, 이후 소유 종료 영수증7을 확인했다. WORKER_EXIT:7이 최초로 관측됐다고 표현하지 않는다. 원래 worker **EXIT_FAILED**와 `DDS_CLEANUP_NOT_CONFIRMED` 원문을 보존하며, 정확한 의도된 코드·IO/guard/core 종료·잔존0의 독립 확인으로 사례를 판정했다.
- C10: 동일 peer 안의 실제 /clock publisher가 1초·2초를 발행하고 양쪽 ROS clock readback 후 정지. 두 노드 모두 최종 2,000,000,000ns 유지. 세 번째 reply 소실 후 독립 monotonic STREAM_TIMEOUT(deadline 36.518573783, 감지 36.520272277, 감지 지연 1.698ms). 합성 JSON 시각 고정만으로 판정한 것이 아니다.
- 모든 정상 prefix command/target은 저장값과 동일하고, 계산된 Controller 상태는 동일 입력의 direct 재계산과 동일. 과거 raw에 Controller 상태가 실측 저장돼 있었다는 뜻이 아니다. 모두 미적용 proposal이며 실제 차량 제동·주행은 수행하지 않았다.

## C11 최초 차단 — CONFIRMED / UNKNOWN

core PID664: topic별 graph_ready→HELLO 실제 수신→`check_smoke_graph`의 노드 수/이름/namespace 검사→`DDS_GRAPH_CONFLICT_OR_NOT_READY`→exit1. peer PID665: HELLO publish 후 `WORKER_EXIT:1`→exit1. READY0·제어요청0·step0·consume0, callback 점유 주입0. **callback 장애 대응 성능을 평가한 결과가 아니라 예상 밖의 준비 실패**다.

당시 거부된 노드 목록은 저장되지 않았다. 정상 두 노드의 discovery 반영 지연, 이전 참가자의 discovery 잔여, 다른 노드 중 무엇인지 UNKNOWN. 직전 세션의 PID가 정상 종료됐다는 사실을 그래프의 즉시 수렴 증거로 바꾸지 않는다. 실패 원문·판정은 변경하지 않았고 보호 조건을 우회하지 않았다.

다음 작업 하나: `scripts/check_m4_scenario_dds.py::check_smoke_graph/handshake` 및 배치 startup 경계에서 **거부 직전 양쪽 그래프 목록·namespace·조회시각을 항상 보존하는 최소 진단과 기존 초기화 deadline 내 readiness 순서 검토**. 그래프 보호를 해제하거나 0.2초 활성 감시를 늘리지 않는다. 이번에는 제안만 하며 수정/재실행하지 않았다.

## 정리와 보존

WSL Stopped→Running→Stopped, 신규1회. 전체 소유 ROS2 PID20개 잔존0, 별도 관련 프로세스0, 강제종료0. C02~08·C10 exit0/0, C09 core7/peer0, C11 core1/peer1. 모든 실제 생성 IO/guard/core 리소스 종료 확인. C11의 worker EXIT_FAILED는 그대로 남는다. 환경 감독기/Windows wrapper exit1은 배치 실패 전달이고, 유지 프로세스 STOP LF/exit0·소유 Windows PID2개 잔존0을 별도로 확인했다.

최종 WSL 기본권한 조회1회는 E_ACCESSDENIED/UNKNOWN 원본을 보존했다. 정식 도구권한을 통한 **상태 목록 조회만**으로 Stopped를 확인했고 배포판 명령·재기동은 하지 않았다. UAC0. 기존 사용자 프로세스 종료0.

source/entry/helper SHA는 실행 전후 동일. V1·과거 V2·재개19 FAIL·28 PASS·30 체크포인트·33~42 원본·기존 미커밋 보존. Git HEAD `987261d0b15b31b66ab7511c5124231ab39844e8`, commit/push/Notion0. CARLA/Client/RPC/ScenarioRunner actual/추론/차량적용/설치/시스템설정0.

## 구현·오프라인 근거

- `scripts/m4_scenario_c_batch.py`: `FaultBoundary`, `install_callback_hook`, `clock_prepare`, 공통 `run_child`, `classify/verify`, `child_authority`, `supervise`. 12개 원본 사례를 동일 child·수신검증·소유정리 경로에 연결. 늦은 입력용 drain은 production IO thread 종료 후 유한하게 원래 ingress만 호출한다. latch 해제 없음.
- `scripts/m4_scenario_c.py`: C01 기존 구현 보존, 신규 case만 batch module에 위임. 단일 C01 plan과 배치 계약은 구분한다. C01 이전 actual은 당시 소스에 대한 결과이며 이번 공통 감독기 변경을 소급 실증하지 않는다.
- `scripts/check_m4_scenario_dds.py`: batch profile/scope, 고유 case Run/Session, case 계약, 정확한 소유 exit7 예외 및 모든 비영 종료 검사, source manifest.
- 기존 `m4_dds_entry.ps1`, `invoke_m4_scenario_dds.ps1`, `run_m4_scenario_dds_environment.py`: 고정 Bootstrap 유지, batch 계약·한 holder 최대1200초·순차 감독 연결. 별도 실행기나 CARLA 경로 추가 없음.
- `tests/test_scenario_c_batch.py`, `tests/check_m4_c_batch_entry.ps1`: 실제 child entry를 ROS API 대역으로 검사, 변조 증거/추가소비/누락준비를 PASS로 만들 수 없는지 검사, parent 비영 종료·재사용·범위·중복 시작·중단 검사.
- 고유 **137 PASS**(Python103, PowerShell34), 최종 FAIL/ERROR/SKIP0. 저장163개·v1 329표본 동일. 실제 사례용 child 대역12개 PASS와 actual은 구분한다. 재개38/41·Controller·codec·센서·0.2초/.05초/`>`/anchor·direct 경로 바이트 불변.
- 최초 오프라인 오류2건 보존: `cases-01.txt` C03 one-shot hook 재진입, `gates-01.txt` 두 child가 동일 poll에서 종료할 때 parent 비영코드 검사 순서. 해당 시험/감독 경계만 수정하고 `final-c-gates.json`, `gates-02.json`으로 재검증. actual 후 추가 수정·검사 반복 없음.

## B 시간계약 — 그대로 OPEN

`sensor_contract.py::stamp_error` 및 기존 selection 계약은 simulation clock의 frame/time/source/freshness를 사용한다. `scenario_backend.py::RequestTracker.poll`과 `scenario_dds.py::SteadyGuard._check`의 outstanding 응답 deadline은 송신/등록 기준, stream deadline은 마지막 유효 완료/소비 anchor 기준의 receiver-local monotonic이다. 서로 다른 프로세스의 절댓값을 통신 지연으로 빼지 않는다.

인지 처리·SR tick 대기·메시지 검증은 유효 제어 결과가 없는 wall-clock 시간에 포함될 수 있다. 재개42의 B 5번 발행간격198.642657ms, validation 잔여0.819068ms, 소비 전 timeout을 유지한다. 마지막 미세연산/OS 원인은 UNKNOWN이며 새 분석·B 재실행은 하지 않았다. `ScenarioSession`은 아직 actual DDS를 차량 경로에 허용하지 않으므로 timeout→SR 안전제동→다음 frame readback의 실제 연결은 NOT_RUN. 다음 시간계약 결정은 준비 실패 해결 후 별도 승인 범위다.

**C 전체 INCOMPLETE, B 정상 지속성 OPEN, CARLA–ROS2 NOT_RUN, M4 INCOMPLETE.** C12/C13은 오프라인 PASS만 있으며 C11 actual 장애 주입도 NOT_RUN. 추가 실제 실행 없이 종료.
