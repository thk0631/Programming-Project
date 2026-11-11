# P1C — 일반 RGB 신호의 원격 제어 연결

2026-11-07. **P1C_REMOTE_SIGNAL_OFFLINE_CONNECTED**. 실제 CARLA/WSL/ROS2/DDS/UAC·추론·주행·실제 준비/승인/Run 생성은 모두 **0 / NOT_RUN**. 새 ZIP은 만들지 않았다.

기존 RGB 판독 → 별도 버전 요청 → 단일 원격 Controller → 소비 → 기존 SR 소유 적용 → 다음 frame readback → ACK를 코드와 대역으로 연결했다. 합성 RGB에서 **RED 제동 → 첫 GREEN 제동 유지 → 다른 원본 frame의 두 번째 GREEN 재가속**을 확인했다. 정상 Controller.step/consume/apply/readback 각 **3**, ACK **9**. 신호 정지는 endpoint 완료로 집계하지 않는다. 이는 실제 차량 이동이나 실제 DDS 성능 검증이 아니다.

## 1. 변경 파일과 연결

프로젝트 루트 기준 경로. 기존 8개 파일에 opt-in 경계만 추가하고 신규 3개 파일을 작성했다.

| 파일 | 함수·책임 |
|---|---|
| `src/autonomy/scenario_signal.py` (신규) | `PreparedSignalPlan`: 경로·road/lane·활성/정지 위치·등체 좌표·카메라·정책 해시 결속. `prepare_m3_signal_plan`: 기존 M3 `bind_geometry` 재사용. `RouteSignalProducer.observe`: 기존 `observe_signal` 재사용. `RemoteRouteSignals`: 기존 `RouteSignals`의 GREEN2/퇴역 상태 및 정상 정지 목표. Controller를 만들지 않음. |
| `config/scenarios/remote_route_signal_v1.json` (신규) | 명시적 기능 선택 `remote_route_signal_v1`, 기본/actual 모두 false. 기존 임시 HSV 정책·0.25초 freshness·GREEN2 유지. |
| `src/autonomy/adapters/scenario_sensors.py` | `BorrowedSensorLease.__init__/read`: 선택된 plan의 카메라와 실제 수집 구성 일치 검사, 같은 RGB·GNSS/IMU pose로 신호 생산·기록. 기존 RGB/Radar 인지와 lifecycle 유지. |
| `src/autonomy/ros2_contract.py` | `ScenarioSignalRequest`, `autonomy.scenario.route_signal.v1`: 엄격한 별도 스키마. 기존 v1/P1A/v4/v5/R85 필드에 임의 항목을 넣지 않음. 요청·응답의 plan·관측·정지 제약 검증. |
| `src/autonomy/adapters/scenario_dds.py` | `ScenarioDdsPeer`: opt-in plan, 요청 생성·실제 codec 사용. 소비 전에 peer의 독립 GREEN2 검증 상태와 원격 proof 비교. 이 검증기는 Controller/actuator가 아님. 기존 guard/단일 outstanding/소비 확정 순서 유지. |
| `src/autonomy/adapters/scenario_backend.py` | `ScenarioCoreEndpoint.handle`: 기존 단일 코어에 요청 종류와 plan 일치 후 전달. |
| `src/autonomy/adapters/scenario_bridge.py` | `ScenarioCoreBridge`, `load_prepared_endpoint_bridge`: 선택한 signal plan만 기존 `SensorFollowControl`로 전달. 기본 None, conflict/restart/driving 선택과 혼용 거부. |
| `src/autonomy/m3_follow.py` | `SensorFollowControl.step`: 신호를 선택했을 때만 기존 Behavior 입력에 적용. RED/YELLOW는 기존 정지선 속도식, 확인 전 UNKNOWN은 명시적 zero hold. lead·endpoint의 더 낮은 제약 유지. 기존 Controller.step 한 번. |
| `src/autonomy/adapters/scenario_session.py` | `ScenarioSession`/`ProposalLoop`: 센서 plan과 요청 결속, 기존 적용·readback·phase 경로 재사용. P1C는 외부 API 대역이 명시된 endpoint session 연결만 허용. |
| `src/autonomy/adapters/scenario_endpoint_runtime.py` | `prepared_endpoint_sensors`, `create_prepared_endpoint_session`, `EndpointActuation`: P1A 기반 오프라인 연결 재사용. P1C 신호 정지를 별도 스키마로 확인하고 실제 퇴역 수를 endpoint 평가에 전달. 기존 endpoint mode·위치·두 속도·1초 hold·readback 조건 유지. |
| `tests/test_scenario_signal.py` (신규) | 실제 운영 함수 + 합성 BGRA·Bus·World. 신호 producer/codec/core/session/apply/readback/ACK·실패 종료 검사. |

`signal_plan`을 지정하지 않은 기본 FOLLOW/P1A는 기존 신호 비활성 상태다. 새로운 actual CLI/profile 승인 허용목록·실행기·Controller·tick owner는 추가하지 않았다. P1C 상태는 로컬 정상 신호 대기만 해제할 수 있으며 Abort/fault는 해제하지 않는다. R84 GREEN+depth3, R85 보류 코드와 PI는 그대로다.

신호 ID·정적 등체/정지선·차로는 **지도 결속**이고, 색은 **RGB 픽셀 판독**이다. GT 색 입력은 없다. RGB 원본 frame/time/source, pose, ROI, 카메라 해시를 전달한다. 같은 frame의 상충 내용, 잘못된 ID/차로/ROI/plan, GT·stale/future는 거부한다. 현재 영상의 가림/UNKNOWN·누락은 zero hold로 남으며 GREEN으로 변환하지 않는다. 활성 신호가 없는 경로에서는 신호 제약을 만들지 않는다.

## 2. 직접 관련 검증

- 신규 **10개 PASS**, 기존 경계 **7개 PASS**: 기본 FOLLOW codec/direct 일치 2, P1A 센서 factory·기본 원격 연결·endpoint 종료 3, 20km/h factory·원격 연결 2.
- 첫 모듈 실행에서 import된 기존 bridge 검사 11개도 함께 발견되어 PASS했다. 이후 class import를 module import로 바꾸어 불필요한 재발견을 제거했다. 따라서 실제 고유 검사 총 **28개**, 최종 결과 모두 PASS. 실행 시도 합계 **46**, 중복 **18**, 초기 실패/오류 결과 **5건**은 아래 원본 그대로다. 전체 프로젝트/C7/163재생/기존30 전체는 실행하지 않았다.
- 새 검사는 RED/GREEN2 정상 연결, 중복 frame·UNKNOWN·누락, stale/GT·다른 ID/차로/ROI, YELLOW/invalid coverage, 무활성 도로, lead와 endpoint 최소 제약, 신호 퇴역·적색 경계 통과 거부, 일반 schema downgrade/기본 코어 유입 거부, 실제 `BorrowedSensorLease.read` 생산기 호출, readback 전 완료 금지, 오류 후 자동 재개 차단을 확인한다.
- 보존 로그: `test-attempt-01.log`~`05.log`. 첫 실패는 대역 차량 위치를 초기 확인 전에 옮긴 것, lead 진단 필드가 불완전한 fixture, 부동소수점 정지선 정확 경계 기대값이었다. 후속 센서 fixture의 Radar 객체를 dataclass가 아닌 객체로 제공한 오류도 원본 보존 후 수정했다. 실제 안전 기준은 낮추지 않았다.
- 연결 검토에서 기존 endpoint 응답의 “정지에는 endpoint_limit 필요” 조건이 P1C 신호 정지를 표현할 수 없음을 확인했다. **P1C 스키마에 한해서** 신호 정지 사유 및 zero/cap proof를 허용했다. 종점 성공 검사는 완화하지 않았다.

최종 신규 10개 검증 명령: `python -B -X utf8 -m unittest -v test_scenario_signal` (`PYTHONPATH=src;tests;scripts`). Python은 기존 Codex runtime을 사용했고 패키지 설치·ROS import/init는 없었다. 수정 후 관련 부분만 재검증했다.

## 3. 보존·미검증

- HEAD `e905c75dc44f44325c549273e84308286c946217`, branch `main`, Git index SHA-256 시작/종료 동일. add/commit/push/reset/checkout 0. 기존 미커밋 소스에 최소 diff만 적용했다.
- `before/`, `before.json`, `implementation.diff`, `preservation.json`에 변경 전 원문·해시, 이번 diff, 변경 파일 해시와 검사 이력을 보존했다. 마지막 20km/h actual-source와 대조한 Controller/Behavior/P0 phase/runtime/기존 actuation/종료/authority/R84/R85/두 P1A 설정/Windows 실행기 **12개 모두 동일**. 전체 소스 해시 회귀를 반복한 것은 아니다.
- P1A 10km/h actual PASS 유지. Run `m4sr-live3-69555df531f64ad49b4ed20abd43bf57`의 20km/h 도달·59.752554m 진행·종점 0.247444m 정지는 유지하되 **19~21km/h 3초 유지 미달 / 전체 NOT_PASSED** 원본을 바꾸지 않았다. 22.x 자체 FAIL/주의 아님, ≥25 주의 정책 유지. 속도 재시험·PI 변경 0.
- 기존 M3 actual 근거: `docs/M3_SIGNAL_CONTROL_2026-09-29.md`의 `m3signal-20260929-control-01`(RED→GREEN 재출발), `docs/M3_URBAN_EGO_ONLY_CORRECTED_ACTUAL_2026-10-02.md`의 `m3urban-20261002-ego-only-02`(A RED→GREEN2→좌회전→B RED). 이번에는 보고서·저장 정적 geometry와 운영 함수를 재사용했으며 그 실제시험/모델을 재실행하지 않았다.
- P1C 실제 센서 ROI·RGB 색 정확도, 실제 DDS 지연/제동 및 신호 경계 통과는 **NOT_RUN**. 저장 M3 정적 참조가 현재 World와 일치한다고 주장하지 않는다. P1A road12에 실제 신호가 있다고 가정하지도 않는다. 이번 종단 간 fixture의 신호 위치·영상·차량 위치는 명시적 합성이다.
- 향후 통합 actual에는 선택한 실제 경로의 정적 stop/lamp/road/lane readback, 생성된 카메라 ID·mount/spec와 core plan의 결속, 해당 경로의 apply 안전 범위 및 별도 실행 승인이 필요하다. 이번에는 이를 위한 Run/승인/실제 준비물을 만들지 않았다. P1D에서 회전 경로를 연결할 때 곡률 제약을 유지해야 하며, 이번에 R85 주행 계약을 재활성화하지 않았다.
- P0 native tick 지연 원인 UNKNOWN·실제 비상 Abort 일반 검증 NOT_VERIFIED는 그대로다. 오프라인 인계 완료를 실제 안전성/주행 PASS로 확대하지 않는다.

## 4. 다음 P1D 작업 시작 문장

“P1C_REMOTE_SIGNAL_OFFLINE_CONNECTED를 기준으로, 기존 M3의 좌·우회전 경로·곡률 감속·조향과 P1A/P1C 원격 요청·단일 Controller·적용/readback 경계를 재사용하여 P1D 좌·우회전 원격 연결을 오프라인 구현하라. 실제시험은 별도 승인 전 실행하지 말고, P1A 속도 유지 미달·R85 보류·기존 성공/실패 원본을 보존하라.”
