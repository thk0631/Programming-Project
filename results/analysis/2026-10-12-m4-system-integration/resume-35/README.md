# M4 재개35 — 단일 Scenario DDS actual 스모크 (2026-10-26)

**재개34 진입점으로 실제 ROS2 Humble DDS 양방향 통신과 단일 ScenarioCoreBridge 계산을 정상 검증했다. 단일 스모크 PASS. CARLA 통합은 NOT_RUN이며 M4 전체는 미완료다.**

## 실행과 식별

- 새 사용자 직접 지시로 Ubuntu-22.04 신규기동1회, ROS2 참여자식2개, DDS1세션, 저장정상입력10개, 재시도0 수행. 새 설치/UAC/시스템설정/모델추론/차량적용/CARLA/ScenarioRunner actual/commit/push/Notion0.
- EntrySession `m4dds-entry-resume35-21a4791dcfe14ac9bdd3f061ea584524`; 새 승인 `resume35-user-21a4791dcfe14ac9bdd3f061ea584524`. `approval.json`과 독점 `approval.json.used.json` 보존; 이 승인 재사용 금지.
- DDS Run `m4dds-resume33-4356c86dd98648e785ed1709e6a49286`, Session `scenario-smoke-252659e3a00249d39ad13bfe77f68813`. 기존 감독기의 문자열 접두어는 유지했지만 **UUID·승인·영수증은 이번에 새로 생성**했다. 재개33 Run/승인 재사용이 아니다.
- 저장 입력 frame112727~112736. World ID와 Ego ID는 저장 시험자료의 연계 식별자이며 이번에 World/Actor를 생성한 것이 아니다.
- 실제 명령은 `phase2-invocation.json`, 승인 전 경로·인자 검사 결과는 `windows-plan.json`, 실제 Python 수신 argv는 `phase2-entered.json`에 있다.

## 독립 판정

| 항목 | 판정 | 실제 근거 |
|---|---|---|
| WINDOWS_WSL_ENTRY | PASS | `--exec` 고정 Bootstrap, 단일 호출, Windows runner exit0 |
| PYTHON_BOOTSTRAP | PASS | source 전후 파일 경로 유지, `/usr/bin/python3`, Python `sys.argv[0]` 및 named 인자 정확히 일치 |
| ROS2_ENVIRONMENT | PASS | Humble rclpy/std_msgs/Scenario 코드 import, Fast DDS 확인; 시스템 Python과 SR venv 모두 제한 import PASS |
| ACTUAL_DDS_READY | PASS | 동일 session namespace의 core/peer 각각1, 실제 HELLO→READY 양방향 일치 |
| ACTUAL_DDS_REQUEST_REPLY | PASS | 요청·응답10/10, 양쪽 전송/수신 원문 바이트 일치, binding/Request/frame/time/source/validity 일치 |
| SINGLE_CORE_STEP | PASS | 실제 Core Endpoint observe10, Controller.step10, 각 request1회; peer consume각1회 |
| COMMAND_TARGET_STATE_MATCH | PASS | 명령·목표10/10이 직접 계산 및 저장 원본과 일치; 전체 Controller 내부 상태는 직접 계산과 일치 |
| RTT_AND_STREAM_TIMING | PASS | RTT 최대15.499441ms, 요청 간격 약50.091157ms, 사례1.791532초 |
| TIMEOUT_AND_ABORT | 정상 구간 PASS / 장애 주입 NOT_RUN | .2초 초과0, guard fault0; 실제 timeout 발생·감지 지연·소실 중단은 이번 시험에서 발생하지 않음 |
| WORKER_CLEANUP | PASS | core/peer exit0, 소유 Linux 잔존0, 강제정리0; holder STOP LF/exit0 |
| WSL_FINAL_STATE | PASS | Stopped→Running→Stopped; Windows 소유 PID 잔존0, 강제 WSL 종료0 |
| PRESERVATION | PASS | `preservation-check.json`: 운영 소스·과거 원본·V1 불변, 기존 문서 원문 보존 후 누적 |

전송 명령은 모두 `command_is_proposal=true`, `applied=false`, `actuation_enabled=false`다. throttle 양수인 제안 메시지가 있어도 실제 차량에 적용하지 않았다. peer의 비교용 direct 계산은 활성 요청 이전의 참조 계산이며, DDS 제어 계산 소유자는 core 프로세스의 단일 ScenarioCoreBridge다.

## 환경과 프로세스

Ubuntu22.04.5 LTS x86_64, Python3.10.12. 실제 실행은 시스템 `/usr/bin/python3` 사용. rclpy3.3.22, std_msgs4.9.2, rmw_fastrtps_cpp6.2.10, Fast DDS(fastrtps)2.6.12 패키지 조회 성공. 기존 SR venv도 rclpy/필수 프로젝트 import와 RMW 조회에 성공했으나 SR venv에서 ROS Node 실행 또는 CARLA–ROS 통합을 검증한 것은 아니다.

ROS_DOMAIN_ID142, RMW_IMPLEMENTATION=rmw_fastrtps_cpp, ROS_LOCALHOST_ONLY=1은 해당 프로세스에만 설정. 사전 관련 ROS/Python 프로세스 검색 결과는 빈 목록. 실제 graph에는 이번 namespace의 core/peer2개만 확인됐다.

namespace: `/m4_scenario/s_88bbd5956c4e853f4c2e156fa711c3d02ead76345149ab6526707c9dc0495262`.

Core PID405, peer PID406, 환경감독 PID392, Linux holder309(parent308). core/peer/환경진입/holder 모두 exit0. Windows holder23068/runner3888은 독립 최종 조회에서 없음. holder는 `[83,84,79,80,10]`(STOP LF)을 수신하고 OWNER_STOP으로 종료; 실제 유지6.396617초. 실행 시작 및 종료의 WSL 상태는 별도 기록이며 최종 조회는 `wsl --list --verbose`만 사용해 배포판을 다시 기동하지 않았다.

## 시간 측정

| 측정 | 최소 | 평균 | 최대 |
|---|---:|---:|---:|
| 요청 생성→유효 응답 소비 RTT | 9.061560ms | 12.488140ms | 15.499441ms |
| 연속 요청 시작 간격(9개) | 50.085709ms | 50.091157ms | 50.096309ms |
| Core 계산 구간(10개) | 2.462115ms | 3.081611ms | 3.406304ms |
| Core 수신 큐 대기 | 0.229397ms | 0.612991ms | 1.154854ms |

peer의 graph 준비 관측→bidirectional READY10.961202ms, HELLO publish 시작→READY6.342915ms. 이는 같은 peer monotonic 시계의 차이며 프로세스 생성·import·초기 discovery 전체시간은 포함하지 않는다. 사례 감독 소요1.791532초는 40초 상한 이내다. 요청 생성/publish 시작·반환/core receive/계산/reply publish/peer receive/deadline/consume의 원본은 두 timeline 및 result에 보존했다. 서로 다른 프로세스의 monotonic 절댓값을 빼서 편도 전송 지연이라고 주장하지 않았다.

기존 timeout .2초와 guard 주기 .05초 유지. timeout이 없었으므로 감지시각·감지 지연은 값0이 아닌 **NOT_RUN/null**이다. 한 번의 정상10요청으로 실제 장애 주입·전체163표본·장시간 강건성을 검증하지 않았다.

## 기록 한계 및 보존

Windows ProcessStartInfo.WorkingDirectory는 프로젝트 루트, Bootstrap의 절대 root·실행 파일 계약은 PASS다. **Linux `os.getcwd()` 자체의 직접 readback은 기존 진입점이 저장하지 않아 NOT_VERIFIED**다. 이를 확인하려 추가 WSL을 기동하거나 재실행하지 않았다. 절대 실행 파일/argv/출력 폴더/실제 import 경로는 원본으로 확인된다.

소스 수정0, 테스트 재실행0. 재개34의65 PASS와 source SHA를 확인해 기존 검증 상태로 실행했다. `analyze.py`는 완료된 raw의 일치·집계만 확인하는 사후 분석이며 새 DDS 실행이나 차량 동역학 재계산 실험이 아니다. 전체 내부 Controller 상태의 역사적 raw 원문은 없으므로 상태 비교 근거는 직접 재계산이다. 저장 명령·목표는 실제 과거 raw와 대조했다.

V1·과거 V2·재개19 실패·재개28 성공·재개30 체크포인트·재개33 실패 기록 보존. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`, 기존 미커밋 유지, 원격 재검증/commit/push0. 실제 결과·해시·승인 소진·종료는 `assessment.json`, `execution-closed.json`, `preservation-check.json`, `raw-manifest.json` 참조.

## 다음 하나

단일 스모크에서 정상 양방향 통신을 확인했으므로, 다음은 **A 전체163개 저장 입력 시험의 별도 실행 범위와 승인**을 제안한다. 이후 B 실제 관측 간격과 C 장애 주입은 각각 별도 검증으로 다룬다. 이번에는 A/B/C나 CARLA actual로 확대하지 않고 종료한다.
