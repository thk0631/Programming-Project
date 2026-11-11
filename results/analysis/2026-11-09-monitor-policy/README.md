# 원래 LEFT 목적지를 유지한 monitor 배치 정책

- **MONITOR_POLICY_OFFLINE: IMPLEMENTED_AND_VERIFIED**
- **ORIGINAL_LEFT_ENDPOINT_BINDING: BLOCKED — SAME_LANE_CENTERLINE_ROOM_INSUFFICIENT**
- **ACTUAL_NOT_RUN**. 원래 road5/lane1/s63 → road8/lane1/s5 생성 문서·목적지 불변. s18로 대체하지 않았다. 일반 배치 함수만 추가했고 ROS2/SR·단일 코어/Controller·wire schema·센서/phase/제어 writer는 그대로다.

## 역할과 실제 의존성

`SavedRouteBinder.select → load_selected_map_route → PreparedMapRoute._initialize → PreparedEndpoint.stationary_actor → create_prepared_endpoint_session/EndpointActuation`에 monitor transform과 배치 근거가 결속된다. 독립 JSON 복원은 binder를 재계산해 transform/정책/근거 변조를 거부한다. plan 생성 후 변경은 기존 verify_integrity로 거부한다.

monitor는 SR 소유 두 번째 차량으로 XOSC의 lead 위치, Actor ID/소유권/동일 frame, 충돌·간격 감독에 필요하다. `EndpointActuation._check_initial_gap`은 위치0.5m·heading0.05rad 이내를 요구한다. `_minimum_gap`은 회전 경로에서 Ego 축 종방향 값 대신 기존 `footprint_gap`의 평면 차체 간격2m를 사용한다. `ScenarioSession` endpoint 분기는 lead readiness를 요구하지 않고 `bridge.observe(estimate,None,...)`로 전달한다. `BorrowedSensorLease`는 여전히 RGB/Radar를 수집하지만 monitor GT를 선행차 인지나 종점 성공 입력으로 주입하지 않는다. `EndpointCompletion`은 별도 센서/GT 종점·속도·1초 정지 계약이다. 따라서 monitor를 단순 None/무한gap으로 제거하는 것은 현재 SR/감독 계약 변경이다.

기존 종점 뒤 **8m는 배치 선택값**이다. 같은 차로·section/교차로 조건·8개 차체 꼭짓점/route strip·2m·초기 위치/heading 오차는 보호 조건이며 유지했다. 제어/Abort0.2초·guard0.05초·단일 tick·GREEN2·120초 창 불변.

## 최소 구현

`src/autonomy/adapters/generated_route_binding.py:SavedRouteBinder.monitor_selection`을 추가해 `analyze`의 고정8m 선택을 대체했다. 같은 차로의 종점 이후 구간만 사용하며 lane+1은 **s 감소** 방향이다. 후보는 8m 우선, 이후0.25m 간격의 오름차순, 도로 끝 미포함, 첫 통과 후보 선택으로 결정론적이고 유한하다. 모든 후보와 거부 이유도 기록한다. 검색을 다른 차로로 넓히지 않는다.

- 역사적 Lincoln MKZ 차체8점을 재사용해 기존 `body_geometry`와 `footprint_gap` 호출. 새로운 차량 치수를 만들지 않았다.
- monitor의 각 꼭짓점에 위치0.5m + 회전 변위 상한 `max_corner_radius×0.05 = 0.130939m`를 반영한 보수적 외접 영역을 검사한다. `project_to_road=False`로 끝/다른 차로 이탈을 숨기지 않고 road/lane/section/비교차로 일치를 확인한다.
- 전체 Ego 경로 표본의 차체 간격을 확인한다. 양쪽 오차1.261879m와 인접 경로표본 사이 이동·yaw 변위 상한0.877850m를 빼서 보수적 최소 간격을 구한다. 이는 처방 경로 보간의 정적 여유이며 실제 주행의 위치/자세/동역학 보장이 아니다. 현재 Actor는 실행 시 계속 재검사해야 한다.
- 배치 정책/선택 transform/최소여유/원래 generation·map·실측차체 출처가 기존 evidence_binding과 계획 hash에 포함된다. 새 wire/실제승인/Run은 만들지 않았다.

## 원래 s5의 거부 근거

[원래 LEFT 분석](monitor-02/binding-evidence/original-LEFT.json), [부등식 근거](monitor-01/binding-evidence/necessary-straight-center-bound.json).

road8/lane1 마지막5m는 저장지도상 직선이며 진행방향은 s 감소다. 종점 s4.999995에서 같은 차로 뒤쪽 중심까지의 가능한 거리 상한은 **4.999995m**이다. 기록 차체 앞2.439902m·뒤2.452480m, 길이4.892382m이므로 중심선·동일 heading의 **오차0만으로도 필요한 중심간격6.892382m > 4.999995m**이다. 양 차량0.5m 위치오차를 반영하면7.892382m로 최소2.892386m 부족하다. monitor 앞차체가 도로 끝을 넘지 않아야 하는 조건까지 적용하면 여유는 더 줄어든다.

0.25m 간격19후보 중 오차 차체가 같은 차로에 남는7후보는 monitor s3.249995~4.749995이고 모두 Ego 종점 차체와 겹쳐 명목 최소간격0m다. 다른 후보는 차체/오차영역 이탈이다. 원래 start/goal·문서hash 불변을 검사했고 선택은 차단했다. **이 부등식은 현행 같은 차로 중심선 배치의 불가능 근거다. 임의 lateral/yaw 배치를 포함한 모든 연속 공간의 불가능성 증명으로 확대하지 않는다.** 원래 s5 full E2E는 실행하지 않았다.

## s18 보조경로 및 집중 검사

[보조 선택](monitor-01/binding-evidence/supported-selection.json), [공식 종단](monitor-01/binding-evidence/bound-left-e2e.json).

기존 s18 경로 문서는 그대로다. 옛8m 후보의 명목간격3.107620m/위치오차만 반영2.107620m 근거는 보존한다. 이번 heading·표본 사이 변위까지 포함한 하한은0.967891m이므로 옛 위치를 새 증거로 무리하게 승인하지 않았다. 새 선택은 **종점 뒤9.25m, monitor s8.749994**, 명목 최소간격4.357620m, 오차/보간 반영 **2.217891m**, monitor 차체 strip 여유1.081558m, 경로 최소여유0.749739m다. 기존 성공 결과를 실패로 소급하지 않고 새 선택 문서로 분리했다.

보조경로는 기존 공식 factory/collector/신호생산/독립 peer-core JSON/codec/단일Controller/종료 코드를 통해 **414 request/step/consume/apply/readback·ACK1242**, 종점0.20m앞1초·최종 제동·소유 센서 정리를 통과했다. 외부 World/Actor·처방운동·RGB/모델·Bus/worker는 합성이며 실제 DDS·물리 폐루프가 아니다. 원래 s5 성공으로 세지 않는다.

고유5검사 최종PASS / 메서드6회 실행. 최초 monitor-01은4PASS+1ERROR(exit1): 검사 코드가 기존 address 배열을 dict로 읽은 오류였다. 해당 검사만 수정해 monitor-02에서PASS(exit0); 운영 기준을 완화하지 않았다. 원문 로그/summary/source-manifest 보존. 새 검사3개와 기존 실제지도 차체·1.9m거부/2.1m허용·공식 종단2개만 수행했다. 정책/transform/근거 변조, 방향, 원래 목적지 유지, 독립 복원/재현과 RIGHT465 독립 차단을 확인했다.

## 남은 결손과 최소 대안

[RIGHT](monitor-02/binding-evidence/original-RIGHT.json)는 monitor와 **UNBOUND_SIGNAL:465**를 독립 유지한다. 465 원본 재검색·모델추론을 하지 않았다. 현재 Actor/카메라·가림·실제 센서/차체 재결속, 실제 DDS/제동은 미검증이다. 과거 P1A/P1E actual 및 P1A20 정속미달·P1C 신호복원FAIL·M4미완료/보류 이력 유지.

**다음 별도 설계 후보 하나:** Ego 목표/경로는 그대로, monitor만 검증된 하류 연결 차로에 두는 역할별 배치·허용 corridor 계약. monitor는 인지 lead 필수입력이 아니지만 SR 두Actor/충돌·간격 감독에 연결돼 있으므로 비배치모드보다 기존 소유권을 유지하기 쉽다. monitor용 차체 corridor와 신호/지도/거리 증거를 별도 검증해야 하며, 현행 같은 차로 계약을 바꾸는 작업이므로 이번에는 적용하지 않았다. 가짜gap/임의목적지/안전기준 완화로 우회하지 않았다.

기존 미커밋·원본/HEAD/index 보존은 [preservation.json](preservation.json), 이번 [최소 diff](implementation.diff) 참조. 실제 CARLA/Client/RPC·WSL·DDS/SR·UAC·새 실행준비·Git 변경·설치·ZIP 생성0.
