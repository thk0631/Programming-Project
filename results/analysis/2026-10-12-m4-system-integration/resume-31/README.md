# M4 재개31 — 단일 Scenario 코어·요청 추적·실패제동 오프라인 구현

2026-10-26. **구현 및 오프라인 연결 PASS, 실제 DDS/CARLA 통합 NOT_RUN.** 기본 direct 경로는 그대로다. 신규 경로 이름은 `offline_remote`이며 실제 runtime/launcher에 선택 옵션을 열지 않았다. 실행 승인·실제 Run ID·준비 영수증을 생성하지 않았다.

## 판정

| 항목 | 판정·범위 |
|---|---|
| SCENARIO_BACKEND_OFFLINE | PASS — 실제 기존 ScenarioCoreBridge, 명시적 주입 전송 대역 |
| SINGLE_CORE_STEP | PASS — 저장163요청 각각 observe1·Controller.step1, 코어 핸들 재등록/재진입 거부 |
| REQUEST_REPLY_CORRELATION | PASS — 계약·식별·순서·상태·단일 소비 검증 |
| FAIL_BRAKE_OFFLINE | PASS — 기존 ProposalLoop/ScenarioActuation, 대역 적용과 다음 frame readback 분리 |
| STEADY_WATCHDOG_OFFLINE | PASS — simulation 정지 중 monotonic .2초 초과 감지, 유한 대기 |
| WORKER_LIFECYCLE_OFFLINE | PASS — 소유 핸들/준비/종료코드/timeout/중복 정리 대역 |
| DIRECT_PATH_REGRESSION | PASS — 기존 codec/직접 코어/Weather/제동/종료 관련 검사, 저장163개 재계산 |
| ACTUAL_DDS | NOT_RUN |
| ACTUAL_CARLA_INTEGRATION | NOT_RUN |

최종 **85 PASS / FAIL0 / ERROR0 / SKIP0 / exit0**. 신규43 + 기존 관련42. `tests-03.json/txt`, `fault-evidence-03.json`. 중간72/81 PASS 기록도 보존한다. 전체 프로젝트 회귀는 실행하지 않았다.

## 변경 경계와 호출도

변경 전 `PLAN.md` 및 `before.json`/`before/`에 23개 파일 바이트·SHA256·Git 상태를 저장했다. 시작 HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`, 기존 dirty16개, lock0.

| 실제 파일·클래스/함수 | 역할 |
|---|---|
| 신규 `src/autonomy/adapters/scenario_backend.py`: RequestSequence.claim | Request ID 재사용 및 연속 frame/.05s 순서 검사 |
| 같은 파일: RequestTracker.start/submit/receive/consume/poll/abort/close | 미결1개, 재개30 codec, 응답 검증·단일 소비, monotonic 감시, 영구 중단 |
| 같은 파일: ScenarioCoreEndpoint.start/handle/close | 신선한 기존 ScenarioCoreBridge 한 개만 등록. 요청 claim 후 observe. 재진입 lock, 계산 횟수 기록 |
| 같은 파일: OfflineScenarioBackend.start/observe/poll/abort/close | 명시적 전송/worker 주입, 유한 대기, 상태/ready 전달. 로컬 Controller·CARLA 핸들 없음 |
| 신규 `src/autonomy/adapters/scenario_worker.py`: WorkerHandle, OwnedScenarioWorker.start/check/close | 반환 핸들의 owner token·session·worker ID 확인. 종료 요청/종료코드/timeout을 분리 |
| 수정 `src/autonomy/adapters/scenario_session.py`: ScenarioSession.__init__, ProposalLoop.__init__/step/_begin_stop/close | 기본 direct 유지. offline_remote에서 로컬 코어 생성 금지. 기존 실패제동/다음 SR frame 확인 연결. worker 실패와 센서 정리 분리 |
| 신규 `tests/test_scenario_backend.py` | 실제 코어·기존 안전/명령 경계와 명시적 대역 검사 |

`ScenarioCoreBridge`, `ScenarioActuation`, Controller, codec, runtime/launcher, ROS 기존 Node, WeatherGate, 인지·센서·시나리오 설정은 이번에 수정하지 않았다. 일반 `ThinCore`는 새 경로에서 호출하지 않는다.

```mermaid
flowchart LR
  SR[SR 단일 tick / 기존 센서·인지] --> L[ProposalLoop]
  L -->|기본 direct| D[기존 ScenarioCoreBridge 하나]
  L -->|명시적 offline_remote| P[RequestTracker / Scenario codec]
  P --> W[주입 전송 대역 / 소유 worker 대역]
  W --> C[ScenarioCoreEndpoint / 기존 ScenarioCoreBridge 하나]
  C --> R[검증된 proposal / 단일 consume]
  D --> A[기존 Weather·안전감독 / ScenarioActuation]
  R --> A
  P -->|오류 latch| B[기존 _begin_stop / full brake]
  B --> F[다음 기존 SR frame _finish_stop / readback]
```

direct/remote는 선택 분기이며 동시에 step하지 않는다. World·차량·tick은 SR, 센서·인지 worker는 기존 lease, 계산 Controller는 선택한 ScenarioCoreBridge, 최종 적용은 기존 ScenarioActuation 한 곳이다. 새 remote endpoint에는 actuation API가 없다. 본 검사에서 A/B/F의 CARLA 객체는 대역이다.

## 요청 상태와 실패 처리

| 상태/입력 | 다음 상태·동작 |
|---|---|
| CREATED + worker readiness | RUNNING, 로컬 monotonic 시작 |
| RUNNING + 검증된 새 요청 | WAITING, outstanding1개·ID/frame/simtime 기록 |
| WAITING + 유효 RUNNING 응답 | RECEIVED, 아직 적용 아님 |
| RECEIVED + consume | CONSUMED, 횟수1, pending 해제 |
| 다음 연속 요청 | WAITING. 과거 ID/같은 frame/역행/간격 오류는 거부 |
| 중복 outstanding/중복·소비된 응답/상관관계 오류/ABORTED/잘못된 값 | ABORTED, 정상 반환 없음, 이전 정상명령 재사용 없음 |
| 응답 없음/발행 실패/worker 종료/.2초 초과 | ABORTED → 기존 로컬 안전제동 |
| ABORTED/CLOSED + 늦은 정상 응답 | 거부. 자동 재개/재요청/direct fallback 없음 |

Run/Session/World/Ego/config hash, Request ID, frame/simulation timestamp, source/validity/4 origins/selection은 기존 재개30 codec으로 검사한다. 식별값·hash는 구성 대조 계약이며 암호학적 발신자 인증으로 주장하지 않는다. 비정상 센서 상태를 정상 요청으로 만들지 않는다. 기존 로컬 원본 estimate/selection은 안전감독에도 그대로 전달된다.

잘못된 응답이 코어 계산 뒤 도착한 경우 계산은 이미1회일 수 있지만 consume/apply는0이다. 중복 요청은 코어 계산 **전** 차단한다. 소비 후 늦은 응답은 이미 끝난 과거 적용을 되돌릴 수 없으며, fault를 고정해 다음 정상 적용을 차단한다. 최종 적용 직전 기존 frame/안전/readback 검사를 유지한다.

## 시간 경계와 한계

| 시간 | 기준·처리 |
|---|---|
| sensor freshness/연속성 | 기존 simulation timestamp/frame/.05초, 기준 변경0 |
| RF-DETR inference | 기존 wall2초 유지, 이번 추론0 |
| 요청 발행→응답/소비 | SR측 monotonic, .2초 초과 중단 |
| 정상 입력 stream 생존 | 최근 정상 소비부터 monotonic .2초 초과 중단. heartbeat로 연장하지 않음 |
| 명령 readback | 다음 기존 SR frame. 응답 수신과 별개 |

`poll()`은 `/clock` 또는 tick에 의존하지 않는다. pending 대기는 nonblocking send/receive + 최대5ms bounded wait와202회 상한이다. simulation frame20/time1.0 고정 중 wall **0.20000099999981558초**,41회 wait에서 REPLY_TIMEOUT 확인. 정지한 잘못된 clock 대역도 횟수 상한으로 빠져나온다. 임의 extra tick 없음.

**이는 실제 스케줄링 상한 보장이 아니다.** 주입 hook의 nonblocking/bounded 계약을 실제 DDS 구현에서 검증해야 한다. 실제 ROS steady timer·프로세스·executor 연결은 아직 없다. 기존 일반 ROS Node의 clock 미지정 timer도 이번에 수정하지 않았으므로 새 Scenario 연결에서 재사용하면 안 된다. 센서/추론 대기 동안 별도 steady 감시와 로컬 제동 전달 지연을 다음 단계에서 검증해야 한다. timeout 감지와 실제 차량 제동 완료는 다르다.

재개28 처리간격 최대.234596751초/초과9개는 DDS 지연이 아니다. 같은 간격 주입 시 STREAM_TIMEOUT을 확인했으며 .2초를 완화하지 않았다. 163개 재계산에는 **합성 monotonic .05초**를 사용했다. 실제 지연·처리율 PASS 아님.

## 실패제동·worker 증거

- 개별 검사: duplicate request/reply(소비 전/후), 과거·gap·timestamp, stale/late/timeout, wrong Run/Session/World/Ego/Request ID, malformed/ABORTED/범위 밖 command, 발행 실패/예외, worker 종료, abort/close 후 정상 입력, 재진입 core, 중복 Actuation 적용, 정상 readback 불일치.
- 실제 프로젝트 ProposalLoop/ScenarioActuation 대역 연결: 정상 frame28 이후 no reply 등11가지 오류에서 frame29 full brake 요청, 그때 완료판정 없음; 다음 소유 frame30에서 readback 확인. 정상 재가속 없음. readback 불일치 자체는 NOT_PASSED로 보존.
- 종료 책임: 응답 차단 → 기존 경계 최종제동/종료 → transport 닫기/소유 worker 종료 → 기존 센서 정리. SR Actor/World/Windows 정리는 기존 상위 책임이며 이번 실제 실행0.
- worker 시작1회·readiness·정상 exit0·비영exit·종료timeout·stop/poll/wait 예외·중복 close·타 session/변경된 소유 핸들 보존 확인. 이름 검색/전역 kill/실제 프로세스 생성 코드 없음. 종료 요청 반환만으로 종료 성공 처리하지 않는다.
- worker close의 .2초는 **대역에 명시한 시험값**이며 미래 실제 프로세스 준비/종료 예산을 확정한 것이 아니다.

## 저장163개·v1 보존

`check_saved_evidence.py`는 재개28 원본의 각 EgoEstimate와 producer selection을 읽어 direct 및 remote의 **독립 비교용 코어**에서 실제 재계산한다. 각 경로 내부 코어는 하나이며 저장 명령을 backend 반환값으로 사용하지 않는다.

- 163개 command/target가 직접 경로 및 당시 실제 저장값과 동일. Controller 전체 상태(PI 포함)도 경로 간 동일.
- 각 요청별 observe1, 실제 Controller.step1, consume1을 `saved-evidence-03.json`의 sample/count/event에 기록.
- 새 producer selection82 + 원본 stride 재사용81 구분 보존. 임의 과거 관측 복구0.
- Scenario request/reply163개 무손실, 기존 v1 직렬화329표본 재개30 이전 사본과 바이트 동일.
- `saved-evidence-01.json`의 최초 assertion 실패 보존: 직접 core target의 tuple과 JSON list를 원형 그대로 비교한 검사 오류. `_scenario_plain`으로 표현만 정규화한 뒤02/03 PASS. 코어 계산·codec·평가기준 수정으로 통과시키지 않았다.

검사 명령(프로젝트 루트, Python/일반 파일만 사용):

```powershell
& 'D:\CARLA\client-check\Scripts\python.exe' -X utf8 -B results/analysis/2026-10-12-m4-system-integration/resume-31/run_checks.py
& 'D:\CARLA\client-check\Scripts\python.exe' -X utf8 -B results/analysis/2026-10-12-m4-system-integration/resume-31/check_saved_evidence.py
```

`carla/rclpy/srunner/rfdetr/torch` import를 검사 실행기에서 차단했다. 실제 외부 프로그램·차량 명령 적용은0. 대역의 apply 호출 횟수를 실제 차량 적용으로 보고하지 않는다.

## 보존·다음 하나

`preservation-check.json`: 기존 미커밋16개, V1, 과거 문서 바이트, 재개30 체크포인트970파일 및 evidence802개를 대조한다. 승인된 새 source와 문서 추가 외 변경은 허용하지 않는다. 기존 재개28 실제 PASS/163readback, 재개19 NOT_PASSED, RGB timeout/Unreal 근본원인 OPEN, M4 전체 미완료 유지.

다음 하나는 **실제 DDS 프로세스·통신 환경 및 지연 예산 검증 범위 결정**이다. SR venv/rclpy 호환성, 단일 endpoint 설정/hash 일치, steady timer(.05)와 .2초 감시, 왕복/전체 stream 지연, worker 준비·종료 예산·소유권을 검증할 계획이 필요하다. 먼저 CARLA 없는 DDS 메시지 시험을 별도 승인받아야 한다. 실제 차량 경로 활성화는 그 이후 별도 승인이다.
