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
