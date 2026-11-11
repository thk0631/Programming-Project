# M4 재개53 — C7 연결 완료, 공통 기한 경계 재현 실패로 actual 차단

**변경 영향 C 7세션의 phase 전용 실행·주입·판정·정리 경계를 기본 비활성으로 연결하고 오프라인 검사를 수행했지만, 공통 END→다음 PARK 경계 실패가 재현되어 `ACTUAL_C7_NOT_READY`다.** 실제 C7 DDS·CARLA는 `NOT_RUN`, M4 전체는 `INCOMPLETE`다.

2026-10-28. HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지. `before.json`은 이번 작업 직전 미커밋 상태다. 이번 실행은 Windows 로컬 Python/PowerShell 검사뿐이다. WSL·rclpy/DDS 참여 프로세스·CARLA/RPC/SR·추론·UAC·설치·시스템 변경·commit/push·Notion은 0회다. 실제 승인서·단일사용 영수증은 만들지 않았다. 이름에 `OFFLINE`을 표시한 승인 JSON 및 `.used.json`은 검사 대역이며 실행 권한이 없다.

## 구현 및 호출 경계

기존 고정 Bootstrap → 환경 검사 → `check_m4_scenario_dds` → `m4_phase_dds_suite.supervise/case_supervise/run_child`를 재사용한다. 신규 `phase_brake_only_c7_v1`만 C7 분기를 선택한다. 기본 smoke/legacy/direct/기존 phase5·phase163은 유지한다.

| 파일 | 변경 함수 및 책임 |
|---|---|
| `scripts/m4_phase_c7.py` 신규 | `validate`, `Fault`, `peer_callback`, `clock_prepare`, `drain`, `classify`, `supervise`: 정확한 사례·주입·늦은 callback·판정·단일 순차 배치 |
| `scripts/m4_phase_dds_suite.py` | `spec_for/validate_case/run_child/classify/supervise/case_supervise`: 기존 두 자식 생성·HELLO/READY·정리 사용, C7 hook/예상 exit7 분기 |
| `scripts/m4_phase_test_world.py` | `Driver.__init__/result`: C7에서 실제 Session/Actuation의 PHASE_BRAKE_ONLY 선택. 원본 proposal 보존, 최종 full brake, 새 readiness frame 이후 요청. bootstrap만 명시적인 합성 입력 |
| `src/autonomy/adapters/scenario_phase_test_authority.py` | `validate_profile`, `validate_c7_bindings`, `claim`, `PhaseTestAuthority`: 정확한7사례/14자식/기한/소스/단일사용·서로 다른 Run/Session, sealed TestWorld 한정 권한 |
| `src/autonomy/adapters/scenario_diagnostic.py` | `require_offline_profile`: C7는 정확한 TestWorld와 해당 C7 DDS 시험 권한만 허용. 실제 CARLA 거부 및 기존 offline profile 유지 |
| `scripts/check_m4_scenario_dds.py` | `scope_for/source_manifest/run_child/validate_approval`: C7 식별·소스 포함·승인/child 연결 |
| `scripts/m4_dds_entry.ps1` | `New-DdsEntryPlan`: WSL 기동 전 C7 계약·상한·소스·승인 검사 |
| `scripts/invoke_m4_scenario_dds.ps1`, `run_m4_scenario_dds_environment.py` | 기존 holder/STOP LF·환경 감독·batch dispatch에 C7 식별 추가 |
| `scripts/m4_scenario_c_batch.py` | `clock_prepare`: 기본 실제 `rosgraph_msgs/Clock` 유지, 오프라인 검사에만 외부 message class 전달 가능 |
| `tests/test_scenario_phase_c7.py` 신규 | 실제 child 함수에 외부 ROS/World API 대역을 주입한7사례, 판정기 부정 대조, 승인·소유권·배치 중단·기한 진단 |

정확한 함수·줄과 수정 전 바이트 기준 diff는 `source-functions.json`, `implementation.diff`에 있다. 기존 Controller, ScenarioCoreBridge, RequestTracker, PhaseGuard/RemotePhase 시간 정책, Session/Actuation 알고리즘, 센서·WeatherGate, 공식 SR/XOSC는 이번에 수정하지 않았다.

실제 프로젝트 경로는 `ScenarioSession/ProposalLoop → PhaseContract/DdsPhaseLink → ScenarioDdsPeer → ScenarioDdsCore/ScenarioCoreEndpoint → 단일 ScenarioCoreBridge → ScenarioActuation → PacedWorld → 다음 frame readback/END`다. 외부 ROS와 World만 대역이며 새로운 통신·제어 프레임워크는 없다. C7에서 route는 layout 함수로 읽어 사용하지 않는 별도 Controller 생성을 피한다.

## C7 결과와 검사 범위

`C7_CASE_MATRIX.md`에 정확한 주입/횟수/기대 판정을 고정했다. `evidence-test-04/<case>/`(C10 최종 시계 검사는 `evidence-test-06/C10/`)에 child manifest, 각 role timeline·result·phase-result, TestWorld tick/명령·제동 확인·정리 원본이 있다. 로컬 두 thread에서 실제 child 함수가 실행됐으며 독립 Linux/ROS 프로세스 실행은 아니다.

- 일곱 사례는 최종 판정기에서 모두 오프라인 PASS(`c7-final-assessment.json`). 정상 prefix2의 step/consume/diagnostic apply/readback/END, 양의 적용0, Abort 후 정상 권한 회수, 회복 tick1, 정리 확인.
- C05/C10은 보류한 단일 제어 reply가 Abort 후 실제 프로젝트 수신 callback에 들어갔고 추가 소비/적용/tick은0. phase ACK를 잃은 사례로 대체하지 않았다.
- C11은 실제 response ingress callback 안에서 .3초 점유, callback 반환 전 독립 감시 fault 확인. C12는 실제 endpoint.handle 앞 지연으로 세 번째 admission/step 차단. 이미 시작된 계산의 늦은 반환은 기존 별도 경쟁 검사로 구분한다.
- C09는 정확한 owned core exit7을 확인한다. 먼저 관측되는 이유는 `WORKER_EXIT:7` 또는 DDS graph 소실일 수 있다. **원래 guard 이유는 바꾸지 않으며** 실제 단계·주입·exit7·추가 계산 차단·정리 근거를 모두 요구한다. 일반 timeout이나 임의 비영 종료는 C09 PASS가 아니다.
- C09의 기존 worker 결과 `EXIT_FAILED / exit7` 및 상위 `DDS_CLEANUP_NOT_CONFIRMED`는 원문 그대로 보존한다. 시험 판정에서만 예상된 종료임을 분리하고, 별도 IO/guard/core 종료와 sensor/actuator 정리, 잔존/강제종료 여부를 요구한다. 정상 exit0으로 바꾸지 않는다.
- Windows plan 검사13 PASS(`entry-gate.json`), Python 승인/소스/중복·재사용/외부 World 차단도 확인. 모두 실제 실행 이전의 대역 검사다.
- 저장163 command/target/direct Controller 상태와 기존 v1 wire329표본 동일(`saved-regression.json`). 기존 legacy 비교는56개 후 STREAM_TIMEOUT 그대로다. direct·기존 BRAKE_ONLY·WeatherGate·재개52 정상3주기/override 및 경쟁 경계 회귀 포함.

고유 검사와 반복 횟수, 최초 오류, 최종 실패는 `test-summary.json`에 분리한다. `test-02`의 C09 판정기2 FAIL은 그대로 보존했다. 최초 판정기가 worker 영수증보다 먼저 발생하는 graph loss를 허용하지 않은 문제로, 안전 로직을 변경하지 않고 정확한 exit7 증거와 함께 분류하도록 수정했다. `test-05`의 공통 기한 실패는 **미해결**이다.

## 재개52 PREPARE 진단 — REPRODUCED_FAILURE

저장 실패의 실제 순서는 다음과 같다(동일 Windows 프로세스에서 사용한 monotonic 시계 기록이며, 미래 별도 프로세스의 절댓값 차이를 통신 지연으로 해석하지 않는다).

1. core가135번째 ACK_END를39792.750에 발행.
2. peer가39792.765에 받아135주기를 완료하고136 PREPARE 시작(deadline39794.765).
3. peer의 PARK136 발행39792.781. ACK_PARK136은 없음.
4. core의 **직전 CYCLE deadline39792.793**이39792.796에 먼저 만료됨.
5. peer가39794.781에 PREPARE_DEADLINE으로 중단(감지 지연16ms).

다음 입력의 원래 간격은0.086211256초, 공급 예정39792.664211256으로 PREPARE 시작보다 이르다. 해당 입력 공급 함수는 PARK ACK 이후이므로 호출되지 않았다. 즉 **원본 관측 간격이2초를 넘어서 생긴 실패가 아니다.** 현재 `RemotePhase.receive(END)`는 COMPLETE로 바뀌어도 직전 CYCLE deadline을 다음 PARK까지 유지한다. 이 구조와 core의 선행 fault는 CONFIRMED다.

이번 독립 threaded PHASE163 검사(`test-05`)에서도63/163 완료 후 core CYCLE_DEADLINE이 발생했다. 마지막 END 시각42318.984, core deadline42319.012, fault42319.015. 다음 PARK를 처리하기 전에 기한이 만료되고 peer는 graph 소실로 종료됐다. **같은 계열의 공통 END→PARK 실패 재현**이지, peer 오류 문자열까지 동일한 재현은 아니다.

동일 production RemotePhase에 합성 시계로 END 후 기존 deadline을 넘기는 결정적 검사도 수행하여 다음 PARK 거부와 추가 step0을 확인했다. 이 검사는 계약 동작을 보여주며 OS 스케줄링 원인을 증명하지 않는다.

당시 Python/Windows 스레드 지연을 유발한 원인(스케줄러, 기록 비용, IO, CPU 경합)은 UNKNOWN이다. 재개52의 변경 전·후 단독 PASS는 유지하고 문제 해결로 소급 해석하지 않는다. direct 재계산/기록 비용은 기존 코드와 동일하게 예산 안에 포함된다. 기한 연장·재시작·스케줄 압축·실패 삭제·PASS가 나올 때까지 반복하지 않았다.

공통 child/RemotePhase 기한 경계가 C7에도 사용되므로 **actual C7 진입 차단**이다. `prepare52-stored-analysis.json`과 `prepare-diagnostic.json`에 시각·원본 hash·사건 창을 저장했다. 다음 작업은 END 완료 뒤 core 로컬 lease와 다음 PARK의 책임을 오프라인에서 명확히 검토하는 것이다. SR BEGIN→END0.2초 및 Abort→brake0.2초를 약화하지 않는 별도 최소 수정안이 필요하다. 이번에는 시간 계약을 바꾸지 않았다.

## 다음 실제시험 명세 — 현재 승인 요청 대상 아님

공통 실패 해결·관련 회귀 및 source 고정 후 새 사용자 승인으로만 진행한다. 이번 문서는 승인/실행 영수증이 아니다.

- Ubuntu-22.04 신규 기동≤1, 배치7세션 순차·동시1, 세션당 ROS 참여자2/누적14. 각 Run/Session/guard/tracker/core/node 신규. C10 `/clock` publisher는 peer node 내부이므로 추가 프로세스0.
- 사례40초(초기 준비8, 정리 예약7; 기존 active 상한33), 배치600초, holder1200초. 자동재시도0. 제어요청/제어응답 각각≤3; phase 요청/ACK 각각≤9; HELLO1/READY1; 종료 요청1; 지정 negative drain≤2초. C05/C10의 늦은 reply는 기존3번째 reply 한 개이며 추가 제어요청이 아니다.
- HELLO/READY와4topic graph 검증→prefix2→정확한 장애1회→local Abort/full brake 대역→회복tick1/readback→소유 자식 정리→판정. C09 예상exit7을 제외한 비영 종료, 준비/주입/계약/정리 실패 또는 한계 초과 시 남은 사례 NOT_RUN.
- 실제 ROS/rclpy/FastDDS 환경·인터프리터·cwd·새 승인·source hash·namespace/소유권을 해당 새 세션에서 다시 확인한다. 기존 STOP LF 및 자신의 프로세스 handle만 사용. 기존 사용자 WSL 작업 종료 금지.
- CARLA/Client/RPC/SR actual·모델 추론·차량명령·UAC·방화벽/WER·새 설치·튜닝·commit/push·Notion 모두 제외. 실제 시작 후 소스/판정 변경·재시도 금지.

## 보존

`historical-evidence.json`의 재개16/26/28/42~44/49~50 실제 근거와 기존51 hash를 확인했다. 재개19 FAIL, 재개28 PASS, 기존 재개52 실패/단독PASS 모두 유지한다. 과거 PASS는 당시 범위에 한정되며 이번 C7 actual로 확대하지 않는다. `preservation.json`은 시작/종료 HEAD·상태·파일 SHA256, V1 및 과거 V2 바이트 보존을 기록한다. HANDOFF V2·M4·STATUS·NEXT에는 최상단 누적, 개발일지·결정문에는 추가 기록만 한다.
