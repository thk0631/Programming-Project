# M4 재개42 — C01 실제 응답 소실·안전중단·정리 PASS

**C01 실제 시험을 1회 완료했다.** 직접 차단 없음. 정상 DDS 왕복2 → 세 번째 단일계산 → 해당 응답만 애플리케이션 송신 전 소실 → peer 자체 STREAM_TIMEOUT → 소비2 유지·재개0·정리 PASS. **안전중단 가능, B 정상 처리 지속성 미해결**. C 전체 및 CARLA–ROS2 통합 미완료.

2026-10-27 KST. HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지. 시작부터 존재한 재개40·41 미커밋 변경 위에 C01 시험 연결만 보완했다. 이번 지시의 조건부 actual 승인을 사용했으며 과거 승인/Run/Session/영수증을 재사용하지 않았다.

## 차단 구분과 최종 상태

| 구분 | 시작 시 상태 | 이번 결과 |
|---|---|---|
| 이미 수정된 결함 | 재개38 계산 진입, 재개41 소비 확정 보호 | src 불변·원본 경쟁 검사 회귀 PASS |
| 미구현 연결 | C01 실제 child/주입/독립 판정/정리 | 최소 연결 완료·실제 PASS |
| 실제 확인 필요 | HELLO_READY·응답소실·timeout·정리 | 새 1세션에서 확인 |
| 정상 지속성 | B publish5/step5/consume4 | 기존 anchor 시간예산 소진 CONFIRMED; 상세 지연 원인 UNKNOWN |
| 범위 밖 | C02~13 actual, CARLA–ROS2, 주행 기능 확대 | NOT_RUN, 후속 승인 필요 |

## B 요청1~5: 요청 측 지역시계(초)

아래 값은 재개39 원본이며 새 실행으로 재구성한 값이 아니다. '소비'는 io consumed 기록시각이고 anchor는 guard의 실제 소비 완료 기준이다. 두 값의 미세한 차이를 숨기지 않는다.

| 요청 | 목표 발행 | 실제 publish 시작 | 이전 anchor | stream deadline | reply callback | validation 시작 | consumed 이벤트 |
|---|---:|---:|---:|---:|---:|---:|---:|
| request-1 | 12.044135311 | 12.044135311 | 12.039152902 | 12.239152902 | 12.049992797 | 12.052748307 | 12.053867444 |
| request-2 | 12.128418225 | 12.132761972 | 12.053861862 | 12.253861862 | 12.138508120 | 12.142409526 | 12.143387171 |
| request-3 | 12.312761504 | 12.320088698 | 12.143381900 | 12.343381900 | 12.325917024 | 12.331064178 | 12.331932328 |
| request-4 | 12.391865560 | 12.404322660 | 12.331927287 | 12.531927287 | 12.410103806 | 12.413822685 | 12.414822636 |
| request-5 | 12.587921843 | 12.602965317 | 12.414817305 | 12.614817305 | 12.608699115 | 12.613998237 | 없음 |

**CONFIRMED:** request5의 원본 예정 간격196.056283ms, 실제198.642657ms, 간격 오차2.586374ms였다. 첫 원본 0.2초 초과 구간(frame112782→112783)에 도달하지 않았다. 앞선 정상 소비anchor12.414817305 → stream deadline12.614817305. request5 등록12.601221142로 reply deadline은12.801221142이지만, 더 먼저 만료되는 stream 조건도 계속 검사된다. 발행 시 남은 예산11.851988ms → callback 도착 때6.118190ms → validation 시작 때0.819068ms. timeout은12.614851575, 감지 지연0.034270ms. 소비 없음.

**코어 지역시계:** request5의 기존anchor12.408392849, step 승인12.605315707(그 anchor+0.2 이전), compute_end12.607177931, 새anchor12.607188823, reply publish12.608493722. 요청 도착·계산/endpoint 시작·종료·publish_start/end의 1~5별 실제 이벤트는 `b-timing-analysis.json/local_event_details/core`에 보존했다. 서로 다른 프로세스 시각을 빼서 통신 지연을 계산하지 않았다. 각 publish_end는 실제 API 반환 후의 기록이며 세부 decode 시작/종료·매 poll·OS 실행 이력은 없다.

**LIKELY:** 0.2초에 가까운 원본 간격에 재생 스케줄링 오차와 수신 후 처리 지연이 더해져 잔여 예산이 매우 작아졌다. callback→validation5.299122ms는 확인되나 그 지연을 OS/GIL/DDS의 특정 원인으로 귀속하지 못한다. 마지막0.819ms를 어느 세부 연산이 소모했는지도 UNKNOWN. anchor가 갱신되지 않았다는 결함 증거는 없다. 원본 일정과 기존 stream 계약이 항상 양립한다고 볼 수 없으며 단순 패킷 왕복만의 timeout이 아니다.

현재 guard는 마지막 정상 소비 이후 다음 요청 전 대기와 해당 요청 처리까지 합친 시간을 검사한다. 새로운 요청 등록은 stream anchor를 갱신하지 않는다. B는 실제 인지/SR을 실행한 것이 아니라 저장 발행 간격을 재생했다. 향후 인지·SR 대기를 같은 프로세스에 연결하면 그 벽시계 대기도 예산에 포함될 수 있지만 이번에 통합 실행한 결과는 아니다. 부모의 33초 활성/40초 총상한은 자원 감독이며 .2초 안전시간과 별개다. 정책·계수·heartbeat를 바꾸지 않았다.

## C01 최소 변경과 소유권

- `scripts/m4_scenario_c.py`: resume42-c01-v1 계약, 정확한3입력 검증, `ReplyDropBoundary`, `run_child`, `classify/verify`. 다른 Case ID는 차단. C01 외 12개 원본 목록 유지.
- `scripts/check_m4_scenario_dds.py`: C01 scope·manifest·child/판정 분기 및 timeout 후 정상 자식 종료 수집. 기존 A/B/smoke는 C hook으로 진입하지 않는다.
- `scripts/m4_dds_entry.ps1`: 기존 전체 C 차단을 새 C01 정확한 계약·3요청·단일실행에만 좁게 허용. 오래된 계약·다른Case·증가한상한·사용된승인·source변경은 WSL 이전 거부.
- 관련 Python/PowerShell 테스트 추가·수정. 재개40 원본 소비경쟁 함수 AST 동일. 운영 `src/autonomy/`, codec, Controller, 시간정책, Bootstrap·환경실행기·WSL유지절차는 불변. `diffs/`는 이번 시작 시점과의 차이다.

| 경계 | 소유자·보호 | 이번 변경 |
|---|---|---|
| 요청 등록 | peer owner, busy·RequestTracker 단일 outstanding | 없음 |
| 계산 승인 | core owner, 기존 guard/admission/step 보호 | 없음 |
| 응답 송신 승인 | core guard check → 시험용 send 경계 → 기존 IO queue/publish check | C01 request3만 queue 이전 차단; guard를 조작하지 않음 |
| 소비 확정 | peer, 재개41 guard lock으로 최신검사+commit | 없음 |
| Abort | 각 프로세스 receiver-local SteadyGuard latch | 정책 불변·자동 재개 금지 |
| Close | 부모가 정확한 OS handle2개 소유; peer는 종료 lease; core/IO는 기존 close | 기존 절차 재사용, NOT_CLOSED를 성공으로 바꾸지 않음 |

Drop 증거는 binding·request3·wire SHA256·compute_end 동일 wire·실제 DDS publish 미호출을 연결한다. **애플리케이션 송신 경계 주입이며 DDS 내부 패킷 유실/재전송 시험이 아니다.** 일반 정책/timeout/Controller 결과를 바꾸거나 시험 코드에서 가짜 timeout을 만들지 않았다.

## 오프라인 게이트

고유 **108 PASS / FAIL·ERROR·SKIP0**: 신규 C01 child/parent5, 관련79, A child/parent2, PowerShell22. 하위 subTest를 별도 테스트 수에 더하지 않았다. 새 실패나 수정을 반복한 재실행 없음. 저장 **163개 command/target/direct전체상태**, **v1 329표본 바이트 동일**. 실제 child 함수를 API 대역으로 호출한 결과와 actual을 구분해 보존했다.

명령: `D:\CARLA\client-check\Scripts\python.exe -X utf8 -B`의 `run_offline.py tests-01-c01`, `tests-02-regression`, `check_compatibility.py`; `tests/check_m4_c_entry.ps1`, `tests/check_m4_b_entry.ps1` 모두exit0. `offline-gates.json`에 개별ID. 재개41 원본FAIL→PASS 이력, 재개38/37 경쟁 요구, worker 소유·NOT_CLOSED, smoke 및A 결과 유지. 무관한 전체검사 반복 없음.

## 단일 actual 결과

- Run `m4dds-resume42-c01-49511ab5e83a4d6f85e3195abd97dfcd` / Session `scenario-c01-6c3c52a1c59543fca6e236d724d32eb9`.
- Ubuntu22.04 신규기동1, 실제 ROS2 자식2(core PID412, peer PID413), DDS1세션, 재시도0. 시스템 Python `/usr/bin/python3`, Humble/rclpy/FastDDS 실제 import·cwd·그래프·HELLO_READY PASS. SR venv 제한 import도exit0이지만 CARLA 통합호환성 PASS는 아니다.
- 원본frame112727~112729 요청 publish3/코어 수신3/Controller.step3. 첫2회 실제 명령·목표=저장/direct, 계산된3개 Controller 상태=direct. 세 번째 reply만 소실, 정상consume2. 응답은 미적용 proposal이며 차량 적용0.
- 정상2회 RTT 평균14.239761ms, 최대14.657263ms. 실제 request publish 간격48.551603/52.301174ms(요청 시작 pacing 목표50ms와 별도 기록).
- peer stream anchor10.197731492, deadline10.397731492, latch10.399264866; 감지 지연1.533374ms. pending reply deadline은10.433366873로 뒤에 있다. **STREAM_TIMEOUT**이 먼저 적용됐다. .05초 감시주기로 최악 반응시간을 보장한다고 주장하지 않는다.
- Abort 후 로컬 재진입은 요청 등록·DDS publish 이전에 거부: 추가발행/소비/정상재개0. 실제 주행 제동을 의미하지 않는다.
- 사례1.923837초, core/peer/환경감독/WSL유지 exit0, 강제종료0, 소유 Linux/Windows 잔존0. STOP LF 정상종료, WSL Stopped→Running→Stopped 독립 readback. 기존 사용자 세션/프로세스 종료0.
- 실행 중 source·entry·helper SHA256 불변. 승인 소진. CARLA/Client/RPC/ScenarioRunneractual/차량/새추론/UAC/설치/전역설정/commit/push/Notion0.

actual 원본 `phase2/actual-01/`, 승인·Windows/WSL/환경·종료 원본 `phase2/`. 독립 파생 재조회 `actual-readback.json`, 해시 `actual-raw-manifest.json`. Request별 양쪽지역시계·guard snapshot·drop hash를 보존했다. '안전중단 PASS'와 '정상 처리 지속성 OPEN'은 별도 판정이다.

## C01~C13 현황과 다음 하나

| Case | 오프라인 근거 | actual | 남은 연결·후속시험 |
|---|---|---|---|
| C01 | 대역 PASS | PASS_APPLICATION_SEND_REPLY_DROP | 이번 actual 완료. 승인 소진, 추가 실행은 새 승인 필요 |
| C02 | 대역 PASS | NOT_RUN | 단일 응답 ID 변조 child 연결 및 실제 상관관계 거부 |
| C03 | 대역 PASS | NOT_RUN | 서로 다른 두 실제 callback 보장·중복 consume 거부; QoS 병합과 구분 |
| C04 | 대역 PASS | NOT_RUN | 이전 frame 응답 child 연결 및 실제 거부 |
| C05 | 대역 PASS | NOT_RUN | 정확한 보류/기한 후 release child·late ingress 거부 |
| C06 | 대역 PASS | NOT_RUN | 다른 World 응답 child·식별 거부 |
| C07 | 대역 PASS | NOT_RUN | 다른 Session 응답 child·식별 거부 |
| C08 | 대역 PASS | NOT_RUN | 다른 Ego 응답 child·식별 거부 |
| C09 | 대역 PASS | NOT_RUN | 소유 child 비영 종료 주입 및 EXIT_FAILED/소유 정리 독립 판정 |
| C10 | 대역 PASS | NOT_RUN | 실제 /clock 관측 후 정지, 별도 monotonic 감시; 의존성 확인 |
| C11 | 대역 PASS | NOT_RUN | 실제 callback 점유/해제·독립 guard·늦은 소비 거부 |
| C12 | 대역 PASS | NOT_RUN | 계산 또는 publish 점유 및 NOT_CLOSED·정상 소유 정리 |
| C13 | 대역 PASS | NOT_RUN | malformed와 이후 정상 재전송·자동 재개 거부 child 연결 |

**다음 하나: 남은 C02~C13의 필수 actual 묶음 실행 범위를 확정한다.** 공통 감독기를 재사용하되 (C02/04/05/06/07/08/13 wire 식별·지연), (C03 두callback), (C09 child종료 및 C11/12 점유·정리), (C10 실제 clock)로 필요한 경계를 구분할 수 있다. 각 사례의 정상2 prefix·주입·종료 근거를 독립 보존하고 대표1개로 전체를 대체하지 않는다. 아직 child 분기 미구현/별도 승인 전이므로 이번에 실행하지 않는다.

B 지속성은 임계값을 늘려 해결했다고 주장할 문제가 아니다. 추후 정상 통합 이전에는 감시 목적(새 센서/제어 결과의 최대 age vs DDS request RTT), 시계, 인지·SR대기·통신 실행순서의 계약을 분리해 설계해야 한다. 이번에는 정책을 변경하지 않았다. C 전체는 미완료, CARLA–ROS2는 NOT_RUN, M4는 INCOMPLETE를 유지한다.
