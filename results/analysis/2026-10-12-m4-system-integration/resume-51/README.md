# 재개51 — 실제 연결 검토 완료, 최소 오프라인 통합 구현이 다음 작업

2026-10-28. **REVIEW_COMPLETE / LIVE_WIRING_MISSING / actual NOT_RUN.**

CARLA 무가속 통합에는 실제 SR 세션의 DDS peer·원격 코어 생성, TestWorld와 구별되는 실제 소유권 증거, 원래 proposal을 보존하는 제동 적용 허가, 다음 frame readback 및 진단 종료 연결이 남았다. 다음 작업은 이 연결의 **기본 비활성 오프라인 구현**이다. 아직 CARLA 실행 준비 완료가 아니다. 변경 후 필요한 DDS 장애시험과 첫 CARLA 진단의 범위는 [NEXT_TEST_SPEC.md](NEXT_TEST_SPEC.md)에 확정했다.

이번에는 운영 소스·시간정책·실행 분기를 변경하지 않았다. WSL/DDS/CARLA/RPC/SR/센서/추론/차량 명령/UAC/설치/시스템 변경/commit/push/Notion 모두 0회. 실행 승인·Run 영수증도 발급하지 않았다.

## 1. 근거와 판정의 분리

| 근거 | 확인된 범위 | 이번 통합으로 확대할 수 없는 범위 |
|---|---|---|
| `../resume-16/actual-assessment.json` | 기존 제한 BRAKE_ONLY actual | 새 phase 및 DDS 경로 |
| `../resume-26/final-assessment.json` | ClearNoon·센서·World 실제 진단 | 최초 Windows Restore 실패는 그대로 유지 |
| `../resume-26/restore-recovery-01/final-assessment.json` | 별도 승인 Windows 복원 | 원래 Restore가 성공했다는 소급 판정 |
| `../resume-28/final-assessment.json` | 직접 FOLLOW·163 명령 readback·정지·전체 원복 PASS | 그 실행에는 ROS2가 없음 |
| `../resume-49/TEST_SPEC.md` 및 actual | 5사례 실제 DDS phase·대역 World | 제어응답 장애 전부, 실제 API 제동 |
| `../resume-50/assessment.json`, `cycles163.json`, `phase489.json` | DDS+TestWorld 163주기/489 ACK, 기록 간격 지속성 PASS | 실제 센서 생산·RPC·차량 적용·통합 원복 |

재개45의 MISSING을 그대로 재사용하지 않았다. 현재 `PhaseGuard/PhaseContract`, phase DDS ACK, owner tick 허가, 제동 확인 예산, 다음 frame readback, 취소 가능한 인지 대기, 종료 handshake는 **코드 및 대역 연결이 존재**한다. 재개49~50은 일부를 실제 DDS로 실행했다. 남은 것은 실제 runtime 조립·정지 진단 분기와 실제 World 증거의 연결이다.

정적 검사 `review.py` exit 0: 저장 163행의 기존 검사값, frame112727~112889, 489행, 두 drift 정의 관계 및 실행 source manifest 150개 불변을 확인했다. 이는 **5개 정적·저장자료 정합성 검사**이며 신규 동적 안전시험 PASS가 아니다. 함수별 실제 정의 위치는 `source-symbols.json`, 근거 해시는 `review-evidence.json`, 최종 보존 결과는 `preservation.json`에 기록한다.

## 2. 현재 경계표

경로는 프로젝트 루트 기준이다. `src/autonomy/adapters/`를 아래에서 `adapters/`로 줄였다. '현재 근거'는 해당 함수 존재와 연결을 뜻하며 마지막 actual의 소스와 오늘 소스 전체가 동일하다는 뜻은 아니다.

| 경계 | 현재 파일·함수 / 호출자 | 입출력·소유자 | 현재 근거·대역 | 필요한 변경 / 다음 확인 |
|---|---|---|---|---|
| 실제 callback·관측 묶음 | `adapters/scenario_sensors.py:BorrowedSensorLease._localization_callback/_front_callback/read`; `ScenarioProposalLoop.step` | GNSS/IMU/RGB/Radar → 같은 frame 관측; 프로젝트 sensor lease | 직접 경로 CARLA28 PASS; phase50 입력은 저장자료 | 기존 callback 그대로, 실제 lease를 phase 대기에 연결; 원본 source/frame/time·4-origin 검사 |
| 인지 worker | `scenario_detector_process.py:ScenarioDetectorProcess`의 `_exchange/_receive/detect/close`; `FrontPipeline.update` | RGB 파이프 요청 → detection; SR 부모가 별도 인지 프로세스 소유 | 실제 인지28; phase_wait 취소는 오프라인 | 최초 준비와 매 관측의 공통 잔여 예산 전달, timeout 후 결과 폐기; 늦은 pipe 반환 probe |
| EgoEstimate·LeadSelection | `scenario_sensors.py:BorrowedSensorLease.read`, `FrontPipeline.update` | SensorEgoProvider와 기존 RGB/Radar 연결; 센서 생산자 소유 | 직접 actual28, phase50에는 저장값 | 정상 센서 입력 그대로 직렬화; GT는 배치/평가/veto에만 사용 |
| SR phase 소유자 | `scenario_session.py:ScenarioProposalLoop.step`; `scenario_phase.py:PhaseContract.prepare` | 실제 clock·tick receipt → PARK/BEGIN/END; SR main thread | 선택적 오프라인 연결 있음; runtime 미조립 | 실제 session/World/Ego binding과 startup 연결; 새 세션 대역 통합 |
| DDS peer/원격 코어 | `scenario_ros2_node.py:create_scenario_io/assemble_phase_child/load_scenario_dds_core`; `scenario_dds.py:ScenarioDdsPeer/ScenarioDdsCore` | 요청→단일 ScenarioCoreBridge→proposal; core 프로세스 | 실제 DDS49/50, 실제 활성화는 test authority 한정 | 별도 live capability와 core child factory; TestWorld authority 재사용 금지 |
| 요청/응답·ACK | `scenario_backend.py:RequestTracker`, `scenario_dds.py:observe/process_once`, `scenario_phase_dds.py:DdsPhaseLink` | binding/request/frame/clock 검사·소비1회; peer/core 각 owner | 50 실제 DDS, physics 대역 | codec·admission·consume 규칙 유지; 변경 후 지정 Cactual |
| 안전·최종 적용 | `scenario_actuation.py:ScenarioActuation.step/_apply`; loop.record | proposal→veto→API; SR owner만 apply | 직접28 실제. 기존 BRAKE_ONLY는 ready=True 거부 | 명시적 진단 override와 별도 final command; 새 대역에서 양의 throttle0 증명 |
| 정상 tick/readback | `scenario_runtime.py:PacedWorld.tick`; `ScenarioActuation.confirm_previous`; SR `ScenarioManager._tick_scenario` | 적용 반환→SR 기존 tick→다음 tree frame 확인→END | 직접28 및 phase50 TestWorld 각각 PASS | 실제 PacedWorld·boundary 동일 phase, BRAKE_ONLY readback 생략 해소 |
| Abort·제동 tick | `PhaseContract.before_tick/tick_timeout/tick_returned/confirmation`; loop `_begin_stop/_finish_stop` | local Abort부터 .2s, owner 제동 허가1회 | 코드/대역46~50, actual NOT_RUN | 진단 종료도 해당 handshake 연결. RPC 미정 반환시 NOT_VERIFIED; 감시 thread는 tick/apply 금지 |
| 종료·복원 | `ScenarioProposalLoop.close`; runtime `cleanup_manager_once/execute`; lifecycle 복원 | 프로젝트 센서/worker, SR 차량/friction, runtime World, Windows server·설정 | 기존 actual16/26/28. DDS프로세스는49/50별도 | 새 core/IO를 기존 종료에 편입, 원래 순서·전체 신규 Actor 검사 유지 |

## 3. 실제 호출순서와 차단 위치

직접 actual 경로: 공식 SR `_tick_scenario` → tree → `ScenarioController.run_step` → `ScenarioProposalLoop.step` → 실제 센서/인지 → local `ScenarioCoreBridge` → `ScenarioActuation.step/_apply` → **기존 SR** tick → 다음 tree step에서 `confirm_previous` → 다음 관측. 공식 manager의 별도 agent는 `None`이므로 별도 agent.apply 경로를 열지 않는다.

현재 선택적 phase 경로는 사용자 설명의 순서와 조금 다르다. 이전 명령 readback을 먼저 처리하고, `phase.prepare(clock)`가 현재 World 확인과 **PARK ACK를 먼저** 수행한 뒤 `lease.read(..., phase_wait=phase.wait)`가 관측/인지한다. 이후 BEGIN → 제어요청/응답 소비 → 적용 → SR tick → 다음 frame readback → END이다. PREPARE 2초 안에 실제 proof·PARK·센서 대기·추론을 넣는 구조를 유지한다. 인지 완료 후부터 2초를 다시 주지 않는다.

현재 실제 runtime은 `PacedWorld`, `ScenarioActuation`, `ScenarioSession`에 phase를 전달하지 않고 direct backend 기본값을 사용한다. runtime의 `backend` 인자는 **인지 backend**이며 DDS backend가 아니다. 이를 이름만 보고 원격 제어 연결로 해석하면 안 된다.

현재 BRAKE_ONLY는 센서 준비·실제 추론 확인 후 `observe` 이전에 종료한다. `ScenarioSession.__init__`는 phase+brake_only를 거부한다. `ScenarioActuation.step(ready=True)`도 거부하며 `_apply`의 pending/readback 등록과 `confirm_previous`가 BRAKE_ONLY에서 생략된다. 따라서 기존 BRAKE_ONLY를 그대로 실행하면 DDS 통합시험이 되지 않는다.

또한 `PhaseContract.before_apply(normal=True)`는 소비한 원래 command와 적용 command가 같은지 검사한다. 단순히 제동으로 바꾼 뒤 normal=False로 호출하면 정상 APPLIED 전이가 생기지 않아 다음 정상 tick도 허가되지 않는다. **정식 진단용 적용 허가와 상태 전이**가 필요하다. 동일성 검사를 일반적으로 제거하는 수정은 금지한다.

초기화에는 아직 phase 정상 주기가 없다. 공식 `_load_and_wait_for_world`, `_prepare_ego_vehicles`, `CarlaDataProvider.handle_actor_batch`의 준비 tick을 별도 계수해야 한다. 특히 `client.apply_batch_sync(..., do_tick=True)`는 `PacedWorld.tick`를 통과하지 않는다. 'PacedWorld만 감싸면 모든 tick을 추적한다'는 주장은 불가능하다. 공식 소스는 그대로 두고 프로젝트의 client/world 경계에서 초기화용 tick cue까지 기록·제한해야 한다.

## 4. 선택한 실제 프로세스 구조

**SR 안에 peer를 넣고 원격 core만 별도 프로세스로 둔다.** SR↔별도peer IPC를 새로 만들지 않는다. 공식 ROS Bridge는 추가하지 않는다.

| 역할 | 실행 위치·인터프리터 | 생성·감시·종료 책임 |
|---|---|---|
| CARLA | Windows 기존 M4Town02 Launcher | 기존 Windows 서버 감독기, 실제 반환 process tree만 소유 |
| SR + peer Node 1 | Ubuntu, `/home/USER/.venvs/m4-scenario-runner-0916/bin/python` | 상위 runtime 실행기. SR main=phase/World/tick/apply owner |
| 원격 core Node 1 | Ubuntu, `/usr/bin/python3` + 기존 Humble 환경 | SR 부모의 새 제한 child factory + `OwnedScenarioWorker`; Controller 상태 단일 소유 |
| 인지 worker 1 | Ubuntu, `/home/USER/.venvs/m3-perception-rfdetr/bin/python` | 기존 `ScenarioDetectorProcess`; ROS 참여 아님 |
| WSL holder 1 | 기존 STOP LF helper | Windows 감독기, 해당 PID/시작시각만 소유 |

ROS 참여 프로세스는 2개, 장기 Linux 애플리케이션 Python은 **SR/core/인지/holder 총4개**다. ROS 노드는2개이며 각 ROS 프로세스에 IO executor thread1·독립 guard thread1을 둔다. SR owner는 callback 밖에서 응답을 기다린다. core 계산은 core owner의 `process_once`에서만 실행한다. callback은 검증/queue 처리를 하고 반환하며 동기대기·중첩 spin·CARLA 호출을 하지 않는다. 기존 perception reader 및 bounded pipe writer와 DDS 내부 thread는 별도 기록하며 고정2thread로 오인하지 않는다.

50의 SR venv 제한 import 근거는 재사용 가능하지만 현재 전체 SR/CARLA/rclpy 조립 성공은 미검증이다. 다음 승인된 actual preflight에서 실제 argv/cwd/환경/import, 고유 namespace·domain 충돌, 두 endpoint READY, 소유 handle을 확인한다. 실패 시 설치·자동 interpreter 교체·별도 IPC fallback 없이 차단한다. core 설정 해시는 실제 승인 요청속도10km/h와 기존 설정파일을 포함한다. 설정 JSON의 다른 기본 속도를 묵시적으로 사용하지 않는다.

GT Actor identity는 세션 연결·독립 안전감독용이다. 실제 sensor observation을 만들어내는 대체 입력이 아니다. 시험용 `PhaseTestAuthority`, `m4_phase_test_world.API`, 저장 snapshot/Actor112, 재개28 저장 요청은 live factory에서 거부한다. route 로딩 중 만들어지는 미사용 bridge 객체와 실제 Controller.step 소유권을 구분한다. 로컬 참조 Controller를 실시간으로 함께 실행하거나 direct로 자동 fallback하지 않는다.

## 5. 다음 구현의 완료 조건

[IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md)의 파일·함수 범위를 기본 비활성으로 구현한다. 단일 SR owner 대역에서 초기화→readiness→실제경로 형태의 DDS peer→proposal→강제 제동→tick→readback→END 3회→종료 제동→cleanup을 연결한다. IO/API는 대역이며 actual PASS로 표시하지 않는다.

동일성이 필요한 기존 direct/legacy 및 저장163개·v1 329표본, 각 시간경계, 신규 허가·진단 종료 분기만 집중 검증한다. 전체 프로젝트 회귀는 필요 없다. 그 후 [NEXT_TEST_SPEC.md](NEXT_TEST_SPEC.md)의 A 장애시험을 별도 승인으로 수행하고, 통과하면 새로운 CARLA 무가속 1회 승인을 받는다.

**현재 B 기록 기반 DDS 지속성 PASS / 새 실제 센서·CARLA 통합 지속성 NOT_RUN / 새 경로 실제 제동 확인 NOT_RUN / CARLA–ROS2 NOT_RUN / M4 INCOMPLETE.** 재개19 FAIL·28 PASS·50 PASS, timeout 및 Unreal 근본 원인 OPEN을 유지한다.
