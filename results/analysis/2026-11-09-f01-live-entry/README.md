# F01 5km/h 실제시험 진입 준비 — 오프라인 완료

**F01_LOW_SPEED_ENTRY_OFFLINE_READY / ACTUAL_NOT_RUN / M4_INCOMPLETE.**

이번 완료는 명시 프로필·기존 실행 경로·평가기의 오프라인 준비 완료다. 실제시험 승인·승인 파일·소진 영수증·실제 Run을 생성하지 않았다. CARLA 서버/WSL/ROS2 DDS/UAC 실행은 0회다. 실제 센서 검출·물리 제동·현재 실행 환경은 `ACTUAL_NOT_VERIFIED`이며, 별도 승인 전 실행을 시작하지 않는다.

## 1. 재사용 경로와 명시 선택

- `remote_pedestrian_stop_live5_v1`은 기본 비활성이다. `actual_enabled=true`는 선택 가능한 코드 경로라는 뜻이며 실행 허가가 아니다. Python/PowerShell의 기존 새 세션·source manifest·직접 승인 gate와 단일 시도 제한을 그대로 요구한다.
- P1A 실제 성공의 Town02 road12/lane-1 직선 40m, Ego·정적 monitor 준비, P1E와 공통인 Launcher·동일 World·센서·원격 peer/core·readback·원복을 재사용한다. 안전 monitor는 기존 계약상 목적지 이후 80m에 유지한다. 따라서 Actor 구성은 Ego 1 + 보행자 1 + 기존 정적 monitor 1이다. 이동 선행차나 신호 통합 시험으로 확장하지 않는다.
- 새 wire `autonomy.scenario.pedestrian_endpoint.v1`은 기존 endpoint 요청에 ConflictPacket만 결합한다. 구 F01·F01+P1E·세 기능 복합 wire 의미는 그대로다. `conflict_stop_diagnostic_v1`도 변경하지 않았다.
- 공식 `BorrowedSensorLease` GNSS/IMU/RGB/Radar 생성·실제 부모/World/session/config 결속 → 기존 collector/person/Radar 생산기 → strict codec → 독립 peer/core → `ScenarioCoreBridge`의 기존 `PedestrianStopHold` → 기존 단일 `Controller.step` → SR 소유 EndpointActuation 적용 → 다음 frame readback/END ACK → `PEDESTRIAN_STOP_HELD` → 최종 제동 확인·기존 정리 경로.
- 새 `PedestrianTrialActuation`은 기존 EndpointActuation의 NPC 안전 확인과 평가 기록만 확장한다. Ego 제어기·tick·직접 apply 경로를 추가하지 않는다. GT/Actor ID는 NPC 소유권/배치/2m 감독과 독립 평가에만 쓰며 person 입력에 넣지 않는다.

## 2. 저장 지도와 시나리오

기준 지도는 저장 `results/analysis/2026-10-12-m4-system-integration/resume-82/package/_references/Town02.xodr`다. P1A 저속 실제 근거는 `p1a-low-speed-02/README.md`, P1E 공통 실행 근거는 `p1e-live-01/README.md`이며 모두 기존 `2026-10-12-m4-system-integration/` 아래 원문을 보존한다. 이번에 과거 Run을 재실행하지 않았다.

Ego 시작은 기존 P1A 위치(약 CARLA x136.50137/y105.44943), 진행 방향은 -x다. 보행자는 route s14m 부근, Ego 경로 기준 lateral +4m에서 시작한다. SR의 Ego 누적 이동 1m 조건 후 기존 NPC 제어로 1m/s, lateral +4→0→+4m 안쪽 왕복 경로를 따른다. NPC 누적 이동 6m 조건으로 속도 0을 요청한다. 기존 SR 보행자 제어의 waypoint 도달 허용 1m를 고려했고, 오프라인 제어 명령 방향 전환과 안전 통로 유지까지 확인했다. 실제 NPC 궤적/도달시간/접지와 trigger 시점은 미검증이다.

초기 +4→-4m 후보는 저장 지도상 도로 밖 구간 때문에 폐기했다. 최종 경로는 road12/lane±1, 비교차로 내부다. 지정 NPC 1명만 예상 traffic으로 인정하고 다른 보행자·차량·관련 신호는 기존 veto를 유지한다. NPC corridor(longitudinal ±0.5m, lateral -0.5~4.5m), NPC 속도≤1.2m/s, Ego·NPC 차체 gap≥2m, Ego 속도≤5km/h를 추가 확인한다. Ego 차체/도로/충돌/monitor 2m 기준은 그대로다. 신호 setter/freeze/reset은 사용하지 않으며 현재 World의 관련 신호가 감지되면 이 단일시험은 출발하지 않는다.

| 정적 계산 | 결과와 의미 |
|---|---|
| 후보 속도 상한 | 5km/h = 1.388889m/s, 목표와 sensor/GT 감독 모두 제한 |
| 지연 예산 | 센서 age 0.1 + 정상 주기 기한 0.2 + guard 0.05 = 0.35초 |
| 보수적 필요 거리 | 2m 여유 + 지연 이동 + 감속 2m/s² 가정 = 2.968364m |
| 명목 위험영역 진입시 거리 | 영역 시작 s12 - Ego 전면 - 명목 진행 = 5.087876m |
| 모델 여유 | 2.119512m; 실제 제동거리 보장이 아님 |
| 명목 위험영역 진입 수평각 | RGB 10.583741° < 반시야45°, Radar 12.115122° < 반시야15° |
| 실제 가림/수직 반사/검출 | ACTUAL_NOT_VERIFIED; 시야각 계산은 검출 성공 근거가 아님 |

공식 factory의 RGB 1280×720/FOV90/mount(1.5,0,2), Radar H30/V10/range60/mount(front+.1,0,.8)을 유지한다. 실제 bbox·mount·부모 결속은 실행 시 재검증한다. 위험은 기존 F01 영역 s12~16/lateral±1.5에 결속한다. 늦은 검출·NPC 지연·가림·공간 부족이면 기존 감독/기한이 실패 제동하며 정상 F01 성공으로 세지 않는다. UNKNOWN 자체는 자유공간이나 재출발 허가가 아니며, 위험 전 제한 접근은 명시적으로 준비된 폐쇄 장면 조건에만 의존한다.

## 3. 독립 성공 평가

`TrialEvaluation`은 readback/END ACK 완료 뒤의 기록만 받는다. sensor와 GT 양쪽에서 1m 이상 전진 및 >0.2m/s 이동을 먼저 확인하고, 새 RISK frame에서 기존 base target이 양수였는데 F01 `pedestrian_risk_latched`로 target0이 되었는지 확인한다. 이어 양쪽 속도 감소, ≤0.2m/s·full-brake 1초 연속, 위험 이후 fresh UNKNOWN/관측 소실, 정지 유지·무가속을 요구한다. 처음부터 정지·기존 다른 제약으로 이미 정지·감독 Abort·readback 실패는 정상 F01 성공이 아니다.

최종 평가기는 이 증거와 `PEDESTRIAN_STOP_HELD` 최종 제동 확인, request/Controller/consume/ACK 수 일치, 센서·core·worker 종료, 신규 Actor 전부 제거, World 원복, 서버/runner 종료·포트 해제를 함께 요구한다. endpoint 도달 상태는 `NOT_APPLICABLE_F01_TERMINATION`이며 목적지 도착 PASS로 위장하지 않는다. Windows 방화벽/WER·WSL 최종 상태의 독립 원복 확인은 기존처럼 별도 필수다.

## 4. 오프라인 검사 결과와 실패 원본

고유 Python **11개 최종 PASS** + PowerShell validator **3개 PASS**, 합계 고유 **14개**. Python 21회 실행은 17 PASS/2 FAIL/2 ERROR이고, PowerShell 3항목을 2회 실행했다. 하위 subTest를 고유 검사 수에 중복 합산하지 않았다. 전체 프로젝트 테스트·과거 actual 전수 해시는 반복하지 않았다. 상세 명령/각 판본 source manifest/원본은 각 attempt 폴더와 `verification-index.json`에 있다.

| 검증 | 결과 |
|---|---|
| 최종 새 F01 공식 live-entry 경로 | 정상 요청/Controller/apply/readback 각 **70**, ACK **210**, 단일 Controller |
| 흐름 | 합성 전진 >1m → 신규 RGB person+Radar 위험 → target0/제동 → 속도 감소 → 1초 정지 → 관측 소실 후 유지 → 정상 종료 제동 readback |
| 생성/정리 | 공식 센서 생성·콜백·peer/core 종료·소유 센서 정리 PASS; 실제 SR Actor 제거/World 원복은 최종 평가 조건으로 검사, 실제 수행 아님 |
| 오류 | 초기 위험/무전진, 잘못된 NPC 소유, 5km/h 초과, NPC 2m 침범, World 혼합, stale, 원격 소실, readback 불일치 차단 |
| 최종 평가 오류 | 전진/위험/감속/관측 소실/1초 정지 근거 누락, Abort, 원복 실패, 잔존 Actor, 확인 수 불일치, 서버 실패에서 NOT_PASSED |
| 기존 F01 단독 | 27주기/ACK81 유지 |
| 기존 F01+P1E | 38주기/ACK114 유지 |
| 기존 세 기능 복합 | 신호 우선 70주기/ACK210 유지; 기존 71주기 반대 순서는 불필요하게 반복하지 않음 |
| P1A/P1E 실제 진입 경로 | 각 공식 첫 요청·단일 코어 연결 PASS; P1A 최종 원복 평가 회귀 PASS. 기존 전체420/214주기 결과는 보존하고 이번에 전수 재실행하지 않음 |
| NPC 시나리오 | 최종 XSD·저장 지도·설치된 SR parser/atomic constructor·기존 PedestrianControl 계산 PASS |
| 승인 경계 | 명시 5km/h scope/source manifest PASS; 10km/h·execution_authorized=false·retry 변경 거절. 실제 dispatch/claim 0 |

보존한 최초 실패:

1. `entry-01`: 지도 밖 NPC 경로 FAIL → 도로 내부 왕복으로 수정.
2. `entry-02`: ManeuverGroup의 XSD 순서 ERROR → Act trigger 앞에 배치.
3. `assessor-05`: F01 정상 종료를 endpoint 도착으로 판정해 FAIL → 명시 F01 최종 평가 분기.
4. `npc-parser-07`: 설치 SR의 AssignRouteAction이 times=None으로 생성자 ERROR → 기존 지원 FollowTrajectoryAction에 시간 목록을 넣어 해결. SR 원본은 수정하지 않음.

현재 Windows 검사 Python에는 py_trees가 없어 SR parser 전체 import는 완료되지 않았다. 저장 설치본의 parser/atomic 생성자/기존 NPC controller 본문을 AST로 그대로 실행했으며, 외부 py_trees base·World/Actor·시계·운동만 대역이다. 이는 전체 실제 SR 실행 PASS가 아니다. 기존 성공 환경의 현재 의존성·실제 NPC 실행은 승인 후 확인할 항목이다. 이번 person 검출 backend, raw RGB/Radar, sensor/GT 궤적, ROS API Bus는 합성이다. 실제 RGB person 정확도·Radar 반사·CARLA 물리 감속·실제 DDS latency PASS로 해석하지 않는다. 내부 legacy `actual: EXERCISED`는 코드 경로 행사 표기이며 상위 evidence `actual: NOT_RUN`이 이번 판정이다.

## 5. 변경 파일과 최소 이유

| 파일 | 구분·이유 |
|---|---|
| `src/autonomy/ros2_contract.py` | 수정: 명시 endpoint+person wire/type와 strict 검증, 구 wire 보존 |
| `src/autonomy/scenario_endpoint.py` | 수정: F01 profile/load/5kmh scope 선택 |
| `src/autonomy/scenario_pedestrian.py` | 수정: 명시 live F01만 기존 정책 설정 연결 |
| `src/autonomy/adapters/scenario_backend.py` | 수정: 새 request의 person을 기존 bridge에 전달 |
| `src/autonomy/adapters/scenario_dds.py` | 수정: 동일 정상 endpoint 요청에 person packet 결합 |
| `src/autonomy/adapters/scenario_diagnostic.py` | 수정: 명시 live profile 허용 경계 |
| `src/autonomy/adapters/scenario_endpoint_runtime.py` | 수정: strict reply 재검증 및 NPC XOSC 생성 hook |
| `src/autonomy/adapters/scenario_live3_authority.py` | 수정: 5kmh scope·F01 종료/원복 최종 평가 |
| `src/autonomy/adapters/scenario_live3_runtime.py` | 수정: 같은 명시 계획 hash로 peer/core 조립 |
| `src/autonomy/adapters/scenario_runtime.py` | 수정: 현재 지도·SR 등록 NPC 결속·평가기/종료 기록 |
| `tests/test_p1ae_sensor_flow.py` | 수정: 외부 provider 대역의 SR Actor registry 조회 추가 |
| `scripts/invoke_m4_scenario_session.ps1` | 수정: 기존 Launcher 명시 profile/5kmh gate |
| `scripts/m4_live3_delivery.py` | 수정: 기존 delivery 선택 허용; helper/승인 생성은 미실행 |
| `scripts/run_m4_scenario.py` | 수정: 기존 CLI 명시 profile 선택 |
| `src/autonomy/scenario_pedestrian_trial.py` | 신규: 정확한 단일시험 설정·정적 여유·독립 평가 |
| `src/autonomy/adapters/scenario_pedestrian_trial.py` | 신규: 기존 SR NPC 시나리오·안전/평가만 확장 |
| `config/scenarios/remote_pedestrian_stop_live5_v1.json` | 신규: 기본 비활성 5kmh 단일시험 구성 |
| `tests/check_f01_live_entry.ps1` | 신규: Launcher validator만 실행; dispatch 없음 |
| `tests/test_f01_live_entry.py` | 신규: 실제 진입 운영 경로·지도·오류·최종 평가 검사 |

시작 source/config/test/script 576개 중 562개 동일·14개 수정(운영/스크립트13 + 기존 대역검사1), 신규5개다. 기존 PedestrianStopHold·ScenarioCoreBridge·Controller·코어 정책·Phase/단일 tick·0.2초 정상/Abort·guard0.05초는 보존했다. Git HEAD/index 동일이며 add/commit/push 0회다. 문서는 최신 요약을 앞에 추가하며 기존 본문 바이트를 보존한다.

## 6. 별도 승인할 단일 실제시험 범위와 잔여 조건

승인 대상 후보는 **Town02 동일 World, ClearNoon 등 기존 weather gate, 새 F01 명시 profile, Ego 상한5km/h, 보행자1, 기존 정적 monitor 유지, 시도1회·서버시작1회·자동재시도0·map load/reload0**이다. 정상 최대1201요청/60simulation초, 기존 lifetime600wall초·cleanup reserve20초, 시작/종료/원격 기한을 유지한다. 아직 이 범위의 승인 파일/Run/소진 영수증은 없다.

실행 시 현재 Actor/World/session·map·차체·센서 설정·모델/부모를 다시 결속하고, RGB person+Radar 신규 증거가 실제 위험영역에 들어와야 한다. 실제 검출거리·가림·연속 Radar 반사·NPC path/지연·물리 감속·정지·UNKNOWN 후 유지·DDS 기한은 `ACTUAL_NOT_VERIFIED`다. 관측 부족을 GT로 대체하지 않는다. 강제감독 제동이나 처음부터 정지라면 시험은 정상 성공이 아니다.

정상/Abort 모두 기존 SR 소유 최종 full-brake와 다음 frame readback, 센서/인지worker/peer/core 종료, SR 생성 Ego·monitor·NPC 및 센서 전부 제거, 기존 Actor inventory 보존, 동일 World settings/weather/view 복원, 소유 서버·프로세스·포트 정리와 독립 Windows/WSL 원복을 요구한다. 불확실한 native 적용이나 readback 실패를 성공으로 바꾸거나 자동 재시도하지 않는다.

**코드 준비의 알려진 차단 결함은 이번 범위에서 수정·검증했다. 실행은 별도 승인 및 당시 runtime gate 확인 전까지 차단한다.** 실제 인식/주행 PASS와 전체 M4 완료는 아니다. LEFT s5·RIGHT465 결손, R85/35kmh·보행자 자동재출발·차선변경·20kmh 정속 튜닝 보류를 그대로 유지한다. 이번 준비 작업을 종료하며 실제시험이나 다른 개발을 자동 시작하지 않는다.
