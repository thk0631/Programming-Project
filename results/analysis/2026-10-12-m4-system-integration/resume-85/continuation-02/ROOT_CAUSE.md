# 최초 실패와 출발 차단 — 별도 원인

## CONFIRMED: 이전 연결 오류는 실제 요청 480개에서 해소

기존 SignalEstimate→TrafficSignalObservation 연결과 이번 정적 경로 hint 수정은 실제 DDS 요청/원격 Controller.step/consume/apply 480회에 도달했다. 479개는 다음 SR frame readback과 END ACK까지 완료했다. 원격 계산의 반복 전체파일 해시는 BEFORE_READY/AFTER_RESOURCE_CLOSE에서만 확인되며 둘 다 PASS이다. 과거 첫 요청 타입 오류·hint 오류를 이번 실패 원인으로 재사용하지 않는다.

## CONFIRMED: 녹색에서도 공간/객체 조건이 출발 차단

실제 제어요청의 RGB RED268/GREEN200/YELLOW12, UNKNOWN0. request269/frame117092부터 실제 녹색이며, 실제 입력을 운영 codec/core로 재생해도 SPACE_OR_CONFLICT_COVERAGE_UNKNOWN으로 target0/throttle0/brake1이다. 모든 요청 crossing.tracks=[]·occluded=true. 마지막 프레임의 RGB/Radar 객체5개는 모두 INSUFFICIENT_ROUTE_SUPPORT였다.

`adapters/intersection_object_tracks.py:BoundedObjectProducer.observe`는 경로 투영된 반사점3개 이상 및 신규3측정의 차체경계가 없으면 track을 만들지 않는다. 현재 반환의 `bool(evidence.objects and not tracks)`는 경로 연결 실패·연속성 미충족도 occluded로 합친다. `IntersectionDrivingConstraint.bind`는 이를 출발 불가로 처리한다. 이 처리단계는 확인됐지만 실제 물체가 광학적으로 가렸다는 결론은 아니다. 미연결 객체가 위험하지 않다는 증거도 없으므로 false로 뒤집거나 미검출을 CLEAR로 바꾸지 않았다.

독립 GT 평가의 Ego–NPC 차체 최소간격72.943m, NPC는 정속2초+녹색 release 조건을 충족하지 않아 출발0. 정지한 NPC가 Radar 설정60m 밖에 있다는 거리 관계는 평가 참고이며 정상 제어입력으로 주입하지 않았다. 녹색에서도 출발 차단이므로 RED 대기만 해결하면 된다고 볼 수 없다. 기존 near-field depth4.5m 확보와 교차차량 신원/공간 확정은 별개다.

## CONFIRMED: request480의 apply 이후 시간계약 위반

frame117303/request480의 DDS 응답은 정상 도착했고 consume 및 full-brake API 반환까지 완료했다. REQUEST_STARTED 484.954547755, deadline485.154547755, consume484.986010977, APPLY 반환485.002879405, tick 호출 진입485.011107848. guard는485.155409447에 CYCLE_DEADLINE으로 latch(약0.862ms 늦게 감지). 이후 정상 소비/적용 재개는 없다.

`ticks.jsonl`의 해당 기존 SR tick + 반환 검증 총시간은1.231811007초다. **native world.tick 자체가1.2318초 걸렸다고 단정할 수 없다.** `PacedWorld.tick`은 native 반환 후 `PhaseContract.tick_returned`를 호출하고, 그 안에서 `_world_clock`→boundary._binding→get_settings 등의 RPC/소유권 검증도 수행한다. `TICK_RETURNED.local_s`는 새 시각이 아니라 guard.last_wall이므로485.390148979를 정확한 native 반환시각으로 쓰면 안 된다. native tick/반환후RPC/스케줄링 중 분리된 원인은 UNKNOWN이다. 종료 전 원본에 없는 시각을 만들지 않았다.

Abort 기한485.355409447, 확인 결과 BRAKE_CONFIRMATION_TIMEOUT/NOT_VERIFIED. native 정상 tick 진행 중 새 제동/tick을 겹쳐 보내지 않는 계약을 지켰지만 기한 내 Abort 확인에 실패했다. 직전부터 throttle0/brake1이고 GT속도0이었다는 것은 별도 사실이다. 이를 새 Abort 제동 성공으로 바꾸지 않는다. core exit1, runtime exit1과 DDS 정상 정리 FAIL 유지. 자원 반납·서버exit0·World/Windows/WSL복원은 별도 PASS.

## 사후 처리와 남은 수정

추가 실제시험0. 실제 첫RED/첫GREEN/마지막YELLOW 3개 wire를 신선한 코어에서 각각 재생해 command/target 일치·step1/consume1을 확인했다(역사적 전체 Controller 상태 재현이나 native 지연 재현 주장은 아님). 기존 unknown-native 재호출 금지와 ROS/owner 시계 정지 중 독립 Abort 감시 검사2개PASS. 실행 후 운영소스 변경0.

다음 구현은 미연결 RGB 객체와 실제 가림을 구분할 관측 근거를 생산하고, 안전하게 정지선 상류에서 접근할 수 있는 경로별 지역 권한을 연결하는 것이다. 객체 부재·route point 부족을 자유공간으로 단정하지 않는다. 동시에 기존 PacedWorld/PhaseContract 경계에서 native 반환과 후속 binding RPC 시간을 각각 최소 계측해 0.2초 위반 위치를 확정해야 한다. 이번 원본만으로 임계값 연장·RPC 검사 삭제·비동기 추가 tick을 정당화할 수 없다. 35km/h 및 새 실제시험은 별도 작업이다.
