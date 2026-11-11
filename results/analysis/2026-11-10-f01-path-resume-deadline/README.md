# F01 live-07 후속 — 경로 위험 재출발 및 완료 주기 deadline 수정

**READY_FOR_NEW_USER_SINGLE_TRIAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.**

이번 작업은 운영 수정·저장 입력 재처리·합성 종단검증·새 실행 준비만 수행했다. CARLA 서버, WSL, UAC를 실행하지 않았다. 과거 live-07 명령은 소진됐으며 재사용하지 않는다.

## 보존

수정 전 운영 소스·설정·검사·기존 분석 결과·README/HANDOFF·Git index/diff/status를 `F01_LIVE07_BEFORE_PATH_RESUME.zip`에 보존했다. 파일 내용 758개를 ZIP과 대조한 뒤 운영 수정을 시작했다.

- ZIP SHA-256: `56314352141998517af76ac5310b392bc9c1ca46c7e874eee5c5078d89ac3295`
- Git index SHA-256: `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9`
- live-07 실제 원본 1,279개는 원위치 보존 및 종료 시 해시 일치.
- 기존 `F01_LAST_VALID_4S_WEAK_REGION_BLOCKED.zip`, `F01_REACHABLE_REGION_UNBOUNDED_BLOCKED.zip` 해시 일치.
- 상세 파일별 해시: `preservation.json`. 실제 센서 대용량 원본은 ZIP에 중복 복사하지 않고 원위치 해시 목록으로 결속했다.
- reset/clean/stash/revert/commit/push 및 Git index 변경 없음.

## 운영 변경

357개 운영 파일 중 3개 수정, 354개 동일.

| 파일 | 변경 |
|---|---|
| `src/autonomy/pedestrian_last_valid_4s.py` | 현재 안전 관측 A와 검출 소실 B의 독립 허용 경로, 현재 위치 불명확 veto, 복수·소실 후보별 확인 |
| `config/scenarios/pedestrian_last_valid_4s_v1.json` | `visible_departure=CURRENT_OUTSIDE_NONCLOSING_WITH_LOST_TRACK_4S` 명시 결속 |
| `src/autonomy/adapters/scenario_phase.py` | 완료된 SR CYCLE의 deadline 폐기 및 기존 다음 PREPARE 2초로 원자적 이관; prepare 진입 시 갱신 금지 |

검사 추가: `tests/test_f01_visible_departure.py`. 기존 `tests/test_scenario_phase.py`의 완료 후 deadline 기대값 1곳을 새 계약에 맞췄다. 이전 검사 내용도 ZIP에 보존했다. 이전 4초 전용 검사의 “안전한 사람 재검출도 무조건 HOLD” 기대는 이번 요구로 대체되므로 그 전체 검사를 관성적으로 실행하지 않았다.

`pedestrian_resume.py`, `pedestrian_clearance.py`, `scenario_pedestrian_trial.py`, Controller, DDS transport/codec, 센서 실장·callback, road19 80m 경로, 목표20/주의25, SR 단일 tick/apply, 정상·Abort 0.2초, guard 0.05초를 유지했다. GT/NPC를 온라인 판단에 추가하지 않았다.

## 판단

기존 코드는 다른 모든 후보와 전방 공간이 안전하더라도 `elif e.measurements`에서 `CONFIDENT_PERSON_DETECTED_TIMER_RESET`을 반환해 재출발을 막았다.

현재 고신뢰 후보가 유효 RGB·Depth 전체 몸체/오차 영역으로 경로 반폭+2m 밖에 있고 비접근 연속 근거가 있으며, 모든 관련 후보 위험과 현재 전방 공간이 해소되면 A 경로를 허용한다. 신뢰 검출이 유지되면 전역 소실 타이머는 정상적으로 초기화되지만 A를 막지 않는다. 현재 검출됐지만 위치가 불명확한 후보는 과거 안전 위치로 대체하지 않는다.

다른 소실 후보는 별도로 유지한다. A에서도 소실 후보의 안전한 마지막 위치·비접근 근거·전방 공간 관측과 마지막 신뢰 검출 후 4초 경과를 요구한다. 다른 사람이 보인다는 이유로 삭제하지 않는다. B는 기존처럼 최초 검출 소실 프레임부터 4.0 simulation초를 확인한다. 두 경로 모두 상태 소유자의 1초 정지·추가 0.5초 연속 안전 확인·Depth 제동거리 제한을 통과해야 한다.

저신뢰 신규 후보 필터와 연결 가능한 기존 후보의 미확인 공간 차단은 유지한다. 재출발 뒤 현재 관측이 소실되면 B 조건을 기다리며 추가 정지할 수 있다. 소실 자체를 CLEAR로 처리하지 않는다.

## 실제 저장 입력 재처리

| 입력 | 프레임 수 | 수정 전 최초 RESUME | 수정 후 최초 RESUME |
|---|---:|---:|---:|
| live-07 `fcaec198…` | 386 | 없음 | **110560** |
| live-06 `bd241b72…` | 464 | 116801 | **116801** |
| live-05 `69adc78e…` | 1,173 | 없음 | **103930** |
| road12 실제 성공 `8a7b66a8…` | 547 | 없음 | 없음, 547개 목표 동일 |

live-07은 저장 RGB·Depth bytes와 detector 출력을 운영 생산기에 다시 전달했다. 기존 3 Run은 이미 검증됐고 이번에 바뀌지 않은 투영 결과를 재사용하고 raw 해시를 대조한 뒤, 변경된 정책→strict codec→독립 core 계약→Controller를 재계산했다. 실제 detector 모델을 새로 실행한 결과나 새로운 물리 주행 결과가 아니다. 수정 전 비교는 이번 ZIP의 정확한 이전 정책으로 계산했다.

live-07: 110470의 일시적 CLEARANCE_CONFIRM은 다음 프레임에 별도 후보 소실로 초기화된다. 소실 후보의 별도 조건이 충족된 **110550에 CLEARANCE_CONFIRM**, 0.5초 뒤 **110560에 RESUME**. 목표 `0.05m/s`, throttle `0.02795`, brake `0`, steer `-0.00023865078222352014`이다. 110603까지 더 이상 검출 존재만으로 차단하지 않는다.

총 2,570프레임 중 측정 경로 침범 258프레임에서 양의 목표/RESUME 0건. live-06의 모든 464개 목표 동일, road12의 모든 547개 목표 동일. road12 과거 물리 성공을 현 선택형 4초 정책으로 재현하지 못했던 기존 한계는 해소됐다고 주장하지 않는다. 사람 실제 신원/배경 오탐 정답은 일반적으로 UNKNOWN이다.

모든 재계산 reply 크기 <65,536. 최대 62,736자. 원본 입력·timestamp 변경 없음. 상세: `replay-assessment.json`, 각 `*-replay.json`.

## CYCLE_DEADLINE 원인

live-07 epoch386, request386, 입력110603→readback110604의 **SR monotonic** 기록:

| 구간 | ms |
|---|---:|
| BEGIN ACK | 27.737 |
| request 생성→codec/admission 완료 | 99.726 |
| peer publish→reply 수신 | 21.169 |
| core 내부 compute 전체(별도 core 시계 차분) | 19.628 |
| reply validation→consume | 4.627 |
| consume→apply 권한 | 15.194 |
| apply API | 0.028 |
| native tick | 3.227 |
| tick return→readback 검증 | 3.860 |
| END ACK | 11.174 |
| **BEGIN 시작→CYCLE_COMPLETE 전체** | **194.683** |
| **완료→잘못된 이전 deadline Abort** | **8.880** |

포함 관계가 있는 구간들이므로 표 값을 모두 더하면 안 된다. 준비 단계는 별도 약323.361ms이며, 그 안의 detector144.280ms는 이 CYCLE 200ms 구간 이전이다. 정상 시작 후19.3 simulation초는 한 주기 처리시간이 아니다.

SR `PhaseContract.readback()`은 END ACK 후 guard를 검사하고 COMPLETE로 바꿨지만 guard.deadline을 이전 CYCLE 값으로 남겨 뒀다. 다음 guard 검사가 이미 완료된 lease를 만료시켰다. 원격 core는 기존에도 END ACK publication 완료 후 CYCLE을 폐기했으므로 SR측 결함이다.

수정은 CYCLE의 마지막 guard 검사·완료 기록 후 같은 lock 안에서 **기존 다음 PREPARE 2초를 시작**한다. 후속 평가·로그도 이 준비 예산에 포함하고 실제 prepare 진입에서 다시 늘리지 않는다. 새 제어·tick 권한은 생기지 않는다. 미완료 요청/늦은 tick/readback/END ACK의 0.2초 제한과 Abort/guard는 유지된다. 준비가 멈추면 PREPARE_DEADLINE으로 중단한다.

센서 수신과 동기화, RGB·Depth 투영/로그, 후보 필터/추적/정책/Controller 개별 시간은 원본에 분리 계측되지 않아 UNKNOWN이다. 완료 후 8.88ms의 정확한 세부 호출자도 기록만으로 분리하지 않는다. 69개 저신뢰 후보를 지연 원인으로 단정하거나 관측값을 꾸미지 않았다. codec/admission 99.726ms 구간의 세부 지연 원인도 미확정이며, 이를 이유로 안전검사를 제거하지 않았다. 상세 원본 시각: `deadline-analysis.json`.

## 집중검증

- Python unittest 최종 **24개 PASS**: 판단/완료 deadline 8, 직접 영향 phase/END/늦은 native return 13, 공식 80m 1, 재진입/소실 1, codec·통신·소유권 오류 묶음 1. 마지막 묶음 내부 여러 fault injection은 중복 합산하지 않는다.
- 정상/Abort0.2초 및 guard0.05초 유지. 늦은 미완료 제어/END ACK 차단, 완료 후 이전 deadline 통과, 다음 PREPARE 유한·재갱신 금지 PASS.
- 공식 sensor factory/callback→producer→strict codec→독립 core 계약→단일 Controller→SR apply/다음-frame readback: 각각 **669회**, ACK **2,007**.
- 합성 20km/h 목표 접근→위험 정지·1초→현재 고신뢰 경로 밖 재출발(frame244)→소실 후 보수적 추가 정지→4초+0.5초 후 재출발(frame451)→**79.780453m/80m 허용 종점, 1초 정지**→최종 제동·정리 PASS.
- 별도 소실4초→첫 재출발→실제 센서 fixture 재진입 정지→두 번째 재출발→Depth 무효 제동·정리 PASS (`absence-reentry.json`). World/운동/Bus는 합성이다.
- 현재 위치 불명확, 다수 중 위험1개, 경로 안 사람, 접근 추세, 연결된 저신뢰 미확인 공간, Depth/stale/frame/session 오류는 차단. 신규 저신뢰 필터와 기존 물리 장애물 Depth 제한 유지.
- 초기 NumPy 경로 누락은 실제 검사 본문 실행 전 loader ERROR였으며 `focused-01.log`에 보존하고 환경 경로만 보완했다. ZIP 첫 검증의 Windows 구분자 문제도 운영 수정 전에 해결했다.

## 새 단일시험

- 새 Run: **`m4sr-live3-4df0c5bf05ef436787611c32f3439570`**
- Source manifest: `source-manifest.json`, 357개.
- manifest SHA-256: `32740e8b819f617107c8605aeb3872ea4964fbfe592736b424de8d2a5a8045b5`
- helper 6개, Python compile/import·scenario/선택·해시 결속 PASS.
- PowerShell parser·실제 승인 검사 함수·60초 초과 거부·관리자 finally·한글 허용 RecordPath 확인 PASS. Apply/Restore 실행은 하지 않았다.
- 사용자 실행 직전 현재 프로세스/포트/디스크/WSL/방화벽/WER 읽기 전용 gate 필요. 지금 현재 외부 상태 PASS라고 주장하지 않는다. 이후 공식 WSL import gate와 직접 UAC Apply/Restore를 유지한다.
- 승인 미발행·claim/WSL/UAC/CARLA 시작 0. 실행 명령은 `POWERSHELL_COMMAND.txt`와 새 live-08 `observe-once.ps1`.

READY는 실행 준비 완료이며 실제 주행 성공이 아니다. 저장 입력 재계산과 합성 성능으로 native CARLA/DDS 지연·크래시를 보장하지 않는다. 정당한 미완료 주기 시간 초과는 계속 안전중단한다. 사용자 OBSERVE 및 두 UAC 확인 후 1회만 실행하며 자동 재시도하지 않는다.
