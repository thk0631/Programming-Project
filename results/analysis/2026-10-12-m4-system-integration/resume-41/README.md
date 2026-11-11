# M4 재개41 — OFFLINE_CONSUME_RACE_FIXED

timeout/Abort가 소비 확정 전에 먼저 확정됐는데도 정상 소비 집계가 증가하던 결함을 운영 코드 두 파일에서 수정하고 오프라인 검증했다. **실제 DDS/CARLA는 NOT_RUN, C 실행 준비는 NOT_READY, M4 전체는 INCOMPLETE**다.

작업일 2026-10-27, HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지. 기존 재개40 미커밋 C 구현 위에서 작업했다. 원격 조회/commit/push/Notion 실행 없음.

## 재현 및 결과

- 원본 `test_scenario_dds_c.ConsumeSafetyRequirements.test_timeout_latch_between_consume_check_and_commit_no_normal_consume`의 코드·fixture·시각·assertion을 변경하지 않았다.
- 수정 전 `tests-01-before`: **1 FAIL, exit1**. 정상2 → 세 번째 poll 뒤 정지 → timeout latch → 재개 → 소비3, 정상반환0. assertion 호출스택·guard/trace/events 및 before SHA256 보존.
- 수정 후 `tests-02-after`: **동일1 PASS, exit0**. 소비2 유지, 정상반환0. `original-race-comparison.json`은 두 원본 이벤트의 작은 파생 비교다.
- 신규12 PASS + 관련187 PASS + 기존 A163 child/parent 루프 대역2 PASS. 최종 **고유 201 PASS / FAIL·ERROR·SKIP0**. 수정 전 재현을 포함한 실행 203회, 고유 대비 중복 2회. 수정 전 FAIL을 지우거나 기대실패로 바꾸지 않았다. 과거 재개40의 204 PASS/1 FAIL도 그대로다.
- 저장 **163 command/target 및 direct Controller 전체 상태 동일**, **v1 329표본 바이트 동일**. 저장하지 않았던 Controller 상태를 과거 actual 실측값으로 표현하지 않는다. 데이터 표본 수는 테스트 수에 더하지 않았다.
- C01 응답소실, B유사5계산/4소비, B 원본간격, 재개37 두 요구/38 계산진입 보호, smoke10, 단일 core/step/consume, 늦은·중복·다른ID 응답, direct 기본 경로, worker 종료/외부소유/NOT_CLOSED 회귀 PASS. 기존 PowerShell 검사는 변경 파일이 없어 재실행하지 않았다.

## 수정 파일·함수

| 파일 | 실제 변경 |
|---|---|
| `src/autonomy/adapters/scenario_backend.py` | RequestTracker.__init__에 선택적인 consume_guard 연결; consume이 보호된 확정에 위임; _commit_consume의 메모리 상태 갱신 분리; abort/close가 동일 guard latch를 먼저 확인 |
| `src/autonomy/adapters/scenario_dds.py` | SteadyGuard.commit_consume에서 최신 기한·상관관계·중복 검사와 tracker/guard 성공 쓰기를 한 lock으로 확정; ScenarioDdsPeer가 이를 연결하고 분리된 complete 제거; 반환 전 기존 poll로 worker도 재확인 |
| `tests/test_scenario_consume_commit.py` | Event/Barrier·fake clock 기반 신규12 검사. 실제 ROS·프로세스 생성 없음 |

`diffs/`는 **이번 시작 시점 원문과의 diff**다. 기존 미커밋 변경을 이번 수정으로 표시하지 않는다. Controller/ScenarioCoreBridge/codec/정책/0.2초/0.05초/`>`/direct 기본값은 불변.

## 실행과 근거

실행 Python: `D:\CARLA\client-check\Scripts\python.exe -X utf8 -B`.

1. `run_offline.py tests-01-before test_scenario_dds_c.ConsumeSafetyRequirements` → exit1(예상한 원본 결함).
2. `run_offline.py tests-02-after test_scenario_dds_c.ConsumeSafetyRequirements` → exit0.
3. `run_offline.py tests-03-new test_scenario_consume_commit` → exit0.
4. `run_offline.py tests-04-regression ...` → exit0; 정확한 개별 ID는 해당 JSON 및 `test-summary.json`.
5. `check_compatibility.py` → exit0. 기존 A 검사 2개의 산출물 경로만 resume41로 돌렸으며 검사식은 유지했다. `a163-tests-artifact-only-adaptation.py` 보존.

`LOCK_AND_STATE.md`: 선형화 지점(논리적 성공 확정 시점), 잠금 순서, 전후 상태표, 시간 의미/한계.
`assessment.json`: 요청한 개별 안전 판정. `source-manifest.json`, `before.json`, `preservation-check.json`: 소스·과거 원본·미커밋 보존 근거.

새 소규모 검사와 관련 회귀에서 추가 실패는 없었다. 생산 commit은 decode/publish/Controller/대기/파일 I/O를 잠금 안에서 수행하지 않는다. Python 스케줄링 지연의 강제 선점·물리적 취소·실제 차량 제동을 보장하지 않는다.

## 다음 하나

**별도 지시로 C01 실제 child 감독 및 종료 판정의 오프라인 연결을 준비한다.** 이번 작업은 이를 확장하지 않았고 Windows/Python C 차단 게이트도 바이트 그대로 유지했다. 기존 게이트의 소비경쟁 관련 차단 문자열은 역사적 준비 미완료 표식으로 남아 있으며, 그것을 지금의 결함 미해결 판정으로 사용하지 않는다. 새 실제 승인/Run/Session/실행 영수증 생성 없음.

WSL·ROS2/DDS·CARLA/RPC·추론·차량 적용·UAC·설치·시스템 변경·Git commit/push·Notion 모두0. 과거 실제 A/B PASS를 이번 수정 소스의 actual PASS로 소급하지 않는다. 재개19 FAIL·28 direct PASS·33 실패·35/36 actual·37 최초2 FAIL·38 수정·39 B·40 최초 FAIL과 V1/과거V2를 보존한다.
