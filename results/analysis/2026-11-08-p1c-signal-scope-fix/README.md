# P1C 자연 신호 주기 연결 — 2026-11-08

**P1C_SIGNAL_ENVIRONMENT_OFFLINE_READY / ACTUAL_NOT_RUN**

A안 `NATURAL_CYCLE_READ_ONLY_V1`을 기존 P1C opt-in 프로필에 연결했다. 실제 환경 준비 완료나 주행 PASS가 아니라, 조건부 실행 경로의 오프라인 연결 완료다. 신호 setter·freeze·reset_group 호출은 없고, 정상 GREEN 입력은 계속 실제 RGB fresh 2프레임만 사용한다.

## 선택 근거와 시간 조건

공식 [TrafficLightGroup](https://github.com/carla-simulator/carla/blob/0.9.16/Unreal/CarlaUE4/Plugins/Carla/Source/Carla/Traffic/TrafficLightGroup.cpp)은 현재 controller 종료 후 다음 controller로 순환한다. [TrafficLightController](https://github.com/carla-simulator/carla/blob/0.9.16/Unreal/CarlaUE4/Plugins/Carla/Source/Carla/Traffic/TrafficLightController.cpp)는 단계 종료 시 elapsed를 0으로 되돌린다. [기본 단계](https://github.com/carla-simulator/carla/blob/0.9.16/Unreal/CarlaUE4/Plugins/Carla/Source/Carla/Traffic/TrafficLightController.h)는 GREEN→YELLOW→RED다. 따라서 아래 조건에서만 자연 적색 구간의 보수적 범위를 계산한다. `get_pole_index`/OpenDRIVE sequence를 실제 순환 순서로 가정하지 않는다.

- 실제 그룹 결속과 동일 World를 확인하고, OpenDRIVE에서 각 신호가 서로 다른 controller에 속함을 검사한다. 저장 Town02의 465→491, 466→489, 467→490을 확인했다. 실제 Actor ID는 하드코딩하지 않는다.
- 초기 관측은 **대상 자신의 RED 단계가 진행 중**이어야 한다: 대상 RED의 elapsed가 0보다 크고 red_time 미만, 나머지 그룹은 RED/elapsed=0, 전체 frozen=false. 다른 위상·공유/미확인 controller·불완전 관측이면 변경/차량 생성 전 종료한다.
- 기존 SR 초기 tick 뒤 새 frame에서 대상 RED의 elapsed 증가와 simulation time 증가를 다시 대조한다. 새 tick·sleep·대기 루프를 만들지 않는다.
- 저장 시간값 GREEN10/YELLOW3/RED2와 위 위상 조건에서 계산한 잔여 RED 하한은 `2 − elapsed + 2×(10+3+2)`초다. 대역 elapsed=0.1에서 **31.90초 하한·32.25초 상한**. 이 값은 조건부 계산/대역 결과이며 당시 실제 elapsed 측정값이 아니다. 과거 raw에는 elapsed가 없으므로 과거 시점에 소급 적용하지 않는다.

현재 경로는 30.000m, 초기 앞범퍼→정지선 24.878209m다. 10km/h로 즉시 정속할 수 있다고 가정한 **도달시간 하한은 8.956155초**이며, 실제 가속·감속 도달시간은 NOT_RUN이다. 접근 및 RED 정지 1초 확인을 **20초 이내**에 완료하도록 제한한다. 이는 실측 예측값이 아니라 시험 종료 한도다. 첫 정상 적용 직전에 남은 RED가 20초 + Abort/guard/frame 여유 0.3초 이상인지 다시 확인한다. 준비 과정에서 시간이 소진됐거나 RGB RED가 불명확하면 출발하지 않는다. 20초 내 RED 정지가 확인되지 않으면 기존 Abort 경로로 종료한다.

GREEN은 자연 변화만 관측하며 최대 대기는 정상 시작부터 35초다. 예측보다 이른 GREEN, 시간/프레임 불일치, 설정시간·동결 변경, 관측 오류는 차단한다. 환경의 GREEN 조회는 확인/차단 근거일 뿐 Controller 입력이 아니다. 원격 코어의 실제 RGB GREEN2·최종 명령·다음 frame 확인·종점 종료는 유지한다. 기존 60초 simulation/전체 wall 한도와 .2초 제어/.2초 Abort/.05초 guard는 변경하지 않았다.

**B안은 실제 경로에 연결하지 않았다.** 그룹 상태/설정시간만 되돌려도 내부 CurrentController/CurrentState/elapsed의 원상복구가 되었다고 할 수 없으며, 전역 freeze나 reset_group으로 이를 대신하지 않는다. 이전 readback 수정판과 실패 원본도 보존했다.

## 실제 수정

| 파일 | 변경 |
|---|---|
| `src/autonomy/scenario_signal_trial.py` | 자연 모드 명시, OpenDRIVE controller 결속·적색 구간 계산·변경 없음 종료 영수증 검증. |
| `src/autonomy/adapters/scenario_signal_trial.py` | 읽기 전용 `NaturalSignalEnvironment`, 초기 SR tick 전후 확인·첫 적용/만료 조건·자연 GREEN 관측. `SignalTrialActuation.step`의 실제 적용 전 연결. |
| `src/autonomy/adapters/scenario_runtime.py` | P1C 분기만 자연 환경 선택, 기존 생성 전 확인 및 정리 경로 재사용. |
| `config/scenarios/remote_route_signal_live10_v1.json` | 필요한 선택 키 `signal_environment` 한 값만 교체. 경로·속도·시간·기존 opt-in/승인 조건은 동일. |
| `src/autonomy/adapters/scenario_live3_authority.py:finalize_live3` | 최종 판정 소비자가 변경0·mode·errors·restored_ids를 검사한 `NOT_NEEDED`도 받아들이도록 최소 연결. 실제 승인/claim/예산 검사는 변경하지 않음. |
| `tests/test_scenario_signal_live_entry.py` | 자연 모드 및 직접 영향을 받는 기존 SR/정리/원격 RGB 경계 검사. |

변경이 없으므로 신호 환경 원복은 **NOT_NEEDED**이며 PASS로 바꾸지 않는다. 자연 진행한 색·elapsed를 초기값으로 되감지 않는다. World/Actor/Windows/WSL 복구와 전체 시험 성공 판정은 여전히 별개다.

## 최소 검사 및 보존

**고유 9 PASS**: 신규 6개 + 영향 있는 기존 3개. 유효 검사 메서드 실행 11회이며, 기존14/P0/P1A/P1D/P1E 전체는 반복하지 않았다.

- 모든 신호 변경 API를 실패시키는 대역에서 RED→자연 GREEN·변경0·NOT_NEEDED 확인.
- 저장 지도 controller 결속, 잔여시간 계산, 초기 위상 불명·동결·무효 시간 차단.
- fresh RED/시간 여유/동일 frame 필수, 오래된 RGB·UNKNOWN·GREEN 시작·설정 변경 차단.
- 새 frame 없음·RED elapsed 불변·조기 GREEN·접근/녹색 대기 만료 차단.
- 실제 적용 함수 진입 전 차단 및 환경 GREEN만으로 완료 판정 금지.
- 공식 SR 초기 함수의 sole tick 1회와 RED 확인, 실제 runtime finally의 NOT_NEEDED 전달 확인.
- 기존 실제 코어 함수의 RED→GREEN1→GREEN2·Controller.step 요청당1회 확인(ROS2 프로세스 없는 합성 입력).
- 최종 판정에서 불완전하거나 변경이 있는 NOT_NEEDED 영수증 거부.

첫 검사에서 테스트 대역의 `__package__` 누락으로 정리 검사 5개 subcase FAIL, 합성 runtime의 `run_id` 누락으로 1 ERROR가 발생했다. [첫 로그](test-run-01.log)를 보존하고 대역만 수정한 뒤 [해당 두 검사](test-run-02.log)를 통과했다. 운영 조건을 완화하지 않았다.

[변경 전 원문](before/)·[이번 diff](implementation.diff)·[수치와 보존 확인](verification.json). 시작 운영 337개 중 332개 바이트 동일·필수 5개 수정, 관련 검사1개 수정. 과거 P1C actual 원본392개 해시 일치. Git HEAD `e905c75dc44f44325c549273e84308286c946217`/main/index 유지. 기존 미커밋·P1A/P1E 성공·P1A20 정속 미달·P1D 미완료·R85 보류·P0/Abort 미검증 이력 유지.

## 후속 실제시험 조건

이번에는 실제 CARLA/RPC/WSL/ROS2/DDS/인지/UAC·신호 조작0, 새 actual Run/승인/소진 영수증0, Git 변경0, ZIP0이다. 과거 P1C `P1C_ACTUAL_ENVIRONMENT_BLOCKED` 및 신호 복원 FAIL을 변경하지 않았다.

다음 단일 작업은 **새 Run·신규 직접 승인에서 P1C 10km/h 자연 신호 저속 단일시험**이다. 새 source manifest에는 위 환경 선택 키와 정리 판정 변경을 포함해야 한다. 실제 초기 자연 RED 위상/elapsed, 다음 기존 SR frame의 진행, 센서 준비 후 잔여시간과 RGB RED, 실제 접근·RED 정지1초·GREEN2·재출발·종점, .2초 기한과 전체 복구는 아직 미검증이다. 초기 위상이 맞지 않거나 시간 근거가 부족하면 출발하지 않고 종료하며, 임의 위상에서 기다리기 위한 추가 tick이나 자동 재시도는 하지 않는다. 이번에 그 실행 준비물을 생성하지 않았다.
