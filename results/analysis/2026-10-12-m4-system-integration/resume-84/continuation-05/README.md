# R84 continuation-05 결과

## 2026-11-03 R84 continuation-05 — 실제 제한 재출발·재정지 PASS

**R84_LIMITED_UPSTREAM_RESTART_ACTUAL_PASS**. 첫 Run `m4sr-live3-c706cc96f62e4a0484037a6d3c24cb49`는 실제120도 보정/600셀·위험정지 후 RGB 배경 적색7픽셀 혼입→UNKNOWN→FINAL_HOLD, 재출발0.004623m 실패. 이후 epoch979 COMPLETE 후 다음PARK 전 CYCLE_DEADLINE·Abort23.340ms, 원본 보존. 원복 뒤 R84 신호등 두 면 공통 투영 내부로 샘플링 제한(임계값/안전정책 유지), 저장 실제 오류 재현·수정 및 집중6PASS.
두 번째 새 Run `m4sr-live3-df2e388dc09e429a937ce0e2b0fa3a40`: 실제depth120도·3프레임보정·600/600공간→Ego접근1.501m에서 신규센서RISK 원격정지→실제RGB녹색 신규3프레임/지역공간→한번재출발 **0.503540m**→FINAL_HOLD **1.000000s**. step/consume/apply/readback **383/383/383/383**, ACK1149. 정상cycle최대 **132.360ms**, 위반0·CYCLE_DEADLINE0. 최고속도전체 2.642km/h, 재출발 0.367m/s. 최종앞범퍼 정지선여유8.964m·설계경계7.964m, 교차로진입없음. NPC junction통과PASS. peer/core/worker/server exit0, Actor신규0·동일World/settings/weather/view복원·Windows독립readbackPASS, holder0·후속UbuntuStopped. 실제2회·자동재시도0·추가실행없음. R83/과거실패/V1이력보존. M4전체완료로 확대하지 않음. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-05/README.md`.

실제 첫 실패와 둘째 성공은 별도 trial 폴더입니다. 실행 당시 소스311개와 테스트·helper는 각 pre-execution-snapshot/pre-execution-helpers에 보존합니다. 첫시험 종료 후 수정은 post-trial01이고 둘째 실행소스와 같습니다. FOV 수정은 이전 사후수정본을 재사용했습니다.

변경: restart_observations.py의 lamp_interior_roi 및 observe. 정적 보정의 두 넓은 면 공통 내부를 사용해 전체 경계상자에 섞인 배경을 제외합니다. 현재 RGB만 사용하며 HSV기준·신호강제·GT신호입력·이전관측재사용은 변경하지 않습니다. 추가 test_restart_lamp_interior.py는 실제 저장영상의 수정전UNKNOWN/수정후GREEN, 적색 보존과 어두움/혼합색/잘못된기하/오래된영상 차단을 확인합니다. 직전2검사 재사용, 첫실행전 연결1PASS, 사후집중6PASS. 합성검사와 실제는 구분합니다.

첫 시험 후기 COMPLETE→다음PARK 지연 guard fault는 장기지속성 위험으로 보존하며 둘째 성공으로 해결됐다고 주장하지 않습니다. 기존0.2초/guard0.05 계약은 유지합니다. 첫 Run의 peerexit1은 정상종료로 바꾸지 않습니다.

00요약·01소스·02로그·03센서·04DDS제어·05시나리오·06원복 ZIP을 안전정리 후 생성합니다. BUNDLE_INDEX/TABLE에 원본경로·크기·해시·CRC를 기록합니다. 단일원본40MiB초과는 별도ZIP 예외. R83성공과 과거원본을 덮어쓰지 않았습니다. 이번 성공은 상류0.5m재출발, 전역UNKNOWN 유지이며 일반도로 안전 보장은 아닙니다.
