# M4 재개40 — C 장애 주입 오프라인 준비 / PARTIAL

기존 C01~C13을 실제 Scenario DDS 경계에 대응시키고 통신 대역·판정기·실행 차단을 구현했다. **새 안전 요구검사 1 FAIL이므로 실제 C는 NOT_READY**다. WSL/실제 DDS/CARLA/추론/차량 적용/UAC/설치/commit/push/Notion 실행은 모두 0회다.

작업일: 2026-10-27 Asia/Seoul. 시작 HEAD `987261d0b15b31b66ab7511c5124231ab39844e8`, 시작 작업 트리 clean. 이전 GitHub/Notion 동기화는 저장 영수증만 읽었으며 이번에는 원격 동기화를 반복하지 않았다.

## 가장 중요한 결과

`RequestTracker.consume()`가 시간검사 후 소비 확정 전 멈추면, 독립 `SteadyGuard`가 timeout을 확정한 뒤에도 정상 소비 집계가 증가한다. 정상 2개 뒤 세 번째 계산·응답을 준비하고, **소비 직전 정지 → timeout latch → 재개**를 명시적 Event로 재현했다. 소비 기대 2, 실제 3으로 FAIL. 이후 `guard.complete()`가 예외를 내므로 `ScenarioDdsPeer.observe()`에서 반환된 정상 명령은 0개다. **만료 명령이 실제 차량에 적용됐다는 증거는 아니다.**

운영 안전 코드를 임의 수정하지 않았다. 새 검사를 expectedFailure/skip으로 돌리지 않았고, 같은 실패를 최종 검사에도 유지했다. [정확한 재현·최소 수정 제안](SAFETY_DEFECT.md) 참조.

## 구현

| 파일 | 함수·변경 |
|---|---|
| `scripts/m4_scenario_c.py` | `CASES/plan`: 원본 13사례 복원; `WireFault`: 새 세션에 한정한 1회 응답 소실·지연 보류·복사 변조; `assess`: 장애 주입/안전/상관관계/종료 판정 분리; `validate_actual`: C 실행 차단 |
| `scripts/check_m4_scenario_dds.py` | `main --offline-c-plan`, `validate_approval/run_child/verify_results` C 차단, `source_manifest`에 보조 코드 추가. 정상 A/B/smoke 루프 변경 없음 |
| `scripts/m4_dds_entry.ps1` | `New-DdsEntryPlan`: C profile을 WSL 시작 전 명시적으로 차단 |
| `tests/test_scenario_dds_c.py` | HELLO/READY 대역, 정상 prefix·wire 장애·식별 거부·시간/소비 경쟁·worker 소유권 검사 |
| `tests/check_m4_c_entry.ps1` | C01/C13/ALL 모두 실제 준비 이전 차단, PowerShell 문법 검사 |

`src/autonomy/`, Controller, Behavior, 센서/모델, WeatherGate, codec/v1, 단일 core·tick·actuation 경계, .2초/.05초/`>` 기준은 변경하지 않았다. `diffs/`와 `source-manifest.json` 참조.

## 검증 결과

최종 고유 **205개 중 204 PASS / 1 FAIL / ERROR·SKIP 0**. Python 176개(175 PASS/1 FAIL), PowerShell 29 PASS. 전체 실행 횟수 249개 중 재실행 중복 44개를 따로 집계했다. 별도 저장 데이터 비교는 테스트 개수에 추가하지 않았다.

- 기존 163개 command/target 및 direct Controller 전체 상태 동일, v1 329표본 바이트 동일.
- 기존 A163 child/parent 실제 코드 루프를 ROS API 대역으로 실행한 2검사 PASS. 실제 ROS 프로세스가 아니다.
- 기존 B 원본간격 대역·smoke·재개37의 동일 두 요구·재개38 admission 보호 PASS.
- C01 응답 소실: 계산3/소비2, timeout 후 신규 발행·소비 차단.
- B 유사 사건 순서: 정상4 → 다섯 번째 기한 전 계산 → peer STREAM_TIMEOUT → 늦은 응답 거부. 계산5/소비4, 이후 계산·명령 반환·자동 재개0. 실제 B의 내부 시각이나 미관측 이벤트를 생성한 것이 아니다.
- C02~08 식별·중복·역행, C13 malformed 후 재개 차단 PASS. 잘못된 binding은 codec에서 예외 → peer abort로 연결된다.
- C09 worker 비영 종료는 감지되지만 원래 `EXIT_FAILED` 및 정리 오류 상태를 유지한다. 예상된 종료코드라는 이유로 정상 exit0로 바꾸지 않는다.
- C10은 ROS 시간 변화가 없는 대역/독립 감시 검사다. 실제 `/clock` 두 번 발행·양쪽 readback은 NOT_RUN.
- C11/C12 callback/publish 점유 중 감시와 늦은 소비 차단 확인. 이미 진입한 native publish의 취소 보장은 아니다. 계산 중 close는 `CORE_CALL_STILL_RUNNING / NOT_CLOSED` 유지.
- **소비 확정 경쟁 1 FAIL**은 별도 안전 결함이며, 위 PASS로 상쇄하지 않는다.

검사 선택·개별 ID·중복 집계: `test-summary.json`; 최초/최종 로그: `tests-01~07.*`; 저장 비교: `saved-regression.json`; A 대역: `a163-driver-tests.*`; PowerShell: `ps-c-01/`, `ps-b-01/`, `ps-smoke-01~02/`.

실행 명령은 `D:\CARLA\client-check\Scripts\python.exe -X utf8 -B` + `run_offline.py tests-04 ...`로 기록했다. `tests-04` exit1(요구검사 FAIL), `tests-06` exit0(생명주기 회귀12개), `check_compatibility.py` exit0. PowerShell C/B/최종 smoke 검사 exit0. 초기 오류는 [수정 이력](ERROR_HISTORY.md)에 별도 보존했다.

## 계획과 한계

[원본 C 대응표](C_CASE_MATRIX.md), [책임·25조건 대응](BOUNDARIES_AND_COVERAGE.md), [다음 단일 사례](NEXT_ACTUAL_PLAN.md), `assessment.json`을 함께 읽는다. 실제 C01 child 실행·종료 판정 연결은 안전 결함 해결 이후 별도 오프라인 작업이다. 현재 준비를 전체 C 실행 승인이나 실제 C 감독기 완성으로 표현하지 않는다.

다음 하나: **소비 확정을 공통 guard와 원자적으로 묶는 최소 오프라인 수정**. 이후 C01 한 세션 준비가 검증된 때 새 실행 승인을 받는다. 이번에는 승인 요청이나 실제 실행을 하지 않는다.

기존 재개19 FAIL, 재개28 direct FOLLOW PASS, 재개35/36 당시 소스 DDS PASS, 재개37 최초 FAIL, 재개38 수정, 재개39 실제 B 5계산/4소비 PASS를 모두 보존한다. M4 전체 미완료, C 및 CARLA–ROS2 실제 통합 NOT_RUN. V1·과거 V2·actual/raw 보존은 `preservation-check.json` 참조.
