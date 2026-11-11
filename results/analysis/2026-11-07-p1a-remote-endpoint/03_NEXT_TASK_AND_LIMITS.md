# P1A 이후 단일 작업과 검증 한계

## 다음 단일 작업: P1B TARGET_20_V2 평가 정책

이번에 구현하지 않았다. 다음 요청에서는 명시적 신규 평가 profile에만 target20km/h, 센서 또는 GT ≥25km/h에서 SPEED_CAUTION을 기록하도록 구현한다. 22.x 일시 초과를 단독 FAIL/주의로 판단하지 않고, ≥25 역시 자동 Abort/FAIL로 바꾸지 않는다. 도달·유지·진동의 합의되지 않은 성공 기준은 NOT_EVALUATED로 남긴다. red/lead/곡률/종점·고장 제약은 계속 독립 판정한다.

시작점은 이번 최종 manifest의 미커밋 소스다. 기존 `m3_pi_metrics` schema1/21 gate·과거 FAIL·R75 10km/h 승인 범위는 보존하고 새 명시적 schema/profile로 격리한다. 기존 평가 함수와 기록 경계를 좁게 확인한 후 부정/경계 입력 및 저장 결과로 집중 검증한다. Controller PI/목표 제어 알고리즘은 이번 P1B에도 평가 변경을 이유로 튜닝하지 않는다.

완료 기준: 신규 profile의 판정이 센서/GT 각각 명시되고, 22.x·25 경계 및 독립 안전 위반이 구분되며, 구 profile byte/판정 원본이 유지된다. 이번 작업에서 P1B 개발·재생·시험을 자동 실행하지 않았다.

## 실제 실행까지 남은 조건

- 현재 endpoint는 **actual_enabled=false**이고 TestWorld 명시 대역만 허용한다. Windows 실제 진입/승인 허용목록·sealed authority·ROS2 실제 core child 시작을 이 profile에 연결하지 않았다. 실제시험 준비 완료 판정이 아니다.
- 새 명시적 실제 승인, 해당 실행의 source manifest/Run/session, 실제 센서·원격 worker·WeatherGate/ActorPreparation 및 동일 World/단일 소유권 검증을 기존 공식 경로에 연결해야 한다. 과거 actual 승인 재사용 금지.
- 저장 M1 지도 경로 구간을 현재 CARLA에서 다시 읽지 않았다. 해당 도로의 실제 무신호·무교차·차로/생성 위치·body 여유·정지 monitor Actor 적합성은 새 제한 시험 전 확인해야 한다. 대역의 map은 실제지도 확인이 아니다.
- 실제 DDS RTT, 차량 20km/h 도달·정속·종점 위치·제동, native tick 및 Abort 기한, 센서/worker/Actor/World/Windows/WSL 정상 복원은 모두 NOT_RUN/NOT_VERIFIED이다.
- 기존 native tick 1.231811s 지연의 근본 원인은 UNKNOWN이다. P0 동기 기한 검사가 지연 후 World 조회를 막는 사실을 native call 취소나 실제 .2초 제동 보장으로 바꾸지 않는다. 실제 이동 승인 전에 이 위험과 정차 진단 필요성을 별도로 판단해야 한다.
- `EndpointActuation.finish`의 외부 cleanup 값은 대역 연결 검증에 사용했으며, 실제 복원값은 소유자별 RPC/종료·독립 readback으로 제공해야 한다.
- 기존 R84 원문 fixture의 `__new__` 필드 누락은 보존된 검사 결손이다. 동등 fixture로 관련 경계는 확인했으나 원문 테스트 전체가 무오류라고 보고하지 않는다.

## 이후 순서와 보류

요청 문서의 순서대로 P1B 속도 평가 → P1C 신호 및 신호+lead의 원격 제약 → P1D 좌/우회전 → P1E 움직이는 lead 추종/정지/재출발 → P1F 개별 실제시험·통합/반복 평가를 진행한다. 이번 결과는 준비 경로+endpoint 하나의 오프라인 연결이다. 보행자 기능은 이번 5기능 범위에서 제외한다. R85 교차차량 개발·35km/h 확대는 보류하고 공유 소스/성공·실패 기록을 유지한다.
