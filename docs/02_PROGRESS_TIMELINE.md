# 2026-09-21 공식 마감 — C6 PASS → M2 COMPLETE

1. C5 코드/결과 checkpoint 후 사용자가 마지막 실제 검증을 단일 availability loss로 제한했다.
2. C6 신규12/12,Windows/WSL369/369 PASS 뒤 전용fresh server에서 N0/seed2042 정상READY99회→cycle101 GNSS packet1개 차단→같은cycle INVALID/ABORT→고정안전제동→GT1.000000015초정지. runtime ABORTED/test18/18 PASS,충돌0.
3. 새 live final counter/ledger/inventory/PNG73장·33,537,084bytes 실제일치. cleanup/복원/사후async/null/actor0/전용server exit0. 기존 C5 당시 NOT_RUN은 과거 사실로 보존한다.
4. 사용자가 **M2 — Sensor-based Ego-State / Localization closed-loop validation COMPLETE**를 확정했다. N1편차/별도Ctrl+C/곡선/N2폐루프/다중fault는완료요건밖선택확장이다.
5. C6코드·테스트4파일 checkpoint a3886e6 정상push 후 경량증거/완료기록을 별도commit으로 보존한다. 이번마감은 새시험/주행없이 기록만 수행한다.

M0/M1완료유지,M2완료,M3/M4/M5완료아님. 다음은 **M3 신호·전방차량 Perception/Behavior 최소 범위 설계**이며 구현미착수다. [공식 요약](M2_COMPLETE_2026-09-21.md).

---
아래는 당시 기록을 보존한다.

# 2026-09-21 추가 기록 — C3 이후 C5까지

| 단계 | 확인된 결과 | 해석과 제한 |
|---|---|---|
| C4 | N1 seed2042 실제 센서 폐루프 PASS | synthetic noise이며 현실 센서 정확도 검증이 아님 |
| C5 R2 | seed3042 PASS | 명시적 Town02 준비 후 실행; 세션 사건은 별도 기록 |
| C5 R3 | seed4042 runtime FIRST_RUN_PASS / 최초 audit FAIL | 마지막 cycle byte와 final drain byte를 같은 시점으로 비교한 오류 |
| C5 재감사 | 불변 원본으로 corrected offline re-audit48/48 PASS; 세 seed3/3 PASS 인정 | 최초 audit FAIL 유지. 새 live counter는 실제 CARLA NOT_RUN |
| 9/21 checkpoint | 코드·테스트와 경량 결과를 분리 보존 | 기존357/357 로그·코드해시 확인만 수행, 새 테스트/주행 없음 |

Repeated unexpected sync, 복구 후 관측 불일치, PID11004 UI hang와21:07KST 수동 종료는 root cause unresolved인 세션 사건이다. CARLA 버그나 N1 성능 FAIL로 확정하지 않는다. 다음은 **M2 완료 기준 검토 및 추가 검증 필요 여부 결정**이며 M2 전체 완료는 아직 확정하지 않는다.

[C5 최종 근거](M2_C5_FINAL_CAPTURE_REAUDIT_2026-09-17.md) / [checkpoint 분류](M2_C5_CHECKPOINT_2026-09-21.md).

---
아래는 C3까지의 발전 기록 원문이다. 당시 NOT_RUN과 다음 작업을 소급 수정하지 않는다.

# 프로젝트가 지금 구조에 이르기까지

읽는 시간: 약 5분. 결과뿐 아니라 **왜 다음 단계가 필요했는지**를 설명한다. 과거 FAIL/PASS와 당시 설계는 보존한다.

| 단계 | 수행한 일과 확인한 사실 | 다음 단계로 간 이유 |
|---|---|---|
| M0 | 순수 Python 자료형·판단 구조·단위 테스트, 개발환경 기반 | 모의 입력만으로 실제 제어를 증명할 수 없었다. |
| M1 — 9/15까지 | GT 기반 Route/Controller로 Town02 약90m·20km/h 실제 주행. 정상3/3,편차2/2,보완 후 Ctrl+C1/1 PASS | 제어 기반은 확보했지만 입력은 시뮬레이터 정답이었다. |
| M1 후 문제 인식 | GT는 실제 자동차가 그대로 받을 수 없는 정답. 처음에는 Level 3-like·ODD·Scenario 확장도 검토 | 확장 기능보다 센서 입력에서 시작하는 기본 파이프라인이 먼저 필요했다. |
| 9/16 조교 면담 | 수정 전사·요약에 센서 기반 인지/판단/제어 우선,범위 제한,평가·실패 분석의 중요성이 기록됨 | 팀은 Sensor-first로 M2 이후 순서를 재설계했다. 조교 의견과 팀의 구체 설계 결정을 구분한다. |
| M2-A | 센서 출처·frame·timestamp·유효성 계약,좌표/yaw 변환,차분속도,GT 분리를 오프라인 구현 | 단위 테스트의 좌표식과 시간 계약이 실제 CARLA 센서에서도 맞는지 확인해야 했다. |
| M2-B | 실제 Town02 좌표 교차검증,정지 GNSS/IMU capture,GT 제어+Sensor Shadow | 무잡음 한 번의 작은 오차만으로 센서 제어 진입 기준을 정할 수 없었다. |
| M2-B2 | N0/N1/N2 합성 잡음,calibration/holdout 분리,Gate freeze. N0/N1 holdout은 추천2D 기준 통과,N2 기준 미달 | 고도 잡음이3D 차분속도에 양의 편향을 만들었다. 2D 채택과 입력 이상 중단 경로가 필요해 당시 CONDITIONAL. |
| M2-C0 | 실제 provider의2D baseline,INITIALIZING/READY/INVALID/ABORT,stale 재사용 금지,오프라인 회귀 | 실제 센서 추정값으로 차량을 제어할 준비를 검증했다. 당시 실제 센서 폐루프는 NOT_RUN. |
| M2-C1 최초 | 센서 제어로 종점까지 갔으나 termination/evidence 실패로 전체 FAIL | 제어 성능뿐 아니라 종료·증거·정리까지 일관되어야 시험이 완료된다. |
| Recovery | sensor/GT projection hint 분리 유지,예산 초과 controlled failure,최상위 결과 저장,raw replay/회귀 | 오프라인 PASS는 실제 callback·촬영·복원까지 보장하지 않아 실제 retry가 필요했다. |
| retry01 | 물리 주행·저장 성공. 사후 exact float 비교와20샘플≈0.95초 문제가 드러남. 종합 FAIL 보존 | 수치의 반올림과 판정 의미를 분리하고 실제 timestamp 기반1초 정지가 필요했다. |
| 의미 보완·통합 | 명시적 작은 수치 tolerance,Sensor/GT 독립 elapsed≥1초 timer,중간 이탈 reset | 기존 retry01을 소급 PASS시키지 않고 새 기준을 별도 실제 실행으로 검증했다. |
| retry02 | 독립 Sensor/GT 각각1.000000015초,저장·cleanup·복원까지 RETRY_PASS | 한 번의 성공 뒤 동일 조건 반복성을 확인했다. |
| M2-C2 | retry02=R1에 R2/R3 각1회 추가,동일 N0 정상3/3 PASS | Route 위 출발만으로는 실제 위치 편차를 표현·복구하는지 알 수 없었다. |
| M2-C3 | 기존 spawn-offset 인자 최소 연결 후 N0 ±0.5m 각각1회,2/2 PASS | 현재 중간 milestone. N1 sensor closed-loop는 아직 NOT_RUN. |

## 대표 실패 사례: 차량은 도착했지만 전체 시험은 FAIL

```mermaid
flowchart TD
    A[최초 C1: 센서 제어로 실제 종점 도달] --> B[종료용 projection hint 유지 실패]
    B --> C[종료 판단용 progress 약18m 정체]
    C --> D[정상 종료 못 함 / 촬영 지속]
    D --> E[450 PNG / evidence 200MiB 초과]
    E --> F[후처리 interrupt / top-level 저장 방해]
    F --> G[최초 전체 FAIL 보존]
    G --> H[센서·GT hint 분리 / 예산·저장 보완]
    H --> I[오프라인 replay·회귀]
    I --> J[retry01:20샘플은 약0.95초]
    J --> K[독립 elapsed-time 기준≥1초 통합]
    K --> L[retry02 완전 PASS]
```

**Projection hint**는 경로의 어느 선분 근처를 탐색할지 이어 주는 상태다. 실제 제어기가 유지하던 힌트와 종료/평가용 투영 상태를 혼동하면 차량의 이동과 진행률 기록이 어긋날 수 있다. 이 문제를 “Controller가 경로를 못 따라갔다”로 뭉뚱그리지 않았다. sensor 제어/종료와 GT 평가의 힌트를 독립적으로 유지하고, 한쪽을 바꿔도 다른 쪽 결과가 변하지 않는지 오프라인으로 확인했다.

retry01 사후 재계산의 최대 약2.8×10⁻¹⁶ 차이는 부동소수점 합산 차이로 확인했다. 수치 필드만 작은 허용오차로 비교하고 frame·상태·순서는 정확히 비교한다. 또 **20Hz에서20개 샘플의 처음~끝은19간격=0.95초**이므로 이후 M2-C에는 실제 timestamp 연속1초 기준을 적용했다. 이전 M1 및 당시 결과를 새로운 기준으로 소급 판정하지 않는다.

원인 분석 → 최소 수정 → 오프라인 회귀 → 별도 실제 실행 → 과거 원본 보존이 개발 방식이다. 실패를 지우거나 threshold를 낮춰 성공으로 만드는 방식은 사용하지 않는다.

## 현재 해석의 경계

- M1 GT 성공은 센서 인지 성공으로 바뀌지 않는다.
- B2 N1 Shadow 통과는 N1 센서 폐루프 성공이 아니다.
- 최초 C1 FAIL, retry01 종합 FAIL, retry02 PASS는 서로 다른 실행이다.
- C2 세 번의 N0 성공을 현실 환경 재현성으로 일반화하지 않는다.
- C3 복구 기준은 공식 수업 기준이 아닌 내부 비교 기준이다.

관련 근거는 [상세 증거 지도](01_PROJECT_OVERVIEW.md), 현재 수치는 [CURRENT_STATUS](03_CURRENT_STATUS.md), 다음 행동은 [NEXT_ACTIONS](../NEXT_ACTIONS.md)에서 확인한다. 조교 면담 의견·우리 결정·미정 후보는 [DECISIONS](DECISIONS.md)에 구분되어 있다.
