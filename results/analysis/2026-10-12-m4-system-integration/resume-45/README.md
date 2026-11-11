# M4 재개45 — B 시간 계약·SR 실행순서 및 오프라인 비교

**B 정상 지속성은 요청 왕복 .2s와 별개인 ‘직전 정상 소비→다음 소비 .2s’ 계약이 원본 관측 일정과 충돌하는 범위까지 확인했다. 다음 최소 해결안은 단일 SR tick 허가와 단계별 유한 감독을 갖춘 `sr_step_bound_v1` 계약의 명시적 구현이다.** 운영 정책은 수정하지 않았으며, 이번 결과는 **OFFLINE_COMPARISON_COMPLETE / IMPLEMENTATION_NOT_STARTED**다.

## 1. 확정한 사실과 미확정 원인

- 현재 peer는 startup 이후 직전 정상 소비를, core는 첫 요청 이후 직전 계산 완료·reply enqueue를 stream anchor로 사용한다. 동시에 요청 시작/수신부터 .2s pending 기한도 적용한다. **두 제한은 같은 의미가 아니다.**
- 0.2s는 일반 ROS2 메시지 결합 감시에서 Scenario 경로로 가져온 기존 설계값이다. 사용자 후속 지시는 이를 유지하도록 했다. 이 수치를 물리 위험·차량 응답에서 도출한 근거는 확인되지 않았다. 근거가 없다고 즉시 완화하지 않았다.
- 실제 B 다섯 번째: publish 간격198.642657ms, 이전 consume→submit186.403837ms. validation 시작의 stream 잔여0.819068ms. callback은 기한 전이었지만 소비 확정 전 timeout. 마지막 예산을 쓴 세부 연산/OS 원인은 **UNKNOWN**이며 anchor 갱신 결함 증거는 없다. 다섯 번째 성공 consume/RTT는 만들지 않았다.
- 원본162 관측 시작 간격 중 .2s초과9개, 최대234.596751ms. 실제 direct apply 간격도 .2s초과9개·최대235.035910ms. A163의 RTT를 B 전체의 실제값으로 복사하지 않았다.
- 공식 SR 함수는 현재 snapshot 처리→tree(센서·인지·코어·안전·apply)→다음 tick 순서다. **RPC 진행 중**과 **반환 후 다음 tick 미발행**을 구분했다. direct 실제163 적용 모두 다음tick보다 앞서며, 해당 tick RPC 최대5.067553ms였다. future remote 시간 보장은 아니다.
- 현재 `ScenarioSession`은 실제 DDS backend를 허용하지 않는다. consume→최종 apply/tick의 wall deadline 연결과 단계 증거는 **MISSING**이다. 기존 independent guard는 fault 의도만 기록하며 owner가 긴 native/RPC 대기에 막히면 즉시 제동을 보장하지 못한다.

세부 계약 표·정확한 시각·함수 호출도: [TIME_AND_ORDER.md](TIME_AND_ORDER.md). 원본경로·해시·줄번호 및 각 clock의 계산: [time-evidence.json](time-evidence.json), [sr-order-evidence.json](sr-order-evidence.json).

## 2. 후보 비교와 선택

| 후보 | 정상 지속성 | 안전/구현 영향 | 판단 |
|---|---|---|---|
| A: 기존 계약 그대로, polling·중복 검증·시험 기록 비용 개선 | callback→소비 여유를 줄일 가능성. 다만 일정한 응답 지연 감소는 `간격 + 다음지연 − 이전지연`에서 소거됨. 162간격 전체 보장 불가 | 수신 event wakeup, 시험용 상태 비교/기록 분리 가능. identity·source·freshness·commit 검사는 남겨야 함. 원본의 마지막 .819ms 원인 확정 안 됨 | 보조 최적화 후보. **이번의 주 해결안으로 선택하지 않음** |
| B: SR 단계 기반 명시적 계약 | 확인된 next-tick 미발행 단계의 센서·인지 대기와 실제 pending DDS를 구분 가능 | PREPARE 총2s·REQUEST 및 적용/tick/readback 고정 .2s, same-world receipt·phase ACK·단일permit 필요. 기존 stream anchor/활성구간이 바뀜 | **선택**. 운영 연결 구현·증거가 확보된 경우에만 활성화 |

후보B는 “요청이 없으면 감시를 꺼도 된다”가 아니다. 준비에도 고정기한과 process/graph/World/소유권 감독이 남고, heartbeat나 READY로 연장할 수 없다. 기존 .2s request 보호와 재개38 계산 진입·41 소비 확정 잠금은 유지한다. 숫자가 같더라도 기존 계약 불변이라고 표현하지 않는다.

한계: 실제 SR 소유권/World 정지 증거·PARK/BEGIN/ACK 비용·cooperative 취소·최종 native 적용 경계는 미구현이다. 모델2s를 전체 주행 중 무보호 대기 허용으로 해석하지 않는다. 단일 SR 스레드 외의 apply/tick을 허용하지 않고, abort 후 제동 확인용 기존 SR tick을 정상 주행 tick과 분리한다.

## 3. 실행 가능한 비교 결과

실행 명령(Windows, CARLA·WSL·ROS2 미기동):

```powershell
& 'D:\CARLA\client-check\Scripts\python.exe' -X utf8 -B 'results/analysis/2026-10-12-m4-system-integration/resume-45/evidence.py'
& 'D:\CARLA\client-check\Scripts\python.exe' -X utf8 -B 'results/analysis/2026-10-12-m4-system-integration/resume-45/complete_evidence.py'
& 'D:\CARLA\client-check\Scripts\python.exe' -X utf8 -B 'results/analysis/2026-10-12-m4-system-integration/resume-45/check_model.py' --model-only
```

근거 생성기는 원본 보호를 위해 exclusive write다. 이미 존재하는 evidence JSON을 덮어쓰지 않는다. 검사는 시도별 번호를 새로 부여한다. live import 차단기(`carla/rclpy/srunner/rfdetr/torch`)가 있으며 모델은 실제 코어·codec·DDSPeer/Core의 대역 IO만 쓴다. 공식 `_tick_scenario` 함수는 AST 추출 후 의존성을 대역으로 주입했고 공식 모듈을 실제 실행한 것이 아니다.

| 비교 | 입력/일정 | 결과 | 해석 |
|---|---|---|---|
| 현재 계약 그대로 | 원본163/162간격, 합성 요청처리14ms 고정 | 56개 완료 뒤 57번째 요청 전 STREAM_TIMEOUT | 실제 B의4개 완료를 재현한 결과가 아님. 지연 개선만으로 남는 생산 간격 제약을 보이는 대조군 |
| 새 phase 후보 모형 | 동일163/162간격, 합성처리14ms·최종검사1ms·tick RPC5ms | **163개 명령·목표=저장원본, Controller 상태=direct 재계산**, step/consume각163회 | 비활성 모델의 조건부 결과. 새 실제 DDS/B/차량 PASS가 아님 |
| 기존 B 시각 guard 재계산 | 원본 peer 동일clock 사건 | validation 시 허용, 실제 fault 시 STREAM_TIMEOUT | 가상의 성공 소비 없음. 기존 timeout 적절성 확인 |

원본 stride2 재사용81개와 모든 원본 frame·simulation stamp·4-origin/LeadSelection을 유지했다. 코어/Controller를 단순 계산기로 대체하지 않았다. 각 정책당 기존 단일 ScenarioCoreBridge를 사용했고 별도 direct 인스턴스는 비교용이다. 모형은 위 두 정책을 **서로 다른 오프라인 실험**으로 실행했다.

모형의 가정은 공개했다: fake monotonic, synthetic World proof, 실제 존재하지 않는 phase ACK의 정상 수립, 일정한14ms 전송·처리,1ms 최종검사,5ms tick. 이 가정은 정상 일정에 대한 논리적 양립 가능성을 확인할 뿐 actual 완료 가능성·최고속도·실시간 처리율을 증명하지 않는다. request publish 사이 간격을 압축하지 않았고 원본 simulation 시간을 재작성하지 않았다. 제안 모델의 anchor 변경은 명시적 계약이며, 기존 정책을 잠깐 끄고 PASS로 만든 결과가 아니다.

최종 고유 **43 PASS = 신규 모형/공식순서20 + 기존 admission/consume 관련23**, FAIL/ERROR/SKIP0. 마지막 모델20은 `tests-04.json`; 관련23은 `tests-03.json`의 동일 원본 검사다. 중복 실행은 개수에 더하지 않았다. 첫38검사 중37PASS/1FAIL은 이미 종료한 worker에도 stop1회를 기대했던 신규 테스트의 오류였다. 기존 소유권 계약에 맞춰 stop0·EXIT_FAILED 유지로 고쳤고 `tests-01.txt`/`analysis-errors.json`을 보존했다. 분석기 첫 encoding 이름 오류도 기록했다. 운영 오류 수정/정책 변경은 없다.

핵심 검증: 긴 준비1.453s/2s초과, frozen simulation/ROS clock 중 독립기한, 잘못된 World·tick-in-flight·owner·parent·worker·graph·phase ACK, 응답 소실/지연/중복/다른 frame, callback 점유·decode 만료·소비 직전 만료, consume 뒤 apply 만료, 정상 permit 없는 tick 차단, 미래 센서 대기 교착, owner brake→별도 확인tick→readback→stop, 자동재개 금지·정리 단일책임. 실제 thread 경쟁은 기존 admission/consume 검사로 확인하되 phase의 전체 멀티프로세스 경쟁은 **NOT_RUN**이다.

## 4. 다음 구현과 actual 진입 조건

[IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md)에 파일·함수·필요 상태·실패 처리·C영향표를 확정했다. **첫 파일은 신규 비활성 `src/autonomy/adapters/scenario_phase.py`(현재 없음)**이며, 이후 기존 guard/tracker/Session/PacedWorld/Actuation·유한취소 경계에 명시적으로 연결한다. 기존 core·모델은 바꾸지 않는다.

변경 후 실제 재검증 대상은 시간·단계 의미가 달라지는 C01/05/09/10/11/12 중심이다. 나머지는 codec·binding·중복·latch 오프라인 회귀와 실제 변경 범위로 판단한다. C12의 과거 actual은 늦은 계산 **진입** 차단만 검증했고 진행 중 계산 강제취소는 아니다. C11 과거 startup 원인은 UNKNOWN, 누락 후 준비 회복 actual은 미관측 상태를 유지한다.

직접 차단: phase 메시지·permit **MISSING**, actual World quiescence/tick receipt **MISSING**, sensor 기다림의 cooperative fault 처리 **MISSING**, 소비 후 적용/tick 재검사 **MISSING**, 실제 새 계약 DDS/차량 지연 **NOT_RUN**. 따라서 **B actual OPEN / CARLA–ROS2 NOT_RUN / M4 INCOMPLETE** 유지. 다음 작업 하나는 권장 계약의 최소 오프라인 구현이며 추가 장애 사례를 늘리거나 실제시험을 지금 실행하지 않는다.

## 5. 변경·보존

새 분석 폴더의 모형·검사·문서와 HANDOFF V2/M4 보고서/STATUS/NEXT_ACTIONS/개발일지/결정기록만 변경했다. `src/`, `scripts/`, 기존 `tests/`, 설정·공식 SR·원본 XOSC는 변경하지 않았다. HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지, 기존 미커밋 보존. V1·기존 문서 본문·과거 실제 원본의 hash/readback 결과는 `preservation-check.json` 참조.

WSL/DDS/CARLA/RPC/SRactual/추론/차량적용/UAC/설치/시스템변경/commit/push/Notion 모두0. 재개28 PASS, 재개19 FAIL, 재개39 B 예상 안전중단 및 정상 지속 실패, C01~13 각 실행 버전의 근거를 소급 수정하지 않았다.
