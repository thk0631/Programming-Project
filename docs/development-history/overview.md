# R80 이후 개발 이력과 현재 범위

기록일: 2026-11-11 KST. 이 문서는 저장된 개발 기록을 읽어 작성했으며 새로운 CARLA/ROS2 실행이나 회귀검사를 수행하지 않았다. 실제 원격 조회는 Git DNS 실패 및 연결 앱의 저장소 404로 실패했다. 따라서 **마지막 원격 업로드의 현재 사실은 UNKNOWN**이다. 로컬에 저장된 `origin/main`과 HEAD가 가리키는 `e905c75dc44f44325c549273e84308286c946217`(2026-11-03 00:56:45 KST, `checkpoint: preserve M3/M4/M5 implementation through R80`)을 **잠정 비교 기준**으로 사용한다. 원격의 추가 커밋 유무는 아직 확인되지 않았다.

## 해석 규칙

- `ROS2_LIVE`: 해당 Run의 실제 CARLA 센서·물리·ROS2 원격 제어 기록. 일반 도로 실차 시험이 아니다.
- `LEGACY_DIRECT_LIVE`: 과거 직접 Python 제어 실측. 현재 ROS2 경로 성공으로 승계하지 않는다.
- `SYNTHETIC_E2E`: 운영 함수와 공식 계약을 사용하지만 외부 World/픽셀/Detector/버스/운동이 합성인 종단검증.
- `REPLAY`: 저장 입력을 새 정책으로 재계산한 반사실적 명령. 새 차량 궤적이나 새 실제 성공이 아니다.
- `MAP_ONLY`: 저장된 CARLA 지도/Waypoint/GRP의 연결 검증. 실제 가림·조향·물리 성공은 아니다.
- `BLOCKED`, `NOT_RUN`, `DEBUG_INCOMPLETE`, `formal_pass=false`는 후속 성공으로 소급 변경하지 않는다. 제어주기·ACK·검사 수를 실주행 횟수로 세지 않는다.
- 과거 README의 READY/실행 명령은 당시 기록이며 소진 승인·Run을 재사용할 수 없다. 이 문서의 재현 설명은 실행 승인이 아니다.

## 시간순 흐름

날짜는 파일 수정시간이 아니라 아래 개발 로그·Run·manifest의 기록 기준이다. 원문은 [누적 개발 로그](../DEVELOPMENT_LOG.md)와 각 단계의 결과에 남아 있다.

| 시기 | 목표와 진행 | 확인된 성과 | 실패·결손 및 이후 조치 | 근거 |
|---|---|---|---|---|
| 11/03 R81 | R80의 이동0m 결과 뒤, 실제 교차표적 이동과 센서 위험→원격정지 확인 | 정차 Ego, 표적0.632851m, 정상19/readback19·ACK57; 제한 actual PASS | R80 직접 원인은 Action 로그 부재로 UNKNOWN. R81에 명시 SR longitudinal controller·Action 기록·이동확인 종료 조건 연결 | R81 (`results/analysis/2026-10-12-m4-system-integration/resume-81`; NOT_UPLOADED — 원본 인덱스 참조) |
| 11/03 R82 | junction188 전체 NPC 통과 | 첫 Run은 기록 인자 충돌로 출발 전 실패. 수정 뒤 새 Run `0c842…`에서 NPC25.242058m·Ego0m·242주기/ACK726 제한 PASS | `LifecycleJournal.record` state 중복을 `signal=proof` 중첩으로 수정. Ego 접근·재출발 성공은 아직 아님 | R82 (`results/analysis/2026-10-12-m4-system-integration/resume-82`; NOT_UPLOADED — 원본 인덱스 참조) |
| 11/03 R83 | Ego 접근 후 신규 센서 위험에 원격 양보 정지 | `168e580…`: Ego1.532181m, 최고2.642472km/h, 위험 감속·정지 | 첫 시도는 설계 경계가 실제 신호 stop-waypoint 상류가 아니어서 차단. 기둥 좌표 대신 실제 차로 정지 waypoint로 배치 수정 | R83 (`results/analysis/2026-10-12-m4-system-integration/resume-83`; NOT_UPLOADED — 원본 인덱스 참조) |
| 11/03 R84 | 관측한 자유공간·RGB 녹색으로 제한 재출발 | Depth 추가·지면 보정·v5 연결 후 `df2e388…`에서 실제 재출발0.503540m와1초 재정지 | RGB/Radar 근거리 사각, Depth extrinsic readback, 바닥 보정,110/120 FOV 불일치, 신호 배경 적색 혼입을 순차 해결. 교차로 진입·고속 완주는 아님 | R84 (`results/analysis/2026-10-12-m4-system-integration/resume-84`; NOT_UPLOADED — 원본 인덱스 참조) |
| 11/03~06 R85 | 긴 접근로·20~35km/h·교차 위험 대응 연구 | 속도별 공간 제한·도달 구간·관측 생산기/codec/SR 연결, 저장 재생 및 합성 개선 | 실제3회 모두 정상 주행0. 차체 배치·SignalEstimate 계약·4.5m 공간·1.231811s tick 경계 지연. C06은 회전 시 체적 시야 Gate2에서 BLOCKED. 교차차량·35 확대 보류 | R85 (`results/analysis/2026-10-12-m4-system-integration/resume-85`; NOT_UPLOADED — 원본 인덱스 참조) |
| 11/06~07 P0 | 현행535파일 안전 경계 점검과 tick 반환 순서 보완 | 늦은 native 반환 후 World 조회 전에 동기 deadline 검사; 변경 후68고유 PASS | 최초 대역에서 공백 확인, 변경 전3FAIL 보존. native RPC 지연 근본 원인·실제 Abort 보장은 별개 | [P0](../../results/analysis/2026-11-07-p0-tick-return-patch/README.md) |
| 11/07 P1A/P1B | 원격 경로 추종·목적지·20km/h | P1A10 실제39.751466m·목적지1초; P1B20도달4.90sim초·최고22.150947km/h | 19~21km/h 정속 최장0.20초로 당시3초 기준 미달. 도달 성공과 정속 성공을 구분 | [P1A](../../results/analysis/2026-11-07-p1a-remote-endpoint/README.md), 실제 폴더 (`results/analysis/2026-10-12-m4-system-integration`; NOT_UPLOADED — 원본 인덱스 참조) |
| 11/07~08 P1C | RGB 신호 RED 정지·fresh GREEN2 해제 | 부모 식별 결속 수정 후 공식 합성759/readback·ACK2277 | 신호 환경 readback·복원FAIL, 차체 차로·부모 결속 오류로 actual 주행 차단. 수정판 현재 ROS2 신호 실측 성공 미확인 | [P1C](../../results/analysis/2026-11-08-p1c-sensor-flow-fix/README.md) |
| 11/08~09 P1D | 실제 지도 좌/우 경로를 공식 sensor/core 경로에 연결 | LEFT506/ACK1518·RIGHT303/ACK909 합성 종점1초 | 원래 LEFT s5 monitor 배치 BLOCKED, RIGHT465 램프/관측 결손. 별도 s18 경로 성공을 원래 경로 성공으로 보지 않음 | [P1D](../../results/analysis/2026-11-09-p1d-contract-e2e/README.md) |
| 11/08 P1E | 직선 이동 선행차 감속·정지·재출발 | actual `28e911…`:264/readback·ACK792,최소gap3.277470m,정지1.05s,재출발후1.018761m | 20km/h·곡선 전체·교차차량 일반 대응 미검증. 후속 통합은 road7 직선에만 활성화 | [P1E](../../results/analysis/2026-11-08-p1e-remote-moving-lead/README.md) |
| 11/08~09 공통계약 | 실제 센서 부모·선택 계획·strict codec·독립 core 표준화 | P1C/P1D 공식 factory/callback 경계 및 P1A/P1E 영향 회귀 | 외부 버스·운동 합성을 실제 DDS 성능으로 쓰지 않음 | [표준화](../../results/analysis/2026-11-08-standardization/README.md) |
| 11/09 자동 경로 | 저장 Town02 Map과 실제 GlobalRoutePlanner 직진/좌/우 생성 | 생성LEFT489/ACK1467 합성, 저장 신호·차체 근거 결속 | 최초 NetworkX 누락, 원래 monitor·RIGHT465 미결속. 임의 XYZ 입력의 실제 자동완주 미완료 | [생성](../../results/analysis/2026-11-09-final-offline/README.md), [결속](../../results/analysis/2026-11-09-generated-route-binding/README.md) |
| 11/09 복합/P1F | F01+P1E, 이어서 P1C+P1E+F01 동일 요청·단일 Controller | 각각38/ACK114, 두 순서141/ACK423 공식 합성 | 당시 F01은 stop-only. 후속 one-shot 통합 성공과 소급 혼동 금지 | [2기능](../../results/analysis/2026-11-09-f01-p1e-combined/README.md), [3기능](../../results/analysis/2026-11-09-p1c-p1e-f01/README.md) |
| 11/09~10 F01 | stop-only→road12 재출발→road19 후보 위험/소실 정책 | road12 제한 물리 재출발, road19 live10 전체 보행자 기능·80m 목적지 실측 | 여러 HOLD·재정지·deadline·소실 불확실성·환경관찰 크래시를 아래 별도 기록 | [F01 장기 인계](../PROJECT_HANDOFF_2026-11-11.md) |
| 11/11 보존·일시 중단 | live10 성과 확정 및 현 단계 보존 | `F01_FUNCTIONAL_SUCCESS_LIVE10`,359소스 보존 | `FUNCTIONAL_DEVELOPMENT_PAUSED`는 당시 결정. 이후 사용자 명시 요청으로 통합 개발 재개 | [보존 색인](../../results/handoff/2026-11-11-functional-development-paused/README.md) |
| 11/11 P1F 통합 | 236.888461m 하나의 경로에6기능, 목적지 완료 후 자동 종료 | full07:1651Controller/apply/readback·ACK4953,합성236.673689m·종점1초·최종제동·종료확정 | full05/06 fixture/종료 확인 오류 보존. actual NOT_RUN. 일반 Windows 조회 결과와 남은 WSL/새 결속은 별도 | [최종 통합](../../results/analysis/2026-11-11-integrated-system/README.md) |
| 11/11 중간발표 | 이전25장 기준 정정과 현재범위 구분 | 12장570초 콘텐츠·실측 스틸/그래프·SHA 보존 | 과거23쪽 ex.pdf는 다른계획. 2환경/90%/35는 당시계획이며 현재필수로자동승계하지 않음 | [최종 인계](../../results/presentation/2026-11-11-midterm-final-scope/package/00_START_HERE.md) |

## F01 road19 실제 Run별 경과

Run 식별자가 기준이다. **`48f735…`는 실제 폴더 live-03**이며 일부 과거 문서의 live-04 호칭은 부정확했다. 실제 live-04 `0bbb328…`는 주행 미실행이다. 준비 README의 ACTUAL_NOT_RUN은 준비 시점 상태로, 나중 runtime 기록을 덮어쓰지 않는다.

| 실제 폴더 | Run ID | 정책/변경 | 실제 결과와 다음 조치 |
|---|---|---|---|
| live-03 | `m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e` | road19 기존 재출발 | 554정상readback,위험정지·복수person 모호로 재출발없음,23.515046m. 사람수 대신 경로위험 평가로 변경 |
| live-04 | `m4sr-live3-0bbb32806c3544c499a38521fc2d43ed` | 경로위험 수정판 준비 | ACTUAL_NOT_RUN. 승인발행/claim/runtime 없음. OOBSERVE 오입력은 사용자 보고이며 원문 입력 로그 없음 |
| live-05 | `m4sr-live3-69adc78ee1a344d9901827464ec681fa` | 후보별 경로 위험 | 1173요청,재출발없음,21.767533m. H5 마지막검출103840→103841 소실 HOLD. 안전 이력·공간 해소 보완. Restore 누락은 별도 recovery-01로 원복 PASS |
| live-06 | `m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809` | 소실 후보 안전 이력 | 464요청,116604재출발→116650H6재정지→116684재출발→116711H6소실 HOLD,23.762414m. unbounded도달영역 BLOCKED 보존→선택4초→신규저신뢰필터 |
| live-07 | `m4sr-live3-fcaec198ed694bc5b524e1975aacc2d6` | 4초+신규confidence<0.5 필터 | 386요청,110603 안전한 고신뢰 person도 타이머 초기화 HOLD;110604 CYCLE_DEADLINE. 현재가시안전A/소실B 분리·완료deadline 이관 |
| live-08 | `m4sr-live3-4df0c5bf05ef436787611c32f3439570` | 현재가시경로밖 재출발 | 116634 RESUME·물리재출발,116656소실HOLD,116674 CYCLE_DEADLINE,21.862534m. 승인후보 소실 연속성·F01 일반주기 diagnostic-only |
| live-09 | `m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e` | 연속성+주기진단 | 506요청,118115RESUME,118137~144 소실유지,118151H5 작은 접근추정 재정지,22.537026m. 단일횡단 one-shot 선택 |
| live-10 | `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa` | `pedestrian_one_shot_yield_v1` | 734정상요청,109631RESUME/109632 적용·readback·ACK 완료,이후보행자HOLD0,79.750851m·109985목적지1초. 기능성공,전체DEBUG_INCOMPLETE 유지 |

각 실제 원본은 `results/m4/<Run ID>/`, 준비/원복은 `results/analysis/2026-10-12-m4-system-integration/f01-road19-live-NN/`이다. 실패당시 소스는 해당 source manifest·보존 ZIP·operating changes diff를 조합해 확인한다. 본문 수치를 최신 소스 전체에 소급 적용하지 않는다.

### 정책 변화의 의미

1. 보수적 `pedestrian_stop_hold_v1`은 위험후 소실에도 정지 유지한다.
2. 경로위험 정책은 사람수 자체 대신 후보의 RGB/Depth 위치·불확실성과 차량 경로 침범 가능성을 평가한다.
3. 마지막 안전 이력·조건부 도달영역은 유효 이동상한 없는 소실을 unbounded로 남겼다. 실제 재처리 기능 회귀가 해소되지 않아 BLOCKED 판본을 보존했다.
4. `pedestrian_last_valid_4s_v1`은 제한적 정적 위치 가정·4 simulation초·1초 물리정지·0.5초 확인을 결합한다. 신규 저신뢰 후보만 제외하며 기존 신뢰추적 이력과 독립 Depth 장애물 제동은 유지한다.
5. 현재 관측으로 안전이 입증된 가시 후보는 소실4초 없이 A경로로 재출발한다. 소실 후보 B경로와 구분한다.
6. 재출발 후 이미 승인한 후보의 단순 소실로 대기를 반복하지 않도록 상태 연속성을 추가했다. 재접근 자체는 여전히 제동했다.
7. one-shot은 첫 안전 RESUME의 실제 적용·다음-frame readback·END ACK 후 해당 Run에서 보행자 전용 제동을 끈다. **새 사람과 재진입도 비활성화 대상**이다. 독립 Depth·가시거리·freshness·DDS/ACK·readback·Abort·목적지 보호는 남지만 일반 보행자 안전성 PASS는 아니다.

정책 소스: `src/autonomy/pedestrian_stop.py`, `pedestrian_resume.py`, `pedestrian_last_valid_4s.py`, `pedestrian_one_shot.py`; 생산 경계 `src/autonomy/adapters/pedestrian_clearance.py`, `scenario_pedestrian_trial.py`; 선택 `config/scenarios/f01_resume_policy_selection.json`. 구판마다 코드가 다르므로 파일명만으로 과거 실행판을 동일시하지 않는다.

## 현재 기능별 판정

| 기능 | 현재 구현·검증 범위 | 남은 한계 |
|---|---|---|
| P1A | ROS2 실제 지정 경로 추종·목적지1초 정지 | 임의 경로/전환경 일반화 아님 |
| P1B | 목표20km/h 도달 실제 확인;25이상 주의 기록 | 당시3초 정속 기준 미달 보존,35확대보류 |
| P1C | RED/UNKNOWN/GREEN2 및 공식 sensor/core 경로 합성 PASS | 현재 ROS2 실제 신호 완주 미확인; 과거 직접Python은 별도 |
| P1D | 좌/우회전 공식 합성 PASS | 실제 물리 조향/가림/차체 경계 미확인; 과거 직접Python 제한 좌회전 별도 |
| P1E | 직선 이동lead actual 감속·정지·재출발 PASS | 고속/곡선 전체 계약 확대 안 함 |
| P1F | 사용자 이번 명명: 복합 기능 통합.6기능 공식 합성 full07 PASS | 236.89m 실제 연속 CARLA NOT_RUN. 과거 발표의 P1F 식별미확인을 과거오류로 덮어쓰지 않음 |
| F01 | live10 실제 보행자 대응→재출발→79.750851m 목적지1초 기능성공 | one-shot 한계,전체DEBUG_INCOMPLETE·종점후freshness/workerDDS 종료 미확인 |
| 자동 경로 생성 | 저장Map·GRP 생성과 일부 합성 경로 검증 | 임의 XYZ 실제 통합완주 미완료 |
| 차선 변경 | 과거 센서/오프라인 설계·검사 자료 보존 | 현재 실제 차선변경 완료 근거 없음 |
| R85 교차차량 | 제한된 과거 단계·실패·부분 구현 보존 | 현재 보류,20~35 복합 성공 아님 |

현재 우선은 **P1A~P1F·보행자·자동 경로 생성·차선 변경**, 목표20km/h 유지다. **35km/h 확대와 교차차량 대응은 보류**다. 과거2환경·90%·35 목표는 역사로 보존하며 현재 필수 후속으로 자동 승계하지 않는다.

## 통합 full07의 정확한 범위

Town02 `4/-1→232/-1(우)→8/+1→92/+1→7/+1→351/+1(좌)→19/-1`,236.888461386m. 신호461만 RGB RED→GREEN2 인지,465·475는 환경GREEN/readback이다. 선행차는 road7 직선, F01은 road19 국소 좌표·heading에서만 활성화한다.

최종합성 1651정상 Controller/apply/readback·ACK4953, 진행236.673688911m, 목적지잔여약0.21477m·연속1초정지, 최종제동·종료확정·소유센서/worker/버스정리 PASS. 소스366개이며 [최종 manifest](../../results/analysis/2026-11-11-integrated-system/verified-source-final.json)의 SHA-256은 `c14e9abaf6564cd39db34bdfb5c7fac720de52cff25eea8fb22d2079fba97f23`이다. 이전361개 중20수정·341동일+신규5이며 정확한 목록은 [operating diff](../../results/analysis/2026-11-11-integrated-system/operating-changes.diff)와 [변경/보존](../../results/analysis/2026-11-11-integrated-system/changes-and-preservation.json)이다.

합성 Bus는 실제 DDS 지연·정리의 증명이 아니며 회전 실제 조향·영상 가림·F01 이전 곡선의 새로운 Depth 자유공간 안전성도 입증하지 않는다. 목적지 자동 종료 수정이 live10의 과거 오류를 없었던 것으로 만들지는 않는다.

## 재현·과거 판본 복원

각 보고서의 source manifest는 당시 파일 SHA-256, operating diff는 변경 이유/범위, preservation 기록은 이전 소스 ZIP과 원본 증거 목록을 연결한다. 보존 ZIP을 별도 빈 디렉터리에 풀고 내부 manifest를 검산한 뒤 해당 판본을 읽는다. 현재 작업트리나 index에 덮어쓰지 않는다. 소진된 승인·PowerShell 명령은 재현 도구로 재사용하지 않는다. actual 재현은 새로운 요청과 당시 환경 점검·새 Run/소스 결속·사용자 OBSERVE/UAC가 필요하다.

대용량 실제 원본과 보존 ZIP의 **게시 여부는 별도 업로드 manifest가 판정**한다. 이 문서에 원본 경로가 있다는 사실만으로 GitHub 업로드 완료를 의미하지 않는다. 누락·민감정보 정제본·NOT_UPLOADED는 게시 인덱스와 함께 확인한다.
