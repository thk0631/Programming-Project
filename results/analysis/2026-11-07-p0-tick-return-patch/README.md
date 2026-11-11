# P0 tick 반환 순서 최소 수정 — 2026-11-07

**P0_TICK_RETURN_OFFLINE_FIXED**. 후보 ZIP을 현재 소스와 대조해 운영 파일 1개의 13줄 삽입만 적용했다. 집중 오프라인 회귀 **68/68 PASS**. 실제 CARLA/Client/RPC/ROS2/DDS/WSL/UAC 실행, 새 Run·승인 영수증, Git add/commit/push는 모두 0회다. 다른 기능 개발은 하지 않았다.

## 후보 검토와 적용

- ZIP CRC PASS, 5개 파일. ZIP SHA-256: `3e632c02460575df6ecf13cde688dfd5f800bdd24690fb736271a4c581f7c4f7`.
- 현재 파일 SHA-256은 패키지의 기준판 `e8f8354d0f9b786141a5de1a228e11df9d3ff4d220503a3572c57647e976d919`와 일치했다. 중복 적용 상태가 아니었으며 충돌은 없었다.
- `src/autonomy/adapters/scenario_phase.py:PhaseContract.tick_returned`의 잠금 내부에서 NORMAL 반환의 동기 기한 검사를 World 조회보다 먼저 수행하도록 **13줄만 삽입**했다. 파일 통째 덮어쓰기 없이 고유 삽입 위치와 후보 전체 바이트 일치를 검증했다. CRLF를 유지했다.
- 최종 운영 파일은 후보 SHA-256 `9f1697ab02671ac501755353b27b8949841b7bff14d7d3de93fd2b2a054262f6`와 정확히 일치한다.
- 새 `tests/test_phase_return_pre_rpc_deadline.py`에는 후보의 6개 검사 내용을 보존하고, 실제 프로젝트의 PacedWorld→PhaseContract→ProposalLoop→Actuation 경계를 사용하는 소유자 제동 회귀 1개를 추가했다. 외부 World/ROS/시계는 대역이다. 후보 테스트와 로컬 추가 검사의 차이는 `test-candidate-extension.diff`에 구분했다.
- ZIP의 59 PASS는 README에만 있고 원본 시험 출력이 없었다. 현재 결과로 재사용하지 않았다.

## 결함 재현과 변경 후 동작

기한이 지난 NORMAL native tick 반환에서 독립 guard가 아직 fault를 표시하지 않으면 기존 함수는 `_world_clock()`에 먼저 진입했다. 이 함수의 `_binding()`과 snapshot 경계는 실제 실행에서는 RPC를 유발할 수 있다. 대역으로 0.201초 반환을 넣었을 때 기존판은 두 조회 경계를 각각 1회 호출했다.

수정판은 먼저 기존 `guard._check()`를 호출한다. 기한 초과를 감지하면 기존 fault latch 및 **첫 local Abort부터 0.2초** 제동 예산을 설정하고, port·발행 여부·예상 frame이 맞는 native 반환만 알려진 반환으로 처리한다. World snapshot은 검증하지 않았다고 기록하며 `ABORT_RETURNED`로 소유자에게 반환한다. 정상 readback·END ACK·제동 성공 영수증을 만들지 않는다. 잘못된 port/미발행 반환은 inflight를 유지하고 예외로 차단한다.

| 경계 | 변경 전 | 변경 후 |
|---|---|---|
| 0.199초 정상 반환 | World 조회 후 READBACK | 동일 |
| 정확히 0.200초 | 허용 | 동일, strict `>` 유지 |
| 0.201초, guard fault 미표시 | World 조회 뒤 CYCLE_DEADLINE | World 조회 0회, 즉시 CYCLE_DEADLINE latch |
| 기존 Abort 이후 0.401초 | 조회 없이 제동 확인 만료 | 동일, NOT_VERIFIED 유지 |
| 잘못된 port/미발행 반환, 기한 초과 | World 조회 뒤 TICK_RETURN_MISMATCH | World 조회 전 CYCLE_DEADLINE, 정상 영수증 없음 |

적용 전 후보 6개: **3 PASS / 3 FAIL**, ERROR 0, exit 1. 주 결함은 0.201초의 선행 조회이며 나머지 2개 실패는 오류 확인 순서/예외의 차이다. 기존에도 잘못된 port/미발행 반환 자체는 거부했으므로 이를 새 성공 허용 결함 2개로 해석하지 않는다. 최초 출력과 traceback을 그대로 보존했다.

적용 후 첫 집중 실행: **68 고유 / 68 PASS / FAIL·ERROR·SKIP·중복 0**, exit 0. 구성은 신규 P0 7, 기존 제동 확인 36, 기존 R85 tick 경계 1, 원격 FOLLOW 9, 위험 정지 15다. 총 실행은 전후 2회·74개이며, 같은 후보 6개를 변경 전후 비교한 것이다. 통과 후 추가 반복/전체 회귀/163주기/DDS/CARLA 재실행은 하지 않았다.

추가 통합 대역은 guard가 아직 fault를 표시하지 않은 늦은 NORMAL 반환→World 조회 0→소유자 제동 적용→별도 SR 제동 tick 정확히 1회→readback 확인을 통과했다. 정상 확인 수는 0이며 실행 상태는 NOT_PASSED로 유지한다. 최초 Abort 시각·0.2초 기한 고정, 추가 consume·tick·자동 재개 금지까지 확인했다. 이 대역의 명령 readback은 물리적 차량 정지 증거가 아니다.

## 보존과 검증 범위

기존 운영 535개 중 `scenario_phase.py`만 변경, 나머지 534개는 원본 해시를 유지했다. 신규 검사 파일 1개를 추가했다. 기존 공유/R85 코드와 설정, Controller, 센서/인지, ROS2 계약, tick 소유권, 정상/Abort 0.2초 및 guard 0.05초는 변경하지 않았다. 기존 미커밋 작업은 그대로 보존했다.

HEAD `e905c75dc44f44325c549273e84308286c946217`, main, index/staged는 보존했다. V1·과거 V2 본문·이전 Phase0 실패·저장 입력·기존 인계 ZIP은 해시 대조했다. 현재 상태문서는 새 단락만 앞에 추가했다. 상세한 전후 Git 상태와 판본 비교는 `preservation.json`과 `source-manifest.json`에 기록한다.

기존 R75/FOLLOW 및 R78/위험 정지의 관련 **오프라인** 검사에서 영향이 발견되지 않았다. 과거 실제 성공을 수정판 actual 성공으로 확대하지 않는다. 네트워크/자식 프로세스/CARLA·rclpy·모델 import를 차단한 기존 오프라인 기록기를 재사용했으며 차단된 외부 실행 시도도 0건이었다.

## 남은 문제와 다음 단계

- 실제 native tick/RPC 약 1.232초 지연의 근본 원인: **UNKNOWN**. 이번 수정은 이미 늦게 반환한 이후 추가 World 조회에 들어가는 순서 결함만 해결한다.
- 검사 직후 시작한 native/RPC 자체의 지연을 선점·취소하거나 0.2초 내 반환을 보장하는 수정이 아니다.
- 실제 Abort 제동/물리적 정지/수정판 실제 통합: **NOT_VERIFIED / NOT_RUN**. M4 전체 완료가 아니다.
- 최종 목표 20km/h, R85 교차차량 및 35km/h 확장 보류를 유지한다. 속도 정책 구현은 이번 변경 범위가 아니다.
- 최신 사용자 결정에 따라 다음 단계는 **보행자를 제외한 5개 기능의 원격 통합 개발**이다. 기존 문서의 F01 보행자 우선 추천보다 이 결정이 우선한다. 이번에는 해당 개발 및 실제 실행을 시작하지 않았다.

## 근거 파일

- `package-review.json`, `intake/`: 받은 패키지 원문과 검토값
- `before/`, `before.json`: 수정 전 운영 파일/문서 및 Git·535개 파일 기준
- `intake-current.diff`, `implementation.diff`, `test-candidate-extension.diff`: 적용 범위
- `before-patch/test-output.txt`, `after-patch/test-output.txt`: 실제 오프라인 시험 stdout/traceback
- `after-patch/test-summary.json`: 검사별 결과와 읽은 소스/저장 입력 해시
- `test-summary.json`, `preservation.json`, `source-manifest.json`, `assessment.json`: 최종 판정
