# 재개63 — 오프라인 원인분석 완료 / 운영 수정 미적용

## 먼저 답할 7가지

1. **PREPARE 시작:** `ProposalLoop._start_sensors → PhaseContract.startup_prepare()`의 SR 소유 스레드에서 `guard._check()`의 monotonic 시각에 2초를 더한다. ActorPreparation 및 `bridge.start()`의 실제 HELLO→READY 뒤, 센서 생성 전이다. 첫 RGB 요청 시점과 다르다.
2. **첫 요청 잔여시간:** worker 응답 타이머 시작 371.551109993s 기준 **[1.657431306, 1.657745016)초**. 정확한 anchor 자체는 미기록이다. 같은 PID490의 READY 종료 이벤트, 실제 호출 순서, PREPARE strict `>` 및 Abort 기록으로 얻은 **파생 범위**이며 실측 anchor를 새로 만든 것이 아니다. 더 앞선 REQUEST_PREPARE trace 371.548971003s 기준은 [1.659570296, 1.659884006)초다.
3. **만료 원인:** 앞선 센서 준비·관측·첫 입력 처리에 약 0.3423초를 썼고, 남은 PREPARE 시간 안에 추론 결과가 반환되지 않았다(CONFIRMED). worker 자체 2초 만료가 아니다. 모델의 지연 원인과 중단하지 않았을 때 완료 시각은 UNKNOWN이다.
4. **Abort 후 제동:** 새로운 APPLICATION_INTENT/APPLICATION/CONTROL_CONFIRMED 모두 기록 0. 제동 상태의 command/frame/readback=null, api_returned=false, tick_used=false. 마지막 준비 readback은 Abort보다 앞선 frame85233이며 대체 증거가 아니다. `_begin_stop`/`emergency_stop`의 정확한 진입 시각은 미기록이다.
5. **worker와 제동:** 요청 예외의 `close()`가 SR 소유 스레드에서 재전파보다 앞서는 구조와 실제 kill→wait→close 순서는 CONFIRMED. close 시작→RETURN trace 186.215ms, Abort→RETURN 192.312ms로 이후 예산은 7.688ms뿐이었다. 순서가 제동을 지연하는 결함은 대역으로 재현했다. 실제 0.2초 만료의 세부 기여도 및 정리 지연만 제거했을 때 실제 제동 성공 여부는 UNKNOWN / 주요 기여는 LIKELY다.
6. **최소 수정:** 기한을 변경하지 않고, 이미 phase Abort된 인지 요청의 실패를 즉시 SR owner에 전달한다. worker wait/kill 및 실패 로그 flush는 제동 확인 또는 NOT_VERIFIED 판정 뒤 기존 소유 정리로 넘긴다. 정상/비phase 경로는 유지한다. 별도 guard 스레드의 RPC/tick, 기한 재설정, 강제 우회 제동은 추가하지 않는다.
7. **다음 단계:** 제동 우선순위의 운영 수정과 기한·진입 계측 보완이 필요하다. PREPARE anchor 이동/연장은 이번 근거만으로 제안하지 않는다. 추론에 별도의 온전한 2초를 보장하려면 기존 총 2초 계약과 다르므로 새로운 안전계약 결정이 필요하다.

## 이번에 수행한 범위

- 현재 운영 283파일과 재개62 manifest 일치 확인. 재개62 원본/파생 기록과 V1 보호 262파일 해시 유지 확인은 preservation.json 참조.
- 실제 함수 + 명시적 API/프로세스/시계 대역 분석용 검사 **고유8, 실행1회, 8 PASS, 0 FAIL/ERROR**. 수정 후 검사나 실제 CARLA 제동 검증이 아니다. 기존 threaded163/C7/289개 전체 검사 미실행.
- 운영 코드·설정 변경0. `PROPOSED_UNAPPLIED.diff`는 검토용이며 **미적용·미검증**이다.
- WSL/ROS/DDS/CARLA/모델/UAC/차량 명령 실행0. Git commit/push·Notion·새 승인/Run 발급0.

## 근거와 결과물

실제 원본 Run: `results/m4/m4sr-live3-580f949a847c44f5aa3d63d29b79a4e2/`.
`PREPARE_TIMELINE.md`, `ABORT_BRAKE_TIMELINE.md`, `WORKER_CLEANUP_ORDER.md`, `ROOT_CAUSE_ASSESSMENT.md`, `MINIMAL_FIX_PROPOSAL.md`를 참조한다.
수치 계산은 `derive_evidence.py`, 파생값은 `timing-bounds.json`, 원본 행 번호를 포함한 추출은 `timeline-extract.json`, 실제 함수 위치는 `source-function-index.json`이다.
재현 명령은 `D:\CARLA\client-check\Scripts\python.exe -X utf8 -B results/analysis/2026-10-12-m4-system-integration/resume-63/reproduce_order.py`, exit0. 첫 실행 로그·상태는 test-attempt-01.*, reproduction-evidence-01.json에 보존한다.

재개62 `LIVE3_ACTUAL_PARTIAL_OR_FAILED`, 정상0/3, Abort 제동 `BRAKE_CONFIRMATION_TIMEOUT / NOT_VERIFIED` 유지. 실제 Context/HELLO→READY 및 Actor/World/Windows/WSL 원복 PASS는 각 원래 범위로 유지한다. worker 강제종료 exit-9를 정상 cleanup PASS로 바꾸지 않는다. M4 INCOMPLETE / 정상3주기 통합 NOT_PASSED.
