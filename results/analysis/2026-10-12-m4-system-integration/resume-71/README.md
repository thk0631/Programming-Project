# 재개71 최종 결과 — 실제 RPC PASS / Live3 0/3 / M3 센서 관측 연결

## 실제 기능 결과

Run `m4sr-live3-12455ac5c84b4f479c706096dad93bb5`. 최종 **LIVE3_PREFLIGHT_BLOCKED**, 정상 step/consume/apply/readback **각0/3**, ACK0. 실제 원격 Controller 계산·센서·추론·SR·ROS2 peer/core는 NOT_RUN이다. UAC/서버가 실제 승인·실행됐다는 사실을 전체 통합 성공으로 확대하지 않는다.

| 실제 항목 | 결과 | 원본 |
|---|---|---|
| 새 직접 승인·대화형 UAC 확인 | 사용자 답변 보존 | direct-approval.json |
| UAC Apply | 1회, 실제 자식 PID19632, exit0, 독립 적용 확인 | prepare-attempt-01/admin-apply-result.json, applied-readback.json |
| WSL·네트워크·환경 import | 신규1회, Plan PASS, import peer/core exit0(ROS Context0) | prepare-attempt-01/ |
| CARLA 서버 | 1회, PID15512 | results/m4/동일Run-server/server-started.json |
| 실제 RPC | PASS; client/server0.9.16, Carla/Maps/Town02, World3864824686713182196, 0.05739826초 | 동일Run-checks/preparation-invocation/gate.json |
| RPC 이후 창 표시 | FAIL: Owned RPC listener missing | 동일Run-checks/window-show.stderr.log |
| SR/peer/core/인지·차량 명령 | 0회, 실제 3주기 NOT_RUN | 동일Run-checks/supervisor-result.json |
| CYCLE_DEADLINE / R67 소스검증 이동 효과 | NOT_VERIFIED, 정상 CYCLE 미진입 | cycle-timing.json |
| 서버·감독기 종료 | 각각 exit0, 강제종료0, 프로세스/포트0 | 동일Run-checks/lifecycle.json |
| Actor·World | 프로젝트/SR Actor생성0, runtime 미진입, World 복원 NOT_VERIFIED | world-restoration-external.json |
| UAC Restore·Windows | 1회, PID25560 exit0, Persistent/ActiveStore·WER 독립 원복 PASS | prepare-attempt-01/restored-readback.json, network-result.json |
| WSL | holder STOP LF exit0, 소유PID 잔존0, 즉시Running 후 14:09:12 KST 독립조회 Stopped | state-independent-final.json, owned-process-final.json |

서버 재시작·시험 반복0, 이번 승인 소진·재사용금지. 실제 리스닝의 부정확한 OS 관측과 성공한 RPC 응답을 분리한다. 실제 gate가 null/FinWait1을 Listen으로 바꾼 것이 아니다.

## 확인된 단일 차단 결함과 종료 후 수정

**CONFIRMED**: 공식 RPC 준비가 성공한 뒤 `invoke_m4_scenario_session.ps1`이 호출하는 `m3_pi_window.ps1`의 Show 분기가 종전의 2000/Listen 단독 조건을 다시 요구했다. 같은 실제 저장 관측은 2000=enum FinWait1, 2001=null, 2002=Listen이었다. 창 표시 API에 이르기 전에 예외가 발생했으며, 실제 창이 없거나 사용자가 보지 않았다고 단정하지 않는다.

실행 종료·원복·동결소스 확인 **이후** 다음 최소 변경을 했다.
- `m3_pi_window.ps1: Assert-M4WindowRpcEvidence`: 공식 RPC gate의 Run/PID/실행파일/생성시각/버전/지도/World ID/비변경 응답과 기존300초 준비창, 현재 살아 있는 PID 및 예약포트 소유를 확인한다. 확인된 RPC를 OS Listen 문자열로 다시 대체하지 않는다. 외부/누락 owner, endpoint 없음, 잘못된 proof, 만료는 차단한다.
- `invoke_m4_scenario_session.ps1`: **Live3 Show에만** gate path와 expected Run 전달. 기존 기본 Show/Inspect의 Listen 조건, Close 소유권, 실제 창 가시성 확인, 런타임 직전 전체 소유권검사 유지.
- 실제 PS 함수·실제 스크립트를 실행하고 OS/native window만 대역으로 바꾼 13개 검사 PASS. 기존 window 소유권/시각 검사2 PASS. 재개71 실제 FAIL을 변경하지 않으며 수정 후 actual은 NOT_RUN이다.

## M3 새 기능: RGB/Radar 기반 위치·위험 관측 생산기

`adapters/conflict_observations.py: ConflictObservationAdapter.collect/_measure/step`에 기존 `VehicleShadowResult.raw_detections`와 `FrontRadarPacket`, `EgoEstimate`/4-origin, `SimulationClock`를 연결했다. 별도 모델 호출·GT·CARLA 객체 입력은 없다.

1. 기존 0.1 연결 기준으로 car/motorcycle/bus/truck 및 person 원시검출을 각각 교차차량/보행자로 나눈다. 기존 차량-only 후보 필터가 person을 버린 뒤의 목록을 사용하지 않는다. suitcase를 차량으로 바꾸지 않는다.
2. 기존 장착행렬·핀홀 투영으로 같은 프레임 Radar 반사점을 bbox에 연결한다. 복수 bbox(다른 class 포함)에 해당하면 모호한 점으로 제외한다. 센서 기반 위치/자세로 CARLA y-right를 project y-left 좌표로 변환한다.
3. 충돌구역 안에 연결된 **표면 반사점**이 있으면 RISK 근거를 기록한다. 객체 중심·전체 크기·정확한 정체성으로 확정하지 않는다. 원시 radial velocity는 그대로 보존하고 Cartesian 속도/TTC로 사용하지 않는다.
4. source/frame/time, 카메라·Radar identity, GNSS/IMU 이전·현재4출처, age, 중복/역행/누락·센서ID변경을 검사한다. 관측 ID는 frame-local이며 tracking ID는 None. 연속 프레임이 곧 같은 객체 추적이나 이탈 증명이 되지 않는다.
5. coverage/occlusion/free-space/exit는 UNKNOWN 또는 NOT_PROVEN. 크기·위치오차 한계·Cartesian 속도는 None. 관측 부재는 CLEAR가 아니다. 정적 구역·평면/무왜곡 카메라 근거는 명시적 구성으로 요구하며 실제 M3 구역/인지 안전성은 미검증이다.
6. `scenario_sensors.py: FrontPipeline`에 선택적 `conflict_observer`를 추가했다. 기본 None으로 기존 M4 입력·선행차 정책 불변. 추론을 재사용하는 frame에 새 conflict 관측을 꾸며 넣지 않고 INVALID로 보낸다.
7. `m3_conflict_core.py`→`crossing_yield.py` 입력 경계는 SensorEgoProvider의 실제 **DERIVED EgoState+4 SENSOR 출처**를 그대로 검증한다. 출처를 SENSOR로 바꾸지 않았다. 새로운 producer의 미확인 coverage는 선택적으로 활성화한 코어에서 UNKNOWN→정지 target→기존 Baseline Controller throttle0/brake1로 연결된다. 실제 Runner feature는 비활성이고 실제 주행 허용은 NOT_READY다.

합성 입력의 위험·기하·오류·관측소실·기본값·코어연결 검사19개와 직접 영향 기존 M3 코어17개 PASS. 센서 기반 파생 EgoState에 출처가 없으면 FAULT이며, 올바른4출처·불완전 coverage는 UNKNOWN임을 별도 확인했다.

저장 R19 입력의 제한된 읽기 재계산도 보존했다(새 추론0). 114218은 DERIVED Ego/센서자료를 수용하고 교차후보2·person후보6을 기록하되 CLEAR는 생성하지 않았다. 114219에는 당시 새 추론이 없어서 INVALID. 114220의 명령 원본에는 이 재계산에 필요한 ego_estimate가 없어 NOT_VERIFIED로 남겼다. **합성 계약 구역**을 사용한 자료형/투영 연결 확인이며 실제 교차차량·보행자 위치나 안전주행 검증이 아니다. 재개19 실패·오분류 판정은 불변.

## M5와 기존 평가 API

재개70에서 삭제됐던 M1/M2 `evaluate` API를 R69 해시와 일치하는 원문으로 복구했다. 새 M5 분류·집계 코드는 유지하고 기존 API2+기존M5분류6 검사 PASS를 확인했다.

`evaluation.load_record`에 environment A/B↔scenario ID↔evaluation unit를 명시했다. NORMAL_DRIVING, BRAKE_ONLY_DIAGNOSTIC, SENSOR_STATIC, INFRASTRUCTURE_ONLY, OFFLINE_CONTRACT를 분리한다. 성공률 적격성에는 정상주행 근거·명시적 IN_ODD 근거(동일Run/환경/시나리오/단위)·source manifest가 모두 필요하다. 기존 결과의 PASS/FAIL 수치와 원판정은 바꾸지 않는다.

새 catalog6건에서 R71은 A/정지선행차/BRAKE_ONLY_DIAGNOSTIC의 PREFLIGHT_BLOCKED. 원본 R28 ACTUAL_PASS·R19 SAFE_ABORT(원판정 NOT_PASSED) 유지. A/B의 적격 IN_ODD 반복실행은0, 성공률null이다. 단위가 빠진 과거 기록이나 미실행을 임의 분모로 넣지 않는다. 관련 M5 검사 최종9 PASS.

## 검증·보존 범위

고유 **62 PASS**, 테스트 실행86건/중복24건, 검사 FAIL0. 변경 직후 초기 검증과 추가 실제 형식 발견 후 입력경계 회귀를 분리했다. R70의136 전체·DDS C7·threaded163 재실행0. 작성/분석 도구 오류는 authoring-errors.json에 별도 기록했다(검사 FAIL이나 actual 재시험으로 숨기지 않음).

운영소스290·helper6은 실제 실행 동안 불변 확인. 이후 변경7파일은 post-execution-source-delta.json / post-execution-implementation.diff / source-manifest-post-execution.json에 분리했다. 실행 시 동결 manifest는 source-manifest.json에 그대로 남겼다. before 원문과 최초 오류, 기존 V1/V2 본문·R70 원본·R71 raw는 보존한다. Git commit/push·Notion·설치0.

## 다음 핵심 작업

새 승인으로 **수정된 Live3 창 표시 연결을 거쳐 실제 센서→원격 Controller 3주기**를 검증하는 것이 M4 우선순위다. 같은 Run/승인 재사용 금지. 실제 정상cycle .2초·Abort .2초·guard .05초 그대로. 원격 step이 아직 0이므로 CYCLE_DEADLINE 해소나 유한 진단 정책의 필요성을 이번 데이터로 판단할 수 없다.

M3 다음 핵심은 같은 객체의 센서 추적·Cartesian 이동/차체 범위 및 별도 자유공간·이탈 증거 생산기다. M5는 명시적 A/B 적격기준이 있는 실제 반복실행을 받아 집계한다. 전체80%와 IN_ODD90% 달성률은 아직 산정하지 않는다.

---

# 재개71 진행 기록 — 새 직접 승인 대기

실행 후보와 준비파일은 final-folder-check.json에 기록했다. 재개70 actual Run 및 예산은 재사용하지 않는다. 새 승인 질문을 전달했으며 WSL/UAC/CARLA/RPC/DDS/추론은 0회다. 승인 대기는 시험 실패 판정이 아니다.

## 기존 기능 복구
재개70의 M5 evaluation.py 변경에서 기존 M1/M2 evaluate API가 삭제됐음을 실제 호출부와 비교해 확인했다. HEAD의 기존 함수 파일 해시 33c5445a849c82213922795619687ec5dce64b8e3778ace4a67b9dcc2c7f9485가 재개69 기록과 일치한다. 해당 함수만 원문 복구했으며 새 분류·집계 코드는 유지했다. 기존 평가2·M5분류6 검사 첫 실행8 PASS. 재개70의 원본과 136 PASS 기록은 수정하지 않는다.

준비자료 작성 중 인코딩 이름 utf8-sig 오타로 1회 중단 후 utf-8-sig로 고쳤다. helper/승인 생성 전의 오프라인 작성 오류이며 자원시작이나 actual 재시도는 없었다. 최초 오류는 preparation-authoring-first-error.json에 보존한다.

## 실행 후 분기
UAC 또는 실제 준비 차단이면 소유 자원/설정을 먼저 정리하고 M3 RGB/Radar 관측 생산기를 연결한다. 표면 반사점과 객체 중심/크기·Cartesian 속도·영속 ID·자유공간은 구분한다. 미검증 값으로 안전 출발을 허용하지 않는다. M5에서는 무가속 진단과 정상주행 평가 단위를 분리하며 미실행을 성공률에 포함하지 않는다.
