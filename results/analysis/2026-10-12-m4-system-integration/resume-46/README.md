# M4 재개46 — 기본 비활성 단계 계약 구현 / PARTIAL

**`sr_step_bound_v1`을 구현하고 준비→요청→소비→기존 최종 적용→SR tick→readback 정상 주기를 오프라인 연결했다. 전체 판정은 PARTIAL이다.** 중단 후 제동 API 경계는 연결했지만, 재개45에 제동 확인용 tick/readback의 유한 wall-time 예산이 정의되지 않아 해당 회복 경로를 `BLOCKED_BRAKE_CONFIRMATION_BUDGET_UNDEFINED`로 닫았다. 임의 예산·영구 대기·정상 tick 우회는 넣지 않았다. 실제 DDS/CARLA는 실행하지 않았다.

## 실제 구현과 계획 대조

| 파일·함수 | 구현 및 연결 | 판정 |
|---|---|---|
| 신규 `src/autonomy/adapters/scenario_phase.py`: PhaseContract, PhaseGuard, RemotePhase | SR 측 단일 단계 권한, 고정 deadline, epoch/frame/request, 허가 단일 소비, 원격 지역 lease | IMPLEMENTED |
| PhaseRecord/phase_wire/read_phase, OfflinePhaseLink | 별도 버전 PARK/BEGIN/END 및 ACK; 실제 encode→원격 검증→ACK decode 대역 왕복. 기존 v1/Scenario 제어 payload 불변 | CONNECTED_OFFLINE |
| scenario_dds.py: Peer/Core 생성·observe, Guard.admission/commit_consume | 명시적 계약 선택, 재개38 계산 승인·재개41 소비 확정의 동일 잠금 재사용. codec/코어/IO는 잠금 밖 | CONNECTED_OFFLINE |
| scenario_backend.py: RequestTracker.poll/submit | 새 정책에서만 fixed phase budget과 request binding; 기본 legacy anchor 그대로 | CONNECTED_OFFLINE |
| scenario_session.py: ScenarioSession/ProposalLoop.step/close | 명시적 offline_remote 선택, 기존 이전 readback 후 PREPARE→lease.read→observe→record 순서, 예외 시 기존 owner 제동 | CONNECTED_OFFLINE |
| scenario_runtime.py: PacedWorld.__init__/tick | bound port의 bootstrap/normal tick 승인·시작·반환 receipt. 기존 pacer 대기 뒤 native tick 바로 앞 허가 소비, 추가 ticker 없음 | CONNECTED_OFFLINE |
| scenario_actuation.py: _apply/confirm_previous/emergency_stop | 기존 센서·GT veto·WeatherGate 후 최종 단일 적용 검사. 실제 함수의 control readback 확인 후에만 cycle 종료 ACK | CONNECTED_OFFLINE |
| ControlTap.collect, BorrowedSensorLease.read, FrontPipeline.update | 선택적 PhaseWait, 센서/인지/재확인 모두 같은 준비 budget 사용 | CONNECTED_OFFLINE |
| scenario_detector_process.py: detect/_exchange/_receive | bounded queue 대기·취소, dispatch 직전 및 결과 후 최신 검사. 모델·전처리 변경 없음 | CONNECTED_OFFLINE |
| scenario_ros2_node.py: create_scenario_io | 새 계약이면 실제 rclpy import 전 거부; ScenarioRosIO도 actual API 거부 | ACTUAL_DISABLED |
| 기존 _begin_stop→emergency_stop | 동일 소유자가 full brake를 요청·API 반환 기록. 모르는 in-flight RPC이면 적용 우회도 금지 | CONNECTED_OFFLINE |
| 제동 확인용 SR tick→_finish_stop | 1회 제한 방향은 있으나 유한 wall 예산 미정. 일반 만료 기한으로 확인 성공을 위장하지 않음 | **BLOCKED / MISSING** |

작업 시작 대비 정확한 변경은 `implementation.diff`, 함수 위치는 `source-index.json`, 개별 판정은 `assessment.json` 참조. 기존 Worker와 Controller/Behavior/모델/codec/설정/launcher/공식 SR/XOSC는 수정하지 않았다.

## 시간·소유권 계약

`STARTUP → PREPARE_VERIFY → PREPARE → REQUEST → PROPOSAL → APPLY_IN_FLIGHT → APPLIED → TICK_IN_FLIGHT → READBACK → COMPLETE`이다. `PREPARE_VERIFY`는 별도 예산이 아닌 동일 PREPARE의 live proof 조회 구간이다. Abort는 guard fault에서 단일 파생되며 CLOSED도 영구적이다.

- **PREPARE 총2초 시작:** 기존 bound PacedWorld가 생산한 반환 receipt 및 기존 Actuation의 이전 readback 적합성 확인 직후, live World/소유권 재조회 **이전**. 이후 proof 조회·PARK ACK·현재 센서·인지·재확인이 전부 이 기한에 포함된다. 같은 frame/epoch 재진입·중복 ACK는 latch하며 기한을 갱신하지 않는다.
- **전체0.2초 시작:** peer가 다음 Request ID를 정한 뒤, `ScenarioRequest` 생성·codec·전송 **이전** `begin_request`에서 한 번 확정. BEGIN ACK도 이 안에 포함. 소비/apply/tick 반환/END ACK는 갱신하지 않는다. readback 후 END ACK가 끝나야 COMPLETE, 다음 PREPARE 가능하다. COMPLETE→다음 준비 사이에도 이전 기한이 살아 있다.
- 원격은 PARK 수신부터 지역2초, BEGIN 수신부터 지역0.2초. 실제 request callback pending0.2초도 검사한다. 원격 ACK가 SR 소유자 기한을 연장하지 않는다. 서로 다른 monotonic 절댓값을 빼지 않으며, 100000초 offset 대역도 통과했다. **분산 전역 동시성·실제 ACK 지연은 미검증**이다.
- 기존 `>` 초과 비교와 독립 guard 감시주기0.05초 유지. legacy consume-anchor stream과 새 PREPARE/주기 감독은 **의도된 시간정책 변경**이다. 숫자가 같다고 의미가 같다고 하지 않는다.
- 외부 API/worker 조회는 guard 잠금 밖이다. 계산 입장·소비 확정·명령 승인·tick 허가 소비의 최신 검사와 짧은 상태 변경만 같은 잠금에서 확정한다. 승인 직후 선점되거나 이미 시작한 native apply/tick은 강제 취소되지 않는다. 반환 후 만료면 다음 정상 tick 차단; RPC 예외는 in-flight 불확실성을 남겨 재시도·새 PREPARE 금지.
- 정상 초기 Actor/sensor bootstrap은 기존 STARTUP이며 정상 PREPARE와 별개다. 실제 `WAITING_FOR_FIRST_TICK`/INITIALIZING, full brake와 기존 SR tick 대역을 거쳐 readiness로 진입했다. 다음 frame을 받으려고 현재 frame 센서 대기를 무한히 늘리거나 별도 tick을 하지 않는다.

## 검증 결과

**고유270 PASS = 신규41 + 관련 기존229.** 최종 FAIL/ERROR/SKIP0. `new-12.json/txt`의40개 + `new-13`의 신규 strict binding1개(관련3개 재검증)가 최종 신규41, `legacy-01`의228 PASS와 환경 경로 누락1 ERROR는 원본 유지, 해당1건만 `legacy-02`에서 PASS. 기존 테스트의 기대값·원본 소스는 변경하지 않았다. 전체 프로젝트 회귀는 하지 않았다.

1. `new-13-evidence.json`: 실제 운영 ScenarioSession/ProposalLoop→ScenarioDdsPeer→단일 ScenarioCoreBridge→Tracker 소비→ScenarioActuation.step/_apply→PacedWorld.tick→confirm_previous→END ACK의 **163주기 전체 완료**, frame112727~112889. 정상 적용·readback163, 요청당 step/consume1. 162원본간격과 stride2 원본재사용81개·frame/time/source/4-origin/LeadSelection 불변. Controller 전체 상태=동일 입력 direct 재계산, command/target=저장 원본.
2. 외부 World/차량API·GT 안전자료·센서 lease·ROS API·worker·시계는 명시적 대역이다. 준비 receipt/ACK/permit/readback 생성·검사는 실제 신규/기존 함수가 수행하며 성공 영수증을 직접 주입하지 않았다. GT 대역은 actuator 독립 veto/evaluation에만 공급, core는 원본 센서만 받는다. 차량 궤적·센서 생산시간을 새로 예측하지 않았다.
3. 합성 시간은 request14ms + 적용1ms + tick5ms, ACK/readback0ms. 원본 관측 검증 시작 간격을 준비 여유에 배치했으며 순수 인지시간이라고 부르지 않는다. **실제 처리율/실시간20Hz/차량 성능 결과가 아니다.**
4. `saved-regression.json`: 저장163 command/target·direct Controller상태 동일, 기존 v1 **329표본 바이트 동일**. 표본 수를 검사 개수에 더하지 않았다.
5. `legacy-B-comparison.json`: 기존 정책+원본간격+합성14ms에서 여전히 **56개 뒤 STREAM_TIMEOUT**. 과거 B actual을 PASS로 바꾸지 않았다.
6. 실패 검사: proof 없음/World변경/ACK 누락·중복·다른binding·과거epoch/준비 총2초/BEGIN ACK0.2초/응답소실/소비 이후 만료/명령 변조/apply 중 abort/tick 전후 만료/RPC 불명/중복 tick/readback 값·시간 불일치/workerexit/ROS clock과 독립 monitor/consume 경쟁/늦은 응답/계산 진행 중 NOT_CLOSED. 실제 RPC 취소나 물리 제동으로 해석하지 않는다.

첫 실패는 삭제하지 않았다(`initial-errors.json`). 시스템 임시폴더 권한 오류→프로젝트 내부 임시경로; 대역 collision type_id 누락; 테스트 reply payload 접근; 저장 timestamp 산술 재생 오차→원본 timestamp 사용; foreign ACK 예외 기대/소실 대역 수정; 정상범위 밖 명령 변조 테스트 입력 수정이다. 운영 기준 완화0. A 기존 검사가 과거 resume36 경로에 만든 **이번 PID12768 신규 산출물만** 확인 후 resume46/legacy-A-artifacts로 옮겼으며 과거 파일은 이동·덮어쓰기하지 않았다.

## 취소·중단과 남은 직접 조건

PhaseWait는 bounded queue 대기마다 남은 기한·Abort·worker·그래프·live frame/World/소유권을 검사한다. Sensor/인지 수신 대기와 늦은 결과 거부까지 연결했다. 진행 중 native RPC, 디스크 IO, Python 계산, worker 내부 추론의 즉시 취소는 보장하지 않는다. 소유 worker의 기존 종료·NOT_CLOSED 계약은 그대로다.

중단 후 정상 명령/tick은 latch로 차단되고 기존 SR owner가 full brake API를 시도한다. **제동 확인용 tick wall-time 상한은 재개45·기존 FollowTermination에 없다**(18초는 simulation 관측창이며 회복 wall 예산이 아니다). 사용자 지시 §8에 따라 임의 수치를 만들지 않고 recovery를 BLOCKED로 기록했다. 따라서 전체 `OFFLINE_PHASE_CONTRACT_CONNECTED` 판정은 하지 않는다. 제동 API 반환은 실제 제동/readback PASS가 아니다.

다음 작업 하나: **제동 확인용 단일 SR tick/readback의 유한 종료 예산을 확정하고, PhaseContract/PacedWorld/ProposalLoop._finish_stop에 연결**한다. 이후에만 새 단계 계약의 실제 DDS 왕복·선정 장애 재검증을 위한 제한된 실행 연결을 검토한다. 실제 활성화·자동 fallback 없음.

| C 영향 | 이번 근거 | 앞으로 필요한 범위 |
|---|---|---|
| C01/05 응답소실·늦은응답 | 고정주기 만료/소비0/재진입 차단 대역 | phase DDS actual 별도 |
| C09 worker 종료 | PREPARE 및 consume뒤 apply전 차단 대역 | 실제 소유프로세스 종료 별도 |
| C10 clock 정지 | ROS clock 미사용, 실제 guard thread의 주기 호출을 Event 대역으로 결정적 검증 | DDS clock 연계 별도 |
| C11 callback 점유 | 만료 core결과 소비0 대역 | 새정책 actual 별도 |
| C12 admission 지연 | .201초후 신규 Controller.step0 대역 | 새정책 actual 별도 |
| C02/03/04/06/07/08/13 | 기존 codec/상관관계/경쟁 회귀 + 새 ACK binding/중복/Abort재개 금지 | 이번 actual 반복0, 필요 차이만 후속 선정 |

## 보존 및 범위

HEAD `987261d0b15b31b66ab7511c5124231ab39844e8`. `before.json/before/`는 시작 미커밋 해시·바이트, `implementation.diff`는 **HEAD 전체 diff가 아닌 이번 작업 시작 대비** 변경이다. V1·과거 문서 본문·실제 원본·기존 코드/테스트 보존 결과는 `preservation-check.json` 참조. 최초 실패 기록도 남겼다.

WSL/DDS/CARLA/Client/RPC/실제차량/새추론/UAC/설치/시스템변경/commit/push/Notion **0회**. 이전 실행 승인 재사용0. 실제phase protocol=NOT_RUN, B actual=OPEN, CARLA–ROS2=NOT_RUN, M4=INCOMPLETE. 재개19 FAIL·28 직접 FOLLOW PASS·과거 C actual과 이번 대역 결과를 구분한다.
