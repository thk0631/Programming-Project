# M4 재개50 — phase 전체163주기·원본162간격 실제 DDS

**새 phase 계약에서 전체163주기를 실제 DDS로 완료했고, 원본162간격의 개별 오차0~10ms 조건도 충족했다. `ACTUAL_PHASE163_TIMING_REPLAY_PASS` — DDS + 명시적 TestWorld/API 범위다.** 실제 센서 생산·차량 적용·제동·CARLA 통합 PASS는 아니다.

| 항목 | 판정 |
|---|---|
| INPUT_AND_TIMING_MAPPING | PASS |
| PHASE163_CONTINUITY_ACTUAL | PASS |
| ORIGINAL_INTERVAL_FIDELITY | PASS |
| COMMAND_TARGET_STATE_163 | PASS |
| PHASE_ACK_COMPLETENESS | PASS |
| FIXED_DEADLINE_COMPLIANCE | PASS |
| SINGLE_STEP_CONSUME_TICK | PASS |
| ACTUAL_PROCESS_CLEANUP | PASS |
| WORLD_AND_ACTUATION_TEST_DOUBLE | PASS_TEST_DOUBLE_ONLY |
| ACTUAL_BRAKE_CONFIRMATION | NOT_RUN |
| ACTUAL_CARLA_INTEGRATION | NOT_RUN |

## 실제 실행 및 완결성

- 실행일2026-10-28. Run `m4phase50-82be77750496461594ebae51297511ec`, Session `phase163-e2a7dfd204994c27964d19497a3096b4`. Ubuntu 신규 기동1, 세션1, ROS 참여자2(core PID405/peer406), 사례 26.240s/40s, 자동 재시도0. 이전 승인·PID·Run 재사용0.
- `/usr/bin/python3`3.10.12, Humble/rclpy·Fast DDS `rmw_fastrtps_cpp`, 실제 cwd/argv/소스150해시 PASS. SR venv import는 PASS지만 이번 참여자는 시스템 Python이며 CARLA 통합환경 검증으로 확대하지 않는다.
- frame112727~112889, CRUISE40→FOLLOW123. 163개 control publish/reply/step/consume, 저장 command·target 및 direct Controller상태163개 모두 일치. 모든 입력 source/validity/clock/4-origin/LeadSelection을 전체 wire와 대조했다. stride2 재사용81개 유지. 상태 기준은 direct 재계산이고 과거 실측값이 아니다.
- 정상163주기의 대역 apply/tick/readback/END 완료, PARK/BEGIN/END 및 각각의 ACK가 각각163. phase 왕복489, 요청+ACK 애플리케이션 메시지978. HELLO1/READY1, 최종 소유 core 종료조정1은 별도다. DDS 내부 패킷 수는 측정하지 않았다.
- 정상 tick허가163·제동 회복허가1, 외부 World 대역 총tick166(초기 안전준비2+정상163+최종 회복1). 최종 제동은 Controller의 정상 계산에 넣지 않았다. 완결성 세부는 `cycles163.json`, `phase489.json`.
- 양측 queue 이벤트 관측 최고1, overflow0, 마지막 control/phase tx/rx0·ACK pending없음. 관측 시점 최대값이며 연속 하드웨어 계측은 아니다. 불일치·누락·중복·역행·timeout0. 양측 ROS clock0에서도 실제 monotonic 감시를 사용했다.
- 종료 사유 `TEST_NORMAL_END`는 완료 후 정리를 위한 명시적 latch다. core는 정리 전 fault없음. peer raw의 generic `detection_lateness_s=21.28369127`은 이 명시적 종료에 남은 legacy anchor로 산출된 값으로 **timeout 감지 지연이 아니다**. phase별 고정 deadline, 실제 timeout reason, 회복기한을 독립 검증했다. 원본 필드는 수정하지 않았다.
- 준비·회복·정리 모두 통과. 대역 최종 제동확인 2.975ms/200ms. 실제 차량 제동 확인 NOT_RUN.
- 자식2개·Linux/Windows 감독기·holder exit0, 강제 종료0, 소유 잔존0. STOP LF 종료, Ubuntu 초기/최종Stopped. 다른 작업 종료0. 이번 승인 소진, 추가 실행 없음.

## 원본 사건과 시간 판정

원본의 lead검증 시작 간격을 **PARK ACK 후 Lease.read에서 저장 입력을 제공하는 사건**에 매핑했다. 실제 모델 추론/센서 생성시간을 재생한 것이 아니다. 재개45의 준비지연 모형을 그대로 추가 sleep으로 사용하지 않고, 재개46 준비 경계에서 고정 누적 목표와 `max(고정목표, 직전 실제입력+원본gap)` 예약을 사용했다. 순서·내용 보존, END 완료 전 다음 PREPARE 없음, 단일 outstanding을 확인했다.

원본162간격 합 21.335612213s, 실제 첫→마지막 입력 21.424402904s. 첫 실제 입력 기준 누적 drift 88.791ms. 개별 오차 최소 0.232ms~최대 0.863ms, 기준 위반0. 0.2s보다 긴 원본간격9개는 감시가 켜진 PREPARE2s 안에서 기다렸으며 cycle0.2s를 늘리지 않았다.

계측상 주의: raw 예약t0는 첫 제공 기록보다 0.237ms 앞서 채집됐다. 따라서 raw 최종drift 89.028ms와 첫 실제 제공 기준 88.791ms를 분리한다. 모든 입력은 첫 실제 제공을 기준으로 다시 계산한 고정목표보다 늦으며 no-catch-up을 만족한다. 이 기준 정렬은 사후 설명용 파생치이고 실행시간표·오차기준·원본·판정을 수정하지 않았다. 다음 사전검토에서 기록상의 t0 정의를 한 시각으로 정렬할 항목으로 남긴다.

| 측정(ms) | 평균 | p50 | p95 | p99 | 최대 |
|---|---:|---:|---:|---:|---:|
| 입력 간격 오차 | 0.548 | 0.548 | 0.670 | 0.745 | 0.863 |
| phase enqueue→ACK consume | 12.061 | 12.030 | 12.625 | 12.876 | 13.101 |
| 제어요청→consume | 13.497 | 13.629 | 14.265 | 14.842 | 15.141 |
| BEGIN 전→END ACK 완료 | 44.723 | 44.776 | 46.530 | 47.695 | 47.965 |
| 기한 여유 | 155.277 | 155.224 | 157.010 | 160.430 | 160.638 |
| Core 계산 | 2.542 | 2.491 | 2.941 | 3.338 | 3.812 |
| 실제 control publish 간격 | 132.239 | 128.860 | 199.897 | 216.518 | 235.008 |

최소 cycle 잔여예산 152.035ms, 최대 cycle 47.965ms/200ms. PREPARE 최대 188.782ms/2000ms. 원본간격·제어publish간격·DDS RTT는 다른 값이다. phase RTT는 enqueue→ACK consume, 생성관측은 별도이며 observe진입은 실제 request생성보다 먼저다. 서로 다른 프로세스의 monotonic 절댓값은 빼지 않았다.

처음10/중간10/마지막10의 평균 cycle은 45.899/43.820/44.881ms다. 이1회에서 누적 처리지연 확대는 관측되지 않았지만 최악시간·장기 강건성을 보장하지 않는다. 모든 분포와 apply/tick/readback 외부 API 대역 경계의 실측 CPU시간은 `timing-statistics.json`에 있다. 실제 물리 시간으로 해석하지 않는다.

## 최소 변경 및 오프라인 검증

| 파일·함수 | 변경 |
|---|---|
| `scripts/m4_phase_replay.py` — inputs/validate/Replay.deliver/verify_reply/instrument/timing_result | 신규163 입력·시간표 고정, 기존 PREPARE 내 재생, 비교·계측·간격 판정 |
| `scripts/m4_phase_dds_suite.py` — spec_for/validate_case/run_child/classify/supervise_replay | 같은 실제 child/factory/정리 사용,163선택·wire상한·즉시참조비교·완결성 |
| `scripts/m4_phase_test_world.py` — Driver·Lease.read | PARK ACK 이후 선택적 input_schedule 전달; 기존 대역만 사용 |
| `src/autonomy/adapters/scenario_phase_test_authority.py` — validate_profile/claim | 새 profile의 정확한 scope/계약·TestWorld·새 소비승인 제한 |
| `scripts/check_m4_scenario_dds.py` — scope_for/validate_approval/source_manifest/run_child | 신규선택·manifest 연결 |
| `scripts/m4_dds_entry.ps1` — New-DdsEntryPlan | Windows 새 계약·상한·시간표 승인검사 |
| `scripts/run_m4_scenario_dds_environment.py` — main | 기존 환경확인 후 동일 suite 선택 |
| `tests/test_scenario_phase_replay.py` | 입력·예약·불일치·동일 child163주기 대역 검사 |

Python 고유62 PASS(실행72,반복10), Windows 무실행 진입검사12 PASS, 저장대역 판정기6 PASS. 저장163 command/target/direct상태·기존v1직렬화329 동일. 기존 기본3요청 및49profile 유지. 재개38/41 계산·소비경쟁,47회복/단일tick/NOT_CLOSED 관련 검사 포함. legacy 원본간격 비교는 기존56개 후 STREAM_TIMEOUT으로 유지했다.

최초11검사의 수치표현2 FAIL은 원본 보존 후 기존 B와 같은1ns 뺄셈 표현오차 처리로 수정했다. 10ms 허용 상한은 바꾸지 않았다. 같은 child163주기 대역은 완료했으나 Windows 대역 간격 충실도는 NOT_PASSED로 남겼다. 작은 분석 도구 필드 오참조 및 준비완료 이벤트 추출 오류는 `test-summary.json`에 기록했으며 실제 런타임 오류나 재시도가 아니다. 실제 시작 후 실행소스150개·판정·임계값 변경0.

## 보존과 다음 단계

V1 바이트/SHA256, V2/M4/상태문서 과거본문, 재개19 FAIL·재개28 actual PASS·재개30 체크포인트·재개33~49 원본 및 미커밋 작업 보존. HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지. commit/push·Notion·CARLA·UAC·추론·설치·시스템 변경0. 실행 source/input manifest, 단일사용 승인, Windows/Linux 종료, 개별163/489 결과는 이 폴더에 보존한다.

**기록 기반 DDS 지속성은 이번 범위에서 PASS, 실제 센서·CARLA 통합 지속성은 NOT_RUN이다. M4 INCOMPLETE.** 과거 legacy B EXPECTED_FAIL_CLOSED, C1~C3 FAIL, C4 actual미검증/속도제어PAUSED, 환경B CLEAR/EXECUTE NOT_READY, 재개19 NOT_PASSED와 재개28 PASS를 소급 변경하지 않는다.

다음 작업 하나: **CARLA 무가속 통합 연결의 사전검토 및 진입조건 확정**. 기존tick/최종적용 단일소유권, 실제센서 생산과 PREPARE/CYCLE/회복 기한, t0기록·명시적 종료시 generic lateness 해석을 검토한다. 재개45 C영향표에서 재개49 phase5사례로 확인된 부분과 변경 후 아직 필요한 실제 C장애검증을 구분한다. 이번에는 C 재시험·CARLA 실행·추가 구현을 하지 않는다.

주요 근거: `TEST_SPEC.md`, `phase1-assessment.json`, `implementation.diff`, `execution-source-manifest.json`, `input-manifest.json`, `phase2/approval.json`, `phase2/batch/PHASE163/`, `actual-summary.json`, `cycles163.json`, `phase489.json`, `timing-statistics.json`, `timing-anchor-note.json`, `test-summary.json`, `preservation-check.json`.
