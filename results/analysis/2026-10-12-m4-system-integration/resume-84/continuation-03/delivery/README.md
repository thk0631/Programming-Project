# R84 continuation-03 실제 결과

**자동 재출발은 완성되지 않았으며 NOT_PASSED입니다. 실제시험은 종료했고 재시도하지 않았습니다.**

## 2026-11-03 R84 continuation-03 — 실제 depth 수신·v5 정지511주기, 재출발 미수행

Run `m4sr-live3-4c3651fb6ba34cacb6bec31eaf2da21e` 실제1회·재시도0. **R84_PARTIAL_DEPTH_POSE_AND_V5_STOP_PASS_RESTART_NOT_PASSED**. depth callback515/원본514, 같은frame 자세514/514 PASS, 실제 바닥 보정0·지역공간 NOT_VERIFIED. RGB GREEN200/RED269/YELLOW43이나 공간 허가 미충족으로 접근·재출발 NOT_RUN, 양의최종throttle0. v5 원격step/consume/apply/readback511회, 정상 ACK1533+실패PREPARE PARK1=총1534, 실제 신규RISK54. NPC통과PASS(27.433m, 최고2.768m/s). 정상주기평균91.053ms/최대135.958ms·CYCLE_DEADLINE0. 최초 기능차단은 바닥참조불일치, 최종중단은 ASSOCIATION_RECORD_BUDGET_EXCEEDED. 보정 거부 즉시중단 미연결도 남은 결함. Abort명령확인14.499ms; peerexit1(실패), core/worker/serverexit0. Actor0·동일World·settings/weather/view·Windows원복PASS, holderexit0·후속UbuntuStopped. 사후R84기록한도1664/전체argv원본기록만 수정, actual재실행0. 집중고유3PASS(실행4개, 중복1), 이전검사재사용. 바닥상수·CLEAR·안전기한 변경0. R83성공·과거R84실패보존, M4 INCOMPLETE. 다음은 실제 depth 지면참조/가림 및 보정거부 종료 연결 해결. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/README.md`.


| 기능 | 실제 판정 | 근거 |
|---|---|---|
| depth 수신 | PASS | callback515, 저장514, RGB514 |
| 같은frame 장착 검증 | PASS | 514/514, 최대위치차1.2802e-5m |
| 정차 신규3프레임 바닥 보정 | FAIL | 통과0, floor/volume0/600 |
| Ego 접근·위험으로 감속정지 | NOT_RUN | 정차·제동 유지, sensor speed max0 |
| RGB 녹색 | PASS 관측만 | GREEN200, 허가 미충족 |
| 상류 지역공간 | NOT_VERIFIED | UNKNOWN 유지, CLEAR 생성0 |
| 원격 v5 정지제어 | PASS 부분기능 | step/consume/apply/readback511, 각 요청1회 |
| 원격 재출발·이동·재정지 | NOT_RUN | distance 미생성, 최고재출발속도 미생성 |
| 정상 .2초/Abort .2초 | PASS | 최대135.958ms/14.499ms, 물리제동거리 검증 아님 |
| 최초 PREPARE legacy2초 | NOT_MET | 2.038826초, 기존 기능진단 준비정책과 구분 |
| 원복 | PASS | actor0, world/settings/weather/view, Windows독립readback, WSLStopped |

실제 원본: `results/m4/m4sr-live3-4c3651fb6ba34cacb6bec31eaf2da21e/` 및 `-checks`, `-server`; 실행 준비·UAC/WSL 증거는 `execution/prepare-attempt-01/`.
실행 소스311/사용테스트23은 pre-execution-snapshot. source-manifest-final.json은 실제판본이며 post-actual/source는 종료 후 오프라인 수정판본이다.
전체 파일검사는 READY전/정리후 PASS이며 순간적인 디스크 변경 검출을 보장하지 않는다.
정상 제어25.55simsec, NPC횡단11.4simsec. 요청511/1600, .2초 위반0. 최초기능차단과 최종오류, 실패한 외부중단은 ROOT_CAUSE.md 참조. peerexit1을 정상종료로 바꾸지 않는다.
600초 wall/20초정리 예약, 80초control/40초NPC 상한과 기존 safety 유지. 신호 강제녹색/설치/Git/Notion0.
범주별ZIP의 CRC/SHA검사는 자료무결성 검증이며 기능PASS와 별개. 상세 TABLE.md/BUNDLE_INDEX.json은 delivery에 생성한다.


| ZIP | bytes | files | SHA-256 |
|---|---:|---:|---|
| [00_SUMMARY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/00_SUMMARY.zip) | 6174573 | 121 | `60784522f6801e2a8f4ff10c4c1bf6fc4aab8b12f3a43cd7c01002aa7c864bab` |
| [01_SOURCE.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/01_SOURCE.zip) | 2302985 | 379 | `a476acabc5195aa24990d36185f318fae8fd69926efc5d01adebf862a6211f76` |
| [02_RUNTIME_LOGS.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/02_RUNTIME_LOGS.zip) | 3573127 | 58 | `89f9ce099338e9c3970b49fddf22d9bf0e587cb0ced56dce0d169a4d4ecc499a` |
| [03_SENSOR_DATA_001.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_001.zip) | 41819841 | 515 | `f844bff861d00f3a5cbe489cfda1fb46fead5a6f1d48e6b847c030481bc0c882` |
| [03_SENSOR_DATA_002.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_002.zip) | 410417 | 5 | `148ea2b2d67a0f4670a6bdf07ac88ff6b74ef0712ddc744801bb9a96203ac438` |
| [03_SENSOR_DATA_003.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_003.zip) | 6038088 | 1 | `6e17d7b94b10773ce837b16a201392487f96ab2dea9412b6d5cd20c90288b0ec` |
| [03_SENSOR_DATA_004.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_004.zip) | 41240716 | 32 | `54e7314ecb265dbd2bd2794ae9d50d2c0d1405256a8307306266c619a8575cfe` |
| [03_SENSOR_DATA_005.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_005.zip) | 41482225 | 28 | `c4518cecb6d70603dc42128bc113c671fa1804c6793e3dcdbbc1961378ccefa1` |
| [03_SENSOR_DATA_006.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_006.zip) | 40677308 | 27 | `f53c5ecb7e4e594270606a640a8e7d945d62e838e43dcb297178a1e6ee3c8958` |
| [03_SENSOR_DATA_007.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_007.zip) | 40961333 | 27 | `59ca9648e71acdfa2baa734ff301477b54857889325ad2f86c53f0a2aa34dc81` |
| [03_SENSOR_DATA_008.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_008.zip) | 41188791 | 27 | `4c44346f46387865ac7c7e674f980af77968c06f19d5211657c80b0d3da2e194` |
| [03_SENSOR_DATA_009.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_009.zip) | 41330964 | 27 | `cf5df849e5d662e1266e7f40563a0e1b71766526c70b51f5a7e339bf50ca8446` |
| [03_SENSOR_DATA_010.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_010.zip) | 41345881 | 27 | `6deb0e1d1ce9a11d784a2838470e8f2b7dcb26d1872f7391ff222b59b7e5a36c` |
| [03_SENSOR_DATA_011.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_011.zip) | 41320005 | 27 | `243eec6f630dfae4f0de64ec2d3427bb8f0298079df46c1f934a413931601dcc` |
| [03_SENSOR_DATA_012.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_012.zip) | 41335215 | 27 | `eaa5b086374ef4759a5e002c069de88113be0fd1e14484d2a2772499fae2e819` |
| [03_SENSOR_DATA_013.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_013.zip) | 41338453 | 27 | `6677c84c94ba12098c99c83d0e38200b25d84b4a90449d3ae8c0782869355af8` |
| [03_SENSOR_DATA_014.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_014.zip) | 41356248 | 27 | `f6eec17fb283dac527c7a9e854fe881da815f06e3706f6a4c999fc0cb44dac69` |
| [03_SENSOR_DATA_015.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_015.zip) | 41367189 | 27 | `b379efc6b0d57c1ba5967c9f7fbeecacb25bfc55c4263567a53b151b150032fe` |
| [03_SENSOR_DATA_016.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_016.zip) | 41359339 | 27 | `387fb2941743b401ea4e860dfa442ef25ddfe8e24134b7fa44cb0570ea7c23e4` |
| [03_SENSOR_DATA_017.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_017.zip) | 41347608 | 27 | `85224a3dafe3f60c0a23a1df831e5caa01a258c1fee2a4c13a3a68898e06ae37` |
| [03_SENSOR_DATA_018.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_018.zip) | 41321535 | 27 | `b97c55e465fdd760d9268dd886649d1c039c74503313d8502575b454ecdc61b7` |
| [03_SENSOR_DATA_019.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_019.zip) | 41309398 | 27 | `186dbc832f972c633bc58045b33b268c9021dec684cbff052b1844b60dd9a094` |
| [03_SENSOR_DATA_020.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_020.zip) | 41291250 | 27 | `5c2737c3405f8d2f6c57329f0ee8523c9dc25e224ed6e7eb958b7efdacf7ee59` |
| [03_SENSOR_DATA_021.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_021.zip) | 41289139 | 27 | `56353498a66866af7d8a0d3e027482a3ad564a45aa1a2238a61c39feffef35b3` |
| [03_SENSOR_DATA_022.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/03_SENSOR_DATA_022.zip) | 38219536 | 25 | `3ee340980297611f4c003799754225f78524bc4d4a4fcf523ca33e62ad4efd78` |
| [04_DDS_CONTROL.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/04_DDS_CONTROL.zip) | 2266544 | 29 | `1db23eb325dfbc8f0b698eb3b434781af845cc545f9f9dc151b3728f975783bf` |
| [05_SCENARIO.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/05_SCENARIO.zip) | 132649 | 29 | `45848aa73c143b5df13aa2e0421115cb35f8e0ed576c23740b07f5b59924fcf3` |
| [06_RECOVERY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/delivery/06_RECOVERY.zip) | 2190460 | 270 | `1011fe8c62e321e820795f687ac2a9b26b9fe6135369f38181e9ccb78c1e2a2e` |

BUNDLE_INDEX.json: 모든 원본경로/역할/크기/해시, 누락과 제외, 실행본/사후판본 구분. 03에 이번 Run의 실제 depth514장·RGB514장과 관측 metadata 포함. 단일 원본40MiB초과는 별도ZIP으로 보존. 모든 원본은 바이트 동일하며 이미지 재인코딩 없음. ZIP 분할은 원본 보존과 무관한 전달용 lossless 압축이다.
