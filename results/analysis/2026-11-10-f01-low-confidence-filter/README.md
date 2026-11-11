# F01 신규 저신뢰 후보 필터 — road19 단일시험 준비

**READY_FOR_USER_SINGLE_TRIAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.**

현재 선택형 4초 정책의 신규 저신뢰 후보 차단을 수정했다. 저장 입력 재계산에서 live-06은 116791 CLEARANCE_CONFIRM → 116801 RESUME이다. 실제 새 물리 주행 성공을 뜻하지 않는다. Windows 현재 상태는 사용자 실행 직전 읽기 전용 gate에서 새로 확인하며, 실패하면 시작하지 않는다.

## 보존 및 변경 범위

- 수정 전 보존: `F01_LAST_VALID_4S_WEAK_REGION_BLOCKED.zip`
- SHA-256: `859efb0b822b867b5d830d27dcf8add4a8d75246f7423c46b8b522ffd143932f`
- 파일별 복원 해시는 `preservation.json`; 기존 소스·설정·검사·문서·이전 분석·Git index와 diff를 포함한다. 실제 센서 원본은 원위치에 보존하고 별도 해시 목록으로 확인했다.
- 이전 `F01_REACHABLE_REGION_UNBOUNDED_BLOCKED.zip`도 보존했다. SHA-256 `72a71a92d0a64da63bd059cc04611aa7866f0efa170e4412d96f7cf0559bad68`.
- 운영 manifest 357개 중 **3개 변경, 354개 동일**. Git index 변경 없음. reset/clean/stash/commit/push 없음.

| 변경 파일 | 내용 |
|---|---|
| `src/autonomy/pedestrian_last_valid_4s.py` | 신규 저신뢰 후보 제외, 기존 가설 연결 후보 유지, 재관측으로 과거 불확실성 해소, 진단 JSON·응답 크기 보완 |
| `config/scenarios/pedestrian_last_valid_4s_v1.json` | 명시적 저신뢰 필터 규칙 결속 |
| `config/scenarios/f01_resume_policy_selection.json` | 다음 road19 시험에 4초 정책 명시 선택 |
| `tests/test_f01_low_confidence_filter.py` | 신규 집중검사; 기존 검사 파일은 보존 |

`pedestrian_resume.py`, `pedestrian_clearance.py`, `scenario_pedestrian_trial.py`, 공통 Controller·센서 생성/callback·DDS·SR tick/apply·안전기한 소스는 이번에 변경하지 않았다. README/HANDOFF에는 새 인계만 추가한다.

## 판단 변경

confidence <0.5이며 기존 채택 가설의 현재/마지막 유효 bbox와 연결되지 않는 후보는 person 존재·재출발 차단 목록에 추가하지 않는다. 원본은 삭제하지 않는다. `filtered_new_person_candidates`에 raw index와 confidence, 공통 `filtered_new_person_reason`에 제외 이유를 기록한다. 제외 후보의 실제 정체는 UNKNOWN이다.

기존 가설과 연결될 수 있는 약한 후보는 유지한다. 연결된 미확인 경로 영역은 신선한 관측으로 비어 있음이 확인되거나, 같은 가설이 다시 정상 측정되어 충분히 경로 밖으로 이탈한 경우에만 해소한다. 독립 후보를 합치거나 타이머만으로 삭제하지 않는다. 기존 경로 안/위치 불명 가설, 센서 오류, 현재 Depth 부족은 계속 차단한다.

마지막 위치는 LAST_VALID_MEASUREMENT이며 현재 실측 위치가 아니다. 제한된 F01의 정적 위치 가정, 1초 물리 정지, 4.0 simulation초 신뢰 검출 소실, 현재 전방 공간, 0.5초 연속 확인은 유지한다. GT/NPC는 온라인 판단에 추가하지 않았다.

## 전체 과거 자료 목록과 재처리 범위

전체 목록·해시·중복·과거 검사 목록: `f01-inventory.json`, 읽기 쉬운 Run 표: `RUN_INVENTORY.md`.

- F01 주행 준비/실행 **17 Run**: runtime 결과 10개, 센서 기록 8개. 나머지는 준비 차단/입력 없음으로 구분했다.
- 별도 정적 관찰 실패 **2 Run**도 보존·목록화했다. 주행 재처리나 새 시험에 연결하지 않았다.
- 센서 기록 5,087행, 원본 RGB/Depth 파일 **8,983개**, 동일 내용 해시 중복 0개.
- 실제 제어 요청이 있는 **5,070프레임 전부** 재처리: RGB·Depth 6 Run 3,884프레임 + 초기 RGB/Radar stop-only 2 Run 1,186프레임. 나머지 17행은 초기 수집 등 제어 요청이 없는 행이며 새 제어 시각을 만들지 않았다.
- 초기 2 Run에는 Depth/4초 계약이 없으므로 기존 stop-only 계약으로 재처리했다. 이를 4초 재출발 PASS로 세지 않는다.
- F01 관련 검사 24파일/112개 사례와 저장 합성 결과를 목록화했다. 직접 영향 집중검사 11개와 기존 F01 안전·기하·codec 검사 20개를 실행했다. 전체 112개를 모두 재실행했다고 주장하지 않는다.

| 실제 입력 | 프레임 수 | 변경 전 4초 정책 | 수정 정책 | 남는 조건 |
|---|---:|---|---|---|
| road19 live-06 `bd241…` | 464 | 재출발 없음 | **116801 RESUME** | 새 물리 주행은 미실행 |
| road19 live-04 `48f735…` | 554 | 재출발 없음 | 동일 | 4초 연속 소실 미충족 |
| road19 live-05 `69adc…` | 1,173 | 재출발 없음 | 동일 | 4초 연속 소실 미충족 |
| road12 재출발 후 정지 `6075…` | 583 | 재출발 없음 | 동일 | 과거 채택 후보의 위치/경로 근거 부족 |
| road12 과거 성공 `8a7b…` | 547 | 재출발 없음 | 동일 | 기존 4초 정책의 미확인 가설 유지 |
| road12 Depth 실패 `b72c…` | 563 | 재출발 없음 | 동일 | 마지막 유효 사람 위치 없음 |

`preserved-policy-comparison.json`은 ZIP에 보존한 **수정 직전 4초 정책**과 직접 비교한다. 3,884프레임 중 live-06의 마지막 4프레임만 목표속도가 바뀌었다. 나머지 목표속도는 동일하다. road12의 과거 실제 성공을 새 4초 정책이 재현하지 못하는 기존 한계는 남아 있으며, 이번 변경으로 해결했다고 하지 않는다.

## live-06 상세

| frame | 판단/근거 | 제어 재계산 |
|---|---|---|
| 116704 | H6 마지막 유효 위치 기록 유지 | 과거 위치를 현재 측정으로 바꾸지 않음 |
| 116710 | 마지막 고신뢰 person | 소실 타이머 초기화 |
| 116711 | 신뢰 검출 소실 시작 | 연속 simulation timestamp 사용 |
| 116791 | 4.0초, H1~H6 마지막 위치 조건·현재 Depth 27.6m, CLEARANCE_CONFIRM | target 0, throttle 0, brake 1 |
| 116801 | 4.5초, 연속 확인 0.5초, RESUME | **target 0.05m/s, throttle 0.02795, brake 0**, steer 0.0004657502 |
| 116804 | 마지막 저장 제어 입력 | target 0.20m/s, throttle 0.1145, brake 0 |

116791/116801에는 각각 신규 저신뢰 후보 69/68개가 제외되었다. 이전 보고의 15/14개는 이 중 옛 정책에서 미관측 경로 교차로 차단했던 부분집합이다. 연결 가능한 후보는 별도로 유지했고, 최종 미해소 연결 위험은 없었다. 독립 기록에서도 116801 이전 물리 1초 정지 및 walker far-side가 확인된다. 이는 과거 기록의 평가 근거이며 온라인 판단에는 넣지 않았다.

## 위험·오탐·UNKNOWN 평가

- RGB·Depth 재처리의 측정 경로 위험 348프레임에서 부적절한 RESUME/양수 목표 **0건**. 초기 stop-only Run의 RISK 34프레임도 정지 유지.
- 저신뢰 후보는 301,395개의 프레임별 proposal을 제외했다. 이는 사람 수나 독립 객체 수가 아니다. 신뢰도만으로 배경 오탐 또는 실제 보행자라고 정답을 붙이지 않았다.
- 실제 저장 자료에는 모든 저신뢰 후보의 독립적인 정답 라벨이 없다. 따라서 실제 저신뢰 사람 미검출률/배경 오탐률은 **UNKNOWN**이다.
- 별도 물리 사람 형태 합성 위험: confidence 0.2 후보를 제외해도 현재 Depth 5.8m의 점유 제한으로 감속했다. Ego 진행 4.852039m에서 속도 0, 1초 이상 정지·최종 제동/정리 PASS. 분류 결과를 지워도 물리 장애물 제동은 유지된다. 실제 검출 모델의 recall을 검증한 것은 아니다.
- 경로 안 소실, 미확인 세 번째 후보, 접근 방향, 연결된 저신뢰 미관측 영역, Depth/시간/센서 결속 오류는 HOLD. 새로운 고신뢰 검출은 타이머 초기화. 재진입 후 재정지·두 번째 재출발 PASS.

## 공식 종단 및 오류 수정

공식 factory/callback → 운영 producer → strict request/reply codec → 독립 core 계약 → 단일 Controller → SR apply/다음 frame readback → 종점/정리 흐름으로 검증했다. 외부 World·운동·센서 렌더러·버스는 합성이다.

- 저신뢰 배경 proposal이 계속 나타나는 80m 시나리오: 정상/Controller/apply/readback **각 664**, ACK **1,992**, 진행 **79.781098m**, 종점 허용오차 내 **1초 정지**, 최종 제동·정리 PASS.
- 두 번째 위험/정지/4초 창/재출발 및 Depth 오류 제동: **573주기**, 재출발 2회 PASS.
- 집중 11개 + 기존 안전 20개 = **고유 Python 31개 최종 PASS**. 추가 PowerShell 15사례(관리자 로그/최초 오류/finally 6, 실행 전 gate 9) PASS. 초기 실패 로그는 그대로 남겼다.
- 발견/해결: 저신뢰 연결 기록이 정상 재관측 이후에도 남는 문제, 진단 내부 tuple/정수 key의 strict JSON 오류, 반복 진단으로 64KB 응답 제한 초과. 모든 confidence는 유지하면서 원본 bbox/상수 문자열의 중복 전송을 줄였다.
- 6 Run 3,884프레임에서 최종 코드의 strict 요청·응답/Controller 재검증 PASS. 최대 응답 62,695문자 < 기존 65,536 제한. live-06 최대 55,662문자. 제한 자체를 늘리지 않았다.
- 검사 도구 초기 오류: 시작부터 장애물이 있어 출발하지 않는 안전 동작을 이동 실패로 잘못 기대한 fixture, 과거 Run별 Depth 실장값을 반영하지 않은 초기 재처리, 검사 PYTHONPATH/출력 환경변수 누락. 원본 로그를 보존하고 해당 조건만 수정·재검증했다.

## 새 실행 결속 및 외부 상태

- Run: **`m4sr-live3-fcaec198ed694bc5b524e1975aacc2d6`**
- Source: `source-manifest.json`, SHA-256 **`3a4827179c894c929b5afb2bfdec5b90297a0a32ce6d43a65cb64d1359ddf33f`**.
- 진입: `../2026-10-12-m4-system-integration/f01-road19-live-07/observe-once.ps1`.
- 파일/import/compile·road19/정책·source357/helper6·한글 경로·PowerShell 구문/실제 진입 함수·관리자 기록 경로 PASS. 관리자 경로는 ValidateRecordPathOnly로 검사했고 Apply/UAC를 실행하지 않았다.
- 사용자 실행 전 새 포트/프로세스/디스크/WSL 목록/방화벽/WER 읽기 전용 검사 후 OBSERVE. 이후 기존 공식 준비의 WSL 의존성/DDS gate를 통과해야 CARLA가 시작된다. 현재 외부 자원 상태를 과거 기록으로 PASS 처리하지 않았다.
- UAC **1/2 Apply**, **2/2 Restore** 각각 직접 승인. Restore 누락/실패/독립 readback 부재는 원복 PASS가 아니다. 재주행 없이 원복 전용 절차로 구분한다.
- 한 번만 실행, 자동 재시도 없음. 목표20/주의25, 최대60simulation초, 0.2초 정상/Abort와0.05초 guard, 종점1초/최종제동/원복 유지. CARLA 네이티브 크래시와 실제 DDS 지연·인지 누락은 사전검사로 보장할 수 없다.

전체 명령은 `POWERSHELL_COMMAND.txt`. 이번 개발에서 CARLA/WSL/UAC 실행 0, 승인 게시/소진 0이다. READY는 실행 준비 판정이며 실제 완주 성공 판정이 아니다.
