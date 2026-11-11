# M4 재개47 — 제동 명령 확인 예산·종료 연결

**제동 확인용 0.2초를 정의하고 기존 SR owner의 단일 tick/readback과 성공·미확인 종료 경계까지 오프라인 연결했다. `OFFLINE_BRAKE_CONFIRMATION_CONNECTED`.** 실제 제동·phase DDS·CARLA 통합은 NOT_RUN이다. 재개46 PARTIAL과 과거 실제 결과는 변경하지 않았다.

## 재부팅 후 확인

- 개발 PC에서 확인한 날짜는 2026-10-28 KST다. 정확한 시작/완료 시각은 `restart-check.json`, `assessment.json`에 각각 기록했다.
- 실제 루트는 `C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex`. main, HEAD `987261d0b15b31b66ab7511c5124231ab39844e8`. staged 변경 없음, 기존 unstaged/untracked 보존. index.lock 없음.
- 재개46 최종 manifest의 소스·검사 11개 해시 전부 일치, `new-13-evidence.json` 정상163개 존재. 로컬 V2 최상단은 재개46. `before.json`의 430개 해시와 `before/`에 이번 시작 상태를 보존했다.
- Windows `D:/CARLA/client-check/Scripts/python.exe`, Python 3.12.14 사용. CARLA/ROS import가 필요한 실제 실행 및 WSL/네트워크 조사를 하지 않았다. 과거 PID·ACK·기한·영수증을 재사용하지 않았다. 테스트의 offline46 문자열과 저장 World ID는 외부 대역의 식별자이며 새 actual 승인/실행 근거가 아니다.

## 예산과 실제 연결

`BRAKE_CONFIRMATION_BUDGET_S = 0.2`는 **이번 승인으로 정한 비활성 계약의 신규 설계값**이다. 과거 실측 상한·차량 정지시간이 아니다. 정상 PREPARE 2초, BEGIN 이전부터 END ACK까지 고정 0.2초, 기본 direct/legacy 계약은 유지한다.

`PhaseGuard._trip`의 같은 짧은 잠금에서 **최초 SR 측 로컬 Abort 확정 시각**을 한 번 저장하고 `deadline = abort_s + 0.2`로 고정한다. owner 처리 지연·대기 취소·제동 API·확인 tick·readback이 모두 포함된다. 중복 Abort/함수/ACK/RPC 반환/cleanup으로 연장하지 않는다. `now > deadline`에서 만료한다. 이미 반환된 readback의 정확한 deadline 동시는 허용하지만, CARLA에 새 tick을 보낼 남은 시간이 1ms 미만이면 별도 API 표현 한계로 차단한다.

| 사건 | 실제 함수·권한 | 결과 |
|---|---|---|
| 로컬 Abort | `PhaseGuard._trip → PhaseContract.abort_locked` | Run/Session/World/Ego, epoch, request, 원래 frame, local anchor를 묶음. 정상 proposal/ACK 권한 폐기, guard 영구 latch |
| owner 복귀 | `ProposalLoop.step/_begin_stop` | 기존 owner가 full brake. worker/ROS 준비를 다시 기다리지 않음 |
| 명령 요청·반환 | `ScenarioActuation.emergency_stop/_apply`, phase before/after_apply | 기존 steer/flag 정책 유지. API 진입/반환/불명 상태 구분. 같은 사건의 재요청 금지 |
| 확인 tick 허가 | `PacedWorld.tick → before_tick/tick_timeout/tick_call_start` | 현재 명령 frame/바인딩/예산 검사. BRAKE 허가 최대1개, 기존 SR tick 호출만 사용 |
| 반환·readback | `tick_returned → confirm_previous → PhaseContract.readback` | 정확히 다음 frame와 simulation +0.05, throttle0/brake1·steer·flags 확인. 이전 cache는 불허 |
| 종료 | `ProposalLoop._finish_stop/_phase_complete → FollowTermination.complete` | 확인 성공 또는 NOT_VERIFIED를 기록하고 기존 SR stop callback 1회 |
| 정리 | `ProposalLoop.close` 및 기존 SR/상위 cleanup | 확인 판정·센서/worker 정리·native 진행 상태를 별도 기록. close 재호출은 기존 결과 반환 |

상태는 `WAIT_BRAKE → APPLY_IN_FLIGHT → BRAKE_APPLIED → TICK_IN_FLIGHT → READBACK → CONFIRMED`, 어느 실패든 `NOT_VERIFIED`로 고정된다. 정상 제어로 돌아가지 않는다. 정상 tick이 이미 진행 중이면 중첩 제동/tick을 거부한다. 그 정상 tick의 반환·frame가 확정되면 `ABORT_RETURNED`로 SR tree에 돌아가 **별도의** 제동 요청/확인 tick을 할 수 있다. 정상 tick을 BRAKE receipt로 바꾸지 않는다. 진행 여부가 불명확하면 marker를 보존하고 재시도하지 않는다.

이미 같은 중단의 readback이 확인됐다면 기존 결과를 사용한다. 이후 평가/cleanup 오류가 생겨도 확인 사실을 지우지 않으며 전체 결과는 실패를 유지한다. 예산이 만료됐을 때는 추가 정상 명령·확인 tick·재허가 없이 stop/cleanup으로 연결한다. 확인 실패 시에도 cleanup의 기존 별도 예산은 유지된다.

## 변경 범위

| 파일 | 변경 함수 |
|---|---|
| `src/autonomy/adapters/scenario_phase.py` | `PhaseGuard._trip/start`, `PhaseContract.abort_locked`, 확인/만료/단일 허가, apply/tick/readback/close 연결 |
| `src/autonomy/adapters/scenario_session.py` | `_begin_stop`, `_phase_complete`, `_phase_tick_failed`, `_finish_stop`, `step`, `close` |
| `src/autonomy/adapters/scenario_actuation.py` | `_apply`, `confirm_previous`, `emergency_stop` |
| `src/autonomy/adapters/scenario_runtime.py` | `PacedWorld.tick` — 기존 SR 호출 안에서만 허가·잔여 timeout·반환/실패 전달 |
| `tests/test_scenario_phase.py` | 외부 tick 대역의 seconds 지원, 승인된 제동 확인 경로와 알려진 정상 tick 반환에 맞춘 기존 검사. 변경 전 원문 별도 보존 |
| `tests/test_scenario_brake_confirmation.py` | 신규 집중36개 |

정확한 시작 대비 diff와 함수 위치: `implementation.diff`, `source-index.json`. Controller/Behavior/모델/codec/v1/기본 direct·legacy/공식 SR/XOSC/실행 설정 변경 없음. 실제 phase 선택 차단 유지.

## 검증

**고유234 PASS = 신규36 + 기존/관련198.** `test_scenario_resume18`이 수입하는 Actuation 검사와 반복 실행은 중복 집계하지 않았다. 선택 실행별 수와 중복 수는 `test-summary.json`. 과거270개를 전부 반복하거나 이번 숫자로 소급 변경하지 않았다. 최종 FAIL/ERROR/SKIP0. Windows 로컬 unittest, 프로젝트 안의 격리 임시폴더만 사용했다.

- 실제 기존 Session/Actuation/PacedWorld/Termination 호출로 Abort→full brake→확인 tick1회→다음 frame readback→stop→cleanup 검증. 외부 World/ROS/worker·시계·독립 GT 평가 입력만 대역이다.
- 최초 anchor/지연/재진입·정확한 경계 전·동일·후, apply/tick/readback 중 만료, 늦은 반환·cache·값/flag 불일치, 다른 World/Ego/Session/epoch, 진행 중 정상/제동 tick·명령 RPC, 소유 worker 사망, sensor wait 취소, 자동재개 차단 확인.
- 기존 guard **한 개의 감시 thread**가 Abort 후에도 동일 0.05초 주기로 회복 기한을 관측한다. monitor는 상태만 기록하고 tick/apply/manager stop/cleanup을 호출하지 않는다. owner와 ROS clock이 멈춘 대역에서 만료 검출. 실제 OS 스케줄링 최악시간 보장은 아니다.
- 제동 readback 성공과 cleanup 실패, 확인 실패와 cleanup 성공, CORE_CALL_STILL_RUNNING/NOT_CLOSED를 구분한다. 대역 속도 **1m/s**가 남아도 명령 확인만 CONFIRMED, 정상 FOLLOW는 NOT_PASSED이다.
- 정상163주기 command·target=저장 원본, Controller 상태=direct 재계산. 적용/tick/readback163, step/consume 각각1회. 원본162간격·stride2 재사용81 유지. request14ms/apply1ms/tick5ms·ACK/readback0은 합성 가정이며 actual 성능이 아니다.
- `saved-regression.json`: v1 329표본 바이트 동일. `legacy-B-comparison.json`: 기존 정책+원본 간격+합성14ms는56개 후 STREAM_TIMEOUT 유지.
- 최초 `phase-01`은 이전의 예산미정 기대값2개와 seconds 미지원 대역1개 오류를 보존했다. `combined-02`의 deadline 동일 tick 가정은 기존 SteadyDouble.advance(0)가 최소1µs 진행하는 이유로 실패했다. 시계를 성공하도록 고치지 않았다. 별도로 공식 CARLA의 0ms→전역 timeout 대체를 확인해 해당 신규 tick을 차단하고, deadline 동일 **기존 readback** 허용 검사와 구분했다. 원본 로그는 삭제하지 않았다.

## native API·감독기의 보장과 한계

- CARLA 0.9.16 `Vehicle::ApplyControl`은 변경된 control을 전달하며, 내부 `Client::ApplyControlToVehicle`는 비동기 전송을 사용한다. API 반환만으로 서버 적용을 확인하지 않는다. `GetControl`은 마지막 episode ActorSnapshot의 값이다. [Vehicle.cpp](https://github.com/carla-simulator/carla/blob/0.9.16/LibCarla/source/carla/client/Vehicle.cpp), [Client.cpp](https://github.com/carla-simulator/carla/blob/0.9.16/LibCarla/source/carla/client/detail/Client.cpp).
- `Simulator::Tick`은 navigation 처리→동기 `SendTickCue`→frame 동기화 순서다. per-call seconds는 앞선 cue RPC 전체를 취소하지 않으며 성공 동기화 안에 TrafficManager 호출도 존재한다. frame 대기는 내부 system_clock을 쓰므로 프로젝트 monotonic deadline과 동일한 시계가 아니다. [Simulator.cpp](https://github.com/carla-simulator/carla/blob/0.9.16/LibCarla/source/carla/client/detail/Simulator.cpp).
- `World::Tick`은 정수 milliseconds가0인 인자를 전역 networking timeout으로 바꾼다. 새 경로는 남은 예산과 호출 인자의 더 작은 값만 전달하고 1ms 미만은 `NOT_VERIFIED_NATIVE_TIMEOUT_RESOLUTION`으로 차단한다. 공유 client의10초 설정은 변경하지 않았다. [World.cpp](https://github.com/carla-simulator/carla/blob/0.9.16/LibCarla/source/carla/client/World.cpp), [Python API](https://carla.readthedocs.io/en/0.9.16/python_api/#carlaworld).
- 소유권 확인의 get_settings 등도 native 호출이다. 알려진 만료는 새 호출 전 차단하고, 호출 중 만료는 guard evidence와 늦은 반환을 분리한다. 이미 진행 중인 RPC/async send/디스크 IO/GIL 점유를 물리적으로 취소하거나 정확히0.2초 안에 owner가 반환한다고 보장하지 않는다. 새로운 daemon RPC worker 또는 tick owner는 없다.
- 기존 종료 예산: `scenario_worker.py`의 명시적 close_timeout(기존 DDS 도구3초), guard join0.2초, ROS IO join1초/executor shutdown0.2초, 인지 worker wait3초. 해당 종료 결과 NOT_CLOSED/EXIT_TIMEOUT을 그대로 보존한다. 실제 SR 상위 `invoke_m4_scenario_session.ps1`은 runtime 600초 감시(5초 polling), 소유 WSL SIGINT 후20초 대기, server supervisor60초 등을 사용한다. 일부 보조 경계는 무기한 WaitForExit이므로 **전체 OS 정리 최악시간 증명은 아니다**. 이번 비활성 phase 경로에 actual 감독기가 새로 연결됐다고 하지 않는다.
- 원격 최초 장애 시각은 원격 guard evidence, 수신/worker 관측은 해당 로컬 IO, 회복 anchor는 SR local Abort로 구분한다. 원격 발생시각이 없는 사건은 UNKNOWN이다. 두 monotonic 절댓값을 빼지 않으며 이0.2초를 원격 장애 발생부터의 총 반응시간으로 해석하지 않는다.

## 보존·다음 조건

`preservation-check.json`에 HEAD·기존 modified/untracked·V1 SHA/바이트·과거 문서 본문·원본 증거 대조를 기록했다. V1과 과거 실제 원본, 재개46 PARTIAL은 유지한다. 새 결과는 V2/M4 보고서/STATUS/NEXT 상단, 개발일지·결정문 끝에 추가한다.

**실제 제동 확인 NOT_RUN / ACTUAL_PHASE_PROTOCOL NOT_RUN / B actual OPEN / CARLA–ROS2 NOT_RUN / M4 INCOMPLETE.** WSL/DDS/CARLA/추론/UAC/시스템변경/commit/push/Notion0. 새 actual Run/승인 영수증 생성0.

다음 하나: **별도 지시로 phase 메시지·ACK의 실제 DDS 전송 경계를 기본 비활성 상태에서 준비**한다. 현재 OfflinePhaseLink는 대역이며 actual factory는 계속 차단한다. 이후 새 승인 DDS 단계/선정 장애 검증, 그 다음 별도 CARLA 무가속 단일 tick/readback 검증이 필요하다. 실제 RPC 지연·소유권·정리 검증 전 정상 FOLLOW나 전체 통합 PASS로 확대하지 않는다.
