## 2026-10-26 — 재개33 Phase 2: 실행 진입점 차단 / 실제 Scenario DDS NOT_RUN

**새 사용자 승인을 받아 WSL을 1회 기동했으나, Linux Python 실행 인자 전달 단계에서 중단됐다. 실제 ROS2 자식·DDS 세션은 시작되지 않았다.** Phase1 PASS를 실제 DDS PASS로 대체하지 않는다.

- 직접 승인: `위 범위의 Phase 2 실행 승인`, question call_1b58862ebf574bbcbbcde80b0294b5b8. 기존 승인 재사용0. Phase1 소스 SHA 동일 확인 후 새 phase2-approval.json 생성.
- 최초 제한 환경의 WSL 상태조회는 E_ACCESSDENIED/exit1. 승인된 접근으로 읽기 조회해 Ubuntu-22.04 Stopped 확인. 이는 기동 실패나 사용자 승인 거부가 아니다. 이후 신규기동 정확히1회, Running 및 foreground 수집 확인.
- Windows 호출 영수증에는 `/bin/bash --noprofile --norc -c ...` 및 올바른 `run_phase2_linux.py` 절대경로가 기록돼 있다. 그러나 Python stderr는 `can't find '__main__' module in '<프로젝트 루트>/'`, 실행 exit1이다. Python이 의도한 파일 대신 디렉터리를 받은 실행 경계 오류는 **CONFIRMED**. wsl.exe/bash -c/ROS setup source/최종 argv 중 어디서 변한 것인지는 **UNKNOWN**이며 이번 재실행·추측 수정 없음.
- `phase2-entered.json`, environment-actual.json, phase2-linux-exit.json, actual-01/manifest.json 없음. **현재 rclpy·SR venv import 확인 NOT_RUN, ROS 참여자식0, DDS0세션, 정상요청0, RTT/stream간격 미측정**. 정상 두 자식 스모크·.2초 actual 검증 전 경계다. 설치 결함 또는 DDS 성능 FAIL로 판정하지 않는다.
- 소유 Windows holder24428 / 환경진입 wsl runner25816. Linux holder316(parent315), STOP의 실제 수신bytes `[83,84,79,80,10]`, OWNER_STOP/exit0/유지0.630715842초. 환경 runner exit1. 최종 독립 조회에서 Ubuntu Stopped, Windows 소유 PID 잔존0. 강제 WSL 종료·타소유 종료0.
- 신규 WSL1회 예산을 사용했으므로 **승인을 종료**했다. phase2-approval.json.used.json에 실제 Run/binding 미생성 및 사전 진입 실패를 명시해 재사용 차단. 재시도0, A/B/C 확대0. CARLA/Client/RPC/ScenarioRunner/추론/차량명령/UAC/설치/시스템설정/commit/push/Notion0.

Phase2에서 추가한 것은 `resume-33/run_phase2.ps1`, `run_phase2_linux.py`, `phase2_probe.py` 실행·검사 보조 파일과 원본 기록이다. 운영 Controller/Adapter/모델/평가기준 수정0. PowerShell AST·Python3.10 구문 및 승인/소스 검사 PASS였지만 **Windows→WSL 실제 argv 전달까지 검증한 것은 아니었다**.

근거: `phase2-invocation.json`, `phase2-stderr.txt`, `phase2-windows-exit.json`, `wsl-01/linux-network.json`, `wsl-01/stop-request.json`, `wsl-01/linux-exit.json`, `wsl-state-final.json`, `windows-owned-processes-final.json`, `phase2-assessment.json`, `phase2-preservation.json`. 과거 Phase1/실패/원본은 아래 또는 기존 파일에 보존한다.

다음 하나: **Windows→WSL→bash/Python 인자 전달 경계의 최소 수정과 비-DDS 검증 계획 확정**. 예를 들어 중첩 `bash -c` 대신 고정 entry shell 파일에서 입력 경로를 source 전에 보존·검증하는 방안을 검토한다. 이것은 미구현 제안이며 원인 확정이나 새 실행 승인이 아니다. 추가 WSL/DDS 실행은 별도 승인 이후만 가능하다. 실제 smoke PASS 전 A/B/C 확대 제안·실행 없음. 재개28 직접FOLLOW PASS/163readback, 재개19 NOT_PASSED, M4미완료 유지.

---

# M4 재개33 — Scenario DDS 감독기 Phase 1

2026-10-26. **Phase 1 오프라인 PASS / Phase 2 새 승인 대기 / 실제 Scenario DDS NOT_RUN.**

실제 스모크 시험은 아직 수행하지 않았다. 현재 경계는 **PHASE2_USER_APPROVAL_REQUIRED**이며 WSL/ROS 환경 실패를 관측한 것은 아니다. 현재 WSL·SR venv 가용성은 새 승인 후 확인한다.

## 실제 변경

- 신규 `scripts/check_m4_scenario_dds.py`: 신규 binding·source manifest·단일 사용 승인, 두 자식 소유 감독기, 실제 요청/reply 채널 준비 handshake, 단일 코어/소비 대조, requester RTT·stream 간격, 소유 종료·원본 보존.
- 기존 `src/autonomy/adapters/scenario_dds.py`: 기본 None인 optional startup hook, 선택적 memory trace, timeout deadline 기록만 추가. default direct/ScenarioSession/ScenarioCoreBridge/Controller/codec/sensor/Weather/실제 actuation 경로 수정0.
- 신규 `tests/test_scenario_dds_smoke.py`. 시험 입력은 재개28 처음10개 연속 정상 기록. 원본 frame112727부터112736까지, World17474855519469859596/Ego112는 저장자료 식별일 뿐 실제 Actor가 아니다.

## 검사 결과

| 기록 | 실제 범위 | 결과 |
|---|---|---|
| tests-01 | 신규12 + 기존 DDS24 | 36 PASS, exit0 |
| tests-02 | 승인 단일 사용 포함 신규13 | 13 PASS, exit0 |
| tests-03 | child 진입점/graph 포함 신규15 | 14 PASS / 1 FAIL, exit1 |
| tests-04 | 로그 오류 수정 후 신규15 | 15 PASS, exit0 |
| tests-05 | core/worker 종료 평가 보완 후 신규15 | 15 PASS, exit0 |
| saved-evidence-01 | 기존163입력 API대역 재계산 / v1 직렬화 | command/target/Controller상태163일치, step/consume각1, v1 329바이트 동일, exit0 |

고유 관련 검사 **기존24 + 최종신규15 = 39 PASS**이며 한 번에39개 실행했다고 표현하지 않는다. 전체 프로젝트 회귀가 아니다. tests-03의 원인은 timeline 출력 시 `role`을 기본 필드와 event 양쪽에서 중복 지정한 TypeError였다. 출력 dictionary 병합으로 수정했고 최초 실패 로그를 그대로 보존했다. Controller/timeout/평가기준 변경 없음.

child 실제 진입점 검사는 명시적 rclpy API 대역과 같은 프로세스 내 Python thread2개를 사용한다. 10개 입력·handshake·정상 계산·정지 요청·종료 영수증·결과 평가까지 통과했지만 **실제 프로세스 DDS 왕복/성능 PASS가 아니다**. 부모 Popen/종료 검사는 프로세스 대역이다. 실제 ROS child0, WSL0.

## 준비와 미검증

- READY는 초기화 파일이 아니라 정확한 두 endpoint graph + 세션에 묶인 HELLO/READY 왕복으로 판정한다. 준비 시간과 .2초 활성 감시 분리. timeout의 감지 지연 별도 기록.
- 부모만 실제 자식 생성·강제종료를 소유하고 peer는 해당 세션의 graceful stop 요청만 한다. 중복/타세션 영수증 거부, 승인 파일 재사용 거부, 기본 호출은 실행하지 않음.
- 실제 Python 우선 후보 `/usr/bin/python3`, ROS `/opt/ros/humble/setup.bash`. SR venv와 시스템 Python을 새 승인 후 읽기 위주로 확인한다. 현재 버전/import를 과거 기록으로 대체하지 않는다.
- 새 승인 상한: WSL 신규기동1, ROS 자식2, DDS1세션, 저장 정상요청≤10, 40초, 재시도0. `PLAN.md`에 정확한 환경·소유권·실행·정리계획 기록. 설치/UAC/전역설정/CARLA0.
- 실제 지연·DDS discovery·프로세스 exit·WSL 종료는 아직 NOT_RUN. CARLA의 실제 DDS 제어 선택은 여전히 차단돼 있다. 이 스모크가 통과해도 CARLA–ROS2 통합 PASS나 .2초 내 실차 제동 보장이 아니다.

## 보존

`before.json`에 HEAD/기존미커밋23경로와415파일의 SHA/크기를 저장했다. 선택한 수정 전 문서는 `before/`에 보존. `preservation-check.json`과 `diffs/`에 현재 변경을 분리한다. V1과 과거 V2 원문, 재개28 실제·재개32 근거, 기존 작업을 삭제/소급 수정하지 않는다. 재개30 전체 체크포인트 재복사0.

재개19 NOT_PASSED / 재개28 직접FOLLOW PASS·163 readback / 과거 timeout·Unreal OPEN / M4전체미완료 유지. Git HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13, commit/push/Notion0.

다음 단계는 사용자의 **새 Phase 2 승인**이다. 승인되기 전 실제 승인 JSON·실제 Run ID·실행 영수증은 생성하지 않는다(offline fixture의 IDs/승인 대역과 구분). 이번 스모크 외 추가 사례를 자동 실행하지 않는다.
