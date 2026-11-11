# P1C + P1E + F01 공식 오프라인 종단검증

**P1C_P1E_F01_OFFICIAL_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN / M4_INCOMPLETE**

2026-11-09 최신 F01+P1E 미커밋 작업트리에서 수행했다. 세 기능의 정상 요청부터 종료·정리까지 오프라인 연결은 완료했다. 실제 CARLA 주행·ROS2 DDS 통신·인식 정확도·물리 제동 성능은 검증하지 않았다. 이 작업으로 전체 M4를 완료 처리하지 않는다.

## 구현 범위와 재사용한 연결

조사 결과 기존 `autonomy.scenario.pedestrian_moving_lead.v1` 요청에는 이미 `signals`, `selection`, `pedestrian`이 함께 전달되고 있었다. `f01.profile=pedestrian_stop_hold_v1`, `f01.lead_policy=moving_lead_hold_v1` 및 선택된 신호 계획을 그대로 사용했다. 새 wire 버전·정책·Controller·실행기 없이 이 운영 연결을 세 기능의 공식 검증 대상으로 확정했다. 구 F01/P1E/F01+P1E 메시지 의미와 `conflict_stop_diagnostic_v1` 접근 범위는 바꾸지 않았다.

운영 변경은 [`scenario_endpoint_runtime.py`](../../../src/autonomy/adapters/scenario_endpoint_runtime.py) 한 파일이다. 기존 정상 적용의 pending 기록에 `constraint_evidence`를 보관하고 **다음 frame readback 및 END ACK 완료 후에만** `ENDPOINT_OBSERVED_AFTER_READBACK`에 남긴다. 신호 원관측·유효 상태·GREEN2 횟수, 선행차 관측·출처·정지 유지, 보행자 관측 상태·영구 유지 사유, 최종 목표를 구분한다. 제약 이름이 reasons에 있다는 사실을 그 제약만 최종 정지를 결정했다는 뜻으로 해석하지 않는다. 이 기록은 진단용이며 추가 판단 상태 소유자나 제어 입력이 아니다.

실제 운영 호출은 다음과 같다.

1. `prepared_endpoint_sensors` / `BorrowedSensorLease`: 공식 GNSS·IMU·RGB·Radar 생성, 부모·World/session 결속 및 콜백 수집.
2. 기존 FrontPipeline·vehicle/Radar association·ConflictObservationAdapter: 같은 원 RGB의 차량/person 분류와 Radar 근거. `RouteSignalProducer`는 투영 ROI의 합성 raw RGB를 실제 HSV 코드로 판정한다.
3. `ScenarioDdsPeer` → strict codec → 독립 `ScenarioCoreEndpoint` / `ScenarioCoreBridge`. peer와 core의 선택 계획을 따로 복원한다. 외부 통신 Bus만 대역이다.
4. 기존 `RemoteRouteSignals` / `RouteSignals` GREEN2 및 `behavior.decide` → 경로·곡률·목적지 제약 → `MovingLeadHold` → `PedestrianStopHold` → 기존 `Controller.step` **요청당 1회**.
5. 기존 SR session·`EndpointActuation` 최종 적용 → SR 단일 tick → 다음 frame readback / END ACK → F01 센서/평가 속도 정지 유지 확인 → `PEDESTRIAN_STOP_HELD` 정상 종료 제동 확인 → 소유 센서/worker 정리.

peer의 기존 신호 검증기는 core의 GREEN2 증명을 독립 대조한다. 실제 정책 소유자는 core이며 별도 Controller는 없다. 신호의 정적 지도/ROI 결속은 색상 관측을 대체하지 않는다. RGB 신호는 매 프레임, 차량/person 추론은 기존 stride에 따른 원 측정 frame을 유지한다. 서로 다른 합법적 측정 주기를 모두 같은 frame으로 다시 찍지 않는다.

## 정상 흐름 결과

신규 검사: [`test_p1c_p1e_f01_flow.py`](../../../tests/test_p1c_p1e_f01_flow.py). 결과: [정상 종단 원본](flow-02/unittest.log), [readback·ACK 원본 대조 색인](flow-evidence-index.json).

| 독립 세션 | 정상 요청 | Controller.step | 정상 apply | 다음 frame readback | ACK(PARK/BEGIN/END 합) |
|---|---:|---:|---:|---:|---:|
| 신호 정지 → 적색 중 person 위험 | 70 | 70 | 70 | 70 | 210 |
| 녹색 중 person 위험 → 신호 정지 | 71 | 71 | 71 | 71 | 213 |
| 합계 | 141 | 141 | 141 | 141 | 423 |

각 세션의 Controller 인스턴스는 1개이며 모든 정상 요청의 core step/consume/apply는 1회다. 적용·readback 원본의 고유 frame과 ACK_END도 각각 70/71개다. 초기 준비 제동·정상 종료 제동·정리 제동은 위 정상 요청 수와 구분한다.

| 요구 | 확인 결과 |
|---|---|
| A: GREEN2 + 선행차 | 이동·감속·간격 정지·신규 이동 관측 재출발. F01 미발생 상태가 방해하지 않음 |
| B: RED + 이동 선행차 | RED 21표본/1초 동안 target 0/full brake, 앞 범퍼는 정지 경계 전. UNKNOWN 및 첫 GREEN은 정지. UNKNOWN 후 GREEN 횟수 초기화. GREEN2 후에도 정지 선행차가 있으면 정지, 새 안전한 이동 관측 후에만 재출발 |
| C: GREEN + person | 움직이는 Ego의 신규 person/Radar 위험에서 target 0/full brake. 두 속도 ≤0.2 m/s의 합성 정지 1초를 별도 확인 |
| D: 발생 순서 | 적색만으로 F01 held가 설정되지 않음. 적색 중 person 위험과 녹색 중 person 위험을 각각 확인. 이후 RED+선행차 정지, 다시 GREEN2+선행차 재출발+person UNKNOWN에도 F01 held 유지 |
| 종료 | 두 세션 모두 `PEDESTRIAN_STOP_HELD`, Abort 없음, 최종 제동 다음 frame 확인, 소유 센서 모두 정리·worker stop 1회. 빌린 SR Actor는 생존 유지 |

합성 정지 시작부터 최종 제동 readback까지 두 세션 모두 1.10초다. 이는 마지막 normal 정지 유지 1초와 종료 확인을 포함하며 실제 차량의 제동 시간 측정이 아니다. F01 종료이므로 목적지 도착/신호 통과 성공으로 세지 않는다. 원본의 endpoint 평가 `complete=false`는 예상된 별도 판정이다.

## 오류·회귀 및 실행 이력

**고유 15개 최종 PASS, 총 18회 실행(15 PASS / 초기 2 FAIL / 초기 1 ERROR).** 서브케이스 수를 고유 검사 수로 부풀리지 않는다. [정확한 검사 이름·순서·최종 결과](verification-index.json).

- 신호 wire: stale, 관측/pose frame 혼합, GT source, 다른 camera, 다른 계획, 같은 frame 내용 변경 6종. 소비·정상 적용 증가 없이 실패 제동/readback, 재출발 차단. [원본](flow-01/unittest.log)
- 동일 GREEN 원관측 재전송: core GREEN count 1 유지, peer/core 상태 불일치 차단, GREEN2로 승격되지 않음, 실패 제동 확인. [원본](green-06/unittest.log)
- 기존 복합 오류 검사 재사용: 부모·World/session·source 결속, stale/중복 센서 frame, lead/person 다른 요청 혼합, 중복 요청, 단일 core/Controller 소유권, 곡선 lead 금지, 위험한 lead reply cap, 원격 응답 소실·0.201초 지연, readback 누락·불일치. [원본](regression-03/unittest.log)
- 적용 API 예외: 기존 안전 계약대로 **명령 전달 여부 UNKNOWN / 제동 NOT_VERIFIED**. 정상 readback/진단 완료 credit 없음, in-flight 유지, 재시도·추가 tick·재출발 금지. 이 경우를 제동 성공으로 보고하지 않는다. [최종 원본](apply-05/unittest.log)

초기 `flow-01`의 정상 흐름 2 FAIL은 Controller 내부 tuple/Enum과 wire JSON list/string을 비교한 검사 표현 문제다. 실제 wire 표현으로 정규화하여 `flow-02`에서 두 흐름을 통과했다. 초기 `apply-04` ERROR는 API 전달 불명 상태에도 tick/확인 제동을 기대했던 검사 오류다. 기존 정책을 확인하여 기대를 NOT_VERIFIED·재시도 차단으로 수정하고 `apply-05`만 재검사했다. 운영 안전 정책을 약화하지 않았으며 초기 원본은 보존했다.

| 영향 회귀 | 범위 및 결과 |
|---|---|
| F01 단독 | 기존 전체 27 정상 주기 / ACK81 동일 PASS |
| P1E 단독 | 기존 전체 214 정상 주기 / ACK642 동일 PASS |
| F01+P1E | 기존 전체 38 정상 주기 / ACK114 동일 PASS |
| P1C | 서로 다른 실제 형식의 Ego/sensor ID 2세션, 공식 factory·콜백·첫 정상 원격 제동/readback·정리 PASS. 새 세 기능 흐름에서 기존 RED/UNKNOWN/GREEN2·독립 peer 검증을 추가 확인. 759주기 과거 대형 전체 흐름은 반복하지 않음 |

P1A/P1D 전체 검사를 반복하지 않았다. 정책·Controller·codec·경로·센서 생성·기한 운영 소스는 이번 변경 대상이 아니다.

## 보존·한계·종료

[시작 기준](baseline.json), [운영 차이](implementation.diff), [보존 확인](preservation.json). 시작 src/config/tests/scripts 575개 중 **574개 동일**, 운영 1개 변경·신규 검사 1개. Git HEAD/index/staged 동일. 문서는 최신 결과를 앞에 추가하고 과거 본문 바이트를 보존했다. 과거 실패·실제시험 원본을 다시 쓰거나 전수 해시 검사하지 않았다.

정상/Abort 0.2초·guard 0.05초, 차체/충돌/2m 감독, 직선 lead 범위, 목표 20km/h 정책은 유지했다. 실제 CARLA 서버/WSL/ROS2 DDS/UAC 실행·새 실제시험 준비/승인/Run·Git add/commit/push·ZIP 생성은 0회다. 검사 runner는 외부 프로세스·소켓·CARLA Client·실제 ROS import를 차단하며 차단 대상 호출 시도도 0회였다. `offline-*`은 합성 검사 식별자이며 실제시험 Run이 아니다.

World/Actor·Bus·시계·속도/궤적·검출 backend·RGB/Radar/GNSS/IMU 입력은 합성이다. 저장 Town02와 기존 공식 직선 fixture를 재사용했다. 실제 운영 센서 생성자·관측 생산기·codec·core·Controller·actuation·종료 코드를 성공 대역으로 대체하지 않았다. 새 실제 보행자 센서 원본을 확보하거나 실제 인식 정확도를 측정하지 않았다. 처방한 궤적에서 RED 경계를 넘지 않는 목표/명령·감독 연결을 확인했으며 실제 차량 동역학으로 정지선 준수 성능을 증명한 것은 아니다.

원래 LEFT s5 monitor BLOCKED, RIGHT465 관측 결손, R85/35km/h 보류, 20km/h 정속 성능 미달 및 전체 M4 미완료를 유지한다. 이번 세 기능 복합 작업을 종료한다. 실제 통합 검증 결손은 남아 있으며 후속 범위가 정해지기 전 다른 기능이나 실제시험 준비를 자동 시작하지 않는다.
