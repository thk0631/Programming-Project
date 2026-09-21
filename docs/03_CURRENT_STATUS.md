# 공식 현재 상태 — M2 정의 범위 완료 (2026-09-21)

**M2 — Sensor-based Ego-State / Localization closed-loop validation COMPLETE**

사용자가 C6 결과와 현재 M2 완료 범위를 승인했다. Town02 약90m 거의 직선/20km/h에서 GNSS+IMU sensor-derived 폐루프 N0 정상3/3, N0±0.5m2/2, N1서로다른seed3/3, 단일 GNSS packet loss의 INVALID→ABORT 안전중단을 실제 검증했다. C6 runtime ABORTED / test PASS18/18, GT정지1.000000015s,충돌0. 새 live final counter는 C6에서73장/33,537,084bytes 실제일치 PASS,cleanup/복원/전용server정상종료PASS.

| 단계 | 공식 상태 |
|---|---|
| M0 | ✅ 완료 |
| M1 | ✅ GT-based Route/Controller validation |
| M2 | ✅ Sensor-based Ego-State / Localization closed-loop validation |
| M3 | ⬜ Signal / lead-vehicle Perception & Behavior 미착수 |
| M4 | ⬜ ROS2 / OpenSCENARIO 미완료 |
| M5 | ⬜ repeated evaluation / reproducibility / final submission 최종마감 전 |

M5 관련 반복시험/기록은 누적해 왔으나 최종제출단계 완료는 아니다. 현실GNSS성능/heading noise/모든fault/곡선·일반도로/실차/Level3는 주장하지 않는다. 최초C1 FAIL,retry01의0.95초,C5 R3 runtimePASS/최초auditFAIL/재감사PASS와 PID11004 원인미확정세션사건을 보존한다.

N1±0.5m,별도M2 Ctrl+C,curve,N2 actual closed-loop,multiple dropout types는 **out of M2 completion requirement / optional·future extension**이다. NOT_RUN 사실을 완료로 바꾸지 않으며 M2 마감의 미충족 필수요건으로 다루지 않는다.

다음 행동은 **M3 신호·전방차량 Perception/Behavior 최소 범위 설계**뿐이다. M3 구현·Camera/LiDAR·새CARLA주행은 시작하지 않는다. [공식 마감 요약](M2_COMPLETE_2026-09-21.md).

---
아래는 당시 기록이며 소급 변경하지 않는다.

# 현재 프로젝트 상태 — 2026-09-21 갱신

**M2-C5 N1 synthetic-noise sensor closed-loop 3/3 PASS across distinct seeds**.

M0/M1 완료 이력, M2-C2 N0 정상3/3 및 C3 N0 ±0.5m 2/2 PASS는 유지한다. C5는 N1 seed2042/3042/4042에서 성공했다. M2 전체 완료는 아직 확정하지 않았다. Town02 약90m 거의 직선·20km/h라는 범위 한계를 유지한다.

- R3 runtime `FIRST_RUN_PASS`, 최초 auxiliary audit `FAIL`, corrected offline re-audit `PASS`를 구분한다. 최종 PNG/inventory225/225,107,143,770bytes,200MiB 이내다.
- 기존 신규15/15·관련72/72·Windows/WSL357/357·재감사48/48 PASS 기록과 현재 코드 해시를 확인했다. 오늘 테스트나 CARLA는 실행하지 않았다.
- **new live final capture counter actual CARLA validation = NOT_RUN**. 과거 R3는 불변 PNG로 재구성한 장부를 이용해 재감사했으며 당시 live counter 측정이 아니다.
- N1 연결은 구현·실제 검증됐다. 현실 GNSS 정확도, compass heading noise 강건성, 서로 독립인 서버3세션을 검증했다는 뜻은 아니다.
- PID11004의 unexpected sync·in-place recovery 불일치·UI hang/사용자 수동 종료는 별도 세션 사건으로 보존하며 원인은 미확정이다.

다음 행동은 **M2 완료 기준 검토 및 추가 검증 필요 여부 결정**. [C5 최종 재감사](M2_C5_FINAL_CAPTURE_REAUDIT_2026-09-17.md), [선별 checkpoint](M2_C5_CHECKPOINT_2026-09-21.md), [NEXT_ACTIONS](../NEXT_ACTIONS.md)를 기준으로 읽는다.

---
아래는 9/17 C3 당시의 안내 원문이다. 아래의 N1 NOT_RUN·N0 전용 진입점 설명은 당시 상태이며 현재 상태는 위 내용을 따른다.

# 현재 프로젝트 상태

**2026-09-17 / M2-C3 N0 ±0.5m sensor closed-loop recovery 2/2 PASS**

CARLA N0 무잡음·거의 직선 제한 조건에서 GNSS+IMU 기반 센서 폐루프 정상3회와 초기 ±0.5m 복구를 검증했다. **M2 전체 및 자율주행 프로젝트 전체 완료는 아니다.**

| Milestone | 상태 | 확인 범위 |
|---|---|---|
| M0 | ✅ 완료 | 순수 Python 기반·오프라인 테스트·환경 기반 |
| M1 | ✅ 정의 범위 완료 | GT 기반 제어: 정상3/3·편차2/2·보완 후 Ctrl+C1/1 |
| M2 | 🟡 진행 | Sensor-based Ego-State / Localization Closed-loop Validation |
| M2-C2 | ✅ N0 정상3/3 PASS | retry02 + R2 + R3 |
| M2-C3 | ✅ N0 ±0.5m 2/2 PASS | 각 방향1회,GT 독립 복구 평가 |
| N1 sensor closed-loop | ⬜ NOT_RUN | B2의 N1 Shadow와 구분 |
| M3 | ⬜ 실제 센서 연결 미구현 | 신호·전방 차량 Perception/Behavior |
| M4 | ⬜ 실제 통합 미검증 | ROS2 이후 OpenSCENARIO/ScenarioRunner |
| M5 | 🟡 기록은 진행 / 최종 마감 전 | 반복 평가·재현성·최종 문서·영상·제출 |
| Stretch | ⬜ 계획 | Level 3-like ODD/Takeover/Fallback |

## Verified — 실제 검증됨

Town02 약90m·20km/h·GNSS+IMU·N0·sync20Hz·2D 속도·capture=true. 다음은 실제 주행 결과다.

| 실행 | 순항 MAE m/s | 횡 RMSE m | 종점 m | GT 복구 진입 s |
|---|---:|---:|---:|---:|
| C2 R1 | 0.394493 | 0.001289 | 0.248093 | 해당 없음 |
| C2 R2 | 0.394493 | 0.001289 | 0.248093 | 해당 없음 |
| C2 R3 | 0.394493 | 0.001289 | 0.248093 | 해당 없음 |
| C3 +0.5m | 0.395972 | 0.130581 | 0.248108 | 1.850 |
| C3 −0.5m | 0.396063 | 0.130570 | 0.248082 | 1.850 |

각 run Sensor/GT 정지 각각1.000000015초,최종속도0,충돌0,PNG223장,저장·cleanup·복원 PASS. C3 두 방향 모두 ±0.25m band를 진입 후19.500초/완주까지 유지했다. READY 이후 INVALID0,GTfallback0. 수치 출처: [C2](M2_C2_N0_REPEATED_VALIDATION_2026-09-17.md) / [C3](M2_C3_N0_OFFSET_VALIDATION_2026-09-17.md).

오프라인 검증은 별개다. 현재 C3 코드의 Windows3.12.14/WSL3.10.12 전체326/326 PASS 기록과 코드 hash 일치를 이번 문서 작업에서 확인했다. 테스트·CARLA는 이번 작업에서 재실행하지 않았다.

## Implemented but unverified — 구현됐지만 해당 실제 상황은 미검증

- READY 상실→ABORT 경로·stale 미사용: 오프라인 검증됨. M2-C 실제 센서 fault 주입·Ctrl+C 시험은 아직 안 했다. M1 Ctrl+C 결과로 대체하지 않는다.
- 기존 Behavior 규칙: 오프라인 코드/테스트 존재. 실제 RGB/LiDAR 관측을 연결한 신호·앞차 판단은 미검증.
- N1/N2 noise profile과 Shadow 수집/분석 경로: B2에서 사용. 현재 실제 C 실행 진입점은 N0로 고정되어 N1 선택 기능이 없다.

## Planned — 다음 또는 확장 계획

**다음 기술 검증: N1 synthetic noise 조건에서 정상 offset 0 sensor closed-loop 1회.** 현재 NOT_RUN이며 기존 N0 명령을 N1 시험이라고 부르면 안 된다. 실행 전 진입점의 최소 연결 범위·고정 profile/seed·중단 기준을 확인해야 한다.

현실 GNSS 정확도·N1 폐루프 robustness·곡선·신호·앞차·실제 센서 fault·ROS2·OpenSCENARIO·Level 3-like는 검증 성과에 포함하지 않는다. N2는 현재 단순 estimator의 stress 한계로 운영 범위에서 제외한다.

C3 checkpoint: `aeed1e0c351b356d04559e85859a25e681fc2c8f`. 최초 C1 FAIL과 retry01 FAIL은 보존되어 있다. 변경 과정은 [발전 기록](02_PROGRESS_TIMELINE.md), 세부 누적 상태는 [STATUS](../STATUS.md), 다음 행동은 [NEXT_ACTIONS](../NEXT_ACTIONS.md)를 읽는다.
