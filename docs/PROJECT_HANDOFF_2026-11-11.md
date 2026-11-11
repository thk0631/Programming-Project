# CARLA–ROS2 개발 단계 종료·장기 인수인계

기록일: **2026-11-11 KST / 2026-11-10 UTC**. 이 문서는 현재 미커밋 작업트리와 저장된 실제 실행·검사 결과를 대조한 기록이다. 이번 작업에서 기능 구현, 정책 변경, 최적화, 재처리, 회귀검사, CARLA/WSL/UAC 실행을 하지 않았다. 파일 해시·ZIP 내부 검증은 보존 무결성 확인이며 기능 시험이 아니다.

## 1. 가장 먼저 읽을 현재 결정

**FUNCTIONAL_DEVELOPMENT_PAUSED / F01_FUNCTIONAL_SUCCESS_LIVE10 / M4_INCOMPLETE**

사용자가 현재 기능 개발 성과를 확정하고 추가 개발을 중단했다. 전체 프로젝트 완성이나 모든 검증 PASS 선언이 아니다. 새로운 명시적 요청 전에는 기능 추가·정책 변경·최적화·실제시험·성공 기능 반복 시험·전수 회귀를 시작하지 않는다. 오래된 문서에 있는 READY, NEXT, 실행 명령, 승인 요청은 작성 당시 이력이며 현재 실행 지시가 아니다.

기준은 HEAD의 깨끗한 체크아웃이 아니라 **현재 미커밋 작업트리**다. Git HEAD `e905c75dc44f44325c549273e84308286c946217`, index SHA-256 `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9`. HEAD/과거 ZIP으로 덮어쓰지 않는다. reset/clean/stash/revert/commit/push는 수행하지 않았다.

프로젝트 루트:

`C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex`

이 문서에서 `src/`, `config/`, `results/`로 시작하는 경로는 모두 위 루트 기준이다. 전체 파일별 위치·SHA-256은 `results/handoff/2026-11-11-functional-development-paused/`의 manifest와 ZIP 내부 manifest를 따른다. 이 문서의 동명 JSON·보존 색인도 해당 폴더에 있다.

## 2. F01 live-10 — 실제 기능 성공과 공식 실행 판정

Run: **`m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`**.

- 실제 원본: `results/m4/m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa/`
- Windows 준비·승인·원복: `results/analysis/2026-10-12-m4-system-integration/f01-road19-live-10/prepare-attempt-01/`
- 개발 및 이전 오프라인 결과: `results/analysis/2026-11-10-f01-one-shot-yield/`
- 실제 승인·명령은 **소진**됐다. 기존 `observe-once.ps1`을 다시 실행하지 않는다. 이번 기록 작업은 새 Run이나 명령을 발급하지 않는다.

CARLA 0.9.16, Town02 road19/lane−1, s3→s83 약80m, 횡단 중심 출발 후44m. Ego1/보행자1, 목표20km/h·25km/h 이상 주의. 기존 RGB·Radar·Depth와 ROS2 DDS 원격 단일 Controller·ScenarioRunner 적용 구조다. GT는 독립 평가/감독 근거이며 온라인 보행자 판단의 대체 입력이 아니다.

| 실제 확인 항목 | 기록 | 근거 파일 |
|---|---|---|
| 최초 접근·위험 감속·정지 | PASS | `final-result.json:f01_functional_evidence` |
| 최고 GT 속도 / 25km/h 이상 | 22.185067km/h / 0회 | `pedestrian-resume-readbacks.json` |
| 물리적 최소1초 정지 | PASS | 최종 기능 평가와 센서/GT readback |
| 안전 확인 후 최초 RESUME | 입력 frame109631 | `pedestrian-resume-readbacks.json` |
| 적용·다음-frame readback 후 one-shot 완료 | frame109632 | 같은 파일의 완료 receipt 및 phase ACK 근거 |
| 완료 이후 보행자 전용 HOLD | 0회, 완료 이후 기록391행 | 같은 파일 |
| 실제 진행 거리 | 79.750851382m | 마지막 보행자 readback |
| 목적지 잔여 거리 | 약0.249149m; endpoint GT 값0.249145625m | `endpoint-readbacks.json` |
| 목적지 연속1초 정지 최초 완료 | 요청 frame109985, readback109986 | `endpoint-readbacks.json:complete=true` |
| 마지막 정상 readback | frame110022, 속도0, target0, brake1 | 실제 readback |
| 정상 요청·readback | 각각734 | 최종 관찰 기록 |
| 전체 ACK | 2204 | `live3-owner-cleanup.json`; 미완료 주기 ACK도 포함, 734×3과 동일하다고 쓰지 않음 |
| 최종 기능 평가 | `complete=true`, 물리 재출발·횡단·목적지 정지 모두 true | `final-result.json:f01_functional_evidence` |
| 공식 전체 실행 | **DEBUG_INCOMPLETE / formal_pass=false / m4_complete=false** | `final-result.json` 원문 보존 |

개발 이력상 **F01_FUNCTIONAL_SUCCESS_LIVE10**으로 확정한다. 이것은 새 합성 결과나 반사실적 제어 재계산이 아니라 저장된 실제 CARLA 관측에 근거한다. 이 문서의 기능 성공 표시는 원본의 `F01_RESUME_FUNCTIONAL_OBSERVED`, `formal_pass=false`, `DEBUG_INCOMPLETE`를 변경하지 않는다.

일부 준비 문서의 ACTUAL_NOT_RUN이나 외부 wrapper의 `ACTUAL_OR_ADMIN_BLOCKED`는 최종 주행 여부를 대신하지 않는다. 실제 runtime·readback이 존재하고, 이번 Run에서는 주행과 목적지 정지가 수행됐다. `SESSION_EXIT_1`은 그 뒤 종료 문제가 포함된 전체 실행 실패다.

## 3. 선택형 최종 정책과 제한

선택 파일: `config/scenarios/f01_resume_policy_selection.json`

현재 값: **`pedestrian_one_shot_yield_v1`**.

정책 설정: `config/scenarios/pedestrian_one_shot_yield_v1.json`; 구현: `src/autonomy/pedestrian_one_shot.py`.

첫 위험에서는 기존20km/h 접근→보행자 위험 감속·정지→물리1초 정지→경로 밖 안전 이탈/비접근·현재 전방 공간 확인→추가0.5초 안전 확인을 유지한다. 현재 안전한 고신뢰 사람이 보이면 4초 소실 없이 재출발할 수 있으며, 현재 이탈 관측으로 확정하지 못한 경우에는 기존4.0 simulation초 검출 소실 정책을 사용한다. 마지막 유효 관측은 현재 측정값과 구분한다.

첫 정상 RESUME의 실제 적용 및 다음 frame readback과 정상 END ACK 계약을 거친 뒤에만 해당 Run/Ego의 `pedestrian_yield_completed`가 설정된다. 단순 정지, RESUME 계산만으로 완료하지 않는다. core의 END 확인과 peer의 readback 완료 상태를 각각 결속하며, 신규 세션에서는 false로 시작한다.

완료 후 해당 Run이 끝날 때까지 **보행자 전용 감속·HOLD를 비활성화**한다. 기존 후보 재검출/소실, confidence 변동, nonclosing=false, H1~H6 가설 변화, 새로운 person 후보도 보행자 전용 정지 사유가 되지 않는다. 이는 waiting_reason만 숨기는 방식이 아니라 최종 목표속도와 brake에 연결된 선택형 정책이다.

반드시 남기는 한계:

- 최초 재출발 후 **새 보행자 또는 재진입 보행자에 대한 보행자 전용 제동도 비활성화**된다.
- 단일 보행자가 횡단 후 되돌아오지 않는 현재 CARLA 실험 가정이다. 일반 자율주행 보행자 안전성이 검증된 정책이 아니다.
- 독립 Depth 장애물/충돌 위험·전방 가시거리/제동거리·freshness/frame/session·DDS/ACK·apply/readback·Abort·속도 제어·목적지 정지·최종 제동은 유지한다. 이것이 모든 새로운 보행자를 반드시 감지한다는 보장은 아니다.
- 4초 마지막 위치 정책은 제한된 실험의 정적 위치 가정이다. 객체가 실제로4초간 움직이지 않았다는 증거가 아니다.
- 미관측 공간을 CLEAR로 바꾸거나 GT/NPC 좌표·사람 수를 온라인 제어에 새로 넣은 정책이 아니다.

보존된 별도 성과:

| 정책/구현 | 의미 | 보존 위치 |
|---|---|---|
| `pedestrian_stop_hold_v1` / `pedestrian_stop.py` | 기존 보수적 위험 후 정지 유지 | 현재 소스 및 초기 F01 보고서 |
| 경로 위험·마지막 안전 이력/도달 가능 영역 | 검증된 속도 상한 없는 소실 영역은 unbounded로 차단; BLOCKED 판본 | `2026-11-10-f01-reachable-memory/`, `F01_REACHABLE_REGION_UNBOUNDED_BLOCKED.zip` |
| `pedestrian_last_valid_4s_v1` | 저신뢰 신규 필터, 현재 안전한 가시 후보 허용, 소실4초, 재접근 제동 | `pedestrian_last_valid_4s.py` 및 동명 설정, 단계별 ZIP |
| `pedestrian_one_shot_yield_v1` | 첫 정상 재출발 완료 뒤 보행자 전용 정지 비활성화 | 현재 선택, live10 실제 성공 |

옛 판본마다 현재 파일과 동작이 동일하다고 가정하지 않는다. 단계별 ZIP의 파일 내용과 manifest가 해당 시점의 증거다.

## 4. 남아 있는 문제 — 이번에는 수정하지 않음

### DEFERRED_POST_DESTINATION_CONTROL_ISSUE

frame110023의 `SAFETY_ABORT:RuntimeError:STALE_COMMAND_BEFORE_APPLY`. 목적지1초 정지 완료(frame109985) 이후 발생했다. 마지막 정상 제어는110022이며 긴급 제동 readback은 확인됐다.

`scenario_phase.py`의 명령 freshness 보호는 diagnostic-only 정상 주기 모드에서도 적용된다. 정상 주기의200ms 경고와 **명령의200ms 신선도 차단은 다른 조건**이다. live10의 일반 `CYCLE_DEADLINE_WARNING`은7회이고 그것만으로 주행을 종료한 것은 아니다. 해당 실패 주기의 요청 시작→Abort wall 시간 약236ms와 simulation 주행 경과36.7초를 혼동하지 않는다. 구간별 시간으로 정확한 지연 원인을 특정하지 못했으므로 ACK 지연/탐지기/로그를 원인이라고 단정하지 않는다.

목적지 정지까지의 실제 성공은 유지한다. 다른 시나리오 주행 중 같은 오류가 재현되면 우선순위를 다시 평가한다. 지금 기능 성공을 위해 freshness를 해제하거나 기한을 늘리지 않는다.

### DEFERRED_CLEANUP_VERIFICATION_ISSUE

| 영역 | 저장 결과 |
|---|---|
| core 소유 worker | `EXIT_TIMEOUT`, exit_code=null |
| DDS 종료 | `DDS_CLEANUP_NOT_CONFIRMED` |
| 종합 core/runner/supervisor | 최종 cleanup_checks 미통과 |
| 독립 ros2-core/result | PASS 기록은 있으나 전체 소유권 종료 PASS를 대체하지 못함 |
| actor / World | 신규 actor 제거·World 복원 확인 |
| CARLA / 관련 프로세스·연결 | 서버 종료, network-result의 CARLA process/connection 배열 비어 있음 |
| Windows Apply/Restore | 각각 exit0, 방화벽·WER 독립 원복 `RESTORED_READBACK_PASS` |
| 마지막 WSL 상태 | Running |

WSL Running만으로 worker/DDS 누수가 실제 남았다고 단정하지 않는다. 반대로 전체 종료 성공이라고 기록하지 않는다. 이 기록은 당시 상태이며 현재 PC의 실시간 점검 결과가 아니다. 이번에 WSL 시작/종료나 원복 재실행을 하지 않았다. 정상 종료 확인이 다음 작업에 필수이거나 실제 장애가 재현될 때 해결 우선순위를 높인다.

## 5. 전체 프로젝트 성과와 검증 경계

아래 수치는 각 당시 소스·Run의 성과다. 현재359개 전체에 모든 과거 actual 결과를 소급 적용하지 않는다. 당시 소스 결속은 Run의 `source-manifest.json`, entry 승인 manifest, 단계별 보존본으로 확인한다. `EVIDENCE_INDEX.json`에 경로와 파일 해시를 수록한다.

| 기능 | 구현·오프라인 | 실제 CARLA 근거와 수치 | 아직 미검증/제한 |
|---|---|---|---|
| P1A 경로 추종·목적지 | 구현; 공식 합성420요청/ACK1260 | `3872de…`: 39.751466m, 최고9.868978km/h, 종점0.248535m 앞1초,367요청/ACK1101 | 다른 도로/속도/모든 곡선 일반 성공은 아님 |
| 20km/h 목표속도 | 구현·오프라인 연결 | `69555…`:59.752554m,최고22.150947,4.90sim초에20도달,25이상0,종점1초; live10 최고22.185067 | P1A20의19~21km/h 연속최장0.20초로 당시3초 정속기준 미달; 안정 정속 PASS로 바꾸지 않음 |
| P1C 신호등 | RED 정지/UNKNOWN·GREEN1 유지/fresh GREEN2 해제; 센서 결속 수정 후 합성759/ACK2277, 고유29PASS | `d816…`는 신호 적용 실패; `818f…`는 자연RED2.75초/차체 배치까지 후 센서 부모 결속에서 차단. 정상 주행0 | 수정판 신호 대응 실제 주행 성공 없음. 과거 신호 복원FAIL 보존 |
| P1D 좌·우회전 | 공식 합성 LEFT506/ACK1518, RIGHT303/ACK909; 종점0.20m 전1초 | 해당 실제 좌/우 완주 검증 없음 | 원래 LEFT s5 monitor 배치 BLOCKED, RIGHT465 관측 결손; 별도s18 LEFT 성공을 원래경로 성공으로 쓰지 않음 |
| 저장지도 자동 경로 | 실제 CARLA Map 파일·GRP로 직진/좌/우 생성; 생성LEFT489/ACK1467 합성 | 실제 도로 주행 아님; Client/World RPC 없이 저장 지도 사용 | 신호·차체·정지경계 결속 결손, 실제 연속 시야/가림 미검증 |
| P1E 이동 선행차 | 구현; 합성214/ACK642 | `28e911…`:12.162524m,최고9.081973,최소gap3.277470m,양차1.05초정지,재출발후1.018761m,264/ACK792 | 20km/h 이동 선행차·곡선/교차 차량·복합 actual 미검증 |
| F01 보행자 | stop-only→경로위험→4초→one-shot; 최종 합성526/ACK1578 | live10 위험 정지1초→자동재출발→79.750851m 목적지1초 실제 성공 | one-shot 한계와 종료·freshness 이슈 유지; 모든 보행자 일반 안전 PASS 아님 |
| F01+P1E | 공식 합성38/ACK114 | 복합 actual 없음 | 기존 stop-only F01 조합이며 one-shot 결합 성공으로 확대하지 않음 |
| P1C+P1E+F01 | 두 순서 합성70+71=141/ACK423, 동일요청·단일Controller | 복합 actual 없음 | 실제 인식·물리·DDS 성능 미검증, 전체 M4 미완료 |
| ROS2 DDS·단일 Controller | strict codec, frame/session/소유권, 적용/readback/ACK 계약 구현·오프라인 부정 사례 | P1A/P1E/F01 실제 remote control; live10 정상734 및 실제 종점 | 종합 DDS 종료는 live10 미확인; 합성 Bus는 실제 DDS 성능검증 아님 |
| 안전 제동·시간 보호 | 센서freshness, 명령신선도,ACK,readback,Abort/guard 유지 | 실제 여러 중단에서 제동확인;live10 stale 후제동확인 | 일반 모든 고장/상황 안전성보증 아님; F01 debug 정상주기200ms만 diagnostic-only |

### 정확한 Run·주요 결과 경로

| 영역 | Run ID | 공식 결과 폴더 (`results/analysis/2026-10-12-m4-system-integration/` 아래) |
|---|---|---|
| P1A10 | `m4sr-live3-3872de9e2f694931a9c1821e842e9f4a` | `p1a-low-speed-02/` |
| P1A20 | `m4sr-live3-69555df531f64ad49b4ed20abd43bf57` | `p1a-20kmh-01/` |
| P1E | `m4sr-live3-28e911310ecc43df8e6ed46887614f33` | `p1e-live-01/` |
| P1C 신호 변경 실패 | `m4sr-live3-d8166738b3094779908ad7b9252b8999` | `p1c-live-01/` |
| P1C 자연RED/차체 후 부모결속 실패 | `m4sr-live3-818f0a8904964965a2dee17af95b6c7a` | `p1c-natural-live-03/` |
| P1C 수정 후 미실행 준비 | `m4sr-live3-50afc51e339f4cb1974e2eb7016f3480` | 해당 준비 문서와 `2026-11-08-p1c-sensor-flow-fix/` 참조; 승인 재사용 금지 |
| road12 F01 재출발 성공 | `m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361` | `f01-resume20-live-06/` |

road12의 과거 ‘성공’은 **감속·1초 정지·물리 재출발**의 성공이다. 저장 원본에서는 최초 release110026,최고21.718265km/h,마지막진행50.320408m,`destination_hold=false`,기능complete=false다. 이를80m 완주 성공으로 소급하지 않는다. live10이 이번에 확정하는80m 전체 기능 성공이다.

오프라인 보고서:

- `results/analysis/2026-11-08-p1c-sensor-flow-fix/README.md`
- `results/analysis/2026-11-09-p1d-contract-e2e/README.md`
- `results/analysis/2026-11-09-final-offline/README.md`
- `results/analysis/2026-11-09-generated-route-binding/README.md`
- `results/analysis/2026-11-09-monitor-policy/README.md`
- `results/analysis/2026-11-09-f01-e2e/README.md`
- `results/analysis/2026-11-09-f01-p1e-combined/README.md`
- `results/analysis/2026-11-09-p1c-p1e-f01/README.md`

R85 교차차량·35km/h 확대·20km/h 정속유지 및 위 신호/좌우회전 actual 결손은 자동 재개하지 않는다.

## 6. F01 시간순 개발 이력

각 entry는 `results/analysis/2026-10-12-m4-system-integration/f01-road19-live-NN/`, 실제 runtime은 `results/m4/<Run>/`다. entry `preparation.json`은 준비 당시 문서이며 실제 수행 여부는 runtime/승인/종료 원본과 대조한다. source/helper manifest는 entry `prepare-attempt-01/approval*.json`, 실제 source는 runtime `source-manifest.json`이다.

**번호 정정:** 일부 과거 분석 표는 `48f735…`를 live-04라고 불렀다. 실제 폴더는 **live-03**이다. live-04의 Run은 `0bbb328…`이고 실제 주행이 없었다. 과거 문서는 편집하지 않고 여기서 Run ID를 기준으로 구분한다.

| 폴더 / Run | 정책·핵심 변경 | 실제 성공과 실패 | 다음 판본에서의 대응 |
|---|---|---|---|
| live-03 / `m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e` | 기존 관측 기반 보행자 재출발을 road19에 적용,354소스 | 실제554정상readback,위험정지;복수person `MULTIPLE_PERSON_BOXES_AMBIGUOUS`,재출발없음,23.515046m | 사람 수 대신 후보별 경로위험·측정불확실성 평가 |
| live-04 / `m4sr-live3-0bbb32806c3544c499a38521fc2d43ed` | 경로위험 수정판354소스 준비 | **ACTUAL_NOT_RUN**.읽기전용환경PASS후 승인발행/claim/runtime없음. OOBSERVE는 사용자 보고이며 입력 원문 미저장 | 새 단일사용live05 준비; 소진/미완료 entry재사용 안 함 |
| live-05 / `m4sr-live3-69adc78ee1a344d9901827464ec681fa` | 경로위험 평가,354소스 | 실제1173요청;103841확인→103861HOLD;과거 소실가설 미해결로재출발없음,21.767533m | 마지막 안전 이력·소실 후보 공간 확인 관리 보완. Restore누락은recovery-01에서별도PASS |
| live-06 / `m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809` | 안전이력 기반 소실후보 관리,354소스 | 실제464요청;116604첫재출발→116650H6새위험정지→116684두번째재출발→116711이후H6LOST차단,23.762414m | unbounded도달영역판은BLOCKED보존→선택형4초정적가정→신규저신뢰필터 |
| live-07 / `m4sr-live3-fcaec198ed694bc5b524e1975aacc2d6` | `pedestrian_last_valid_4s_v1`,신규confidence<.5필터,357소스 | 실제386요청;110603현재안전한고신뢰사람도timer resetHOLD;110604CYCLE_DEADLINE,재출발없음 | 현재안전한가시후보A/소실4초B분리;완료주기deadline폐기/다음PREPARE이관 |
| live-08 / `m4sr-live3-4df0c5bf05ef436787611c32f3439570` | 현재가시경로밖재출발,357소스 | 실제116634RESUME·물리재출발;116656소실HOLD;116674CYCLE_DEADLINE,21.862534m | 승인된후보단순소실연속성;F01debug일반주기만diagnostic-only |
| live-09 / `m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e` | 재출발연속성+주기진단모드,357소스 | 실제506요청;118115RESUME,118137~144소실유지;118151H5접근판정재정지,22.537026m | 단일횡단가정의선택형one-shot추가 |
| live-10 / `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa` | `pedestrian_one_shot_yield_v1`,359소스 | 실제734요청;109631RESUME/109632완료,이후personHOLD0,79.750851m·목적지1초성공.종점후stale/종료미확인 | 기능성공확정·개발중단. 잔여문제보류,이번수정없음 |

### 문제별 남겨야 할 해석

1. **H1~H6는 실제 사람 수가 아닌 추적 가설**이다. 같은 RGB 관측을 공유해도 동일 신원이나 실제 오검출이라고 임의 확정하지 않았다. 과거 가설 연결 실패와 신규 독립 후보 사이의 모호성을 기록했다.
2. live05는 103801 분류 모호, 103841 경로 이격 약6.70m에서 확인 상태에 진입했다. 103861에는 약7.01m인데도 과거 미확인 후보가 남아 HOLD했다. waiting_reason만으로 현재 보행자가 위험했다고 단정하지 않는다. 후보별 진단은 `results/analysis/2026-11-10-f01-lost-candidate/`에 있다.
3. live06 H6의 마지막 정상 위치는116704, 횡방향 범위 약8.73~10.68m·최소 경로 이격 약7.23m였다. 116710은 Depth 표본0이 아니라129표본/지지율 약67.91%가70% 기준에 미달한 사례다. 116711 confidence는 약.3485였다. 이후 실제 위치·신원은 UNKNOWN이다. `results/analysis/2026-11-10-f01-reachable-memory/README.md`에서 잘못된 ‘Depth0’ 가정을 정정했다.
4. 검증된 속도 상한 없이 소실 후 이동 가능 영역을 유한하게 제한할 수 없어 보수판은 재출발 BLOCKED였다. 이 판본을 삭제하지 않고 ZIP으로 보존했다.
5. 4초 정책 초기판은116791에서4초를 충족해도 저신뢰15후보,116801에서14후보의 `LOW_CONFIDENCE_UNOBSERVED_PATH_REGION`으로 HOLD했다. 신규·비연결 confidence<.5를 운영 person 차단에서 제외하고 원본·제외 진단은 유지했다. 기존 신뢰 추적과 연결될 가능성이 있으면 일괄 삭제하지 않는다.
6. 고신뢰 검출과 경로 위험을 혼동했다. 현재 위치가 유효하고 경로 밖·비접근인데도 `CONFIDENT_PERSON_DETECTED_TIMER_RESET`으로 차단하던 조건을 A/B 분기로 수정했다. 고신뢰 존재 자체는 위험이 아니다.
7. live08의 안전 재출발 뒤 동일 후보 소실 때4초 대기로 되돌아가던 연속성을 수정했으나, live09 H5의 횡방향 중심 변화 약18cm·추정 접근속도 약−0.90m/s가 재정지를 유발했다. 당시 경로 이격은 약7.12m였다. 측정 흔들림인지 실제 재접근인지는 원본만으로 확정하지 않는다.
8. one-shot은 이를 일반 안전 문제의 해결로 주장하지 않는다. 사용자의 단일 횡단 실험 전제에 따라 첫 완료 후 person 정지를 비활성화한 별도 정책이다.
9. CYCLE_DEADLINE의 wall-clock과 simulation 경과시간을 구분한다. live07의19.3 simulation초는 한 주기 처리시간이 아니다. live08의 약110.4ms 미분해 구간을 ACK 지연으로 단정하지 않는다. 일반200ms 진단 모드 전환은 정상 주기에만 적용했고 freshness/ACK/Abort/guard는 유지했다.
10. live10은 목적지 이후 freshness와 정리 확인 실패를 남겼다. 기능 성공을 위해 공식 실패를 지우지 않는다.

### 기존 검사·재처리 재사용 색인 (이번 재실행0)

| 개발 단계 | 저장 결과 | 해석 |
|---|---|---|
| 경로위험 | `2026-11-10-f01-path-risk/README.md` | 집중6PASS,공식합성490/ACK1470;road12미확인후보HOLD한계 |
| 소실후보 | `2026-11-10-f01-lost-candidate/README.md` | live05후보별원본·변경근거 |
| 도달영역 | `2026-11-10-f01-reachable-memory/README.md` | PARTIAL_IMPLEMENTATION/BLOCKED;검증속도상한없음 |
| 최초4초 | `2026-11-10-f01-last-valid-4s/README.md` | live06전체464입력;저신뢰차단남음 |
| 저신뢰필터 | `2026-11-10-f01-low-confidence-filter/README.md`, `RUN_INVENTORY.md`, `f01-inventory.json` | 당시17주행Run+정적관찰2목록;5070제어요청재처리,원본8983파일해시.전프로젝트112검사재실행했다는뜻아님 |
| 현재가시이탈 | `2026-11-10-f01-path-resume-deadline/README.md` | 반사실live07최초110560/live05103930,live06116801유지;road12재출발은미해결 |
| 재출발연속성 | `2026-11-10-f01-resume-continuity/README.md` | live08저장382입력,116656이후유지;실제성공주행으로세지않음 |
| one-shot | `2026-11-10-f01-one-shot-yield/final-assessment.json` 및README | 고유14최종PASS,합성526/ACK1578·79.781098m·종점1초;live09저장506입력반사실118151target1.85m/s·brake0 |

live08은 저장 재처리 입력382와 `pedestrian-resume-readbacks.json`381행이 서로 다르므로 동일 카운트로 쓰지 않는다. 센서 수집·정상 요청·적용·readback·ACK의 분모를 각각 확인한다. 최초 실패 로그와 수정 후 PASS는 둘 다 보존한다.

## 7. 구조·핵심 소스 위치

| 경로 | 책임 |
|---|---|
| `config/scenarios/` | 명시profile·XOSC·경로·정책·센서설정 |
| `src/autonomy/adapters/scenario_sensors.py` | 기존센서factory·부모/session결속·callback lease |
| `src/autonomy/adapters/pedestrian_clearance.py` | RGB·Depth person후보·몸체/오차·경로위험근거생산 |
| `src/autonomy/pedestrian_resume.py` | 정지·안전확인·재출발상태/후보이력 |
| `src/autonomy/pedestrian_last_valid_4s.py` | 현재가시A/4초소실B·저신뢰필터·승인연속성 |
| `src/autonomy/pedestrian_one_shot.py` | one-shot완료후person정지해제 |
| `src/autonomy/scenario_pedestrian.py`, `scenario_pedestrian_resume.py` | strict계약·관측/정책wire경계 |
| `src/autonomy/m3_follow.py` | 공통단일Controller앞의선택제약결합 |
| `src/autonomy/adapters/scenario_backend.py` | 독립core·정책선택·END ACK완료경계 |
| `src/autonomy/adapters/scenario_pedestrian_trial.py` | 실제trial적용/readback·독립평가 |
| `src/autonomy/adapters/scenario_phase.py` | phase진행·ACK·명령신선도·normalcycle진단/Abort |
| `src/autonomy/adapters/scenario_live3_authority.py` | 명시F01debug진입권한/설정범위검사 |
| `scripts/invoke_m4_scenario_session.ps1` | Windows공식세션진입·관리자/자원정리경로 |
| `tests/` | 저장된집중검사·공식합성종단대역;이번실행하지않음 |
| `results/m4/` | 실제Run원본;편집대상아님 |
| `results/analysis/` | 개발별원본재처리·검사실패/PASS·승인준비·보존ZIP |

공식 흐름은 sensor factory/callback→관측 producer→strict codec→독립 ROS2 core→단일 Controller→SR apply→SR 단일 tick→다음 frame readback/ACK다. 별도 환경 관찰 카메라·World tick 경로를 운영 시험에 연결하지 않는다. 과거 정적 관찰2회 RenderThread 실패는 `results/analysis/2026-11-10-f01-road-observe-01/` 및 `02/`에 별도로 남아 있다.

좌표는 project right-handed이며 CARLA y/yaw가 반전되는 경계가 있다. road19 실제 좌표와 project 좌표를 혼용하지 않는다. 차량 전방 센서 실장·지도 경계·단일 tick 권한은 이번에 변경하지 않았다.

외부 의존성(CARLA 설치·ScenarioRunner 체크아웃·Python 환경·ROS2/WSL 배포판)은 이 문서·소스 ZIP만으로 완전히 복제되지 않는다. 저장 Run의 `source-manifest.json`에 SR commit `94ff3b8af752bad2b9d464ad5105868906aa34c0` 등 당시 결속이 있다. 향후 사용자 환경에서 새로 확인한다.

## 8. 보존 묶음과 복원 원칙

위치: `results/handoff/2026-11-11-functional-development-paused/`.

- `FUNCTIONAL_DEVELOPMENT_PAUSED_BASELINE.zip`: 문서수정이전현재소스·설정·검사·스크립트·기존문서·관련개발분석/실패/PASS·Windows진입기록·기존F01보존ZIP·Git상태사본.
- `ACTUAL_<Run>.zip`: road12재출발Run 및 road19실제live03/live05~10의전체저장파일(RGB/Depth·detector·DDS/제어·평가·cleanup포함). live04는실제Run폴더없음;준비기록은baseline에있음.
- 각ZIP의`PRESERVATION_MEMBER_MANIFEST.json` 및 옆의`.manifest.json`: 원경로별bytes/SHA-256. ZIP를다시열어각내부파일내용과해시대조.
- `archive-catalog.json`, `SHA256SUMS.txt`: 보존본이름·해시·범위. 문서완료후별도handoff ZIP추가.
- `current-source-manifest.json`: 현재 운영359개 전체 목록·파일 SHA-256. live10 개발 완료 manifest와 전부 동일. 원래 manifest는 `results/analysis/2026-11-10-f01-one-shot-yield/source-manifest.json`, SHA-256 `20f4e15d5c9b9455f337e27001f80f1309db44ff00c96199c561950e733b53b1`이다.
- `git-before/`: HEAD/status/worktree binary diff/index binary diff/tracked목록/index.bin. index파일사본을실제.git에덮어쓰지않는다.
- `documents-before/`: 기존root문서와live10README원문바이트. 갱신문서는선두기록만추가하고기존원문을그대로유지한다.
- `EVIDENCE_INDEX.json`: 기능별Run·최종판정·source결속·원본위치와해시,현재성과기록의근거.
- `preservation-verification.json`: 작업후운영소스/index/문서원문/원본보존확인,변경문서목록.

기존5개 정책 보존 ZIP은 원위치를 유지하며 baseline에도 내용 사본을 포함했다. 정확한 기존 ZIP 해시는 `prior-archives-verified.json`에 있다. 주요 이전 BLOCKED판:

`results/analysis/2026-11-10-f01-last-valid-4s/F01_REACHABLE_REGION_UNBOUNDED_BLOCKED.zip`

SHA-256: `72a71a92d0a64da63bd059cc04611aa7866f0efa170e4412d96f7cf0559bad68`.

위 새 ZIP 대상 외의 초기 F01/P1A/P1E/P1C 실측·과거 delivery ZIP도 원위치에 그대로 있다. 새 보존본이 프로젝트 내 모든 과거 raw나 외부 실행환경 전체의 독립 백업이라고 주장하지 않는다. 로컬 보존이며 OneDrive 원격 동기화나 별도 장치 백업 완료는 확인하지 않았다. 파일 해시만으로 디스크 손실에 대비한 외부 백업이 되는 것은 아니다.

복원 검토가 필요하면 새 빈 폴더에 ZIP을 풀고 내부 manifest로 바이트를 확인한다. 운영 작업트리 위로 덮어쓰거나 옛 승인·Run을 활성화하지 않는다. 과거 소스를 검토할 때는 해당 시점의 설정·테스트와 함께 본다.

## 9. 향후 재개 순서와 금지사항

1. 먼저 사용자의 명시적인 개발 재개 요청과 범위를 확인한다. 이 문서 자체는 재개·실행 승인이 아니다.
2. 이 문서, `preservation-verification.json`, 현재 작업트리·운영 manifest·index를 비교한다. 예전 HEAD로 되돌리지 않는다.
3. 이미 확보한 실제 기능 성공과 PASS 자료를 재사용한다. 변경의 직접 영향과 미해결 조건만 검사하고 전체 회귀를 관성적으로 반복하지 않는다.
4. 신규 실제시험이 필요할 때만 현재 Windows/WSL의 worker·DDS 관련 프로세스·포트 소유권·디스크·의존성·방화벽/WER 원복 상태를 읽기 전용으로 새로 확인한다. 당시 Running 기록을 현재 정상/누수 판정으로 재사용하지 않는다.
5. 정상 종료 검증이 새 작업에 필수이거나 장애가 재현되면 두 DEFERRED 문제의 우선순위를 재평가한다. 보행자 성공 로직을 불필요하게 수정하지 않는다.
6. 실제시험은 새 source/helper/config 해시·새 Run·새 단일사용 승인에만 결속한다. 사용자가 OBSERVE 및 UAC Apply/Restore를 각각 직접 확인하며, 시험1회·자동 재시도 없음. 과거 명령 재사용 금지.
7. one-shot을 다중 보행자/재진입 시나리오에 그대로 적용하거나 일반 안전 정책으로 보고하지 않는다. 새로운 범위에서는 정책 선택과 안전 요구를 먼저 결정한다.

이번 작업은 기록·보존으로 종료한다. 기능 개발·새 실제시험 준비 및 실행을 자동 시작하지 않는다.
