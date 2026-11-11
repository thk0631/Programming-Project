## 2026-11-10 F01 4초 소실 선택형 정책 — 합성 종단 PASS / 실제시험 BLOCKED

**EXPERIMENT_IMPLEMENTED_OFFLINE_PASS_ACTUAL_BLOCKED.** 기존 `F01_REACHABLE_REGION_UNBOUNDED_BLOCKED`의 소스·설정·검사·분석·문서·Git index/diff를 내용+SHA-256 ZIP으로 보존·검증한 뒤 수정했다. 보존 ZIP SHA `72a71a92d0a64da63bd059cc04611aa7866f0efa170e4412d96f7cf0559bad68`.

별도 `pedestrian_last_valid_4s_v1` 구현: 마지막 유효 RGB/Depth·시각·confidence·범위·이격·추세를 `LAST_VALID_MEASUREMENT`로 유지, 연속4.0 simulation초 고신뢰 person 부재 + 정적 위치 실험 가정 + 현재 공간·저신뢰 위험 검사 + 기존1초정지/0.5초확인. 새 검출/재진입/센서 오류 시 확인 초기화·기존 제동. GT/NPC 지름길 없음. 기존 PathDeparture 판단 AST·기본 정책 선택 보존. 새 선택은 `config/scenarios/f01_resume_policy_selection.json`의 명시 값이며 현재 기본은 구 정책이다.

live-06 전체464입력 재처리: H6 마지막유효116704, 마지막 고신뢰person116710, 소실시작116711→4초116791→4.5초116801. 새 정책에서 H1~H6 마지막 위치 조건은 통과하나116791의 저신뢰 후보15개 미관측 경로 영역 때문에 HOLD. 실제원본 RESUME 없음. live-05 캐시/원검출1173·road12 raw547 비교도 허가 미충족. 실제로 움직인 새 궤적이 아닌 반사실적 계산이다.

집중 고유9 최종PASS, 공식 합성 정지→4초소실→0.5초확인→재출발→80m목적지1초정지·정리 **664주기/ACK1992**. 별도 재진입·두번째소실/재출발·Depth무효제동573주기PASS. 첫 fixture 선택불일치·소실경계 오류·중단 기록 보존. 현재357운영파일(기존354중3수정/351동일+3신규), 공통 Controller/DDS/codec/SR/안전기한 유지. Git index·미커밋·실측원본 보존. 새 actual Run/명령/승인/CARLA/WSL/UAC0. 실제시험은 BLOCKED이며 기존 소진 명령 재사용 금지.

[보존 ZIP·정책 선택·실제/합성 구분·전체 결과](results/analysis/2026-11-10-f01-last-valid-4s/README.md). 아래 기록은 과거 원문을 보존한다.

---

