# R85 continuation-01 — 구현 및 실제 2회, 정상 통합 주행 미완료

최종: **R85_IMPLEMENTED_ACTUAL_NOT_PASSED_POST_REPAIR_OFFLINE_PASS**. 실제 정상 원격 제어주기 **0회**. 20km/h 도달·정속주행·교차차량 위험 양보·재가속·교차로 통과는 **NOT_RUN**이다. 오프라인 연결 성공을 실제 기능 성공으로 바꾸지 않는다. 실행은 2026-11-03 KST, 최종 정리·문서화는 2026-11-04 KST이다.

## 실제 결과

| 항목 | trial-01 | trial-02 |
|---|---|---|
| 새 Run | m4sr-live3-d4b09cb142814f8ba64c31f0ba64af2a | m4sr-live3-17ddf64de48e418da429303a1242a7aa |
| 최초 차단 | INTERSECTION_INITIAL_PLACEMENT_INVALID | TrafficSignalObservation 타입 불일치 |
| 실제 지도/도로/정지선 | PASS | PASS |
| 초기 차체 검사 | FAIL, 양쪽 margin 약−0.619m | PASS, 양쪽 margin 약1.082m |
| 차량 안정화 | 진입 전 중단 | 3D≤0.2m/s·연속1초·총2초 이내 PASS |
| ClearNoon | 환경 처리 전 중단 | PASS |
| GNSS/IMU/RGB/Radar/depth callback | NOT_RUN | 각4회; 저장 RGB/depth3프레임 |
| 실제 RGB 신호 | NOT_RUN | frame114668/114669 RED, red6·yellow0·green0픽셀 |
| DDS | 정상 요청 NOT_RUN | HELLO→READY PASS, PARK/BEGIN ACK2 |
| 정상 step/consume/apply/readback | 0/0/0/0 | 0/0/0/0 |
| 완료 정상 phase cycle | 0 | 0 |
| 최종 양의 throttle | 0 | 0 |
| Abort 제동 다음 frame 확인 | 완료 증거 없음 | 13.195938ms PASS |
| 원격 core | 생성 전 중단 | 시작·READY·exit0, step0 |
| runtime/peer 결과 | exit1 실패 | exit1 실패 |
| 인지 worker / CARLA server | exit0 / exit0 | exit0 / exit0 |
| 신규 Actor 잔존 / World 복원 | 0 / PASS | 0 / PASS |
| Windows UAC Apply/Restore | 각1회 exit0, 독립 원복PASS | 각1회 exit0, 독립 원복PASS |
| holder / Ubuntu 최종 상태 | STOP exit0 / Stopped | STOP exit0 / Stopped |

실제시험 총2회, 자동 재시도0, 남은 승인0. 첫 실패 후 사용자가 명시한 두 번째 수정 시험을 별도 Run과 소스로 수행했다. 두 번째의 `normal_frames=29`, actuation 로그의29개 CYCLE_COMPLETE는 준비·제동 단계이며 **원격 정상주행29회가 아니다**. 정상 주행 완료는0이다. core의 종료 statusPASS도 제어 기능PASS를 뜻하지 않는다. CYCLE_DEADLINE은 두 번째 실패 이유가 아니지만 완료된 정상 cycle이 없어0.2초 정상주기 성능은 미검증이다.

실제 Ego 가속거리/가속시간/20km/h 최고속도/정속 유지/NPC진입/위험 감속도/재가속 곡선/통과는 생성되지 않았다. 초기 안착 중3D속도를 실제 주행속도로 보고하지 않는다. 저장된 초기 차체 간격은 약72.943m, 앞범퍼에서 실제 정지선까지 약53.908m였다. 새 충돌이나 서버 비정상 종료 근거는 없으며, 주행 충돌회피 성공으로 확대하지 않는다.

## 이번 구현

- 충분한 접근로를 가진 junction76 새 전용 구성: Ego road11→99→road7, 직진 NPC road7→93→road8. 신호460의 실제 Ego 차로/정지선과 경로를 실제 RPC로 확인했다. R83/R84 junction188 원본은 변경하지 않았다.
- `scenario_driving.py`, `scenario_driving_scene.py`, 전용 config/route: 20km/h 도달·2초 정속·RGB녹색 이후 NPC 시작, 원격 위험 양보·전체 차체 이탈·재가속·교차로 전부 통과·정속복귀를 한 실행의 종료조건으로 연결했다.
- `intersection_object_tracks.py`: 기존 RGB/Radar 양의 반사점과 정적 최대차체크기/전진경로를 결합한 보수적 전체차체 구간. 미검출/표면 중심 이동을 이탈이나 자유공간으로 취급하지 않는다. 기존 depth는 현재 근거리 경로 확인에만 사용한다.
- 신규 DDS 스키마 `autonomy.scenario.intersection_driving.v1`와 기존 단일 ScenarioCoreBridge/Controller.step, SR tick, 적용/readback/ACK 연결. 기존 v1–v5, direct/R75/R78/R84 프로필과 시간·안전 계약은 유지한다. 기존 인지 모델·PI는 바꾸지 않았다.
- trial01 후: 실측 차체 뒤쪽3m의 실제 도로 경로를 추가. 차량 생성위치/안전 임계값을 바꾸지 않았다. 초기화 실패 시 존재하지 않는 loop를 평가하다 발생한 후속 오류도 최소 수정했다.
- trial02 후: RGB 생산기의 SignalEstimate에서 `.observation`을 꺼내 새 DDS 필드에 전달하고 RGB origin 일치를 검사한다. **이 마지막 수정은 실제 재검증 NOT_RUN**이다.

## 집중 검증과 남은 범위

초기 고유57개PASS, 첫 actual 후 관련6개PASS(신규2개), 두 번째 actual 후 관련5개PASS(신규2개). 전체 고유61개를 판본별로 검증했고 변경 영향만 다시 검사했다. 기존 전체 회귀나 과거 actual은 반복하지 않았다. 최초 fixture 오류, 실제 DDS JSON tuple 오류 수정, 지도 샘플 간격 오류와 실제 실패 원본을 보존했다. 상세 `test-summary-final.json`, `implementation.diff`, 각 trial의 source manifest와 snapshot 참조.

저장 R84 관측 재생은192개 신규 측정 중29개 bounded track, 전체차체 이탈증명0이었다. 이것은 새 R85 actual이 아니다. 이번 actual도 bounded track0이며 depth 지면보정은2프레임만 진행돼3프레임 완료 전 중단됐다. 전체 객체 추적/실제 이탈, 고속 제동성능, 자연 신호에 맞춘20km/h 정속→위험 시점, 곡선 통과는 아직 실제 검증이 필요하다.2m/s² 감속도는 설계 가정이며35km/h 실측 근거가 아니다.35km/h 시험은 수행하지 않았다.

## 보존과 전달

각 trial의 `pre-execution-snapshot` 및 `pre-execution-helpers`가 해당 실제 실행 판본이다. `post-trial02/source`는 종료 후 신호 연결 수정본이며 실행본을 대체하지 않는다. V1·V2 과거 본문·기존 미커밋·이전 raw·Git HEAD를 보존한다. Git commit/push·Notion·추가 실제시험은 하지 않았다.

`delivery/BUNDLE_INDEX.json`은00_SUMMARY~06_RECOVERY 분류, 모든 선택 원본의 상대경로/역할/크기/SHA-256, ZIP 크기/해시/CRC, 누락·제외·판본을 기록한다. 원본 이미지 재인코딩 없이 표준 무손실 ZIP을 사용하며 패키징은 모든 정리·원복 이후에만 수행한다. 로컬 전달 파일 생성이며 채팅 첨부 완료를 뜻하지 않는다.

다음 단일 작업: 사후 수정한 실제 RGB 생산기→DDS 연결을 새 승인 Run에서 검증한 뒤 같은20km/h 통합 흐름을 진행한다. 이번 사용 완료 승인으로 실행할 수 없다. M4 전체는 INCOMPLETE다.


| ZIP | bytes | files | SHA-256 |
|---|---:|---:|---|
| [00_SUMMARY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/delivery/00_SUMMARY.zip) | 1538322 | 142 | `52be588249b3a5e217016bbade69155ecc05a08366ee8d742dccdf1b829d2b98` |
| [01_SOURCE.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/delivery/01_SOURCE.zip) | 6148418 | 1620 | `c16078457c056a07fabe4a9cda5f0b9decc2d7fdcbfc6ad3fc6cd37206b50a72` |
| [02_RUNTIME_LOGS.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/delivery/02_RUNTIME_LOGS.zip) | 242475 | 118 | `cd32d3a1fbd02b4c636cc7672b7c54995b6a4844c8f66d0d253dec74c1b5d55d` |
| [03_SENSOR_DATA.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/delivery/03_SENSOR_DATA.zip) | 9077051 | 15 | `1cf10c9e1a6e94561de376c1d4e2f98a1a1acecb2830d3da596708d44d197d9a` |
| [04_DDS_CONTROL.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/delivery/04_DDS_CONTROL.zip) | 68659 | 35 | `31b90570a6297a1105aa26d81634dd4edafcb86543b39e86211272e061af1fb2` |
| [05_SCENARIO.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/delivery/05_SCENARIO.zip) | 103236 | 51 | `5a1134d29d597d15170a606bd9f64c030316f291c47088b13a64635a074fcf61` |
| [06_RECOVERY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/delivery/06_RECOVERY.zip) | 642845 | 535 | `55e8540dd30ce79cf507ea72619548a90c78342ec0f8e0d0f51f3c7babe5ed8b` |

BUNDLE_INDEX.json: 모든 원본경로/역할/크기/해시, 누락과 제외, 실행본/사후판본 구분. 03에 두 Run에서 생성된 신규 depth/RGB/관측 metadata와 명시적으로 구분된 R84 저장 관측 재생참고를 포함. 단일 원본40MiB초과는 별도ZIP으로 보존. 모든 원본은 바이트 동일하며 이미지 재인코딩 없음. ZIP 분할은 원본 보존과 무관한 전달용 lossless 압축이다.
