# P1E 직선 이동 선행차 원격 연결 — 2026-11-08

**P1E_REMOTE_MOVING_LEAD_OFFLINE_CONNECTED / ACTUAL_NOT_RUN**

기존 요청은 이미 RGB/Radar P10 간격·median 상대속도·원본 frame/time/source를 운반한다. v1 codec, Behavior, Controller를 바꾸지 않고 명시적 `remote_straight_moving_lead_v1` 오프라인 선택만 추가했다. 실제 실행 허용목록·권한은 확장하지 않았다.

## 변경과 실제 연결

| 파일 | 역할 |
|---|---|
| `src/autonomy/scenario_moving_lead.py` | `load_moving_lead`, `MovingLeadHold.bind`, `create_moving_lead_bridge`: 고정 road12 직선·설정·선택 신호 plan 해시 결합. 기존 gap3m/headway1.5s와 정지속도0.2m/s 조건에 근거한 정상 정지 유지. 새 동시 RGB/Radar 관측의 선행차 추정속도>0.2m/s에서만 해제. bbox index를 영속 ID로 사용하지 않음. |
| `config/scenarios/remote_straight_moving_lead_v1.json` | 기본/actual 비활성. Ego 자유목표20km/h, NPC 최대10km/h. FOLLOW_ACTIVE 이후 0/4/7/10초에 NPC 2/0.5/0/1.5m/s, 기존18초 유한 창. |
| `src/autonomy/adapters/scenario_moving_lead_runtime.py` | `configure_moving_lead_xosc`: 기존 실행사본의 SR SpeedAction 4개·단일 시작 parameter. `moving_lead_sensors`, `create_moving_lead_session`, `MovingLeadActuation`: 기존 빌린 Actor·센서·단일 적용 경로, 필수 SR 시작 callback, 최종 요청 검증, GT 최소간격·속도·직선 차체 감독. |
| `scenario_sensors.py` | `BorrowedSensorLease`가 같은 plan의 route/선택 신호 생산기를 사용. `FrontPipeline.update`와 select_lead의 production 선별 알고리즘은 그대로. |
| `scenario_bridge.py`, `scenario_backend.py`, `scenario_dds.py` | 기존 단일 core와 요청/응답에 선택적 정상 정지 유지 제약. peer/core plan 결합 및 제동 유지 응답 확인. 신호→종점→추가 정지 제약을 최소값으로 결합한 뒤 Controller.step 1회. |
| `scenario_session.py`, `scenario_actuation.py`, `scenario_diagnostic.py` | 이동 프로필만 정지선행차의 STATIONARY_LEAD_MOVED/종합 정지완료 조건에서 분리. 정상 lead 정지는 중간 상태이며 창 만료는 성공이 아님. 실행 후 lead 소실은 READINESS_LOST_AFTER_START; fault 자동 해제 없음. 기존 R75 상한10km/h 그대로. |
| `tests/test_scenario_moving_lead.py` | 새 9개 집중 사례. 기존 P1A Rig·DDS Bus·sensor/phase/cleanup 대역 재사용. 별도 실행기/Controller/guard/tick을 만들지 않음. |

실제 적용 순서: 센서 lease → 기존 선별 → 기존 v1(신호 선택 시 기존 P1C 버전) 요청 → peer/단일 core → 기존 Behavior/endpoint cap/정지유지 → Controller.step → 응답 검증/consume → 기존 SR 적용 → 다음 기존 frame readback → END ACK. GT는 veto/평가에만 사용한다. 정지 유지 검증자는 Controller를 소유하지 않는다.

## 집중 검사

`tests-08.log`의 11 PASS 및 최종 GT 비유한 방향 보완 `tests-09.log`의 해당1 PASS: **고유 11/11 PASS** = 신규9 + R75 정상 원격 FOLLOW1 + P1A 종점정지·정리1. 공식 SR v0.9.16 XSD 검증은 신규 사례 안에서 수행했고 실제 SR parser/시나리오 실행은 하지 않았다.

정상 합성 5주기에서 step/consume/apply/readback 각 **5**, ACK **15**, 이동 release callback **1**. 목표속도[m/s] **4.666667 → 0.666667 → 0 → 0 → 1.333333**, throttle **1 → 0 → 0 → 0 → 0.745333**, brake **0 → 0.745333 → 1 → 1 → 0**. 실제 차체 운동이나 실제 DDS 결과가 아니다. 위치·속도·점군·RGB 신호 픽셀은 명시적 합성 입력이다.

음성 사례: 유효 부재와 invalid 분리, suitcase/0.071740 confidence, Radar 누락/무효 상대속도/velocity 미준비, 잘못된 source/거리/plan, stale·재표기·중복 요청, 늦은 응답, 시작 후 소실 latch. RED/UNKNOWN·GREEN2와 정상 lead 재출발을 함께 확인. 종점 최소 제약은 기존 endpoint_target으로 별도 결합 검증, P1A 종점 전체 적용 회귀도 PASS. 곡선 lead 차단은 기존 straight_lead_guard 그대로.

9번의 제한된 검사 호출에서 사례 실행30·고유11·중복19. 최초5 ERROR는 신규 adapter의 필수 ActuationCriteria 누락으로 수정했다. 이후 초기 gap을 미리 변경한 대역, 감속이 필요 없는 속도표본, 경로 밖 lead를 유효 관측으로 기대한 대역을 수정했다. 안전 기준을 완화하지 않았다. 최초/후속 오류는 `tests-01.log`~`tests-07.log`에 보존. 두 텍스트 편집 중단은 별도 edit-error 원문이며 검사 수에 포함하지 않는다.

## 보존·실제시험에만 남는 것

`before/`, `before.json`, `implementation.diff`, `preservation.json`, `focused-result.json` 참조. Controller/Behavior/선별기/codec/P0 phase/실제 runtime·authority 및 P1C/P1D 핵심10파일 SHA 동일. Git HEAD/main/index 보존; 기존 미커밋 작업과 V1/raw 수정 없음. 전체 과거 회귀·전체 소스 manifest 검사는 반복하지 않았다.

R75 actual167, P1A10 actual PASS, P1A20 actual59.752554m/최고22.150947km/h/목적지오차0.247444m 및 정속유지 미달 NOT_PASSED는 그대로다. 이 기록을 최신 moving lead actual 성공으로 옮기지 않는다. ≥25km/h는 주의 기록이며 자동 Abort가 아니다. 제어/Abort0.2초·guard0.05초, R85 보류/35 확대 보류 유지.

후속 actual에는 새 승인·sealed profile/프로세스 선택 연결, 공식 SR의 시작 parameter writer/Action 활성·변속 실측, 실제 두 Actor 배치·road12 차체/신호 대응, RGB/Radar 가림·stride2·상대속도·GNSS/IMU 및 지연/readback/정리가 남는다. 선택 신호 결합은 합성 ROI로만 검증했고 실제 설치값·static 신호 귀속은 별도 필요하다. 기존 실제 신호 불일치 veto는 제거하지 않았다. 정상 이동·정지·새 출발 관측의 연속 획득 여부와 실제 평가 완료 조건을 별도 확정해야 한다. 18초 만료나 단순 정지로 성공 처리하지 않는다. native tick 지연 원인/일반 actual Abort 미검증을 해결했다고 주장하지 않는다.

이번 CARLA/Client/RPC/WSL/ROS2/DDS participant/SR actual/모델/UAC 실행0, 새 actual Run·승인·실행 manifest·receipt0, Git 변경/업로드0. 다음은 P1E 실제 연결·범위 확정 후 별도 승인 시험이며, 이번에는 준비/승인 요청하지 않는다. P1B·PI·다른 기능 개발 없음.
