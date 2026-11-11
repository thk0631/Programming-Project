# R84 continuation-04

**실제 자동 재출발을 완성하지 못했습니다.** 실제 정상 제어0회, Ego 접근·재출발·재정지NOT_RUN.

## 2026-11-03 R84 continuation-04 — 측정 지면 보정 구현 / 실제 FOV 전달 불일치 중단

**R84_ACTUAL_NOT_PASSED / 자동재출발 NOT_RUN**. Run `m4sr-live3-98206cb35afb4accaa260a10ca17fd71` 실제1회·재시도0. 저장depth514장 재처리(새actual아님): 지면600/600, 보정3프레임째성립→512프레임CALIBRATED; 기존110도체적598/600·UNKNOWN514 유지. 월드z0가정 제거, 실제 낮은지지평면/픽셀공간대응, 보정·공간상태분리,3회거부/20신규프레임 상한→기존Abort, 원격ACQUIRE 우선 연결. 최종FOV120 후보. 사전고유21검사 최종PASS(최초오류2보존). 실제는 생성부하드코딩110과생산기120불일치로 frame114103 DEPTH_SYNC_CALIBRATION 중단. depthcallback3/원본2·같은frame자세2PASS, 정상step/consume/apply/readback/ACK0, 접근·재출발NOT_RUN, 양의throttle0. Abort명령확인13.856ms. peerexit1(실패),core/worker/serverexit0;Actor0·World/Windows원복PASS·holderexit0·UbuntuStopped. 알림파일/폴더명 준비차단2회는 자원기동0 별도기록. 종료후 blueprint를config와연결하고 실제attrs를소비하는검사로보완, 관련2PASS·actual재시도0. 과거성공/실패원본·V1/V2보존, M4 INCOMPLETE. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/README.md`.


| 구분 | 결과 |
|---|---|
| 저장514장 지면 재처리 | 완료. 새 지면모델의512 calibrated, floor600; 기존영상 공간 UNKNOWN514 |
| 측정 방식 | 월드z0 제거, 낮은 분산지지평면·경사·잔차·자차표면 구분, 필수600셀 유지 |
| 센서 FOV 후보 | 120도 기하 검토 완료, 실제 생성110도로 불일치 |
| 실제 depth | callback3, 원본2, 장착동일frame2PASS; actual 지면보정 미진입 |
| 실제 정상 Controller/consume/apply/readback/ACK | 0/0/0/0/0 |
| 실제 접근·RISK에 따른 이동정지·녹색·지역공간·재출발 | NOT_RUN/NOT_VERIFIED |
| 양의 throttle | 0 |
| .2초 정상주기 | NOT_RUN; CYCLE_DEADLINE0을 주기성공으로 해석하지 않음 |
| Abort | 명령 다음frame확인 13.856ms, 물리제동거리 증명 아님 |
| 원복 | Actor0·동일World·Windows독립readback·WSLStopped |

실행판본311source/23test는 pre-execution-snapshot, 실제사용 helper는 pre-execution-helpers-final. 앞선 두 준비실패의 helper/Run은 실제실행본으로 혼동하지 않는다. 운영 source는 READY전/정리후 모두hash PASS; 순간변경 탐지는 보장하지 않는다.
사후수정은 post-actual/source와diff. 입력FOV를 테스트에서 독립 생성했던 결함까지 수정했다. 이번 실행당시 코드를 현재수정본으로 대체하지 않음.
실제원본 `results/m4/m4sr-live3-98206cb35afb4accaa260a10ca17fd71`와 checks/server/실행준비 전체를 범주별ZIP에 포함한다. 이전514장 원본은 이미 전달한 continuation-03 ZIP을 재생성하지 않고 REPLAY_INPUT_REFERENCES.json으로 경로·hash·기존bundle을 연결한다. 새RGB추론으로 옛결과대체0.
R83과기존성공을 이번보정/주행PASS로소급하지 않음. 설치/Git/Notion/R85없음. 원본실패보존, 추가실행없음.


| ZIP | bytes | files | SHA-256 |
|---|---:|---:|---|
| [00_SUMMARY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/delivery/00_SUMMARY.zip) | 1559930 | 139 | `eeed4db55225574908aa1f49eb1f383c0fe58740389631da918a9703381983b1` |
| [01_SOURCE.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/delivery/01_SOURCE.zip) | 2352186 | 403 | `d14db008850ebf28b13ea8fd017e67f08dbe00cb6fc2720cfff1886bf67e3be8` |
| [02_RUNTIME_LOGS.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/delivery/02_RUNTIME_LOGS.zip) | 373160 | 54 | `65176aeac319a710003fc0a68fbb25176cd76522946285d9190728264b79ca9c` |
| [03_SENSOR_DATA.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/delivery/03_SENSOR_DATA.zip) | 2942003 | 12 | `5cc03a9deea206d97c48820edc5597302f9afe06e776af6a8e874cb6e290451c` |
| [04_DDS_CONTROL.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/delivery/04_DDS_CONTROL.zip) | 61150 | 28 | `22f8fea05887f5e90e36b9bac8fcd5db549f3ecfcc141883bc8711b2ff4b53f7` |
| [05_SCENARIO.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/delivery/05_SCENARIO.zip) | 89660 | 29 | `b5a2f5ef3e3a77d7554b30ff4cd7b2ff6e26b6eb1e90166f9a4a2996659c9f82` |
| [06_RECOVERY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/delivery/06_RECOVERY.zip) | 329939 | 273 | `22f1eed1bab171a1f6b91392cf4381d3a8a3dd9b494017bfc3980e4acfd3a1c0` |

BUNDLE_INDEX.json: 모든 원본경로/역할/크기/해시, 누락과 제외, 실행본/사후판본 구분. 03에 이번 Run의 실제 depth2장·RGB2장과 관측 metadata 포함. 단일 원본40MiB초과는 별도ZIP으로 보존. 모든 원본은 바이트 동일하며 이미지 재인코딩 없음. ZIP 분할은 원본 보존과 무관한 전달용 lossless 압축이다.
