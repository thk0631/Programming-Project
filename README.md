# CARLA–ROS2 프로젝트: 현재 개발 기록 (2026-11-11)

**SOURCE/기록 로컬 게시 후보 작성 / 원격 게시 BLOCKED.** 이 브랜치는 마지막으로 게시가 확인된 R80 커밋 이후 기록을 보존하기 위한 후보이다. 현재 원격 최신 커밋·공개 범위·추가 브랜치는 접근 실패로 UNKNOWN이며, 과거 게시 영수증을 현재 원격 상태로 대신하지 않는다.

Town02의 제한된 CARLA 시나리오에서 RGB/Radar/Depth·GNSS/IMU → ROS2 DDS peer/core → 단일 Controller → ScenarioRunner apply/readback·ACK를 연결한다. 실제 도로 자율주행 안전성 검증은 아니다.

|구분|현재 증거|
|---|---|
|현재 ROS2 실제 CARLA|P1A 경로·목적지, P1B20km/h 목표 도달(3초 정속 미달), P1E 이동 선행차, F01 live10 보행자·목적지 기능|
|과거 직접 Python 실제|제한 신호 RED/GREEN·좌회전; 현재 ROS2 성공으로 승계하지 않음|
|공식 합성|P1C/P1D, P1F 복합통합:236.888461m 경로·1651제어/readback·ACK4953·236.673689m·목적지1초/최종제동/종료확정|
|통합 actual|NOT_RUN. 최신 저장 환경 준비는 peer lxml import 실패로 BLOCKED|
|F01 제한|live10 실제 기능 성공 / DEBUG_INCOMPLETE. 첫 정상 재출발 후 새 사람·재진입까지 보행자 전용 정지 비활성화(one-shot)|

현재 우선은 P1A~P1F·보행자·자동 경로 생성·차선 변경, 목표20km/h 유지다. 35km/h 확대·R85 교차차량은 보류다. 과거2환경·90% 목표를 현재 필수 후속으로 자동 승계하지 않는다.

- [현재 기능·미해결 상태](docs/CURRENT_STATUS.md)
- [전체 개발 이력](docs/development-history/overview.md) / [실패와 수정](docs/development-history/failures.md)
- [전체 Run·준비·평가 인덱스](docs/experiments/run-index.md) / [CSV](docs/experiments/run-index.csv)
- [아키텍처·실제 함수](docs/architecture/README.md) / [판본 복원·재현 범위](docs/REPRODUCIBILITY.md)
- [게시 범위·외부 차단](docs/development-history/PUBLICATION_STATUS.md) / [원본 보존 목록](docs/experiments/ARCHIVE_STATUS.md)

소진된 실제시험 명령·승인은 재사용하지 않는다. 새 실제시험은 당시 환경 확인과 새 Run/소스/승인 결속 및 사용자 OBSERVE/UAC 확인이 필요하다. 이번 게시 작업에서 시험을 실행하지 않았다.

---

## 아래는 기존 README 누적 이력 (작성 당시 상태)

## 2026-11-11 KST — 여섯 기능 통합 운영 구현·공식 합성 종단 PASS / 실제 진입 BLOCKED

**INTEGRATED_SIX_FEATURE_OFFLINE_E2E_PASS / ACTUAL_ENTRY_BLOCKED / ACTUAL_NOT_RUN.**
확정 Town02 4−1→232−1(우)→8+1→92+1→7+1→351+1(좌)→19−1,236.888461m에 단일 Ego/Controller·strict codec·독립 core·SR apply/readback 연결 완료.461 RGB RED→GREEN2,465/475는환경GREEN확인(인지성공주장금지),road7만선행차,road19만F01 one-shot을활성화한다.

최종공식합성 1651주기/ACK4953·236.673689m·목적지1초정지·최종제동확정·owned센서/worker/버스정리PASS. 고유18개집중검사최종PASS. 외부World/픽셀/Detector/버스/종방향plant는합성이며실제물리조향·인지·DDS성능·외부Windows정리PASS가아니다. F01 이전곡선구간의새Depth자유공간안전성도주장하지않는다.

운영기존361중20수정/341동일+신규5=366. Controller·one-shot·Phase/안전기한·Git index·실측/보존ZIP유지. 초기실패와full06의종료확정누락원본보존,full07에서최종종료까지확인. 실제core에불필요한CARLA wheel의존제거·계획해시동일PASS.

최신C여유89.28GiB로디스크기준PASS이나현재Windows포트/프로세스/방화벽조회는권한거부로UNKNOWN. 새Run/실제명령/승인발급0,CARLA/WSL/UAC시작0. 일반사용자PowerShell의현재읽기전용조회와WSL/import·새helper/승인결속후에만실제단일시험준비. 과거명령재사용금지.

상세 [통합 구현·검증·차단 근거](results/analysis/2026-11-11-integrated-system/README.md), [최종 결과](results/analysis/2026-11-11-integrated-system/result.json), [366소스 manifest](results/analysis/2026-11-11-integrated-system/verified-source-final.json). 아래는작성당시이력을그대로보존한다.

---

## 2026-11-11 KST — 발표용 통합 개발 재개 / 실제시험 BLOCKED

**INTEGRATED_DEMO_PARTIAL / ACTUAL_ENTRY_BLOCKED / ACTUAL_NOT_RUN.** 사용자 새 요청으로 이전 개발 중단 이후 통합 준비를 재개했다. Town02 road4−1→232−1(우)→8+1→92+1→7+1→351+1(좌)→19−1,236.888461m의 실제 저장 Map 연결·475표본 차체 검사 PASS. live10 원본에서465/461/475 stop waypoint를 대조했지만465/475 lamp/ROI와 one-shot+신호+회전+구간 선행차 공식 계약·NPC Action은 미완료다. 여섯 기능 통합 PASS가 아니다.

F01 resume20 목적지1초 정지 확인 후 일반 제어를 종료하도록 운영2파일 최소 수정. 고유7개 최종PASS, 공식 합성526주기/ACK1578·79.781098m·자동 최종제동/정리 PASS(여섯 기능 종단검증 아님). 최초 새 검사 tick 중복 ERROR 원본 보존·해당 검사 수정 재확인. 기존359소스 중357동일+신규 운영/설정2개. Controller/센서/DDS/정책/안전기한 및 live10 실제 기능 성공·DEBUG_INCOMPLETE 판정 보존.

현재 포트/프로세스 읽기 전용 조회는 접근 거부, 외부 자원 정상 여부UNKNOWN. 새 Run/실행명령/승인 발급0, CARLA/WSL/UAC 실제 실행0. 기존 명령 재사용 금지. 최신 상세 결과와 다음 필요한 연결은 [통합 준비 기록](results/analysis/2026-11-11-integrated-demo/README.md), 발표 주장 범위는 [발표 근거 목록](results/analysis/2026-11-11-integrated-demo/PRESENTATION_EVIDENCE.md)을 읽는다. 아래 중단 기록과 과거 READY는 작성 당시 이력이며 소급 수정하지 않는다.

---

## 2026-11-11 KST — 기능 개발 중단·실제 성과 확정

**FUNCTIONAL_DEVELOPMENT_PAUSED / F01_FUNCTIONAL_SUCCESS_LIVE10 / M4_INCOMPLETE.**

사용자 지시에 따라 현 개발 단계를 종료한다. 새 명시적 요청 전 기능 추가·정책 변경·최적화·실제시험·반복 검사를 시작하지 않는다. 아래 과거 READY/실행 명령/다음 단계는 당시 이력이며 현재 승인이 아니다.

live-10 `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`: road19 20km/h 접근, 보행자 감속·1초 정지,109631 RESUME/109632 적용·readback·ACK 완료, 이후 보행자 HOLD0,79.750851m 목적지·109985 연속1초 정지 **실제 기능 성공**. 최고22.185067km/h·25이상0. 원본 `DEBUG_INCOMPLETE / formal_pass=false`는 그대로 유지한다.

선택 정책 `pedestrian_one_shot_yield_v1`은 첫 정상 재출발 뒤 새 사람/재진입을 포함한 보행자 전용 정지를 비활성화하는 **단일 횡단 실험**이다. 독립 Depth·freshness·DDS/ACK·readback·Abort·목적지 제동은 유지하지만 일반 보행자 안전성 PASS가 아니다.

종점 이후110023 `STALE_COMMAND_BEFORE_APPLY`와 worker `EXIT_TIMEOUT`/`DDS_CLEANUP_NOT_CONFIRMED`는 각각 **DEFERRED_POST_DESTINATION_CONTROL_ISSUE / DEFERRED_CLEANUP_VERIFICATION_ISSUE**. Actor/World·CARLA·Windows 방화벽/WER 원복은 확인됐고 마지막WSL Running은 누수 확정도 전체 정리 PASS도 아니다. 이번에는 수정하지 않았다.

최신 [상세 인수인계](docs/PROJECT_HANDOFF_2026-11-11.md)와 [보존 색인](results/handoff/2026-11-11-functional-development-paused/README.md)을 먼저 읽는다. 운영359소스/설정·Git index·실측 원본을 유지하며 기존 문서는 아래 원문 그대로 보존한다. 모든 과거 실행 명령은 재사용 금지. 다음 실제시험이 새로 요청되면 당시 worker/DDS/포트/Windows 상태부터 새로 확인한다.

---

## 2026-11-10 F01 live-09 후속 — 최초 안전 재출발 후 보행자 정지 비활성화

**READY_FOR_NEW_USER_SINGLE_TRIAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.** live09 실제Run19b8은 재출발·검출소실 유지·deadline경고 작동 후 H5 접근추정으로 재정지,22.537m/사용자STOP·Windows원복PASS였다. 원본 보존.

명시 pedestrian_one_shot_yield_v1: 최초 위험정지1초·안전확인0.5초/필요시4초소실은 유지하고 최초RESUME 적용→다음frame readback→END ACK 확인 후에만 pedestrian_yield_completed를 해당Run에 고정한다. 이후 신규/재진입 포함 모든 보행자 전용HOLD 비활성. 독립Depth·비보행자 위험·freshness·DDS/ACK/readback·Abort/guard·목적지정지는 유지한다. 제한된 단일횡단 실험이며 일반 보행자 안전성PASS가 아니다.

live09 실제506입력/RGB·Depth1012해시 재처리:118115RESUME/118116 합성완료영수증,118151 target1.85/throttle0.50872/brake0,이후128프레임 추가보행자HOLD0. 반사실적 결과이며 새 물리주행아님. 집중14최종PASS,공식합성526/ACK1578·79.781m/종점1초·정리PASS. P1A/C/D/E진입 영향회귀PASS. 운영357중10변경/347동일+신규2=359,보존ZIP765파일·원본1100·과거ZIP/Git index불변.

새 Run `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`,source359/helper6·PowerShell/관리자경로 해시결속PASS. Codex CARLA/WSL/UAC0. 사용자 새 읽기전용 gate→OBSERVE→UAC Apply/Restore로1회,자동재시도0. 과거 live09명령 재사용금지.

[구현·보존SHA·실측재처리·검사·한계·전체명령](results/analysis/2026-11-10-f01-one-shot-yield/README.md). 아래 과거 기록은 작성 당시 원문으로 보존한다.

---

## 2026-11-10 F01 live-08 후속 — 재출발 유지·실험 주기 경고 모드

**READY_FOR_NEW_USER_SINGLE_TRIAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.** live08 `m4sr-live3-4df0c5bf05ef436787611c32f3439570`는 실제 재출발 확인 후 검출소실 재정지·CYCLE_DEADLINE으로21.86m에서 중단,80m 미완료이며 명령 소진이다. 종료 당시 Windows 독립 원복PASS, WSL 최종Running 구분.

선택4초 정책에 실제 안전확인 통과 가설의 release 유지 추가. 동일 가설 소실만으로4초 대기 재진입하지 않으며 새 위험/접근/미관측/제동 공간 부족은 취소·제동한다. 미재출발4초·정지1초·확인.5초 유지. 명시 F01 debug 승인만 normal_cycle_deadline_mode=diagnostic_only: 정상 총200ms 경고, 응답/명령 나이/ACK200ms·정체2초·Abort200ms·guard50ms·strict 모드 유지.

실제 원본2952프레임 재계산, 경로 침범319프레임 부적절한 출발0. live08 RESUME116634 유지·116656소실부터 마지막116673까지 지속;116674 이후 raw 입력 없음. 공식 합성526주기/ACK1578·79.781m 종점1초·정리PASS, 지연 경고5회. 고유16검사 최종PASS, 운영357중6변경/351동일. 수정전952파일 ZIP 및 실측851·기존 ZIP·Git index 보존. road12 기존4초 정책의 재현 한계는 유지한다.

새 Run `m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e`, source357/helper6 최종 결속·진입 정적 검사PASS, 실제실행0/승인소진0. 사용자 새 OBSERVE/UAC Apply·Restore 및 당시 읽기 전용 gate 후 단일1회. READY는 실제 완주 성공이 아니다.

[변경·보존 SHA·재처리·검사·새 실행 명령](results/analysis/2026-11-10-f01-resume-continuity/README.md). 아래 과거 기록은 작성 당시 원문을 보존한다.

---

## 2026-11-10 F01 live-07 후속 — 경로 위험 재출발·완료 deadline 수정

**READY_FOR_NEW_USER_SINGLE_TRIAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 현재 고신뢰 RGB·Depth 후보가 경로 밖·비접근이면 검출 소실 없이 기존 1초 정지+0.5초 안전 확인 후 재출발한다. 별도 소실4초와 미확인·재진입·Depth 제동은 유지한다. live-07 원본386프레임 재처리에서 110560 RESUME, live-06 116801 유지, live-05 103930 RESUME. 이는 반사실적 제어이며 실제 물리 성공이 아니다.

live-07 epoch386은 194.683ms에 END ACK/readback까지 완료됐지만 SR이 이전 CYCLE deadline을 남겨 8.880ms 뒤 오중단했다. 완료 후 기존 다음 PREPARE2초로 이관하고 재갱신하지 않도록 수정. 정상/Abort0.2초·guard0.05초 유지. 집중24 PASS, 저장2570프레임/측정경로위험258프레임에서 부적절한 출발0, 공식 합성669주기/ACK2007·80m 종점1초·제동/정리 PASS. road12 현4초 정책의 기존 미재현 한계는 유지.

운영357 중3수정/354동일, 수정전758파일 ZIP·live-07 원본1279개·기존ZIP·Git index 보존. 새 미소진 Run `m4sr-live3-4df0c5bf05ef436787611c32f3439570`, source357/helper6 및 사용자 Windows 진입검사 결속 완료. Codex의 CARLA/WSL/UAC 실행0. 사용자의 새 OBSERVE와 Apply/Restore 두 직접 확인 및 당시 읽기전용 gate 후 단일1회만 허용한다. 과거 live-07 명령 재사용 금지.

[결과·정확한 변경·검사·시각 원본·한계·실행 준비](results/analysis/2026-11-10-f01-path-resume-deadline/README.md). 아래 이전 기록은 원문 보존한다.

---

## 2026-11-10 F01 신규 저신뢰 필터 — 다음 road19 시험 준비 완료

**F01_LOW_CONFIDENCE_FILTER_OFFLINE_PASS / READY_FOR_USER_SINGLE_TRIAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 기존 4초 판본을 복원 가능한 ZIP/해시로 보존했다. 선택형 4초 정책에서 confidence<0.5 신규 비연결 후보를 제외하며 기존 사람 이력·연결 위험·Depth 제동은 유지한다. 운영357 중3변경/354동일, Git index·기존 실측 원본 보존.

F01 준비/실행17 Run+정적 관찰 실패2 Run 목록화. 센서 기록8 Run의 정상 요청5,070프레임 재처리(RGB/Depth3,884 + 초기stop-only1,186). 최신4초 판본 대비 live-06의 마지막4프레임만 목표 변경:116791확인→116801RESUME(target0.05m/s,throttle0.02795,brake0). 측정 위험348+초기RISK34프레임 정지 유지. 실제 저신뢰 후보 정체는 독립 라벨이 없어 UNKNOWN이며, road12의 과거 성공을 기존4초 정책이 재현하지 못하는 한계는 보존한다.

집중11+기존안전20=31최종PASS. 공식 합성80m664주기/ACK1992·79.781m/종점1초·최종제동/정리, 반복위험573주기/재출발2회, 저신뢰 물리 장애물 Depth 정지 PASS. 신규 진단 strict JSON/64KB 오류 수정 및 저장3,884프레임 요청/응답 경계 검증 PASS. 합성/재계산은 실제 CARLA/DDS 성공이 아니다.

새 Run `m4sr-live3-fcaec198ed694bc5b524e1975aacc2d6`, source357/helper6 결속·PowerShell/관리자 경로 정적 검사 PASS. 사용자가 새 명령으로 현재 읽기 전용 gate→OBSERVE→UAC Apply/Restore 각각 승인해야 단일1회 실행한다. 자동 실행/승인 게시/소진/재시도0. 현재 Windows 상태는 실행 전 새 gate에서 확인한다.

[최종 결과·원본·전체 목록·새 명령](results/analysis/2026-11-10-f01-low-confidence-filter/README.md). 아래 과거 기록은 원문 그대로 보존한다.

---

## 2026-11-10 F01 4초 소실 선택형 정책 — 합성 종단 PASS / 실제시험 BLOCKED

**EXPERIMENT_IMPLEMENTED_OFFLINE_PASS_ACTUAL_BLOCKED.** 기존 `F01_REACHABLE_REGION_UNBOUNDED_BLOCKED`의 소스·설정·검사·분석·문서·Git index/diff를 내용+SHA-256 ZIP으로 보존·검증한 뒤 수정했다. 보존 ZIP SHA `72a71a92d0a64da63bd059cc04611aa7866f0efa170e4412d96f7cf0559bad68`.

별도 `pedestrian_last_valid_4s_v1` 구현: 마지막 유효 RGB/Depth·시각·confidence·범위·이격·추세를 `LAST_VALID_MEASUREMENT`로 유지, 연속4.0 simulation초 고신뢰 person 부재 + 정적 위치 실험 가정 + 현재 공간·저신뢰 위험 검사 + 기존1초정지/0.5초확인. 새 검출/재진입/센서 오류 시 확인 초기화·기존 제동. GT/NPC 지름길 없음. 기존 PathDeparture 판단 AST·기본 정책 선택 보존. 새 선택은 `config/scenarios/f01_resume_policy_selection.json`의 명시 값이며 현재 기본은 구 정책이다.

live-06 전체464입력 재처리: H6 마지막유효116704, 마지막 고신뢰person116710, 소실시작116711→4초116791→4.5초116801. 새 정책에서 H1~H6 마지막 위치 조건은 통과하나116791의 저신뢰 후보15개 미관측 경로 영역 때문에 HOLD. 실제원본 RESUME 없음. live-05 캐시/원검출1173·road12 raw547 비교도 허가 미충족. 실제로 움직인 새 궤적이 아닌 반사실적 계산이다.

집중 고유9 최종PASS, 공식 합성 정지→4초소실→0.5초확인→재출발→80m목적지1초정지·정리 **664주기/ACK1992**. 별도 재진입·두번째소실/재출발·Depth무효제동573주기PASS. 첫 fixture 선택불일치·소실경계 오류·중단 기록 보존. 현재357운영파일(기존354중3수정/351동일+3신규), 공통 Controller/DDS/codec/SR/안전기한 유지. Git index·미커밋·실측원본 보존. 새 actual Run/명령/승인/CARLA/WSL/UAC0. 실제시험은 BLOCKED이며 기존 소진 명령 재사용 금지.

[보존 ZIP·정책 선택·실제/합성 구분·전체 결과](results/analysis/2026-11-10-f01-last-valid-4s/README.md). 아래 기록은 과거 원문을 보존한다.

---

## 2026-11-10 F01 live-06 소실 대응 — 운영 보완 / 실제시험 BLOCKED

**REACHABLE_MEMORY_PARTIAL / FUNCTIONAL_REGRESSION_NOT_PASSED / BLOCKED / ACTUAL_NOT_RUN_THIS_TASK.** 최근 actual `m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809`는 116604·116684 두 번 재출발 후 H6 소실 HOLD, 목적지 미완료·사용자 STOP으로 종료했다. 원본 최종정리 및 별도 Windows readback PASS(19:03:58 KST), 당시 WSL 최종 Stopped는 미검증이다. 아래 live-06 준비 READY/NOT_RUN은 과거 기록이며 현재 상태가 아니다. 소진 Run 재사용 금지.

H6의 116710 실패는 Depth0이 아니라 세로 지지67.91%<70%(129표본/전경54)이며,116711에는 person0.3485<0.5로 채택되지 않았다. 116704 마지막 유효 lateral8.726–10.685m·이격7.226m는 보존한다. 배경 소화전 오검출 가능성은 추론이며 실제 신원/가림 원인은 UNKNOWN. 운영2파일에 마지막 유효 근거 유지·조건부 도달 가능 영역·구체적 지지 실패 진단을 추가했다. 익명 후보 이동 상한은 미입증이라 운영 기본은 unbounded/HOLD. 전방 Depth 거리만으로 횡방향 소실 공간을 CLEAR로 인증하지 않는다.

live-06 원본464/928해시 재처리에서 116603까지 명령 동일, 이후 H5부터 차단되어 새 release없음. live-05 전체1173요청+raw66프레임 및 road12 저장투영547요청 비교에서도 재출발 기능 미충족. 고유7 집중 최종PASS(초기 fixture1FAIL 보존·해당1개 수정 재검증), 공식 합성 소실 제동/Controller/apply-readback 각238·최종제동/정리PASS. 이는 소실 해제→80m 완주PASS가 아니다. Python import/compile·PS정적구문·구 manifest 거부 확인. 현재 Windows 외부 상태 조회/새 Run/실행 명령/CARLA/WSL/UAC0. 시작354소스 중352동일·Git index/기존 미커밋/성공실패원본 보존.

[확인된 원인·변경·회귀 한계·검사·인계](results/analysis/2026-11-10-f01-reachable-memory/README.md). 현재 소스는 미완성 수정판이다. 안전 근거와 기능 회귀 해결 전 READY 선언·실제시험 준비/자동 실행 금지. 아래 과거 원문은 보존한다.

---

## 2026-11-10 F01 road19 소실 후보 위험 관리 — 새 단일시험 준비

**ROAD19_SINGLE_TRIAL_PREPARATION_READY / ACTUAL_NOT_RUN / M4_INCOMPLETE.** live-05의 입력103841부터 H5 소실로 무기한 HOLD가 발생한 원인을 확인했다. 마지막 경로 밖 측정과 현재 Depth 공간 증명을 분리해 해소하며, 위험/미확인 소실은 HOLD한다. 운영3파일 수정/351개 보존, live-05 전체1173입력 재처리103851 해제, 집중7PASS·공식 합성494/ACK1482·목적지1초/정리PASS. road12 과거 성공은 보존하되 새 정책에서 미확인 소실로 재출발 미재현이라는 한계를 유지한다. 새 Run `m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809` / `f01-road19-live-06`, source354/helper6 결속. 실제 실행/OBSERVE 게시/claim/UAC0. live-05 Windows 원복은 recovery-01 기록으로18:11:56 KST PASS 확인; 다음 명령에서 현재 상태를 새로 조회한다. [원인·후보별 근거·검증·전체 명령](results/analysis/2026-11-10-f01-lost-candidate/README.md). 아래는 과거 시점 기록이며 예전 명령 재사용 금지.

---

## 2026-11-10 F01 road19 Restore-only recovery pending

Actual Run `m4sr-live3-69adc78ee1a344d9901827464ec681fa`: driving/stop exercised, restart/destination incomplete; CARLA/World cleanup verified, Windows Restore UAC not completed. New user-authorized restore-only entry prepared, not executed by Codex because mandatory CIM process query was denied. No driving retry or new trial. [Recovery command and verification](results/analysis/2026-10-12-m4-system-integration/f01-road19-live-05/recovery-01/README.md). Previous records below are historical.

---

## 2026-11-10 F01 road19 — OBSERVE 오입력 후 새 진입

**NEW_SINGLE_TRIAL_PREPARATION_READY / ACTUAL_NOT_RUN.** 이전0bbb328…은 읽기 전용 검사 후 승인 발행 전 중단, 실제 실행 없음. 새 Run `m4sr-live3-69adc78ee1a344d9901827464ec681fa` / `f01-road19-live-05` 준비. 운영354동일·helper6/PS9/관리자 경로 결속PASS, 전체 기능 재검사0. 승인공개/claim/실제자원0, 사용자 새 OBSERVE와 UAC 확인 필요. 이전 기록20파일/Git index 보존. [새 명령·근거](results/analysis/2026-11-10-f01-path-risk-reentry/README.md). 아래는 당시 기록이며 이전 진입 명령을 재사용하지 않는다.

---

## 2026-11-10 F01 road19 경로 위험 재출발 — 새 단일시험 준비

**F01_PATH_RISK_OFFLINE_PASS / NEW_SINGLE_TRIAL_PREPARATION_READY / ACTUAL_NOT_RUN.** 최신 실제48f735…의 복수 person veto를 후보별 RGB/Depth 경로 오차 범위·연속 비접근 확인으로 교체했다. 운영2변경/352동일,0.5초 확인/1초 정지·미확인/소실 HOLD·재진입 정지 유지. road19 실제554입력 재처리는116839에서 해제; road12는 미확인 추가 후보에 재정지하므로 수정판 전체 성공 주장은 하지 않는다. 집중6PASS·공식 합성490/ACK1470·목적지1초/정리, PS진입·354source/helper6 결속PASS. 새 Run `m4sr-live3-0bbb32806c3544c499a38521fc2d43ed` / `f01-road19-live-04`. 실제 자원 실행·승인공개·claim0, 현재Windows조회는 사용자 OBSERVE 이전 gate. 기존 원본/Git index 보존. [변경·실제 재처리·한계·전체 실행 명령](results/analysis/2026-11-10-f01-path-risk/README.md).

직전 road19 Run `m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e`는 이미 실행·소진됐으며 다시 실행하지 않는다. 아래는 당시 기록 그대로다.

---

## 2026-11-10 F01 road19 — UAC 취소 후 새 단일시험 준비

**NEW_SINGLE_TRIAL_PREPARATION_READY / ACTUAL_NOT_RUN.** 이전 Run `m4sr-live3-12dcf6ae6f864246b0584a21c967a485`은 UAC 취소·관리자 자식 미시작으로 CARLA/주행 미진입, 소진·보존. 사용자의 새 요청으로 `m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e` / `f01-road19-live-03` 준비 완료. 운영354개 동일·helper6새결속·로컬 import/hash·PS9구문/승인형태·admin 허용경로 PASS. 전체 종단검사 반복0·현재 OS 새조회0·승인공개/claim/실제자원0. 사용자 OBSERVE 전 새 현재상태 검사와 이후 UAC Apply/Restore 필수, 최대60sim초·자동재시도0. 기존 원본/Git index 보존. [새 명령·결속·취소 근거](results/analysis/2026-11-10-f01-road19-reentry/README.md).

아래는 당시 작성 원문이며 이전 Run의 READY 표시는 현재 재사용 허가가 아니다.

---

## 2026-11-10 F01 road19 20km/h 단일시험 준비 완료

**F01_ROAD19_SINGLE_TRIAL_PREPARATION_READY / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 마지막 실제 F01 완성353소스 기준, road19/−1 s3→83·횡단44m 적용: 기존7수정/346동일·route1신규. 실제 저장차체1,288점·횡단504점, 저장 stop-waypoint 476 반대차로 결속 및 새 실제 진입 재확인 gate. 도색선/연속가시성 UNKNOWN 유지. 보행자 생성 heading 수정. 기존 sensor/Controller/DDS/SR 단일tick·.2/.2/.05·정지1초/안전확인.5초·재출발/목적지·spectator/Q 유지.

고유 Python6·PS21 최종PASS, 최종PS9구문·354source/6helper·한글 admin 경로 PASS. 최종 운영경로563/ACK1689(합성 입력·실제 DDS/렌더링/물리 PASS 아님). Run `m4sr-live3-12dcf6ae6f864246b0584a21c967a485`: `f01-road19-live-02`, 승인 미공개/claim0/실제자원0. live-01 미사용 초안 SUPERSEDED. 사용자 OBSERVE 전 최신 Windows 읽기 조회 실패 시 중단; WSL import는 OBSERVE 후/UAC 전 gate. 정적 관찰 두 크래시 원본·World 복원NOT_VERIFIED 보존. 기존 Run/승인 재사용·자동재시도·road0대체0, Git index/과거 원본 동일.

[변경·검증·UNKNOWN·최종 사용자 전체 명령](results/analysis/2026-11-10-f01-road19/README.md). 아래 과거 본문은 그대로 보존한다.

---

## 2026-11-10 F01 정적 관찰 크래시 기록 및 다음 관찰 전용 복구

**OBSERVATION_CRASHED / OFFLINE_RECOVERY_READY / NEW_ACTUAL_NOT_RUN / ROAD_NOT_SELECTED.** 소진 Run f01-env-77a31757f56a42098fc8c9ca10d12ff0은 Town02 접속 뒤 첫 정적 카메라 구간에서 PID24232 RenderThread1 null-address 접근 위반, 서버exit3. 완성 관찰0/7, sensor/World/spectator 원복 CLEANUP_NOT_VERIFIED. crash 원본 파일시각04:46:15.268UTC와5초 callback 대기를 대조하면 native crash 기록이 timeout보다 먼저이며 정확한 callback UTC/근본 함수는 UNKNOWN. 부모 종료 후 worker결과 작성은 확인되나 현재 PID/포트/EventLog 조회는 권한 거부로 잔존 여부 UNKNOWN, 우회/종료0.

새 관찰 전용 Run `f01-env-0f01c7e876b44fee93fbe0653f73798e`는 RGB 단계 확인 후 Depth, 최대2카메라, snapshot별 지연callback 결속, 첫 예외 보존, 단독tick, 서버 사망 뒤 RPC복원 중단 및 정확한 새 child handle 유한 종료를 연결했다. Python10+PS9 고유19개 오프라인PASS, 운영353·Git index·과거 원본 보존. native 렌더 문제 실제해결/도로시야PASS 아님. 별도 사용자 OBSERVE 승인·현재 필수조회 후 단일 관찰1회만 가능; CARLA/SR/DDS/WSL/UAC 자동실행0. [변경·시간순 근거·검사·새 명령](results/analysis/2026-11-10-f01-road-observe-02/README.md).

아래는 작성 당시 원문으로 보존한다.

---

## 2026-11-10 F01 도로 환경 관찰 — 사용자 PowerShell 인계 준비

**MANUAL_STATIC_OBSERVATION_READY / ACTUAL_NOT_RUN / ROAD_NOT_SELECTED.** 새 관찰 전용 Run `f01-env-77a31757f56a42098fc8c9ca10d12ff0`. 기존 start_m1_town02 M4Town02 Launcher와 포트/디스크/소유권 검사 재사용, 사용자 Windows PowerShell에서 OBSERVE 후 CARLA 최대1회·재시도0·두 도로 합계7위치 이하 RGB/Depth 관찰. 차량/보행자/SR/DDS/WSL0, UAC/방화벽/WER변경0. Depth/F01/Controller/운영353파일·Git index 그대로다. 별도 helper의 실제콜백/운영Depth분석/가상Ego표시/거부픽셀좌표/원본·비교HTML/센서·World·spectator원복과 소유서버정상종료를 연결했다. Python8+PS6 집중 오프라인PASS이며 실제 Windows/센서/도로 시야PASS가 아니다. Codex의 거부된 포트조회 반복0·실제자원0, execution/claim 미생성. [명령·범위·원복·한계](results/analysis/2026-11-10-f01-road-observe-01/README.md). 실제 도로 관찰 후 선택/경로변경/새 주행시험은 별도 후속 단계이며 자동 진행하지 않는다.

아래는 작성 당시 원문으로 보존한다.

---

## 2026-11-10 13:08 KST F01 도로 환경 관찰 승인 후 필수 조회 차단

**ENVIRONMENT_OBSERVATION_PREFLIGHT_BLOCKED / CARLA_NOT_STARTED.** 환경 관찰은 사용자 승인됐으나 필수 `GetActiveTcpListeners()` 조회1회가 ACCESS_DENIED/exit1로 실패했다. 현 도구 sandbox_approval=false, 권한 상승 요청/우회/재시도0. CARLA/API/센서/WSL/DDS/UAC/주행0, 운영 소스·Git index 보존. road19 실제 RGB/Depth·주변 환경 미확인, 도로 변경/새 시험 준비 미완료. [차단 기록](results/analysis/2026-11-10-f01-road-selection/README.md). 아래 승인 전 기록은 보존한다.

---

## 2026-11-10 F01 도로 변경 후보 — 실제 환경 관찰 승인 대기

**SAVED_MAP_GEOMETRY_PASS / ROAD_NOT_SELECTED / NEW_RUN_NOT_PREPARED.** 최신 실제 Run `8a7b66a86d6840f3a3cdcbf98d222361`에서 정지·재출발은 관찰됐으나 progress50.320m/잔여29.680m/Depth2m로 목적지 미도달, 정상547/readback547·Q 종료/Windows 원복 PASS, WSL Running 별도다. 이전 준비 기록을 실제 목적지 성공으로 승격하지 않는다.

도로만 변경하라는 새 지시로 저장 Town02를 오프라인 조사했다. 우선 관찰 후보 road19/lane−1 s3→83 약80m, 횡단s47/진행44m. 양방향 road19와 거의 직선 road0의 지도 차체·횡단 구획·기존20km/h 제동 모델 확인 완료. 그러나 후보의 실제 수목/바위/가로등 및 Depth 시야가 미확인이다. 지도상의 보도/직선을 센서 CLEAR로 바꾸지 않는다. F01/Depth/Controller/DDS/운영353파일·Git index 보존, 전체 회귀0·실행 자원0. 다음은 별도 승인된 CARLA 환경 관찰이며, 현재 도로 선택/운영 배치 변경/새 주행 Run/명령 발행은 보류한다. [좌표·검사·관찰 승인 범위](results/analysis/2026-11-10-f01-road-selection/README.md).

아래는 작성 당시 원문으로 보존한다.

---

## 2026-11-10 F01 실제 재출발 성공 보존 / 목적지 전 공간 차단 수정

**ROUTE_SPACE_FOCUSED_OFFLINE_PASS / NEW_VIEW_ACTUAL_NOT_VERIFIED / MANUAL_ENTRY_READY / M4_INCOMPLETE.** 실제 Run `m4sr-live3-6075b106a94e44338b65035ed2f03dae`는 센서19.92/GT19.47km/h 신규 위험, 실제 감속·1초정지·CLEARANCE_CONFIRM·물리 재출발·보행자11.473m 횡단을 확인했다. 정상/readback583회, Ego47.128m에서 Depth2m로 다시 정지해 목적지32.872m 미달. Q 종료·마지막 제동 일치, Actor/World/core/서버 정리와 Windows RESTORED_READBACK_PASS. WSL Running은 별도 상태, 정식 PASS/M4완료 아님. 이 Run/명령/승인은 소진됐다.

요청한 실제7프레임을 원본 Depth로 재현했다. 고정 횡단 영역/좌표 변환 때문에 horizon이 남은 것이 아니다. Ego 기준2.65~37.45m 탐색은 이미 이동한다. 실제 Depth의 높은 반사면(후반부 CARLA world x약83m,z약2.72m; RGB 수목 위치와 일치)이 높이4m 카메라에서 전방 체적을 가렸고, 고정 상단2.25m 검사가 실제 Ego 높이와 결속되지 않았다. 고정 세계 표면에 접근한 수치적 경향을 고정 검증 영역 버그로 오인하지 않는다.

운영3파일만 수정: clearance 생산기는 실제 자기 bbox를 현재 측정 바닥에 대조한 높이+.20m 여유로 검증 체적을 구성한다. 폭±1.5m·시작2.65m·길이35m·표본간격·.02m Depth여유·바닥/전체체적 검사와 보행자 몸전체 이탈/정지/재출발 정책은 유지한다. 새 실장은 기존 Depth1개를 [2.35,0,2.4]m/pitch−40°/FOV135°/960×720으로 조정한다. 낮은 시점에서도 첫 통로행과 전폭이 보여야 하므로 근거리 시야를 함께 검증했다. RGB/Radar/Controller/센서수/단일SR tick·.2/.2/.05·2m감독은 그대로다. Ego 기준/월드 기준 탐색 시작·끝점, 행별 판정, 최초 거부 표본을 운영 로그에 추가했다.

동일 실제 입력의 체적 수정 결과:116648 가시거리2.0→2.8m일 뿐 가림은 남는다. 새 시점의 관측값을 과거 영상에 합성해 실제 결과로 표시하지 않는다. 기존 위험·몸체 이탈 경계5개 원본에서는 body/reason 결과 동일. strict codec→기존 단일core/Controller 상태를 실제 요청 순서로 재구성해 제약 변화를 기록했다. 집중 고유3개 최종 PASS, 초기2실패 원본 보존(낮은 시점의 측면FOV 결손, 장애물 위치 대비 검사 기대값 오류). 변경 시점·차체 가림·세계 고정 높은 가림 모델을 넣은 공식 생성/콜백/독립 peer/core/Controller/apply/readback/ACK 종단은 각563회·ACK1689, 위험정지→센서해제→재출발→목적지1초정지→Q 최종제동·소유 센서/core 정리 PASS. 외부 센서/물리/Bus는 합성이며 실제 새시점/DDS/물리 주행 PASS가 아니다. 기존24개 전체나 이전 실제시험을 반복하지 않았다.

운영353중350동일·3수정, Git index/기존 원본 보존. 새 Run `m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361` source353/helper6, 미게시 승인초안·사용자명령 준비. Town02 road12 약80m/Ego1·walker1/monitor없음/목표20·25주의/60sim초/추적화면/Q·UAC 원복 유지. 현재 Windows 상태는 사용자 명령의 첫 읽기전용 gate에서 새로 조회하며 이 작업에서 WSL/UAC/CARLA/DDS 실행0. 새시점의 실제 가림·인지·목적지까지 물리 주행은 다음 단일 관찰에서 검증해야 한다. [근거·변경 전후·새 명령](results/analysis/2026-11-10-f01-route-space/README.md). 아래 과거 기록은 작성 당시 원문으로 보존한다.

---

## 2026-11-10 F01 실제 출발 차단 수정 / 새 단일 관찰시험 인계

**OBSERVATION_RECOVERY_FOCUSED_OFFLINE_PASS / MANUAL_ENTRY_READY / NEW_ACTUAL_NOT_RUN / M4_INCOMPLETE.** 실제 Run `b72c88deedc7499380155eba410cb7c2`는 관리자 Apply·세션·Restore exit0, 정상 요청/readback563회였지만 Ego·walker 이동0m였다. Q 종료·최종제동 readback·코어/센서/Actor/World/서버 정리 및 Windows RESTORED_READBACK_PASS, WSL 최종 Running은 별도 상태로 보존한다. 아래 과거 실행 전 문구를 실제 성공으로 소급 수정하지 않는다.

frame114203~114209의 원시 person 제안은73/72/75/66/81/78/77개지만 .5 몸체 분류 기준 유효 후보는0개, 기존 conflict 전달 객체는1~2개·overflow=false였다. clearance 생산기가 .05 수집 후보 전체를32와 비교해 PERSON_CAPACITY_UNKNOWN을 만들었다. 과거33/32 wire 오류와 다르다. 이 reason은 당시 fault latch가 아니었고114208까지 APPROACH였다. 초기 target0의 직접 원인은 Depth 연속 가시구간0m이며114209의 confidence .106 후보+Radar 위험 판단에서 HOLD로 전환했다. 독립 객체 수나 실제 보행자 오인 여부는 확정하지 않는다.

실제 Depth 보정/결속은 유효했지만 첫 통로행이 Ego 보닛에 가렸다. 저장 원본19프레임 재처리에서도0m를 유지하며 자유공간으로 바꾸지 않았다. 새 선택형 resume20에만 기존 .5 몸체 confidence를 위험/이탈에 공통 적용하고 정확히 같은 bbox만 중복 제거한다. 애매한 후보는 UNKNOWN, 유효 독립 후보>32는 명시 CAPACITY_STOP이다. Depth를 Ego 앞끝 밖 [2.54,0,4]m/pitch−40°/FOV120°로 이동해 자기 차체 가림을 피한다. RGB/Radar·기존 영구정지 F01·Controller·기한은 그대로다. 신규 실장 실제 가시성은 다음 실행에서 확인해야 한다.

집중 고유8개 최종 PASS. 실제19프레임 old/new 생산기·strict codec·원격 코어/Controller 비교,32/33/100개·정확 중복·소실/가림/재진입·결속 오류를 확인했다. 변경한 Depth 실장+보수적 전체 차체 가림 모델+실제73개 잡음 후보를 추가한 운영 종단은 정상/Controller/apply/readback 각563·ACK1689, 접근→위험→1초정지→몸 전체 이탈/연속 공간확인→재출발→79.780m/목적지 정지→Q 종료제동·코어/센서 정리 PASS. 외부 물리/영상·Bus는 합성이며 실제 CARLA/DDS/Windows 원복 검증이 아니다. 기존24개 전체검사/과거563결과를 반복 또는 복사하지 않았다. 최초 검사 fixture/실장 실패 원본은 보존했다.

운영353개 중5개 변경/348개 동일, 검사1개 신규, Git index 보존. 새 Run `m4sr-live3-6075b106a94e44338b65035ed2f03dae` source353/helper6, 미게시 단일사용 승인 초안·명령 준비 완료. Town02 road12 약80m/Ego1·walker1/monitor없음/목표20·25주의/단방향 횡단/60simulation초/추적화면/Q·UAC 원복 유지. 초기 접근은 fresh RGB/Radar/Depth 결속·보정과 실제 연속 전방 가시거리/제동거리 제한으로만 허용한다. 위험 이후에는 기존1초정지+몸전체 이탈+0.5초 연속 공간근거가 필요하며 소실은 해제 근거가 아니다. 새 실제 고속 인식/물리정지/재출발은 ACTUAL_NOT_VERIFIED. [근거·수정·새 명령](results/analysis/2026-11-10-f01-observation-fix/README.md). 사용자 OBSERVE/UAC 전 실제 실행0·자동재시도0.

---

## 2026-11-10 F01 관리자 로깅 충돌 수정·새 수동 실행 인계

**ADMIN_STREAM_FIX_FOCUSED_PASS / MANUAL_ENTRY_CONDITIONAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 직전 Run `m4sr-live3-97d74f453bc44d30b6d0b000b1060309`은 08:41:42 KST 관리자 로거의 동일 파일 다중 리디렉션으로 `System.IO.IOException / FileOpenFailure`가 발생했다. `invoke_m4_diagnostics_logged.ps1` 구 line82, SOURCE_APPROVAL_BINDING, MutationStarted=false, 설정 본체 호출 전이다. 이전 작업에서 추가한 로거 결함이며 26개 검사가 실제 리디렉션 호출을 빠뜨렸다. 원본과 소진 상태를 보존한다. 08:15의 더 이전 Run `3db628...` 최초 예외는 여전히 UNKNOWN이다.

운영 수정은 로거1파일뿐이다. 스트림을 한 번 병합하여 순차 기록하고 실제 ErrorRecord/최초 예외/exit/finally를 보존한다. 새 `tests/check_f01_admin_streams.ps1`로 옛 오류 실제 재현, 수정 후 6스트림, terminating/continuing 오류, exit7, 로그 쓰기 실패와 정리 등 고유6개 PASS. focused-01의 검사 변수 scope 충돌 실패도 보존하고 검사만 고쳐 focused-02에서 통과했다. Windows/UAC 대역 실행이 아니라 실제 PowerShell 스크립트 스트림 경계이며 대상 스크립트 내용만 무해한 fixture이다. 실제 관리자 설정 적용 성공으로 승격하지 않는다. F01 24검사/563주기/ACK1689는 기존 합성 근거 재사용, 재실행0. 운영353 중352동일, Git index 유지.

사용자 실행 중 저장된 08:41:04 KST Windows 조회: 마지막 부팅08:00:17, PID22784=Notion 네트워크 프로세스/생성08:09:53, 조회 당시2000–2002연결 없음. 방화벽 양Store 기준 일치/WER없음. 부팅은 두 Apply 실패보다 앞서지만 재부팅 인과는 입증되지 않았다. 연결이 재부팅을 넘어 유지됐다는 해석은 하지 않는다. 이번 실패 뒤 firewall unchanged/WER없음/holder exit0, 배포판 Running을 별도 기록한다. Restore 미호출이며 원복 PASS로 표기하지 않는다.

새 Run `m4sr-live3-b72c88deedc7499380155eba410cb7c2` source353/helper6, 승인 초안만 생성/OBSERVE 미게시/실제 실행0. `f01-resume20-live-04/observe-once.ps1`에서 현재 Windows 재조회→OBSERVE→공식 Launcher/UAC Apply→60sim초 관찰·Q 종료→소유 자원 정리/UAC Restore·독립 readback/평가를 기존 경로로 수행한다. Ego1/walker1/monitor없음, Town02 약80m/목표20/25주의/센서 위험정지·이탈확인 재출발·목적지/추적화면 불변. 모든 gate가 통과해야 실제 진입하며 실제20 주행 성공은 미검증이다. [상세·새 명령](results/analysis/2026-11-10-f01-admin-stream-fix/README.md). 아래 과거 기록을 보존한다.

---

## 2026-11-10 F01 관리자 Apply 최소 복구 — 새 사용자 실행 조건부 준비

**ADMIN_RECOVERY_FOCUSED_PASS / MANUAL_ENTRY_CONDITIONAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.** F01 운영 기능/Controller/목표20·기존24검사/합성563·ACK1689는 보존하고 재실행하지 않았다. 기존 운영2파일(`prepare_m4_diagnostics.ps1`, `m4_live3_delivery.py`)과 신규 관리자 기록 wrapper1개만 변경했다. 관리자 첫 ErrorRecord/InnerException/파일·줄·단계/변경 시작 여부/stdout·stderr·exit를 설정 백업 생성 전부터 기록한다. 로그 실패는 기존 원복 finally를 방해하지 않는다. remote-port-only/명시 Closed와 로컬 Listen·Bound·활성/불명확 바인딩을 구분하고 후자는 계속 차단한다. 기존 CARLA 소유권/포트/방화벽/원복 보호 유지, kill·우회0.

직접 영향26사례 PASS(포트·기록15/기존 부분적용 rollback5/delivery1/읽기전용 진입gate5). 기존350운영소스 동일·Git index 보존. 실패 `3db628...`의 관리자 최초 예외는 여전히 UNKNOWN. 사용자가 개발 중 PC 재부팅을 보고했으나 현재 CIM 조회는 Boot/PID22784/TCP/UDP/IP/방화벽에서 접근 거부됐다. WER 키 없음만 확인했으며 우회/반복하지 않았다. 실패 당시 주소/라우팅 일치와 현재 상태를 혼동하지 않는다. 재부팅 인과·현재 PID 정체/생성 시각은 UNKNOWN이다.

새 Run **`m4sr-live3-97d74f453bc44d30b6d0b000b1060309`**, source353/helper6, OBSERVE 미게시/실행0. 사용자 명령: `results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-03/POWERSHELL_COMMAND.txt`. 먼저 사용자 일반 PowerShell에서 부팅/PID 생성시각·포트·IP·방화벽/WER를 읽기 전용 수집하고 오류/불일치면 OBSERVE·WSL·UAC 전에 중단한다. 통과해야 OBSERVE/UAC 및 기존 단일시험1회·60sim초/Q·종료·원복으로 이어진다. 현재 Windows 환경과 실제 주행 성공을 미리 PASS로 보지 않는다. 과거 Run/승인 재사용 금지. [수정·검사·잔여 UNKNOWN·새 실행 인계](results/analysis/2026-11-10-f01-admin-recovery/README.md). 아래 과거 원문은 보존한다.

---

## 2026-11-10 08:15 KST F01 목표20 — 관리자 Apply 실패, 주행 미진입

**F01_RESUME20_ADMIN_APPLY_BLOCKED / DRIVING_NOT_RUN / RUN_CLOSED_NO_RETRY / M4_INCOMPLETE.** 사용자 실행 Run `m4sr-live3-3db62883c45648fe85a06abddd62f009`은 OBSERVE 게시·WSL holder/계획·UAC 자식 시작 후 Apply exit1로 종료됐다. `DIAGNOSTICS_APPLY_FAILED`, SessionExit=null; 공식 주행 세션 호출 전이며 runtime 결과가 없다. 아래 준비 당시 미사용/실행가능 문구는 과거 상태다. 이 Run과 명령은 다시 실행하지 않는다.

관리자 PID25872는 시작/exit1이 기록됐으나 최초 예외/stderr가 저장되지 않아 정확한 원인은 UNKNOWN이다. diagnostics-settings 디렉터리/백업이 없고 Restore도 호출되지 않았다. 방화벽 전후 파일 바이트 동일/WER 키 없음은 확인되지만 RESTORED_READBACK_PASS로 바꾸지 않는다. holder exit0/종료 확인과 최종 배포판 Running은 별개다.

종료 기록의 PID22784 local2000 관련2행은 포트2000~2002의 임의 TCP 연결 필터 결과이며 CARLA 소유로 확인된 항목이 아니다. 실제 CARLA 프로세스 목록은 비어 있다. 관리자 Assert-NoCarla가 이러한 연결을 차단하는 코드이므로 원인 후보지만, 실패 시점 예외/연결 스냅샷이 없어 확정하지 않는다. 임의 프로세스 종료·포트 검사 우회·UAC 재실행·새 Run 생성·주행 코드 수정·검사 재실행은 하지 않았다.

최소 후속 범위는 관리자 초기 예외 및 포트의 protocol/state/주소/소유자 기록 결손 보완이다. 기존 합성563/ACK1689와24검사 PASS는 유지하며 실제20km/h 인식/정지/재출발/목적지 성공으로 승격하지 않는다. 근거: `results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-02/actual-assessment.json` 및 같은 폴더 `prepare-attempt-01/` 원본.

---

## 2026-11-10 F01 목표20 · 단일 Ego · 센서 확인 재출발/목적지 — 새 수동 실행 준비

**F01_RESUME20_OFFLINE_CONNECTED / MANUAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 새 선택 `remote_pedestrian_resume20_v1`/`pedestrian_observed_resume_v1`/`autonomy.scenario.pedestrian_resume.v1`. Town02 road12/lane-1, 저장 s47~127 약80m: CARLA 출발(134.501373,105.448074), 횡단(90.501383,105.418144), 목적지(54.501392,105.393661). Ego1/walker1, monitor/배경 교통 없음. 기존 Launcher/SR/단일 World tick/원격 core/Controller/최종 적용 권한을 유지한다.

목표20km/h·25km/h 주의 기록, 횡단거리30~34m/속도4.5~6.944m/s/TTC4~7.6초에서 SR NPC가 lateral -3.5→+8.0m로 한 번 건넌다. RGB/Radar 위험 정지 후 센서 속도 정지1초, RGB 전체 box+Depth 몸체 범위의 반대편 이탈 및 현재 전방 공간을 .5초 연속 확인해야 재출발한다. 기존 packed Depth 생산 경로를 최소 재사용하며 GT/NPC 종료/관측 소실로 재출발을 허가하지 않는다. .2초 정상/.2초 Abort/.05초 guard·기존 Controller·옛 영구정지 F01은 보존한다. 다른 정지원인은 남고 재진입은 다시 정지한다. 같은 route progress로 목적지 정지까지 연결했다.

고유 **Python15+PowerShell9=24 최종 PASS**. 공식 factory/callback/관측→strict 독립 peer/core→단일 Controller→SR apply/readback/END ACK→위험 정지/이탈 확인/재출발/목적지→Q 종료/정리 **각563·ACK1689**. 합성 위험 속도20.064km/h, 최고20.844km/h, 진행79.780m/종점앞.220m·1초 정지, walker11.400m. 외부 World/센서 renderer/검출 backend/운동/Bus/시계는 대역이므로 실제 고속 인식·물리·DDS PASS가 아니다. 소실/모호/가림/Depth 무효/재진입/혼합·stale·중복/용량/DDS 오류/readback/상태 소유자 차단 및 옛 F01 27/ACK81·P1A/P1E 첫 요청·초기 준비·코어 종료 영향 회귀 PASS. 최종 콘솔 대조에서18m에 고정되는 투영 결함을 수정하고3개 직접 영향 검사를 재확인했다. 원본/초기 실패와 미게시 초안을 보존했다.

새 Run **`m4sr-live3-3db62883c45648fe85a06abddd62f009`**, source352/helper6, OBSERVE 미게시/claim/실행0. 사용자 실행 명령: `results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-02/POWERSHELL_COMMAND.txt`. 기존 일반 PowerShell→OBSERVE→필수 gate/UAC Apply→최대1회 실행→Q(콘솔 포커스)/60sim초→제동·정리/UAC Restore/독립 readback·평가기. Ego 뒤 추적 spectator5Hz, 인지 센서와 분리. 60sim초/1201요청·기존22GiB reserve. 무효 제어는 제동, 성능 위반은 기록/관찰 지속. 실제 외부 점유는 차량 생성 전 검사하며 무관 Actor/배포판을 제거하지 않는다. 실제센서/제동/기한/재출발/원복은 ACTUAL_NOT_VERIFIED다.

기존 운영21+기존 검사1 수정, 신규 운영/config5+검사3. 기준584개 중562개 동일, Git index/기존 미커밋/과거 원본 보존. 실제 CARLA/WSL/DDS/UAC 실행·Git 변경0. 미게시 준비 `f01-resume20-live-01`은 투영 보완 전 초안으로 SUPERSEDED이며 실행하지 않는다. [상세 범위·정확한 변경 목록·검사 원본·모델 한계·실행 인계](results/analysis/2026-11-10-f01-resume20/README.md). 전체 M4/실제20 F01 미완료, 이번 준비에서 종료한다.

### 이전 F01 실제 관찰 결과 추가 — 과거 준비 문구와 구분

Run `m4sr-live3-4e95b6f8bbf14540a2753572652e1789`의 저장 실제 결과는 **DEBUG_OBSERVATION_COMPLETED / F01_FUNCTIONAL_OBSERVED**, 정식 PASS 아님. Ego 약3.672m·walker 약6.086m, 신규 위험→물리 감속/1초 정지→소실 후 유지, 정상/Controller/apply/readback1171·ACK3513. 자동 재출발·완전 단방향 횡단·20km/h 성공 근거는 아니다. 소유 리소스/World/Windows 원복과 배포판 전체 상태는 기존 원본에서 별도 판정한다. 아래 준비 당시 ACTUAL_NOT_RUN 기록은 소급 변경하지 않는다. P1A20의 정속 유지 미달 및 기존 실패/보류 원본도 그대로 유지한다.

---

## 2026-11-10 F01 관측·전진·코어 종료 복구 / 새 사용자 단일시험 준비

**F01_RECOVERY_OFFLINE_PASS / MANUAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 실패 Run 29c992c...의33person 중 Radar 위치근거3개/5점만 존재했다. F01 factory에서 위치근거 없는 후보를 UNKNOWN 진단에 보존하고 표면 wire를 정규화한다.32상한 유지·임의32절삭0, 초과는 명시 capacity UNKNOWN/영구정지·독립 proof 검증·실제위험 성공과 구분. 최초15요청 target4/brake0/throttle>0/readback 일치, 앞13 readback gear0·마지막2 gear1/실제속도증가 후.75sim초에 패킷 오류. Controller/가속/기어 튜닝0.

제동 readback 뒤 기존 peer/worker STOP LF로 core를 즉시 닫고 SR 관찰만 계속한다. stdin buffered daemon을 owner loop의 nonblocking pipe poll로 바꾸어 후속 Python fatal exit 경로를 제거했다. 정상/Abort.2·guard.05·기존 소유권 유지. bbox .2415m는 접촉 실패로 단정하지 않고 최초/상태변화/누적 진단으로 기록한다. 콘솔에 진행거리·NPC·base/final·적용/readback 원인 추가.

고유 **Python11+PS9=20 최종PASS**. 저장 검출/명령 재현과 실제 운영 생성·콜백·codec·독립peer/core·Controller·SR적용/readback/ACK·NPC트리거/기존SR횡단·F01위험/1초정지/소실유지·정리: **각176·ACK528**, NPC6m·Ego대역5.295m. 실제 명령으로 외부 물리 대역을 구동했고 실제 CARLA/GPU/DDS PASS는 아니다.32/33/100·동일box중복·오류후60sim초관찰/core종료·native pipe 종료·spectator/Q검사, 기존F0127·F01+P1E38·P1A/P1E첫요청·5종오류 영향회귀PASS. 초기 연결/fixture 실패 원본 보존.

새 Run `m4sr-live3-4e95b6f8bbf14540a2753572652e1789`, source347/helper6·새 미게시 승인 초안 결속. 사용자 명령 `results/analysis/2026-10-12-m4-system-integration/f01-debug-live-02/POWERSHELL_COMMAND.txt`; OBSERVE/UAC 후 기존 Launcher1회. observation_ready=false·claim/실제실행0, 기존 Run 재사용/자동재시도0. 운영9파일 최소수정/338동일·Git index와 기존 미커밋/실패 원본 보존. 실제 인식/물리/DDS/창/UAC/WSL 원복은 새 실제시험에서 확인하며 M4 미완료. [원인·수정·검증·실행범위](results/analysis/2026-11-10-f01-recovery/README.md). 아래 과거 기록은 당시 원문으로 보존한다.

---

## 2026-11-09 F01 비종료 관찰 디버그 — 새 단일 실행 준비

**F01_DIAGNOSTIC_OBSERVE_OFFLINE_PASS / MANUAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 최신 사용자/첨부 지시로 이번 opt-in `diagnostic_observe_v1`은 충돌·수평과속·차선/간격 위반을 기록하며 유효한 정상 제어와 화면을 유지한다. 정식 기본 종료정책은 보존한다. Ego낙하3D속도와 수평속도 분리, walker bbox하단0.2415m는 접촉값/READY정밀높이로 쓰지 않음. 세Actor 연속1초 안정·최대5sim초, 실패시 제동관찰. F01 인지/정지유지·단일Controller 그대로이며 성공 후에도60sim초 관찰. 기술결함은 기존제동/재출발차단 후 SR관찰tick만, 불능시 정리. 정상/Abort.2·guard.05·600wall/cleanup20 유지.

공식 센서→콜백→strict독립peer/core→Controller→SR apply/readback/ACK→F01유지→60초→최종제동/정리: **각1167·ACK3501** 오프라인PASS. 고유Python10+PS9=19 최종PASS, 추가 새Run 파일결속/직렬화/helper검사PASS. 초기실패 원본보존; P1A/P1E 첫정상요청 및 정식F01 영향회귀. 외부물리/검출/Bus 대역이며 실제인식/CARLA/DDS/원복 PASS가 아니다. 센서 association256소진과 차로평가기예외 연결까지 수정했다.

새Run `m4sr-live3-29c992c79f63409db8841aee9bcfebfa`, source347/helper6/지시·release·관찰entry해시 결속. 사용자 명령: `results/analysis/2026-10-12-m4-system-integration/f01-debug-live-01/POWERSHELL_COMMAND.txt`. OBSERVE/UAC 후 기존 Launcher1회, 콘솔Q(또는 Ctrl+C입력)로 SR종료→정리/UACRestore; 재시도0. observation_ready=false·승인미게시/claim/actual0. 실행 직전 필수조회는 사용자 경로에서 수행한다. 원복완료까지 창 유지. [수정·검사·잔여조건](results/analysis/2026-11-09-f01-observe/README.md).

시작346중334동일/12수정+신규1, 기존미커밋/Git index/과거원본보존. M4미완료·보류범위 유지. 아래 과거항목은 당시 원문이며 새Run 지시로 재사용하지 않는다.

---

## 2026-11-09 F01 실제 결과 — Ego 초기 낙하의 주행속도 오판

**F01_PREPARATION_EGO_VERTICAL_SPEED_MISCLASSIFIED / NOT_PASSED / M4_INCOMPLETE.** 새 Run `m4sr-live3-5cf38f461dac4398b312085fe799a319`은 사용자 PowerShell로 실제 실행되었고 종료·소진됐다. 재사용/자동재시도 금지. 아래 준비 기록의 ACTUAL_NOT_RUN은 준비 당시 상태다.

최초 실패 frame111492 PREPARATION의 F01_GT_SPEED_CAP. Ego velocity=(0,0,-2.450000286)m/s로 수평주행0인데 공통 _collect의 3D norm=8.820001km/h를 F01 _supervise가 준비 중에도 5km/h 상한과 비교했다. 직전 수정이 보행자 수직 안정화만 다루고 Ego 속도 감독의 준비/주행 구분을 누락한 운영 연결 결함이다. 합성 낙하 fixture도 walker만 낙하하여 이 결함을 검출하지 못했다. 정상 주행 과속이나 보행자 위험 정지가 아니다.

보행자 절대z1.171500m·도로 상대bbox하단0.241500m, gap11.734873m, along0.000006m/lateral4.000001m, 유한성/road/height/gap/corridor/speed predicate 모두PASS. 초기 기하는 PENDING이었으며 이번 직접 실패 사유는 Ego 속도 cap이다. 다만 하단0.2415m가 READY0.2m보다 높고 다음frame에도 동일하므로, 기준면/접촉 형상과 준비 완료 기준의 추가 검토가 필요하다. 관측2frame뿐이며 2초timeout이나 끝내 안정화 불가를 실제 확인한 것은 아니다.

actual_driving=NOT_EXERCISED, 정상 요청/확인0·core미생성, F01 신규위험→감속/1초정지 NOT_RUN. Abort full-brake 다음frame111493 일치, 20.735274ms로0.2초이내(명령 readback이며 물리감속 증명 아님). SR/runtime exit1, 서버exit0/강제종료false·소유WSL runner 종료, 신규Actor잔존0·World/settings/weather/view복원PASS. 사용자 UAC Apply/Restore exit0·방화벽/WER독립원복PASS. 23:05:59 KST 최종 배포판은 Running, holder종료0으로 WSL Stopped를 주장하지 않는다. 기록 시 CARLA 프로세스/포트0.

이번 결과 확인은 저장 원본/운영 코드 읽기와 문서 갱신만 수행했다. 운영수정·검사재실행·새Run/승인·실제실행0. 다음 최소 수정은 Ego 준비 속도 의미와 실제 관측 기반 NPC READY 높이를 함께 검토하고 두 Actor의 초기 수직 상태를 재현하는 집중검증이다. 목표4/상한5·기존 안전기한/2m/권한과 과거 원본은 보존한다. 근거: `results/m4/m4sr-live3-5cf38f461dac4398b312085fe799a319/result.json`, `sensors/f01-geometry.json`, `world-restoration.json`, `final-result.json` 및 본 준비 폴더의 원복 기록. [결과 요약](results/analysis/2026-10-12-m4-system-integration/f01-live-03/actual-assessment.json).

---

## 2026-11-09 F01 기하 준비 수정 / 새 단일시험 사용자 실행 인계

**F01_GEOMETRY_PREPARATION_OFFLINE_PASS / MANUAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 절대World z≤1 검사를 같은 snapshot의 transformed bbox 하단/도로면 상대 높이로 수정했다. 생성 직후 수직 낙하는 기존 2초/1초 안정화 안에서만 PENDING이고, 수평이동·비유한 값·결속/통로/도로/2m/충돌 위반은 즉시 차단한다. 준비 AND 조건만 추가해 READY 후 같은 SR session에서 정상 주행으로 이어진다. 목표4/상한5·전역20·Controller·0.2/0.05초·센서/DDS/단일tick/apply는 보존했다. 실제 실패 원인의 세부 수치는 UNKNOWN을 유지한다.

고유 Python8개 최종PASS(14 method실행, 초기 오류/실패 원본 보존), 파일결속/PS AST2검사 PASS. 기존/초기낙하 공식종단 각70요청·Controller·apply·readback/ACK210, P1A/P1E 공식첫요청 각1/ACK3 영향회귀. 합성 외부입력이며 실제 인식·물리감속·DDS PASS 아님. 운영346 중343동일/3수정·검사1신규, Git index와 미커밋/과거 실패 보존. 최초 준비/실패/마지막 기하는 제동 뒤 정리 시 f01-geometry.json에 보존, 기존 spectator/창/원복 경로 유지.

새 Run `m4sr-live3-5cf38f461dac4398b312085fe799a319`·source346/helper6·지시문/release 해시 결속. 사용자용 전체 명령은 `results/analysis/2026-10-12-m4-system-integration/f01-live-03/POWERSHELL_COMMAND.txt`. OBSERVE와 정식 UAC Apply/Restore 후 필수조건 통과 시 초기 제동→주행→평가·원복까지 단일 실행이다. 현재 observation_ready=false·승인 미게시·claim/Launcher/WSL/UAC/CARLA/SR/DDS0. 기존 Run/승인 재사용·자동재시도0. [상세 수정·검증·잔여조건](results/analysis/2026-11-09-f01-geometry/README.md). 다른 기능은 시작하지 않는다. 아래 과거 기록은 보존한다.

---

## 2026-11-09 F01 실제 진입 — 주행 전 NPC 기하 검사 차단

**F01_ACTUAL_STARTED_PRE_DRIVE_GEOMETRY_BLOCKED / NOT_PASSED / M4_INCOMPLETE.** 사용자 PowerShell로 새 Run `m4sr-live3-8229d92fe8b64a79acbc2538b41bf023`을 실행했다. 22:13:57 KST Launcher 필수 포트/진입 gate PASS, WSL 기동1·UAC Apply1 exit0/readback PASS·CARLA/SR 실제 진입을 확인했다. 사용자 직접 실행 경로의 진입은 통과했으며 Codex sandbox 정책이 변경됐다는 뜻은 아니다. 이전 폐쇄 Run/승인은 재사용하지 않았다.

최초 실패는 준비 중 `src/autonomy/adapters/scenario_pedestrian_trial.py:85`의 `F01_NPC_INVALID_GEOMETRY`이다. 동일 snapshot의 along/lateral/speed/footprint gap/z 유한성 또는 abs(z)>1 검사에서 중단됐다. 실제 실패 값은 예외 전 기록되지 않아 어느 항목인지 UNKNOWN이며 z 원인으로 단정하지 않는다. actor_preparation=ACTOR_CREATED/ready=false, actual_driving=NOT_EXERCISED. 모델 로드는 READY였지만 추론0, 정상 요청/확인/소비/ACK0·원격 core 미생성이다. RGB/Radar 위험 인식·정상 제어·실제 감속·1초 정지·관측 소실 후 유지 모두 NOT_RUN이다.

안전 Abort full-brake는 frame106343→106344에서 readback 일치, 18.065476ms로 기존0.2초 이내다. 이는 제동 명령 확인이며 물리 정지 성능이나 F01 위험 대응 성공이 아니다. runtime/SR exit1·서버exit0·인지worker exit0·소유 runner 종료 확인, 신규 Actor잔존0·동일World/settings/weather/view 복원 PASS·map load0·종료 기록의 CARLA 프로세스/포트0이다. UAC Restore1 exit0·방화벽 Persistent/ActiveStore 및 WER 독립 원복 PASS. holder exit0이나 22:19:53 KST 최종 배포판 기록은 Running으로 WSL 완전종료는 NOT_VERIFIED다. 현재 PC 상태를 추가 조회했다는 주장이 아니다.

기존 평가기 final-result.json은 NOT_PASSED 원문 보존. 결과 확인에서는 운영 코드/속도/검사 변경·재실행·새 Run·추가 실행·Git index 변경0이다. 이 Run은 종료됐으며 재사용/자동 재시도 금지. 다음 최소 작업은 저장 근거로 NPC 기하 검사의 좌표/높이 의미와 관측 누락을 오프라인 확인하는 것이며 이번에 자동 수정·재시험하지 않았다.

원본: `results/m4/m4sr-live3-8229d92fe8b64a79acbc2538b41bf023/result.json`, 같은 폴더 `final-result.json`, `world-restoration.json`; `results/m4/m4sr-live3-8229d92fe8b64a79acbc2538b41bf023-checks/supervisor-result.json`; `results/analysis/2026-10-12-m4-system-integration/f01-live-02/prepare-attempt-01/`의 launcher-preflight/run-once/execution-closed/restored-readback/network-result 기록. 아래 준비 당시 원문은 보존한다.

---

## 2026-11-09 F01 사용자 PowerShell 공식 단일시험 인계

**MANUAL_OFFICIAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 새 직접 요청에 따라 Run `m4sr-live3-8229d92fe8b64a79acbc2538b41bf023`의 새 승인 초안·현재 지시문 해시·source346·기존 delivery helper6을 결속했다. 완료판 운영346개 일치, 운영 코드/속도/기존 검사 변경·재실행0. 이전 차단 Run/승인/영수증은 재사용하지 않았다.

기존 `invoke_m4_live3_preparation.ps1 -RecordDirectory ... -Execute`를 사용자가 일반 Windows PowerShell에서 직접 호출할 전체 명령을 준비했다. 기존 포트·소스·주소·준비 gate, 단일 WSL 환경/서버/SR, UAC Apply/Restore 및 정리는 유지한다. 실행자의 OBSERVE 입력 후에만 새 pending 승인을 기존 writer로 발행하며 observation_ready를 미리 참으로 쓰거나 면제하지 않았다. 종료 후 실제 runtime/supervisor 원본이 있을 때만 기존 finalize_m4_scenario.py를 호출하고 Windows/WSL 원복 기록은 별도 출력한다. Codex는 차단된 명령을 재요청하거나 다른 도구로 실행하지 않았다.

현재 Launcher/claim/WSL/UAC/CARLA/SR/DDS0, 감지·제동·readback·정지 NOT_RUN, 실제 원복 NOT_EXERCISED. 파일 작성/읽기 오류2건은 해당 폴더에 보존·국소 수정했으며 실제 시도/재시도가 아니다. 사용자 실행 전 준비이며 포트 조회 PASS나 실제 성공을 뜻하지 않는다. 실패 후 재실행 금지. [실행 명령·새 승인·원본 위치](results/analysis/2026-10-12-m4-system-integration/f01-live-02/README.md).

---

## 2026-11-09 F01 권한 출처 조사 — UI 확인 필요

**POLICY_SOURCE_NOT_EXPOSED / F01_ACTUAL_NOT_RUN / M4_INCOMPLETE.** 현재 실행 표면은 Windows ChatGPT 앱(OpenAI.Codex_2p2nqsd0c76g0!App), 명령 환경은 Windows/프로젝트 cwd로 확인했다. 앱 버전 패키지 메타데이터 조회는 ACCESS_DENIED이며 재요청하지 않았다. 현재 전달 정책은 workspace-write/granular, sandbox_approval=false·rules=false·skill_approval=false·mcp_elicitations=true이다. request_permissions는 현재 제공 정책에서 별도 값이 노출되지 않고 해당 요청 도구도 없으며, 이전 permission-block.json의 거절 당시 값은 false이다. 두 요청 종류를 동일시하지 않는다. approvals_reviewer 및 정책 원본/강제 주체는 NOT_EXPOSED이다.

새 확인: 사용자 config.toml에는 windows.sandbox="elevated"가 있지만 승인 키는 없고, 프로젝트 .codex는 없다. 사용자 .codex-global-state.json의 electron-persisted-atom-state.permission-selection-by-host-id:local은 {"kind":"agent-mode","agentMode":"guardian-approvals"}이다. 이는 저장된 호스트 선택값일 뿐 현재 세션 granular 제한의 출처나 변경 권한을 증명하지 않는다. 현재 대화 ID에 대응하는 cached permission 항목은 없다. 다른 대화의 정책으로 현재 정책을 대체하지 않는다. elevated 설정은 sandbox escalation 승인 허용과 별개이며 자체 수정하지 않았다.

다음 사용자 행동은 현재 대화 입력창 아래 권한 메뉴를 펼쳐 선택 표시와 비활성 안내가 함께 보이는 화면 한 장 제공이다. 메뉴 위치는 공식 https://learn.chatgpt.com/docs/permission-modes 에서 확인했으나 설치판 화면/변경 가능 여부는 미확인이다. 아직 config diff·관리자 변경 주체를 추정하지 않는다. 정식 요청/권한 부여0·동일 포트 조회 NOT_RUN·새 Run/준비/WSL/UAC/CARLA/DDS0·주행 코드/속도/검사 변경 및 재실행0. 기존 실패 원본과 Git index를 변경하지 않았다. 포트 조회 성공이나 F01 진입 준비 완료로 판정하지 않는다.

---

## 2026-11-09 F01 정식 권한 재확인 — 실행 전 차단 유지

**ENTRY_PERMISSION_BLOCKED / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 새 직접 요청과 첨부 재개 지시문을 확인했으나, 현재 세션에 제공된 유효 정책은 granular이며 sandbox_approval=false, rules=false, skill_approval=false이고 mcp_elicitations만 요청 가능하다. sandbox는 workspace-write이다. 따라서 포트 조회·권한 상승 요청을 반복하지 않았으며 새 Run/승인/준비/실행은 생성·호출하지 않았다. 이전 요청 거절 원본은 그대로 유지한다.

정식 재개에 필요한 변경은 필수 조회에 대한 sandbox 권한 상승 요청을 현재 세션 정책에서 허용하는 것이다. 단순 사용자 재승인이나 Windows UAC는 이 도구 정책을 대체하지 않는다. 확인한 C:\Users\USER\.codex\config.toml의 루트 approval_policy/approvals_reviewer/sandbox_mode 및 선택 profile은 미설정이다. 이것만으로 다른 설정 계층이 없다고 판정하지 않는다. 현재 유효 정책의 원본 설정 파일·제품 UI·관리 정책, 승인 검토자와 실제 변경 권한자는 UNKNOWN이며 로컬 config 또는 조직 관리자가 원인이라고 추정하지 않는다. 에이전트가 권한을 변경하지 않았다.

이번 확인에서는 운영 코드/설정/검사 변경0·검사 재실행0·새 실제 준비0·권한 요청 재시도0·우회0·WSL/UAC/CARLA/SR/DDS 실행0이다. 실제 위험 관측/제동/정지 NOT_RUN, 자원 변경이 없어 종료·원복 NOT_NEEDED(현재 외부 상태 독립 확인 아님). 기존 목표4/상한5·전역20·Controller/안전기한 및 고유6 PASS·합성70주기/ACK210 근거를 보존한다. README와 HANDOFF에 이번 확인만 추가했으며 Git index/HEAD를 변경하는 명령은 수행하지 않았다. 설정 변경이 현재 세션에 정식 반영됐다는 근거 확보 전에는 실제시험을 시작하지 않는다.

---

## 2026-11-09 F01 목표4·상한5 — 실행 전 권한 차단

**F01_TARGET4_LIMIT5_OFFLINE_PASS / ENTRY_PERMISSION_BLOCKED / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 이번 직접 실행 지시에 따라 F01 자유주행 목표4km/h와 sensor/GT 감독 상한5km/h를 분리했다. 전역20km/h·기존 Controller/PI·안전기한·NPC1m trigger/통로는 유지했다. 영향 검사 고유 Python3+PowerShell3=6개 최종PASS, 공식 합성 정상/Controller/apply/readback 각70·ACK210. 기존14개 전체/복합 전체 회귀는 반복하지 않았다. 초기 부분편집 fixture ERROR2 원본 보존·해당2개 재검증 완료.

새 Run `m4sr-live3-2fe1b6429fde46b5ada14a7852fe4ff5`, source346·helper6·직접 지시 원문 해시/유효 승인으로 정식 준비1회 호출. 19:58 KST Launcher `GetActiveTcpListeners` 접근 거부로 `LAUNCHER_PREFLIGHT_QUERY_FAILED` exit1. 읽기 전용 포트 조회의 정식 권한 상승 요청도 도구 정책 `sandbox_approval=false`로 자동 거절됐다. **WSL/UAC/CARLA/SR/DDS·실제 위험/제동/정지 모두0·NOT_RUN**, claim/실행 소진0, 실제 변경0·원복NOT_NEEDED(외부 현재 상태 독립확인 아님). 재시도0·우회0이며 이 준비 시도는 종료한다.

8파일 최소 수정, 시작581소스 중573동일. Git HEAD/index·기존 미커밋과 원본 보존. 실제 센서/물리/DDS 검증과 전체 M4 미완료 유지. 현재 차단은 사용자 일반 승인 부족이 아니라 정식 필수 조회가 금지된 도구 권한이다. 권한이 허용되는 환경의 새 후속 지시 전까지 실제시험·기존 준비 재사용·다른 기능을 자동 시작하지 않는다.

[최종 결과·변경 범위·오류 원본·실제 단계별 구분](results/analysis/2026-11-09-f01-target4-actual/README.md). 아래 과거 기록은 원문 그대로 보존한다.

---

## 2026-11-09 F01 실제 5km/h 단일시험 진입 준비

**F01_LOW_SPEED_ENTRY_OFFLINE_READY / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 기존 P1A/P1E Launcher·SR Actor/센서·독립 peer/core·ScenarioCoreBridge·단일 Controller·readback/원복을 재사용한다. 기본 비활성 `remote_pedestrian_stop_live5_v1`과 명시 `autonomy.scenario.pedestrian_endpoint.v1`을 추가해 기존 F01 정책·`PEDESTRIAN_STOP_HELD`를 실제 진입 경로에 연결했다. 구 F01/P1E/복합 계약은 유지한다.

저장 Town02 road12의 기존 P1A 직선, Ego+보행자1+기존 정적 monitor 구성이다. Ego1m 이동 뒤 SR NPC가 도로 내부 lateral4→0→4m를 이동한다. 5km/h 명목 정지 여유2.119512m·RGB/Radar 수평 시야 계산 PASS이며 실제 가림/검출/물리 제동은 미검증이다. GT는 배치/감독/독립 평가 전용이다.

고유 Python11 + PowerShell3 = **14개 최종 PASS**. Python21실행(17PASS/2FAIL/2ERROR), 최초 지도·XSD·종료평가·SR times 누락 실패 원본 보존·수정 완료. 새 공식 진입 흐름 정상/Controller/apply/readback **각70·ACK210**, 전진→신규 위험→감속/1초정지→소실 후 유지→정상 종료 제동·센서/worker 정리 PASS(외부 입력/World/Bus/운동 합성). 기존 F0127/ACK81·F01+P1E38/ACK114·신호우선 복합70/ACK210·P1A/P1E 공식 첫 요청 및 종료 평가 영향 회귀 PASS. 실제 SR 전체 import/Actor 제거/World 원복·CARLA 물리 및 DDS 성능은 실제 확인 필요다.

시작576소스 중562동일·14수정, 신규5. 기존 정책/Controller/0.2초/guard0.05초·Git HEAD/index 보존. 실제 CARLA/WSL/ROS DDS/UAC·새 실행 승인/소진 영수증/actual Run·Git add/commit/push0. 실행은 **새 직접 승인과 당시 gate 통과 전 차단**한다. 다음 후보는 5km/h·보행자1·시도1·서버1·재시도0의 F01 단일 실제시험이며 자동 시작하지 않는다. 전체 M4 및 LEFT s5/RIGHT465/R85/35kmh/20kmh 정속 결손·보류 유지.

[준비 구성·변경 파일·검사 원본·실제 잔여조건·승인 후보 범위](results/analysis/2026-11-09-f01-live-entry/README.md). 아래 과거 기록은 작성 당시 원문으로 보존한다.

---

## 2026-11-09 P1C + P1E + F01 공식 오프라인 종단 완료

**P1C_P1E_F01_OFFICIAL_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 기존 `autonomy.scenario.pedestrian_moving_lead.v1`의 signals/selection/pedestrian 및 명시 F01+moving_lead 선택을 재사용하여 세 기능의 동일 요청·ScenarioCoreBridge·단일 Controller 연결을 검증했다. 새 계약/정책/Controller는 추가하지 않았다. 운영 1파일에서 신호·선행차·보행자 근거/유지 상태와 최종 목표를 구분하는 진단 기록을 추가하고 다음 frame readback/END ACK 이후에만 완료 기록한다.

공식 센서 생성→콜백→운영 관측→strict codec·독립 peer/core→단일 Controller→SR apply/readback·END ACK→정지 유지·정상 종료 제동/정리: 신호 우선 **70주기/ACK210**, 보행자 위험 후 신호 **71주기/ACK213**. 합계 정상 요청/Controller/apply/readback **각141·ACK423**, 세션별 Controller 1개. GREEN2에서 lead 감속/정지/fresh 재출발, 이동 lead에도 RED 1초 정지, UNKNOWN/GREEN1 정지, GREEN2 후 lead 정지 유지, 이후 fresh lead 재출발을 확인했다. F01 이후 RED→GREEN2·lead 재출발·person 소실/UNKNOWN에도 정지 유지, 합성 속도 정지 1초·최종 제동 확인까지 1.10초다.

고유 **15개 최종 PASS**, 18회 실행(15 PASS·초기 검사 표현 FAIL2/API 실패 기대 ERROR1 원본 보존). F01 단독27/ACK81·P1E 단독214/ACK642·기존 복합38/ACK114 동일 PASS, P1C 공식 부모 결속/첫 요청/정리 2세션 영향 회귀 PASS. 신호/센서 결속·stale/중복/혼합·DDS 소실/지연·readback·소유권 차단 확인. 적용 API 예외는 전달 불명으로 **NOT_VERIFIED**를 유지하고 재시도/tick/재출발을 차단했으며 제동 성공으로 세지 않는다.

시작 운영/설정/검사/스크립트575개 중574개 동일·운영1변경·검사1신규. 기존 정책/Controller/codec/기한0.2초/guard0.05초·차체/충돌/2m·직선 lead 범위·Git HEAD/index/staged 보존. 외부 World/Actor·Bus·검출·센서/궤적은 합성이므로 실제 인식·물리 제동·DDS 성능 PASS가 아니다. 실제 자원 실행/실제시험 준비/승인/Run·Git add/commit/push0. LEFT s5 BLOCKED·RIGHT465 결손·R85/35kmh 보류·전체 M4 미완료 유지.

[적용 범위·A/B/C/D/E·검사/실패 원본·남은 결손](results/analysis/2026-11-09-p1c-p1e-f01/README.md). 이번 복합 기능 작업을 종료하며 다른 기능이나 실제시험 준비를 자동 시작하지 않는다. 아래 기록은 작성 당시 원문 그대로 보존한다.

---

## 2026-11-09 F01 + P1E 복합 대응 공식 오프라인 완료

**F01_P1E_COMBINED_OFFICIAL_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 기존 공식 센서·차량/person 관측을 같은 `autonomy.scenario.pedestrian_moving_lead.v1` 요청에 연결했다. 명시 `f01.lead_policy=moving_lead_hold_v1`에서 기존 선행차 거리/상대속도·MovingLeadHold 뒤 PedestrianStopHold를 적용하고, 기존 단일 Controller만 요청당1회 실행한다. 구 F01/P1E 계약과 직선 거리 의미·곡선 차단, 신호/곡률/목적지·안전기한은 보존한다.

복합 공식 생성→콜백→독립 peer/core·strict codec→단일 Controller→SR apply/readback·END ACK→정지 유지·정상 종료 제동/정리 **각38·ACK114**. 선행차만 있을 때 감속·정지·fresh 재출발, 움직이는 Ego에서 person 위험 target0, F01 후 선행차의 두 번째 재출발/관측 소실/UNKNOWN에도 정지 유지를 확인했다. 합성 속도 정지1초, 최종 제동 확인까지1.10초. 고유10 최종PASS(15회 실행·초기 연결 FAIL3 원본 보존). F01 단독27/ACK81·P1E 단독214/ACK642 동일 PASS, P1D 좌/우 공식 첫 요청 영향 회귀 PASS.

World/Actor·Bus·검출 backend·센서/궤적은 합성이며 실제 인식 정확도·CARLA 물리 감속·DDS 성능 PASS가 아니다. 기존 정책/Controller·Phase/기한·미커밋 작업·Git index 보존. 실제 CARLA/WSL/DDS/UAC·실제시험 준비/승인/Run·Git add/commit/push0. 원래 LEFT s5 BLOCKED·RIGHT465 결손·R85/35kmh 보류·전체 M4 미완료 유지.

[운영 연결·A/B/C/D 검증·회귀·실패 원본·한계](results/analysis/2026-11-09-f01-p1e-combined/README.md). 이번 복합 기능 작업을 종료하며 다른 기능을 자동 시작하지 않는다. 아래 기록은 작성 당시 원문 그대로 보존한다.

---

## 2026-11-09 F01 공식 오프라인 종단 연결 완료

**F01_OFFICIAL_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 기존 `PedestrianStopHold`를 새 명시 선택 `pedestrian_stop_hold_v1` 및 wire `autonomy.scenario.pedestrian_stop.v1`로 연결했다. 공식 GNSS/IMU/RGB/Radar factory·콜백·person/Radar 관측→strict codec·독립 peer/core→ScenarioCoreBridge·단일 Controller→SR 적용·다음 frame readback/END ACK→관측 소실 후 정지 유지→최종 제동·소유 센서 정리를 한 흐름으로 검증했다. 정상27/Controller27/적용27/readback27·ACK81, 단일 Controller1개, 합성 정지 관측~최종 확인1.10초. 자동 재출발 없음.

고유11 최종PASS(14회 실행·초기 종료 연결 FAIL1 원본 보존). F01 종료 사유를 Abort로 처리하던 공통 경계 연결을 수정했다. 영향 회귀는 P1A 전체420/ACK1260, P1C 센서 결속, P1D 좌/우·P1E 공식 첫 요청, 구 conflict codec이며 전수 반복하지 않았다. 기존 정책/Controller와 미커밋 작업·Git index 보존, 정상/Abort0.2초·guard0.05초·충돌/차체/2m 불변. 실제 자원·실제시험 준비/Run/승인·Git add/commit/push0.

World/Actor·Bus·검출 backend·궤적·센서 입력은 합성이므로 실제 인식 정확도/물리 감속/DDS 성능 PASS가 아니다. 공식 F01과 이동 선행차의 동시 원격 결합은 남아 있다. 원래 LEFT s5 BLOCKED·RIGHT465 관측 부족·R85/35kmh 보류·전체 M4 미완료 유지.

[적용 계약·운영 호출·검증 원본·남은 결손](results/analysis/2026-11-09-f01-e2e/README.md). 다음 단일 후보는 **기존 이동 선행차 제약과 F01의 공통 원격 결합 오프라인 개발**이며 이번에 자동 시작하지 않는다. 아래 기록은 작성 당시 원문으로 보존한다.

---

## 2026-11-09 F01 pedestrian stop policy partial

**F01_POLICY_PARTIAL / OFFICIAL_E2E_NOT_COMPLETE / ACTUAL_NOT_RUN.** Production sensor surface evidence and strict conflict codec feed an opt-in permanent stop policy in the existing ConflictCore/Controller. Eight focused tests pass; the official factory/ScenarioCoreBridge/DDS/apply/readback/cleanup chain for this new policy is NOT COMPLETE. Existing monitor policy, LEFT s5 BLOCKED, RIGHT465 gap and all actual restrictions are preserved. M4 remains incomplete.

[Details and remaining integration](results/analysis/2026-11-09-f01-pedestrian/README.md).

---

## 2026-11-09 최신 결과 — 자동 생성 경로의 저장 근거 결속

**GENERATED_ROUTE_BINDING_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 저장 Town02·과거 실제 467/461 정지 waypoint·램프·카메라/차체 기록을 공통 계약에 연결했다. 별도 명시 LEFT(road5 s63→road8 s18) 공식 센서→독립 peer/core→단일 Controller→종점·정리 414주기/ACK1242, 종점0.20m 앞/1초 PASS. 과거 raw RGB4개 재처리, 두 신호 GREEN2 분리·차체8점·2m·잘못된 결속/readback 차단, 고유13 최종PASS(17회 실행). 실제 자원·새 actual 준비·과거 Run 실행·Git index 변경0.

원래 LEFT 종점의 monitor 배치와 RIGHT 신호465 관측 결손은 UNBOUND로 차단한다. STRAIGHT는 정적 결속·독립 계획 복원까지이며 전체 주행 흐름 완료로 세지 않는다. 현재 Actor/센서 재결속·실제 연속 RGB/가림·도색 정지선 실측은 미검증이다. P1A/P1E 완료판·기존 P1C/P1D·과거 실패/보류와 안전기한을 보존한다. 전체 M4 미완료다.

[단일 결과·검증 범위·원본·남은 결손](results/analysis/2026-11-09-generated-route-binding/README.md). 

아래는 작성 시점별 과거 원문이며 소급 변경하지 않는다.

---

## 2026-11-03 — R80까지 GitHub 동기화 기준 / M4 전체 INCOMPLETE

현재 구현은 CARLA 센서→ROS2 DDS→원격 ScenarioCoreBridge/Controller→ScenarioRunner 단일 차량명령 적용·다음 frame 확인까지 연결한다. 교차차량·보행자 판단/관측 계약 및 M5 분류·집계 코드도 포함하지만 실제 미검증 기능을 완료로 세지 않는다.

| 기준점 | 실제 검증 결과 | 한계 |
|---|---|---|
| R74 continuation-03 | 센서→DDS→원격 Controller→무가속 apply/readback **3/3 PASS** | 기능진단v2, 정상 FOLLOW 주행과 구분 |
| R75 | 원격 FOLLOW **167/167**, 이동 **6.886383m**, 최고 **8.513208km/h** | Town02 정지선행차 제한 PASS; wall-clock 20Hz 지속주행 입증 아님 |
| R78 | 신규 RISK **3**, 원격 정지 apply/readback **6**, 목표 **2.778→0m/s**, 제한 actual PASS | 정지 표적 진단 |
| R79 | 정지명령 **5**, 교차표적 이동 **0m**, tentative 연결 **0**, 전체 **NOT_PASSED** | 당시 실패와 사후 정수형 수정은 별도 기록 |
| R80 | 신규 RISK **3**, 원격 tentative 연결 **3**, step/consume/apply/readback **각6**, absent/off-route lead에서도 위험정지 | 표적 이동 **0m**이므로 이동 교차차량 actual **NOT_PASSED** |

R80 남은 문제는 SR 이동 Action/표적 제어명령의 실제 실행 근거 부족과 이동 확인 전에 끝날 수 있는 시험 종료경계다. 이동하지 않은 직접 원인은 **UNKNOWN**. 정지표적 연속성·원격 정지를 이동표적 성공으로 확대하지 않는다. M4 전체, 이동 교차차량 양보/재출발, 보행자 actual, 자유공간 안전성, 범용 자율주행, M5 반복평가는 **미완료**다.

이번 작업은 Git 동기화만 수행한다. 기존 main/origin 이력과 미커밋 원문을 보존하며 CARLA·WSL·ROS2·UAC·실제시험·새 추론·R81 구현0회. 소스·테스트·설정·진행 문서를 반영하고 실행 ZIP·raw·승인영수증·대용량 설치물·개인정보/자격증명은 제외한다. 개인 계정 경로가 있는 게시용 파일은 `WINDOWS_USER`/`WSL_USER` 등으로 익명화하며 **로컬 운영 원문은 그대로 유지**한다. 따라서 Git 사본의 개인경로 placeholder는 실행환경 설정값이 아니고, 실제 검증의 소스 판본은 로컬 R80 manifest/snapshot이다. 알고리즘 변경·시험 재실행 없이 개인정보 표기와 문서 끝 공백만 게시용 사본에서 정리했다. 과거 Git 이력은 재작성하지 않는다.

전체 포함/제외 기준·게시 사본 차이·로컬 자료 의존성은 [Git 인계 검토](docs/GIT_HANDOFF_REVIEW.md)를 따른다. 로컬 상세 결과는 `results/analysis/2026-11-03-r80-github-sync/`에 별도 보존한다. 동기화 완료는 최종 원격 HEAD 대조 기록으로 확인하며 이 사전 요약을 push 성공 영수증으로 사용하지 않는다.

아래는 각 작성 시점의 과거 기록이며 소급 수정하지 않는다.

---

# 2026-10-02 최신 상태 — 기능 개발 일시 중지 / 결과 정리 단계

**URBAN EGO-ONLY LIMITED ACTUAL PASS** — `m3urban-20261002-ego-only-02`.
검증 checkpoint: `6468719b17422f3c27cc511a8636a1cff6305159`. 실행 source checkpoint는 `4613276a88ec9794520aaa08860a603aaa9d2f43`이며 actual 전후 source/config/test 282파일 SHA256 변경0이다. 이번 동기화는 문서 정리이며 코드·설정·검증 결과를 바꾸지 않는다.

- M2 COMPLETE 유지. 센서 기반 localization·route following·직선/완만곡선 Controller 검증을 보존한다.
- 직선 앞차 기능 LIMITED FIRST INTEGRATION COMPLETE, RGB 신호 RED 정지/GREEN 재출발 LIMITED ACTUAL PASS. GREEN+정지 앞차 보호·재출발(384)과 RED+움직이는 앞차(명시적512)의 제한된 통합 PASS를 구분한다. 공용 detector 기본384이며 도시 ego-only는 detector/lead 입력을 사용하지 않는다.
- 이번 urban: 직선 → A RED 정상정지 → GREEN2 재출발 → A 통과 → junction188/road224 좌회전 완주·road8 진출 → B RED STOP_SIGNAL 정상정지. B 사전관측은 A retire 후 회전 중 시작하고 activation 후 fresh B를 소비했다. `lead_enabled=False`다.
- A RED hold12.10s, yaw 변화90.371193°, B activation source5191/age0.050000000745s, B RED hold1.000000015s, 정지선 관측 여유1.997490m, final sensor/GT speed0, body corridor minimum+0.444629m. collision/control INVALID/ABORT0, command825/825/825, server exit0/포트해제.
- B boundary는 OFFLINE FIX VERIFIED에 더해 이번 corrected actual에서 동작 확인. Original ego-only-01 FAIL은 그대로 보존한다. 원본 result의 PASS_PENDING_SERVER_EXIT는 수정하지 않고 assessment와 server exit0 receipt를 결합해 판정한다.
- **한계:** 요청20km/h 대비 GT max22.040094km/h overshoot OPEN ISSUE/not tuned; B UNKNOWN8cycle/SAFETY_STOP; endpoint NOT_EXERCISED; 화면 FPS NOT_MEASURED. Curve lead perception RESEARCH/PAUSED. M3 전체·production/general urban driving·30km/h·multi-seed/weather/traffic robustness 완료가 아니다. 과거 RenderThread exact root cause도 NOT_CONFIRMED다.
- **다음 단계:** 프로젝트 전체 평가표·발표·보고서 준비. Urban ego-only 기능개발은 현재 단계에서 종료했으며 추가 actual·overshoot/UNKNOWN 튜닝·endpoint 시험·curve lead 연구를 자동 진행하지 않는다. ROS2/OpenSCENARIO 및 미검증 확장 목표를 완료로 바꾸지 않는다.

[최종 actual 보고서](docs/M3_URBAN_EGO_ONLY_CORRECTED_ACTUAL_2026-10-02.md). GitHub는 코드·config·tests·경량 보고서, 로컬 `results/`는 원본 evidence, 미commit `CHATGPT_HANDOFF.md`는 상세 재개 문서, Notion은 사람이 읽는 진행 요약이다. OneDrive 경로에 있다는 사실만으로 cloud backup 완료를 뜻하지 않는다.

## 아래 본문은 2026-09-21까지의 역사 기록

아래의 “현재”, “다음”, “미구현/미착수”와 계획 표는 작성 당시 상태다. 최신 상태는 위 요약과 최종 actual 보고서를 따른다. 과거 계획·FAIL·완료 범위는 삭제하거나 소급 재판정하지 않는다.

---

# CARLA 기반 모듈형 자율주행 프로젝트

CARLA의 GNSS/IMU와 향후 환경 센서를 이용해 **Localization(측위)–Perception(주변 인지)–Behavior(행동 판단)–Control(차량 제어)**을 모듈형으로 직접 구현하고, 반복 가능한 시나리오에서 주행 성능과 안전 동작을 정량 검증하는 프로젝트입니다.

**2026-09-21 현재: M2 완료.** 센서로 자기 상태를 추정해 제한된 경로를 실제 주행하는 부분까지 검증했습니다. 환경 센서 기반 신호·앞차 인지와 대응은 **M3 계획**이며 아직 실제 통합 구현·검증하지 않았습니다.

## 처음 참여한 팀원이라면

현재 개발 중인 프로젝트입니다. 당분간은 실행이나 코드 수정보다 **프로젝트의 목적·구조·진행상황을 이해하는 용도**로 저장소를 살펴보면 됩니다. 다음 순서로 읽어 주세요.

1. **이 README** — 무엇을 만들고 어디까지 검증했는지
2. [00_START_HERE](docs/00_START_HERE.md) — 기본 개념과 용어
3. [01_PROJECT_OVERVIEW](docs/01_PROJECT_OVERVIEW.md) — 모듈 구조와 정보 경계
4. [02_PROGRESS_TIMELINE](docs/02_PROGRESS_TIMELINE.md) — 개발 과정과 실패·재검증 이력
5. [03_CURRENT_STATUS](docs/03_CURRENT_STATUS.md) — 현재 검증 범위와 남은 단계

상세 실험 보고서는 처음부터 전부 읽지 않아도 됩니다. 현재 상태는 `03_CURRENT_STATUS`, 낯선 표기는 [용어 사전](docs/04_GLOSSARY.md), 과거 실패·재검증은 `02_PROGRESS_TIMELINE`에서 확인하세요.

## 프로젝트 표기법 — Quick Reference

| 표기 | 의미 |
|---|---|
| M0~M5 | 프로젝트의 큰 개발 milestone |
| M2-A/B/B2/C… | M2 내부 개발·검증 subphase |
| C0~C6 | M2-C 센서 폐루프 계열의 순차 checkpoint. C0는 실행 전 준비 |
| N0~N2 | 센서 잡음 시험조건. 개발단계 번호가 아님 |

**M2-C5 N1** = M2 센서 기반 주행의 C5 반복검증에서 N1 synthetic-noise 조건을 사용했다는 뜻입니다. [단계·잡음·용어의 상세 정의](docs/04_GLOSSARY.md)를 참고하세요.

## 최종적으로 만들려는 것

**Core 목표 — Planned:** 지정 Route(경로)를 따라 직선·완만한 곡선 → 앞차 추종·감속·정지 → RED 정지/GREEN 재출발 → 회전을 준비하는 인접 1개 차선변경 → 좌·우회전 → moderate traffic(통제된 중간 교통량) → 목적지 정지로 확장합니다. 기능별 반복 평가와 최종 통합 시연을 구분합니다. **현재 검증한 약 90m 경로가 최종 목표의 전부는 아닙니다.**

단일 차선 원형교차로의 양보·진입·지정 출구는 **Strong Goal(필수 아님)**, 높은 교통밀도·복잡한 동시 간격 판단은 **Stretch**입니다. 추월·다차선 연속 이동은 기본 범위에서 제외합니다. [2026-09-21 목표·M3 설계 변경](docs/M3_SCOPE_MULTI_RADAR_2026-09-21.md)은 사용자 결정이며 과거 완료 범위를 바꾸지 않습니다.

## 현재 milestone

| 단계 | 목표 | 상태 |
|---|---|---|
| M0 | Project / pure-Python foundation | ✅ 완료 |
| M1 | GT-based Route / Controller validation | ✅ 정의 범위 완료 |
| M2 | Sensor-based EgoState / Localization closed-loop validation | ✅ 정의 범위 완료 |
| M3 | Signal / Lead / Route-driven lane-change Perception & Behavior | ⬜ 설계, 구현 전 |
| M4 | ROS2 / OpenSCENARIO | ⬜ 통합 예정 |
| M5 | Repeated evaluation / integrated final validation | ⬜ 최종 통합 평가 예정 |

반복 평가와 기록은 이미 단계마다 수행했지만 M5 전체 완료는 아닙니다. 다음 구현 후보는 M3-A의 관측 계약·WorldState·유효성/시간 정합 오프라인 기반이며, 아직 구현을 시작하지 않았습니다.

## Verified — 실제 검증한 것

**M2 완료 범위는 CARLA 0.9.16 / Town02 / 약 90m 거의 직선 / 목표 20km/h입니다.** 폐루프(closed-loop)는 차량 움직임이 다음 센서 측정과 제어 명령으로 이어지는 실제 실행을 뜻합니다.

- GNSS+IMU에서 만든 **sensor-derived EgoState(자기 위치·속도·방향)**로 실제 차량 제어.
- **N0 무잡음 정상조건 3/3 PASS**, **N0 ±0.5m 초기 편차 복구 2/2 PASS**.
- **N1 synthetic-noise 서로 다른 seed 3/3 PASS**. 프로젝트가 정의한 합성 잡음 조건입니다.
- GNSS packet loss → `MISSING_MEASUREMENT → INVALID → ABORT` → **throttle 0 / brake 1 / steer 0 안전정지**, 실제 CARLA 시험 PASS.
- GT(Ground Truth, 시뮬레이터 정답 상태)는 정상 제어 입력과 분리해 평가·로그에 사용. **GT fallback 0**. 별도 GT 감독은 위험 시 중단만 요청하며 운전을 대신하지 않습니다.
- 독립 Sensor/GT 정지 시간, 충돌, 촬영·결과 저장, 차량·센서 정리와 settings/weather/spectator 복원을 검증했습니다. 센서 손실 시험은 **runtime ABORTED / test PASS**입니다.

M1의 GT 기반 정상·편차·Ctrl+C 검증과 실패·보완 이력도 그대로 보존합니다. 상세 수치는 [M2 공식 완료 보고서](docs/M2_COMPLETE_2026-09-21.md)에서 확인할 수 있습니다.

## 현재 구조와 다음 구조

### CURRENT — M2까지 실제 검증

```mermaid
flowchart LR
    S[CARLA GNSS + IMU] --> L[Localization]
    L --> E[Sensor-derived EgoState]
    E --> R[Route / MotionTarget]
    R --> C[Controller]
    C --> V[CARLA Vehicle]
    V --> S
    V --> G[Ground Truth]
    G --> A[Independent Evaluation / Log]
```

개념 요약입니다. 실제 제어 진입에는 READY 검사가 있으며, 입력이 유효하지 않으면 정상 제어를 중단합니다. GT 감독의 중단 전용 경계는 [구조 안내](docs/01_PROJECT_OVERVIEW.md)에 설명돼 있습니다.

### NEXT — M3 계획, 실제 센서 통합 미구현

```mermaid
flowchart LR
    S[Front RGB + Front/Left/Right/Rear Radar] -.-> P[Perception / Fusion]
    P -.-> W[WorldState]
    E[Sensor-derived EgoState] -.-> W
    W -.-> B[Behavior]
    B -.-> T[MotionTarget]
    T -.-> C[Existing Controller]
```

기존 순수 Python Behavior 규칙은 있지만, 실제 환경 센서 관측의 연결은 미구현입니다. **GNSS+IMU 유지 + 전방 RGB + 전·좌·우·후방 Radar**를 기본 설계로 채택했습니다. 전방 신호·앞차부터 검증하고, 이후 측후방 Shadow와 Route-driven lane change로 진행합니다. 센서 사양·모델·gap 기준은 미정이며 Side RGB/LiDAR는 필요 시 재검토할 후보입니다. 차선변경·회전의 경로 연결도 향후 설계 대상입니다.

## 곡선도로는 어디까지 됐나?

**Town04의 완만한 곡선 구간에서 기존 Route/Controller/Localization을 tuning 없이 사용해 실제 sensor closed-loop 주행을 1회 검증했습니다.** road45/lane-4의 약127.6m·heading 변화27.6° 구간이며, **M2 COMPLETE는 유지합니다.** 최초 시도는 차량 생성 전 preflight에서 차단됐고, 정적 경로 검사를 같은 road/lane/s 중심선 비교로 개선한 뒤 별도 실행에서 PASS했습니다. [실제 결과](docs/CURVE_SMOKE_RETRY_2026-09-21.md)와 [실패→분석→성공 이력](docs/CURVE_CHECKPOINT_2026-09-21.md)을 보존합니다. 더 급한 곡선·반복 검증·N1 곡선·교차로 회전·원형교차로는 미검증입니다.

## Not Yet Verified / Planned — 앞으로 할 것

- 실제 센서 기반 신호·앞차·측후방 인식, Route-driven 인접 1개 차선변경과 대응 Behavior.
- 더 급한 곡선·곡선 반복/N1 검증 및 좌·우회전, 주변 교통을 포함한 최종 통합 시나리오.
- ROS2 통신과 OpenSCENARIO 시나리오 통합.

현재 결과는 **현실 GNSS 성능, heading noise 강건성, 모든 sensor fault, 일반 도로·실차 안전 또는 Level 3 달성**을 보장하지 않습니다. N1 ±0.5m·별도 M2 Ctrl+C·N2 실제 폐루프·다중 dropout 유형은 M2 필수 완료 조건 밖의 선택 확장입니다.

## 더 자세히 보고 싶을 때

- [M1 최종 검증](docs/M1_FINAL_VALIDATION_2026-09-15.md) — GT 기반 제어의 완료 범위
- [M2 공식 완료](docs/M2_COMPLETE_2026-09-21.md) — 단계별 결과와 상세 보고서 연결
- [C5 재감사](docs/M2_C5_FINAL_CAPTURE_REAUDIT_2026-09-17.md) — 최초 audit FAIL 보존과 재감사 PASS
- [C6 센서 손실 안전중단](docs/M2_C6_SENSOR_LOSS_2026-09-21.md) — 의도한 ABORT와 실제 안전정지

GitHub에는 경량 문서·요약을 보존하고 전체 PNG/raw 로그는 로컬 증거로 관리합니다. 당장 실행할 필요는 없으며, 필요할 때 [실행 안내](docs/05_HOW_TO_RUN.md)를 참고하세요.
