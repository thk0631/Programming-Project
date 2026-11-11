# R85 continuation-02 — 오늘 마지막 단일 실제시험 종료

**R85_ACTUAL_NOT_PASSED_479_CYCLES_CYCLE_DEADLINE**. 실제 20km/h 가속·정속·위험 양보·재가속·교차로 통과는 완성하지 못했다. 정상 원격 연산/소비/적용480회, 다음 frame readback/END ACK 완료479회, 양의 최종 throttle0회, Ego 이동0m·최고0km/h. 사용자가 선택한 기존 junction76 좌회전 경로이며 직진 성공 주장이 아니다.

Run/Session `m4sr-live3-b350938b39074e1b9993b04701de7d69`. 오늘 승인 최대1회 소진, 자동재시도0,35km/h actual0. 준비목적이 아닌 실제 CARLA·WSL·SR·peer/core/인지worker를 각1회 사용했다. Git commit/push·Notion·새설치0.

| 실제 단계 | 결과 |
|---|---|
| Town02/기존 배치/ActorPreparation/ClearNoon·센서/DDS 준비 | PASS |
| 신호→codec→원격 core 연결 | 480요청 모두 유효, step/consume 각1회 |
| 정상 apply/readback/phase ACK | apply480 / readback479 / ACK1439(480 PARK+480 BEGIN+479 END) |
| Ego 20km/h·2초 정속 | NOT_RUN: 이동0m, 최고0km/h |
| 교차차량 release/횡단·위험 양보·재가속·통과 | NOT_RUN: release 선행조건 미충족 |
| 첫 실패 | request480/frame117303, apply 후 기존 SR tick/반환검증 구간 CYCLE_DEADLINE |
| Abort 제동 확인 | NOT_VERIFIED, BRAKE_CONFIRMATION_TIMEOUT; 직전 제동유지와 구분 |
| core/runtime 정상 종료 | FAIL: 각각 exit1 |
| 인지worker/CARLA 서버 종료 | exit0 / exit0, 강제종료false |
| 신규Actor/프로세스/포트 잔존 | 0 / 0 / 0 |
| 동일World·settings/weather/view 복원 | PASS, load/reload0 |
| Windows Apply/Restore·독립원복 | exit0 / exit0, RESTORED_READBACK_PASS |
| WSL | holder STOP/exit0, 직후Running→후속독립조회Stopped |

## 실제 시간과 관측

제어요청 frame116824~117303, 다음 반환117304. FOLLOW_ACTIVE 이후24.00000036sim초. 실제 요청 간격 평균323.417ms,최대489.599ms(480개 입력 준비를 포함한 479간격). phase계약의 PREPARE와 활성 CYCLE은 다르므로 요청 간격이0.2초를 넘는 것을 정상CYCLE 초과와 혼동하지 않는다.

요청생성→consume 평균13.563ms,p95 14.121ms,최대18.786ms. DDS publish→reply receive 평균5.770ms,최대10.607ms. core compute 평균3.153ms,최대9.772ms. 완료479주기 평균73.823ms,최대90.722ms. 마지막 tick+반환검증1.231811초에서0.2초 위반1회. 서로 다른 프로세스 monotonic 절댓값을 빼지 않았다.

실제 RGB 제어요청 RED268/GREEN200/YELLOW12. 녹색200개에도 전체차체 연결0/occluded=true라 출발차단. 실제 녹색 첫request269도 저장wire 재생에서 동일한 공간조건 정지가 나왔다. 신호색을 강제로 변경하거나 가림을 무시하지 않았다. 세부 원인 및 UNKNOWN은 ROOT_CAUSE.md, 개별480요청 시간·판정은 trial-01/request-timing.json.

## 구현과 집중 검증

기존 신호 wrapper 수정 유지. 실제3m 경로 prefix에 맞춰 정적 초기 segment12를 core와 depth경로 생산기에 일치시켰다(동적 GT가 아니라 고정 map/spawn 탐색초깃값). R85진입 전 RGB RED/UNKNOWN 정지 요구도 유지. 수정4파일은 changed-files.json/implementation.diff, 실행 판본319소스와198테스트는 trial-01/pre-execution-snapshot, helper6개는 실행준비폴더 및 사본에 있다. 후속 운영수정0.

실행 전 관련unittest12PASS·실제RED/합성GREEN/UNKNOWN/STALE/출처오류 리허설5분기PASS. 실행 후 실제wire3개 재생PASS·직접 관련 Abort계약2PASS. unittest 고유14/실행14/중복0이며 리허설 분기와 합산하지 않는다. 최초리허설 오류와 fixture 보정 로그는 그대로 보존했다. 대역PASS를 실제주행PASS로 확대하지 않는다.

## 자료와 판본

assessment.json, ROOT_CAUSE.md, NEXT_ACTION.md, test-summary.json, preservation.json, source-manifest-final.json, implementation.diff. 실제원본은 `results/m4/m4sr-live3-b350938b39074e1b9993b04701de7d69` 및 `-checks`, `-server`에 있다. 실제 당시 code/helper snapshot을 현재 파일로 대체하지 않는다. 기존 R75/R78/R82/R83/R84 성공과 R85이전실패 원본·V1·V2기록 보존, M4 INCOMPLETE.

제출은 delivery/00_SUMMARY~06_RECOVERY 범주별 ZIP과 BUNDLE_INDEX.json. 각 ZIP 목표40MiB 이하; 단일원본40MiB초과인 front-observations.jsonl은 독립ZIP 예외. 원본이미지 재인코딩·삭제없음, CRC/memberSHA/원본집합 검증. 로컬경로 제공이며 채팅 업로드 완료를 뜻하지 않는다. 모든 제어·안전정리·원복 후 압축했다.


| ZIP | bytes | files | SHA-256 |
|---|---:|---:|---|
| [00_SUMMARY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/00_SUMMARY.zip) | 2669258 | 117 | `a6867c06340ab2ed52f132f1112c39adbf86a42865f7b4a257d0115c7f38a919` |
| [01_SOURCE.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/01_SOURCE.zip) | 1726740 | 552 | `fd21023aadc0e0330b5a4979845e48a11133b2e274c19f14336c9981b63321ce` |
| [02_RUNTIME_LOGS.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/02_RUNTIME_LOGS.zip) | 1396333 | 62 | `5ad50a00d69dadf3895987acf6240eda5027c39842aacaee530d554e2373e774` |
| [03_SENSOR_DATA_001.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_001.zip) | 41867001 | 452 | `ef69df82205080955db4c7b4b3a246232b8c70c3a815365191ce5e22a20905d1` |
| [03_SENSOR_DATA_002.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_002.zip) | 3175656 | 34 | `e681c17112f0f9b7bc7b09f0a8f2bdc9d1b0a89b12b0f3bff272205cf960a07c` |
| [03_SENSOR_DATA_003.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_003.zip) | 6283065 | 1 | `e4fe3786268514d1dce8ea950dfa349807bce463ffe9b57c0b52714fc62445dc` |
| [03_SENSOR_DATA_004.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_004.zip) | 41164140 | 36 | `720f442dfccb280b6cc886a4a283e996c066a172336d6dc9969c30116b0e1e88` |
| [03_SENSOR_DATA_005.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_005.zip) | 41474090 | 33 | `b9692792c3345c6abdb507c0b90a6c549106c56a49c664fbba8312ebc358d076` |
| [03_SENSOR_DATA_006.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_006.zip) | 40669012 | 32 | `cfa2b2ee098244541c69e5b1d32485b9313382a65579fc7ca0bbbf35036fb7ca` |
| [03_SENSOR_DATA_007.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_007.zip) | 40836704 | 32 | `4107c524f98916d8d9fe2d7fbd9be582d7fca056a45286133d4fd071e3ba26b1` |
| [03_SENSOR_DATA_008.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_008.zip) | 41792295 | 32 | `e5e45e7e6fec4c144cd40be2da0f2fbee93c3520a573f1e7ff192627df8a07f5` |
| [03_SENSOR_DATA_009.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_009.zip) | 41921727 | 32 | `84d8ad272a61b15f2f136af3a63a28b671149501742ed6c60d26cf689204ab8f` |
| [03_SENSOR_DATA_010.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_010.zip) | 41928159 | 32 | `e6f330f7b06615f8b98c02624511fbd0315c4d773bdc323dceec7b9e44ec4998` |
| [03_SENSOR_DATA_011.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_011.zip) | 41935853 | 32 | `2012bb5aa3d0dfea75c9d1f082b025c32becb954c913ac3f49832555e32a9a86` |
| [03_SENSOR_DATA_012.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_012.zip) | 41931527 | 32 | `c79006e6748d80c702c74132b913a712be8f8469da3f38087db930dc38ec321c` |
| [03_SENSOR_DATA_013.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_013.zip) | 40641719 | 31 | `d37a22188c51b692cd1fbece6d4d50b291a49677bcca907431569c74188aa723` |
| [03_SENSOR_DATA_014.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_014.zip) | 40655233 | 31 | `0334ffed67b0591f83f5f1139c243c94e9354c87b898a68e0515b18e5acb0cbf` |
| [03_SENSOR_DATA_015.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_015.zip) | 40644759 | 31 | `6d7b40cc2455913789ec51455e913c2240f46ab8b4820fac5389f9f27568f68a` |
| [03_SENSOR_DATA_016.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_016.zip) | 40639093 | 31 | `fcbc0812f39ec987ff16240419c8c79da99e00e12d02b5b2081172d765fa4745` |
| [03_SENSOR_DATA_017.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_017.zip) | 40638006 | 31 | `22a2dedc05ad605aad4a0ddf25e839b7abe6c1d60f2d432d46f8634de47125c0` |
| [03_SENSOR_DATA_018.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_018.zip) | 41934218 | 32 | `0534b9f5f875c181a19ff5e2473d84954adaef8898b4d529d4c48c8376717cd8` |
| [03_SENSOR_DATA_019.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/03_SENSOR_DATA_019.zip) | 6551131 | 5 | `fcbb1e8d36a6afcd704b2e9716e34a44d45cbfd1125d3158140a7b55a44ddab6` |
| [04_DDS_CONTROL.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/04_DDS_CONTROL.zip) | 702778 | 28 | `6885c47bbbc553f86d83a4b9cecc4fb8e50f37f2b86111416c54f68db937d792` |
| [05_SCENARIO.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/05_SCENARIO.zip) | 127326 | 26 | `b4ff2128d3787f9a2e1ea44f7ae497af58730d1020f47c737017531ba5958ff3` |
| [06_RECOVERY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/delivery/06_RECOVERY.zip) | 472808 | 270 | `c20321bac29773e3db466572a52cba3abf6df5df67ab5322a805c17075c4d0e5` |

BUNDLE_INDEX.json: 모든 원본경로/역할/크기/해시, 누락과 제외, 실행본/사후판본 구분. 03에는 이번 단일 Run의 실제 RGB/depth/관측 metadata를 포함. 이전 대용량 actual은 중복 수집하지 않고 외부 참조한다. 단일 원본40MiB초과는 별도ZIP으로 보존. 모든 원본은 바이트 동일하며 이미지 재인코딩 없음. ZIP 분할은 원본 보존과 무관한 전달용 lossless 압축이다.
