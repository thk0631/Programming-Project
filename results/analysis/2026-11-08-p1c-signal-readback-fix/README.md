# P1C 신호 적용·원복 readback 최소 보완 — 2026-11-08

**P1C_SIGNAL_ENVIRONMENT_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN**

적용 직후 cached snapshot을 성공/실패로 판정하던 순서를 수정했다. 다만 CARLA 0.9.16의 `TrafficLight.freeze()`가 그룹 전용 동결 API가 아니라는 추가 결손을 확인했으므로, 현재판을 실제시험 준비 완료로 표시하지 않는다. 차량·CARLA/RPC·WSL·ROS2/DDS·인지·UAC 실행, 실제 신호 조작, 새 Run/승인, Git 변경 및 ZIP 생성은 모두 0회다.

## 확인된 원인과 한계

- **CONFIRMED(공식 API 소스):** `get_state`, `is_frozen`, 신호 시간 getter는 마지막 ActorSnapshot을 읽는다. setter 반환이 새 관측 반영을 보장하지 않는다. 기존 운영 코드는 `freeze/set_state` 직후 같은 snapshot을 비교했다.
- **CONFIRMED(공식 API 소스):** `TrafficLight.freeze`가 `FreezeAllTrafficLights`를 호출한다. 기존 그룹 8·9·10만 소유한 것으로 전역 동결을 실행하면 변경 범위와 복원 책임이 일치하지 않는다. 이번 수정은 이 호출을 제거했다. 설치된 바이너리의 실제 전역 부작용을 새로 실행·측정한 것은 아니다.
- **UNKNOWN(과거 actual):** 실패 당시 field/expected/observed/frame이 없으므로 실제 최초 불일치의 세부 원인은 미확정이다. 6.229ms는 SETUP 지연이며 제어주기 성능이 아니다.
- 변경 전 클래스를 지연 snapshot 대역에서 실행해 `P1C_RED_APPLY_READBACK`과 복원 `READBACK_MISMATCH` 3건을 재현했다. 이는 가능한 발생 경로의 오프라인 재현이며 과거 actual 원인 확정은 아니다. [재현](before-reproduction.json).

근거: [CARLA 0.9.16 TrafficLight.cpp](https://github.com/carla-simulator/carla/blob/0.9.16/LibCarla/source/carla/client/TrafficLight.cpp), 로컬 공식 `results/dependencies/scenario_runner-v0.9.16/scenario_runner.py`의 `_load_and_wait_for_world`·`_cleanup`. 공식 SR 파일은 수정하지 않았다.

## 실제 수정 파일·호출 순서

| 파일·함수 | 이번 변경 |
|---|---|
| `src/autonomy/adapters/scenario_signal_trial.py:SignalEnvironment` | 초기 actor별 state/frozen/red/yellow/green 값과 원래 enum 핸들 보존. 설정 요청·반환·새 snapshot 확인 분리. actor/group/World 식별, coherent frame 및 유한 시간값 검사. 요청 순번·필드별 기대/관측·frame/simulation time 기록. |
| 같은 파일 `arm/confirm_red/require_red_ready` | 기존 SR 초기 tick **전** RED 요청 → 기존 초기 tick **후** 새 frame의 정확한 RED 확인 → Ego 생성 허용. 갱신 없음은 `P1C_RED_NOT_VERIFIED`; fresh 불일치는 별도 readback 실패다. |
| 같은 파일 `release/confirm_green`, `SignalTrialActuation.step/confirm_previous` | RED 정지 1초 뒤 GREEN 요청. 요청 프레임에서는 기존 제동 주기를 유지하고 양의 적용 금지. 다음 기존 SR frame에서 GREEN readback 확인. 원격 코어의 실제 RGB fresh GREEN2 조건은 그대로다. |
| 같은 파일 `close/confirm_restore` | 원복 요청은 한 번, 새 관측 확인은 한 번. 반복 close는 재설정하지 않는다. 초기 state·시간 설정을 복원하고 frozen은 원래 값과 일치해야 한다. 부분 불일치·stale·예외는 `RESTORE_NOT_VERIFIED`. |
| `src/autonomy/adapters/scenario_runtime.py:runner_type` | P1C 선택 경로만 초기 SR tick 앞뒤에 환경 요청/확인 연결. `_prepare_ego_vehicles`의 base spawn 전에 RED 필수 확인. P1A/P1E 선택 경로는 기존대로 유지. |
| 같은 파일 `execute` finally | 기존 SR/프로젝트 정리 → 신호 원복 요청 → 기존 World 복원/독립 읽기 → 신호 최종 읽기. 알려진 native timeout/서버 불능 뒤에는 추가 신호 호출을 하지 않고 원복 미검증 유지. |
| `tests/test_scenario_signal_live_entry.py` | 지연 snapshot·실제 공식 SR 초기 함수·실제 execute finally 경계를 사용한 국소 대역 검사. 기존 즉시 setter 반영 대역을 수정. |

신규 tick/wait_for_tick/sleep/스레드/재시도는 추가하지 않았다. 원복 시 기존 SR cleanup이 sync 소유권을 해제하고 기존 World 복원 경로가 진행한 뒤 읽는다. 이때도 실제로 새 frame이 없다면 실패하며, 새 tick으로 성공을 유도하지 않는다. elapsed phase timer는 자연 진행값이라 초기값 복원 PASS 대상으로 삼지 않는다. 저장한 red/yellow/green **설정 시간**·state·frozen은 정확히 비교한다.

## 집중 검증

**고유 14 PASS**, 유효 검사 실행 23회(수정 영향 재확인 중복 9회). 전체 과거 11/16개, P0 전체, 163 재생, 실제 DDS를 반복하지 않았다.

- 새 snapshot에서만 RED 확인, stale에서는 성공/적용 실패를 단정하지 않음.
- state/frozen/timing 불일치 및 actor/group/World/시간 오류 차단, 미확인 RED에서 Ego spawn·제어 진입 0.
- 이미 동결된 그룹의 원래 actor별 상태 복원, 한 actor만 실패·갱신 없음·setter 예외의 원복 실패 유지, 중복 원복 없음.
- 동결되지 않은 그룹에서 **전역 freeze 호출·변경 0**으로 차단.
- 실제 공식 SR 초기 함수를 CARLA 대역으로 실행: 기존 소유 tick 정확히 1회, RED 요청→tick→fresh readback 순서 확인.
- 실제 runtime finally의 원복 요청→World 복원→신호 readback 순서를 대역으로 확인. World 복원 성공과 신호 stale 실패를 구분하고 서버 불능 뒤 추가 신호 조회를 금지.
- GREEN 대기 중 제동 주기는 유지, 양의 적용은 차단. 기존 원격 core의 RED→GREEN1→GREEN2·요청당 step 1회 및 기존 P1A/P1E runtime 선택 경계 확인.

첫 명령에 P1E 클래스 이름을 잘못 지정한 loader ERROR 1건은 [test-run-01.log](test-run-01.log)에 보존했다(운영 코드 실패 아님). 올바른 P1E 관련 검사만 별도로 통과했다. 집계 스크립트의 encoding 오타도 [metadata-error-01.txt](metadata-error-01.txt)에 보존했으며 이를 이유로 기능 검사를 재실행하지 않았다. [전체 검사 집계](test-summary.json).

## 보존 및 남은 단일 작업

현재 미커밋판에서 운영 **2파일·관련 검사 1파일만** 수정했다. [변경 전](before/) / [이번 변경만의 diff](implementation.diff) / [해시·보존](preservation.json). 과거 actual의 운영 manifest 337개 중 335개 바이트 동일, 2개가 이번 수정이다. P0 및 phase runtime 파일은 변경 전 해시와 동일하며 .2초 제어/.2초 Abort/.05초 guard·RGB/DDS/Controller/PI를 바꾸지 않았다. 과거 actual 원본 392개 전수 해시 일치. Git HEAD/branch/index 유지, 기존 미커밋 작업 보존.

**남은 핵심 결손:** 과거 그룹의 초기 frozen은 모두 false였다. 현행 안전 차단 `P1C_GROUP_FREEZE_NOT_SUPPORTED` 때문에 그 상태에서는 신호를 변경하거나 차량을 생성하지 않는다. 이미 동결된 그룹에 대한 대역 PASS를 현재 실제 환경의 RED 고정 준비 PASS로 확대하지 않는다. 기존 그룹 범위 안에서 지속 RED를 보장하는 방법을 확정해야 한다. 전역 동결이 필요하다면 별도 명시적 범위와 전체 대상의 보존·복원 책임을 먼저 정해야 하며, 이번에는 이를 구현하거나 승인받지 않았다.

다음 단일 작업은 **P1C 신호 고정의 실제 API 범위와 소유권 해결**이다. 이후 새 Run·새 승인에서 RED 적용/초기 상태 복원의 실제 새-frame readback을 확인해야 한다. 현재는 새 실제시험 준비물을 만들지 않았다.

과거 [P1C 실제 실패](../2026-10-12-m4-system-integration/p1c-live-01/README.md)의 `P1C_ACTUAL_ENVIRONMENT_BLOCKED`·신호 복원 FAIL은 그대로다. P1A/P1E 과거 실제 성공, P1A20 정속 유지 미달, P1D 실제 미완료, R85 보류, native tick 원인 UNKNOWN·비상 Abort 실제 미검증, M4 전체 INCOMPLETE를 유지한다.
