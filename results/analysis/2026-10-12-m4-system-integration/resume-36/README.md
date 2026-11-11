# M4 재개36 — 전체163개 A 시험 Phase 1 (2026-10-26)

**아직 실제 Scenario DDS로 전체163개를 전달하지 않았다. Phase 1 오프라인 준비 PASS / Phase 2 새 사용자 승인 대기 / 실제 A DDS NOT_RUN.** 재개35 actual10/10 PASS를 전체 A 성공으로 확대하지 않는다.

## 최소 변경과 기존 계약

| 파일 | 변경 함수/경계 |
|---|---|
| `scripts/check_m4_scenario_dds.py` | `scope_for`의 명시적 `a163` 설정, `load_samples` 전체163/원본 연결·시간 순서 검사, `validate_approval`의 profile별 정확한 범위, `supervise`의 A manifest/순차 기대값, `run_child`의 cwd 기록·매 요청 상태 비교, `verify_results`/`verify_a_trace`/`distribution`의 완결성·분포 집계 |
| `scripts/m4_dds_entry.ps1` | `New-DdsEntryPlan`: 승인에 `test_profile=a163`가 있을 때만 samples_max163 허용. 기본/명시 smoke10은10 유지 |
| `scripts/run_m4_scenario_dds_environment.py` | `main`: `os.getcwd()` 직접 기록과 ROOT 비교, 불일치 시 환경검사 전에 실패 |
| 신규 검사2개 | `tests/test_scenario_dds_a163.py`, `tests/check_m4_a163_entry.ps1` |

`SCOPE` 기본값10, 기존10개 호출과 과거 승인 형식 유지. A는 profile와 scope 모두 일치해야 하며, 10/162개를 A 완료로 처리하지 않는다. 알 수 없는 profile, scope 변경, 이미 사용된 승인 거부. 새 source SHA·새 승인·단일 사용 파일은 기존대로 필수다. **Phase 2 승인 파일/실제 Run/Session/실행 영수증은 이번에 만들지 않았다**. 테스트 fixture는 OFFLINE/TEST ONLY로 표시했다.

기존 성공 Bootstrap/Windows launcher는 변경하지 않았다. 새 실행 경로를 복제하지 않았고 `src/autonomy/` 전체, codec/v1, direct, Controller, 센서/인지/WeatherGate, .2초 watchdog/.05초 감시, 공식SR/XOSC/actuation은 변경0이다.

## 원본 입력 및 기대값

- 재개28 RUNNING 명령 정확히163개, frame112727→112889, simulation time265.16983122751117→273.2698313482106초. 원본 순서 및 약.05초 frame/time 증가 검사.
- CRUISE40개 다음 FOLLOW123개. 전환은 index40/frame112767이며 의미·순서를 유지한다.
- 모든 EgoEstimate에 기존 센서 origin4개. LeadSelection 원본과 command detail의 observation을 대응시켰다. 원래 stride2로 재사용됐던81표본도 원문 그대로 유지하며 새로운 관측을 생성하지 않는다.
- 새 direct 참조 코어를 초기화하고163회 순차 계산해 command/target이 원본과 일치함을 확인했다. 전체 내부 상태의 역사적 raw 필드는 없으므로 **Controller 상태의 기대값은 직접 재계산**이다. 매 요청별 상태를 저장하고 A core가 요청마다 대조한다.
- 재개35 actual 첫10표본의 입력·명령·목표 및 참조 상태와 이번163개 중 첫10개 동일.
- `input-expectations.json`에163개 기대값, 원본 해시, 구간과 순서를 보존했다. 저장 command를 DDS 응답으로 반환하지 않는다. 실제 응답은 기존 `ScenarioCoreEndpoint → ScenarioCoreBridge.observe → Controller.step` 계산으로 생성한다.

## 호출·시간·소유권

다음 새 승인 파일에서만 `test_profile: a163`, `scope.samples_max: 163`을 명시한다. 다른 한도는 WSL1/ROS자식2/세션1/사례40초/재시도0으로 동일하다. `entry_sha256`와 core source manifest를 당시 파일로 새로 묶는다. 과거35 승인/영수증은 쓰지 않는다.

호출 경로:

```text
invoke_m4_scenario_dds.ps1(새 ApprovalPath, OutputDirectory, EntrySession; 기본 Plan)
→ 새 승인 후에만 동일 인자 + ExecuteApproved
→ New-DdsEntryPlan / Assert-DdsEntryArguments
→ 기존 단일 WSL holder
→ wsl --exec /bin/bash --noprofile --norc <고정 Bootstrap>
→ /usr/bin/python3 -u -B run_m4_scenario_dds_environment.py
   --output <새 결과폴더> --approval <새 승인> --entry-session <새 식별자>
→ 실제 argv/getcwd/환경 검사
→ check_m4_scenario_dds.supervise(동일 새 승인)
→ scope_for(a163) / load_samples(163, profile=a163) / 새 manifest·승인 소진
→ 동일 Python으로 --child core, --child peer 각1개(cwd=ROOT)
→ HELLO/READY → 단일 outstanding163회 → 소유 정리 → 기존 STOP LF
```

환경 진입과 각 자식에서 실제 `os.getcwd()`/expected ROOT/비교 결과를 기록한다. PWD 환경변수로 대신하지 않는다. 잘못된 작업 폴더는 자동 cd/우회하지 않고 차단한다.

요청 시작 시각은 peer monotonic, RTT는 제출 시작→유효 응답 consume. `observe`가 응답 소비까지 반환하지 않으므로 다음 요청을 쌓지 않는다. 다음 예정 시각은 `max(직전 시작+.05, 직전 완료)`이며 뒤처져도 catch-up burst/표본 생략/시간 보정 없음. 요청 간격과 RTT를 별도로 기록한다. Core duration은 Core 자신의 시계이며 프로세스간 monotonic 절댓값 차감 없음.

기존 Core 활성 상한20초, 부모 정상관측33초/정리 포함40초는 그대로다. 목표 .05초이면162개 간격은8.1초이나 실제 완료시간은 아직 모른다. .2초 한계·안전 기준을 늘리지 않는다. 요청/응답 누락·timeout·ID/명령/상태 불일치·중복·worker 종료 시 실패 latch 및 소유 정리한다. A의 상태 불일치는 core의 각 실제 계산 직후 감지하며 추가 코어 계산을 계속하지 않는다.

## 로그 완결성과 용량

A 정상 PASS에는163쌍의 publish/receive wire 동일성, binding/ID/frame/time/estimate/selection, proposal 상태, 생성/deadline/검증/consume/계산 이벤트 수가 모두 필요하다. 부분 표본/누락 trace는 FAIL. 실제 timeout이 발생하면 기존 guard의 threshold/deadline/검출시각/지연을 보존한다. timeout 미발생을 감지성능 검증으로 표현하지 않는다.

정상 완료 시 RTT/stream/Core 계산의 평균·p50·p95·p99·최대를 출력한다. percentile은 `(n-1)*p` 위치의 선형보간으로 정의했다. 원본 배열도 유지한다.

163개 명시적 API 대역의13개 로그·manifest는4,244,926bytes(약4.05MiB). 조사 시 Windows 결과 드라이브 여유27,765,166,080bytes. 실제 로그 크기는 환경에 따라 달라진다. 현재 trace는 메모리에 모아 finally에서 저장하는 기존 방식이므로 강제 프로세스 손실 시 일부 로그가 없을 수 있으며 그 경우 전체 A PASS 불가. 새 범용 로깅 체계는 도입하지 않았다.

## 검증

- **Python 고유46 PASS**: tests-01의45(기존39+신규6), tests-04의추가1. 실제 child 함수와 기존 코어를 두 로컬 thread/API 대역으로 연결해163개 완료 및 누락 trace/부분 A 거부 확인. 독립 ROS 프로세스나 DDS 실제 통신이 아니다.
- **PowerShell20 PASS**: 기존 진입14 + A 설정6. `--exec`/23인자/한글·공백/소진 승인/10개 기본값/명시163/잘못된 범위 거부. WSL 호출0.
- 별도 저장검사163개 command/target/전체 direct 상태 일치, step/consume각1, v1 직렬화329표본 바이트 동일 (`saved-evidence-01.json`).
- `os.getcwd()` 정상/불일치 경계는 Windows Python에서 실제 기록을 확인했다. 배포판 식별자를 OFFLINE_TEST로 고정해 환경/ROS 진입 전에 종료한 대역 검사다. 실제 Linux 작업폴더 확인은 Phase2에서 수행한다.
- 최초 추가 감독기 대역 검사 tests-02/03에서 `Child.returncode` 미구현 때문에1FAIL. 실제 운영 코드 오류가 아닌 Popen 대역 누락으로 확인해 대역에 종료코드를 추가했고 tests-04 PASS. 최초 실패·진단 영수증 보존. 전체 기준 완화0.

총 **고유 관련66 PASS**, 실제 WSL/ROS/DDS/CARLA/UAC/추론/설치/시스템변경0. `phase1-assessment.json`, `preservation-check.json`, `diffs/` 참조.

## Phase 2 새 승인 요청 범위

**Ubuntu-22.04 신규기동≤1, 실제 ROS자식2, DDS1세션, 저장정상입력 전체163개, 목표 pacing.05초, 사례40초, 자동재시도0. CARLA 서버/Client/RPC/SR actual/차량 apply_control/UAC/설치/전역설정변경0.** 같은 기동 세션에서 경로·환경 확인→READY→163요청→측정→소유 종료·최종상태 확인. 필수 단계 실패 시 수정·재실행 없이 종료한다.

이 문서와 현재 첨부 지시문은 실제 실행 승인이 아니다. Phase1 PASS를 보고하고 새 승인을 요청한 뒤 이번 작업을 종료한다.

A의 .05초 pacing과 재개28의 실제 lead 검증 시작 간격은 다르다. 과거162개 간격 중 .2초 초과9개/최대.234596751초를 다시 확인했으며 **DDS RTT가 아니다**. B 실제 관측 간격, C 장애 주입, RF-DETR 지연·CARLA 제동시간은 NOT_RUN/별도 승인 범위다.
