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

**ENVIRONMENT_OBSERVATION_PREFLIGHT_BLOCKED / CARLA_NOT_STARTED.** 주행 없는 CARLA 환경 관찰1회는 사용자가 승인했으나, 첫 필수 `GetActiveTcpListeners()` 조회가 ACCESS_DENIED/exit1로 실패했다. 현 도구 sandbox_approval=false, 권한 상승 요청·우회·재시도0. 추가 권한 필요 시 실행 전에 중단하라는 지시에 따라 CARLA/API/센서/WSL/DDS/UAC/주행0으로 종료했다. 운영 소스·Git index 보존. 실제 RGB/Depth·수목/바위 시야는 미관찰이며 road19 확정/새 주행 Run·명령 준비 완료 아님. [결과와 차단 기록](results/analysis/2026-11-10-f01-road-selection/README.md). 아래 승인 전 기록은 보존한다.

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

## 2026-11-09 원래 목적지 유지 monitor 정책

**MONITOR_POLICY_OFFLINE: IMPLEMENTED_AND_VERIFIED / ORIGINAL_LEFT_ENDPOINT_BINDING: BLOCKED / ACTUAL_NOT_RUN.** 원래 LEFT road5 s63→road8 s5 문서/목적지는 불변이다. 현행 같은 차로 중심선 배치에서 종점 뒤 중심거리 상한4.999995m < 차체길이4.892382m+2m(오차0에서도6.892382m). 위치오차까지7.892382m 필요. 0.25m 유한19후보 중 차체/오차영역 통과7개도 종점 차체와 겹쳐 배치 거부. 임의 lateral/yaw 전 공간의 불가능성 주장 아님; 원래 s5 전체 흐름은 미실행.

`SavedRouteBinder.monitor_selection/analyze`만 최소 수정해 기존8m 우선·동일차로 유한후보·실측차체8점·위치0.5m/heading0.05rad·전경로 footprint gap/보간 여유를 결속했다. 독립 계획 복원 시 정책·transform·근거 변조 거부. ROS2/SR/Controller·wire/phase/센서·0.2초/guard0.05·2m 유지.

별도 s18 경로는 원래 문서 그대로, 새 monitor9.25m뒤(s8.749994) 선택. 명목간격4.357620m/오차·보간하한2.217891m. 기존8m의 위치오차만 반영한 과거 성공 원본은 보존하며 이번 강화된 정적 근거로 재분류하지 않는다. s18 공식종단414주기/ACK1242·종점0.20m앞1초/정리PASS는 합성외부입력이며 s5 성공/actual이 아니다. 고유5최종PASS/6회, 첫검사fixture ERROR1 원본보존.

RIGHT UNBOUND_SIGNAL:465는 독립유지. 다음 별도 설계 후보는 Ego 목적지 유지+monitor만 검증된 연결 차로에 두는 역할별 corridor 계약이며 이번 미적용. monitor는 endpoint 인지lead 필수가 아니나 SR 두Actor/동일frame/충돌/2m감독에 필요하므로 단순None/무한gap 금지. 실제시험 준비/실행·Git변경0. [단일 결과·의존성·정적 수치·원본·diff](results/analysis/2026-11-09-monitor-policy/README.md). 과거 성공/실패·미커밋·보류·M4미완료 유지. 아래는 과거 원문.

---

## 2026-11-09 최신 결과 — 자동 생성 경로의 저장 근거 결속

**GENERATED_ROUTE_BINDING_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 저장 Town02·과거 실제 467/461 정지 waypoint·램프·카메라/차체 기록을 공통 계약에 연결했다. 별도 명시 LEFT(road5 s63→road8 s18) 공식 센서→독립 peer/core→단일 Controller→종점·정리 414주기/ACK1242, 종점0.20m 앞/1초 PASS. 과거 raw RGB4개 재처리, 두 신호 GREEN2 분리·차체8점·2m·잘못된 결속/readback 차단, 고유13 최종PASS(17회 실행). 실제 자원·새 actual 준비·과거 Run 실행·Git index 변경0.

원래 LEFT 종점의 monitor 배치와 RIGHT 신호465 관측 결손은 UNBOUND로 차단한다. STRAIGHT는 정적 결속·독립 계획 복원까지이며 전체 주행 흐름 완료로 세지 않는다. 현재 Actor/센서 재결속·실제 연속 RGB/가림·도색 정지선 실측은 미검증이다. P1A/P1E 완료판·기존 P1C/P1D·과거 실패/보류와 안전기한을 보존한다. 전체 M4 미완료다.

[단일 결과·검증 범위·원본·남은 결손](results/analysis/2026-11-09-generated-route-binding/README.md). 현재 기준은 최신 미커밋 작업트리다. `SavedRouteBinder.select`→`load_selected_map_route`를 사용하며 저장 근거와 합성 근거 등급을 혼동하지 않는다. Controller/codec/센서 factory/P0/phase 불변, 정상·Abort0.2초/guard0.05초·120초 유한 창 유지. 원래 LEFT/RIGHT 목적지를 바꿔 성공으로 재표시하지 않았다.

다음 단일 후보는 원래 종점의 monitor 배치 결손을 기존 차체/차로/2m 계약 안에서 처리하는 오프라인 정책이다. 신호465 근거 결손은 별도 유지한다. 실제시험 준비와 보류 기능을 자동 재개하지 않는다.

아래는 작성 시점별 과거 원문이며 소급 변경하지 않는다.

---

## 2026-11-09 당일 최종 인계 — 실제 GRP 생성·공식 센서 전체 흐름 완료

**AUTO_ROUTE_GRP_E2E_OFFLINE_PASS_AND_SHARED_GAPS_REVIEWED / ACTUAL_NOT_RUN.** 오늘 개발 종료. `main`/HEAD `e905c75dc44f44325c549273e84308286c946217`의 **최신 미커밋 작업트리만 개발 기준**이다. 과거 HEAD·ZIP 복원, source337 미승인 Run/승인/manifest 재사용 금지. [이번 단일 README·최소 diff·최초 실패·전체 근거](results/analysis/2026-11-09-final-offline/README.md).

제공 NetworkX3.4.2 wheel SHA `df5d4365b724cf81b8c6a7312509d0c22386097011ad1abe274afd5e9d3bbc5f`·CRC·RECORD581 확인 후 검사 프로세스 sys.path에만 사용했다. 설치/네트워크0. 저장 Town02 Map+설치된 실제 GRP의 직진·LEFT·RIGHT 탐색/동일입력/목적지 변경 PASS, 실제 그래프 차선변경edge0. 자연 graph는 확인361쌍 모두 연결됐고 NoPath는 실제 검색에 단절 graph를 넣은 별도 장애대역이다.

| 기능 | 현재 코드·오프라인 종단 근거 | 과거 actual/이번 actual |
|---|---|---|
| 생성 경로 | 실제 GRP LEFT104.929m→공식 센서/독립JSON/단일Controller/종점489요청·ACK1467; 별도 목적지2개 factory/core 각2요청. 실제 신호 미결속은 UNBOUND_NOT_SIGNAL_FREE | 생성 경로 actual 없음 / NOT_RUN |
| P1A | 공식 4센서 생성→목적지420요청·ACK1260·종점0.20m앞1초·최종 제동/소유 정리 | 10km/h 과거 PASS; 20km/h 목적지PASS/정속3초 미달 유지 / 현행 actual NOT_RUN |
| P1E | 공식 4센서→RGB/Radar lead→이동/감속/정지1초/fresh 재출발/재접근214요청·ACK642·정리 | 과거 저속264요청 actual PASS / 현행 actual NOT_RUN |
| P1C | 직전 공유판 공식 종단759요청·ACK2277; 이번 공유파일 불변이라 전체 재실행 없음 | 실제 실패·최초 신호복원FAIL 보존 / 현행 actual NOT_RUN |
| P1D | 직전 공유판 LEFT506/ACK1518·RIGHT303/ACK909; 이번 공유파일 불변 | 양방향 actual 미완료 / 현행 NOT_RUN |

**정확한 검증 범위:** GRP/생성 검증자/factory/collector/codec/Controller/종료는 운영 코드다. World/Actor·센서raw/인지batch·신호ROI/monitor·Bus/worker·위치/속도/시간은 합성이다. 처방 위치는 물리 폐루프가 아니며 평가GT와 센서도 독립 실측이 아니다. cleanup은 소유 센서/합성 IO·worker와 borrowed Actor 보존이며 OS/World 복원 PASS가 아니다. 운영 내부 actual=EXERCISED 표기를 실제시험으로 읽지 않는다.

고유18 최종PASS/22메서드 실행(중복4). 최초 운영FAIL1=생성 문서의 planner.source_sha256와 설치원본 미대조, `SavedMapRouter.verify`7줄로 수정. 최초 fixture FAIL2/ERROR1메서드(하위2)도 원문 보존. 시작564파일 중563동일·운영1수정·새검사2=현재566. Controller/codec/P0/phase/기본설정과 0.2초 정상·Abort/0.05초guard/2m감독/GREEN2/유한예산 불변. Git HEAD/branch/index/staged 보존. 새 actual Run·승인·준비물·live manifest·대형ZIP0.

**남은 목표:** 실제 신호·정지선/ROI/지도/차체 결속·물리 조향/제동, 실제DDS/센서지연·tick 원인UNKNOWN·비상Abort 실측, 20km/h 정속 품질·반복평가/시연, 신호+이동lead/곡선lead/동적복합, 보행자 정지·재출발, 측후방/차선변경. R85 교차차량·35km/h 확대는 보류·소스보존, 목표20km/h 유지. 전체 M4 미완료. 이번 PASS로 미완성 기능을 승격하지 않는다.

**다음 단일 후보(오늘 미착수):** `generated_route.py:load_selected_map_route`의 현재 SYNTHETIC_OFFLINE_BOUND 경계를 시작으로, `PreparedSignalPlan.__init__/roi`·저장 지도/보유 원본·`scenario_turn_geometry.body_geometry`를 재사용해 생성 경로 신호/정지선·카메라ROI·monitor 차체를 출처와 결속하는 오프라인 구현. 기존 `m3_urban_ego.bind_geometry`의 고정467/461 성공 경로는 보존한다. 없는 실제 lamp/차로·카메라 실장/가림 관측은 UNKNOWN. UNBOUND를 신호 없음으로 우회하지 않는다. 새 사용자 범위가 정해지기 전 자동착수하지 않는다.

다음 실제시험은 별도의 새 승인과 Source/World/Actor/설정/안전조건 확인이 필요하다. 과거 승인·소진 예산/미승인 판본은 재사용할 수 없다. 오늘 CARLA/Client/RPC·WSL·실제SR/DDS/추론/UAC·Git변경은0이며 실제시험 준비도 하지 않았다. 아래 기록은 모두 당시 원문이다.

---

## 2026-11-09 출발·목적지 공통 경로 계약 인계

**AUTO_ROUTE_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 최신 P1D 미커밋 판본에 저장 지도 경로 어댑터와 별도 공통 경로 profile/schema를 연결했다. 명시 통로 재표본화→공식 센서→독립 JSON peer/core→기존 단일 Controller→종점·정리는489요청/ACK1467·종점앞0.20m/1초 PASS. 이 경로는 자동 탐색 결과가 아니다. 실제 GlobalRoutePlanner는 Windows NetworkX 누락으로 import에서 차단되어 자동 생성 직진/좌/우·생성 결과 E2E는 미완료다. 고유23 PASS+환경 차단1 ERROR(34회 실행), 기존 P1D LEFT506/RIGHT303·P1C759 전체 및 P1A/P1E 부분 영향회귀 PASS. 과거 실패·이번 초기 오류 보존, 실제 자원/새 실제시험 준비/과거 Run 재사용/Git index 변경0. [최소 diff·전체 원본·정확한 누락 파일](results/analysis/2026-11-09-auto-route/README.md). 다음은 `networkx-3.4.2-py3-none-any.whl` 1개 확보 후 실제 GRP 생성 및 생성 결과의 공식 종단검증만 오프라인으로 잇는 단계다. 저장 통로 검증을 자동 생성 성공으로 대체하지 않으며 전체 검사 반복·실제시험 준비·보류 기능 자동 재개는 하지 않는다.

---

## 2026-11-09 P1D 공식 센서 경로 공통 계약·오프라인 종단검증

**P1D_COMMON_CONTRACT_E2E_OFFLINE_PASS / ACTUAL_NOT_RUN.** 기준은 최신 미커밋 main/HEAD e905c75dc44f44325c549273e84308286c946217. 공통 논리 카메라 매핑·P1D 계획 무결성·monitor 차체거리(2m 유지)·120초 창의 유한 기록 예산을 보완했다. LEFT506/ACK1518·RIGHT303/ACK909·종점앞0.20m/1초·정리 PASS, 고유28 최종PASS. [최소 diff·원본·적용 범위·남은 결손](results/analysis/2026-11-09-p1d-contract-e2e/README.md).

P1C 운영 코드 전체 회귀759/ACK2277 PASS; P1A/P1E는 직접 영향 부분회귀이며 공식 센서 전체 흐름 완료로 확대하지 않는다. 실제 CARLA/WSL/DDS/UAC·새 실제시험 준비/승인·과거 Run 재사용0, 기존 source337 준비본 보존. 기존 실제 성공/실패와 M4 미완료 유지. 다음은 미완성 기능의 단일 오프라인 개발 범위를 정하는 단계이며 새 실제시험 준비를 자동 재개하지 않는다.

---

## 2026-11-08 공통 계약 표준화·운영 코드 오프라인 통합검증

**COMMON_CONTRACTS_STANDARDIZED_OFFLINE / ACTUAL_NOT_RUN.** 최신 미커밋 기준 공유 센서 결속과 선택 계획 전달을 정리했다. 고유68 최종PASS, 최종338운영파일에 대응한 P1C 합성759주기·ACK2277·목적지앞0.20m/1초·cleanup 통과. 새모듈1/기존운영6 변경; Controller·codec·phase·config/XOSC 보존. [단일 결과·원문·변경·제한](results/analysis/2026-11-08-standardization/README.md).

실제 자원/새 actualRun·승인·claim/receipt/Git index·commit·push0. 기존 미승인 `50afc51e339f4cb1974e2eb7016f3480` source337 준비본은 갱신하지 않았다. P1A10/P1E 과거actual, P1A20정속미달, P1C실패·신호복원FAIL, P1D actual미완료, R85/35/신규보행자보류·M4미완료 유지. 다음은 P1D 공식 생성 경로의 오프라인 종단검증. 아래 과거 본문은 원문 보존.

---

## 2026-11-08 최신 사용자 결정 — P1C 보류·보존 / 새 Codex 인계

**P1C_PAUSED_PRESERVED / HANDOFF_ONLY.** 사용자는 현재 개발 중인 P1C를 버리지 않고 보류하며 새 Codex 대화로 개발 문맥을 인계하도록 지시했다. 아래 과거의 “새 단일시험 승인 요청/진행”은 자동 후속 지시가 아니다. 이번 요청은 개발·검사·실제시험 승인이 아니며 전체 프로젝트 폐기/롤백도 아니다.

현재 P1C 센서 결속·생성→종료 연결 수정은 고유29개 오프라인 최종PASS, 합성759주기/ACK2277이며 수정판 actual은 NOT_RUN이다. 새 준비 Run `m4sr-live3-50afc51e339f4cb1974e2eb7016f3480`과 helper·소스337 manifest는 미승인 초안 그대로 보존한다. 승인 필드 변경·claim·실행·과거 승인 재사용 금지. 향후 P1C 재개/새 실제시험은 새 사용자 지시와 당시 조건 대조가 필요하다.

P1A10/P1E 과거actual PASS, P1A20 정속유지 미달, P1C 과거 실패·신호복원FAIL, P1D actual 미완료, R85 교차차량/35kmh/보행자 보류, 목표20kmh 및 M4 미완료를 유지한다. 현재 미커밋 소스·설정·테스트를 기준으로 하며 HEAD/과거 ZIP으로 덮어쓰지 않는다.

이번 작업은 문서 누적·원본 수집·표준 ZIP 및 무결성 확인만 한다. 운영 코드/설정/테스트 변경·프로젝트 검사/재생·CARLA/WSL/DDS/UAC·Git index/commit/push·외부 업로드는 수행하지 않는다. 새 시작점: [2026-11-08 인계](docs/PROJECT_HANDOFF_2026-11-08.md), 전달 폴더 `results/handoff/2026-11-08-codex-transition/`. 아래 기존 본문은 보존한다.

---

## 2026-11-08 P1C 센서 결속·전체 흐름 오프라인 검증 / 새 승인 대기

**P1C_SENSOR_BINDING_AND_FLOW_OFFLINE_VERIFIED / ACTUAL_NOT_RUN.** 실제 부모·World/session/중복 검사를 유지하며 논리 RGB 계획→실제 Ego 부모 매핑을 수정했다. 생성자 이후 연결검사에서 자연GREEN 전에 소진되는 association 기록256개 한도를 확인해 P1C에만 기존1201요청 예산의 유한 기록 용량을 연결했다. 첫 실제 센서 원격제동 명령의 다음frame readback/END ACK 후에만 가속을 허용한다. Controller/codec/phase·0.2초/guard0.05초 불변.

현재29m P1C의 공식 sensor/session/actuation 생성자, 콜백·GNSS/IMU·RGB HSV·Radar, 독립 JSON peer/core·codec·단일Controller, 소비/apply/readback/ACK, RED1초·GREEN2·재출발·목적지1초 종료를 한 대역 흐름으로 통과: 정상각759·ACK2277·종점앞0.20m. **합성 World/센서/모델/Bus/시계이며 실제 주행·DDS 지연 PASS가 아니다.** 집중 고유29개 최종PASS(39회 실행; 초기 ERROR8/FAIL2 원본 보존). 337운영중5수정·332동일, 기존 성공·실패/미커밋·Git HEAD/index 보존.

새 Run `m4sr-live3-50afc51e339f4cb1974e2eb7016f3480`의 helper6·source337·공식 승인소비/경로검사 준비 완료. 승인초안false, claim/WSL/UAC/CARLA/DDS0. 다음은 자연신호10km/h 단일시험의 **새 직접 승인**이며 이전 Run/승인 재사용 금지. [수정·전체흐름·제한·정확한 승인범위](./results/analysis/2026-11-08-p1c-sensor-flow-fix/README.md). P1A/P1E 과거성공·P1A20정속미달·P1C실패·P1D실제미완료·R85/35/보행자보류·M4미완료 유지.

---

## 2026-11-08 P1C 자연 신호 실제 — 차체 통과 / RGB–Radar 부모 결속 차단

**P1C_NATURAL_RED_BODY_PASS_SENSOR_BINDING_BLOCKED.** Run `m4sr-live3-818f0a8904964965a2dee17af95b6c7a`. 자연RED55tick/2.750000041sim초·RPC/ClearNoon·두Actor차체8꼭짓점/안정화PASS. RGB plan부모session-hero와Radar actual부모112 불일치로 `FrontShadowCollector` 생성중 안전중단. 센서4개생성·Abort callback각1, RGB판정/추론0;DDS HELLO→READY만PASS, 정상step/consume/apply/readback/ACK0·주행/GREEN2/종점NOT_RUN. Abort명령 다음frame확인8.703093ms PASS(물리제동성능 아님). SR/peerexit1·core/worker/서버/holderexit0, 신규Actor0/초기111보존·동일World설정/날씨/view복원PASS. 신호변경0/복원NOT_NEEDED, UACApply1/Restore1exit0·독립Windows원복PASS·최종WSLStopped·잔존0. 실제1/재시도0·337소스보존·운영변경/검사반복/Git변경0·승인소진. 다음은P1C 계획/실제센서 부모식별 연결의 최소수정; 새실제시험 별도승인. [원본·판정·근거](results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-03/README.md). 과거실패·P1A/P1E성공·P1D미완료·R85보류·M4미완료 유지.

---

## 2026-11-08 P1C 차체 배치 수정 — 신규 실제시험 승인 대기

**P1C_BODY_LANE_OFFLINE_FIXED / ACTUAL_NOT_RUN.** 저장XOSC+동일Town02 Map 국소재구성에서 monitor113 중심s1의 첫이탈vertex4가(224,1,188), 허용(5,1,-1) 밖임을 확인. 실제 첫vertex미기록은 유지. P1C monitor s3·종점s11/약29m로 최소조정, 허용차로/안전기준유지. 각8점PASS·기존오차경계 최소gap2.021934m>2m. 최초/실패차체 actor/role/frame/expected-observed 기록. 고유Python12PASS(첫lxml환경ERROR1보존·해당검사만재확인), 신규entry5PASS. 운영5파일변경/332보존·Controller/tick/기한불변. 새Run `m4sr-live3-818f0a8904964965a2dee17af95b6c7a`·337source/helper6·미승인초안 준비, WSL/CARLA/DDS/UAC/실제주행/claim/Git변경0. 다음은 별도신규승인후P1C자연신호10km/h단일1회; 성공후P1D좌→우/5기능통합 우선. [수정·근거·승인범위](results/analysis/2026-11-08-p1c-body-lane-fix/README.md). 과거P1C실패·P1A/P1E성공·20정속미달·R85보류·M4미완료 유지.

---

## 2026-11-08 P1C 자연 신호 실제 — RED 확보 PASS / 주행 전 차로 검사 차단

**P1C_NATURAL_PHASE_ACQUIRED_DRIVING_BLOCKED.** Run `m4sr-live3-0cf2c84881aa4f2b8dd9595c5392970a`. 자연RED 112tick/5.600000083sim초 확보·다음frame확인PASS, 신호변경0/복원NOT_NEEDED. 차량2대 생성 후 첫 준비 `_collect→body_geometry`에서 `TURN_BODY_LANE_NOT_APPROVED`; 실패 waypoint/꼭짓점 미기록으로 세부원인UNKNOWN. 실제RGB·GREEN2·주행·재출발·종점·원격step/consume/정상apply/readback/ACK 모두0·NOT_RUN. Abort full-brake 다음frame확인18.162143ms PASS(물리정지 검증 아님). SR/peerexit1·core미생성;인지worker추론0/exit0·서버/holderexit0. 신규Actor0/초기111보존·동일World/settings/weather/view복원PASS. UACApply1/Restore1exit0·방화벽/WER독립원복PASS·Ubuntu최종Stopped·잔존0. 실제시험1/재시도0·337소스보존·운영변경/검사반복/Git변경0·승인소진. 다음은 P1C 승인차로와 실제차체 waypoint 결속의 최소 수정; 이번 실행을 반복하지 않는다. [원본·판정·증거](results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-02/final/README.md). 과거실패와P1A/P1E성공·P1D미완료·R85보류·M4미완료 유지.

---

## 2026-11-08 P1C 자연 위상 확보 — 새 저속시험 승인 대기

**P1C_NATURAL_PHASE_GATE_OFFLINE_CONNECTED / ACTUAL_NOT_RUN.** P1C opt-in에서 Ego생성 전 동일 SR thread/InitializationClient로 신호467 자기RED를 제한적으로 확보한다. 실제3controller/G10Y3R2/frozenfalse·동일World·freshframe/시계·전환 확인, 최대911tick/45.55sim초 후 차단. 다음frameRED재확인·첫정상RGB RED/잔여20.3초·RED정지1초·fresh RGB GREEN2 유지. 신호 setter/freeze/reset0·변경0일 때만 NOT_NEEDED. 기존 초기8틱·정상60초/1201요청·.2제어/.2Abort/.05guard·600wall/정리20 유지, PRE_EGO부터 제어구간120sim초 별도감시. 과거 신호복원FAIL을 소급하지 않는다.

집중 Python고유9/9·PowerShell3/3 PASS, 최초 임시로그 대역오류보존·영향검사만 재확인. 새Run `m4sr-live3-0cf2c84881aa4f2b8dd9595c5392970a` 최종337source/helper6·argv/저장경로·읽기전용Launcher/방화벽/WER 확인. **승인false·claim/WSL/CARLA/DDS/UAC/실제주행0**. 최종준비 `results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-02/final/`; 첫draft보존·대체표시. 기존 미커밋/과거원본/Git HEAD·index보존, P1A/P1E과거성공·P1A20정속미달·P1D미완료·R85보류·M4미완료 유지. [구현·검사·새 승인범위](results/analysis/2026-11-08-p1c-natural-phase-gate/README.md). 다음은 신규승인후 저속1회이며 자동실행하지 않는다.

---

## 2026-11-08 P1C 자연 신호 주기 — 오프라인 연결 완료

**P1C_SIGNAL_ENVIRONMENT_OFFLINE_READY / ACTUAL_NOT_RUN.** 기존 P1C opt-in을 `NATURAL_CYCLE_READ_ONLY_V1`로 연결했다. freeze/set_state/set_*_time/reset_group0, 새 tick/대기루프0. 실제 그룹의 서로 다른 controller·대상 활성 RED elapsed·나머지 대기 RED/elapsed0를 확인하고 기존 SR 초기 tick 뒤 진행을 검증한다. 첫 적용 전 RGB fresh RED와 잔여 RED≥접근·정지20초+여유0.3초를 재확인한다. 자연 GREEN 최대대기35초, RGB fresh GREEN2·단일 Controller·.2제어/.2Abort/.05guard 유지. 해당 시작 위상/시간이 없으면 출발하지 않는다. 계산된 약32초 구간은 조건부 모델이며 실제 도달시간/초기위상은 미검증이다.

환경 변경0의 종료는 NOT_NEEDED이며 과거 신호복원FAIL을 소급하지 않는다. 고유9 PASS(신규6·영향3), 최초 대역의 package/run_id 누락 오류는 보존하고 해당2건만 수정·재확인. 운영337개 중332개동일/필수5개변경·관련검사1, 과거actual원본392해시일치. 실제자원/새actualRun·승인/Git변경/ZIP0. P1A/P1E 과거성공·P1D미완료·R85보류·M4미완료 유지. 다음은 **새 Run·신규 직접 승인에서만 P1C10 자연신호 단일시험**이며 이번에 준비물은 생성하지 않았다. [변경·검사·실제 조건](results/analysis/2026-11-08-p1c-signal-scope-fix/README.md).

---

## 2026-11-08 P1C 신호 readback 오프라인 보완 — 실제 준비 결손 유지

**P1C_SIGNAL_ENVIRONMENT_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN.** 운영 2파일·관련 검사 1파일 수정. RED 요청을 기존 SR 초기 tick 전, 새 snapshot 확인을 tick 후·Ego spawn 전에 연결했다. GREEN 전환은 기존 제동 주기를 유지하며 다음 SR frame에서 확인하고 RGB fresh GREEN2를 계속 요구한다. 신호 원복 요청→기존 World 복원→새 관측 확인을 분리하며 stale/부분 불일치/서버 불능은 RESTORE_NOT_VERIFIED다. 추가 tick·wait·sleep·재시도 없음.

공식 CARLA0.9.16에서 getter의 cached snapshot 및 TrafficLight.freeze의 전역 FreezeAllTrafficLights 호출을 확인했다. 그룹 전용 권한에서 전역 동결을 제거했고, 초기 frozen=false이면 변경·Ego 생성 전 P1C_GROUP_FREEZE_NOT_SUPPORTED로 차단한다. 따라서 다음은 **그룹 범위 RED 고정 방법/소유권 해결**이며 새 actual 준비 완료가 아니다. 과거 실제 불일치의 세부 원인은 미기록으로 UNKNOWN·신호 복원 FAIL 유지.

집중 고유14 PASS(유효 실행23·변경 영향 중복9), 최초 테스트 클래스 지정 loader ERROR1 원본 보존. 기존 actual 원본392개 해시 일치, 운영 manifest337개 중335개 동일/2개 이번 변경, P0·phase runtime 바이트 동일. 실제 CARLA/RPC/WSL/ROS/DDS/UAC·새 Run/승인·Git 변경·ZIP0. P1A/P1E 과거성공·P1A20 정속미달·P1D실제미완료·R85보류·M4미완료 유지. [변경·검사·잔여조건](results/analysis/2026-11-08-p1c-signal-readback-fix/README.md).

---

## 2026-11-08 P1C 실제시험 — 신호 환경 확인 실패 / 주행 미실행

**P1C_ACTUAL_ENVIRONMENT_BLOCKED.** Run `m4sr-live3-d8166738b3094779908ad7b9252b8999`. Town02 RPC·정적신호467결속PASS 후 차량생성 전 `P1C_RED_APPLY_READBACK`. 신호그룹복원도 READBACK_MISMATCH3건으로 **FAIL**, 값/관측frame미기록으로 근본원인UNKNOWN. 주행/RGB신호/GREEN2/종점·DDS/Controller/apply/readback 모두NOT_RUN(0회). 기존SR/peer호스트exit1·core0·인지worker모델로드만/추론0/exit0. World/settings/weather/view복원PASS·신규Actor0/초기111보존·서버exit0·포트/소유프로세스0. UACApply1/Restore1exit0·방화벽/WER독립복원PASS·holderexit0·후속UbuntuStopped. 신호복원FAIL은 유지하며 추가실행/검사/운영변경/Git변경0,337소스보존. 승인소진·재시도금지. 다음은 signal환경 적용/원복 readback 시점의 최소 수정; 별도요청 전 실행하지 않는다. [원본과 판정](results/analysis/2026-10-12-m4-system-integration/p1c-live-01/README.md). P1A/P1E 과거성공·P1D실제미완료·R85보류·M4미완료 유지.

---

## 2026-11-08 P1C 신호 저속 실제시험 준비 — 새 승인 대기

**P1C_ACTUAL_READY_AWAITING_APPROVAL / ACTUAL_NOT_RUN.** 새Run `m4sr-live3-d8166738b3094779908ad7b9252b8999`, `remote_route_signal_live10_v1`. Town02 road5/lane1 약30m·10km/h, RGB RED정지1초→신호환경 GREEN전환→RGB fresh GREEN2→재출발→종점정지. 실제 신호그룹 조작/초기상태 복원은 다음 별도 승인 범위에 포함한다. 기존 단일 Controller/DDS/SR/readback·.2제어/.2Abort/.05guard를 재사용했다. 집중고유Python11+PowerShell5 PASS, 공식XOSC·저장지도61점/이론ROI 확인, helper6/source337·기록경로·읽기전용Launcher/Windows baseline 확인. 실제World/네트워크/카메라 readback은 승인 후 필수 gate이며 지금 미검증. 새 승인파일은false·실제자원/UAC/claim0.

P1D LEFT/RIGHT는 실제신호·종점뒤monitor·sealed진입결속이 남아 **BLOCKED**이며 기존 오프라인판 보존. P1A/P1E 과거실제결과·P1A20 정속미달·P1C/D actualNOT_RUN·R85보류·M4미완료 유지. [이번 준비](results/analysis/2026-10-12-m4-system-integration/p1c-live-01/README.md). **다음은 P1C 새 승인 대기; 승인 전 실행 금지.**

---

## 2026-11-08 P1E 저속 이동 선행차 실제 PASS

**P1E_LOW_SPEED_ACTUAL_PASS.** Run `m4sr-live3-28e911310ecc43df8e6ed46887614f33`에서 RGB/Radar 선행차 이동→감속→정지→신규 관측 재출발과 Ego 대응을 실제 확인했다. Ego 총 진행12.162524m·최고9.081973km/h, 최소범퍼간격3.277470m. 양 차량/센서속도≤0.2m/s 정지1.050초·간격3.277~3.294m 후 신규 선행차 이동관측으로 재가속·1.018761m 재접근했다. DDS/단일 Controller.step/consume/apply/다음frame readback 각각264, ACK792. 정상13.20simulation초, CYCLE 평균73.630ms·최대98.044ms, RTT 평균13.810ms·최대29.476ms,0.2초 위반0·Abort0.

정상종료 full-brake API/다음frame 확인37.414ms(중간 물리정지와 종료명령 확인은 별개). 신규 Actor잔존0·초기111 Actor ID보존·동일World14720325590152526775·지도load0·settings/weather/view 복원PASS. SR/peer/core/인지worker/서버/holder exit0, 강제종료0. UAC Apply1/Restore1 exit0·방화벽양Store/WER 독립원복PASS, holder STOP LF 후 즉시Running/후속UbuntuStopped 구분. 실제시험1·재시도0·실행중 운영변경0·334소스해시 일치·Git변경0. 이번 actual에서 기존 검사를 재실행하지 않았다.

20km/h 이동선행차·신호통합·반복평가·비상Abort 실제검증으로 확대하지 않는다. P1A 기존 판정·P1C/D actual NOT_RUN·R85보류·M4전체미완료 및 과거실패 원본을 유지한다. [상세 원본과 판정](results/analysis/2026-10-12-m4-system-integration/p1e-live-01/README.md). 승인 소진: 이 Run 재사용 금지. 새 기능/실제시험은 새 지시 범위로만 진행한다.

---

## 2026-11-08 P1E 저속 실제시험 준비 완료 — 새 승인 대기

**READY_FOR_NEW_DIRECT_APPROVAL / ACTUAL_NOT_RUN.** 새 Run `m4sr-live3-28e911310ecc43df8e6ed46887614f33`. 기존 P1E에 sealed 실제 권한·공식 SR 시작 parameter/4개 속도 Action·센서/원격 코어/최종 적용·순차 완료 판정을 연결했다. 최초 trial은 Ego10km/h 이하, lead7.2→1.8→0→5.4km/h(활성0/4/7/12초), 30초 simulation·최대601요청. 전역20km/h 목표와 기존 오프라인 P1E20 설정은 보존. 중간 정지는 완료가 아니며 실제 감속·1초 정지·fresh 재출발·재접근1m 및 최종 제동 readback을 따로 요구한다. 제어/Abort0.2초·guard0.05초·600/20초 수명과 단일 tick/Controller 유지.

집중 Python고유12·공식 PowerShell5=17 PASS(최초 fixture 누락1건 보존), helper6·source334 최종 검증. Launcher Plan은 프로세스/포트0·디스크 충분, 방화벽 두 규칙 양 store/앱WER 초기 상태 일치. 승인 초안은 false·소진0·WSL/UAC/CARLA/DDS0. 실제 네트워크 주소·Linux환경은 새 승인 후 기존 보호 경계에서 검사. [실행 준비](results/analysis/2026-10-12-m4-system-integration/p1e-live-01/README.md). 기존 성공·실패·R85 보류, P1C/D actual NOT_RUN과 M4 미완료를 유지한다.

---

## 2026-11-08 P1E — 직선 이동 선행차 원격 오프라인 연결

**P1E_REMOTE_MOVING_LEAD_OFFLINE_CONNECTED / ACTUAL_NOT_RUN.** 기존 v1 lead 간격·상대속도와 단일 Controller/SR 경로 재사용. 정상 lead 정지 비종료·fresh 동시 RGB/Radar 출발 확인·오류 latch 유지, 신호/종점 최소 제약 연결. 신규9+R75/P1A 해당2=고유11 PASS. 합성 정상5주기 step/consume/apply/readback 각5·ACK15이며 actual 결과 아님. 새 프로필은 실제 권한에서 계속 차단. R75/P1A 성공·P1A20 정속 미달 NOT_PASSED·P1C/P1D actual NOT_RUN·R85 보류 유지. [최소 변경·검사·잔여 actual](results/analysis/2026-11-08-p1e-remote-moving-lead/README.md). 실제 실행·새 승인/Run·Git 변경0.

---

## 2026-11-08 P1D — 좌·우회전 원격 연결 오프라인 완료

**P1D_REMOTE_TURNS_OFFLINE_CONNECTED / P1C·P1D actual NOT_RUN.** 현재 P1A/P1C 위에 별도 회전 요청·선택을 연결했다. 저장 Town02 로컬 지도 검증: 좌 road5→224/junction188→8(213점), 우 road4→232/junction188→8(124점), canonical/연결 오차0. 기존 M3 곡률 감속·차체 corridor, 단일 원격 Controller·SR apply/readback/ACK·신호 GREEN2/퇴역·종점 완료 재사용. 좌/우 대역 각23 step/consume/apply/readback·ACK69·종점0.2m/1초 정지·정상 terminal. 신규9+기존 호환2 고유11 최종PASS, 초기 fixture/Projection 오류 원문 보존.

실제 센서·물리적 회전/DDS 성공이 아니며 현재 World의 신호/카메라/Actor binding 및 실제 기한/차체 검증이 남았다. actual allowlist 미확장, CARLA 서버·WSL·DDS·SR·UAC·추론·새 Run/승인·Git add/commit/push0. P0 .2/.2/.05, Controller/PI, P1A 10kmh PASS·20kmh 정속 유지 미달 원본 및 R84/R85 보류 공유 소스 보존. 다음은 별도 지시의 **P1E 이동 선행차 원격 통합 오프라인 개발**이며 이번에 시작하지 않았다. [P1D 단일 보고서](results/analysis/2026-11-08-p1d-remote-turns/README.md). 아래 과거 본문 보존.

---

## 2026-11-07 P1C — RGB 신호의 원격 연결 오프라인 완료

**P1C_REMOTE_SIGNAL_OFFLINE_CONNECTED / actual NOT_RUN.** 별도 opt-in `remote_route_signal_v1`/`autonomy.scenario.route_signal.v1`으로 기존 RGB 판독·RouteSignals GREEN2를 단일 원격 Controller와 기존 P1A 적용/readback/ACK에 연결했다. 합성 RED→GREEN1 hold→GREEN2 해제에서 step/consume/apply/readback 각3·ACK9. ID/차로/ROI/source/time 결속, 오류 latch, 신호 정지와 endpoint 완료 구분 유지. 신규10·기존 직접 관련7 PASS(첫 실행에 함께 발견된 bridge11 포함 고유28 최종PASS); 초기 오류 로그 보존. 실제 CARLA/WSL/ROS2/DDS/UAC·추론·새 actual Run/승인·Git 변경0.

P1A 10km/h 실제PASS, 20km/h 도달·목적지 정지 및 정속3초 미달 원본을 유지한다. PI/P0 기한·R84 GREEN+depth3·R85 보류 경로 불변. 다음은 별도 지시의 **P1D 좌·우회전 원격 연결 오프라인 구현**이며 이번에 시작하지 않았다. 상세: [P1C 단일 보고서](results/analysis/2026-11-07-p1c-remote-signal/README.md). 아래 과거 본문은 그대로 보존한다.

---

## 2026-11-07 P1A 20km/h 실제 — 도달·목적지 정지 PASS / 속도 유지 미달

**P1A_20KMH_ACTUAL_PARTIAL_CRUISE_HOLD_NOT_PASSED.** Run `m4sr-live3-69555df531f64ad49b4ed20abd43bf57`에서실제59.752554m·최고GT22.150947km/h,목적지0.247444m앞두속도0연속1초정지. step/consume/apply/다음frame각326·ACK978,CYCLE최대93.943ms·기한위반0·Abort0. 목표20은206요청/10.25sim초유지되나실제속도17.288~22.147km/h변동(가속2초이후),19~21대역최장0.200초로사전3초유지미달.22.x자체FAIL/Abort아님·25주의0. 최초미충족은정상종료후성능평가이며원본FAILED_OR_INCOMPLETE/peerexit1유지.

신규Actor0·World/settings/weather/viewRPC복원PASS,core/인지worker/서버/holderexit0,강제종료0,UACApply1/Restore1exit0·독립원복PASS,최종UbuntuStopped. 실행중소스변경0·324해시일치·자동재시도0·Git/P1B/기타기능0. 기존10km/hPASS와R85보류원본보존. 다음은저장326요청으로20목표에서속도변동원인을최소오프라인확인;새실제시험은별도승인. [전체수치·원본·판정·ZIP](results/analysis/2026-10-12-m4-system-integration/p1a-20kmh-01/README.md). 아래과거본문보존.

---

## 2026-11-07 P1A 20km/h 전용 시험 준비 — 새 승인 대기

**P1A_20KMH_READY_AWAITING_APPROVAL / actual NOT_RUN.** 기존저속PASS경로를 재사용해 전용 `remote_prepared_endpoint_20kmh_v1`을 연결했다. 같은Town02 road12/lane−1 목적지를40→60m 연장, 기존monitor위치보존(새종점뒤20m). 목표20km/h·19~21대역3초유지별도평가·25이상주의기록,22.x단독FAIL/Abort금지. 기존10km/h프로필·Controller·phase/.2/.2/.05·정지/복구계약불변. 고유집중18PASS; 최초대역3오류원본보존후fixture만교정. 기존30전체반복0. 새Run `m4sr-live3-69555df531f64ad49b4ed20abd43bf57`의helper6·소스324최종준비,읽기전용Launcher/Windows초기값PASS·UbuntuStopped. WSL/CARLA/DDS/UAC0,새실제승인/소진0. 다음은별도승인후20km/h목적지주행단일1회,자동재시도0. [변경·거리·검사·실행범위](results/analysis/2026-10-12-m4-system-integration/p1a-20kmh-01/README.md). 기존저속actualPASS와과거본문은보존한다.

---

## 2026-11-07 P1A 실제 저속 목적지 주행 PASS

**P1A_ACTUAL_LOW_SPEED_PASS.** 새 Run `m4sr-live3-3872de9e2f694931a9c1821e842e9f4a`에서 원격 DDS/Controller로 실제39.751466m 주행, 최고GT9.868978km/h, 종점오차0.248535m·센서/GT속도0 연속1초를 확인했다. step/consume/apply/다음frame readback 각367, ACK1101, .2초 기한위반0·Abort0. Actor 신규0·동일World/settings/weather/view 복원, SR/core/worker/서버exit0, 최종WSLStopped. 최초 Restore취소 원본을 보존하고 사용자의 추가 원복전용 승인1회로 exit0/독립원복PASS를 확인했다. 실제시험1·재시도0, 운영변경0·기존30검사 반복0·Git변경0.

이번 성공은 **10km/h 직선 목적지 주행에 한정**한다. 20km/h·다른 네 기능·비상Abort 일반검증은 미완료이며 추가 실행은 별도 지시/승인이 필요하다. [원본·수치·복구 이력·증거](results/analysis/2026-10-12-m4-system-integration/p1a-low-speed-02/README.md). 아래 이전 본문은 보존한다.

---

## 2026-11-07 P1A 새 저속 단일시험 준비 완료 — 새 승인 대기

**P1A_ACTUAL_READY_AWAITING_APPROVAL.** 허용 루트의 `p1a-low-speed-02/prepare-attempt-01`에 새 Run `m4sr-live3-3872de9e2f694931a9c1821e842e9f4a`의 helper6·소스323 결속을 생성/확인했다. 사후 수정된 경로 검사를 사용하고 기존30검사는 재실행하지 않았다. 읽기 전용 Launcher 디스크/포트·Windows 초기상태 PASS. 운영 코드 변경0, WSL/CARLA/DDS/UAC0, 실제 승인/소진0. 다음은 새 직접 승인하의 약40m/최대10km/h/목적지 정지 단일시험이다. 직전 실패의 판정과 원본은 유지한다. [준비 및 승인 범위](results/analysis/2026-10-12-m4-system-integration/p1a-low-speed-02/README.md).

---

## 2026-11-07 P1A 첫 저속 실행 연결 및 준비 차단

**P1A_ACTUAL_PARTIAL_OR_FAILED.** 신규 opt-in 실제 연결·집중23 PASS/XSD PASS 후 새 승인 Run `m4sr-live3-c13423a0ab36413ebf73b3bc2e729468`으로 WSL1·UAC Apply1을 수행했다. Apply 자식 exit1로 CARLA/SR/DDS/주행0·NOT_RUN. 진단 폴더가 기존 허용 루트 밖인 계약 위반을 확인했고(실제 자식 stderr 미기록), 허용정책은 유지한 채 같은 검사를 WSL/claim/UAC 전에 호출하도록 사후 최소 수정2파일·집중7 PASS. 재시도0. 방화벽 양 Store 전후동일·WER없음, Restore불필요/미실행, holder exit0·최종UbuntuStopped. 실제 P0 Abort 검증 및20km/h는 미완료다.

다음은 **기존 진단 허용 루트 내부의 새 준비 폴더·새 manifest/Run/승인으로 P1A 저속 단일시험**이다. P1B 우선 지시보다 최신 사용자 실제주행 우선 지시를 따른다. 기존 기본 경로·과거 성공/실패·R85 보류·Git 이력/index를 보존했다. [변경·원본·집중검사·실행 및 정리 결과](results/analysis/2026-11-07-p1a-live-entry/README.md). 아래 본문은 이전 원문이다.

---

## 2026-11-07 P1A — 기본 비활성 원격 경로·목적지 정지 연결

**P1A_REMOTE_ENDPOINT_OFFLINE_CONNECTED / actual NOT_RUN.** 명시적 `remote_prepared_endpoint_v1`에서 기존 Route·endpoint_target·EndpointCompletion·단일 Controller를 원격 codec/core → SR sole apply → 다음 frame readback/END ACK → 목적지 종료로 연결했다. 실제 정지 monitor Actor의 소유권·충돌·최소gap 감독은 유지하며 gap을 endpoint 성공으로 쓰지 않는다. 새 profile은 기본 및 actual 비활성, 실제 승인 허용목록은 미확장이다.

최종 신규 집중25/25 PASS, 관련 기존 회귀85개 PASS. 기존 R84 `__new__` 대역의 driving 필드 누락1개는 변경 전후 동일 ERROR로 보존했고 생성자 기본값을 제공한 동등 검사는 PASS했다. 전체 오류 이력을 모두 PASS로 바꾸지 않는다. 대역 정상25요청/step/consume/apply/readback·ACK75·종점21표본/연속1초를 확인했으며 실제 DDS/센서/주행 성공이 아니다.

시작 운영536개(기존535+P0검사1) 중11개 수정·525개 바이트 유지, 신규4개. P0 tick_returned 함수와 PacedWorld.tick 바이트 동일, phase 파일에는 endpoint 정상 종료 사유만 추가했다. 기존 P0 68검사·163/threaded 재생을 반복하지 않았다. native tick 지연 원인 UNKNOWN·실제 Abort 제동 NOT_VERIFIED, 20km/h 실제 달성 NOT_RUN을 유지한다.

다음 단일 작업은 **P1B TARGET_20_V2 평가 정책의 별도 오프라인 구현**이다. 이번에는 ≥25km/h caution/22.x 정책, 다른 기능, actual 승인·Run 영수증을 만들지 않았다. R85 교차차량/35확장 보류 및 보행자 제외를 유지한다. 실제 CARLA/RPC/ROS2/DDS/WSL/UAC·Git add/commit/push 0회. 기존 V1·P0 증거·과거 성공/실패·미커밋 작업은 보존한다.

상세: [P1A 구현·검사·잔여 조건](results/analysis/2026-11-07-p1a-remote-endpoint/README.md). 아래 이전 본문은 원문 그대로 보존한다.

---

## 2026-11-07 P0 tick 반환 순서 최소 수정 — 오프라인 완료

**P0_TICK_RETURN_OFFLINE_FIXED.** 사용자 제공 후보와 현재 기준 소스 해시가 일치하여 `PhaseContract.tick_returned`에 동기 기한 검사 13줄만 삽입했다. guard가 아직 fault를 표시하지 않아도 기한 초과 NORMAL 반환은 World 조회 전에 차단한다. 유효한 native 반환은 미검증 snapshot으로 기록하고 기존 소유자 제동 경로로 반환한다. 정상/Abort 0.2초, guard 0.05초, strict `>`, 단일 tick 및 재개 금지는 유지한다.

적용 전 후보 6개는 3 PASS/3 FAIL로 결함 재현, 적용 후 집중 고유 **68/68 PASS**(신규 P0 7·기존 관련 61). 기존 운영 535개 중 1개 수정·534개 원문 유지, 신규 검사 1파일. 실제 CARLA/ROS2/DDS/WSL/UAC·새 Run/승인·Git add/commit/push 0회다. native RPC 지연 원인은 UNKNOWN, 실제 Abort 제동은 NOT_VERIFIED, 수정판 actual은 NOT_RUN이다. 과거 실패/성공과 인계 ZIP을 보존한다.

최신 사용자 지시에 따라 다음 단계는 **보행자를 제외한 5개 기능의 원격 통합 개발**이며 이번에는 시작하지 않았다. 과거 F01 보행자 우선 추천보다 이 결정이 우선한다. 최종 목표20km/h·R85 교차차량/35확장 보류는 유지하며 이번 P0 수정으로 전역 속도 정책을 변경하지 않았다.

상세: [P0 적용·검증·잔여 문제](results/analysis/2026-11-07-p0-tick-return-patch/README.md). 아래 과거 본문은 원문 그대로 보존한다.

---

## 2026-11-06 F01–F06 현행판 Phase 0 — 안전 경계 공백 확인

**PHASE0_BLOCKED_WITH_GAPS.** 현행 운영 파일535개는 인계판과 동일. 기존 집중 검사114/114 PASS. 별도 tick 반환 순서 대역4사례 중3개 기대 충족,1개에서 P0 공백 확인: CYCLE 기한이 지났어도 guard가 아직 fault를 표시하지 않았으면 `PhaseContract.tick_returned`가 기한 검사 전에 World 조회 경계에 진입한다. native RPC 실제 지연 원인은 UNKNOWN, 실제 Abort 제동은 NOT_VERIFIED다. 운영 코드·설정·테스트 원문 수정0.

새 전역 속도 정책은 목표20km/h,22.x 일시 초과 자체는 FAIL/주의 아님,≥25km/h SPEED_CAUTION 및 원인 분석이며 자동FAIL/Abort 아님. 신호·보행자·lead·곡률·종점·고장 대응의 더 낮은 제약은 유지한다. 구판21 기준과 과거FAIL 원본은 보존한다. R85 교차차량/35확장은 보류하고 공유 소스는 유지한다.

이번 첨부 요청은 기존 문서 인계 이후의 안전한 오프라인 검사만 추가 승인했다. CARLA/WSL/ROS2/DDS/UAC 실제 실행0, 새Run/승인 영수증0, Git 이력/index/branch 변경0. 다음 권장 작업은 **scenario_phase.py:PhaseContract.tick_returned의 동기 기한 확인 순서 최소 수정과 관련 대역 회귀**다. F01 person 귀속 연결은 그 다음이며, 이번에는 어느 수정도 실행하지 않았다.

상세 보고: [현재판 감사](results/analysis/2026-11-06-f01-f06-phase0/01_CURRENT_WORKTREE_AUDIT.md), [F01–F06 연결](results/analysis/2026-11-06-f01-f06-phase0/02_F01_F06_EVIDENCE_MATRIX.md), [새 속도 정책 설계](results/analysis/2026-11-06-f01-f06-phase0/03_SPEED_POLICY_20KMH_V2.md), [다음 최소 수정안](results/analysis/2026-11-06-f01-f06-phase0/04_PRIORITIZED_PATCH_PLAN.md). 아래 과거 본문·판정과 인계 ZIP은 그대로 보존한다.

---

## 2026-11-06 최신 결정 — R85만 보류 / 전체 프로젝트 개발 계속

**R85 교차차량 개발은 보류·보존하고, 다른 기능 개발은 계속한다. 최종 목표속도는20km/h, 35km/h 확대는 보류한다.** 아래 과거의 전체 PAUSED·교차차량부터 재개·최종35km/h 지시보다 이번 사용자 결정이 우선한다. 공유 소스 삭제·전체 rollback은 하지 않는다.

현재 작업은 읽기 전용 조사·문서·원본 복사·인계 패키징만이다. 기능 수정·프로젝트 검사/재생·CARLA/WSL/DDS/UAC·Git 변경·업로드0. 이후 실제 실행에는 새 명시적 승인이 필요하며 과거 예산을 재사용하지 않는다. [전체 프로젝트 인계](docs/PROJECT_HANDOFF_2026-11-06.md)를 새 채팅 시작점으로 사용한다. 다음 추천은 기존 person 생산기·DDS·원격 정지를 재사용한 **단일 보행자 정지 전용 시나리오·판정 연결**의 오프라인 개발이다. 이번에는 해당 개발을 실행하지 않았다. 과거 성공/실패와 당시 판본·본문은 아래에 그대로 보존한다.

---

## 2026-11-06 재개 앵커 — 개발 PAUSED

현재 **PAUSED / R85_C06_IMPLEMENTED_GATE2_BLOCKED_ACTUAL_NOT_RUN**. [중단 시점 재개 기록](docs/PROJECT_RESUME_2026-11-06.md) → [c06 원본](results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-06/README.md) 순서로 재개한다. 첨부 2차 기록과 로컬 소스319파일·원본 ZIP을 대조했고 주요 불일치가 없었다. [문서 보존 확인](docs/R85_PAUSE_VERIFICATION_2026-11-06.md).

c06 실제0/2는 당시 조건부 계획 이력이며 향후 실행 허가가 아니다. 현 높이3.2m, 3.7m 미승인·미적용. 다음은 직선20km/h와 회전2m/s의 거리 Gate·Controller 연결 확인 → 회전 근거리0m FOV 결손 해결 설계다. 기능 개발·센서 적용·실제시험은 새 요청과 그때의 명시적 승인 범위를 따른다. 아래 기존 V2 본문과 성공·실패 원본은 보존한다.

## 2026-11-06 R85 continuation-06 — Depth 후보 적용·최적화 / 회전 시야 Gate2 차단

**R85_C06_IMPLEMENTED_GATE2_BLOCKED_ACTUAL_NOT_RUN**. 실제시험 **0/2회**, 20km/h/양보/재가속/좌회전 actual NOT_RUN. R85 1920×1440·−56.5°·HFOV120·xyz(2.35,0,3.2) 및30m조회 연결, 필요한 픽셀만3D변환하는 최적화. 저장실제3프레임0/0/4.5m와 request269 목표2.889459m/s·throttle1 유지; 합성12.7m에서는20km/h목표. 동일Windows 합성입력 CPU중앙209.724→111.184ms(−46.99%), PREPARE부분이며CYCLE성능실측아님.

**실행 전 새 차단 근거:** 실제 경로의 s72/75/80/85m에서 승인된 카메라의 가까운 점유체적이 왼쪽 시야 밖. s75 지면480/480이나체적96/5040이시야밖→연속0m. 이상적평면 계산이며 실제주행실패로 소급하지 않음. 높이만3.7m인 미적용대안은 점검위치에서초기12.3m/회전최저8.3m이나 별도센서변경범위확정과추가기하검증필요. 운영높이는3.2m유지, UNKNOWN·안전기준완화0.

운영4파일변경/기존319중315해시동일, 고유82최종PASS(총보고85시도, 최초환경/fixture오류3보존). R84·phase·Controller·원본보존, .2/.2/.05와2s/600s/20s/80sim/1600유지. 1.231811초원인UNKNOWN·actualAbort미검증유지. WSL/CARLA/DDS/UAC/추론/적용0, 새Run·승인소진0, 원복NOT_RUN(변경0), Git/Notion0. **35km/h개발은 최신사용자지시로보류**, A/B기타필수기능유지. M4 INCOMPLETE. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-06/README.md` 및 `assessment.json`; 오프라인증거 `REVIEW.zip`(actual패키지아님).

## 2026-11-05 R85 continuation-05 — 최소센서 설계 / actual0

선택후보1920×1440·pitch−56.5°/FOV120/xyz기존유지.640/−55는기하21.7m지만픽셀지지포함4.5m;1280/−55는8.2m(각도격자최대9.5m);1920/−56.5는이상적합성평면12.7m로20요구11.329m의최소검토해상도,2560미선택.근거리600/600바닥·체적은합성검사만PASS,실제4.5m불변.실제R85경로+합성depth CPU중앙0.385s/최대0.457s는PREPARE처리이며CYCLE0.2s위반으로단정하지않음(초기설명정정기록).전체수명·추론부하여유와실측보정은미확인.35요구29.118m는별도원거리광학채널후속설계만존재.8집중검사첫PASS·운영319해시동일·설정미적용·CARLA/WSL/DDS/UAC0.첫정차시험설정/확인항목준비,가속READY아님.기존tick/AbortUNKNOWN및기한유지.상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-05/README.md`.다음은R85필요픽셀계산동등성·부하개선후별도승인정차관측.기존본문/실패/V1/미커밋보존,Git/Notion0.

## 2026-11-05 R85 continuation-04 — 4.5m 직접 원인 확인 / 센서 변경 승인 대기

실제 depth117092의 첫4.5m 실패는 지면480/480이 보이지만 체적5040중120이 pitch−65° 카메라 상단 시야 밖인 기하 한계.0~30m는 직선이며 회전은62.82m 앞이다. 운영생산기에 기본비활성 거리별 진단을 추가했고 첫UNKNOWN에서진행권한을 고정한다. 실제 저장입력 변경전후4.5m동일, request269 목표2.889459m/s·throttle1(재생,실제적용아님) 유지. 고유20최종PASS/21실행,첫합성테스트 오류원본보존.20필요11.329m·35필요29.118m는 가정 기반 제동거리; 실제미확보.−55°/2560×1920 후보는 이상적평면14.5m로 설계만, 센서미변경·actual0. 별도센서승인·정차실측/부하·tick/Abort확인 전20km/h READY아님.1.231811초원인UNKNOWN/실제Abort미확인/.2/.2/.05유지. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-04/README.md` 및 `SENSOR_CHANGE_PROPOSAL.md`. 기존성공·실패·본문보존,Git/Notion0,M4 INCOMPLETE.


## 2026-11-05 R85 continuation-03 — 부분 구현·저장 재생, actual 0/2

녹색 초기 접근을 현재 depth 제동거리 안으로 제한하여 저장 실제 요청269의 원격 양의 proposal을 확인했다. 고유60 관련검사 최종PASS. 원본 depth를30m 조회해도 연속4.5m이며20km/h 요구11.329m에 못 미쳐 actual NOT_RUN. native/반환검증 계측과 만료 후 추가 검증RPC 차단은 후보 구현; 실제 Abort 미검증 유지. 상세 results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-03/README.md. 기존 실제 결과·본문 보존. 다음은 장거리 진행 체적 관측 확보와 정차 tick/Abort 실측 조건 확정.

## 2026-11-04 — 11월 완료 목표에 따른 문서 전환

[개발 운영 기준](docs/DEVELOPMENT_WORKFLOW_NOV2026.md)과 [활성 완료 계획·작업표](docs/NOV2026_DELIVERY_PLAN.md)를 작성했다. 현재 상세 기준은 완료 계획에 모으며, 아래는 보존된 과거 이력이다.
R85 continuation-02 실제 판정은 그대로다. 이전 미전달 전환 제안의 재현·수정·검증은 미수행이다. 이번에는 문서만 변경했고 운영 소스·검사·실제 실행 변경은 없다. **개발·실행 대기, 신규 실제시험 승인·예산 0회.**

---

## 2026-11-04 R85 continuation-02 — 실제 단일시험, 원격479주기 완료·주행0

**R85_ACTUAL_NOT_PASSED_479_CYCLES_CYCLE_DEADLINE**. 사용자 지정 기존 junction76 좌회전 유지. Run `m4sr-live3-b350938b39074e1b9993b04701de7d69`: step/consume/apply480, readback/END ACK479, phaseACK1439. 이전 SignalEstimate/DDS와 경로초기hint 연결은 actual 통과. Ego이동0m·최고0km/h·양의throttle0;20km/h·정속·위험양보·재가속·통과 NOT_RUN,35actual NOT_RUN. RGB RED268/GREEN200/YELLOW12; 녹색에서도 유효차체 track0·occluded=true로 공간조건 정지. 전역CLEAR로 바꾸지 않음.

request480/frame117303 apply 후 tick+반환검증1.231811초로 CYCLE_DEADLINE. native호출/후속binding RPC의 분리원인은UNKNOWN(일부 phase local_s는guard시각). Abort확인 BRAKE_CONFIRMATION_TIMEOUT/NOT_VERIFIED, core/runtimeexit1 FAIL 유지. worker/serverexit0, 신규Actor0·잔존process/port0·World/Windows원복PASS, holderexit0·후속UbuntuStopped. 정상요청→consume 최대18.786ms, 완료주기 최대90.722ms. 기한완화·추가실행없음. 오늘1회예산소진.

이번 운영수정4파일(정적초기경로hint와R85 RGB대기), 실행전12관련PASS+5리허설분기, 종료후 실제wire3재생+Abort2PASS. 실행후운영수정0. V1/기존본문/과거원본/미커밋보존·Git/Notion0·M4 INCOMPLETE. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-02/README.md`, 범주ZIP과BUNDLE_INDEX는동일폴더delivery. 다음은가림/경로관측근거및tick반환지연분리의최소보완이며추가실제승인은없다.

## 2026-11-04 R85 continuation-01 — 구현·실제2회, 정상 주행0 / 사후 신호 계약 수정

**R85_IMPLEMENTED_ACTUAL_NOT_PASSED_POST_REPAIR_OFFLINE_PASS**. 긴 접근로 junction76(Ego road11→99→7, 직진NPC road7→93→8), 별도 driving DDS·단일 원격 Controller·전체차체 경로구간 관측·정속 후 NPC 시작·양보/복귀/전체통과 판정을 연결했다. R83/R84 원본과 기존 프로필은 보존한다.

trial01 `m4sr-live3-d4b09cb142814f8ba64c31f0ba64af2a`: 실제 지도PASS, 경로가 차량 중심에서 시작해 뒤 모서리 margin−0.619m로 ARM 차단. 실제 도로3m를 뒤쪽에 추가하고 생성위치·안전검사 유지, 관련6PASS. trial02 `m4sr-live3-17ddf64de48e418da429303a1242a7aa`: 실제 배치margin1.082m·안정화·ClearNoon·센서PASS, DDS HELLO/READY 및 PARK/BEGIN ACK2. 첫 정상 요청의 SignalEstimate/TrafficSignalObservation 타입 불일치로 송신 전 Abort. **정상 step/consume/apply/readback0, 양의throttle0, 완료주기0, Abort확인13.196ms**. normal_frames29는 준비제동이지 정상주행이 아니다. RGB 실제RED, 근거리 지면보정2/3프레임, bounded track0.20km/h·양보·재가속·통과NOT_RUN,35actualNOT_RUN.

두 실행 모두 runtimeexit1 실패를 유지; worker/serverexit0, trial02 coreexit0(계산0). 신규Actor0·World/Windows원복PASS·holderexit0·후속UbuntuStopped. 실제2회 예산소진·추가실행0. 종료 후 실제신호 `.observation`과 origin 연결 최소수정, 저장오류 재현·관련5PASS; 해당수정 actualNOT_RUN. 초기57고유+신규4=고유61 판본별 집중검증. source/시간기한/oldraw/이력보존, Git/Notion변경없음. M4 INCOMPLETE. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-01/README.md`, 범주별 ZIP·BUNDLE_INDEX는 같은폴더 delivery. 다음은 새승인20km/h 단일검증이며 기존승인 재사용금지.

## 2026-11-03 R85 — 부분 구현, 고속 실제시험 NOT_RUN

**R85_PARTIAL_IMPLEMENTATION_ACTUAL_BLOCKED**. 20–35km/h의 완성/실제 PASS 아님. 속도별 정지거리·관측거리 기반 속도제한, 도달시간 구간의 충돌 가능성·양보/해제 후보, 기존 ScenarioCoreBridge의 명시적 선택 경로 및 단일 Controller.step 연결, 측정 depth 경로 전방 연속공간 생산기, RGB/Radar 표면 이동 진단을 추가했다. 기존 direct/R84/DDS v5·PI·시간기한·실행 권한 경로는 유지한다. R85 DDS codec/실제 SR 연결은 미구현이며 활성화하지 않았다.

R84 저장 depth12프레임 재생: 신규3프레임 보정 후10개에서 앞범퍼 기준 연속4.5m 확인. 이전2m지역보다 늘었지만 고속 주행 근거는 아니다. 표면36측정/4속도추정/차체이탈증명0, 반복측정192개는 신규로 재사용하지 않았다. M3 실제20km/h 도달거리18.2246m, 최고22.1656km/h, 전제동 시작 최고0.2412km/h → 고속 제동거리 실측 근거 없음. 감속도2/3/4m/s²를 **가정**한 정지거리20km/h=11.62/8.76/7.34m,35km/h=29.62/21.25/17.06m. 실제 제동 성능값 아님.

신규19 + 기존 영향회귀(상속 중복3 제외28) = 고유 구현47개 최종PASS(시험ID50개). 첫 환경검사2오류 및 재생 중복입력 오류 원본 보존; 기존 import 경로만 바로잡아 해당2개 PASS. 실제 CARLA/WSL/DDS/UAC/추론/주행0, 새 Run/승인소진 영수증0. 센서 장거리 공간·차체 이탈/신원, 고속 제동·속도상한, junction76을 포함하는 접근 연장 및 R85 DDS/SR 연결이 남아 있다. R84 실제성공·첫실패·COMPLETE→PARK OPEN·R83원본·V1 보존. 상세 resume-85/README.md.

## 2026-11-03 R84 continuation-05 — 실제 제한 재출발·재정지 PASS

**R84_LIMITED_UPSTREAM_RESTART_ACTUAL_PASS**. 첫 Run `m4sr-live3-c706cc96f62e4a0484037a6d3c24cb49`는 실제120도 보정/600셀·위험정지 후 RGB 배경 적색7픽셀 혼입→UNKNOWN→FINAL_HOLD, 재출발0.004623m 실패. 이후 epoch979 COMPLETE 후 다음PARK 전 CYCLE_DEADLINE·Abort23.340ms, 원본 보존. 원복 뒤 R84 신호등 두 면 공통 투영 내부로 샘플링 제한(임계값/안전정책 유지), 저장 실제 오류 재현·수정 및 집중6PASS.
두 번째 새 Run `m4sr-live3-df2e388dc09e429a937ce0e2b0fa3a40`: 실제depth120도·3프레임보정·600/600공간→Ego접근1.501m에서 신규센서RISK 원격정지→실제RGB녹색 신규3프레임/지역공간→한번재출발 **0.503540m**→FINAL_HOLD **1.000000s**. step/consume/apply/readback **383/383/383/383**, ACK1149. 정상cycle최대 **132.360ms**, 위반0·CYCLE_DEADLINE0. 최고속도전체 2.642km/h, 재출발 0.367m/s. 최종앞범퍼 정지선여유8.964m·설계경계7.964m, 교차로진입없음. NPC junction통과PASS. peer/core/worker/server exit0, Actor신규0·동일World/settings/weather/view복원·Windows독립readbackPASS, holder0·후속UbuntuStopped. 실제2회·자동재시도0·추가실행없음. R83/과거실패/V1이력보존. M4전체완료로 확대하지 않음. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-05/README.md`.

## 2026-11-03 R84 continuation-04 — 측정 지면 보정 구현 / 실제 FOV 전달 불일치 중단

**R84_ACTUAL_NOT_PASSED / 자동재출발 NOT_RUN**. Run `m4sr-live3-98206cb35afb4accaa260a10ca17fd71` 실제1회·재시도0. 저장depth514장 재처리(새actual아님): 지면600/600, 보정3프레임째성립→512프레임CALIBRATED; 기존110도체적598/600·UNKNOWN514 유지. 월드z0가정 제거, 실제 낮은지지평면/픽셀공간대응, 보정·공간상태분리,3회거부/20신규프레임 상한→기존Abort, 원격ACQUIRE 우선 연결. 최종FOV120 후보. 사전고유21검사 최종PASS(최초오류2보존). 실제는 생성부하드코딩110과생산기120불일치로 frame114103 DEPTH_SYNC_CALIBRATION 중단. depthcallback3/원본2·같은frame자세2PASS, 정상step/consume/apply/readback/ACK0, 접근·재출발NOT_RUN, 양의throttle0. Abort명령확인13.856ms. peerexit1(실패),core/worker/serverexit0;Actor0·World/Windows원복PASS·holderexit0·UbuntuStopped. 알림파일/폴더명 준비차단2회는 자원기동0 별도기록. 종료후 blueprint를config와연결하고 실제attrs를소비하는검사로보완, 관련2PASS·actual재시도0. 과거성공/실패원본·V1/V2보존, M4 INCOMPLETE. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-04/README.md`.

## 2026-11-03 R84 continuation-03 — 실제 depth 수신·v5 정지511주기, 재출발 미수행

Run `m4sr-live3-4c3651fb6ba34cacb6bec31eaf2da21e` 실제1회·재시도0. **R84_PARTIAL_DEPTH_POSE_AND_V5_STOP_PASS_RESTART_NOT_PASSED**. depth callback515/원본514, 같은frame 자세514/514 PASS, 실제 바닥 보정0·지역공간 NOT_VERIFIED. RGB GREEN200/RED269/YELLOW43이나 공간 허가 미충족으로 접근·재출발 NOT_RUN, 양의최종throttle0. v5 원격step/consume/apply/readback511회, 정상 ACK1533+실패PREPARE PARK1=총1534, 실제 신규RISK54. NPC통과PASS(27.433m, 최고2.768m/s). 정상주기평균91.053ms/최대135.958ms·CYCLE_DEADLINE0. 최초 기능차단은 바닥참조불일치, 최종중단은 ASSOCIATION_RECORD_BUDGET_EXCEEDED. 보정 거부 즉시중단 미연결도 남은 결함. Abort명령확인14.499ms; peerexit1(실패), core/worker/serverexit0. Actor0·동일World·settings/weather/view·Windows원복PASS, holderexit0·후속UbuntuStopped. 사후R84기록한도1664/전체argv원본기록만 수정, actual재실행0. 집중고유3PASS(실행4개, 중복1), 이전검사재사용. 바닥상수·CLEAR·안전기한 변경0. R83성공·과거R84실패보존, M4 INCOMPLETE. 다음은 실제 depth 지면참조/가림 및 보정거부 종료 연결 해결. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-03/README.md`.


## 2026-11-03 R84 continuation-02 — depth/v5 구현, 실제 중단·사후 위치검사 수정

Run `m4sr-live3-854a05b0ef924b2b8a15ecf8d426c21c` 실제1회·재시도0. **R84 ACTUAL NOT_PASSED / 자동재출발 NOT_RUN**, 정상step/consume/apply/readback/ACK0, 최종양의throttle0. depthActor121 생성직후 `DEPTH_EXTRINSIC_READBACK` 차단(frame115793); 실제행렬미기록, getter의마지막tick캐시 관련원인은 LIKELY/정확수치UNKNOWN. depth지역공간·RGB신호·v5원격판단·제한재출발프로필 연결 구현. 사후 같은frame 영상/Ego·센서snapshot 보정으로 최소수정, 실행본과분리; offline비교PASS, actual재실행0. Abort제동readback12.290ms, 신규Actor0·동일World·settings/weather/view·Windows원복PASS, core/인지worker/서버exit0, peerexit1(실패), holderexit0·Ubuntu후속Stopped. R83성공·과거R84원본 보존, M4 INCOMPLETE. 다음은 새승인 단일시험으로 보정→실제녹색/지역공간→.5m재출발·재정지 검증. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-02/README.md`.


## 2026-11-03 R84 continuation-01 — 센서 생산기 구현 / 실제 재출발 차단

실제 raw를 받는 근거리 가시성·장애점 및 기존M3 RGB신호 생산기/선택 FrontPipeline hook 구현. R83 저장242프레임 재처리: RED241/UNKNOWN1/GREEN0, corridor81표본 RGB/Radar시야0/81, CLEAR0. 고유8PASS(최초helper오류·시험import오류 보존), 기존R84 6개 반복0. 근거리 바닥은 RGB5.44m/Radar14.15m부터 관측가능, 필요한2.45~4.45m는 사각영역. 양의 거리·가림/공간관측을 위한 R84 전용 근거리depth/stereo 필요. 원격재출발 actual/profile 미연결·actual0, M4 INCOMPLETE, R83성공과R84후보보존. 결과: results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/.


## 2026-11-03 R84 — PARTIAL_ACTUAL_NOT_READY

재출발 제약 후보·집중 고유6검사 PASS(합성; 첫3ERROR 보존). 실제 자유공간 producer와 RGB 녹색신호의 원격 연결 부재로 actual0. 기존R83/v4 불변. 새 후보는 실제 경로 비연결이며 M4 INCOMPLETE. 상세: results/analysis/2026-10-12-m4-system-integration/resume-84/README.md. 새 실제 성공·승인 소진 기록 없음.


## 2026-11-03 — 실제시험 증거 제출 방식 변경(사용자 지시)

앞으로 모든 CARLA–ROS2 실제시험의 사용자 제출물은 00_SUMMARY, 01_SOURCE, 02_RUNTIME_LOGS, 03_SENSOR_DATA, 04_DDS_CONTROL, 05_SCENARIO, 06_RECOVERY 범주 ZIP을 우선한다. 각 ZIP 목표 40MiB 이하, 초과 범주는 순번 분할, 단일 원본 초과는 독립 ZIP 및 예외 기록. 원본 바이트·경로·판본을 유지하고 파일은 한 범주에만 저장, 교차참조는 BUNDLE_INDEX.json으로 제공한다. ZIP별 크기·수·SHA-256, 파일별 경로·크기·SHA-256, Run/Session·실행 소스 판본, 누락·중복·제외·기존 미기록 자료를 색인하고 CRC/전수 해시 및 원본 집합 일치를 검증한다. 기존 통합 ZIP은 로컬 보존 가능. 시험 종료와 안전 정리·원복 후에만 압축하며 제어·제동·정리를 지연시키지 않는다. 원복 대기 시 안전 조치 후 PARTIAL로 명시하며 정상 복원으로 위장하지 않는다. 과거 통합 ZIP 의무보다 이 제출 지시를 우선한다. 표준 ZIP 및 기존 수집 자료를 재사용하고 새 실행 프레임워크를 만들지 않는다.

R83 분할 전달 위치: results/analysis/2026-10-12-m4-system-integration/resume-83/continuation-01/split-delivery/. 기존 R83 실제 판정·원본 ZIP은 보존한다. 이번에는 재분류·압축만 수행, CARLA/WSL/UAC/시험/기능 수정/Git commit/push 0.
## 2026-11-03 — R83 continuation-01: 실제 Ego 접근→센서 위험→원격 양보 정지 PASS

**R83_EGO_APPROACH_YIELD_PASS**. 새 Run `m4sr-live3-168e5806ed0641079afca30ee6a69456`, 실제1회·재시도0. **Ego 실제 전진1.532181m, 최고2.642472km/h(상한5), 양의 정상 적용83회; NPC25.242058m·최고9.963350km/h(상한10), junction188 전체차체 출구이탈 PASS.** 기존 R75/R78/R82 성공 및 앞선 R83 사전검사 NOT_PASSED는 보존한다.

**경계 원인·수정:** 이전 설계는 신호 기둥 위치를 사용해 실제 stop-waypoint보다6.442724m 하류였다. 기존 M3 저장 실제 조사(`signals-static.json`, Town02 0.9.16)의 road8/lane−1, XODR s16.7959918976·좌표(45.851856,210.793854)를 재사용. 이번 actual에서 신호466의 해당 차로·정지참조를 재조회해 XY오차0m, s오차1.78e−14m로 일치 확인했다. 옛 route 좌표로 old design15.858708668 < actual stop9.415985143 비교는 FALSE; 검사를 제거하지 않고 실제 배치를 수정했다. Ego는 같은 road8/−1에서 s10.38→3.38(7m 상류), 새 중심(45.853020,224.209839). 새 route 원점s.379999/좌표(45.853279,227.209839), 앞범퍼+센서여유progress5.700000, no-go15.415985 < actual stop16.415985 < junction28.000000. no-go는 실제 stop참조1m 상류. 초기 유효room9.715985m, 기존 설계 제동예산6.3m 유지·접근허용3.415985m. 기둥좌표·XODR도로s·route progress·차체앞끝을 구분했다.

**위험→정상 원격제동 인과:** `request-84 / frame116585 / sim270.508991294s`에서 신규 실제 RGB/Radar RISK, Ego GT0.545559m/s·센서0.530094m/s, NPC2.409082m/s. remote base0.6→target0·CONFLICT_RISK_STOP·원본 throttle0/brake1 → 동일한 CARLA 정상적용 → 다음frame116586 readback 일치. 그 다음frame에서 센서/GT≤.2m/s, 정지유지7.850000s·재출발0. 정지후 실제 앞끝route6.973266, 실제 stop참조여유9.442719m/no-go여유8.442719m/junction여유21.026734m. 위험발생시 **Ego 신호Red**였지만 이전부터 검증된 정지선 상류 접근만 허용했고 경계를 넘지 않았다. 원격 정지의 최초 latch는 CONFLICT_RISK_STOP이며 고정경계/적색신호/full-brake override를 RISK 성공으로 바꾸지 않았다. Ego junction진입0·신호경계위반0·충돌0.

**센서·통신:** GNSS/IMU/RGB/Radar callback 각246, 원본 RGB244개 해시 검증. 첫 실제추론1.506763s. 신규 RISK52프레임, 보수적인 센서 표면연속성2쌍(객체ID 확정 아님). 정상 request/Controller.step/consume/apply/다음frame readback **242/242**, ACK726. 원격proposal와 실제 적용값 전수일치·요청당step/consume1, source·4-origin·clock/binding 보존. UNKNOWN138은 CLEAR로 바꾸지 않음. GT는 배치/안전/독립평가 전용. NPC Green진입frame116525→충돌구역116602→road5/−1 전체차체이탈116743; 정상관측11.5simulation초.

**시간·종료:** cycle평균80.401261ms, 최대122.823808ms, .2초위반0·CYCLE_DEADLINE0. 정상 종료 제동35.604798ms; fault Abort 실제는 NOT_RUN으로 구분. 요청간격과 cycle는 별도이며 wall-clock20Hz PASS 아님. WSL/CARLA/SR/peer/core/인지worker/Apply/Restore 각1, 실제재시도0. runtime/core/worker/server/supervisor/holder/Apply/Restore 모두exit0·강제종료0, Context/IO 정리PASS. 동일World `14506341407422389608`, map load/reload0, ClearNoon14필드 적용·유지 및 초기settings/weather/view복원PASS. 초기/최종Actor111·신규0, 기존Actor보존. Windows 두규칙 Persistent/Active4/4 및 WER 초기부재 복원PASS. holder LF STOP exit0→즉시Running→독립Stopped, 소유프로세스/포트0.

**변경·검증:** 운영4파일(접근config/route, scenario_approach.load, scenario_approach_scene 실제 stop참조 검증·기록), 관련테스트2파일. 집중8개 첫실행PASS, 공식XSD PASS, 실제 SR parser PASS. 최초 오프라인 Map lane-validity tuple 접근 오류는 geometry-01.log에 보존하고 tuple index로 수정; 실제 실행/모델 변경 아님. 304source·22test·6helper 실행사본과 원본613파일 보존, 실행전후 hash동일·사후 운영수정0. Git commit/push·Notion·설치0, HEAD/기존미커밋/V1/과거V2본문 보존.

**한계:** 고정 교차로·저속·한 시도에서 접근→센서RISK정지만 제한 PASS. 제동거리 상한/실차안전, 자유공간/CLEAR, 객체ID, 자동재출발·Ego교차로통과·보행자/차선변경·M3/M5전체평가는 미검증. 6.3m는 이전 FOLLOW 감속 근거에 여유를 더한 설계예산이지 검증된 비상제동거리 보장이 아님. 이번 RISK→최종정지 이동0.004745m는 이 저속시뮬레이션의 샘플 기반 관측이며 일반성 주장 금지. **M4 INCOMPLETE**. 승인소진; 추가실행/R84 시작하지 않는다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-83/continuation-01/`의 FINAL_ASSESSMENT.json, boundary-comparison-offline.json, BOUNDARY_AND_CAUSALITY.md, ego-risk-stop-timeline.jsonl, sensor-risk-to-control.jsonl, npc-trajectory.jsonl, analysis-01/cycle-timing.json, preservation.json, package/INTEGRITY.json.

---

## 2026-11-03 — R83: 접근→위험 정지 구현, 실제 정지 경계 사전검사 차단

**R83_EGO_APPROACH_YIELD_NOT_PASSED / SAFETY_PRECHECK_BLOCKED_BEFORE_ACTORS**. 새 Run `m4sr-live3-20637a813efa4889b254b36de4bdf238` 단1회, 재시도0. **Ego/NPC 생성0, 실제 전진거리·최고속도 NOT_RUN, 양의 적용0, 정상 request/Controller.step/consume/apply/readback/ACK 각0, 신규 RISK·연속성0, NPC 통과·이동중 원격정지 NOT_RUN**. R82의 성공을 이번 결과로 세지 않는다.

**구현:** 명시적 `intersection_ego_approach_yield_v1`/v4 codec에서만 road8/−1 상류12m 배치·2.16km/h 목표(5km/h 상한)·검증된 교차로 진입전 구역 접근을 허용. UNKNOWN은 그대로이며 CLEAR/자유공간을 주장하지 않는다. 원격 단일 ScenarioCoreBridge의 신선한 RISK→target0/full-brake→정지 latch/재출발 차단과 정상 positive apply/readback, 독립 실제 차체·신호·경계 veto 연결. 기존 R75/v1·R78/v2·R82/v3 정차 scope와 .2초cycle/.2초Abort/.05초guard·단일tick 유지. R83 성공평가는 이동≥1m, 이동중 첫 정지원인 RISK, 정지≥1초, NPC 전체차체 출구이탈·신규위험/연속성·원복 모두 요구한다. 경계제동 후 RISK를 성공으로 바꾸지 않는다.

**설계 한계:** 6.3m는 R75 정상FOLLOW 감속 5.466827878m(2.364780104m/s에서 감속, 양의 throttle 포함)에 센서/주기/Abort/guard 여유를 더한 보수적 설계 예산이며 실측 비상 full-brake 최대제동거리 보장이 아니다. no-go progress15.858708668m는 지도 신호 위치/기하 junction보다1m 앞의 설계 경계, 실제 정지선으로 부르지 않는다. 실제 신호 stop-waypoint가 더 하류인지 필수 확인하도록 했다.

**실제 첫 차단:** RPC Town02/version0.9.16 PASS, World `17765585281450421339` 유지. 공식 SR의 지도/경로 확인 이후 `verify_stop_boundary`에서 `APPROACH_DESIGN_BOUNDARY_NOT_UPSTREAM_OF_ACTUAL_SIGNAL_STOP` 발생, Actor 생성·센서·DDS 개시 전 차단. 신호 Actor 조회는 성공했으나 **road8/−1 stop waypoint 없음인지, 실제 progress보다 설계경계가 하류였는지는 UNKNOWN**(실행본이 반환값 미보존). 이는 시간초과·인지실패가 아니다. WeatherGate 전 중단이므로 ClearNoon 적용/유지 NOT_VERIFIED; 복원PASS와 구분. 센서추론0, 인지모델 worker 초기화만1.

**검사/사후 보완:** 실행 전 Python 고유20개 최종PASS(9호출의 최초FAIL/ERROR 원본 보존), 공식 PowerShell함수9PASS, 공식XSD PASS; 실제 SR parser 완료 NOT_COMPLETED. 종료 후에만 stop-waypoint 전체 반환값·차로선택·투영거리·실패분기·lifecycle 기록을 추가, 관련3PASS(신규2). 경계/안전조건은 완화하지 않음. **실행 당시304source+21test+6helper**와 사후2source+1test 변경을 분리; 실제 재시험0.

**종료·원복:** WSL/CARLA/SR runtime/인지worker/Apply/Restore 각1. peer Context/core자식0, 정상제어0, CYCLE/Abort 실측 NOT_RUN. Runtime exit1 실패와 자원원복은 별개. 서버·인지worker·holder·Apply·Restore exit0, 강제종료0. 동일World, load/reload0, settings/weather/view 복원PASS, 초기/최종Actor111개 동일·신규0. Windows Persistent/Active4/4 및 WER 초기부재 원복PASS. holder STOP LF exit0, 즉시Running→독립Stopped, 관련프로세스/포트0. 승인소진, 추가실행금지.

기존 V1·V2본문·R75/R78/R80/R81/R82 actual·실패원본·미커밋과 HEAD `e905c75dc44f44325c549273e84308286c946217` 보존. Git commit/push·Notion·설치0. **M4 INCOMPLETE**, 원격 접근→정지 실제 성공 미확인. 다음 핵심은 신호466의 실제 stop-waypoint/road8 연결과 안전한 상류 no-go 위치 확정이며, 미기록값 추정·보호우회·자동 재시험 금지.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-83/`의 FINAL_ASSESSMENT.json, FIRST_ERROR.json, actual-timeline.json, test-summary.json, implementation-preactual.diff, implementation-postactual.diff, source-freeze-after-actual.json, preservation.json, package/INTEGRITY.json. actual 원본315파일과 실행/사후 소스판본을 통합ZIP으로 구분 제공한다.

---

## 2026-11-03 — R82 continuation-01: 실제 교차로 전체 통과·센서 위험→원격 정지 제한 actual PASS

**INTERSECTION_CROSSING_REMOTE_STOP_LIMITED_ACTUAL_PASS**. 새 Run `m4sr-live3-0c842c46f8b143a084f90d36ba054801`, 실제 단1회·자동재시도0. 기존 Town02 junction188, NPC road4/lane−1→connection199/lane−1→road5/lane−1, Ego road8/lane−1 정차 배치를 유지했다. 기존 R82 사후 `signal=proof` 기록 수정과 실제 callback+LifecycleJournal 1PASS를 재사용했다. 현재 운영소스300개·테스트19개가 사후 manifest와 동일하여 **운영변경0·시험 재실행0**. 새 승인·Run/helper6·실행소스 사본으로 실행; 이전 실패나 승인예산은 재사용하지 않았다.

**이동 실측:** NPC 수평이동 최종 **25.242058m**, 최고 **9.963350km/h**(상한10). frame111756 Green·잔여8.3500005초에서 기록/정수해제 성공→공식 SR SpeedAction RUNNING→실제 throttle/속도→0.1m 이동111770→Green junction 진입 **111780**→충돌구역 **111857**→전체차체 출구차로 road5/−1 이탈 **111998**. 이탈 때 rear_s25.581707m > exit_s24.500001m+1m. 종료 판정시 이동25.034279m·이동관측11.4simulation초, 정리 전 최종25.242058m·11.5초. GT는 경로/배치/안전/독립이동평가 전용이며 센서 RISK나 remote 입력을 합성하지 않았다. Ego 수평이동0m, 최소 bbox간격10.274041m, 충돌0.

**센서→원격 정지:** GNSS/IMU/RGB/Radar callback 각 **246**, raw RGB **244**프레임(손실없는 BGRA/zlib 해시 전수일치), 첫 실제추론 **1.492854초**. 신규 실제 RISK **45프레임**(111860~111946 짝수 및111950), 원격에서 이전 받은 센서와 재검증한 tentative 표면 연속성 **12쌍**, 모두 junction진입 이후. UNKNOWN152개 요청과 측정재사용121개 요청은 별도이며 재사용을 신규 RISK로 세지 않았다. 정상 request/Controller.step/consume/CARLA apply/다음frame readback **각242/242**, ACK **726**, 요청당step·소비 각1, binding/4-origin/source/time/validity 보존. 위험시 base2.777777778→target0, reason **CONFLICT_RISK_STOP**, remote 원본 throttle0/brake1 proposal과 실제 적용/readback 일치. Ego 최종양의throttle0. 강제 full-brake 덮어쓰기만으로 성공 판정하지 않았다.

**시간:** BEGIN→END ACK 평균 **80.569552ms**, 최대 **109.139912ms**, .2초위반0·CYCLE_DEADLINE0. 요청생성→consume 최대39.197082ms, DDS publish→reply 최대19.833121ms, core계산 최대18.324293ms. 요청간격 평균251.101760ms/최대377.241510ms,241간격 중122개 .2초초과는 별도이며 wall-clock20Hz PASS 아님. 정상 종료 제동 API→기존SRtick→readback **35.621530ms**. fault Abort 실제시험은 **NOT_RUN**이며 정상종료제동과 혼동하지 않는다. 기본 .2초/.2초/.05초, 단일tick/actuation 및 시간상한 불변.

**종료·원복:** WSL/CARLA/SR/peer/core/인지worker/Apply/Restore 각1·재시도0. runtime/core/인지worker/server/supervisor/holder/Apply/Restore exit0, Context/IO 정리PASS·강제종료0. 동일World **10886531918679658616**, map load/reload0, settings/weather/view복원PASS, 초기/최종Actor111개·신규잔존0. Windows 두규칙 Persistent/Active4/4 및 앱별WER 초기부재 복원PASS. holder직후Running→독립조회Stopped, 관련프로세스/포트0. 실행전/후 source300개·test19개·helper6 불변; 순간적인 변경후복구 탐지 보장 아님. 최초 제한환경 읽기전용CIM 조회불가1은 보존하고 권한허용 읽기전용 조회로 확인했으며 UAC/실제시험 추가시도 없음.

**한계/다음:** 고정교차로·정차Ego에서 NPC 독립이동→센서 위험·보수적 표면연속성→원격정지까지 한 번 PASS. 객체ID/속도/이탈 자유공간, Ego 접근·양보후재출발·이동중제동거리·보행자actual·범용성·M3/M5전체평가는 미검증. R75/R78/R80/R81 성공과 이전 R82 NOT_PASSED를 보존한다. **M4 INCOMPLETE**. R83의 접근/양보/재출발로 자동 확대하지 않는다. 다음 단일 논의는 별도 지시에서 Ego 접근→정지까지만의 범위와 자유공간/재출발 차단을 정하는 것이다. 이번 작업은 종료하며 Git commit/push·Notion·신규설치0.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-82/continuation-01/`의 FINAL_ASSESSMENT.json, npc-trajectory.jsonl, scenario-action-evidence.jsonl, sensor-risk-to-control.jsonl, continuity-evidence.json, analysis-01/cycle-timing.json, source-freeze-after-actual.json, preservation.json, package/INTEGRITY.json. 실행원본612파일과 실행소스·helper·사용테스트를 통합ZIP으로 제공한다.

---

## 2026-11-03 — 재개82: 실제 교차로 구성·준비 확인, 출발 전 기록 오류로 actual NOT_PASSED

**ACTUAL_NOT_PASSED_PRESTART_RECORDING_EXCEPTION**. Run `m4sr-live3-914627acdbaf4fa69bcbd0190ef37497` 단1회. 실제 Town02 **junction188**의 NPC **road4/lane−1 → junction connection199/lane−1 → road5/lane−1**, Ego **road8/lane−1** 접근/정지와 잠재경로236/lane−1→road4/lane+1를 정적 XODR 및 실제 Map API로 확인했다. 실제 full-bbox 합법 배치·초기간격15.274832m·ActorPreparation PASS, 신규 RGB/IMU/GNSS/Radar callback 각3개, 저장RGB2장, 최초 실제추론1.543301초, ROS2 HELLO/READY PASS. **표적 수평이동0m, junction 진입/통과/이탈 NOT_RUN, 신규RISK0·유효연속성0, 정상 request/Controller.step/consume/apply/readback/ACK 각각0**. 초기 crossing/pedestrian UNKNOWN을 자유공간이나 성공으로 바꾸지 않았다.

직접원인 **CONFIRMED**: frame115043에서 `scenario_runtime.py:release_crossing`의 신호 관측 딕셔너리를 `LifecycleJournal.record(stage,state,**data)`에 `**proof`로 전달해 신호의 `state`와 위치 인자 `OBSERVED`가 충돌. 정확한 오류는 `TypeError:LifecycleJournal.record() got multiple values for argument 'state'`. 신호는 Green·남은8.4초였으나 기록이 parameter release보다 먼저 예외를 내어 release0 유지, SR SpeedAction INVALID/미시작, target speed0/제동 유지. 원격 코어는 준비됐지만 정상 계산에 진입하지 않았다. 별도 안전중단 제동 API→기존 SRtick→다음frame readback **13.986218ms PASS**. 정상 .2초주기 PASS는 **NOT_RUN**이며 CYCLE_DEADLINE 재발 판정의 근거로 사용하지 않는다.

종료 후에만 `signal=proof` 중첩 필드로 한 줄 수정했다. 실제 nested callback의 AST와 **진짜 LifecycleJournal**를 함께 실행하는 집중 검사에서 수정전 동일 TypeError 재현 FAIL→수정후 녹색해제/적색대기/40초 대기중단 PASS. 사후 수정은 **OFFLINE_ONLY**, 실제 재시도0. 실행 전 고유20 Python검사 PASS(최초 map-end 실패 보존), 공식 XSD 및 실제 parser PASS, 새 PowerShell 승인/source/600요청 계약 확인. 통신·Controller·인지·v3계약/.2초/guard.05초 불변. R75/R78/R80/R81 실제 성공은 소급 확대하거나 재시험하지 않음.

실제 WSL/서버/SR/peer/core/인지worker/UAC Apply·Restore 각1. runtime exit1은 실패 그대로 보존; core/인지worker/서버/holder/Apply/Restore exit0, Context/IO 정상, 강제종료0. 동일 World **5841354781114192194**, map load/reload0, settings/weather/view 복원PASS, 신규Actor0·기존Actor 보존, Windows Persistent/Active4/4·WER 초기부재 복원PASS. holder직후Running→독립조회Stopped, 관련프로세스/포트0. 실행 중 source300개 변경0; 실행후 운영수정1파일과 회귀테스트1파일을 별도 판본/manifest/diff로 보존. V1·과거V2·실패원본·기존미커밋·HEAD `e905c75dc44f44325c549273e84308286c946217` 보존. Git commit/push·Notion·설치0.

**M4 INCOMPLETE**. 교차로 합법 배치/초기 센서와 복원은 실측했지만 이동 중 위험→원격정지/전체진입이탈은 이번에 미실행. Ego 접근·양보후출발·보행자·자유공간·M3/M5전체성능도 완료 아님. 다음 단일 작업은 **수정된 신호기록 콜백을 사용하는 동일 R82 교차로 단일시험을 새 승인으로 실행**하는 것. 기존 Run/예산 재사용 금지; R83 기능 구현 없음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-82/`의 FIRST_ERROR.json, FINAL_ASSESSMENT.json, npc-trajectory.jsonl, sensor-risk-to-control.jsonl, implementation-execution.diff, implementation-postactual.diff, preservation.json 및 package/INTEGRITY.json.

---

## 2026-11-03 — 재개81: 이동 교차표적 → 센서 위험 → 원격 정지 제한 actual PASS

**MOVING_CROSSING_LIMITED_ACTUAL_PASS**. 새 Run `m4sr-live3-5745cedcc4544274bd533f31939cbb78` 단1회. 교차표적 **0.632851m 이동·최고5.900869km/h**(상한10), 원격 Controller.step/consume/CARLA full-brake apply/다음frame readback **각19/19**, ACK **57**. 신규 RISK **9개**, 원격 검증 tentative 표면연결 **9쌍**. 최소이동0.1m 확인 frame115453 이후에도 신규RISK **3개(115453/55/57)**·양끝이 이동확인 이후인 연결 **2쌍**, 관측0.300000초를 확보한 뒤 종료했다. Ego 양의 최종throttle0·충돌0. R75 원격 FOLLOW·R78 정지위험 성공은 보존하며 재실행하지 않았다. R79/R80의 이동0m NOT_PASSED는 소급 변경하지 않는다.

이동 실행사본에 공식 SR `VehicleLongitudinalControl`을 명시해 기존 직각 직선기하와 target 제어책임을 일치시켰다. 공식SR/원본XOSC/기존 Ego Controller·v3센서/연속성/시간계약은 불변. 실제 tree 이후 읽기 전용 Action/target command 기록50개: int1해제115439 → `CheckParameter SUCCESS`와 `ChangeActorTargetSpeed RUNNING`115440 → target throttle1 readback115441 → 수평0.1m확인115453. ActorControl 단일소유, 추가tick/target명령 writer0. R80에는 실제Action/target명령 로그가 없으므로 과거0m의 직접원인은 **UNKNOWN**을 유지한다. 확인된 구성 불일치와 이동을 요구하지 않는 조기종료 결함을 수정한 R81 경로가 실제 동작함을 입증했다.

정상주기 BEGIN→END ACK 평균101.777ms/최대155.168ms, .2초위반0·CYCLE_DEADLINE0. 요청→consume최대85.294ms, DDS publish→reply최대25.045ms, core계산최대21.903ms. 요청간격 평균266.129/최대359.732ms(18간격 중.2초초과15)는 별도이며 wall-clock20Hz PASS가 아니다. 정상 종료제동 API·SRtick·readback32.756ms. fault Abort actual은 NOT_RUN. 표적1m/s 설정에 대한 실제 최고1.63913m/s는 상한내였으나 정밀 목표속도추종 검증으로 표현하지 않는다.

WSL/서버/SR/peer/core/인지worker/Apply/Restore 각1·재시도0. runtime/core/worker/서버/holder/UAC Apply·Restore exit0, Context/IO 정상정리·강제종료0. Town02 동일 World2804439743460949759·map load/reload0, settings/weather/view 복원PASS, 신규Actor0·기존111개 보존. Windows 두 규칙 Persistent/Active4/4·WER 초기부재 복원PASS. holder직후Running→독립조회Stopped, 관련프로세스·포트0. 준비 관측의 enum/null은 기존 제한 안에서 공식 RPC가 통과했으며 새 준비수정/자동재시도 없음.

운영변경4파일 `scenario_crossing_scene.py`, `scenario_runtime.py`, `scenario_session.py`, `scenario_termination.py`; 테스트 신규1/수정1. 집중 **고유12 PASS**, 구R79 integration fixture 부적합 오류 및 최초검사/집계오류 원본은 보존하고 PASS로 바꾸지 않았다. 공식 XSD terminating검증과 실제 runtime parser PASS. 실행소스295·테스트18·helper6 사본/해시 및 actual454파일 보존, 실행후 운영변경0. V1·과거V2본문·기존미커밋·HEAD `e905c75dc44f44325c549273e84308286c946217` 보존, Git commit/push·Notion·설치0.

**검증 한계:** Ego 정차 상태에서 움직이는 표적의 센서 위험/보수적 표면 대응→원격정지 기능만 PASS. 객체ID/물체속도/이탈·자유공간·자동재출발, Ego 이동중회피/제동거리, 보행자actual, M3/M5전체성능은 미완료. GT는 배치·안전·독립이동/종료평가에만 사용하고 정상센서/원격코어에 주입하지 않음. **M4 INCOMPLETE**. 다음 작업은 기존 위험정지 경로를 재사용한 보행자 관측 producer의 실제 연결 범위를 좁혀 구현·검증하는 것; 추가actual은 별도승인.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-81/`의 FINAL_ASSESSMENT.json, scenario-action-evidence.json, actual-feature-provenance.json, analysis-01/cycle-timing.json, implementation-final.diff, preservation.json, package/INTEGRITY.json.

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

## 2026-11-03 — 재개80: 실제 원격 정지 6주기·신규 RISK3/연결3, 표적 이동0m로 전체 NOT_PASSED

**MOVING_CROSSING_LIMITED_ACTUAL_NOT_PASSED / ACTUAL_PARTIAL_NOT_PASSED**. 새 Run `m4sr-live3-0b317a7bb45648abace761132d928625` 단1회. 교차표적 수평 이동 **0m**(필수≥0.1m), 신규 원격 RISK **3개**(115774/115776/115778), 원격에서 이전 센서 원본과 재검증한 tentative 표면 연결 **3개**, Controller.step/consume/동일 정지 proposal CARLA apply/다음frame readback **각6회**, 정상 ACK **18회**. 최초 기능 실패는 최종 이동량 평가이며 runtime 예외는 없었다. 정지표적 범위의 센서 연속성·원격 정지는 실측했지만 **실제 움직이는 표적의 위험/연속성 검증은 미완료**다. 모든 정리·원복 PASS. GT는 독립 배치·안전·이동평가 전용이고 원격 판단/표면 연결에 주입하지 않았다.

실제 요청115773~115778, 확인115774~115779. base2.777777778m/s→RISK 제약 target0, 원격 throttle0/brake1/steer0와 실제 적용/readback 동일. 마지막115778은 실제 LeadSelection exists=false/on_route=false인데도 v3 `VALID_CONFLICT_STOP`에서 crossing RISK를 검증하여 원격 정지 완료: R79의 FOLLOW 선행차 전제 결합 해소를 실제 확인했다. v1/v2 선행차 전제는 유지. 준비캐시115772는 별도 seed이고 신규3개로 세지 않으며 캐시115774/115776 재사용도 신규로 세지 않았다. 연결은 객체ID·이동·이탈증명이 아닌 보수적 센서 표면 대응이며 거리0.273163/0.215123/0.289563m, 기존0.75m 문턱 유지. 정지표적임에도 연결 가능하므로 연결수로 표적 이동을 주장하지 않는다.

이동해제는 frame115772에서 정수1과 공식 `ParameterRef` 숫자 비교 true를 기록했다. 이것은 **현지 비교 probe**이며 실제 SR `CheckParameter` 노드/SpeedAction/target controller 실행을 증명하지 않는다. 관측 GT9표본115771~115780의 x/y는 동일, 최대3D속도0.003038m/s는 수직안착이다. 센서 종료조건 RISK3·연결2가 충족되어 이동해제 후0.35simulation초에 `CONFLICT_STOP_COMPLETE`, 최종GT0.4초에 종료했다. 현재 종료조건에 표적이동 필수조건이 없는 사실은 CONFIRMED; 관측창이 짧아 출발 전 종료됐는지, SR Action/controller 전달이 미진입했는지는 **UNKNOWN**. 실제 target command/gear 및 tree상태가 저장되지 않아 추측 수정하지 않았다. 공식 SR/원본XOSC 수정·actual재시도0.

정상 BEGIN→END ACK 평균84.470375ms/최대89.993369ms, .2초 위반0·CYCLE_DEADLINE0. 요청생성→consume최대37.313867ms, publish→reply최대16.355178ms, core계산최대14.544593ms. 요청간격 평균282.831226/최대354.619797ms, 5간격 중.2초초과3은 별도 기록: wall-clock20Hz PASS가 아니다. 정상 종료제동 API·SR tick·readback37.042140ms. fault Abort actual은 NOT_RUN(정상 종료제동과 구분). 최종 양의 throttle0·충돌0. 표적 종방향제어·Ego FOLLOW주행·회피주행·보행자actual·CLEAR/자동재출발은 이번 검증 범위 밖이다.

WSL/서버/SR/peer/core/인지worker/Apply/Restore 각1, 자동재시도0. runtime/core/인지worker/서버/holder/Apply/Restore **exit0**, Context/IO 정리PASS·강제종료0. Town02 World5013176480648288955 동일, map load/reload0, settings/weather/view 복원PASS, 신규Actor0·기존111개 보존. Windows 두 규칙 Persistent/Active Store4/4·WER 초기부재 복원PASS. holder직후Running→독립목록조회Stopped, 관련프로세스·2000~2002연결0. 준비 중 enum/null 포트 관측이 불완전했지만 기존 제한 안에서 RPC 준비를 통과해 실제 시나리오 진입. 별도 사용자 준비 질문0, 실제 OS UAC 승인 수행. 종료 후 첫 제한환경 WSL목록조회 access-denied는 보존하고 읽기전용 권한 조회 exit0으로 확인했으며 신규기동 없음.

최소 변경 운영7파일: scenario_continuity.py의 구역내 유일한 측정표면군집(≥3점)·선택점 provenance·v3 stop-only 검증, ros2_contract.py의 v3 nullable/absent/off-route 보존, m3_follow.py/ScenarioCoreBridge의 route base→위험제약→Controller.step1, ScenarioSession/ScenarioActuation의 stop-only readiness 및 응답검증, scenario_runtime.py의 정수해제 readback. 기존 Controller/인지모델/PI·기한·phase·공식SR·원본XOSC 유지. 오프라인Python 고유18 PASS(24실행, 중복6, 최초fixture오류4/후속fixture오류2 보존), R75저장첫6·R78전체6 명령/target/직렬화/direct상태동일, R79저장4신규표면 링크0→3 및 실패frame113829 정지연결. 저장재생의113829 Ego는 이전Ego에 시계정합을 맞춘 대역이며 과거실측으로 표현하지 않음. 실제 추가추론은 이번 승인된worker만, 저장재추론0.

실행소스295·테스트17·helper6 스냅샷/해시, actual원본436파일 보존. 실행 중 및 종료 후 운영소스 변경0(READY전·정리후 검증; 순간변경 탐지 보장 아님). V1·과거V2본문·R75/R78성공·R76/R77/R79실패·기존미커밋/HEAD 보존. Git commit/push·Notion·설치0. **M4 INCOMPLETE**.

다음 작업 하나: SR의 교차표적 SpeedAction→target controller 실제명령·이동 연결을 확인하고, 이동조건 충족 전 정지센서 기준만으로 시험이 끝나는 경계를 보완한다. Ego 제어입력에 GT를 넣지 않고 독립 시험완료/평가 조건으로만 구분해야 한다. 추가 actual은 새 승인 필요. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-80/`의 FINAL_ASSESSMENT.json, FIRST_ERROR.json, actual-feature-provenance.json, analysis-01/cycle-timing.json, preservation.json, package/INTEGRITY.json.

---

## 2026-11-02 — 재개79: 실제 단일시험 NOT_PASSED, 정지명령 5주기·표적 이동 0m

**MOVING_CROSSING_LIMITED_ACTUAL_NOT_PASSED / ACTUAL_FAILED**. 새 Run `m4sr-live3-2d90fa5cc7434a65a74010e9ff8a3ef5`. 실제 센서→DDS→원격 Controller.step→consume→동일 정지 proposal CARLA apply/readback **각5회**(입력113824~113828, 확인113825~113829), 정상 완료 ACK15. 제6주기 PARK/BEGIN ACK2 이후 codec에서 차단되어 총 ACK17이며, 제6요청 publish/step/consume/apply는 없다. 최종 양의 throttle0. 원격 base2.777777778→target0, throttle0/brake1 유지.

독립 GT의 교차표적 수평 이동량 **0m**. 작은 3D 속도최대0.003038m/s는 수직 안착이며 교차이동이 아니다. 따라서 **A 이동표적RISK 실패 / B 신규측정 연속성0연결 실패 / C 정지표적 위험→원격정지 5주기 PARTIAL / D CLEAR·자동재출발 NOT_RUN / E 보행자actual NOT_RUN**. 원본 신규 RISK 측정113823/113825/113827/113829 중113823은 준비캐시,113829는 DDS 전 차단; 원격에서 신규로 소비된 것은113825/113827 **2개**다. R78 저장자료 오프라인 2연결을 이번 actual로 세지 않았다.

확인된 결함 세 가지: ① 새 이동해제값 문자열 `'1'`이 공식 SR `CheckParameter`의 숫자 비교를 통과하지 않아 실제 표적이 출발하지 않음. **actual 종료 후에만** `scenario_runtime.py`의 해당 값 한 줄을 정수 `1`로 수정, 공식 클래스 실제 AST 본문으로 수정전 RUNNING/수정후 SUCCESS 확인2 PASS. 재실행0. ② bbox에 연결된 전체 Radar 표면 평균이 배경 반사점 영향으로0.964/1.154/2.041m 변동하여0.75m 연속성 문턱을 초과. 점은 객체중심·실제 이동으로 해석하지 않았고 문턱완화 없음. ③ frame113829는 crossing RISK가 있지만 기존 LeadSelection route rejection 후 `_scenario_selection`의 `scenario request requires a valid on-route sensed lead`에서 안전중단. 이 FOLLOW 선행차 전제와 교차위험 정지전용 입력의 결합은 아직 수정하지 않음.

정상 BEGIN→END ACK 최대87.778192ms/평균80.078957ms, .2초 위반0·CYCLE_DEADLINE0. 원격계산최대13.421580ms, 요청생성→consume최대36.600397ms, publish→reply최대16.344733ms. 요청간격은 평균263.245499/최대353.539608ms(4간격중.2초초과2)로 별도 기록; wall-clock20Hz PASS 아님. Abort 제동 API·SR 소유 tick·다음frame readback **8.536784ms**. 초기ActorPreparation·실제GNSS/IMU/RGB/Radar 준비PASS, 최초RGB1.428943s.

WSL/서버/SR/peer/core/인지worker/Apply/Restore 각1회, 재시도0. **runtime/SR exit1은 실패 그대로**, core/인지worker/서버/holder/Apply/Restore exit0, Context/IO·소유프로세스 정리PASS, 강제종료0. Town02 World5587789022267152253 유지·map load/reload0·settings/weather/view 복원PASS, 신규Actor0/기존111개 보존. Windows Persistent/Active Store4/4·WER 초기상태 복원PASS. holder직후Running→독립조회Stopped; 관련프로세스·포트0. 안전 종료·원복 성공을 기능성공으로 세지 않는다.

구현: opt-in `moving_crossing_stop_v1`/`autonomy.scenario.crossing.v3`, 측정frame/time·범주·bbox·표면점의 tentative 연속성 근거와 원격 독립 확인, SR 소유 이동Action/독립 기하·안전평가 연결. 확정객체ID·GT 제어입력·CLEAR·출발허가 생성 없음. 기존v1/v2·R75 FOLLOW·R78 producer·Controller·.2초/.05초 계약 유지. 집중Python 고유19 PASS(20실행, 최초fixture오류1 및 재검사1 원본보존), PS진입3 PASS, R78 저장3프레임/5요청 원본command·target/v2wire 동일 및 direct Controller상태 동일. 공식XSD·설치지도 기하검사PASS. 사후 숫자형 수정2검사는 별도이며 actual 검증이 아니다.

실행당시295운영소스·16테스트·helper6는 `pre-execution-snapshot-final/`, `pre-execution-helpers-final/`에 보존; READY전/정리후/사후수정직전 해시동일. 현재운영소스는 사후한줄수정으로 실제판본과 다르며 `post-actual-repair/` 및 `source-manifest-after.json`으로 구분. 순간 파일변경 검출을 보장한다는 뜻은 아님. R75/R78 성공·R76/R77 실패·V1·이전문서본문·미커밋 보존, 승인소진. Git commit/push·Notion·설치0. **M4 INCOMPLETE**.

다음 작업: 교차위험 정지전용 v3 입력에서 FOLLOW 선행차 전제와 분리할 최소 경계 및 배경반사점에 흔들리지 않는 센서 표면 연결을 저장원본으로 보완한다. 사후 이동신호 수정의 actual 효과는 미검증이며 다음 actual은 새 승인 필요. 이번 시도는 종료, 사용자 필수 원복작업 없음. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-79/`의 FINAL_ASSESSMENT.json, FIRST_ERROR.json, actual-feature-provenance.json, analysis-01/cycle-timing.json, preservation.json, package/INTEGRITY.json.

---

## 2026-11-02 — 재개78: 중복 bbox 위험 근거 보완 및 실제 원격 정지 PASS

**CONFLICT_REMOTE_STOP_LIMITED_ACTUAL_PASS**. 새 Run `m4sr-live3-78e4a307865b44cfbc5818e6fb0583bb`. 실제 신규 RISK3프레임(118411/118413/118415), UNKNOWN0, 요청·Controller.step·consume·CARLA apply/readback **각6회**, ACK18, 양의 최종 throttle0. 최초 캐시118409와 stride 재사용3요청은 새 측정3개에 포함하지 않았다. 기존 정지표적의 차량범주 표면 점105개(38/28/39)가 FEATURE_LEVEL_MULTI_BBOX 출처로 고정 구역 안에 확인됐다. 전체 raw index/label/confidence·대표 선택·RGB해시→v2 packet reason→원격 CONFLICT_RISK_STOP 연결 PASS. base2.777777778m/s→target0 및 원격 정지proposal(throttle0/brake1) 그대로6회 적용·다음frame 확인; SR 강제덮어쓰기 없음.

BEGIN→END ACK 최대86.649280ms/평균85.431262ms, .2초 위반0·CYCLE_DEADLINE0. 원격 계산최대14.418609ms, 요청생성→consume최대38.516883ms. 요청간격은 별도 평균293.513260/최대370.685829ms(5간격중.2초초과3)로 wall-clock20Hz PASS가 아니다. 정상terminal 제동38.004469ms 확인; fault Abort는 이번 actual NOT_EXERCISED(.2초 계약 유지).

운영변경은 `conflict_observations.py`의 `_measure/collect` 한 파일: 모든 매칭이 같은 crossing/person 범주일 때 최고confidence→최소rawindex 대표에 점1회 기록. 혼합범주·미지원라벨은 계속제외, 검증객체ID/footprint/Cartesian속도/자유공간을 생성하지 않는다. v2코덱·Controller·R75 FOLLOW·Launcher/WSL/UAC·안전기한 불변. 고유Python16+PS진입3 PASS. 첫 검사수집오류3(경로·메서드명)와 사후 정상종료시각집계오류는 원본 보존/해당 도구만 수정. R77 저장자료 실제producer 재생10신규RISK/360점·codec/core19회(step1), 모델추론0; 과거R77 actual FAIL을 대체하지 않음.

WSL/서버/SR/peer/core/인지worker/Apply/Restore 각1회·재시도0. runtime/core/worker/서버/holder/UAC exit0, Context/IO 정상. Town02 World17561654677967149408 유지·map load/reload0·settings/weather/view 복원PASS, 신규Actor0/기존111개 보존. Windows Store4/4·WER 초기부재 복원PASS; holder직후Running→독립조회Stopped, 관련프로세스/포트0. 운영292소스·테스트15·helper6 실행전후동일. 승인소진, Git/Notion/설치0.

R75 성공·R76/R77 실패/V1·과거문서본문 보존. 이번은 정지표적의 표면RISK→원격정지 기능 검증이다. 실제 이동교차차량 양보·보행자 횡단·제동거리·tracking/CLEAR/자동재출발 NOT_RUN/미완성, **M4 INCOMPLETE**. 다음 단일기능은 기존 정지제약을 유지한 교차차량/보행자 실제관측 연속성·이탈근거 producer 연결이며 실제 실행은 별도승인. 현재 사용자 필수 복구작업 없음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-78/` FINAL_ASSESSMENT.json, actual-feature-provenance.json, analysis-01/cycle-timing.json, FIRST_ERROR.json, preservation.json. 통합ZIP과 CRC/멤버SHA256 검증은 package/INTEGRITY.json 참조.

---

## 2026-11-02 — 재개77: 정지표적 위험→원격정지 ACTUAL_FAILED

Run `m4sr-live3-2a35ad833bd14f33a572e0c957cc4379`. R76 운영소스292개·테스트14·helper6 유지, 재구현/과거61검사·R75재주행0. 명시적 사용자 승인으로 공식 단일흐름만 수행했고 준비/실행 중 병행분석Python0. 실제 계수: {"new_risk_count": 0, "actual_cycles": 20, "controller_step": 20, "consume": 20, "normal_apply": 20, "normal_readback": 20, "phase_ack": 60, "positive_final_throttle": 0}.

실제 .2초 주기최대104.462972ms/위반0, UNKNOWN 이유로 양의base2.777777778→0 제약20회. RISK0의 원인은 중복 bbox의 모호성 제외로 구역내 지지점이 없었기 때문(CONFIRMED); 정책변경 없이20요청 상한에서 Abort제동37.563748ms 확인. 정상RISK완료는 FAIL. 첫 파생분석의 Abort시작키 오류와 지지점전체0 과도한 assertion은 원본 보존 후 analysis-02에서 수정, 운영변경/actual재시도 없음. 자세한 최초오류는 ROOT_CAUSE/FIRST_ERROR 참조. 다음은 저장근거로 중복 가설과 실제객체 중첩을 구분하는 producer 연결의 최소 보완이다.

Windows=RESTORED_READBACK_PASS, Apply/Restore exit=0/0, 서버exit=0, holderexit=0, 최종WSL=Stopped. 실제 World/Actor/제동·시간 판단과 최초오류는 아래 R77 FINAL_ASSESSMENT·원본 참조. 실행하지 못한 단계는 NOT_RUN이며 프로세스 종료를 World복원으로 간주하지 않는다. 실제재시도0, 소스동결 전후동일, Git/Notion/설치0.

R75 실제FOLLOW 성공·R76 실패 원본 유지. 이번 범위는 기존 정지표적의 센서표면 RISK→원격 정지에 한정한다. 실제 교차차량/보행자 이동회피·CLEAR/이탈·자동재출발 NOT_RUN, M4 INCOMPLETE. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-77/` FINAL_ASSESSMENT.json·cycle-timing.json·preservation.json 및 package/CARLA_M4_R77_CONFLICT_REMOTE_STOP_EVIDENCE.zip.

---

## 2026-11-02 — 재개76: 위험 관측→원격 정지 구현, 실제 준비 차단

**CONFLICT_REMOTE_OFFLINE_READY_ACTUAL_PREFLIGHT_BLOCKED**. 새 `conflict_stop_diagnostic_v1`/v2 packet으로 RGB/Radar 표면 위험 근거·원본 frame/time/source/4-origin·구역 hash를 전달하고 기존 FOLLOW base target에 정지 제약 후 단일 Controller.step을 호출한다. stride2 원래 관측 유지, RISK/UNKNOWN 구분, actual_ready=false·근거없는CLEAR/자동재개 금지. 정상 stop proposal 그대로 apply/readback, 새 RISK≥3·최대20요청 종료 연결. 일반 FOLLOW/기존v1/direct·안전기한 불변.

집중 고유61 PASS(Python58+PS3), 총77실행/중복16·FAIL0. 기능OFF R75 저장167입력 command/target 원본 동일·v1 wire/Controller 상태 변경전후 동일(오프라인 재계산). 운영21파일 변경; 실행직전292소스/14테스트/6helper 및 사후해시 일치. float stride간격 roundoff는 producer 비교에만1e−7 허용, 정상CYCLE/Abort .2초·guard .05초 불변.

조건부 승인 실제 Run `m4sr-live3-aea13825ee9e4349b848e83e114eb813`: WSL1/Apply1/서버1/Restore1. 서버 준비114.2587362초에 추가Python2개로 `UNEXPECTED_RELATED_PROCESS`; RPC/SR/ROSpeer/core/인지worker0. 위험요청·step·consume·apply/readback·새RISK·ACK **모두0 / actual NOT_RUN**. 제가 준비 대기 중 분석파일을 생성한 Python과 시각·경로가 일치해 병행 작업 간섭 LIKELY(명령줄 미수집); 앞선 불완전 포트 State의 원인은 UNKNOWN. 보호검사 유지·재시도0.

서버exit0·충돌기록없음·강제종료0. Apply/Restore/holder exit0, 방화벽 두Store4/4·WER 초기부재 readback PASS. holder직후Running→후속독립UbuntuStopped·관련프로세스/포트0. World RPC 복원은 NOT_VERIFIED, Actor/sensor 생성 NOT_RUN. 소스수정과 actual결과·원복을 구분한다.

R75 actual FOLLOW PASS/167회와 과거 실패 유지. 실제 교차차량/보행자 회피·이탈·자유공간·재출발 미완료, M4 INCOMPLETE. 다음 한 작업은 사전분석파일 준비 완료·준비중 병행Python 금지 조건으로 같은 좁은 RISK→원격정지 진단의 새승인1회. 이번 추가actual/설치/Git/Notion0.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-76/`의 README, assessment, ROOT_CAUSE, implementation.diff, test-summary-complete, preservation 및 통합 package/CARLA_M4_R76_CONFLICT_REMOTE_STOP_EVIDENCE.zip. 원본·V1/V2본문·기존미커밋 보존.

---

## 2026-11-02 — 재개75: 실제 원격 Controller 정지선행차 FOLLOW PASS

**REMOTE_FOLLOW_LIMITED_ACTUAL_PASS**. Run `m4sr-live3-5e473b51dedf4c3d8830c7b4f473a6d5`. 새 명시 scope에서 센서→DDS→원격 ScenarioCoreBridge/Controller→consume→CARLA 정상 명령→다음frame readback **각167회**, ACK501, 양의 throttle167회. CRUISE39/FOLLOW128 모두 포함, local fallback0. 입력117520~117686, readback117521~117687.

전진6.886383m, 주행GT최고8.513208km/h(센서8.483643), 최소/최종gap3.109620m, 충돌0. 정상 센서·GT≤.2m/s hold1.000000015초 후 terminal fullbrake 확인37.187578ms/GT .001216717m/s. 정상 감속은 throttle감소(정상brake0)였으며 8.35초에 정상종료; 18초만료/Abort actual은 NOT_EXERCISED.

새 remote profile 정상CYCLE.2초 실제167/167 준수, 최대70.288349ms·CYCLE_DEADLINE0. 요청생성→consume최대17.759526ms. 요청발행 간격은 평균214.273230/최대324.996356ms로 별도이며 wall-clock20Hz PASS가 아니다. simulation dt.05 유지. R67 READY전/정리후 해시검증 PASS. 센서callback각171/저장RGB169, 기존 유효 전방관측 재사용 유지.

RPC0.9.16/Town02/World3040864637875519956 A~E동일·load/reload0·ClearNoon·settings/weather/view복원 PASS. 신규Actor0/기존111개 보존. runtime/core/worker/서버/holder exit0·강제종료0·Context/IO PASS. Apply1/Restore1 exit0·독립Store4/4·WER부재 PASS, 최종UbuntuStopped·프로세스/포트0.

운영10파일 최소수정, 집중고유16PASS; Controller/PI/센서/모델/direct/R74 brake-only/공식SR/원본XOSC 보존. 실행290소스·4테스트·6helper 동결. 최초 도구검토 거부 후 새 직접승인으로 실제1회만 실행; 승인소진·재시도0. 분석01 중복메타행 assertion과 분석02수정은 사후 파생작업이며 실제재실행 아님. 과거실패/V1/V2/R74원본 보존.

**M4 INCOMPLETE**. 한 정지선행차 조건의 원격 FOLLOW 성공을 M3/전체안전·20/35km/h 완료로 확대하지 않는다. 다음 단일기능은 기존 M3 교차차량·보행자 관측을 원격 코어 계약에 연결(근거없는CLEAR 차단), actual 별도승인. Git/Notion/설치0.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-75/` README.md, assessment.json, cycle-timing.json, preservation.json, 통합 package/CARLA_M4_R75_REMOTE_FOLLOW_EVIDENCE.zip 및 INTEGRITY.json.

---

## 2026-11-02 — 재개74 continuation-03: Windows 복구 및 실제 CARLA–ROS2 무가속3/3 PASS

**LIVE3_FUNCTIONAL_V2_3_OF_3_PASS**. Run `m4sr-live3-4ed30fa37b8645f4a4ffda05ecc0c9a7`. R73 복구 전 새 조회 미복구 확인 후 신규 복구 UAC1회(PID15036 exit0), 독립 Store4/4·WER 부재 PASS. 이어 미사용 R74 단일시험을 공식 경로로 수행했다. 실제 센서→DDS→원격 Controller.step→consume→CARLA full-brake apply→다음 frame readback 각3, phase ACK9. 양의 최종 throttle0. 입력114260~114262→readback114261~114263.

BEGIN→END ACK 65.968554/64.686513/57.987422ms, 요청생성→consume 약13.05~13.28ms. CYCLE_DEADLINE 재발0. 실행 프로필은 functional_v2(10초); strict.2초는 측정상3/3 충족일 뿐 별도 strict 실행 PASS가 아니다. Abort NOT_EXERCISED; 정상terminal 제동35.909986ms 별도 확인. 기존 유효 전방 관측 재사용(age.05/0/.05초)을 유지했으며 새 RGB 추론3회로 표현하지 않는다.

RPC0.9.16/Town02, World8593303002402161950 A~E 동일·load/reload0·ClearNoon·settings/weather/view 복원 PASS, 신규Actor0. runtime/core/인지worker/서버/holder exit0·Context/IO PASS·강제종료0·관련프로세스/포트0. 시험 Apply/Restore 각1회 exit0·독립원복4/4 PASS. Ubuntu 최초Stopped→holder직후Running→후속독립Stopped. 기존290 운영소스/3테스트·6helper 동결 확인, 새 운영수정·재검사0.

관찰 NOT_CONFIRMED/명시적 면제 유지. 과거 실패·PARTIAL 원본/V1/V2/미커밋 보존. R74 실제예산 소진·재시도0, 원격 가속/FOLLOW 이번NOT_RUN, M4 INCOMPLETE. 다음은 별도 지시·승인 하 원격 출력의 제한된 FOLLOW 연결/시험. 사용자 수동복구 불필요.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-03/`의 README.md, assessment.json, cycle-timing.json, preservation.json. 통합ZIP은 같은 경로 package/CARLA_M4_R74_RECOVERY_AND_LIVE3_CONTINUATION03.zip, 최종크기/해시/CRC/누락은 package/INTEGRITY.json. 추가 실제 실행 없음.

---

## 2026-11-02 17:48 KST — 재개74 continuation-02: 현재 Windows 미복구 확인

**PARTIAL_WINDOWS_RESTORE_PENDING; 실제 정상0/3, step/consume/apply/readback/ACK 각0.**
17:48:23 KST 새 읽기 전용 조회(exit0)에서 R73 정확한 두 방화벽 규칙의 Persistent/ActiveStore 초기값 일치0/4, 앱 WER 잔존을 확인했다. 과거 조회/영수증 부재를 현재 증거로 대체하지 않았다. 자동 UAC/Restore·새 WSL/CARLA/SR/DDS/추론0. 기존 R74 단일시험 예산 미사용, 실제 Run/영수증 미발급.

운영 소스290개·최종 테스트3개 해시 동일; continuation-01 국소4+연결2+관찰면제2 결과 재사용, 재검사/운영 수정0. 기능진단v2/strict.2초 NOT_RUN·Abort NOT_EXERCISED, M4 INCOMPLETE. 사용자 대화형 관리자 PowerShell의 기존 백업 원복 명령을 안내했다. 현재 복구가 확인되기 전 실행 금지. 기존 V1/V2 본문·R73 실패·이전 ZIP 보존.

근거/복구 명령/새 PARTIAL ZIP: `results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-02/`의 README.md, windows-readback-current.json, RECOVERY_ACTION.md, package/INTEGRITY.json. 이전 결과를 덮어쓰지 않고 누적했다.

---

## 2026-11-02 — 재개74 이어가기: 문맥 결함 수정·연결 리허설 통과 / Windows 원복 대기

**PARTIAL_WINDOWS_RESTORE_PENDING, 실제 정상0/3·Controller.step/consume/apply/readback/ACK0.** 현재 운영소스는 R73 종료후 manifest290개와 동일하다. 테스트 Render-OfflineText의 전체명령 치환 시 원본 PSScriptRoot/PSCommandPath 누락을 최소수정했고 PowerShell7.6.5 국소4+저장R71/R73 연결2+관찰미확인 면제 연결2=이번8사례 PASS. 실제 helper/session writer·consumer·RPC→창→SR argv→Python 준비검사를 연결했고 외부 OS·native 동작은 대역이다. native Linux/ROS/CARLA 및 기능진단10초·strict.2초·Abort 실측은 NOT_RUN/NOT_EXERCISED. 전체회귀·새설계0.

17:20:14 KST 독립 조회에서 재개73 정확한 TCP/UDP 두 규칙(Persistent/Active)과 앱WER 원복 미완료. 사용자가 기존 관리자 PowerShell 명령을 실행해야 하며 readback 결과는 prepare-attempt-01/restored-readback.json이다. 코드기준/백업을 대조한 명령은 채팅에 안내했고 자동UAC0. 원복 전 WSL/Apply/CARLA/DDS 금지. 재개74 조건부 실제1회 예산은 미사용이며 새 actual Run/사용영수증0; 과거 소진 승인은 재사용하지 않는다.

추가지시에 따라 이미 승인된 범위의 관찰 준비 재질문을 하지 않고 기존 명시적 면제 경로를 사용하며 observation_ready=false/NOT_CONFIRMED를 유지한다. 정식 OS/도구 권한·제동·소유권·원복 조건은 유지한다. 각 시도 후 원본/실행판본/해시/누락을 포함한 진단ZIP을 제공하고 원복 대기는 PARTIAL로 표시한다. 이 규칙을 AGENTS.md에 반영했다.

기존 R74 rehearsal01~06 오류/중간PASS, R73 실패·V1·과거본문·미커밋 보존. 원래06 빈Path 직접인과는 full stack 부재로 LIKELY, 정적누락/현지동일식 재현은 CONFIRMED. 원복 후 기존 승인 범위의 실제폴더 고정·v2 단일시험으로 이어간다. 새 M3/M5·설치·Git/Notion0, M4 INCOMPLETE.

근거: results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-01/README.md, assessment.json, context-01/, rehearsal-07/, rehearsal-08-waiver/, implementation.diff, windows-readback-before.json. 로컬 PARTIAL ZIP: 같은 폴더 package/CARLA_M4_R74_PARTIAL_CONTINUATION01.zip (최종 해시는 외부 INTEGRITY.json). 기존 ZIP을 덮어쓰지 않는다.

---

## 2026-11-02 — 재개73 종료: 실제0/3·RPC World ID 전달 수정 / Windows 원복 미완료

**LIVE3_PREFLIGHT_BLOCKED, 정상0/3·원격 Controller.step/consume/apply/readback/ACK0. 기능진단10초·strict.2초 NOT_RUN, CYCLE_DEADLINE/R67효과 NOT_VERIFIED. M4 INCOMPLETE.** 새 직접승인 Run `m4sr-live3-459060134e8440b1b9df1ec3a20f19f8`에서 공식 알림 writer→동일consumer의 WSL전/UAC직전검사 PASS, WSL1·UAC Apply1(exit0)·CARLA1 실행. 실제 읽기전용RPC는0.9.16/Town02/World17857865849068118606,0.044266911초·변이호출0으로 성공했지만 PowerShell `[long]` 전용검사가 BigInteger를 거부하여 `RPC_RESPONSE_BINDING_INVALID`, SR진입전 차단. DDS/인지/센서/차량명령0. 새 actual 성공으로 확대하지 않는다.

**우선조치: Windows 설정 원복 필요.** 최초 Restore와 별도 직접승인 추가Restore가 각1회 OS취소반환, 관리자자식PID/exitcode 없음. 창 표시/사용자조작 UNKNOWN. 15:22:08 KST 독립조회에서 Persistent/ActiveStore의 CARLA TCP/UDP 두 규칙 제한과 앱별WER Type1/Count2 잔존. 추가자동요청0. 정확한 대화형 관리자 PowerShell 원복명령은 `results/analysis/2026-10-12-m4-system-integration/resume-73/WINDOWS_RESTORE_REQUIRED.md`. 기존 before.json을 사용하며 복구·독립readback 전 새 실제시험 금지. 실패 원본/영수증을 성공으로 덮어쓰지 않는다.

서버/감독기 exit0·강제종료0, import2/readonlyRPCchild/holder exit0, holder STOP LF. 초기Ubuntu Stopped→종료직후Running→독립Stopped, 소유PID/관련프로세스/포트0. Actor생성0, World/settings/weather/view/Actor복원과 실제제동은 NOT_RUN. 전체 preparation exit1과 자원반납을 구분.

이번 구현은 알림9필드·Run/승인/source/helperSHA·UTF8·UTC문자형을 공식 writer/consumer에서 검증하고, 종료후 `m4_rpc_preparation.ps1:Test-M4RpcWorldId/Invoke-M4RpcPreparation` 및 `m3_pi_window.ps1:Assert-M4WindowRpcEvidence`에 정확한 uint64 정수 검증을 공통 연결했다. 숫자값을 double/string으로 변환하지 않고 null/bool/소수/음수/범위초과를 차단. Run/PID/지도/버전/시간/포트 보호·원격코어·시간정책·direct/FOLLOW는 유지. 실제 동결290소스/6helper 불변 확인후 종료후 수정2파일 분리; 수정 actual 재실행0.

최종 고유65 PASS(실행91/중복26/최초UTC검사FAIL1 보존), 종료후 영향검사49 PASS. 저장 실제 큰ID로 수정전거부→수정후RPC/창/JSON정밀도 보존을 확인했다. 대역 PASS는 actual아님. 과거R71 raw332/R72 raw51 hash불변, V1/이전본문/미커밋 보존. 신규M3/M5개발·전체회귀·Git/Notion/설치0. R19실패/R28directFOLLOW PASS/R56C7 PASS 유지.

다음 단일 개발목표는 **Windows 복구 확인 후 새승인으로 수정된 전달 경계를 통과한 실제 센서→원격Controller3주기**. 이미 완료한 수정/전체회귀를 반복할 필요 없음. 근거 `resume-73/FINAL_RESULT.md`, assessment.json, cycle-timing.json, test-summary.json, ROOT_CAUSE.md, final-independent-readback.json, execution-frozen-source-verification.json, source-manifest-final.json(실행본), source-manifest-post-execution.json(종료후), preservation-final.json.

---

## 2026-11-02 — 재개72: 실제0/3·UAC 알림 형식 차단 / v2 오프라인·M3 연속성 연결

**LIVE3_PREFLIGHT_BLOCKED, 실제 정상0/3·Controller.step/consume/apply/readback/ACK0. FUNCTIONAL_DIAGNOSTIC/STRICT_CYCLE NOT_RUN, CYCLE_DEADLINE 및 R67효과 NOT_VERIFIED.** Run `m4sr-live3-dd03a5daaec64769be063d3f3065bc54`에서 WSL신규1·Plan/import2 PASS(Context0), 이후 Codex 작성 알림JSON의 `RunId`와 공식consumer의 `run_id` 불일치로 StrictMode 예외가 발생했다. UAC/서버/RPC/SR/DDS/인지/차량명령0이며 OS승인취소나DDS실패가 아니다. 원본수정·자동재시도0, WSL예산소진·Run재사용금지.

holderSTOP LF exit0, import2 exit0, 소유PID잔존0. 초기Stopped→종료직후Running→14:43:57 KST 독립Stopped. 방화벽/WER **UNCHANGED_NOT_APPLIED**, Actor/World복원·서버exit·차량제동 NOT_RUN. 실행소스290/helper6 불변확인 후 종료 이후 변경을 분리했다.

실행 전 functional_v2의 정상CYCLE/요청10초를 peer/core/Phase/pending/consume에 일관되게 연결하고 기존strict.2초·Abort.2초·guard.05초·600/20초·센서유효성·가속0를 보존했다. v1/default/direct/FOLLOW/C7 기본은 불변. R71RPC→창→SR 보호경계 및 저장actualproof PS검사PASS이나 이번 actual은 그전차단. 종료후 기존delivery도구에 정확한 `write_uac_notification`/`--notify-uac`를 추가, 실제consumer오류재현과 수정대역PASS(실제재실행0).

별도 `experiments/m3_conflict_tracking/`에 현재RGB/Radar 관측의 잠정후보ID 연속성, 독립footprint/명시적free-space 입력검증, 같은ID 이탈관측→기존ConflictCore/Controller 연결을 구현했다. 관측소실을CLEAR로처리하지 않으며 실제footprint/free-space생산·실제ID정확도는미검증. actual_ready=false, Runner활성화0. 고유80개 최종PASS(실행89/중복9, 최초테스트참조오류3원본보존). M5PREFLIGHT_BLOCKED/eligible=false, 성공률분모0. 기존136전체/C7/threaded163재실행0.

다음 핵심은 **새승인+공식알림writer로 실제센서→원격Controller3주기**. M4 INCOMPLETE, 기존R28직접FOLLOW PASS와원격actual미완료구분. V1/과거본문/raw/미커밋보존, Git/Notion/설치0. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-72/FINAL_RESULT.md`, assessment.json, source-manifest.json(실행동결), source-manifest-post-execution.json(알림수정후), preservation-final.json.

## 2026-11-02 — 재개71 종료: 실제 RPC 준비 PASS / 창 표시 경계 차단 / M3 센서 생산기·M5 적격성 연결

**LIVE3_PREFLIGHT_BLOCKED, 정상0/3·원격 Controller.step0·consume/apply/readback/ACK0**. 새 직접 승인 Run `m4sr-live3-12455ac5c84b4f479c706096dad93bb5`에서 WSL1·UAC Apply/Restore 각1(exit0)·CARLA1을 실행했다. R70 새 읽기전용 RPC 경로 actual PASS: client/server0.9.16, Town02, World3864824686713182196, 0.05739826초, 변이호출0. 그 다음 `m3_pi_window.ps1`의 종전 Show/Listen 단독조건이 `Owned RPC listener missing`으로 중단시킨 것이 CONFIRMED. 실제 SR/ROS2 peer·core/인지/차량명령0, CYCLE_DEADLINE 및 R67 소스검증 이동 효과 NOT_VERIFIED. 실제 창 부재나 사용자 조작으로 추정하지 않는다.

서버/감독기 exit0·강제종료0·프로세스/포트0. UAC 원복과 Persistent/ActiveStore·WER 독립 readback PASS. holder STOP LF exit0·소유PID잔존0, 즉시Running 이후 14:09:12 KST 독립조회 Ubuntu Stopped. 프로젝트/SR Actor생성0, runtime 미진입이므로 World/Actor 복원은 NOT_VERIFIED/NOT_RUN이며 정상복원 PASS로 바꾸지 않는다. 승인소진·자동재시도0·이번Run재사용금지.

정리 후 실행소스290/helper6 불변을 확인하고 신규변경을 분리했다. Live3 Show에만 공식 RPC gate의 Run/PID/실행파일/시각/버전/지도/World/300초 준비창과 현재endpoint소유 확인을 연결했다. default legacy Show/Close·가시성·런타임 직전 소유권 보호 유지. 수정 후 actual NOT_RUN. M3 `ConflictObservationAdapter`는 기존 raw RGB 차량/person+동일frame Radar+센서Ego4출처→표면반사점 위치·구역위험을 생산한다. bbox중첩은 모호함으로 제외, 원시radial속도를 Cartesian으로 사용하지 않음. frame-local ID만 기록하고 tracking/크기/오차/free-space/이탈은 미확정; CLEAR생성0. FrontPipeline opt-in hook 기본None, actual활성화0. 실제 SensorEgoProvider의 DERIVED Ego+4 SENSOR 출처를 코어까지 보존하여 UNKNOWN→기존Controller 제동을 오프라인 확인했다.

M5에 A/B·시나리오·평가단위·명시적 IN_ODD proof 결합을 추가했고 현재 진단을 정상주행 분모에서 제외했다. 원본6건 분류에서 R28 ACTUAL_PASS/R19 SAFE_ABORT(원판정NOT_PASSED) 유지, A/B 적격반복0·성공률null. R70에서 빠졌던 M1/M2 evaluate API도 R69동일해시 원문으로 최소복구했다. 고유 **62 PASS**(실행86/중복24/FAIL0), 해당 변경 영향만 검증했으며 기존136 전체·C7·threaded163 재실행0. 저장 R19 114218 형식재계산,114219 새추론없음 INVALID,114220 필요Ego원본없음 NOT_VERIFIED; 합성계약구역이고 새추론/actual 아님.

다음 M4 핵심은 **새 승인으로 보완된 창 연결을 거친 실제 센서→원격Controller3주기**이며 .2/.2/.05초·가속0 유지. M3는 실제 동일객체 추적/범위·이탈·독립자유공간이 남고 실제출발 NOT_READY. M5 반복평가·M4전체 INCOMPLETE,80%/90%달성률 미산정. V1·과거V2·R19FAIL/R28PASS/R56C7PASS·R70/R71실패·미커밋 보존, Git/Notion/설치0.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-71/FINAL_RESULT.md`, assessment.json, cycle-timing.json, execution-frozen-source-verification.json, post-execution-implementation.diff, source-manifest-post-execution.json, test-summary.json, saved-sensor-contract-replay.json, m5-derived/, preservation-final.json.

---

## 2026-11-02 — 재개71 진행: 최종 준비 완료·새 직접 승인 대기

새 후보 Run `m4sr-live3-12455ac5c84b4f479c706096dad93bb5`의 최종 준비폴더에 운영소스290·helper6·before/preflight-sources 및 새 승인결합을 검증했다. 실행승인/관찰준비는 false, 사용영수증0, WSL/UAC/CARLA/RPC/SR/DDS/추론0·정상0/3 NOT_RUN. 사용자가 현재 Windows 세션에서 UAC를 직접 승인할 수 있는지와 새 단일시험 범위를 질문했고 답변 전 실제 자원은 시작하지 않는다. 재개70의 소진 승인 재사용금지. 정상 .2초/Abort .2초/guard .05초 및 기존 RPC 준비코드 불변.

기존 기능 확인 중 재개70 evaluation.py에서 M1/M2 공개 함수 evaluate가 사라졌음을 확인했다. 재개69 해시와 일치하는 원문 함수를 복구하고 R70 M5분류기는 보존했다. 해당 평가2+M5분류6 검사 첫 실행8 PASS. 136개 회귀 재실행0. 준비 작성용 인코딩 이름 오타1건은 자원진입 전 수정·기록, 운영 준비 코드 변경0. R70 실패원본·V1·기존미커밋 보존.

다음 행동: 이번 새 승인 후 동일 작업의 무가속3주기를 진행한다. UAC/준비 차단이면 먼저 정리하고 M3 실제센서 관측 생산기 구현·오프라인 연결로 전환하며, M5는 무가속/미실행을 정상주행 성공률에서 제외한다. 승인대기를 UAC실패로 판정하지 않는다. M4 INCOMPLETE, 실제 통합 새 성공 없음. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-71/README.md`, pre-approval-assessment.json, final-folder-check.json, evaluation-restoration.diff.

---

## 2026-11-02 — 재개70: M4 RPC 준비 연결·M3 교차/보행자 코어·M5 분류 구현 / actual UAC 차단

**M4 실제 정상0/3, LIVE3_PREFLIGHT_BLOCKED(UAC_OR_LAUNCH_FAILED)**. Run `m4sr-live3-443628aa4f2447a58379adb4bb37b665`의 새 직접승인 후 WSL1회·환경import2회(Context/DDS/Client0)·읽기전용Plan PASS. 정식 UAC Apply요청1회에서 OS 취소반환(PID/자식exitcode 없음, helper exit1)으로 서버 시작 전에 종료했다. 사용자 취소 여부/창 표시 여부는 UNKNOWN. CARLA/RPC/SR/ROS2 peer·core/인지/차량명령0, step/consume/apply/readback/ACK0, CYCLE_DEADLINE 및 R67 이동 효과 NOT_VERIFIED. 재요청·재시험0, 이번 승인 재사용금지.

운영 구현: `m4_rpc_preparation.ps1`+`m4_readonly_rpc_probe.py`를 공식 Live3 준비분기에 연결했다. PID/실행파일/생성/부모/Run·endpoint 소유권과 외부점유·Crash 차단을 먼저 검사하고, 같은 240/300초창에서 버전0.9.16/Town02/World ID의 실제 읽기전용 RPC를 확인한다. null/0을 Listen으로 변환하지 않으며 OS와RPC 증거를 분리한다. RPC 전후 소유권·runtime 초기World 일치 검사를 추가했고 기존 direct/FOLLOW/Replay 경로와 정상/Abort .2초·guard .05초는 유지. **새 RPC 경로 actual 자체는 UAC 차단으로 NOT_RUN**.

`src/autonomy/crossing_yield.py`·`m3_conflict_core.py`에서 기존 실험을 운영 Python 코어로 통합했다. Route 충돌구역→기존 Behavior·lead/signal/curve/endpoint 최소제약→교차차량/단일보행자 독립상태→Baseline Controller.step. 현재점유 정지, 향후진입 감속, 같은ID의 신선한 이탈관측+명시적 자유공간 연속확인 후 해제, 소실/가림/stale/invalid/중복에 출발차단. feature flags 기본false, 실제Runner 활성화0; 실제추적/free-space producer는 NOT_READY. 합성16행 proposal 추적은 actual이 아니다.

`src/autonomy/evaluation.py`와 `scripts/evaluate_m5_results.py`에 7상태 분류·A/B 집계를 구현했다. 원본5건: R28 ACTUAL_PASS, R19 SAFE_ABORT(원본NOT_PASSED 유지), R69/환경B Radar PREFLIGHT_BLOCKED, R69실험 OFFLINE_ONLY. 명시적 IN_ODD 적격근거가 없어 성공률은 null/산출불가. raw와 원판정·manifest 해시를 보존하며 안전중단/오프라인을 성공에 포함하지 않는다.

집중/관련 고유 **136 PASS**(신규47/기존89), 테스트 진입오류2건 원본·수정 보존, 전체회귀/actual 반복 없음. 운영290·helper6 시험중해시불변. Apply미적용·Restore불필요(0회), 방화벽Persistent/ActiveStore 불변·앱WER없음, holder STOP LF/exit0, 소유준비PID잔존0. 즉시Running 이후 **13:47:19 KST 독립조회 Ubuntu Stopped**. 서버/Actor/World정리는 미생성/미진입 NOT_RUN이며 정상서버exit0으로 표현하지 않는다.

다음 핵심: 새 승인을 받을 경우 대화형 UAC가 실제 승인되는 환경에서 단일 Live3 RPC→원격Controller3주기를 실측한다. 재개70 Run 재사용 금지. M3는 실제sensor 추적/독립free-space 생산기 연결, M5는 환경A/B의 명시적 IN_ODD 적격기준·반복평가 연결이 남았다. 기능표 `resume-70/FEATURE_EVIDENCE_MATRIX.md`. M3부분/M4·M5미완료, 전체80% 산정하지 않음. V1·과거V2·R19FAIL/R28PASS/R56C7PASS/R62~69실패·미커밋보존, Git/Notion/설치0.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-70/`: README.md, assessment.json, IMPLEMENTED_CONTRACTS.md, implementation.diff, source-manifest.json, test-summary.json, m3-proposal-trace.json, m5-derived/, prepare-attempt-01/, preservation-final.json.

---

## 2026-11-02 — M4 재개69 종료: 준비 관측 수정·재관측 실측 / Live3 차단 / M3 교차차량 후보 구현

**실제 정상0/3, LIVE3_PREFLIGHT_BLOCKED**. 새 직접승인으로 Run `m4sr-live3-2fed114eee4741c3ac2338e038b15b4d` 단일시험. WSL/CARLA 각1, UAC Apply/Restore 각1(exit0); RPC/SR/ROS2 peer·core/인지/센서/Actor 생성0. step/consume/apply/readback/ACK 모두0. 정상 CYCLE 자체가 미진입이므로 R67 소스검증 이동 효과와 CYCLE_DEADLINE 재발은 NOT_VERIFIED. 재시도0·승인소진.

관측기 실제 개선은 확인했다: enum FinWait1을 올바르게 정규화하고 불완전 관측을 즉시오류 대신 재관측했다. 총 **15개 OS관측**, RPC Listen관측 7개, 불완전관측 14개, FinWait1 정상정규화행 5개. 그러나 null이 남아 **PREPARATION_DEADLINE_300** 종료. null/미확인을 Listen이나 PASS로 바꾸지 않았다. 독립OS조회에서 adapted null의 CIM 원값 UInt8 **0**을 저장했으며 왜 그렇게 관측되는지는 UNKNOWN. 일반권한 CIM조회 거부1은 원본기록 후 승인범위 읽기전용 승격조회로 확인; actual 재시도가 아니다.

서버 정상창닫기·exit0/강제종료0·프로세스/포트0. Windows Persistent/ActiveStore 두규칙·WER 독립원복 PASS. holder STOP LF/exit0, 즉시Running 이후 **13:18:09 KST 독립조회 Stopped**. World/Actor복원은 RPC미진입으로 NOT_VERIFIED/NOT_RUN; 제동 NOT_EXERCISED. 운영284·helper6해시불변, 소스동결 유지. 관측기 운영1파일 최소수정·집중29/기존관련67 첫실행PASS, 전달/코어전체 반복0.

지시D에 따라 준비 분석에서 멈추지 않고 서버종료/소스검증 후 **`experiments/m3_crossing_yield/`에 교차차량 양보 후보를 별도 구현**했다. 충돌구역·센서자료형, 차체크기/위치불확실성을 포함한 제한된 등속 진입구간, 접근감속→정지유지→신선한 명시적 자유공간근거·연속확인 후 해제, 관측소실/가림UNKNOWN·invalid/stale/시계오류FAULT latch, 기존lead/signal 속도최솟값·이유 보존. 기존Controller로 HOLD proposal 계산까지 오프라인 연결. **26검사 첫실행PASS**, 합성26입력 YIELD/HOLD/RELEASE 추적 저장. 운영 import0·기본DISABLED·차량명령0. 이 결과는 실제 인지나 안전주행 PASS가 아니며 실제producer/지도adapter/free-space근거는 미구현/미검증이다.

다음 기능 우선순위: **M3 비신호 횡단보도 단일 보행자 점유·이탈확인 후보**를 같은 분리 원칙으로 구현하고 교차차량 sensor producer와 연결한다. M4 잔여 핵심은 CIM State0과 독립 OS 리스닝 근거의 한정된 교차확인·정확한 endpoint/PID 결합이며 null전체허용·추가actual자동실행은 금지. M5는 기능별 성공/안전중단/미실행 분리 및 대표환경 A/B 반복평가 연결. 35km/h·IN_ODD90%·11/9~15 핵심80%는 목표이며 달성률을 임의 산정하지 않는다.

V1·과거V2·재개68/이전실패·재개28직접FOLLOW/56C7원본·미커밋보존. Git/Notion/설치0, M3부분/M4·M5미완료. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-69/assessment.json`, preparation-timing.json, cleanup-derived.json, first-blocker.json, m3-offline-assessment.json, preservation-final.json 및 `experiments/m3_crossing_yield/README.md`.

---

## 2026-11-02 — M4 재개69: 준비 관측기 수정 완료 / 새 단일 실제 승인 대기

**OFFLINE_PREPARATION_FIXED_READY_FOR_APPROVAL**. 운영 `scripts/observe_m3_pi_preparation.ps1`의 ConvertTo-M3TcpState/Get-M3PreparationAssessment만 수정. 실제enum FinWait1·정수6·문자열의 정규화 일치, null/누락은 Listen으로 바꾸지 않고 기한 내 재관측, Listen+FinWait1 동시 존재를 구분한다. 로컬2000–2002 외부PID 점유·서버신원/종료·Fatal/Crash는 즉시차단. RPC2000 Listen 증거·240/300초·단일tick/제어기·.2/.2/.05 계약 유지.

R68의 같은 raw 값/기록된 enum형으로 수정전 UNKNOWN_TCP_STATE → 수정후 WAITING_FOR_COMPLETE_OBSERVATION 재현. 이후 합성 정상관측에서 공식 caller Replay 진행, 계속 불완전하면300초차단. 집중29 + 직접 관련 기존67 = **96개 검사 첫 실행 PASS**, helper3개parse PASS. 전달36전체·코어전체회귀 재실행0. 소스1파일·기존검사1파일 수정/신규집중검사1파일; manifest284개 중 운영변경1개뿐. R68 raw/실패판정과 최초실패 원인은 보존한다. null/FinWait1 실측발생 원인은 여전히 UNKNOWN.

새 후보Run `m4sr-live3-2fed114eee4741c3ac2338e038b15b4d`의 실제 사용할 최종 prepare-attempt-01 폴더를 기존 deliver_helpers/write_preparation_metadata로 완성했다. before/preflight-sources·helper6·manifest·경로·한글/바이트/LF 확인, 승인서는execution=false/관찰false, 소진0. 새 직접 승인 질문을 보냈고 승인 전 WSL/UAC/CARLA/DDS/추론0·정상3주기 NOT_RUN. 준비복구는 자원기동 전 오프라인 파일수정만, 기동/시험 재시도0. 새시험 예산 WSL/CARLA/SR 각1, peer/core/인지worker 각1, UAC Apply/Restore 각1, 새센서3주기·최종throttle0/brake1. 소스동결·READY전/정리후전체해시 한계 유지.

다음 구현 우선순위: M4는 승인 후 같은 작업의 실제3주기·CYCLE계측. 준비장애가 또 막으면 동일분석 반복 대신 별도 M3 영역의 교차차량 양보→보행자→측후방 차선변경 중 실제 미구현 계약부터 오프라인 기능 개발; 검증 전 정상주행 활성화 금지. M5는 A/B 시나리오의 성공·안전중단·미실행을 구분하는 통합 반복평가 연결이며 완료 아님. 이전 직접FOLLOW/C7 성공과 새actual을 구분한다. V1·V2본문·미커밋 보존·Git/Notion/설치0, M3부분/M4·M5미완료.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-69/README.md`, implementation.diff, test-summary.json, PORT_AND_READINESS_CONTRACT.md, final-folder-check.json, source-manifest.json, preservation-offline.json.

---

## 2026-11-02 — M4 재개68 종료: 서버 준비 TCP 상태 차단 / 정상 0/3

**LIVE3_PREFLIGHT_BLOCKED**. 새 직접 승인·관찰 준비 확인 후 Run `m4sr-live3-83261e2b1c4049008a8518c152c37362`으로 준비1회, WSL신규1회, UAC Apply/Restore 각1회(exit0), CARLA서버1회. 최종 준비 폴더의 before/preflight-sources와 helper6개 검증 통과로 R67 준비물 누락은 재발하지 않았다. 실제 서버 준비 관측기에서 **UNKNOWN_TCP_STATE → OBSERVER_EXIT_1 → PREPARATION_GATE_FAILED**. Client/RPC·SR·ROS2 peer/core·인지worker·센서/Actor 생성 모두0. 정상 step/consume/apply/readback 각0·ACK0, 정상 **0/3 NOT_RUN**. CYCLE_DEADLINE 개선/재발은 실제 미진입으로 NOT_VERIFIED.

서버PID2280의 두 번째 관측(age22.1507579초): port2002 Listen, port2001 State=null, port2000 실제enum6. 로컬 함수·명령 metadata만으로 enum6=FinWait1 확인. `ConvertTo-M3TcpState`가 enum/name의 숫자 포함 이름을 `^[a-z]+$`에서 거부하지만 정수6은 인정하는 **표현별 정규화 불일치 CONFIRMED**. null도 독립 차단되므로 enum 수정만으로 실행 가능하다고 주장하지 않는다. 실제 null/FinWait1 발생 원인·향후 Listen 가능 여부 UNKNOWN. 보호조건을 해제하거나 같은 승인으로 재시도하지 않았다.

서버 정상 창닫기·exit0/강제종료0, 프로세스·포트 잔존0. Windows 두 규칙 Persistent/ActiveStore 독립 원복 PASS·WER 앱키 없음, holder STOP LF/exit0. 즉시Running 이후 **12:55:21 KST 독립 조회 Stopped**. 실제 World/Actor readback·복원은 RPC 미진입으로 NOT_VERIFIED/NOT_RUN이며 프로세스 종료를 복원 PASS로 바꾸지 않는다. 실제 제동도 NOT_EXERCISED.

운영 소스284·helper6 해시 불변, 운영 변경0. 사전 집중4PASS·PowerShell3파일parse, 기존36전체 재실행0. 종료 후 TCP 정규화4형태 국소 재현은 결함 근거이며 새로운 기능 PASS가 아니다. V1·기존본문·과거실패/성공 원본·미커밋 유지, 승인소진·재사용금지, Git/Notion/설치0.

다음 하나: **준비 관측기의 TCP 상태 정규화·불완전 관측 판정 경계 최소 오프라인 보완**. 파일 `scripts/observe_m3_pi_preparation.ps1`의 ConvertTo-M3TcpState/Get-M3PreparationAssessment. null/FinWait1을 Listen으로 간주하지 않고, 기존 소유권·외부프로세스·240/300초 조건 보존. 이번에는 수정/추가 actual 없음. R66 CYCLE 실패·R67 offline 개선·R28 직접 FOLLOW와 R56 C7 성공의 범위 유지, M4 INCOMPLETE.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-68/assessment.json`, first-blocker.json, tcp-normalization-reproduction.json, cleanup-derived.json, cycle-timing.json, preservation.json. raw는 `results/m4/m4sr-live3-83261e2b1c4049008a8518c152c37362-checks` 및 -server/와 prepare-attempt-01/.

---

## 2026-11-02 — M4 재개68: 최종 실행 폴더 검증 완료 / 새 승인 대기

**FILES_READY_APPROVAL_PENDING**. 새 후보Run `m4sr-live3-83261e2b1c4049008a8518c152c37362`. 기존 deliver_helpers→write_preparation_metadata 단일 준비 절차로 실제 사용할 prepare-attempt-01 폴더를 완성했다. before.json/preflight-sources.json의전체284해시 및진단script해시, helper6개원시바이트·BOM/NUL/LF·manifest/Run결합을 확인했다. 승인서execution_authorized=false·관찰준비false, 소진/claim0.

실제최종폴더검사4항목PASS(정상metadata, R67원본누락거부, 잘못된manifest거부, 미승인실행거부), 최종PowerShell3파일parse PASS/실행0. 파일10개검사전후SHA동일. 운영변경0/기존36전체재검사0. WSL/UAC/CARLA/DDS/추론0, 정상3주기actual NOT_RUN/제동 NOT_EXERCISED. 재개67준비실패와재개66CYCLE실패를그대로보존한다.

다음 하나: 지시4절의새직접승인·이번관찰준비확인. WSL1/CARLA1/SR1,peer1/core1/인지worker1,UAC Apply1/Restore1,새센서3주기·throttle0/brake1,기존.2/.2/.05·고정수명유지. 준비/실제자동재시도0. 실행중소스동결·즉시/일시디스크변경검출한계는기존checkpoint정책그대로명시한다. 승인후동일작업에서현재최종폴더를재검증하고공식진입점으로이어간다. V1/과거V2/원본/미커밋보존·Git/Notion0·M4 INCOMPLETE.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-68/README.md`, final-folder-check.json, focused-checks.json, powershell-parse.json, source-manifest.json, planned-invocation.json.

---

## 2026-11-02 — M4 재개67 최종: 준비 메타데이터 누락 차단 / 실제3주기 NOT_RUN

**LIVE3_PREFLIGHT_BLOCKED**. 사용자 직접 승인 후 새 Run `m4sr-live3-0eab3edcdebf4de3bf3b878c7d86db74`로 준비1회·WSL신규1회. 현재주소/Plan/import 모두PASS였으나 제가 작성한 준비 폴더에 `preflight-sources.json`이 없어 run-once가 UAC 전에 exit1. UAC Apply/Restore·CARLA·SR·DDS Context·인지·차량명령 모두0, 정상0/3은 미실행이며 CYCLE_DEADLINE 재발로 해석하지 않는다. 최초실패 원본/누락상태 그대로 보존. WSL1회 예산소진·재실행0.

holder STOP LF exit0·소유잔존0, 방화벽동일/WER미생성·CARLA프로세스/포트0. 즉시Running 이후 **12:42:13 KST 독립조회 Stopped**. 초기 일반권한 조회 E_ACCESSDENIED는 읽기권한 제약이며 승인된 읽기전용 승격조회 exit0로 확인; 추가기동/종료 명령0. 실제 Actor/World복원·제동은 NOT_RUN/NOT_EXERCISED이며 성공으로 세지 않는다.

종료 후 전달 오류를 같은 작업에서 최소수정: `write_preparation_metadata`가 새 폴더의 before/preflight-sources 두 파일을 독점 생성하고 `verify_preparation_metadata`를 기존 `verify_delivery`에 연결하여 WSL이전 존재·일반파일·승인manifest 일치를 검사한다. 이전실패 폴더에 파일을 사후추가하지 않았다. 기존테스트 fixture도 같은 생성함수를 사용한다. 공식PowerShell 실제함수4PASS 포함 **고유36 PASS/0FAIL**; 실행50·관련수정후중복14, 최초 실제준비실패1은별개보존. 운영4파일 수정/새검사2·기존fixture1수정. 실제시도중 소스변경0; 종료뒤전달수정1파일은 별도final manifest로 구분.

CYCLE 개선은 offline only: READY전/정리후 전체해시, 요청중 메모리권한/manifest/binding 검사. 실제Python 코어 대역3주기 step/consume/apply/readback각3·ACK9. coreexit1은 원래deadline실패 전달이어서0으로 바꾸지않음. 정상/Abort.2초·guard.05·strict> 불변·완화프로필미도입. 실행중 디스크변경 즉시검출/변경후복원 검출은 보장하지 않으며 소스동결 조건을 사용자에게 명시하여 승인받았음. 이번 실제코어는 미진입이므로 성능개선·실제3주기·cleanup해결 주장불가.

다음 하나: **새 사용자 승인으로 보완된 준비 메타데이터까지 포함해 동일 무가속3주기 시험1회**. 과거승인재사용/추가현재실행금지. 현행 source는 `source-manifest-after-delivery-repair.json`; 당시실행manifest와초기diff는보존하고 최종diff는 `implementation-final.diff`. M3/M4/M5 기능별 상태는 README 표 유지·M4 INCOMPLETE. V1·과거본문·R66실패/이전원본·Git체크포인트보존, Git/Notion/설치0.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-67/assessment.json`, test-summary-final.json, delivery-failure-reproduction.json, ROOT_CAUSE.md, prepare-attempt-01 원본, preservation-final.json.

---

## 2026-11-02 — M4 재개67: 반복 소스검증 경계 수정 / 실제 승인 대기

**OFFLINE_READY_PENDING_ACTUAL_APPROVAL**. Live3 core/peer 요청별 전체파일 검증을 READY 이전 및 자원정리 이후 checkpoint로 이동했다. SessionSourceCheckpoint 메모리 권한/manifest/binding 검사는 요청마다 유지하고 .2초 정상/Abort 기한은 불변이다. runtime 3파일+준비예산1파일 최소변경, 신규검사2파일. 기존 준비 cap3만 허용하던 검사를1~3의 더 엄격한 예산도 허용하게 보완해 이번 준비/WSL 각1회 후보를 구성했다. 기본direct/Controller/모델/phase기준 변경0.

집중 **30고유 PASS/0FAIL/0ERROR**,16+14 각첫실행. 실제Python 코어 대역3주기 step/consume/apply/readback각3·ACK9, 잘못된binding·중복/지연응답·Abort/제동후정리·source불일치·helper원시바이트·단일예산 검증. 대역은 CARLA/DDS actual이 아니다. R66의 정확한 해시시간은UNKNOWN, Windows 실제1회112.338ms와 가상250ms IO 병목 재현을 구분. coreexit1은 deadline실패 전달로 보존; 정상으로 위장하지 않음.

무결성 차이: active중 디스크를 읽지 않으므로 파일변경 즉시검출/변경후복원 검출은 보장하지 않는다. 실행 중 소스동결이 필요하고 종료 후 변경발견은 전체FAIL. 불변 실행사본/OS잠금 아님. 다음 사용자 승인에 이 차이를 명시한다.

새 후보Run `m4sr-live3-0eab3edcdebf4de3bf3b878c7d86db74` / execution_authorized=false·observation_ready=false, 승인·소진0. 실제 WSL/UAC/CARLA/DDS/추론0, 정상3주기 actual NOT_RUN·제동 NOT_EXERCISED. 재개66실패·62실패·기존28직접FOLLOW/56C7/50DDS 당시범위 유지. M4 INCOMPLETE. 다음 하나: 재개67 지시6절에 따른 **소스동결 조건의 무가속3주기 단일 실제시험 직접 승인 및 관찰준비 확인**. 승인 후 같은 작업의 기존공식진입점으로 이어간다.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-67/README.md`, ROOT_CAUSE.md, implementation.diff, test-summary.json, source-manifest.json, preservation.json, prepared-entry.json. Git/Notion/설치0·V1/과거본문/미커밋 보존.

---

## 2026-10-30 — M4 재개66 실제 종료: 전달 PASS / 정상 0/3 / Abort 제동 CONFIRMED

**LIVE3_ACTUAL_PARTIAL_OR_FAILED**. 사용자의 직접 대화 승인으로 앞선 자동승인 차단을 해소하고 새 Run `m4sr-live3-4b7565b050c047f6834d46e8a993668a`을 1회 실행했다. 준비 1회·재전달 0회·WSL 신규 1회·UAC Apply/Restore 각 1회(exit0)·서버/SR 각 1회·peer/core Context 각 1·인지 worker 1. 전달 helper 6개와 운영 284파일의 고정 해시 유지, 실제 Bash 및 peer/core import PASS. 앞선 승인 대기 구간은 당시 기록으로 보존한다.

ActorPreparation **1.300000019 simulation초 PASS**, GNSS/IMU/RGB/Radar callback 각4. 실제 RGB108859 추론1회/저장 warmup0, 초기 PREPARE **1.881564744초**, 최초 응답 **1.515767265초**로 두 기존2초 관측 기준 충족. 첫 정상 요청108860(request-1)은 core callback까지 도착했으나 **CYCLE_DEADLINE**으로 step/consume/정상apply/readback 각0·ACK2(PARK/BEGIN)·END0, 정상 **0/3**. 준비 행 `normal_frames=29`를 정상 완료로 세지 않는다.

Abort→full-brake 다음 frame108861 readback **10.540232ms CONFIRMED**, 양의 최종 throttle0. 동일 SR PID에서 worker close는 제동 확인보다 **1.339734069초 뒤** 시작, worker exit0/강제종료0. 이번 실제는 DDS deadline 실패이며 인지실패 경로 전체를 실증한 것은 아니다. 정지차량의 명령 확인이며 이동차량 물리정지시간 보장도 아니다.

core exit1을 정상 cleanup PASS로 바꾸지 않는다(`DDS_CLEANUP_NOT_CONFIRMED`, `LIVE3_CORE_PROOF_NOT_MATCHED` 보존). core/peer IO·Context 닫힘, core alive=false/forced=false, 인지worker exit0, 최종 신규Actor0/friction단일정리, A~E World **13745125027081098829** 동일·Town02·지도load/reload0·settings/weather/view 복원 PASS. 서버exit0/프로세스·포트0, Windows 두규칙/WER 독립 원복 PASS. holderSTOP LF/exit0, 즉시Running 이후 **01:20:56 KST 독립조회 Stopped**. 전체 정상정리와 자원반납을 구분한다.

다음 하나: **request 수신→source 전체해시 검증→process_once 경계의 오프라인 지연 원인분석**. `run_core`는 수신큐가 비어 있지 않을 때 284파일을 동기 검증한 뒤 계산에 진입한다. 코드 경로는 CONFIRMED, 이번 해시검사의 시작/종료 시간은 미기록이므로 deadline 원인 확정은 UNKNOWN. 검증 삭제·기한완화·즉시 재시험은 하지 않는다. 이번 실제 진입 뒤 운영 변경/재시도0, 승인 소진·재사용금지. M4 INCOMPLETE, 재개62/65 실패·기존 성공/원본·V1/과거본문 보존, Git/Notion/설치0.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-66/assessment.json`, `ACTUAL_RESULT.md`, timing/sensor-control/cleanup-derived, `first-blocker.json`, `preservation.json`. 실제 raw는 `results/m4/m4sr-live3-4b7565b050c047f6834d46e8a993668a/`와 `-checks/`, `-server/`.

---

## 2026-10-30 — M4 재개66: 전달 수정 PASS / 실제 실행 승인 검토 차단

**DELIVERY_OFFLINE_FIXED_ACTUAL_APPROVAL_BLOCKED**. 재개65 LF→CRLF 전달 오류를 원시 바이트로 재현하고 새 `m4_live3_delivery.py:deliver_helpers/validate_bash/verify_delivery/claim_preparation` 및 공식 `invoke_m4_live3_preparation.ps1:Assert-Live3Delivery`에 WSL 전/각 import 전/UAC 전 검사 연결. 단순복사 바이트·해시 보존, 동적파일 UTF8/noBOM/LF, `/mnt/c` readback과 준비 최대3회·입증된 전달오류만 재전달하는 경계 구현. 운영1파일변경+1추가(현재284); R65의제동/기능/시간계약 변경0.

집중 Python12 PASS·공식 준비PS4 PASS·기존 승인/인자PS9 PASS. 최초12 setUp오류는 Windows임시폴더 권한 문제로 원본보존 후 검사전용경로만 프로젝트내부로 변경. R65 52/중첩18은 재사용하고 대형검사 재실행0. 실제 Bash검사는 아직NOT_RUN.

새 Run `m4sr-live3-4b7565b050c047f6834d46e8a993668a`은 자동승인검토가 구체적 관리자/실행 범위의 직접 대화승인 부재로 **CreateProcess 전 차단**했다. 사용자의 이번 관찰준비는 확인했지만 직접실행확인 질문 응답은 아직대기. 준비/재전달/WSL/UAC/CARLA/SR/DDS/추론/차량명령0, 정상0/3·초기2초NOT_RUN·AbortNOT_EXERCISED·복원NOT_REQUIRED_NOT_RUN. runtime/holder/승인소진 미진입. 현재 WSL상태도 조회하지 않음. 기존 승인 재사용/우회실행0.

다음 하나: 자동검토가 요구한 **재개66 직접 실행·준비변경·원복 승인 답변**. 응답 뒤 현재 고정 manifest/helper와 일치할 때만 기존 공식진입점으로 같은 작업의 단일 진단을 이어간다. 관련없는 검사·구현 반복 불필요. 기존R65환경차단/R62실패·V1/과거본문/raw·미커밋 보존, Git/Notion0, M4 INCOMPLETE.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-66/README.md`, `DELIVERY_REPAIR.md`, `implementation.diff`, `test-summary.json`, `assessment-before-direct-approval.json`.

---

## 2026-10-30 — M4 재개65: 오프라인 구현 PASS / LIVE3_ENVIRONMENT_BLOCKED

재개64 산출물은 확인되지 않아 완료로 가정하지 않고 필요한 수정을 이번 범위에서 수행했다. **제동 우선 실패 전달·새 기능 진단 profile 구현 및 집중 오프라인 PASS, 실제 결과는 LIVE3_ENVIRONMENT_BLOCKED**. 운영11파일 변경, 새 `phase_brake_only_live3_functional_v1`에서만 초기 PREPARE/첫 RGB 2초를 관측으로 분리하고 기존 owner 고정 normal_until(잔여 최대580초) 사용. 첫 준비 이후2초/CYCLE.2/Abort.2/guard.05/strict> 유지. owner 있는 실패는 제동 판정 뒤 worker 정리·상세 로그 저장, owner 없는 기존 경로는 즉시 정리 유지.

Python 고유52 PASS/0FAIL(실행65·관련 변경 뒤 중복13), 중첩 PowerShell18검사. 테스트 선택 오류1회/0개 실행 원본 보존. 대역3주기 step/consume/apply/readback각3·ACK9는 actual 근거가 아니다.

새 Run `m4sr-live3-e1b742dbb257432698dc14631d196b8f`, 직접 대화 승인 후 WSL신규1·읽기전용 Plan1 exit0. **새 per-run import-only.bash의 LF→CRLF 복사 오류 CONFIRMED**: Bash line3 `pipefail` 뒤 CR로 exit2, supervisor exit1/IMPORT_ONLY_FAILED_peer. Codex의 helper 생성 오류이며 ROS setup/Python import 이전 차단이다. 실제 정상0/3·step/consume/apply/readback/ACK각0, 초기2초 NOT_RUN, Abort제동 NOT_EXERCISED. UAC/CARLA/SR/DDS/추론/차량명령 모두0. 같은 승인으로 수정·재시도하지 않았다.

holder STOP LF/exit0, 소유PID잔존0, 즉시Running과 후속 **2026-10-30 00:27:54 KST Stopped** 독립조회 구분. 방화벽 동일/WER미생성, Restore불필요·NOT_RUN; Actor/World복원·서버종료도 NOT_RUN. 운영283해시는 실제 준비 전후 동일. runtime claim 영수증 미생성과 별개로 WSL 실행예산 소진·이번 승인/Run재사용 금지.

다음 하나: Bash helper 바이트 보존·기동 전 LF 검사의 최소 오프라인 보완, actual은 새 승인 필요. V1·과거 본문·실패 원본 보존, Git/Notion0. 재개62 정상0/3·제동NOT_VERIFIED와63분석8PASS 소급변경 없음, 새 기능/제동 실제 효과 미검증, M4 INCOMPLETE.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-65/README.md`, `assessment.json`, `implementation.diff`, `test-summary.json`, `preservation.json`, `NEXT_ACTION.md`.

---

## 2026-10-29 — M4 재개63: 오프라인 원인분석 완료 / 운영 수정 미적용

PREPARE는 `ProposalLoop._start_sensors → PhaseContract.startup_prepare`에서 ActorPreparation·ROS HELLO→READY 후, 센서 생성 전에 시작한다. 최초 추론 worker timer와 다른 anchor다. 정확한 anchor 원시값은 미기록이나 동일 SR PID490의 READY 시각·실제 코드 순서·strict `>`·Abort 시각으로 첫 worker timer 시작 당시 잔여 **[1.657431306,1.657745016)초**, 선행 소비 **(0.342254984,0.342568694]초**를 파생 범위로 확인했다. 이를 새로운 실측 anchor로 표현하지 않는다. worker 자체2초timeout이 아니며 모델 지연 근본원인은 UNKNOWN.

**제동 전에 인지 worker를 동기식 정리하는 구조 CONFIRMED.** `_exchange` 실패→close/kill/wait→센서 실패행 flush→ProposalLoop 중단→제동 경계 순서다. actual close START→RETURN trace186.215ms, Abort→RETURN192.312ms, 이후 고정 .2초 예산 잔여7.688ms. Abort 후 새 APPLICATION_INTENT/APPLICATION/readback 기록0, api_returned=false·tick_used=false·readback=null. 주요 지연 기여 LIKELY이나 마지막 IO/분기의 정확한 비용과 수정 후 실제 성공 여부 UNKNOWN. worker exit-9는 기존 소유 핸들 fail-fast 정책이며 정상 cleanup PASS가 아니다.

분석용 실제 함수+명시적 API/프로세스/가상시계 대역 **고유8검사, 첫1회8 PASS/0 FAIL·exit0**. 느린 cleanup이면 제동 호출 전 기한 만료, 짧은 cleanup이면 기존 단일 tick/readback 가능, 미확인 PASS 차단·중복 Abort/unknown tick 재시도 금지·정상 terminal 구분을 검증했다. 실제 DDS/CARLA/WSL/추론/UAC0, 운영코드·기한·모델 변경0, Git/Notion0. 운영283파일·재개62 및 V1 보호262파일 해시 유지, 이 문서 이전 본문 바이트 보존.

다음 하나: **phase Abort 실패를 즉시 SR owner에 전달하고 worker 정리/비필수 실패 로그 flush를 제동 판정 뒤로 넘기는 최소 운영 수정 + anchor/제동 진입 계측의 집중 오프라인 검증**을 별도 지시로 진행한다. PREPARE2/worker2/cycle.2/Abortbrake.2/guard.05/strict `>` 및 단일 tick 불변. `PROPOSED_UNAPPLIED.diff`는 미적용·미검증 검토 초안이다. 실제 재실행 승인이나 준비 완료 판정이 아니다.

재개62 LIVE3_ACTUAL_PARTIAL_OR_FAILED·정상0/3·BRAKE_CONFIRMATION_TIMEOUT/NOT_VERIFIED 유지. 기존 실제Context/HELLO→READY·Actor/World/Windows/WSL 원복 PASS는 원래 범위 유지. 정상3주기 통합 NOT_PASSED / M4 INCOMPLETE. 재개19 FAIL·28 PASS·56 C7·58 offline·59차단·61사전검사 이력 소급 변경 없음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-63/README.md`, PREPARE_TIMELINE / ABORT_BRAKE_TIMELINE / WORKER_CLEANUP_ORDER / ROOT_CAUSE_ASSESSMENT / MINIMAL_FIX_PROPOSAL, timing-bounds.json, test-summary.json, preservation.json. 실제 원본은 재개62 Run `m4sr-live3-580f949a847c44f5aa3d63d29b79a4e2` 그대로다.

---

## 2026-10-29 — M4 재개62: LIVE3_ACTUAL_PARTIAL_OR_FAILED / 정상0/3

새run `m4sr-live3-580f949a847c44f5aa3d63d29b79a4e2`. 재개61 새상위진입점/운영283해시일치, WSL/UAC이전디스크PASS(C138107715584/D260512157696bytes), WSL신규1·Apply1·서버1(PID35560)·SR1. **실제peer/core Context각1·FastDDS HELLO→READY PASS**, 정상원격step/consume/apply/readback/ACK/END각0, 미수행3/3.

ActorPreparation약1.30sim초PASS, 실제GNSS/IMU/RGB/Radar각callback2(frame85232~85233). 최초RGB85233추론대기중 **PREPARE_DEADLINE**; 추론자체2초기한보다0.342255초앞서중단, 결과/유효LeadSelection0. Abort제동 **BRAKE_CONFIRMATION_TIMEOUT/NOT_VERIFIED**. 준비제동apply29/readback28 모두0/1·양의최종throttle0이나Abort후제동PASS로대체하지않는다. 원문normal_frames28은준비행카운터다.

core PID577 STOP LF/exit0·peer/core IO/Context정리PASS. 인지worker PID530 기존실패정책kill/exit-9→정상정리FAIL. A~E동일World2099935611538092694/Town02·지도reload0·Actor잔존0·settings/weather/view복원PASS. 서버exit0·충돌관측0. Restore1 exit0/독립readbackPASS·holderSTOP LF/exit0·WSL최종Stopped·소유프로세스/포트잔존0. 전체PASS아님. 재시도/운영소스변경/설치/Git/Notion0·승인소진재사용금지.

다음하나: **초기PREPARE 시작경계 및 인지실패→제동확인→worker정리 순서의 오프라인 원인분석**. 정확한phase시작시각과인지지연원인은미확정이며기한완화/실제재실행은하지않음. 과거56C7/58/59/61원래범위보존. CARLA–ROS2 Context/handshake만실측진전·정상3주기통합NOT_PASSED, M4 INCOMPLETE.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-62/README.md`, assessment/timing-derived/sensor-and-control-derived/보존 및 `results/m4/m4sr-live3-580f949a847c44f5aa3d63d29b79a4e2/` 원본.

---

## 2026-10-29 — M4 재개61: LIVE3_PREFLIGHT_ORDER_FIXED (offline only)

Launcher reserve 사전검사를 실제 WSL holder/UAC보다 앞에 연결했다. `scripts/invoke_m4_live3_preparation.ps1`을 새 상위 운영 진입점으로 사용하고, `scripts/invoke_m4_scenario_session.ps1 -LauncherPreflightOnly`에서 기존 승인/profile/전체 manifest·소진 검사를 먼저 수행한다. 원본 `start_m1_town02.ps1`의 읽기 전용 PlanOnly와 서버 직전 Start 검사를 재사용하며 C22GiB/D25GiB 및 비교 연산은 불변이다. 상위 준비가 기존 session 외부에 있었으므로 session 내부 검사만 추가하는 방식은 선택하지 않았다.

고유 집중 검사 첫 23 PASS/0 FAIL(exit0), 기본 비활성 CLI2건 PASS. 운영manifest282→283(기존281동일/session1변경/상위준비1추가). 디스크 실패·child 조기 종료·영수증 deadline 만료를 구분한다. 실제 CARLA/WSL/DDS/UAC/추론0, 새 actual 승인/Run 영수증0. 다음 실행은 새 승인 후 새 per-run helper/binding과 현행 manifest를 확인하고 새 상위 진입점으로 **센서3주기·가속0** 단일시험만 진행한다.

재개56 C7 actual7/7, 재개58 offline READY, 재개59 PREFLIGHT_BLOCKED 이력 보존. CARLA–ROS2 actual NOT_RUN / M4 INCOMPLETE 유지. 이번 변경의 실제 준비·실행 경로는 아직 NOT_RUN이며 대역 PASS를 actual로 확대하지 않는다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-61/README.md`, `PREFLIGHT_ORDER_VERIFICATION.md`, `test-summary.json`, `source-manifest.json`, `preservation.json`, `NEXT_ACTUAL_PROPOSAL.md`.

---

## 2026-10-29 — M4 재개60: 디스크 읽기진단·순서 제안 / DISK_AUDIT_COMPLETE_PREFLIGHT_CHANGE_PROPOSED

최신C `2026-10-29T21:30:36.7927581+09:00` 가용 **139,019,038,720bytes/129.472GiB**, 기존22GiB부족0. D242.621GiB≥25. 조사초반20.559→132.089→최신129.471GiB로외부변화관측; 이번삭제/이동0·변화원인UNKNOWN.59실패당시exactbytesUNKNOWN/사후20.551GiB와혼동하지않음.

범위한정metadata조사: 프로젝트로컬할당10.616GiB(원본보호), DXCache9.794GiB·휴지통최소23.054GiB·TEMP0.523GiB는사용/복원성미확정REVIEW_REQUIRED/UNKNOWN. 확인된POTENTIAL_RECLAIMABLE0,접근거부영역UNKNOWN. OneDrivehydrate/정리0. 전체C사용량원인확정아님.

관리자준비Plan(D덤프2GiB+WSL)과LauncherPlanOnly(C22/D25)는다름. **새wrapper에서정확한scope/source검사후holder/UAC전에기존LauncherPlanOnly를재사용**하는최소제안과ServerWorker조기종료오류전달보완patch작성(미적용). Start직전재검사/기준/단일사용·원복/안전계약유지설계.8범주대역검사는설계만;git apply --check0은텍스트문맥확인뿐. 운영282해시일치/운영수정0/시험재실행0.

다음하나: **최소순서보완코드와집중오프라인검사승인**. 현재공간조건충족으로삭제승인은선행필수아님. 이번WSL/DDS/CARLA/RPC/추론/UAC/시스템변경/삭제/Git/Notion0.59LIVE3_PREFLIGHT_BLOCKED·CARLA–ROS2NOT_RUN·M4INCOMPLETE및과거V1/V2/raw/미커밋유지. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-60/README.md`, DISK_USAGE_READONLY, RECLAIM_CANDIDATES, LAUNCHER_PREFLIGHT_ORDER, PROPOSED_CHANGE.patch, preservation.

---

## 2026-10-29 — M4 재개59: Live3 실제 진입 / LIVE3_PREFLIGHT_BLOCKED

새 승인 `m4-live3-a4c85851ea22483697cb1671f979b000`/run `m4sr-live3-a4c85851ea22483697cb1671f979b000`, 이번 관찰준비 확인 후 운영282파일58manifest동일·WSL신규1·네트워크/Plan·SRvenv/systemPython Humble/FastDDS import-only PASS. UAC Apply1/readback PASS 이후 기존 서버 Launcher가 **Disk reserve not met**로 프로세스 생성 전에 차단. 상위 SERVER_RECEIPT_TIMEOUT은 자식 조기종료의 공통 표시이며 충돌 증거가 아님. 종료후 독립 PlanOnly C 20.551GiB<22GiB(D 242.586GiB≥25GiB); 실패순간 exactbytes는 미기록으로 구분.

**서버 dispatch1/실제CARLA서버0, ROS Context/peer/core0, SR/RPC/센서/추론0, 신규주기0/3; step/consume/apply/readback/ACK모두0·NOT_RUN.** actual주기시간/제동/Actor/World복원 NOT_RUN; 외부원문RESTORE_NOT_VERIFIED 유지. supervisor exit1/서버exitnull. 실제CARLA–ROS2 및 M4완료를 주장하지 않는다.

Restore1 exit0/독립readback PASS·두규칙Active/Persistent원복·WER부재. holder STOP LF/exit0/소유잔존0/강제종료0. WSL초기Stopped→종료직후Running→Windows독립후속Stopped. 추가실행0/승인소진·재사용금지. 운영소스·안전기준 변경0, 기존V1/raw/미커밋·과거본문보존. 19FAIL/28directPASS/54원본간격NOT_PASSED/56C7actual7/7/58offline58PASS 원래범위유지.

다음 하나: C: 기존22GiB 여유조건 확보/확인 후 **기존 Launcher PlanOnly를 UAC 이전에 확인**하는 최소 준비 경계 보완 및 별도 새 actual 승인. 이번 파일삭제/기준완화/운영코드수정/재시도/설치/Git/Notion0. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-59/README.md`, assessment/최초supervisor원본/Windows·WSL독립원복/preservation.

---

## 2026-10-29 — M4 재개58: Live3 실행 소유권 연결 / LIVE3_OFFLINE_EXECUTION_READY

기존 runtime600초 안에 기존정리20초 예약(정상최대580/cleanup600), 요청전local anchor+remaining으로 Windows→SR→core 고정수명1회 전달. 새 sealed LiveAuthority/RuntimeOwner·전체운영282파일manifest·단일사용·World/Ego/config 검증, SRpeer1/ownedcore1·Context각1·STOP LF/exit/역순정리, 공식Windows→고정Bootstrap→execute→ActualLive3Runtime 연결 완료. 기존C7/40초/과거승인 재사용0; direct/FOLLOW 기본·Controller·센서/인지·phase기한/알고리즘 불변.

**오프라인 고유58 최종PASS/총101회·중복43; assertionFAIL0, 최초hardlink WinError5 오류12event 보존 후 독점writer+atomic rename으로수정.** 외부API대역새frame201–203 step/consume/apply/readback각3·ACK9·양의최종throttle0·정상terminal/단일정리. 운영Parser/argv9내부검사와기본Plan2·AST12 확인. 대역표시LIVE_RUNTIME은선택된코드분기이며actual증거아님.

실제WSL/DDS/CARLA/RPC/추론/차량/UAC/설치/시스템변경/Git/Notion0, 새actual승인·Run영수증0. V1·55전환전/56/57보호404파일·과거본문·기존미커밋보존. 재개56C7actual7/7 및57PARTIAL 이력유지. **CARLA–ROS2 NOT_RUN / M4 INCOMPLETE.** 다음하나는새승인범위의실제센서3주기·가속0; 실제SRvenvContext·통신시간·fullbrakereadback·전체원복은그때별도확인한다. 전체회귀/C7재실행은자동선행과제로추가하지않음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-58/README.md`, lifetime/authority/ownership/next actual proposal, diff·test-summary·source-manifest·preservation 및최초검사원본.

---

## 2026-10-29 — M4 재개57: live3 runtime 연결·집중검사 / LIVE3_OFFLINE_PARTIAL

별도 `phase_brake_only_live3_v1` 및 `Live3PhaseRuntime.bind/create_session/session_options` 구현. 현재 src/autonomy+entry/config 해시·Run/Session/World/Ego binding, explicit owner deadline/cleanup budget을 factory에 전달하고 C7권한/40초 재사용 차단. IntegratedRunner에서 새 runtime 선택→기존 sensors/session/단일원격core/Actuation 연결. 공통 DDS service factory만 추출, Controller/phase·codec·센서/인지/안전기준 불변·direct 기본 유지.

**외부 API 대역에서 새 synthetic frame201~203: step/consume/최종fullbrake/readback 각3, END3/ACK9, 양의 API명령0, 정상terminal/단일stop·정리 확인.** IntegratedRunner 구성 검사에서 두 번째 local Controller 생성 금지. 실제 센서/ROS/DDS/CARLA 성공이 아니다. 고유29 최종PASS; 메서드59실행/중복30. 첫29회는2PASS/28환경error event(Temp접근·검사출력경로누락), 환경수정후28PASS/1test기대오류, 해당1수정후PASS. 최초원본 보존, 검사제외/안전기준완화0.

**실제 실행은 아직 차단:** Windows 기존600초 감독은 있으나 SR/core 고정수명으로 전달되지 않음. 실제 live sealed authority·owned core child/Context·실제entry 연결 미완료. 테스트17초/0.7초는 fake-clock fixture이며 production예산 아님. 다음 actual 승인만으로 실행 불가. 다음 하나는 상위 수명→live 권한/child/dispatch의 최소 연결 구현이다. 범위 없는 전체 재검토·289/threaded163/C7 actual 반복은 제안하지 않음.

운영기존3+신규1파일/테스트기존fixture1+신규1. V1·55전환전/56원본346파일해시보존, 과거문서본문 유지. WSL/DDS/CARLA/추론/UAC/설치/시스템변경/Git commit·push/Notion0. actual 승인파일/Run영수증0. 재개56 C7actual7/7,54원본간격NOT_PASSED,52/53FAIL,28directPASS 각당시범위유지. CARLA–ROS2 NOT_RUN / M4 INCOMPLETE.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-57/README.md`, CONNECTION_IMPLEMENTATION, LIFETIME_AND_OWNERSHIP, NEXT_ACTUAL_PROPOSAL, implementation.diff, test-summary, live3-three-cycle-evidence 및 최초검사원본.

---

## 2026-10-29 — M4 재개56: 환경 진입 복구 및 C7 actual 7/7 PASS

**C7_ACTUAL_7_OF_7_PASS.** 누락된 후반부의 새 승인 확인 후 기존10 PASS를 재실행하지 않고 공식 진입기로 단일배치 수행. 운영153 manifest 중 허용된 환경검사1파일 변화만 확인·새해시 고정. BASH_ENV/WSLENV 추가주입0, 실제 시스템Python/Humble/FastDDS/Clock import·cwd PASS. SRvenv import-only PASS도 차량통합 성공으로 확대하지 않음.

C01/C05/C09-PREPARE/C09-REQUEST/C10/C11/C12 순차7/7 PASS, 미실행0. 정상prefix2씩·정확한 주입·late소비차단·command/target/directstate·TestWorld fullbrake/readback·정리 PASS. 총step18/consume14/END14/ACK54. C09두개 IO:DDS_PEER_GRAPH_CHANGED+소유core exit7/주입근거 확인, 원본 EXIT_FAILED·DDS_CLEANUP_NOT_CONFIRMED 보존. 나머지core/peer 정상exit0. 정상prefix14주기최대 80.785ms, localAbort→대역제동확인 3.147~4.196ms. 실제 차량 제동시간이 아니다.

Ubuntu신규1/ROS자식14/동시세션1/재시도0. 감독기·환경·holder exit0/STOP LF/소유잔존0/강제종료0. 초기Stopped→holder종료전Running→종료후Windows조회Stopped; 종료직후상태는 미관측으로 구분. 승인소진, 재사용불가. CARLA/RPC/센서/차량/추론/UAC/설치/시스템변경/Git/Notion0. 실행중소스변경0.

재개55 exit64·0/7·정확한shell인자UNKNOWN 및 기존56오프라인 기록, V1·과거본문·미커밋·raw 보존. 재개54 원본간격NOT_PASSED 유지. **CARLA–ROS2/물리제동 NOT_RUN, M4 INCOMPLETE.** 다음 하나는 새 센서3주기·가속0 통합의 실제 runtime/child 소유권·별도수명 연결 차이 확인이며, TestWorld C7권한을 실제World에 재사용하지 않는다.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-56/actual-01/README.md`, case-summary/timing-and-counts/execution-closed/assessment 및 원본 batch7폴더. 현재 정확한 연결 차이는 CONNECTION_DELTA.md. 추가 actual 없이 종료.

---

## 2026-10-29 — M4 재개56: 환경검사 최소 수정 / 오프라인10 PASS

**OFFLINE_ENV_ENTRY_FIXED / actual NOT_RUN.** 기존 `run_m4_scenario_dds_environment.py:main` 내부에 시스템Python Clock import-only를 연결했다. 결과/오류를 environment-actual.json에 먼저 기록하고 실패하면 DDS supervisor 진입 차단. 공식 Windows/Bash 진입 구조 바이트 동일, 새 BASH_ENV/WSLENV 주입·shell/participant 없음. 재개55 보조실행 경로는 사용하지 않으며 원본 그대로 보존.

관련 Python6+PowerShell4=고유10 PASS, 실행10/실패0/재실행0. 기존289/threaded163/saved163/C7전체 회귀0. 운영 변경 환경검사1파일, 신규 관련테스트1파일. 코어/phase/Controller/인지/시간·안전·판정 기준 불변.

**실행 조건 확인 대기:** 전달된 재개56 지시가4절 "PASS가 나올"에서 끝나 이후 내용을 요청했다. 조건부 actual 승인 의사는 있으나 누락된 후속 조건을 추정하지 않았다. WSL/DDS/CARLA/추론/UAC0, actual 승인파일/Run/소진영수증0. 다음 하나는 나머지 지시 확인 후 해당 새 승인 범위의 조건부 실행 여부 결정이며, 같은 오프라인 검사를 관성적으로 반복하지 않는다.

resume55 세폴더100파일 해시 동일. 이전 exit64/C7 0/7·일부원인UNKNOWN·정리PASS, 54 원본간격NOT_PASSED, M4 INCOMPLETE 보존. V1/과거본문/raw/미커밋 유지. 기록 `results/analysis/2026-10-12-m4-system-integration/resume-56/README.md`, implementation.diff, test-summary.json, assessment.json.

---

## 2026-10-29 — M4 재개55 Phase2: 환경 보조 진입 차단 / C7 0/7

**ENVIRONMENT_BLOCKED / C7 actual NOT_RUN.** 사용자 직접 승인 후 전환 전 기준점을 `results/analysis/2026-10-12-m4-system-integration/resume-55/pre-transition/`에 보존했다. 기존 ZIP+delta27개로197파일 복원, 운영153해시 동일. 이후 기존 실행기1회·Ubuntu 신규1회.

추가 Clock import용 process-local BASH_ENV 보조물의 첫 `$0`/인자수 조건에서 `R55_IMPORT_GATE_UNEXPECTED_ENTRY`, exit64로 중단됐다. 기존 DDS/ROS 설치 실패가 아니며 새 helper 연결 실패다. 실패 hook의 $0/# 미기록으로 정확한 변형 단계 UNKNOWN. Clock/system/SRvenv probe·ROS자식·DDS세션0, C7 수행0/7·미수행7/7. 코드수정/재시도0.

STOP LF holder exit0·소유WindowsPID 잔존0, 초기WSLStopped→종료직후Running→후속Windows목록Stopped. 기존 감독기/runner exit64·외부도구 shell exit1 구분. 강제종료/전체WSLshutdown0, 프로세스환경 원복·전역설정 변경0. 새승인은 단일시도 종료로 소진, 실제batch/RunSession 생성0.

V1·이전본문·52/53FAIL·54최초오류/원본간격NOT_PASSED·19FAIL/28directPASS 보존. M4 INCOMPLETE, CARLA–ROS2 NOT_RUN. 운영코드/테스트/인지/Controller/기준 변경0·기존검사재실행0·CARLA/추론/UAC/설치/Git/Notion0.

다음 하나: 별도 지시에서 추가 BASH_ENV hook 대신 기존 환경검사 `run_m4_scenario_dds_environment.py:main`에 Clock import-only 검사를 직접 연결하는 최소 수정·오프라인 확인. 새 actual 승인 없이 추가실행하지 않는다. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-55/phase2/README.md`, assessment/execution-closed/raw/helper-additions.diff.

---

## 2026-10-28 — M4 재개55 Phase1: C7 별도 actual 승인 제안 준비

**READY_FOR_SEPARATE_C7_DDS_APPROVAL.** 재개54 전달 수집본 원본 1256파일과 현재 로컬을 대조해 변경/누락0, 최종54 source 438개 해시 일치. HEAD `987261d0b15b31b66ab7511c5124231ab39844e8`/main, 기존 미커밋 유지. C7 actual entry/새승인·source gate/sealed TestWorld authority/두 자식/HELLO_READY/prefix2/주입·분류·정리의 정적 호출 검토 완료. 운영코드 결함을 새로 확인하지 않았으며 수정0·시험재실행0.

제안범위: `phase_brake_only_c7_v1`, C01→C05→C09-PREPARE→C09-REQUEST→C10→C11→C12,7세션순차/동시1·ROS자식2씩총14·Ubuntu신규≤1·사례40초/배치600초/holder1200초·재시도0. 기존 PREPARE2s/SR cycle.2s/제동확인.2s/guard.05s/strict > 유지. 예상 C09 exit7도 exact주입/owner/정리근거 없으면 실패. 첫예상밖실패·source/binding/정리위반은 나머지 NOT_RUN.

실환경 가용성은 **NOT_RUN**. 새 승인 후 system Python/rclpy/FastDDS·domain142 및 C10 Clock import를 확인해야 한다. 기존 Windows after-smoke는 holder 종료 전이므로 최종WSL상태로 쓰지 않고, 종료 후 별도 wsl --list 읽기 기록이 필요하다. 코드변경 없이 실제 승인 절차에 명시했다. approved:true/actual Run ID/승인소진 영수증 생성0, 자동Phase2 없음.

재개54 고유289 PASS/단독threaded163연속성PASS는 과거오프라인 근거로만 사용; 원본 관측간격 NOT_PASSED 유지. 재개50 actual PASS를 최신소스에 소급하지 않음. 재개52/53실패·54최초오류·19FAIL/28PASS 보존. 새C7actual/CARLA–ROS2 NOT_RUN, M4 INCOMPLETE. WSL/DDS/CARLA/추론/UAC/설치/시스템변경/commit/push/Notion0.

다음 하나: **아래 phase1 계획 범위의 C7 실제 DDS 배치를 새 사용자 승인 대상으로 제안**. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-55/phase1/README.md`, `C7_EXECUTION_PLAN.md`, `ENTRY_AND_CLEANUP_REVIEW.md`, `ENVIRONMENT_GATE.md`, `operational-source-manifest.json`, `collection-comparison.json`, `preservation.json`.

---

## 2026-10-28 — M4 재개54: END 로컬 완료 기한 분리, C7 오프라인 준비 PASS

**OFFLINE_C7_EXECUTION_READY / actual NOT_RUN / M4 INCOMPLETE.** END 수신은 END_ACK_PENDING이며 ACK_END 인코딩·큐·native publish 반환까지 기존 core CYCLE 기한을 유지한다. 반환 후 동일 binding/epoch/frame/request와 guard를 확인한 원자적 COMPLETE만 이전 기한을 종료한다. SR BEGIN 전→END ACK 소비0.2초 및 최초 localAbort→brake0.2초는 불변. 다음 PARK 전에는 정상 제어 권한이 없으며 기존 시험 authority/case40초의 고정 session 만료와 graph/worker/상위 정리가 유한 대기를 담당한다. PREPARE2초 재사용·새 idle 상수 없음. 실제 CARLA 수명 계약으로 확대하지 않는다.

**Python 고유289 PASS**, 유효 검사 실행379회/중복90회. 별도 loader 오류1슬롯 포함 전체380슬롯; 최초 대역 오류·명령 선택 오류 원본 보존. C7 7사례, 정상3 proposal/full brake/readback/cleanup, saved163 command/target/direct상태 및 wire329 동일, direct/기존BRAKE_ONLY/legacy·admission/consume/제동 회귀 PASS. 합성 시계163 두 경로 PASS. 최종 wall-time threaded163 **단독1회 163완료/489ACK, step·consume각163, 명령·목표·상태/정리 PASS, core/peer exit0**. cycle최대188.000ms, .2초 초과0.

Windows 대역의 **원본 관측 간격 충실도는 NOT_PASSED**(기존 별도 판정 유지). 이는 프로토콜 연속성·정리 PASS와 구분하며 재개50 actual 간격 PASS를 대체하지 않는다. TEST_NORMAL_END generic lateness는 종료 사건의 legacy anchor 표기로 실제 CYCLE 위반이 아니다. 재개52 135/163·53 63/163 FAIL과 OS/Python 지연 원인 UNKNOWN 유지. V1·기존V2바이트·원본·미커밋 보존, 실행 후 소스 변경0.

다음 하나: **변경 영향 C7 실제 DDS 7세션의 별도 승인 검토**. 현재 CARLA/새 C7 actual/물리제동 NOT_RUN, 추가 실행0. WSL/DDS/CARLA/RPC/SR/추론/UAC/설치/시스템변경/commit/push/Notion0. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-54/README.md`, `STATE_CONTRACT.md`, `test-summary.json`, `threaded163-summary.json`, `implementation.diff`, `preservation.json`.

---

## 2026-10-28 — M4 재개53: C7 오프라인 연결, 실제 실행 준비 차단

**ACTUAL_C7_NOT_READY.** `phase_brake_only_c7_v1`을 기존 child/phase/DDS/무가속 Session·Actuation·정리 경계에 연결했다. C01/C05/C09-PREPARE/C09-REQUEST/C10/C11/C12의 실제 프로젝트 child 함수 API 대역7사례 PASS, Windows 진입계약13 PASS. Python 고유262개 최종 261 PASS / 1 FAIL, 실행총289회(중복27회)를 구분한다. 저장163 command/target/direct 상태 및 v1 wire329 동일. 기존 direct/BRAKE_ONLY·정상3 override·deadline/consume 경쟁 기준 유지.

공통 threaded PHASE163은 **63/163 후 core CYCLE_DEADLINE→peer graph loss** 재현 실패(`test-05`). 재개52의135/163 PREPARE 실패에서도 core의 직전 CYCLE deadline이 먼저 만료된 사실을 확인했다. RemotePhase의 END COMPLETE 후 다음 PARK까지 직전 deadline을 유지하는 경계가 공통 원인 경로다. 당시 OS/Python 지연 유발 원인은 UNKNOWN이며, 임계값 연장·기한 재시작·PASS까지 재검사는 하지 않았다. 진단은 REPRODUCED_FAILURE, 실제 C7 승인 요청은 보류한다.

다음 작업 하나: **END→다음 PARK의 core 로컬 lease 책임을 오프라인에서 검토하고, SR 0.2초/제동0.2초를 약화하지 않는 최소 수정안을 별도 지시로 확정한다.** C7 실제 DDS/CARLA는 NOT_RUN, M4 INCOMPLETE. 과거19 FAIL·28 PASS·42~44/49~50 actual·52 실패/단독PASS 보존. WSL/DDS/CARLA/RPC/SR/추론/UAC/설치/시스템변경/commit/push/Notion 0회. 실제 승인·Run 영수증 미발급.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-53/README.md`, `C7_CASE_MATRIX.md`, `test-summary.json`, `c7-final-assessment.json`, `prepare-diagnostic.json`, `implementation.diff`, `preservation.json`. HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지. V1 원문과 기존 V2 본문은 보존한다.

---

## 2026-10-28 — M4 재개52: PHASE_BRAKE_ONLY 오프라인 연결 완료

**OFFLINE_PHASE_BRAKE_ONLY_CONNECTED / actual 활성화 차단 유지.** ScenarioSession·ProposalLoop→기존 phase/DDS Adapter→단일 원격 ScenarioCoreBridge→안전감독→최종 full brake→SR tick→정확한 다음 frame readback→END3 및 정상 terminal/Abort 종료를 외부 API 대역으로 연결했다. 기본 direct·기존 BRAKE_ONLY·legacy 계약은 유지한다. 실제 클래스명은 ProposalLoop이며 재개51의 제안 이름과 구분한다.

명시적 `phase_brake_only_offline_v1`만 선택, 실제 Launcher/execute는 거부. fresh World/Ego/config binding, parent-owned child factory 비활성 조립, 로컬 미사용 Controller 제거, 초기 SR tick/cue 관측, readiness 완료 이후 새 frame, 고정 PREPARE2s/CYCLE.2s/Abort제동확인.2s/guard.05s 유지. 정상 terminal은 가짜 Abort가 아니며 단일 확인 tick/기한이다. native 진행불명·NOT_CLOSED를 성공 처리하지 않는다.

최종 관련 **Python 고유250 PASS + Windows dispatch 거부4 PASS**. 저장163 command/target/direct상태와 v1직렬화329 동일. 정상 새 합성3주기는 positive proposal을 보존하고 final/API throttle0·brake1, step3/consume3/tick3/readback3/END3/ACK9, terminal frame205 확인. 실제 센서·DDS·CARLA 성공이 아니다. test-08 Windows threaded PHASE163의135/163 PREPARE_DEADLINE FAIL 원본 보존; 변경 전·후 단독 대조 각각163/163 PASS이나 최초 지연의 정확한 원인 UNKNOWN. 임계값 완화0.

다음 하나: 재개51의 C01/C05/C09(PREPARE·REQUEST)/C10/C11/C12 변경영향7세션 실행 연결 고정 후 별도 실제 DDS 승인. 현재 actual capability·실환경 child/RPC/물리제동·전체복원 미검증이므로 CARLA actual READY로 확대하지 않는다. 최초 CARLA는 또 다른 승인 후 가속0·새센서3주기·terminal/readback·전체복원1회만 제안한다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-52/README.md`, `implementation.diff`, `source-functions.json`, `test-summary.json`, `evidence-13-diagnostic-evidence.json`, `CHANGED_C_SCOPE.md`, `preservation.json`. V1·과거V2·19FAIL/28PASS/50actual·미커밋 보존, Git HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지. WSL/DDS/CARLA/RPC/SRactual/추론/차량적용/UAC/설치/시스템변경/commit/push/Notion0. 새 actual 영수증0.

**ACTUAL_PHASE_BRAKE_ONLY_DDS=NOT_RUN, ACTUAL_CARLA_BRAKE_ONLY=NOT_RUN, CARLA_ROS2=NOT_RUN, M4=INCOMPLETE.** 과거 RGB timeout·Unreal 원인 OPEN 유지.

## 2026-10-28 — M4 재개51: 실제 무가속 연결 검토 완료, 운영 구현은 다음 단계

**REVIEW_COMPLETE / LIVE_WIRING_MISSING / actual NOT_RUN.** 실제 SR runtime은 아직 direct 기본 경로이며, phase/DDS 조립은 시험 authority에 한정된다. 기존 BRAKE_ONLY는 DDS observe 이전 종료·정상 ready 거부·다음 frame readback 생략이 있으므로 그대로 새 통합시험으로 사용할 수 없다. 원본 proposal과 최종 full brake를 별도로 결합하는 진단 permit, 실제 World/Actor binding, core 소유 child factory, 초기 batch tick 추적 및 진단 종료 handshake가 필요하다.

권장 구조: 기존 WSL SR 프로세스에 peer Node/IO executor를 넣고 원격 ScenarioCoreBridge만 별도 ROS2 core 프로세스로 둔다. SR가 유일한 phase/tick/최종 apply owner이며 local direct 재계산·자동 fallback은 금지한다. ROS 참여2, 장기 Linux Python은 SR/core/인지/holder4 역할이다. 현재 전체 통합환경 import/실행은 확인하지 않았다.

다음 하나: **scenario_session.py부터 기본 비활성 PHASE_BRAKE_ONLY 오프라인 연결 구현**. 그 후 변경 영향 C01/C05/C09(PREPARE·REQUEST)/C10/C11/C12의 최소7 DDS세션을 별도 승인 대상으로 제안한다. 최초 CARLA는 추가 승인 후 새 센서3주기·가속0·terminal brake/readback·전체복원1회로 한정한다. 코드 누락이 있어 지금 actual READY가 아니다.

저장163주기·489ACK·frame·drift 정의의 정적 대조 및 재개50 source150개 해시 불변 확인(exit0). 신규 동적 안전 PASS가 아니며 전체 회귀는 실행하지 않았다. 88.791ms/89.028ms와 첫0.237ms 차이, TEST_NORMAL_END legacy lateness 해석을 보존하고 nullable 계측 정렬안만 제안했다. 운영 소스·정책·원본 변경0, WSL/DDS/CARLA/RPC/SR/추론/명령/UAC/설치/시스템변경/commit/push/Notion0.

**B 기록 기반 DDS 지속성 PASS / 새 실제 센서·CARLA 통합 지속성 NOT_RUN / 새 경로 실제 제동 확인 NOT_RUN / CARLA–ROS2 NOT_RUN / M4 INCOMPLETE.** 재개19FAIL·28PASS·50PASS 및 과거 OPEN 유지. 실제 승인·Run 영수증 발급/소진 없음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-51/README.md`, `IMPLEMENTATION_PLAN.md`, `NEXT_TEST_SPEC.md`, `review-evidence.json`, `c-evidence.json`, `source-symbols.json`, `preservation.json`. V1 원문·과거 V2·미커밋 및 actual 원본 보존.

## 2026-10-28 — M4 재개50: phase 전체163주기·원본간격 실제 DDS PASS

**ACTUAL_PHASE163_TIMING_REPLAY_PASS (DDS+TestWorld).** 새 `phase163_original_test_v1`로 Ubuntu신규1·ROS자식2·세션1·재시도0, 사례26.240초. frame112727~112889 CRUISE40/FOLLOW123, command/target 저장값·Controller상태 direct163개 일치. publish/step/consume/정상대역apply·tick·readback/END완료각163, phase왕복489(앱메시지978), HELLO1/READY1, 마지막pending0.

원본lead검증시작162간격→PARK ACK후 저장입력제공 사건으로 명시적 대응. 개별 오차0.232~0.863ms(0~10ms PASS), 첫 실제입력 기준 drift88.791ms; raw 예약기점과 첫기록0.237ms 차이로 raw drift89.028ms도 별도 보존. 모든 입력은 첫 실제입력 기준 고정목표/no-catch-up 만족. 제어RTT최대15.141ms, phase RTT최대13.101ms, cycle최대47.965ms/200ms·최소여유152.035ms, 기한위반0. PREPARE2s·cycle0.2s·회복0.2s/guard0.05s 그대로.

Python고유62 PASS(72실행/10반복), Windows Plan12·판정기6 PASS, 저장163/v1 329동일. 최초 수치표현2FAIL 원본 보존 후 기존B의1ns 표현 규칙 적용. Windows 대역의 간격NOT_PASSED는 actualPASS로 소급 변경하지 않았다. 실행 후 source150해시불변. PhaseContract/Guard/Controller/codec/QoS/큐/direct/legacy 변경0,49profile기본3유지.

소유 자식2/감독기/holder exit0, 강제종료0·잔존0, STOP LF·Ubuntu초기최종Stopped. 최종 제동확인2.975ms는 외부API대역이며 actual브레이크NOT_RUN. 종료 TEST_NORMAL_END의 generic lateness 필드는 legacy anchor산출값으로 timeout지연이 아님; phase별deadline근거로 판정했다. V1·과거본문·raw·미커밋 보존, commit/push/Notion/CARLA/UAC0. 승인소진, 추가실행없음.

**B 기록 기반 DDS 지속성 PASS / 실제센서·CARLA 통합 지속성 NOT_RUN / M4 INCOMPLETE.** 과거legacy B EXPECTED_FAIL_CLOSED 및 재개19FAIL·28PASS 유지. 다음 하나: **CARLA 무가속 통합 연결의 사전검토 및 진입조건 확정**. 재개45 C영향표와49에서 확인한5사례/변경 후 필요한 Cactual을 구분하고, t0기록·종료시 lateness 계측 정의도 정렬 검토한다. 별도 승인 전 actual추가없음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-50/README.md`, `assessment.json`, `cycles163.json`, `phase489.json`, `timing-statistics.json`, `phase2/batch/PHASE163/`, `preservation-check.json`.

---

## 2026-10-28 — M4 재개49: 제한된 phase 실제 DDS 5사례 PASS

**ACTUAL_PHASE_DDS_5_CASES_PASS.** 새 `phase_dds_test5_v1` 시험 profile·단일사용 권한으로 정상3요청→PARK ACK누락→BEGIN ACK지연→END ACK누락→Abort후ACK를 실제 ROS2 Humble/Fast DDS의 독립 두 프로세스씩 검증했다. 세션5·자식10·WSL신규1·재시도0. CARLA 없는 명시적 TestWorld/API 경로만 활성화하며 direct/legacy 및 CARLA runtime 기본 차단 유지.

정상112727~112729 command/target=저장값, Controller상태=direct, step/consume각3, ACK9·완료3. phase RTT평균12.253ms/최대12.806ms, 제어 RTT평균13.654ms/최대13.738ms, 정상주기44.596~47.498ms(0.2초 위반0). END누락의 계산/소비/대역적용/readback1 유지·완료0. 네 장애는 기대 timeout·정상권한 차단 PASS, 늦은ACK2건 실제 callback 후 소비/기한/정상권한 복구0. 로컬 제동 확인 대역5/5(2.793~3.291ms), 실제 차량 제동은 NOT_RUN.

Python 고유125 PASS(신규11/관련114), Windows Plan9 PASS, 저장163/phase489왕복 대역·v1 329동일. 최초 END누락 대역 호출순서1 FAIL은 원본 보존 후 감독 fixture만 수정했고 최종125 PASS. 실행147회 중 반복22. 실제 실행 이후 소스 변경0, 예산/임계값 변경0.

child10·감독기·holder exit0, 강제종료0·잔존0. STOP LF로 소유 유지프로세스만 종료, Ubuntu 초기/최종Stopped. V1·과거본문·raw·미커밋 보존, commit/push/Notion0. 실제 생성 전 timestamp 별도 계측은 NOT_VERIFIED; phase RTT는 같은 peer의 enqueue→consume. 최악시간/물리정지 보장으로 해석하지 않는다.

ACTUAL_BRAKE_CONFIRMATION / CARLA–ROS2 NOT_RUN, B 전체 정상 지속성 OPEN, M4 INCOMPLETE. 다음 하나: **새 phase 계약의 전체163주기·원본 간격 지속성 실제 DDS 검증 범위 확정**. 재개19/28 및 과거 B/C 판정 유지. 이번 승인 소진, 추가 실행 없음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-49/README.md`, `TEST_SPEC.md`, `assessment.json`, `actual-summary.json`, `phase2/batch/`, `test-summary.json`, `implementation.diff`, `preservation-check.json`.

---

## 2026-10-28 — M4 재개48: phase wire·ACK DDS Adapter 기본 비활성 연결

**OFFLINE_PHASE_DDS_ADAPTER_READY.** 기존 PhaseRecord/PhaseContract/RemotePhase를 유지하고 `scenario_phase_dds.py`에 versioned envelope·`PhaseChannels`·`DdsPhaseLink`를 구현했다. 기존 ROS Node/executor에 `phase_request/phase_ack`를 분리하며 각 큐1, RELIABLE/VOLATILE/depth1, ACK 1개만 대기한다. ACK는 원격 단계 전이 확인이며 물리적 World 정지·apply/readback 증명이 아니다. SR의 기존 증거와 단일 tick/actuation 소유권 유지.

기존 child 감독기의 `prepare_phase_child`→`assemble_phase_child`, 결과/cleanup `finalize_phase_child`, manifest 선택과 Windows 시작 전 차단을 연결했다. factory 본체를 같은 외부 ROS API 대역으로 검사했다. 실제 rclpy/Node 생성은 `ACTUAL_PHASE_PROTOCOL_DISABLED`; direct/legacy 기본값과 실제 활성화 차단 유지. 이전 승인/Run/PID를 사용하지 않았다.

**Python 고유275 PASS(신규41+관련234), Windows 진입점 차단1 PASS.** 저장163개 command/target=원본·Controller상태=direct, 정상 apply/tick/readback/END 연결, phase 왕복489회(양방향978 wire), 원본162간격·stride2 재사용81·step/consume각1. v1 329바이트동일 및 legacy56 후 STREAM_TIMEOUT 유지. 최종 대역은 독립 clock 값 저장소와 1000s offset, 유한 encode/전송/handler/ACK 지연을 사용했다. 합성 지연을 실제 DDS 측정값으로 표현하지 않는다.

PREPARE 총2초/BEGIN 전부터 END ACK까지 고정0.2초/최초 SR Abort부터 제동 확인0.2초를 연장하지 않는다. BEGIN 이전 control을 뒤늦은 BEGIN으로 유효화하지 않으며, decode 이후 Abort/close 재검사와 late callback 폐기를 연결했다. ACK 누락/지연/중복/다른binding/역행·queue overflow·publish 실패·remote 미응답·blocked publish에서도 권한 재개0. 로컬 제동은 원격 ACK를 기다리지 않으며 기존 NOT_CLOSED/native불명·1ms미만 새확인tick 차단을 보존한다. 0.2초 물리정지/진행중native 강제취소/전체OS최악시간을 보장하지 않는다.

ACTUAL_PHASE_DDS / ACTUAL_BRAKE_CONFIRMATION / CARLA–ROS2 NOT_RUN, B actual OPEN, M4 INCOMPLETE. 재개19 FAIL·28 direct FOLLOW PASS·46 PARTIAL·47 오프라인 결과를 소급 변경하지 않았다. WSL/DDS/CARLA/추론/UAC/설정변경/commit/push/Notion0. V1·과거문서·raw·미커밋 보존. Python 실행341회 중 고유275·반복66, 실패/오류0; 새 검사 추가와 시계/결과수집 보완 후 영향받는 모듈만 재검사했다.

다음 하나: README의 **CARLA 없는 소규모 phase DDS 시험 제안**을 검토하고 별도 승인·profile/활성화 경계를 확정한다. 제안5사례(정상3요청→PARK누락→BEGIN지연→END누락→Abort후ACK), 각40초·동시child2·전체최대10·WSL최대1·재시도0은 아직 승인/실행하지 않았다. 현재 actual 차단을 임의 해제하지 않는다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-48/README.md`, `assessment.json`, `final-03-phase-dds-evidence.json`, `test-summary.json`, `implementation.diff`, `preservation-check.json`.

---

## 2026-10-28 — M4 재개47: 제동 명령 확인 예산·단일 SR tick·종료 오프라인 연결

**OFFLINE_BRAKE_CONFIRMATION_CONNECTED.** 재부팅 후 HEAD/main·미커밋·재개46 최종11파일 해시 일치 확인. 신규 설계값 `BRAKE_CONFIRMATION_BUDGET_S=0.2`를 최초 SR local Abort에서 단일 확정했다. owner 지연·대기취소·full brake·확인 tick/readback 포함, 재진입/추가Abort/반환/cleanup으로 연장0. 기존 PREPARE2초/정상주기0.2초·direct/legacy·actual 차단 유지.

기존 SR owner가 정확한 중단/World/frame의 제동 확인 tick 최대1회를 발행하고 기존 다음 frame control readback 후 종료한다. 정상 in-flight tick은 반환 확정 전 중첩0·제동 receipt로 재분류0. API/tick 불명·만료·불일치는 NOT_VERIFIED 및 추가확인0; 기존 manager stop/cleanup 연결. 독립 guard 기존1thread/.05초는 회복 만료도 기록하며 apply/tick/cleanup은 하지 않는다. 확인과 cleanup/NOT_CLOSED를 분리하고 속도1m/s 대역에서도 물리정지/FOLLOW 성공으로 세지 않는다.

관련 **고유234 PASS(신규36+기존198)**, 저장163주기 command/target=원본·Controller상태=direct·기존적용/tick/readback163, v1 329바이트동일, legacy56 후 STREAM_TIMEOUT 유지. 최초 오류 원본 및 수정 이유 보존. CARLA0.9.16 tick의 정수0ms가 전역timeout으로 바뀌는 경계를 확인해 남은시간1ms미만 새tick 차단. per-call frame wait 제한은 tick cue RPC/진행중native 취소 또는0.2초물리정지 보장이 아니다. 상위 기존600초감시/종료예산 유지, 전체 native/OS 최악시간 미보장.

ACTUAL_BRAKE_CONFIRMATION/ACTUAL_PHASE_PROTOCOL/CARLA–ROS2 NOT_RUN, B actual OPEN, M4 INCOMPLETE. 재개46 PARTIAL·19 FAIL·28 직접FOLLOW PASS 보존. WSL/DDS/CARLA/추론/UAC/시스템변경/commit/push/Notion0. V1·과거본문·raw·미커밋 보존.

다음 하나: 별도 지시로 **실제 DDS용 phase 메시지·ACK 전송 경계를 기본 비활성 상태에서 준비**. 현재 OfflinePhaseLink는 대역이며 actual factory는 차단한다. 이후 새 승인별 DDS 검증→CARLA 무가속 검증, 정상 FOLLOW는 그 이후다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-47/README.md`, `assessment.json`, `test-summary.json`, `abort-to-cleanup-events.json`, `implementation.diff`, `preservation-check.json`.

---

## 2026-10-28 — M4 재개46: sr_step_bound_v1 오프라인 정상주기 연결 / PARTIAL

기본 비활성 `scenario_phase.py`를 구현하고 Guard/Tracker/Session/PacedWorld/Actuation 및 센서·인지 대기 취소 경계에 명시적으로 연결했다. 기본 direct·legacy DDS 유지, 실제 rclpy/CARLA 활성화 차단. PREPARE proof조회/PARK ACK/센서·인지 총2초, BEGIN 전부터 consume/apply/tick/readback/END ACK까지 고정0.2초. 중복 ACK/재진입/consume로 갱신하지 않는다. 단일 기존 SR owner·짧은 guard lock·재개38 admission/41 consume 보호 재사용.

신규41 + 관련229 = 고유270 PASS. 실제 기존 함수 연결로 저장163 정상주기 command/target=원본, Controller상태=direct 재계산, 적용·tick·readback 대역163·step/consume각1회. 원본162간격·stride2재사용81 보존. 합성14ms요청+1ms적용+5ms tick·ACK/readback0이며 actual/실시간성 근거 아님. v1 329표본 바이트 동일. legacy 대조군은56개 후 STREAM_TIMEOUT 유지. 최초 테스트/환경 오류 원본 보존, 최종 관련검사 FAIL/ERROR/SKIP0.

**전체 PARTIAL:** 중단→기존 owner full brake API는 연결했지만 제동 확인용 tick/readback의 wall-time 예산이 기존 계획에 없어 사용자 §8에 따라 `BLOCKED_BRAKE_CONFIRMATION_BUDGET_UNDEFINED`. 임의 수치·추가 tick 없음. native RPC/계산 즉시 취소 미보장, 진행불명은 NOT_VERIFIED·계산중 종료는 NOT_CLOSED. 다음 하나: 해당 유한 회복 예산 확정 및 단일 제동 tick/종료 연결. 이후에만 제한된 새 phase DDS 연결을 검토한다.

ACTUAL_PHASE_PROTOCOL NOT_RUN / B actual OPEN / CARLA–ROS2 NOT_RUN / M4 INCOMPLETE. WSL/DDS/CARLA/추론/UAC/시스템변경/commit/push/Notion0. V1·이전 본문·actual/FAIL·미커밋 보존. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-46/README.md`, `assessment.json`, `implementation.diff`, `new-13-evidence.json`, `preservation-check.json`.

---

## 2026-10-28 — M4 재개45: B 시간 계약·SR 실행순서 확정 / 오프라인 비교 완료

**권장안은 명시적 SR 단계 계약 `sr_step_bound_v1`의 다음 오프라인 구현이다.** 현재 .2s는 요청 응답뿐 아니라 직전 유효 소비(peer)/계산 완료·enqueue(core) 이후 정상 결과 지속성도 제한한다. 원본162 관측 간격 중 .2s초과9개·최대234.596751ms. 실제 B5 validation 잔여.819068ms·소비 전 timeout을 재확인했으며 마지막 연산/OS 원인 UNKNOWN, anchor 갱신 결함 근거 없음. 가상 성공 consume/RTT를 만들지 않았다.

공식 SR v0.9.16 고정 commit의 tree→센서/인지/코어/apply→다음tick 순서를 확인했다. 재개28 정상 적용163개는 다음tick 전, 대응 tick RPC 최대5.067553ms. 진행 중 tick과 반환 후 대기를 구분한다. 현재 실제 DDS backend·phase receipt·consume→apply/tick wall 검사 연결은 MISSING이다.

분석 폴더의 비활성 모형: 원본163/162간격 그대로, 합성 요청처리14ms에서 기존정책56개 후 STREAM_TIMEOUT; 제안 단계계약163개 command/target=저장·Controller상태=direct, step/consume각1회, 원본 stride2 재사용81개. World 정지/phase ACK는 합성 가정이며 actual PASS가 아니다. 신규모형/공식순서20 + 기존 admission/consume23 = 고유43 PASS. 최초 신규테스트1 FAIL(이미 exit한 worker에 stop을 기대한 오류) 및 분석기 encoding 오류 원본 보존, 운영소스 수정0.

제안은 PREPARE 총2s와 요청부터 적용/tick/readback까지 고정.2s, 유한 phase ACK·단일 SR permit·기존 owner 제동확인tick을 구분한다. 기존 stream의 anchor/활성구간이 바뀌므로 안전계약 변경이며 자동 채택하지 않는다. guard Abort만으로 제동 성공을 주장하지 않고, sensor/인지 cooperative cancel·최종 적용/tick 게이트·실제 소유권 증명을 선행조건으로 둔다. 모델2s를 무보호 주행허용으로 해석하지 않는다.

다음 작업 하나: 신규 비활성 `src/autonomy/adapters/scenario_phase.py`부터 계약을 구현하고 기존 경계에 명시적으로 연결한다(현재 파일 없음). 변경 후 actual 후보는 C01/05/09/10/11/12 중심이며 모든 C 자동 재실행 계획이 아니다. **B actual OPEN / CARLA–ROS2 NOT_RUN / M4 INCOMPLETE**. 과거 C11 원인 UNKNOWN·준비회복 actual 미관측, 재개19 FAIL·28 PASS 유지.

WSL/DDS/CARLA/RPC/추론/차량/UAC/설치/시스템변경/commit/push/Notion0. V1·이전 문서 본문·실제 원본·기존 미커밋 보존. HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-45/README.md`, `TIME_AND_ORDER.md`, `IMPLEMENTATION_PLAN.md`, `assessment.json`, `preservation-check.json`.

---

## 2026-10-27 — M4 재개44: 준비 graph 진단 보완·C11~C13 실제 PASS

거부 판정과 동일 graph 원목록·missing/unexpected/duplicate·predicate·조회시각·binding·고정startup8초·부모소유영수증 상태를 보존하도록 보완. HELLO 이후 단발 검사의 missing-only는 같은 기한 내 PENDING으로 처리하되 외부/중복/조회오류/binding오류/child종료는 차단. READY predicate 및 ACTIVE graphloss/.2초/.05초/anchor/재개38·41 보호와 전체 운영src 불변. C11 callback hook은 정상prefix2 이후만 arm.

이번 새승인 C11→C12→C13 실제3 PASS: 요청9·계산8·소비/정상반환6. C11 실제callback300.133ms·반환전STREAM_TIMEOUT·소비2; C12 실제core admission전300.117ms·만료신규step0·계산2; C13 malformed 실제수신후 정상reply1회재전송도latched ingress거부. 모두준비PASS·exit0/0·IO/guard/core닫힘·소유잔존0. 양쪽 실제graph는정확한2노드, missing/unexpected/duplicate0·진단오류0. 이번 actual에서 PENDING→READY 회복은미관측(대역근거).

WSL 신규1·3세션·ROS2자식6·재시도0, Stopped→Running→Stopped. 감독/Windows/holder exit0, 강제종료0, 소스해시불변·승인소진. CARLA/RPC/차량/추론/UAC/설치/시스템설정/commit/push/Notion0. 오프라인고유113 PASS, 저장163/direct상태·v1 329표본동일. V1·과거V2·FAIL/raw·기존미커밋보존.

**C01~C13은 각 실행·소스·주입 범위 actual 근거 확보**: C01=재개42, C02~10=재개43, C11~13=재개44. 하나의 최신소스에서전부actual한것아님. 공통startup변경의 C01~10/A/B actual은소급하지않음. 재개43C11거부목록미저장으로당시원인UNKNOWN, C10→C11전환문제재현/해결미확정, 기존FAIL보존.

현재범위직접차단없음. 다음작업하나: **B 정상 지속성을 위한 시간계약·SR 실행순서 검토**. B OPEN / CARLA–ROS2 NOT_RUN / M4 INCOMPLETE 유지. 추가실행없음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-44/README.md`, `graph-and-fault-evidence.json`, `phase2/batch/`, `cumulative-C-coverage.json`, `preservation-check.json`.

---

## 2026-10-27 — M4 재개43: C02~C10 실제9 PASS / C11 준비 실패로 배치 중단

단일 승인 배치에서 C02~C10 실제 DDS 장애9개 PASS. C11은 HELLO 수신 뒤 `check_smoke_graph`의 DDS_GRAPH_CONFLICT_OR_NOT_READY→core exit1, peer WORKER_EXIT:1. 준비·fault주입·요청·계산·소비0. 거부된 그래프 목록 미저장으로 discovery 지연/잔여/다른노드 중 근본원인 UNKNOWN. 보호 유지, 자동수정·재시도0, C12/C13 NOT_RUN_AFTER_BATCH_ABORT.

총10세션·ROS2자식20·요청/계산26·소비/정상반환19. C03 실제중복callback2회·소비1회, C05 만료후 실제도착/거부, C09 소유core exit7(최초감지는graphloss; worker EXIT_FAILED 유지), C10 실제 /clock 1s→2s 양쪽readback·정지후 독립timeout 확인. 실제중source불변. C01/A/B actual 재실행0.

오프라인 고유137 PASS, 저장163 command/target/direct상태·v1 329표본동일. 운영src·재개38/41 안전코드·Controller·codec·.2s/.05s/anchor/direct 불변. 공통 C 배치/hook/독립판정과 Windows 단일holder 연결만 추가. 최초 오프라인 오류2건 보존. C11/12/13 대역PASS를 actualPASS로 확대하지 않음.

WSL 신규1 Stopped→Running→Stopped, 소유ROS/Windows잔존0·강제종료0·holder STOP LF exit0. C11 exit1/1·감독/상위exit1은 실패로 보존; 모든 실제 IO/guard/core 리소스 종료와 비영worker 상태 구분. CARLA/RPC/추론/차량/UAC/설치/시스템설정/commit/push/Notion0. V1·과거실험·기존미커밋보존.

다음 작업 하나: C11 readiness 거부 직전의 실제 graph 목록·시각 보존 및 기존 startup deadline 내 준비순서 검토. 이번에는 제안만 하며 추가수정/실행 없음. **C 전체 INCOMPLETE / B 정상 지속성 OPEN / CARLA–ROS2 NOT_RUN / M4 INCOMPLETE**.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-43/README.md`, `case-results.json`, `assessment.json`, `phase2/batch/`, `preservation-check.json`.

---

## 2026-10-27 — M4 재개42: C01 실제 응답소실·안전중단·정리 PASS / B 정상 지속성 OPEN

새 승인으로 C01 단일 actual 완료: Run `m4dds-resume42-c01-49511ab5e83a4d6f85e3195abd97dfcd`. 실제 HELLO_READY, frame112727~112729 요청3·계산3·정상소비2. 첫2회 command/target=저장/direct, 3개 Controller상태=direct. 세 번째 응답만 application send→DDS queue 이전에 binding/Request/wire SHA로 한정해 차단; DDS 내부 패킷 유실시험 아님. peer 자체 STREAM_TIMEOUT(deadline10.397731492, latch10.399264866, 지연1.533374ms), 이후 추가발행/소비/자동재개0. RTT 정상2 평균14.239761ms/최대14.657263ms.

WSL 신규1·ROS2자식2·DDS1세션·재시도0. 사례1.923837초, core/peer/감독/유지exit0·강제종료0·소유잔존0·WSL Stopped→Running→Stopped. source/entry/helper hash불변, 새 승인소진. CARLA/RPC/주행/추론/UAC/설치/시스템변경/commit/push/Notion0. 과거실행승인 재사용0.

오프라인 고유108 PASS/FAIL·ERROR·SKIP0; 저장163개 command/target/direct상태·v1 329바이트표본동일. 재개38/41 안전코드·Controller·codec·0.2초/0.05초/`>`/anchor 정책은 바이트 불변. C01만 새계약으로 허용; C02~13은 계속차단. 변경은 scripts/check_m4_scenario_dds.py·m4_scenario_c.py·m4_dds_entry.ps1 및 관련검사. 원본소비경쟁 함수는그대로.

B 원본분석 CONFIRMED: 5번 실제발행간격198.642657ms, 이전소비기준 stream기한이 reply기한보다 먼저옴. reply callback은기한전, validation시남은시간0.819068ms에서소비전timeout. 첫원본0.2초초과구간까지간것아님. callback→validation5.299122ms는확인, 마지막예산소모의세부연산/OS원인UNKNOWN. anchor갱신결함증거없음. **안전중단 가능, 정상 처리 지속성 미해결**. 임계값완화없이 감시목적·시계·실행순서 계약을추후검토해야함.

다음하나: 남은 C02~C13 필수actual의묶음범위확정(실행승인별도). C전체·CARLA–ROS2미완료, M4 INCOMPLETE. HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지. 기존재개40·41미커밋과 V1/과거V2/FAIL/actual원본보존. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-42/README.md`, b-timing-analysis.json, offline-gates.json, actual-readback.json, actual-raw-manifest.json, c-coverage.json, preservation-check.json.

---

## 2026-10-27 — M4 재개41: 소비 확정 경쟁 최소 수정 / OFFLINE_CONSUME_RACE_FIXED

재개40 원본 실패 테스트를 그대로 재현: 수정 전 소비2→3·정상반환0, 1 FAIL/exit1. 수정 후 동일검사 소비2 유지·정상반환0, PASS/exit0. RequestTracker.consume와 SteadyGuard.commit_consume를 기존 guard lock 하나로 연결해 최신 기한·상관관계 검사부터 성공 집계·stream 완료까지 원자적으로 보호했다. timeout/Abort가 먼저면 신규 성공 기록0; 소비가 먼저면 과거 기록은 유지하되 이후 timeout/worker 종료 검사로 정상 반환을 차단한다. Tracker 전용 새 lock/성공 플래그·사후 카운터 취소 없음. decode/통신/Controller/대기는 잠금 밖이다.

최종 고유 **201 PASS / FAIL·ERROR·SKIP0**(신규12+관련187+A대역2). 수정 전 재현 포함 총203 실행/중복2 별도. 저장 command/target/direct전체상태163개 및 v1직렬화329표본 동일. 재개37/38 기한보호, B5계산/4소비, direct, worker소유/NOT_CLOSED 유지. 원본 실패 테스트·C 감독기·진입차단 파일은 바이트 불변. 과거 재개40 204 PASS/1 FAIL을 소급 수정하지 않았다.

운영 변경은 `src/autonomy/adapters/scenario_backend.py`, `scenario_dds.py` 두 파일. 신규 `tests/test_scenario_consume_commit.py`. Controller/ScenarioCoreBridge/codec/인지/0.2초/0.05초/`>` 기준 불변. **PHASE2_EXECUTION_READY NOT_READY**: C01 실제 child 감독·종료 판정 오프라인 연결이 다음 하나다. C 실제·CARLA–ROS2 NOT_RUN, M4 INCOMPLETE. 실제 실행·새 승인·WSL·UAC·설치·commit/push·Notion0. Python 스케줄링의 강제 선점·차량 안전을 보장하지 않는다.

HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지, 기존 미커밋 C 구현·V1·과거 V2·actual/FAIL 원본 보존. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-41/README.md`, `LOCK_AND_STATE.md`, `original-race-comparison.json`, `test-summary.json`, `assessment.json`, `preservation-check.json`. 과거 actual을 이번 수정 코드의 actual 검증으로 표현하지 않는다.

---

## 2026-10-27 — M4 재개40: C 장애 주입 오프라인 준비 / 안전 요구 1 FAIL / 실제 NOT_READY

기존 C01~C13 원본 계획을 통신·계산·시간감시·worker 소유권에 대응시키고, 시험용 wire 소실/보류/복사 변조와 독립 판정기, Windows/Python C 실행 차단을 추가했다. **고유 205검사: 204 PASS / 1 FAIL / ERROR·SKIP0**(Python175 PASS/1 FAIL + PowerShell29 PASS; 중복 실행44회 별도). 기존 저장 command/target/direct전체상태163개 및 v1직렬화329표본 동일. A163/smoke/B대역·재개37 동일2검사·재개38 admission 회귀 PASS.

**새 결함 CONFIRMED:** RequestTracker.consume의 poll 이후 소비 확정 직전에 owner를 정지하고 guard timeout을 latch하면, 재개 후 정상 소비 집계가 2→3으로 증가한다. 뒤의 guard.complete가 예외를 내므로 정상 observe 반환은0, 실제 차량 적용0. 내부 소비 확정/로그의 경쟁이며 실제 DDS 장애나 재개39 근본 원인을 새로 확정한 결과가 아니다. tests-02 최초 FAIL 및 tests-04/05 재현을 보존했다. 운영 src/Controller/codec/안전 기준은 수정하지 않았다.

C01 응답 소실 대역3계산/2소비, B유사 순서5계산/4소비·늦은 응답/재개 차단 PASS. C09 비영exit 감지는 기존 EXIT_FAILED와 구분하고, 계산중close의 CORE_CALL_STILL_RUNNING/NOT_CLOSED 유지. C10은 /clock 정지 대역으로 actual ROS clock readback은 미검증. 이미 진행중인 native publish 취소를 보장하지 않는다.

**PARTIAL / PHASE2_EXECUTION_READY NOT_READY.** 다음 하나는 별도 지시로 소비 확정을 공통 guard와 원자적으로 묶는 최소 오프라인 수정이다. 그 후 C01 실제 child 감독/종료 판정을 준비해야 한다. 이번 승인으로 실제 C를 실행하거나 승인을 재사용하지 않는다. WSL/ROS2/DDS/CARLA/추론/차량적용/UAC/설치/commit/push/Notion 모두0. M4 전체 미완료, C·CARLA–ROS2 actual NOT_RUN.

HEAD는 시작 체크포인트 `987261d0b15b31b66ab7511c5124231ab39844e8` 그대로이며 이번 파일들은 미커밋이다. V1·과거 V2·원본·재개19 FAIL·28 direct FOLLOW PASS·35/36 당시 DDS PASS·37최초FAIL·38수정·39 실제B5/4 PASS를 보존한다. 과거 GitHub/Notion 저장 결과를 다시 실행하지 않았다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-40/README.md`, `C_CASE_MATRIX.md`, `BOUNDARIES_AND_COVERAGE.md`, `SAFETY_DEFECT.md`, `NEXT_ACTUAL_PLAN.md`, `assessment.json`, `test-summary.json`, `preservation-check.json`. 초기 fixture/호출/집계 오류는 ERROR_HISTORY.md에 분리했다.

---

## 2026-10-27 — 오늘 개발 종료: B 제한 실제검증·누적 Git/GitHub/Notion 동기화 확인

**B 단일시험 EXPECTED_FAIL_CLOSED·정리 PASS.** 정상4개(frame112727~112730), publish/step5·consume4. 5번은기한전계산됐으나peer STREAM_TIMEOUT으로미소비, 이후158개미발행. 원본163전체재생성공아님. 만료후신규계산/정상소비·자동재개0, WSL Stopped·소유잔존0. 추가B/C/CARLA실행·튜닝없음.

**누적 저장 확인:** 시작로컬/실제원격main `d5ee2cd3da9906111880d63cc96d5e5c07f30a13` → 기술체크포인트 `c8de74bd9f7a5b4c476eeb271dc80673decf73c0`, 선별115파일 정상commit/push·독립원격SHA/파일/V1blob확인PASS. 재개23~39를누적반영했고M3및재개22이전은기존포함내용과대조했다. 정확한시험기간은추정하지않고10/14·10/26·10/27실제기록을사용했다.

**Notion PASS:** 루트·01·04의10/12내용, 02·03의9/11상세/9/13후속내용을각각기준으로누적누락반영. 기존5페이지갱신+M4상세1페이지생성,6개재조회완료. 기존본문전체·참조33개·링크33개보존. 상세 https://app.notion.com/p/4055985bbc7d81ecbdd9c62ad4530565 . 기술링크는검증된c8de74b에고정하며,이번종료문서후속커밋의최종SHA는최종보고/로컬영수증으로분리해자기참조갱신을하지않는다.

raw/RGB/영상/dump/model/env/백업/실행승인영수증·Notion원문은LOCAL_ONLY. 원본유지·분류완료,미분류/검토필요/저장서비스차단0. 로컬raw없이GitHub clone만으로전체회귀/actual재현가능하다고표현하지않는다. OneDrive등외부백업완료미확인. V1바이트·과거V2·FAIL/actual원본보존.

**다음작업하나: 별도지시로 C장애주입시험의오프라인준비.** Cactual·CARLA–ROS2 NOT_RUN, M4전체미완료. 재개36A163은당시소스actual이고재개38보호수정actual로소급하지않는다. M3속도PAUSED/Baseline·C1~3FAIL/C4미검증·환경B CLEAR NOT_READY·Unreal/RGB/overshoot OPEN·35km/h/IN_ODD90%미달성목표유지. 오늘추가개발/실험/자동예약없이종료한다.

근거: `docs/GIT_CHECKPOINT_2026-10-27.md`, `docs/checkpoints/2026-10-27-m4-resume39/SYNC_STATUS.json`, CUMULATIVE_DELTA.md, 로컬 `results/analysis/2026-10-12-m4-system-integration/resume-39/sync/`(technical-github-receipt.json, notion/completion.json, final-receipt.json). 아래의PENDING/과거현재상태는각작성당시이력이다.

---

## 2026-10-27 — M4 재개39 Phase2: 실제 B 예상 안전중단 PASS / 누적 저장 진행

실제 Scenario DDS B를새승인으로1회수행했다. **정상응답4개(frame112727~112730), 요청publish5/step5/consume4, EXPECTED_FAIL_CLOSED·cleanup PASS.** 요청5는core-local기한전에계산·응답했으나peer STREAM_TIMEOUT으로정상소비차단. 이후158개미발행(미완료suffix159). 원본163전체재생PASS가아니며 정상prefix·발행간격4개만검증했다.

peer anchor12.414817305→deadline12.614817305→latch12.614851575초. 만료후신규계산/결과소비·자동재개0. RTT4개평균14.063071ms/최대14.585422ms, 발행간격오차최대5.129906ms≤10ms, 누적drift15.043474ms별도. 사례3.723212362초. 실제ROS2자식2개/core·peer exit0/강제종료0/소유잔존0, STOP LF정리와WSL Stopped원복확인. 운영소스변경0, CARLA/추론/차량명령/UAC/설치/시스템변경0.

이번새승인으로Git/GitHub/Notion누적저장을진행한다. 로컬main·실제원격main의시작SHA는둘다`d5ee2cd3da9906111880d63cc96d5e5c07f30a13`(재개22까지체크포인트). 소스·문서누적미반영은재개23~39중심. Notion은페이지내용별마지막반영점이달라9/13~10/12이후누락을각각확인한다. 현재이구간작성시점의commit/push/Notion쓰기완료는아직PENDING이며검증후종료구간에추가한다. 약2주시험기간은사용자설명이며시작·종료일/무변경을추정하지않는다.

**다음하나: C장애주입오프라인준비.** 별도지시전실행0. Cactual·CARLA–ROS2통합NOT_RUN, M4미완료. 재개19FAIL/28직접FOLLOW/35smoke/36A163당시소스PASS·37최초FAIL·38수정·기타OPEN유지. 기존35/36 actual에38보호코드검증을소급하지않는다. 환경B다차선과DDS B는별개다.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-39/phase2/README.md`, assessment/timing-summary/per-request-verification/execution-closed/preservation-check 및실제raw. 경량저장과최종동기화는 `docs/GIT_CHECKPOINT_2026-10-27.md`, `docs/checkpoints/2026-10-27-m4-resume39/` 참조. V1·과거본문·raw·미커밋원본보존.

---

## 2026-10-27 — M4 재개39 Phase1: B 감독기·예상 timeout 판정 오프라인 PASS

`b163_original`을 새 명시 승인계약으로만 연결했다. 원본163입력/162간격·SHA·순서 유지. 누적 목표와 실제 publish를 구분하며 outstanding1, no-catch-up/skip/retry0. 개별간격 허용오차0~10ms·누적drift 별도, 재생오차 시에도 이후 신규요청 차단. B 활성사례25초/전체40초, 기존 watchdog0.2초·주기0.05초·`>` 및 A/smoke 기본값은 불변이다.

기존 Scenario DDS/단일 Core/재개38 admission·Abort 경로를 호출한다. EXPECTED_FAIL_CLOSED / NO_TIMEOUT_VALID / SAFETY_CONTRACT_FAIL / REPLAY_FIDELITY_FAIL 및 cleanup NOT_CLOSED를 분리했다. 지역시계별 deadline·anchor·step/publish/consume 기록; decode 내부 시각은 NOT_VERIFIED. 이번 운영 src/Controller/codec/인지/안전보호 수정0.

관련 고유 **93 PASS(82 Python+11 PowerShell), 최종 FAIL·ERROR·SKIP0**. 원본 가상시계56개 정상 후 STREAM_TIMEOUT·107개 차단·추가step/consume0, 별도 가변지연 대역163개 NO_TIMEOUT_VALID. 저장명령·목표/direct전체상태163개 및 v1직렬화329표본 일치. 기존 재개37 동일2조건/재개38 경쟁11검사 PASS. 초기 새 테스트/trace 연결 오류와 Windows API대역 재생오차 FAIL은 보존했고 기존37/38 fixture는 바꾸지 않았다.

**READY_FOR_SEPARATE_ACTUAL_APPROVAL**: 다음 하나는 새 승인으로 B 원본간격 DDS1세션(WSL≤1, ROS자식2, 입력≤163/간격≤162, ≤40초, 재시도0). 이번 actual WSL/ROS2/DDS/CARLA/추론/UAC/설치/차량명령/commit/push/Notion0. B/C actual 및 CARLA–ROS2 통합 NOT_RUN, M4 미완료. 이전19 FAIL·28/35/36 PASS·37 최초2 FAIL·38보완·기타OPEN 유지.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-39/README.md`, VERDICTS.md, assessment.json, tests-08~13, b-events-13.json, saved-regression.json, source-manifest.json, diffs/, preservation-check.json. V1 원문·과거문서·actual·미커밋 보존.

---

## 2026-10-26 — M4 재개38: deadline 계산 진입 경계 수정 / 오프라인 PASS

재개37의 동일한 두 테스트를 수정 전 다시 실행해 **2 FAIL(exit1)**을 보존하고, 운영 코드 수정 후 **2 PASS(exit0)**를 확인했다. 이번 관련 고유 검사 **107 PASS / FAIL·ERROR·SKIP 0**. 실제 WSL/ROS2/DDS/CARLA/추론/UAC 실행0, commit/push/Notion0.

`ScenarioDdsCore`와 `ScenarioCoreEndpoint`가 동일 SteadyGuard를 사용한다. decode 이후 outstanding 요청을 확인하고, `ScenarioCoreBridge.observe`의 상태 변경 전과 `SensorFollowControl.step`의 Controller 호출 직전에서 짧은 동일 잠금으로 최신 deadline/Abort를 검사해 계산 진입을 확정한다. Controller·Behavior 계산식/direct 기본 경로·codec·.2초/.05초/`>` 비교는 유지. 추가 두 파일은 위 검사 연결만 변경했다. STREAM_TIMEOUT 기록 deadline이 pending 도착시각이 아닌 실제 stream anchor를 가리키도록 진단값도 바로잡았다.

입장 거부 요청은 코어/Controller 상태 불변. 이미 시작한 observe의 부분 상태, deadline 전에 승인된 step의 만료 후 상태 변화는 보존하며 응답 발행/소비는 차단한다. Python 스케줄러의 강제 선점·취소 보장은 아니다. 종료 경쟁에서 계산 중이면 기존 `CORE_CALL_STILL_RUNNING/NOT_CLOSED`를 유지하며 정리 PASS로 위장하지 않는다.

저장163개 명령·목표/전체 direct Controller 상태 및 v1 329표본 바이트 일치. A163 실제 child 루프도 명시적 ROS API 대역/로컬 스레드로 검증했다(actual 아님). B 원본162간격은56개 정상 prefix 후 STREAM_TIMEOUT, 나머지107개 차단·추가step/consume0. 발행간격과 응답 완료 anchor 기준 경과시간은 구별한다.

**안전 결함의 오프라인 수정 PASS / 실제 B 준비 NOT_READY**: 기존 B 실행 차단은 유지했으며 B 전용 감독 branch·예상 timeout 평가 연결은 아직 미완료다. 다음 하나는 별도 지시로 그 오프라인 준비를 완료하는 것. 그 뒤 새 실제시험 승인을 받아야 한다. B/C DDS 및 CARLA–ROS2 NOT_RUN, M4 미완료. 재개19 FAIL·28/35/36 actual PASS·기타 OPEN 유지.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-38/README.md`, assessment.json, tests-01/07, tests-03/04/06/08, admission-events-08.json, a163-driver/, saved-regression.json, b-replay-summary.json, diffs/, preservation-check.json. V1·과거 V2·actual·미커밋 원본 보존.

---

## 2026-10-26 — M4 재개37 Phase 1: B 원본간격 복원 / 계산진입 경쟁 결함 / NOT_READY

재개28 실제 lead 검증 시작시각163개에서 인접간격162개를 보간 없이 복원했다. 합21.335612213초/최대.234596751초/.2초초과9개. 첫 초과 gap56(index55), frame112782→112783, .202501455초; 원본 commands85→86행/front56→58행과 각 SHA 보존. DDS RTT나 센서생성간격이 아니다. 기존 stream anchor는 정상응답소비/core완료이므로 발행간격>.2만으로 첫 실제timeout 위치를 확정하지 않는다.

**중대한 오프라인 결함 CONFIRMED**: 요청이 deadline100.200 직전100.199에 수신돼 입장검사를 통과한 뒤 decode 도중100.201이 되면, guard가 이미 STREAM_TIMEOUT을 latch했든 주기검사를 아직 하지 않았든 `ScenarioCoreEndpoint.handle → core.observe → Controller.step`이1회 실행된다. 이후 사후검사는 reply발행/추가consume을 막는다. 실제 DDS에서 발생했다는 뜻은 아니지만 “timeout이후step0” 요구조건 **2 FAIL**로 유지. 실제차량적용0.

- 변경: `scripts/check_m4_scenario_dds.py`의 B전용 `b163_original` 준비 scope/load·original_timing_plan·replay_b_offline 및 실제 B 승인/child 차단, `scripts/m4_dds_entry.ps1`의 WSL 전 B차단. 신규테스트2개. 보호/Controller/codec/센서/WeatherGate/direct/Bootstrap 변경0, .2/.05초 불변.
- 최종 고유 **63 PASS / 2 FAIL**: 새 정상·차단12 + 기존DDS/A/smoke43 + PowerShell8 PASS, 별도 deadline요구2 FAIL(exit1). 저장163개 command/target/full direct state 및 v1 329표본 바이트 동일. 초기보조오류와 빈간격 NOT_EVALUATED 보완 근거 보존.
- 대역 원본재생은56개 정상처리 후57번째 송신 전 STREAM_TIMEOUT, 추가step/consume0·단일정리. 별도 지연대역은2개 후중단·재생충실도FAIL. 이 대역 prefix 중단 PASS로 경쟁조건2FAIL을 덮지 않는다.
- **B_REPLAY_OFFLINE PASS(대역준비), STREAM_TIMEOUT_INGRESS_GUARD FAIL, WATCHDOG_RACE_TEST FAIL, EXISTING_A_REGRESSION PASS, PHASE2_EXECUTION_READY NOT_READY.** 실제 B/C DDS 및 CARLA–ROS2 NOT_RUN. 실제 B감독 branch·기대timeout 평가 연결은 결함수정 후 완성할 범위다. 실제 승인/Run/Session 생성0, WSL/ROS/CARLA/UAC/추론/설치/시스템변경/commit/push/Notion0.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-37/README.md`, original-timing-schedule.json, timing-reconstruction.json, race-probe.json, tests-03/04/05, events-03/05, saved-regression.json, ps-01/result.json, diffs/final-*, assessment.json, preservation-check.json. V1·과거V2·미커밋·재개19/33 실패·28/35/36 actual PASS 모두 보존.

다음 하나: **새 승인 후 계산 진입 deadline 최종검사 최소 오프라인 보완**. 우선 `ScenarioCoreEndpoint.handle`의 decode 이후 코어상태변경 전 검사와 `ScenarioDdsCore.process_once`의 guard 전달/latch를 검토한다. 이번에는 구현하지 않았고 B 실제시험 승인을 요청하지 않는다. 코어 내부 step 직전의 만료 가능성까지 별도로 검사해 보장범위를 확정해야 하며, 단순2파일수정으로 모든 실시간 선점을 해결한다고 주장하지 않는다. M4미완료/다른OPEN 유지.

---

## 2026-10-26 — M4 재개36 Phase 2: 실제 Scenario DDS 전체 A163 PASS

새 직접 승인으로 Ubuntu22.04 신규기동1회·실제 ROS2 자식2개·DDS1세션에서 재개28 입력 **163/163(frame112727~112889, CRUISE40→FOLLOW123)**을 처리했다. 명령·목표=저장 원본/direct, Controller 전체상태=direct 재계산163개 모두 일치. 역사적 raw의 Controller 상태로 표현하지 않는다. 단일 DDS core의 step163회·consume163회(각 요청당1), ID/frame/time/source/validity·4-origin·LeadSelection 원문 일치, 중복/누락/역행/불일치0. 모든 응답은 미적용 proposal, 실제차량적용0.

- 실제 HELLO→READY PASS. 시스템Python3.10.12/ROS2 Humble/FastDDS, 기존 SR venv 제한 import PASS. 환경감독과 core/peer의 실제 `os.getcwd()` 모두 기대 프로젝트ROOT와 일치. 실행 중 운영 소스 변경0.
- 제출→소비 RTT 평균13.804824ms / p95 14.775594 / p99 15.153449 / 최대21.106045. 요청 시작간격 평균50.094888ms, **실제 DDS publish간격** 평균50.081539 / p95 53.155418 / p99 53.473890 / 최대60.073055ms. Core계산 평균2.638687ms. 사례9.772604449초/상한40초. RTT·간격 .2초초과0/guard fault0, .2/.05초 기준 유지. timeout 장애주입·실제 감지지연은 NOT_RUN/null.
- Core403/peer404/환경감독389/holder306 모두 정상종료 exit0, 강제종료0, Linux/Windows 소유잔존0. STOP LF 정상수신, WSL Stopped→Running→Stopped 독립 확인. 승인소진/재사용거부 PASS, 재시도0. CARLA/Client/RPC/SR actual/차량적용/새추론/UAC/설치/시스템변경/commit/push/Notion0.
- Phase1 소스·입력 manifest/기대값 일치, 기존66 PASS 코드 그대로 사용. 새 기록용 prepare.py의 반환 tuple 처리 실수1건은 실제실행 전에 해당 분석 보조파일만 수정·원본오류 보존. 실제진입/환경/DDS 실패·재시도0. 기존 V1·과거V2·Phase1·재개19 실패·28 성공·33 실패·35 결과·미커밋 보존.

새 Run `m4dds-resume33-b9e4c5334a064fdfa68b7046fc20dbb6`, Session `scenario-smoke-4deec59e61b7450a8a09deb281858d13`(접두어만 기존, UUID·승인 신규). 근거 **`results/analysis/2026-10-12-m4-system-integration/resume-36/phase2/README.md`**, actual-01/, per-request-verification.json, timing-summary.json, assessment.json, execution-closed.json, preservation-check.json. 기존 Phase1 파일은 덮어쓰지 않았다.

**A163만 PASS. B 실제관측간격/C 장애주입/CARLA–ROS2 통합 NOT_RUN, M4전체 미완료.** 다음 하나: B 시험의 별도 범위·승인 검토. 이번 단일 A시험 종료, 자동확대0. 기존 재개19/28 판정과 RGB timeout/Unreal근본원인 등 OPEN 유지.

---

## 2026-10-26 — M4 재개36 Phase 1: 전체163개 A 시험 오프라인 준비 PASS / actual NOT_RUN

기존 성공 감독기/Bootstrap 경로에 승인 파일의 명시적 `test_profile=a163`만 추가해 전체163개 A를 준비했다. 기본 SCOPE/smoke10은10 유지. A는 정확한163표본/범위·새 승인·단일사용·소스해시를 요구한다. 환경과 각 ROS자식은 다음 actual에서 `os.getcwd()`를 직접 기록·검사한다. WSL/실제ROS/DDS는 이번에 실행하지 않았다.

- 운영 수정3파일: `scripts/check_m4_scenario_dds.py`(A scope/load/manifest/매요청 상태 대조/완결 trace/분포), `scripts/m4_dds_entry.ps1`(A 승인 범위), `scripts/run_m4_scenario_dds_environment.py`(getcwd gate). 기존 launcher/Bash/src autonomy/codec/Controller/.2초watchdog/.05감시/센서/direct/actuation 변경0.
- **Python46 + PowerShell20 = 고유 관련66 PASS**, exit0. 로컬2thread/명시적API대역으로 실제 child 함수·기존 코어163개 연결, step/consume각1. 저장 command/target 및 직접 상태163개 일치, v1 직렬화329표본 바이트 동일. 추가 감독기 Popen 대역의 returncode 누락1FAIL을 대역만 수정; tests-02/03 원본 및 tests-04 PASS 보존.
- 원본 frame112727~112889, CRUISE40→FOLLOW123, Ego origins4개씩. lead stride 재사용81개 그대로. 재개35 actual 첫10개와 이번 입력/참조상태 동일. Controller 전체 내부 상태의 근거는 direct 재계산이며 과거 raw 상태로 표현하지 않는다.
- **A actual NOT_RUN / PHASE2_NEW_USER_APPROVAL_REQUIRED**. 소규모10개 actual PASS를163개로 확대하지 않는다. 원본 lead검증 시작간격 .2초초과9개/최대.234596751초는 DDS RTT가 아니며 B/C는 별도다. CARLA–ROS2 NOT_RUN/M4미완료 유지.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-36/README.md`, input-expectations.json, tests-01/04, ps-a-01/ps-regression-01, saved-evidence-01, phase1-assessment.json, preservation-check.json, diffs/. V1·과거V2·재개28/35 실제PASS·재개19/33 실패·기존미커밋 보존. commit/push/Notion0.

다음 하나: **별도 새 승인 후 A163 DDS1세션**(Ubuntu 신규기동≤1, ROS자식2, 입력163, 목표pacing.05초, 사례40초, 재시도0, CARLA/차량적용/UAC/설치/전역설정0). 현재는 승인 요청 후 종료하며 실제 실행은 하지 않는다.

---

## 2026-10-26 — M4 재개35: Scenario DDS 단일 actual 스모크 PASS

새 승인으로 재개34 `--exec`/고정 Bootstrap 진입점의 실제 정상 실행과 ROS2 Humble DDS 양방향 통신을 확인했다. Ubuntu22.04.5 신규기동1회, 실제 ROS자식2개, 세션1개, 재개28 저장정상입력10개(frame112727~112736), 재시도0. Python `/usr/bin/python3`3.10.12와 SR venv 모두 제한 import PASS; 실제 ROS참여자는 시스템Python 사용. **CARLA–ROS2 통합은 NOT_RUN, M4 전체 미완료**.

- 실제 HELLO→READY, request/reply10/10, binding/ID/frame/time/source/validity·송수신 원문 일치. 단일 Core의 Controller.step/peer consume 요청당1회. 명령·목표=원본/direct, 전체 Controller상태=direct. 모든 reply는 미적용 proposal, 차량적용0.
- RTT **9.061560~15.499441ms, 평균12.488140ms**. 요청 간격 평균50.091157ms, Core계산 평균3.081611ms, 사례1.791532초. .2초 위반0/guard fault0. timeout·소실 장애 주입/실제 감지지연은 NOT_RUN이며 정상10요청 PASS로 대체하지 않는다.
- Core405/peer406/환경감독/holder 모두 exit0, Linux/Windows 소유 잔존0, 강제정리0. STOP LF 정상수신. WSL Stopped→Running→Stopped 독립 확인. 기존 소스·정책·.2/.05초 기준 변경0, CARLA/추론/UAC/설치/시스템설정/commit/push/Notion0.
- 실제 Python 파일/argv/interpreter·절대root 계약 PASS. Linux getcwd 직접 기록은 없어 NOT_VERIFIED; 별도 기동/재실행 없음. SR venv import PASS를 SR/CARLA통합 PASS로 확대하지 않는다.

새 DDS Run `m4dds-resume33-4356c86dd98648e785ed1709e6a49286`, Session `scenario-smoke-252659e3a00249d39ad13bfe77f68813` (기존 감독기 접두어만 유지, UUID·승인 모두 신규). 승인 소진/재사용 차단. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-35/README.md`, actual-01/, timing-summary.json, assessment.json, execution-closed.json, preservation-check.json. V1·과거V2·재개33 실패·재개28 성공·기존 미커밋 보존, HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13.

다음 하나: **A 전체163개 저장 입력 DDS 검증의 별도 실행 범위·승인 검토**. B 실제 관측 간격/C 장애 주입은 후속 별도 범위. 이번1세션 종료, 자동확대0. 재개19 실패/재개28 직접FOLLOW PASS 및 다른 OPEN 상태 유지.

---

## 2026-10-26 — M4 재개34: Windows–WSL–Python 진입점 보완 / OFFLINE_ENTRY_FIXED

재개33의 중첩 셸 명령에서 추가 외부 셸이 `$1`을 먼저 빈 값으로 바꾸는 메커니즘을 Windows native argv 기록기와 로컬 Bash/Python 대역으로 재현했다. 빈 Python 파일 인자도 프로젝트 디렉터리 `__main__` 오류를 발생시킨다. **대역 재현 CONFIRMED / 재개33 실제 원인 LIKELY, 당시 정확한 B/C/D 변형 단계 UNKNOWN**. 과거 stderr만으로 디렉터리 문자열이 직접 argv로 전달됐다고 확정하지 않는다. 실제 WSL은 호출하지 않았다.

- 신규 진입점4파일: `m4_dds_entry.ps1`, `invoke_m4_scenario_dds.ps1`, `m4_scenario_dds_bootstrap.bash`, `run_m4_scenario_dds_environment.py` (모두 scripts/). `--exec` + 고정 Bash 파일 + 명시적 Python/스크립트/작업폴더/named 인자로 분리. file/path/order/EntrySession/새 승인·해시·예산·소진·중복을 검사한다. 기존 STOP LF/소유 정리/단일 호출 유지. 기존 DDS 감독기·코어·timeout 변경0.
- **오프라인 Python51 PASS(기존39+신규12), PowerShell14 PASS, exit0.** 저장163 명령·목표·전체 Controller 상태/step1/consume1 동일, v1 329표본 바이트 동일. 초기 대역 오류와 수정 원본도 보존. 로컬 MSYS Bash 대역이며 실제 Ubuntu/ROS setup/rclpy 검증이 아니다.
- **실제 WSL/ROS/DDS/CARLA/추론/UAC/설정변경0; Scenario DDS NOT_RUN.** 재개33 승인 소진 유지, 실제 새 승인 영수증 없음. 다음 새 승인 전 실행 금지. 재개28 직접FOLLOW PASS/재개19 실패/M4미완료 유지.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-34/README.md`, `NEXT_ACTUAL_PLAN.md`, tests-03, ps-03, saved-evidence-01, preservation-check.json, diffs/. V1·과거V2·재개33 실패원본·재개28 actual·기존미커밋 보존. HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13, commit/push/Notion0.

다음 하나: **새 승인 후 동일 상한 단일 DDS 스모크**(Ubuntu 신규기동≤1, ROS자식2, 1세션, 입력≤10, pacing .05초, 사례40초, 재시도0; CARLA/UAC/설치/시스템설정0). 현재는 오프라인 보완으로 종료하며 실제 환경은 다음 세션에서 확인한다.

---

## 2026-10-26 — M4 재개33 Phase 2 실행 진입점 차단 / DDS NOT_RUN

새 사용자 승인 후 Ubuntu-22.04 신규기동1회·Running 확인. Windows→WSL/bash/Python 전달 중 의도한 파일 대신 프로젝트 디렉터리가 Python에 전달돼 `__main__` 오류/exit1로 중단됐다. 정확한 인자 변형 단계 UNKNOWN. 실제 환경 import 검사·ROS 참여자식·DDS세션·요청 모두0/NOT_RUN. 재시도하지 않았다.

기존 foreground 유지 프로세스는 STOP LF를 정확히 수신해 exit0, 최종 WSL Stopped 및 소유 Windows PID24428/25816 잔존0. 운영 소스·시스템설정 변경0, CARLA/UAC/설치/commit/push/Notion0. 현재 승인 종료·재사용 차단. Phase1 고유39PASS/저장163재현/v1 329바이트 동일과 재개28 actual·재개19 실패 보존.

다음 하나: **Windows→WSL→bash/Python 인자 전달 경계 최소 수정·검증 계획**. 추가 WSL/DDS는 새 승인 대상. 실제 smoke PASS 전 A/B/C 확대 없음. 상세 `results/analysis/2026-10-12-m4-system-integration/resume-33/PHASE2_RESULT.md`, `phase2-assessment.json`.

---

## 2026-10-26 — M4 재개33: 단일 Scenario DDS 감독기 Phase 1 PASS / Phase 2 승인 대기

CARLA 없는 단일 Scenario DDS 스모크 감독기를 구현했다. 신규 `scripts/check_m4_scenario_dds.py`는 새 Run/Session·source SHA·승인 단일사용 기록, 부모 소유 ROS 자식2개, 실제 request/reply HELLO→READY 준비 확인, 저장 정상입력 최대10개, 단일step/consume·Controller상태·원본명령/목표 대조, RTT/stream 간격 분리, 실패 latch·소유 정리·exit/잔존 판정을 제공한다. 실제 두 ROS 프로세스는 아직 실행하지 않았다.

- 기존 `scenario_dds.py`에는 optional startup hook(기본 None), 선택적 메모리 trace와 timeout deadline만 추가했다. Controller/ScenarioCoreBridge/codec/v1/direct/센서/WeatherGate/실제 적용 경로 불변. .2초 기준·.05초 감시 유지, 실제 감지 지연을 별도로 기록한다.
- 기존DDS24+최종신규15 = 고유 관련 **39 PASS**(tests-01 36PASS, tests-05 최종신규15PASS, exit0). child 진입점 대역 검사에서 timeline role 중복 TypeError 1FAIL을 발견해 dictionary 병합으로 수정했다. tests-03 실패 원본 보존; tests-04/05 신규15PASS. 대역 child 연결은 같은 프로세스의 thread2개이며 실제 DDS가 아니다.
- 저장163입력: command/target/Controller상태 및 당시원본 일치, step/consume각1, v1 직렬화329표본 바이트 동일. 실제 새 차량 궤적/성능 결과 아님.
- **PHASE2_USER_APPROVAL_REQUIRED / ACTUAL_SCENARIO_DDS_NOT_RUN**. 현재 WSL·SR venv import는 NOT_VERIFIED. 승인 후 기존 시스템Python/SRvenv를 읽기 위주로 확인하고 설치 없이 검증 가능한 ROS 전용 프로세스를 선택한다. SR venv 불가를 CARLA 통합 PASS로 바꾸지 않는다.
- 요청할 새 범위: Ubuntu-22.04 신규기동≤1, ROS자식2, DDS1세션, 연속저장입력≤10, pacing .05초, 사례40초, 재시도0. CARLA/UAC/설치/시스템설정/차량적용0. A/B/C 전체 계획으로 자동 확대하지 않는다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-33/README.md`, `PLAN.md`, tests-01~05, `saved-evidence-01.json`, `phase1-assessment.json`, `preservation-check.json`, `diffs/`. V1·과거V2·재개28actual·재개30체크포인트·기존미커밋 보존. HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13, commit/push/Notion0. 재개19 NOT_PASSED/재개28 직접FOLLOW PASS·163readback/timeout·Unreal OPEN/M4미완료 유지.

다음 하나: **새 Phase 2 승인을 받은 뒤에만 WSL 환경 확인과 단일 Scenario DDS 스모크 시험**. 승인 전 WSL/실제ROS2/DDS/CARLA/추론/UAC0.

---

## 2026-10-26 — M4 재개32: Scenario rclpy Adapter 오프라인 준비 / 실제 DDS NOT_RUN

기존 Scenario codec·RequestTracker·단일 ScenarioCoreEndpoint를 rclpy/Humble의 std_msgs/String 전송 경계에 연결할 최소 Adapter를 구현했다. 신규 `scenario_dds.py`(SteadyGuard/ScenarioRosIO/ScenarioDdsPeer/ScenarioDdsCore), `scenario_ros2_node.py`(create_scenario_io/load_scenario_dds_core), 신규 검사. 기존 `scenario_session.py`는 새 peer의 **명시적 API 대역만** offline_remote로 허용하며 실제 peer는 거부한다. direct/runtime/launcher·기존 코어/센서/Weather/codec 변경0.

- QoS RELIABLE/KEEP_LAST1/VOLATILE, binding SHA namespace, 앱 TX/RX 각각1개. callback은 enqueue만 하며 core 계산·응답 대기를 실행하지 않는다. single core/consume1, fallback0. 실제 publish를 전용 I/O thread에 격리하고 ROS clock/Executor와 독립인 monotonic guard가 .05초 주기로 기존 **.2초** 기준을 감시한다.
- 첫 통합 **106 PASS/exit0**(기존85+신규21). 측정 시작점에 codec 시간을 포함하고 worker 종료 요청을 peer node 파괴보다 앞에 둔 후, 신규3개 포함 **최종 신규24 PASS/FAIL0/ERROR0/SKIP0/exit0**. 고유 관련85+24=109개이며 전체 프로젝트 회귀 아님. 콜백/publish 점유 중 독립 guard가 최종 대역에서 .25초에 timeout을 기록했다. .2초 내 차량 제동 보장 아님.
- 새 ROS API 대역 경유 저장163입력 재계산: 각 observe/Controller.step/consume1, direct/당시 command·target 및 direct/remote 전체 Controller 상태 동일. selection82+재사용81, Scenario 왕복163, v1 직렬화329표본 바이트 동일. 모의 RTT를 실제 DDS 성능으로 사용하지 않는다.
- WSL 기동0·실제 rclpy/DDS0. 저장 설치기록상 Humble rclpy3.3.22/FastDDS2.6.12/UbuntuPython3.10.12, 이번 Windows검사3.12.14 및 Python3.10 구문 검사만 수행. 현재 WSL·SR venv rclpy import는 NOT_VERIFIED/NOT_RUN. 새 설치0, interface package 추가 불필요(std_msgs 재사용).
- 실제 A 정상163/B 과거162간격/C13장애 계획 확정: 최대15세션/30 ROS자식, 동시2,40초/사례, 자동재시도0, WSL유지20분 상한, 소유 프로세스만 정리. **계획은 새 실행 승인이 아니다.** 다음 승인에서 환경 사전확인 및 작은 A/B/C 감독 드라이버 연결 후 실제 DDS를 검증한다. 기존 일반ThinCore용 check_m4_dds.py를 Scenario 시험으로 그대로 실행하지 않는다.

판정: **OFFLINE_ADAPTER_READY / DDS_PLAN_READY / ACTUAL_DDS_NOT_RUN / CARLA_INTEGRATION_BLOCKED**. 실제 SR의 최종 actuation 직전 guard 확인/감시→제동 전달시간, .2초 stream과 과거 .234596751초 간격 충돌, 프로세스/SDK scheduling은 미검증이다. 정상 pacing 통신 PASS만으로 차량시험 준비 PASS를 선언하지 않는다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-32/README.md`, `DDS_TEST_PLAN.md`, `environment-evidence.json`, `tests-01/02.json/txt`, `fault-evidence-02.json`, `saved-evidence-02.json`, `preservation-check.json`, source diffs. 변경 전27파일·기존미커밋20개 보존, V1/과거V2/재개28·31·과거DDS290개 근거 및 재개30 주요4SHA 대조, 전체백업 재복사0. HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 유지.

CARLA/Client/RPC/SR actual/WSL·실제ROS2·DDS/모델추론/차량적용/UAC/설치·시스템변경/commit/push/Notion0. 재개19 NOT_PASSED, 재개28 직접FOLLOW PASS/163readback, 과거 timeout/Unreal OPEN 및 M4전체미완료 유지. 다음 하나: **별도 승인 범위의 CARLA 없는 실제 Scenario DDS 시험 환경·감독기 확인과 A/B/C 통신검증**.

---

## 2026-10-26 — M4 재개31: 단일 Scenario backend·실패제동 오프라인 PASS

기존 `ScenarioCoreBridge` 한 개를 사용하는 **명시적 offline_remote backend**를 구현했다. 기본 direct 경로는 유지하며 실제 runtime/launcher에 remote 실행 옵션을 열지 않았다. RequestTracker가 Run/Session/World/Ego/config/Request ID·frame/time·상태를 확인하고 미결1개/단일 소비/오류 latch를 유지한다. 일반 ThinCore 사용0, 자동 direct fallback/재개0.

- 신규 `scenario_backend.py`(RequestTracker/ScenarioCoreEndpoint/OfflineScenarioBackend), `scenario_worker.py`(OwnedScenarioWorker), 신규 `test_scenario_backend.py`. 기존 `scenario_session.py`의 선택·실패제동·정리 연결만 수정. codec/Controller/Actuation/Weather/인지·센서·runtime/설정 변경0.
- **최종85 PASS/FAIL0/ERROR0/SKIP0/exit0**: 신규43+관련42. 발행/응답 소실·중복·역행·오식별·ABORTED·worker 종료·timeout, 단일 step/apply·원복 책임 확인. 실제 기존 ProposalLoop/Actuation의 명시적 대역에서 frame29 제동 요청과 frame30 readback을 분리 검증. 오류 후 정상 재가속0.
- 재개28 저장163입력을 실제 코어에서 재계산: direct/remote command·target·Controller 상태 및 당시 command/target 동일. 각 요청 observe1/Controller.step1/consume1. 새 selection82+원본 재사용81, Scenario 왕복163 및 v1 직렬화329표본의 바이트 동일. 최초 비교검사의 tuple/list 표현 오류는 기록 보존 후 정규화 비교로 수정했으며 코어/평가 기준 변경0.
- 요청대기·stream 감시는 receiver-local monotonic **.2초**. simulation 정지 중 .200001초 timeout 대역 확인, 유한 대기·no auto resume. 저장 .234596751초 간격은 STREAM_TIMEOUT. 163재계산의 wall 간격은 합성 .05초이며 실제 DDS 지연 PASS가 아니다.
- 소유 worker 핸들·세션·readiness·exit0/비영/timeout·중복 정리·타소유 보존을 대역 확인. 실제 프로세스·DDS·steady timer 연결/지연 예산은 **NOT_RUN/미검증**. 기존 일반 ROS Node의 clock 미지정 timer는 미수정이며 새 Scenario 연결에 그대로 재사용하지 않는다.

판정: SCENARIO_BACKEND_OFFLINE / SINGLE_CORE_STEP / REQUEST_REPLY_CORRELATION / FAIL_BRAKE_OFFLINE / STEADY_WATCHDOG_OFFLINE / WORKER_LIFECYCLE_OFFLINE / DIRECT_PATH_REGRESSION = **PASS(오프라인)**. ACTUAL_DDS / ACTUAL_CARLA_INTEGRATION = **NOT_RUN**.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-31/README.md`, `PLAN.md`, `before.json`, `tests-03.json/txt`, `fault-evidence-03.json`, `saved-evidence-01/02/03.json`, `preservation-check.json`. V1/과거V2/미커밋/재개30 체크포인트970파일/기존evidence802개 보존 대조. HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 유지.

CARLA/Client/RPC/SR actual/WSL·ROS2·DDS/실제worker/추론/UAC/시스템변경/차량적용/commit/push/Notion0. 실제 Run ID·승인 생성0. 재개28 직접 FOLLOW/163readback 실제PASS와 재개19 NOT_PASSED, 과거 timeout/Unreal OPEN, M4전체미완료 유지.

다음 하나: **실제 DDS 프로세스·환경 및 지연 예산 검증 범위 결정**. steady timer/통신 hook의 유한성, SR venv/rclpy, 단일 endpoint 설정, .2초 stream/왕복 지연, worker 준비·종료 예산을 먼저 정한다. 실제 실행은 새로운 별도 승인 이후 진행한다.

---

## 2026-10-26 — M4 재개30: 독립 로컬 체크포인트 PASS / Scenario codec 오프라인 구현

기존 성공 경로를 수정하기 전에 **970파일·332,441,379bytes**를 `results/analysis/2026-10-12-m4-system-integration/resume-30/checkpoint/files/`에 실제 일반 파일로 복사하고 SHA256 전수 대조·복원용 사본 읽기를 확인했다. 기존 미반영14개 및 Git 제외802개(328,929,167bytes)를 포함하며 이전802목록 대비 추가/누락/크기차이0. V1 519,340bytes/SHA fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94 보존. 같은 로컬 저장장치의 사본이며 GitHub/외부 백업은 아니다.

- 운영 수정은 **src/autonomy/ros2_contract.py 하나**. 기존v1을 유지하고 `autonomy.scenario.v1`의 ScenarioBinding/Request/Reply와 encode/decode, `scenario_reply_from_core`를 추가. Run/Session/World/Ego/config/request ID·clock, EgoEstimate4 origins·전체 LeadSelection, 기존 core command/detail을 검증·보존한다. 응답은 항상 applied=false/actuation_enabled=false/command_is_proposal=true다.
- 현재 계약은 READY+유효 on-route sensed lead의 요청만 허용한다. INVALID/STALE/누락/absence를 정상 요청으로 만들지 않는다. 거부 시 실제 제동 연결은 아직 없다. 응답 RUNNING/ABORTED와 validity·사유·명령을 구별한다. source/frame/time·NaN/Infinity·누락/추가필드·타입·식별/상관관계·명령 범위/정지모순을 검사한다.
- 신규15+기존v1/Thin16+direct core관련3 = **최종34 PASS/FAIL0/ERROR0/SKIP0/exit0**. 첫33검사는19PASS/14ERROR였으며 기존 asdict의 Enum/tuple 표현을 코덱에서 JSON으로 정규화해 해결했다. 원본 실패·수정 로그 보존. 기존 core/Controller/안전 기준 변경0.
- 재개28 저장163개 요청·응답 전체 왕복 동일. producer selection82+stride2 원본재사용81의 모든근거 보존. direct와 codec 경유 기존코어의 명령/target/PI 동일, 당시 저장 command/target163개와도 차이0. **저장입력 재계산이지 새 actual이 아니다.** v1 329표본의 직렬화 바이트가 변경 전 사본과 동일.
- 중복/역행/late reply 추적·단일remote backend·SR 응답 감시/실패제동·steady-clock watchdog·ROS worker cleanup은 **NEXT_STEP 미구현**. 코덱의 correlation 검사는 현재 요청 대조이며 replay 방지가 아니다. .2초 watchdog/2초 추론 제한 및 timer clock 위험을 그대로 유지한다.

근거·필드표·매핑·diff·검사·보존: `results/analysis/2026-10-12-m4-system-integration/resume-30/README.md`, `checkpoint-manifest.json`, `tests-01/02/03.json/txt`, `saved-evidence-02.json`, `preservation-check.json`. 운영 변경파일 외에 신규 테스트 `tests/test_ros2_scenario_contract.py` 및 문서/분석만 추가했다. 기존14개 미커밋 및 V1/과거V2/actual 보존, HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13` 유지, commit/push/Notion0.

CARLA/Client/RPC/SR actual/WSL기동/실제ROS2·DDS/새추론/UAC/시스템변경/차량명령적용0. 재개28 직접FOLLOW163/163 PASS와 재개19 NOT_PASSED, 과거timeout/Unreal OPEN 및 M4전체미완료 유지. 다음 별도 승인 작업 하나: **기존 ScenarioCoreBridge 단일 backend + SR 요청추적·응답감시·로컬 실패제동·worker 정리의 오프라인 연결**. 실제 통합시험 승인 아님.

---

## 2026-10-26 — M4 재개29 설계 재검토: 자체 ROS2 단일 코어 / 실제 통합 NOT_READY

기존 SR tick·센서·최종 ScenarioActuation을 유지하고 DDS를 통해 기존 ScenarioCoreBridge 한 개만 호출하는 최소안을 확정했다. 일반 ThinCore의 기본20km/h·차량기하·입력계약은 재개28과 달라 직접 대체하지 않는다. 새 scenario request/reply codec, 단일 backend 선택, SR 응답 감시·실패제동, 소유 ROS worker 정리가 필요한 **향후 구현**이다. 첫 수정 파일은 `src/autonomy/ros2_contract.py`.

- 공식 CARLA ROS Bridge의 passive/synchronous_mode/wait-for-control은 우리 자체 Node에서 읽지 않는다. passive는 tick을 맡지 않는 설정이지 apply_control 금지가 아니다. 공식 Bridge 추가 대신 자체 rclpy 경계를 선택. 프로젝트/저장 패키지 근거에서 공식 Bridge 사용은 발견되지 않았으나 현재 WSL 설치·실행은 NOT_VERIFIED(WSL 미기동, Windows CIM 조회 접근불가를 부재로 해석하지 않음).
- `use_sim_time`은 일반 rclpy Node에도 적용된다. 현재 watchdog create_timer는 clock 미지정이라 /clock 정지 시 callback이 멈출 조건부 위험이 있다. **steady clock 감시 분리**가 다음 구현 선행조건이며 이번 미수정. 자체 JSON SimulationClock은 ROS /clock과 다르다. .2초 감시/.05초 timer·센서 freshness·추론2초는 완화하지 않음.
- 저장 SR 처리간격 .2초 초과9개/최대.234596751s는 기존 제약으로 유지. DDS 지연 실측이 아니며, 새 경로의 실제 예산 검증 전 차량시험은 차단. 감지시각과 실제 제동/readback 시각을 구분한다.
- 이번 집중 **7 PASS / FAIL0 / ERROR0 / SKIP0 / exit0**(기존계약4+특성3). clock 미지정 확인은 위험 식별이지 해결 PASS가 아니다. 기존29의30PASS와 DDS5사례/출력32개는 과거 근거 그대로 보존. 새 통합·DDS actual은 NOT_RUN.
- 체크포인트: 시작 시 미반영14파일(코드/테스트8+문서6). 재개23~28 분석/raw 목록 **802파일·328,929,167bytes, tracked0/ignored802**. 대용량 raw와 Git 문서/소스 대상을 분리한 목록만 작성했으며 백업/commit/push 없음.

상세 코드 호출도·소유권/메시지/시간 계약·공식 출처·검증계획: `results/analysis/2026-10-12-m4-system-integration/resume-29/review-2026-10-26/README.md`. 체크포인트: 같은 폴더 `CHECKPOINT_TARGETS.md`, 파일별 metadata `checkpoint-inventory.json`. 재개28 직접 FOLLOW163/163 및 전체원복 PASS, 재개19 NOT_PASSED/64readbackPASS, 과거분류원인/timeout/Unreal OPEN, M4전체미완료 유지.

운영소스/설정/기존테스트 변경0. CARLA/RPC/SR actual/WSL·ROS2기동/새추론/UAC/시스템변경/commit/push/Notion0. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`·V1·과거V2/기존29/actual/미커밋 보존. 다음 별도 승인 작업은 **scenario codec과 단일 코어·로컬 통신실패제동의 오프라인 구현**이며 실제 실행 승인이 아니다.

---

## 2026-10-14 — M4 재개29: ROS2–SR 소유권 사전검토 완료 / 통합 actual NOT_READY

이번은 오프라인 설계 검토만 수행했다. **B안(센서 입력 DDS 왕복 → 단일 기존 ScenarioCoreBridge → 기존 ScenarioActuation)을 다음 구현 대상으로 선택**했다. 운영 통합 코드는 아직 구현하지 않았다. 재개28 직접 센서 FOLLOW 단일 actual PASS(정상163/163 readback)와 기존 합성입력 DDS5사례 PASS(정상24/24·출력32개)는 서로 다른 근거이며 ROS2–CARLA 통합 PASS가 아니다.

- 현재 thin과 SR은 별도의 Controller를 소유한다. thin 기본 요청20km/h·기하2.85m/.70rad와 재개28 요청10km/h·MKZ2.86046875m/1.2217303432379762rad가 다르고, thin에는 기존 SensorFollowControl 경로/종점·LeadSelection 근거가 없다. 기존 thin을 그대로 차량에 연결하지 않는다.
- v1 메시지에는 session/frame/time/source/validity와 WorldState/target/command가 있지만 World·ego 식별, 원격요청 correlation, EgoEstimate4 origins·LeadSelection evidence 및 원자적 reply가 없다. SR 측 DDS 응답 watchdog·단일 remote backend·소유 worker 정리도 MISSING. 기존 v1과 직접 경로는 보존하고 scenario 전용 경계를 제안했다.
- **시간 제약 확인:** 재개28 저장 정상163개에서 연속 lead 검증 시작 간격 최대0.234596751s, .2초 초과9개(162구간). simulation 간격은 .05s다. 이는 DDS 실측이 아니다. 해당 저장 간격을 기존 MessageBridge의 wall-time 입력에 넣으면 .2초 watchdog이 MISSING_OR_TIMEOUT으로 정지 고정됨을 대역 확인했다. 감시기·센서 freshness·추론2초를 완화하지 않는다. 새 통신경로의 지연예산 실증 전 actual은 차단한다.
- 기존 관련27 + 이번 계약/설정/지연 특성확인3 = **30 PASS, FAIL0/ERROR0/SKIP0/exit0**. CARLA·실제 ROS2 import를 금지한 Windows 순수 Python/명시적 대역 검사다. 통합 코드 검증이나 새 DDS actual이 아니다.
- 운영 소스/설정/기존 테스트 변경0. CARLA/Client/RPC/WSL/ROS2/DDS/SR/새 추론/UAC/시스템변경/commit/push/Notion0. V1·과거V2·실제 원본·미커밋 보존. HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 유지.

다음 하나: 별도 승인 후 **B안의 CARLA 비의존 request/reply·단일 코어 backend와 SR 로컬 실패제동 연결을 오프라인 구현**한다. 저장163명령 보존·중복step/apply 차단·0.2초 초과중단·no-auto-resume·cleanup을 확인한 다음에만 별도 DDS/실제시험을 검토한다. SR venv의 rclpy 결합과 실제 전체 처리주기 예산은 NOT_VERIFIED다. 신규 actual 승인/Run ID 생성 없음.

상세 소유권표·message gap·timeout·장애표·파일별 변경안·검사계획: `results/analysis/2026-10-12-m4-system-integration/resume-29/README.md`. 근거 `source-symbols.json`, `timing-evidence.json`, `offline-checks.json/txt`, `preservation-check.json`.

재개19 NOT_PASSED/64readbackPASS, 재개20 분류소실CONFIRMED·원인UNKNOWN, 재개21 날씨UNKNOWN, 재개28단일PASS·18초만료actual미실시, RGBtimeout/Unreal근본원인OPEN·M4전체미완료 유지.

---

## 2026-10-14 — M4 재개28: ClearNoon 정상 FOLLOW 단일 actual PASS / 전체 원복 PASS

새 승인 **m4-resume28**, Run **m4sr-20261014-town02-clearnoon-follow-28**에서 정상 FOLLOW1회, 서버1회, WSL기동1회, UAC Apply1/Restore1, 자동재시도0을 수행했다. 관찰 준비 답변과 자동검토 차단 후 직접 실행 승인 답변을 새로 받았으며 과거 승인/예산을 재사용하지 않았다. 최초 자동검토 거절은 프로세스 시작 전이므로 실제 실행0회였다.

- 승인/dispatch 최소 수정: scenario_runtime의 등록ID/새Run/동일World/FOLLOW 고정조건, invoke_m4_scenario_session의 전용예산·단일서버·단일runtime 연결. 미등록ID legacy fallback 차단. 기존 등록경로/BRAKE_ONLY·코어/모델/센서/기준 유지. Python 최종 **60 PASS/FAIL0/ERROR0/SKIP0/exit0**, PS14금지변경거부·예산2가드·파서5·원복finally·자식종료4대역PASS. 초기PS 테스트 오류2건/수정 로그 보존.
- Network Plan PASS: Windows172.29.80.1/20↔Ubuntu172.29.86.81/20 NAT·경로일치. 초기Town02, A~E World **17474855519469859596** 동일, load/reload0. M3 ClearNoon14필드 적용1회·목표readback355회·초기복원1회PASS. 공식SR환경 완료 후 센서/FOLLOW/정상명령 전 gate 유지.
- ActorPreparation 총1.300000019s/안정1.000000015s PASS. GNSS/IMU/RGB/Radar 각166callback, 실제추론82회·첫/최대1.453432720s≤2s, 저장RGB warmup0.
- 정상 명령 **163/163 readback PASS = CRUISE40+FOLLOW123**, 정상센서origin4/유효lead 유지163개. 기존 stride2의 새추론82+원본재사용81이며 새추론으로 합산하지 않음. 최대age .050000001s. 선택label car161/truck2, 최저선택confidence .164205536, 최소Radar지원29점. raw suitcase26개(선택bbox IoU≥.5인22개/20추론frame, 최고 .129106134)는 남아있었으므로 오분류 해결/조명 인과를 주장하지 않음.
- FOLLOW_ACTIVE112727/sim265.169831→정상정지후보112890/sim273.319831, **8.150000121s**, 최종제동readback112891. 초기GTgap9.997270927m, 정상접근 **6.841645968m**, 마지막 정상GTgap **3.155048609m**, 최종제동확인GTgap **3.150138807m**. GT/센서최고8.736362624/8.704470566km/h.
- 정지21표본 **1.000000015s** 연속유지, 그 구간 센서/GT최대 .177311354/.184770796m/s≤.2, 마지막 정상 .078130333/.076833831m/s. 최종제동후GT .000736416m/s. 충돌0/GT veto0/abort0/readback오류0. 정상정지이지18초만료가 아니며 **18초만료actual은 NOT_EXERCISED** 유지.
- 프로젝트센서/worker→SR→등록friction단일destroy, 신규잔존0·초기/최종Actor111개 ID/type일치. settings/초기weather/view복원PASS, view오차0. worker/runtime/서버/감독exit0·강제종료0·프로세스/포트0. 서버PID3744, worker484, runtime456.
- ApplyPID14564 exit0, RestorePID22760 exit0, 독립 readback에서 기존2규칙 Active/Persistent4건 before일치·앱WER없음. WSL유지PID408/Linux306 LF STOP/exit0, 즉시Running기록 보존 후05:25:13UTC 목록에서Stopped·유지프로세스잔존0 확인. 추가UAC/WSL기동/시험 없음.

독립 종료 증거를 기존 finalize_result에 결합한 새 raw/final-result.json과 분석/final-assessment.json **PASS**. runtime의 당시 pending_evaluation 원본은 외부종료미확인 값 그대로 보존했다. **단일 정지선행차 SR–센서–코어 FOLLOW 기능 PASS이며 ROS2는 이번 제어경로에 없고 M4전체 미완료**다. 재개19 NOT_PASSED/64readbackPASS, 과거날씨UNKNOWN·분류소실CONFIRMED/근본원인UNKNOWN·timeout/Unreal OPEN·재개26최초Restore실패/후속복구PASS를 소급변경하지 않음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-28/README.md`, `final-assessment.json`, `actual-assessment.json`, `weather-comparison.json`, `recognition-continuity.json`, `actual-evidence-sha256.json`, `preservation-check.json`; 새raw `results/m4/m4sr-20261014-town02-clearnoon-follow-28/`와 -checks/-server. V1원문·과거V2·실제원본/덤프·기존미커밋/HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 보존, commit/push/Notion0.

다음 하나: 이번 제한된 PASS를 기준으로 **ROS2 thin wrapper와 SR 사이의 입력/명령·tick·timeout 소유권 사전검토**를 제안한다. 이번에는 추가구현/실행 없이 종료하며 별도 지시를 기다린다.

---

## 2026-10-14 — M4 재개27: ClearNoon 정상 FOLLOW 오프라인 사전검토 / BLOCKED

**현재 코드로 새 승인 ID의 정상 FOLLOW를 바로 실행할 준비는 미완료다.** 핵심 WeatherGate·센서·안전제동·명령 readback·FOLLOW_ACTIVE 기준18초 경계는 집중 오프라인 **45 PASS / FAIL0 / ERROR0 / SKIP0 / exit0**, PowerShell 순수 dispatch 선택2건 확인(exit0). 운영 소스·설정 변경0.

- 차단 원인: `scenario_runtime.same_world_session/validate_approval` 및 `invoke_m4_scenario_session.ps1`에서 새 FOLLOW 승인 ID가 동일 World·저장 RGB warmup0·서버1회 전용 예산에 연결되지 않았다. 메모리 대역의 미등록 ID는 일반 검증 후 legacy warmup10 분기/공용 예산을 선택한다. 실제 execute는 호출하지 않았다. 기존 영수증·준비·경로 보호가 모두 우회된다는 뜻은 아니다.
- 재개19 ID/예산 재사용 또는 재개23/26 BRAKE_ONLY를 FOLLOW로 바꾸지 않는다. 다음 새 승인 후 새 ID/Run ID의 엄격한 FOLLOW 조건·전용 예산 및 상위 준비/복원 호출을 최소 연결하고 오프라인 검증해야 한다. 이번에 실제 Run ID/승인 영수증 생성0.
- 재개19 정상 명령 **CRUISE40+FOLLOW24=64/64 readback PASS**, 최종 제동 PASS, 3.20초 인지 소실/전체 FOLLOW NOT_PASSED 유지. 재개26 ClearNoon14·BRAKE_ONLY·Actor/동일 World·서버·WSL PASS와 별도 승인 Windows 복구 PASS는 정상 FOLLOW/오분류 해결을 증명하지 않는다. 18초 종료 actual은 미검증.
- 기존 Restore 유지: 해당 실행 before.json/소유 변경만 원복, 검증된 독립 `-File` 자식의 Process.ExitCode 수집, UAC 실패 시 자동재요청 없음, 독립 readback 필수. 재개26 최초 UAC 취소/Restore FAIL 원본과 별도 복구 성공을 분리 보존. 다음 새 전체 실행 호출에 이 반환값 수집 패턴을 연결한다.
- 읽기 조회: Ubuntu Stopped(exit0), CARLA 프로세스/관련 TCP 연결0, 앱별 WER 키 없음, 기존 TCP/UDP Active/Persistent4건의 원복 상태 유지. WSL 기동 금지로 현재 Ubuntu IP/Plan은 재실행하지 않았으며 다음 승인 후 다시 확인한다. 처음 제한 환경의 조회 접근거부와 이후 호스트 읽기 조회 성공을 모두 보존했다.
- 이번 CARLA·Client/RPC·WSL기동·UAC·SR실행·새추론·주행·시스템변경·Git commit/push·Notion 모두0. V1·과거V2·실제 원본·기존 미커밋 운영 변경·HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 유지.

다음 하나: 별도 승인에서 새 FOLLOW dispatch 최소 연결 및 검사 후 **서버1/주행1/재시도0** 단일 시험. Town02/동일World/load·reload0/dt.05/ClearNoon14/warmup0, 초기gap10±.5m·요청10km/h·목표gap3m·접근≥1m·최종GT2.5–4.5m·gap<2m 중단·센서/GT≤.2m/s 연속1초·lead준비2초·FOLLOW_ACTIVE18초를 유지한다. 정상정지·안전중단·timeout과 모든 정리/원복을 별도 판정한다. 실제 실행 승인은 아직 없다.

근거/상세: `results/analysis/2026-10-12-m4-system-integration/resume-27/README.md`, `assessment.json`, `python-tests.log`, `python-dispatch-finding.json`, `powershell-dispatch-finding.json`, `current-readonly-state-host.json`, `preservation-check.json`. 재개20 분류소실 원인 미확정, 재개21 과거 주행날씨 UNKNOWN, timeout/Unreal 근본원인 OPEN, M4 전체 미완료 유지.

---

## 2026-10-14 — M4 재개26 후속: 별도 승인 Windows 원복 완료 / 최신 종료 상태 PASS

사용자의 새 답변 **“원복 전용 UAC 1회 승인”**에 따라 기존 백업으로 원복만 수행했다. 원복 프로세스 PID18240, 시작 **13:51:53 KST**→종료 **13:52:10 KST**, UAC 승인/실제 자식 **exit0**. 13:52:34 KST 독립 readback에서 **Windows 원복 PASS**를 확인했다.

- 기존 scripts/prepare_m4_diagnostics.ps1의 Restore와 재개26 diagnostics-settings/before.json을 그대로 사용. 새 승인ID resume26-restore-recovery-01, 새 UAC 요청1회, 자동재시도0. 기존 실패 영수증을 덮어쓰지 않고 restore-recovery-01/에 요청·PID·종료코드를 분리 기록.
- TCP/UDP 기존2규칙 각각 **PersistentStore/ActiveStore 총4건 모두 초기 백업과 일치**. 주소·포트 Any, EdgeTraversalPolicy DeferToUser 및 기존 Enabled/Public/Inbound/Allow/실행파일·프로토콜 보존. 앱별 LocalDumps/CarlaUE4-Win64-Shipping.exe WER 키 없음. 덤프 폴더·기존 원본 보존.
- 이번 추가 작업에서 CARLA서버·Client/RPC·WSL기동·Plan·시나리오·추론·주행·Apply **모두0회**. WSL은 목록만 조회했고 Ubuntu Stopped. CARLA 프로세스0·관련포트0·원복 자식 잔존0.
- 재개26 당시 WINDOWS_RESTORE FAIL / OVERALL_RESULT FAIL 및 UAC_OR_LAUNCH_FAILED 원본은 그대로 유지한다. **이번 별도 승인 복구 이후 최신 WINDOWS_RESTORE PASS / OVERALL_RESULT PASS**는 기존 ClearNoon BRAKE_ONLY 실제 결과와 이번 원복 완료를 결합한 제한된 종료 판정이다. 이전 취소를 성공으로 소급 변경하지 않는다. 누적 Restore 요청은 취소1 + 새승인성공1 =2회이며 서버/시나리오는 기존1회 그대로다.
- 운영 코드·설정·안전기준 변경0, V1/과거V2/실제 원본·기존 미커밋·HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 보존, commit/push/Notion0. 문서 상단에 이번 결과만 추가. 기존 원복 스크립트를 독립 프로세스로 실행해 Process.ExitCode를 직접 수집했으며 미정의 LASTEXITCODE에 의존하지 않았다.

**현재 남은 Windows 원복 작업 없음.** 다음 하나는 사용자 별도 승인 이후 ClearNoon 정상 FOLLOW 단일 시험 검토다. 이번에는 추가 실행하지 않는다. 정상 FOLLOW NOT_RUN(이번 진단)/재개19 NOT_PASSED, 재개20 분류소실·재개21 과거 주행날씨UNKNOWN·RGB timeout/Unreal 근본원인OPEN 및 M4 전체 미완료는 유지한다.

근거: results/analysis/2026-10-12-m4-system-integration/resume-26/restore-recovery-01/final-assessment.json, 같은 폴더 authorization.json, uac-request-consumed.json, admin-restore-result.json, final-readonly-state.json, preservation-check.json; 원복 영수증 resume-26/diagnostics-settings/restored.json, 독립 조회 resume-26/restored-readback.json. 아래 기록은 이번 원복 이전의 당시 결과이며 원문을 보존한다.

---

## 2026-10-14 — M4 재개26: ClearNoon BRAKE_ONLY actual PASS / Windows 원복 UAC 취소로 전체 FAIL

**WSL 보조 프로세스의 LF STOP 실제 exit0을 확인한 뒤 CARLA에서 ClearNoon 14필드 적용·유지 및 초기 날씨 복원을 확인했다. 무가속 실제 진단은 PASS이나, 종료 후 Windows Restore UAC 요청에 OS가 취소 오류를 반환하여 방화벽·WER가 남아 있다. 전체 절차는 FAIL이며 원복 완료로 표시하지 않는다.**

Run ID: `m4sr-20261014-town02-clearnoon-brake-only-26`, 승인 ID `m4-resume26`. 새 사용자 지시 SHA256 `1ec6288e2a04b32ade50a7753048f51ec6ddfe4690b04c22213a0693cfb11b22` 및 이번 화면 관찰 준비 응답으로 연결. 과거 승인/영수증 재사용0.

| 판정 | 결과 |
|---|---|
| NETWORK_PREFLIGHT | PASS |
| WSL_STOP_PROTOCOL | PASS |
| WINDOWS_APPLY | PASS |
| ACTUAL_CLEARNOON_READBACK | PASS |
| WEATHER_MAINTAINED | PASS |
| BRAKE_ONLY_SAFETY | PASS |
| SENSOR_READINESS | PASS |
| INITIAL_WEATHER_RESTORED | PASS |
| SAME_WORLD_RESTORED | PASS |
| ACTOR_CLEANUP | PASS |
| SERVER_EXIT | PASS |
| WSL_FINAL_EXIT | PASS |
| WINDOWS_RESTORE | FAIL |
| OVERALL_RESULT | FAIL |

네트워크/Plan1회PASS. LF 보조exit0/잔존0 후 실제서버1회·BRAKE_ONLY1회·워밍업0·FOLLOW0·양의throttle0. ClearNoon 공식 적용1회, 30회×14필드 readback 오차≤1e-5; 초기14필드 복원PASS. A~E World ID11001979865648624068, Town02 유지/load·reload0. 안정화1.30초/연속1초, GNSS·IMU·RGB·Radar 각각2callback, 첫실제추론1.384219492초. fullbrake readback29/29, 충돌0. 신규Actor잔존0/초기111개보존/friction1회destroy, worker·서버exit0. 본WSL유지프로세스 LF STOPexit0/최종UbuntuStopped/잔존0.

**미해결 원복:** Apply1회exit0/실제적용PASS 후 Restore1회는 OS 취소오류(UAC_OR_LAUNCH_FAILED, 자식exit미관측/상위1). 사용자의 직접취소·표시여부는 미확정. 현재 기존CARLA두규칙은 주소172.29.80.1↔172.29.86.81/ports2000–2002/EdgeBlock, 앱WER DumpType1/Count2가 남음. 자동재요청0. 원복 전용 추가UAC 승인 질문은 대기 중이며, 시험재실행 없이 기존 `resume-26/diagnostics-settings/before.json`으로 복원해야 한다. 전체절차FAIL은 날씨·센서·네트워크FAIL이 아니다.


### 수정·검사·보존·다음 하나

운영 변경은 `scenario_runtime.py`의 `validate_approval`/`same_world_session` 및 `invoke_m4_scenario_session.ps1` 승인·예산 분기에 이번 승인ID/정확한 Run ID를 추가한 것뿐. 새 `tests/test_scenario_resume26.py`3개 + 기존 재개24 4개 + 재개22 15개 = **Python22 PASS/exit0**. PowerShell 실제 분기의 오프라인 대역은 잘못된22입력 거부·두 번째 서버 차단·M4Town02 INI 선택 PASS. 실행 중 소스·계수·센서·모델·WeatherGate·공식SR·원본XOSC 변경0.

V1 519,340bytes/SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94`, 재개19 actual194파일·기존 충돌 원본/사본6쌍 유지. 과거V2/상태/보고서 본문은 바이트 그대로 뒤에 보존. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`, 기존 미커밋 변경 유지, commit/push/Notion0.

재개25 실제exit4, 재개19 FOLLOW NOT_PASSED/readback64/64 PASS, 재개20 분류소실 CONFIRMED/원인UNKNOWN, 재개21 과거주행날씨UNKNOWN, 재개22 offline63 PASS 및 재개23~25 원본 유지. RGB timeout·Unreal 근본원인OPEN, 정상 FOLLOW/18초 만료 actual 미검증, M4 전체 미완료. M3 속도제어PAUSED/C1~3FAIL/C4 actual미검증·환경B CLEAR NOT_READY 불변.

**지금 다음 하나는 Windows 원복만 완료하는 것**이다. 새 원복 전용 UAC 승인 또는 사용자의 대화형 관리자 PowerShell 실행이 필요하며, CARLA/WSL/Plan/추론/시험을 다시 시작하지 않는다. 원복 후에만 별도 승인하에 ClearNoon 정상 FOLLOW 단일 시험을 검토한다. 이번 actual 실행 예산은 종료됨.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-26/`의 `final-assessment.json`, `actual-assessment.json`, `weather-comparison.json`, `admin-apply-result.json`, `admin-restore-result.json`, `applied-readback.json`, `firewall-after.json`, `execution-closed.json`, `linux-exit.json`, `stop-request.json`, `final-readonly-state-corrected.json`. 실제 원본은 `results/m4/m4sr-20261014-town02-clearnoon-brake-only-26/` 및 같은 이름의 `-checks/`, `-server/`.

---

## 2026-10-14 — M4 재개25: 양쪽 주소·라우팅/읽기 전용 Plan PASS, 유지 프로세스 종료코드4 보존

**WSL 단일 기동 세션에서 Ubuntu 주소·라우팅을 확보하고 Windows와 대조했으며, 기존 읽기 전용 Plan 1회도 exit0/PASS했다. 네트워크 사전검사 PASS. 다만 유지 프로세스의 종료 요청 처리 오류(exit4)가 있어 전체 절차의 정상 종료를 PASS로 기록하지 않는다(절차 PARTIAL).**

### 실측 네트워크 및 Plan

- 시작 직전 Ubuntu-22.04 Stopped. 최초 WSL 호출에서 `python3 -u -B hold_session.py`가 Linux 조회 후 foreground(명령이 끝나지 않고 유지되는 실행)로 대기했다. 배포판 기동1회/유지 프로세스1개, 최대수명180초. 주소 수집 후·Plan 직전·직후 모두 Running, Windows 프로세스도 생존하여 Plan 내부의 WSL 명령이 실행 중인 배포판을 재사용했다. 자동재시도0.
- Windows: `vEthernet (WSL (Hyper-V firewall))`, ifIndex33, Up, **172.29.80.1/20**, 연결 경로 `172.29.80.0/20`, next hop `0.0.0.0`.
- Ubuntu: **eth0/UP, 172.29.86.81/20**. default via `172.29.80.1 dev eth0`; 직접 연결 경로 `172.29.80.0/20 dev eth0 src 172.29.86.81`; Windows 대상 route get도 `172.29.80.1 dev eth0 src 172.29.86.81`. 두 주소는 같은 /20 네트워크이며 과거 주소와 일치 CONFIRMED. 현재 주소 변경 없음 확인. 재개23·24 당시 미확인 기록을 소급 변경하지 않는다.
- `wslinfo --networking-mode` 실제값 **nat**. `ip -j -4 address show`, `ip -j -4 route show`, `ip -j -4 route get <실제 default gateway>` 및 mode 명령 모두 exit0. DNS 주소는 사용하지 않음.
- 기존 `prepare_m4_diagnostics.ps1 -Action Plan` **1회/PASS/exit0**, stderr 비어 있음. 실행 전체 인자는 `plan-invocation.json`, 반환 원문은 `plan.stdout.json`. 기존 예정 재개23 Run ID는 Plan의 출력 경로 표시에만 사용했고 새 actual 승인·관리자 준비 영수증을 생성하지 않았다.
- 기존 TCP/UDP 두 규칙: ActiveStore/PersistentStore 일치, Enabled/Public/Inbound/Allow, 주소·포트 Any/Edge DeferToUser인 원복 상태. 조회 전후 동일, 앱별 WER 키 없음. Plan의 `RulesAfter`는 **향후 변경안**이며 이번 적용 결과가 아니다. Assert-Network/IP 상수/방화벽 범위 변경0.

### 유지 프로세스 종료 결과와 최소 보완

- Windows WSL PID15596, 시작 `2026-10-14T04:10:48.8076940Z`; Linux PID304, 시작 `2026-10-14T04:10:52.105678+00:00`, 실제 유지 약7.2896초. Plan 종료 이후 부모가 STOP 요청을 보냈고 자식은 `UNEXPECTED_OWNER_MESSAGE`/**exit4**로 스스로 종료했다. 강제 kill·WSL shutdown0.
- 원인: 이번 분석용 PowerShell `WriteLine('STOP')`는 CRLF(13,10)를 보내지만 Linux는 정확한 `STOP\n`만 허용했다. 동일 송신 API를 사용한 Windows 오프라인 파이프 검사에서 `[83,84,79,80,13,10]` 재현. 원래 수신 바이트 자체는 미기록이나 exit4 분기와 송신 규약 불일치가 확인된다. WSL 충돌/주소 문제로 해석하지 않는다.
- 이번에 작성한 분석용 `check_network_once.ps1`만 `Write("STOP`n")`으로 최소 보완. 수정 전 실행 스크립트는 `check_network_once.executed.ps1`, `hold_session.executed.py`로 보존. 수정 후 파이프 검사 `[83,84,79,80,10]`/exit0. **수정 후 실제 WSL 재실행0/NOT_RUN**, 이번 실제 exit4는 PASS로 바꾸지 않음.
- 독립 최종 목록: Windows PID15596 없음, Ubuntu Stopped. 따라서 이번 Linux 유지 프로세스/Windows 래퍼 잔존 없음. 배포판 강제 종료 없음. 정상 종료코드 PASS와 잔존0을 구분한다.
- 원본 `network-result.json`의 자동 종합값 NETWORK_NOT_VERIFIED는 종료코드4 때문에 발생했다. 원문 보존 후 `final-assessment.json`에서 **주소/라우팅/Plan PASS**와 **유지 프로세스 정상 종료 FAIL**을 분리했다. 전체 정상 준비를 무조건 PASS로 표시하지 않는다.

### 실행 연결·보존·다음 단계

재개24 신규 승인 검증4개만 재실행하여 **4 PASS**, PowerShell 정확한 BRAKE_ONLY 분기/잘못된 입력22개 거부/두 번째 서버 차단/INI PASS. 기존23 PASS 근거 보존. BRAKE_ONLY/M4Town02/동일World/WeatherGate/저장RGB워밍업0/서버1/양의throttle0/FOLLOW0 연결 유지. 운영 소스·설정·기존 테스트 변경0.

CARLA 서버·Client/RPC·ScenarioRunner·추론·센서/Actor·tick·실제 주행·UAC Apply/Restore0, 네트워크·방화벽·WER 설정 변경0, commit/push/Notion0. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`와 기존 미커밋 작업 유지. V1·과거 V2·재개23/24 원본 해시 보존; 재개19~22 및 기존 actual 원본을 수정하지 않음. 대용량 원본 전체 재감사는 반복하지 않음.

**다음 하나:** 별도의 새 승인으로 ClearNoon 단일 actual 준비를 진행할 수 있는 네트워크·dispatch 근거는 확보됐다. 실행 당시 주소를 다시 확인하고, 지속 WSL 세션 및 LF 종료 보완을 사용한다. 유지 프로세스 수정의 실제 정상 종료는 아직 미검증이라는 제한을 이월한다. 이번에는 추가 환경 기동/Plan/actual을 하지 않는다. 실제 승인·Run ID/영수증 연결은 다음 새 승인 범위에서 확정하며 기존 재개23 승인으로 실행하지 않는다.

상세 근거: `results/analysis/2026-10-12-m4-system-integration/resume-25/`의 `linux-network.json`, `windows-network.json`, `address-comparison.json`, `state-*.json`, `plan-invocation.json`, `plan.stdout.json`, `plan-exit.json`, `linux-exit.json`, `holder-exit.json`, `final-readonly-state.json`, `stop-protocol-*.json`, `final-assessment.json`, `preservation-check.json`.

재개19 FOLLOW NOT_PASSED/readback64 PASS, 재개20 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN, 재개22 WeatherGate offline PASS/actual NOT_RUN, 재개23·24 당시 차단 기록 및 RGB timeout/Unreal 원인 OPEN 유지.

---

## 2026-10-14 — M4 재개24: WSL 1회 기동·Windows 주소 일치 / NETWORK_NOT_VERIFIED

**Ubuntu-22.04 기동은 exit0/즉시 Running까지 확인했으나, 주소 조회 전에 다시 Stopped여서 전체 PREFLIGHT_BLOCKED이다. 실행 분기는 오프라인 보완 완료이며 CARLA actual은 NOT_RUN.**

- 기동 명령 `wsl.exe -d Ubuntu-22.04 -- /bin/true` 1회. 짧은 명령 종료 후 별도 주소 조회 전에 실행 상태 게이트가 `WSL_NOT_RUNNING_NO_RESTART`로 차단했다. 최초 기동에서 Linux 주소 수집과 세션 유지를 묶지 못한 준비 절차의 한계이며, WSL 고장·비정상 종료로 단정하지 않는다. 종료 원인·정확한 시각은 NOT_VERIFIED. 재기동0.
- Windows `vEthernet (WSL (Hyper-V firewall))`, ifIndex33, Up, `172.29.80.1/20`, 연결 경로 `172.29.80.0/20`/next hop `0.0.0.0`: 과거 Windows 주소와 일치 CONFIRMED. Ubuntu 현재 주소/prefix/기본경로/Windows 경로 및 실제 networking mode는 NOT_VERIFIED. 과거 peer `172.29.86.81`을 현재값으로 사용하지 않음. 전체 주소 변경 NOT_VERIFIED.
- 기존 TCP/UDP 규칙은 PersistentStore/ActiveStore 일치: Enabled/Public/Inbound/Allow, EdgeTraversalPolicy=DeferToUser, 주소·포트 Any인 **원복 상태**. 다음 실행용 제한 `172.29.80.1 ↔ 172.29.86.81`, 2000–2002/Edge Block은 아직 적용되지 않았다. WER 앱별 키 없음. 주소·방화벽·WER 및 Assert-Network 변경0. Plan은 내부 WSL 명령으로 두 번째 기동을 유발할 수 있어 **NOT_RUN**(새 실패 실행 아님).
- 준비 코드: `invoke_m4_scenario_session.ps1`의 승인 분기/예산 경로와 `scenario_runtime.py`의 `validate_approval`/`same_world_session`에 기존 예정 재개23만 연결. BRAKE_ONLY·M4Town02·warmup0·서버1·주행0·양의throttle0을 엄격 검사. WeatherGate/동일World/정상 승인·관리자준비·supervisor 영수증 검사 유지. 이 변경은 과거 승인의 부활이 아니며 새 actual 지시가 필요하다. 새 actual Run ID·승인 파일·관리자 영수증·실제 dispatch 생성0.
- 검증: Python **23 PASS**(신규4 + 기존 재개19 4 + 재개22 15), exit0. PowerShell 실제 검증 구간만 메모리 합성 자료로 검사해 잘못된 필드22개 거부, 두 번째 서버 시작 차단, Town02 INI 선택 PASS. 대역 WeatherGate/BRAKE_ONLY PASS이며 실제 날씨 적용 PASS가 아니다.
- UAC/서버/Client·RPC/ScenarioRunner/추론/센서·Actor/tick/주행 모두0. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13` 유지, 기존 미커밋 문서5개와 V1·V2 과거 원문·재개23 증거 보존. Controller/센서/모델/원본XOSC/공식SR/평가기준 변경0, commit/push/Notion0. 전체 대용량 원본 재감사는 반복하지 않음.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-24/`의 `wsl-before.json`, `wsl-start-attempt.json`, `wsl-start-result.json`, `wsl-after-start.json`, `network-readonly.json`, `preflight-assessment.json`, 검사 로그 및 `preservation-check.json`.

**다음 하나:** 별도 환경 준비 승인 아래 최초 WSL 기동 명령 안에서 Linux 주소·라우팅·mode를 즉시 수집하고, Windows 독립 조회와 읽기 전용 Plan까지 같은 실행 세션을 유지한다. 새 기동 횟수는 별도로 승인받아야 하며 이번에는 종료한다. 주소 변경이 실제 확인되면 적용 범위를 별도 보고하고 제한을 넓히지 않는다. 네트워크 확인 후에만 새 actual 승인/ID 연결을 확정한다. 현재는 READY_FOR_SEPARATE_ACTUAL_APPROVAL이 아니다.

재개19 FOLLOW NOT_PASSED/readback64 PASS, 재개20 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN, 재개22 offline PASS/actual NOT_RUN, 재개23 PREFLIGHT_BLOCKED 및 RGB timeout/Unreal 원인 OPEN 유지.

---

## 2026-10-14 — M4 재개23: WSL 미기동 상태에서 환경 사전검사 차단 / actual NOT_RUN

**ClearNoon 실제 적용·유지·초기 날씨 복원은 아직 확인하지 못했다.** 기존 Windows 진단 도구의 읽기 전용 Plan이 `WINDOWS_WSL_ADDRESS_CHANGED` / exit1로 중단됐다. `Assert-Network`가 기대하는 Windows WSL `172.29.80.1/20` 인터페이스를 찾지 못했으며, 추가 읽기 관측에서 Ubuntu-22.04는 **Stopped**, Windows WSL IPv4 인터페이스0이었다. 오류 이름만으로 실제 주소 변경을 확정하지 않는다(주소 변경 NOT_VERIFIED). 필수 검사 첫 실패 시 진행하지 않는 이번 지시에 따라 재시도·WSL 기동·주소 변경·보호검사 완화 없이 종료했다.

- 새 예정 Run ID `m4sr-20261014-town02-clearnoon-brake-only-23`. 이번 사용자 관찰 준비 답변 확인. 새 기록만 생성, 과거 승인/영수증 재사용0. UAC Apply/Restore0, 서버0, Client/RPC0, 시나리오0, 센서/추론0, FOLLOW0, 양의throttle0, 자동재시도0. 기존 CARLA 관련 프로세스·TCP 연결0. Windows 설정 변경0이므로 원복은 불필요하며 원복 actual PASS로 세지 않는다.
- 직전 백업 확인: 로컬 및 이번 실제 GitHub main 조회 모두 `d5ee2cd3da9906111880d63cc96d5e5c07f30a13`, tree5,961개에 선별 코드·문서와 완료영수증 포함. 시작 작업트리 clean, BLOCKED 파일0. raw 외부백업 NOT_VERIFIED는 기존 의도적 제외 범위이며 코드 백업 미완료가 아니다.
- 재개22 최종7파일 SHA256 일치, 과거63PASS(신규15+관련48)·공식 환경 완료 대역 기록 확인. 이번 기능 회귀검사는 재실행하지 않음. 전체14필드와 M3 두 원본 hash 유지. V1 519,340bytes/`fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94` 일치, 재개19 원본194개 및 재개06/08 충돌6개 원본·사본 해시 일치.
- 실제 날씨 적용 출처/횟수/14필드 readback, 센서생성전·readiness 중 날씨 유지, ActorPreparation·센서·실시간 추론, friction/전체Actor 정리, 동일World/settings/weather/view 복원, 서버종료: 모두 **NOT_RUN**. 이 결과는 환경 준비 차단이며 날씨 적용 실패 또는 센서/성능 FAIL이 아니다.
- 실행기가 현재 이전 승인ID만 허용한다는 점을 확인했지만 첫 필수 환경검사 차단으로 재개23 dispatch 보완·UAC는 미착수. 운영 코드·설정·공식 SR·원본XOSC·Controller·센서·모델 변경0, commit/push/Notion0. 과거 V2 기록은 아래에 그대로 유지한다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-23/preflight-assessment.json`, `network-readonly.json`, `preservation-check.json`, `execution-closed.json`. `diagnostics-plan.json`은 실패로 내용이 비어 있으며 정상 Plan 영수증이 아니다.

**다음 하나:** 기존 WSL을 기동한 뒤 현재 Windows↔WSL 주소와 승인·dispatch 연결을 확인하는 사전 준비. 실제 주소가 다르면 기존 주소 제한을 임의로 바꾸지 않고 적용 범위를 먼저 확정한다. 후속 actual은 새 지시/승인 이후 단일 진단으로 진행한다. 재개16 제한PASS, 재개19 FOLLOW NOT_PASSED/readback64PASS, 재개20 분류소실, 재개21 주행날씨UNKNOWN, 재개22 offlinePASS/actualNOT_RUN 및 RGBtimeout/Unreal 원인OPEN 유지.

---

## 2026-10-14 — GitHub 누적 코드·문서 저장 확인 / raw 원격백업 미확인

통합 커밋 `13979d9020ab876ad9f46b040a1918740ea104aa` (`checkpoint: preserve M3/M4 integration through resume22`)을 기존 GitHub main에 정상 fast-forward push했다(exit0). 독립 ls-remote 및 fetch 결과 같은 SHA, 원격 tree5,958파일=선별 집합, 신규5,347/변경15=5,362파일 확인. V1 519,340bytes/SHA256 유지, 기존 V2 원문·작업 원본 보존, 재개19 194개 및 재개06/08 덤프 대조 일치. 미분류0. Git 제외 원본은 삭제하지 않았으며, 프로젝트 LOCAL_ONLY_EVIDENCE **16,309파일/9,053,374,225bytes**(이번 백업 작업의 원본·기록29개 포함). 외부 환경/모델은 별도 목록이고 원격백업 NOT_VERIFIED.

**코드·문서 체크포인트와 GitHub 반영 PASS / 전체 데이터 백업 PARTIAL**이다. 세부 파일 목록·그룹별 수·보존 근거: `docs/GIT_CHECKPOINT_2026-10-14.md`, `docs/checkpoints/2026-10-14/completion-source.json`. 이 완료 기록은 별도 문서 커밋으로 보존하며 최종 ref는 push 후 다시 확인한다. 기능 테스트/실제 실행/추론/UAC/설치/Notion0, 과거 성능 FAIL·NOT_RUN 및 재개22 offline63PASS/actual NOT_RUN 상태 불변.

다음은 **별도 새 승인 이후 M4 재개23 ClearNoon 단계별 readback·초기날씨 복원 단일 actual 검증**. 이번 백업 승인으로 실행하지 않는다.

---

## 2026-10-14 개발 종료 — 재개22까지 누적 Git 체크포인트

마지막 공통 main `1a41596742b8e3f911b3768eb3d0894581fc3fce` 이후 M3 환경B·M4 ROS2/SR·공통 실행도구와 전체 문서·작은 재현 근거를 조사해 저장한다. 상세 분류·원본 보존·복원 조건은 `docs/GIT_CHECKPOINT_2026-10-14.md`와 `docs/checkpoints/2026-10-14/` 참조. push 결과는 후속 영수증으로 별도 확인하며, raw/모델/설치본은 LOCAL_ONLY 또는 EXTERNAL_DEPENDENCY/원격백업 NOT_VERIFIED이다. 과거 문서·실험 원본·V1 그대로 보존, 새 기능·실험·추론·시스템 변경 없음.

최신 개발 상태: 재개22 WeatherGate **오프라인63 PASS / 실제 ClearNoon NOT_RUN**. 재개19 readback64/64 PASS·전체 FOLLOW NOT_PASSED, 재개20 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN, RGB timeout·Unreal 근본원인 OPEN. ROS2 DDS 제한 PASS/CARLA–ROS2 통합 미완료, M3 부분완료·속도제어PAUSED/C1~3 FAIL/C4 actual NOT_VERIFIED·환경B NOT_READY 유지. 기본Baseline과 최종A/B·35km/h·90% 목표 불변.

다음 하나: **M4 재개23 — ClearNoon 적용 후 단계별 readback과 초기 날씨 복원을 단일 실제시험으로 검증**. 새 승인 이후에만 진행하며 이번에는 실행하지 않는다.

---

## 2026-10-14 — M4 재개22: M3 실제 ClearNoon 고정·SR 적용 후 게이트 / OFFLINE PASS

**공식 SR의 초기 환경 완료 및 실제 날씨 readback을 확인한 뒤 센서 준비·FOLLOW를 허용하는 경계를 구현했다. 오프라인 PASS이며 실제 CARLA 적용·주행은 NOT_RUN이다.**

기준은 M3 Urban `m3urban-20261002-ego-only-02`와 정지선행차 `m3d2-20260927-stopped-lead-04`의 동일한 14필드 실제값이다. `config/scenarios/m4_m3_clear_noon.json`에 전체값·두 원본 경로/SHA256 저장. 공식 SR 파서는 fog_distance0.75→fog_density100, wind30을 만들므로 XOSC만으로는 정확한 M3 날씨를 표현할 수 없다. **실행 사본에 명시적 환경을 넣고, `PacedWorld.set_weather`에서 검증된 공식 OSCWeatherBehavior의 최초 호출 하나만 완전한 M3 값으로 변환한다. 별도 사전 set_weather는 없다.** 이 실행 사본을 Adapter 없이 단독 SR에 넘겨 동일 환경이라고 가정하면 안 된다.

`WeatherGate`: InitialWeather/InitialEnvironmentSettings 완료 플래그, 공식 호출 코드·클래스·경로, animation=false, 동일 World를 확인하고 적용 직후 14필드 readback을 비교한다(절대오차1e-5, float32 반올림만 허용). 초기→SR 적용 후→센서 생성 직전→매 readiness/FOLLOW 직전→정상 명령 직전→복원 후 기록. 누락/비유한값/예외/후속 날씨 호출/값 불일치는 WEATHER_NOT_VERIFIED로 고정하고 가속 차단·기존 안전제동/정리로 연결한다. 환경 사전검사 실패로 분류한다. 종료 시 기존 lifecycle이 **해당 실행의 초기 날씨**를 복원하며, 추가 readback으로 확인한다.

검증: 신규15 + 관련48 = **서로 다른 unittest63개 PASS**(중복 실행 합산 아님). 공식 XSD·실제 공식 환경 parser/InitialEnvironmentSettings→ChangeWeather→OSCWeatherBehavior와 대역 World 연결 PASS. 최초 검사58개 중 기존 마찰 테스트의 새 필수 게이트 누락으로 ERROR2(본문+해제 오류)가 발생했으며 로그를 보존하고 fixture 연결을 보완했다. 공식 전체 runtime parser/서버/실제 센서·추론·UAC는 NOT_RUN. 설치된 CARLA API ClearNoon과 M3 값은 float32 범위에서 일치한다.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-22/verification-summary.json`, `official-completion/result.json`, `weather-readbacks.jsonl`(해당 official-completion 폴더), 검사 로그. 상세: `docs/M4_SYSTEM_INTEGRATION_2026-10-12.md` 최상단. V1·기존 V2 이력·원본 XOSC·공식 SR·기존 코어와 미커밋 M3/M4 작업 보존. HEAD 유지, commit/push/Notion0.

**기존 판정 유지:** 재개19 FOLLOW NOT_PASSED / 명령 readback64/64 PASS / 18초 만료 actual 미검증, 재개20 차량→suitcase 분류소실 CONFIRMED, 재개21 주행날씨 UNKNOWN·새 추론 NOT_RUN. 날씨와 오분류 인과 UNKNOWN, 재개12 timeout·재개06/08 Unreal 원인 OPEN. M4 미완료.

**다음 하나:** 새 실행 승인·새 Run ID로 기존 M4Town02 단일 시험에서 모든 날씨 단계와 초기값 복원을 실측한다. 승인 범위에 따라 BRAKE_ONLY/FOLLOW를 구분하고, 최초 gate 불일치 시 가속 없이 종료한다. 이번 작업은 여기서 종료하며 과거 승인 재사용·자동 재실행 없음.

---

## 2026-10-14 — M4 재개21: 날씨 지정·실측 공백 / 조건부 RGB 재추론 NOT_RUN

**재개19 실제 FOLLOW가 ClearNoon/합의된 맑은 주간이었다는 근거는 NOT_VERIFIED.** 초기·Actor생성전·종료복원은 sun altitude30°, azimuth250°, cloud10/fog10/비0으로 동일하나, M3 실제ClearNoon의45°/−1°/cloud5/fog2와 다르다. **주행 중 weather readback은 미기록(UNKNOWN)**이며 초기·복원값을 주행값으로 사용하지 않는다. 사진만으로 야간이라고 판정하지 않는다.

원본·실행XOSC 모두 EnvironmentAction0. 공식SR의 `get_weather_from_env_action`은 날씨 지정이 없으면 `Weather(carla.WeatherParameters())`를 반환하고, InitialEnvironmentSettings→ChangeWeather→OSCWeatherBehavior의set_weather 경로가 있다(CONFIRMED). 따라서 초기 날씨를 기본값으로 덮어썼을 가능성은LIKELY, 실제 적용 수치/시점·분류변화의 인과관계는UNKNOWN. **World날씨복원PASS는 ClearNoon적용PASS가 아니다.**

맑은주간 일치 조건 미충족으로 저장RGB216/218/219/220 **새추론0/NOT_RUN**. 모델·안전기준·소스/config변경0. 저장 JSON/XML 정합성검사exit0, M3 두실행14필드일치·M4초기/Actor생성전/복원일치 확인. 다음 하나: 새승인 후 **SR초기환경 처리 이후 명시적ClearNoon 적용·readback 및 센서/FOLLOW 차단 게이트 최소 보완**. 이번 구현/actual/UAC0, commit/push/Notion0. 재개19NOT_PASSED/readback64PASS·재개20분류소실분석·과거원본/V1/미커밋 보존, 원인OPEN 유지.

근거: [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-21/weather-evidence.json`. 재개20의 재추론 권장은 이번 조건부 승인 게이트로 보류됐다.

---

## 2026-10-14 — M4 재개20: RGB 차량 영역 분류 변화·연결 소실 오프라인 확인

**CONFIRMED:** 114220 큰 차량 영역 bbox는 `suitcase` class33/0.556560(IoU218상자와0.963236)로 저장되어 차량 클래스 필터에서 제외됐다. 나머지 차량10개도 모두0.1미만이라 RGB–Radar 연결입력0→LeadSelection exists=false→READINESS_LOST_AFTER_START. 최대차량0.071740은 선행차 전체가 아닌 다른 작은 상자; 차체상단 car는0.060903이다. .05 출력 자체가 빈 것은 아니며 83개 중 클래스제외73/차량10/연결0.

- 원본218/219/220에 차량은 계속 보이고 잘림 없음. 219는 RGB원본은 있으나 stride2로 새추론없음/218관측age.05s. 216 car0.835795→218 0.582010→220 차량클래스약화·큰상자suitcase. 왜 모델분류가 바뀌었는지는UNKNOWN; 어두운영상·작은픽셀변화·학습환경 차이 가설을 사실로 단정하지 않는다.
- 220 Radar70점 raw/frame/time/startup/투영 정상, 실제연결0. 제외된 큰상자 안54점/깊이4.897~5.655m는 독립기하참고이며 lead로 재채택하지 않았다. 영상·근거리점이 선행차에 대응한다는 근거는LIKELY, 각점actor identity는미확정. GT는독립투영참고만 사용,220 GT상세 미기록·보간0.
- 저장출력5프레임으로 기존필터/연결 재현, 집중7PASS/exit0. 실제모델추론·CARLA·Client/RPC·UAC0. 실행소스/설정/임계값수정0. 분석스크립트의 Linux/Windows 삼각함수 최하위 반올림 차이(최대1.137e−13)만 구분하고 운영판정은불변. 원본194해시/관련소스11개 actual manifest일치, V1·과거V2·미커밋보존.
- 재개19 정상명령64(CRUISE40/FOLLOW24)readback64/64·안전제동·정리PASS 유지, 정상정지/전체FOLLOW NOT_PASSED·18초만료actual미검증·M4미완료. 재개12timeout/06·08Unreal 원인OPEN 유지.

다음 하나: **별도 승인 후 저장 RGB4개(216/218/219/220)의 고정 조건 검출 재현 검사**로 원본tensor·클래스 점수를 확인하고 인지개선 방향 결정. 이번에는새추론/actual없음. 임계값완화·suitcase차량허용·이전lead임의유지·Radar단독/GT판단 금지. 상세 [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-20/analysis.json` 및 `images/`. commit/push/Notion0.

---

## 2026-10-13 — M4 재개19: 정상 명령 readback 실제 PASS / 선행차 소실로 FOLLOW NOT_PASSED

새 Run `m4sr-20261013-town02-follow-19`, 승인·dispatch 사전검사12Python PASS + PowerShell/공식parser PASS 후 서버1/FOLLOW1, Apply1/Restore1 각exit0. M4Town02·동일World·warmup0을 새FOLLOW ID에 연결한 최소 선택 수정만 했다. Controller/센서/안전/공식SR·원본XOSC 불변, 추가실행0.

- 정상 센서 명령64개(유효lead CRUISE40/FOLLOW24), 양의throttle64, 다음 SR frame readback64/64 PASS. 요청114156~114219→확인114157~114220, 불일치0·확인 전 다음 명령0. 불일치 안전중단 actual은 미발생·미검증.
- FOLLOW_ACTIVE frame114156/270.168692s → frame114220/273.368692s, **3.20s에서 `READINESS_LOST_AFTER_START` 안전중단**. 다음frame114221 마지막 fullbrake readback 확인 후 정상정지 아닌 NOT_PASSED로 종료. FOLLOW시계 원점·중단연결은 확인, 18초 만료·정상완료 actual은 미도달. XOSC 세 hold조건 parserPASS/레거시 조기종료 관측없음.
- 중단 frame114220: 추론SUCCESS/0.079336s, 최대 차량confidence0.071740<기존연결0.1, 후보0·Radar70점·유효한 `exists=false`. 직전114218 confidence0.582010. callback/측위오류·STALE·timeout으로 단정하지 않는다. 신뢰도 급락 원인OPEN. 실제추론33회/첫1.521784s, 저장warmup0.
- 초기gap9.997271m, 마지막 정상전진4.954606m/제동확인 시5.024568m. FOLLOW GT최고8.736363km/h·센서8.704471km/h. 최종/최소관측GTgap4.966257m로 허용2.5~4.5 밖, 정상연속정지0s. 제동확인 GT0.019453m/s이지만 센서속도·1s유지 미검증. 충돌0/GTgap<2m0/GTveto0. **정상FOLLOW·전체시험 NOT_PASSED**, runtime·상위exit1.
- Actor안정화1.30s PASS, 4종callback 각67. worker426 EOF/exit0·kill0. friction116 단일destroytrue→부재, 초기111=최종111 ID/type동일/신규0·누락0. A~E World`7627392895731390231`/Town02 동일, load/reload0, settings/weather/view복원PASS. 서버PID21872/exit0·강제종료false·프로세스/포트0·새충돌관측없음. 방화벽2규칙·WER 독립원복PASS.

다음 하나: **저장 frame114218→114220의 RGB 검출 신뢰도·Radar 연결·선행차 소실 경계를 오프라인 분석**. 이번 추가구현·추론·재실행 없음. 다음 작업은 사용자 지시 후. M4전체/ROS2–CARLA 통합 미완료, 재개12RGBtimeout·06/08Unreal 근본원인OPEN 및 속도제어PAUSED 유지.

근거: [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-19/actual-assessment-final.json`, raw `results/m4/m4sr-20261013-town02-follow-19/`와 `-checks/`, `-server/`. 첫 파생집계의FOLLOW24는 CRUISE40 누락이므로 최종64집계를 사용한다. 원본194파일 SHA256과 첫집계 모두보존. V1·과거V2·실제원본·미커밋보존, commit/push/Notion0.

---

## 2026-10-13 — M4 재개18: FOLLOW 실행경계 오프라인 PASS / actual NOT_RUN

정상명령을 다음 기존 SR frame에서 readback(throttle/brake/steer·flag) 확인한 뒤에만 다음가속/평가를 허용하도록 보완했다. 불일치·예외·stale frame은 즉시제동, 다음tick 제동미확인은 PASS차단. FOLLOW_ACTIVE에서 한 번 시작하는18초 단일 종료owner와 조기정지후보/timeout/abort 분리, 실행XOSC사본의 레거시18초3경로 제거를 구현했다. 신규24+관련60=84PASS/exit0; 공식schema/parser/Act·Event·Story트리 및 manager종료/cleanup 대역PASS. 실제CARLA/Client/RPC/추론/UAC0.

재개16 BRAKE_ONLY actualPASS·재개17 PREFLIGHT_BLOCKED·V1/과거V2·실제원본 유지. 다음은 새승인 후 M4Town02/warmup0/동일World 경로를 새정상FOLLOW ID에 연결하는 사전검사와 단일actual 검토. 기존승인ID별분기 때문에 Legacy 경로로 자동진입하지 않도록 확인 필요. 정상FOLLOW NOT_RUN/M4미완료, RGBtimeout/Unreal근본원인OPEN. 상세 [M4보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-18/`.

---

## 2026-10-13 — M4 재개17: FOLLOW 사전조건 미충족으로 실제 실행 차단

**ScenarioRunner 센서 기반 FOLLOW의 정상 접근·정지는 이번에 확인하지 못했다. 실제 실패 주행이 아니라 PREFLIGHT_BLOCKED / 실제 FOLLOW NOT_RUN이다.** 새 사용자 지시의 필수조건 중 정상 명령 readback·불일치 중단과 FOLLOW 활성화 기준 관측창 연결이 현재 코드에서 충족되지 않아, 지시7절의 사전검사 실패 시 주행 금지 조건을 적용했다. UAC/서버/Client·RPC/추론/Actor/실제throttle/정상주행 모두0회, Windows 변경·원복 작업0회다.

- 예정 Run `m4sr-20261013-town02-follow-17`과 이번 지시 해시를 `resume-17/request-scope.json`에 새로 기록했다. 실행허가·준비완료 영수증을 허위로 생성하거나 이전 실행예산을 재사용하지 않았다. 실제dispatch는 하지 않았다.
- **명령확인 조건 FAIL:** `ScenarioActuation.step()`의 `get_control()`과 불일치 중단은 `brake_only` 분기 안에만 있다. 기존 정상경로 대역에 유효센서 입력과 요청 throttle0.2/steer0.1, 불일치 readback throttle0.9/steer0.8을 준비해도 get_control 호출0, 정상명령적용 반환true, abort_reason=null이었다. 실제 CARLA 명령이 어긋났다는 증거가 아니라 확인·중단 경계가 없다는 오프라인 근거다.
- **관측창 원점 조건 FAIL:** 기존 XOSC Act/Storyboard StopTrigger는 각 SimulationTimeCondition(18,greaterThan)이며 공식 timer는 initialise의 GameTime을 기준으로 한다. `ProposalLoop.normal_start`는 최초ready에서 저장될 뿐 종료조건에 사용되지 않는다. 공식 timer 클래스만 실행한 합성 예: timer0초/FOLLOW1.4초→timer18.05초에서 종료조건SUCCESS지만 FOLLOW경과16.65초. 실제 재개17 주행시간 측정값은 아니다. 무조건18초를 더하거나 공식시계를 초기화하지 않았다.
- 이번 실행용 코어/Controller/안전감독/센서/모델/공식SR/XOSC/런타임 소스 변경0. 기존 테스트 대역과 고정 공식timer를 사용한 작은 재현 스크립트만 작성했다. 재현절차 exit0은 두 필수조건 PASS를 뜻하지 않는다. 전체회귀/실제재시도0.

다음 하나는 **FOLLOW 실행경계의 최소 오프라인 보완**이다: 정상 명령의 요청·적용·readback 일치 검사/불일치 즉시기존안전정지, 명시적 FOLLOW_ACTIVE 전이와 해당시각 기준18초 종료 연결을 한 범위로 정리한다. 기존XOSC원본의 독립18초 트리거와 새시계가 중복 종료하지 않도록 실행사본/Adapter의 정확한 수정범위를 먼저 확정해야 한다. 기준완화·PI튜닝·무조건시간연장·GameTime조작은 제안하지 않는다. 이번에는 해당보완과 실제시험을 수행하지 않았다.

재개16 BRAKE_ONLY 제한actualPASS와 과거06/08/12/14 NOT_PASSED 그대로 유지. 정상FOLLOW NOT_RUN/M4미완료/재개12RGBtimeout·Unreal근본원인OPEN. V1·과거V2/문서·미커밋 및 실제원본 보존, commit/push/Notion0. 근거: [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-17/preflight-result.json` 및 `preflight-check.log`.

---

## 2026-10-13 — M4 재개16: 마찰 Actor 단일 정리·전체 World 복원 실제 PASS

**예. 실제 CARLA에서 공식 마찰 Actor를 정확히 한 번 제거했고 전체 신규 Actor 잔존 0, 실제 센서 준비, 동일 World 복원, 서버 정상 종료를 모두 확인했다. 이번 PASS는 BRAKE_ONLY 단일 진단에 한정한다. 정상 FOLLOW는 NOT_RUN이며 M4 전체는 미완료다.**

- 새 Run `m4sr-20261013-town02-brake-only-16`, 서버1회/PID19856, 무가속 시나리오1회. Apply1/Restore1 각 exit0, runtime·supervisor·최상위 exit0. 추가 실행/재시도0.
- 공식 `ChangeRoadFriction.update()`(고정 SR atomic_behaviors.py:309)가 반환한 `static.trigger.friction` Actor116, World`2958089363121415066`를 이번 세션 소유로 등록했다. 초기111개 및 Provider pool112/113에 미포함임을 확인했다. ID는 이번 실제 반환값이며 재개14/12와 같은 객체라는 뜻이 아니다.
- manager START→RETURN→등록 핸들 destroy START 1회→RETURN true→최종 World readback ABSENT. 초기111개→최종111개, 초기 ID/type 집합 일치, 신규잔존0/초기누락0; 차량·보행자·센서도 각각0. 중간120개/PENDING_FINAL_READBACK은 보존하며 최종111개와 구분한다.
- 두 차량 안정화1.30 simulation초/연속1.00초 PASS. GNSS/IMU/RGB/Radar 각2 callback(frames118145/118146), 4-origin·front readiness PASS, Radar60/67점. 실제 RGB 요청1 왕복1.403661279초<2초, predict1.343494804초. warmup0, worker421 EOF→wait→exit0/kill0. 센서 물리값 전부나 정상 FOLLOW 인지성능 검증은 아니다.
- 양의 throttle0: full brake API31회·실제 제어 readback29회 모두 throttle0/brake1. FOLLOW0. 초기 Town02, A~E World`2958089363121415066` 동일, 제공된 프로젝트/SR Client의 load/reload 시도·전달0, 복원load0. settings/weather 일치·view오차0, 서버 종료 전 RPC 확인 PASS.
- 서버 exit0/강제종료false, 관련 프로세스·포트0. 해당 구간 Application Error/WER 기록0, 앱별 새 덤프0으로 이번 충돌 관측 없음. 방화벽2개 ActiveStore/PersistentStore와 WER 독립 원복 확인 PASS.

이번 소스 변경은 새 `m4-resume16`/Run ID/예산 연결(`scenario_runtime.py`, `invoke_m4_scenario_session.ps1`)뿐이다. 재개15 PacedWorld 구현 불변 및 기존25 PASS를 재사용하고 새 Python 승인경계·PowerShell dispatch/parse 검사만 통과했다. 공식SR/XOSC/코어/PI/센서/2초/ActorPreparation 불변. 실제 `result.json`의 외부정리 대기 상태 원문은 그대로 두고 후속 종료영수증을 합친 별도 `actual-assessment.json`으로 제한 PASS를 판정했다.

다음 하나: **새 사용자 승인 후 동일 Town02에서 정지 선행차에 센서 기반 FOLLOW 단일 시험을 검토**한다. 요청상한10km/h(기존 FOLLOW가 추가 제한), 초기gap10±0.5m, 정상접근≥1m, 목표gap3m/최종GT2.5~4.5m, GTgap<2m 안전중단, 센서·GT≤0.2m/s 연속1초, lead준비2초/관측18초, 안전감독 개입은 정상 성공 제외. 이번에는 실행하지 않는다.

재개06·08·12·14 NOT_PASSED 유지. 재개12 RGB timeout 및 재개06·08 Unreal 근본원인 OPEN. V1/과거V2/실행원본·덤프/기존미커밋 보존, commit/push/Notion0. 근거: [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-16/actual-assessment.json`, `results/m4/m4sr-20261013-town02-brake-only-16/`와 `-checks/`, `-server/`.

---

## 2026-10-13 — M4 재개15: 확인된 마찰 Actor 소유권·단일 정리 오프라인 보완

**공식 ChangeRoadFriction이 현재 세션에서 생성한 반환 핸들만 별도 등록하고 manager 정리 시도 이후 한 번 정리하도록 수정했다. 기존 소유권 및 최종 전체 신규Actor 검사는 유지했다. 오프라인25 PASS/exit0, 실제 CARLA 적용은 NOT_RUN이다.** 재개14 actual 전체NOT_PASSED를 소급 변경하지 않는다.

- 변경은 `src/autonomy/adapters/scenario_runtime.py`와 신규 `tests/test_scenario_resume15.py`. `bind_friction_owner`는 고정 공식클래스/소스경로·세션/World·초기Actor목록을 묶는다. `spawn_actor`는 실제 caller code와 인스턴스 클래스가 공식 update와 일치하고 현재세션/World/Actor World 및 Provider 미등록을 확인한 뒤 실제핸들을 `_owned_friction`에 저장한다. ID116/type만으로 소유권을 추정하지 않는다.
- `cleanup_manager_once`는 정리 직전 Provider ID를 보존하고 공식 manager cleanup의 `finally`에서 `cleanup_friction_once`를 호출한다. 정상·일반예외 모두 단일정리를 시도하며 manager timeout이면 추가 Actor RPC를 차단하고 실패를 남긴다. cleanup시 세션/World를 재확인하고 Provider 소유권이 겹치거나 불명확하면 삭제하지 않는다.
- 기존 manager guard + 별도 friction cleanup guard로 재호출/오류 후 재삭제0. 이미 제거된 핸들은 ALREADY_REMOVED, destroy false/예외/소유권불명은 실패. destroy 반환 true도 최종World readback까지 성공으로 세지 않는다. `scenario_lifecycle.py`와 전체신규Actor잔존 gate는 원문불변이다. 새tick/sleep/광범위삭제/공식SR수정0.
- 최종 신규18+관련7=25PASS. 공식 update 메서드만 실제 소스에서 추출해 비활성 대역에 연결했으며 CARLA/SR 전체실행이 아니다. 정상/예외/timeout정리, 초기·타소유Actor보존, 세션/World불일치, API성공후잔존FAIL, 중복destroy방지 및 Runner의 실제 연결 경계를 검사했다. 최초 대역좌표누락·검사선택명오류는 수정하고 실패로그도 보존했다.

다음 하나는 **새 사용자 실행 승인 후 M4Town02 동일World·BRAKE_ONLY 단일 실제진단에서 등록→manager정리→해당핸들destroy 1회→최종전체신규Actor0을 실측**하는 것이다. 새Run/승인·정식Windows준비/원복·기존사전검사 필요. 이번에는 실행승인분기를 추가하지 않았고 서버/Client/RPC/시나리오/추론/UAC/주행0, 정상FOLLOWNOT_RUN/M4미완료다. 첫RGB2초·warmup0·worker종료·ActorPreparation·PI/코어/센서/안전 불변. 재개12timeout과 재개06/08UE원인OPEN, 과거실패원본/V1/과거V2/미커밋보존, commit/push/Notion0.

근거: [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-15/`의 tests-final.log/runtime-change.diff/preservation-check.json.

---

## 2026-10-13 — M4 재개14: 첫 live RGB 성공 / 마찰 Actor 정리 누락 실측 확인

**첫 실제 RGB는 warmup0에서 요청1/frame119734의 predict·응답·부모 검증까지 성공했다(왕복1.385971495s<2s). 이번 timeout은 재현되지 않았으므로 재개12의 초과 단계·원인은 UNKNOWN이다.** **이번 최종 신규잔존 Actor116은 실제 `static.trigger.friction`이며 공식 `ChangeRoadFriction.update()` 직접 생성→Provider 미등록→cleanup 후 잔존을 같은 Run에서 확인했다.** 과거 재개12의 숫자116 정체를 소급 확정하지 않는다.

- 새 `m4sr-20261013-town02-brake-only-14`, 서버1회 PID15728, warmup0/live1/재시도0/FOLLOW0/양의throttle0. Runtime·상위exit1/전체NOT_PASSED는 `ALL_NEW_ACTOR_CLEANUP_NOT_PASSED`이며 추론 실패가 아니다.
- worker420: 모델 import7.435671s/load3.325191s 후 READY(predict0). 첫 live predict1.325228s, 계측 inference구간1.341660s, worker 응답 elapsed1.344163s, 부모1.385971s. 모두 해당 프로세스 monotonic 차이이며 순수 GPU 시간이나 이전 timeout의 소요시간이 아니다. READY→부모 첫요청2.189703s에는 시나리오/Actor 준비가 포함된다.
- GNSS/IMU/RGB/Radar 각각2 callback, frames119733/119734, Radar60/67점, 기존4-origin·front readiness PASS. Actor 안정화1.30s/연속1.00s PASS. 명령경계31회 fullbrake API반환, 실제29회 throttle0/brake1 readback. 정상FOLLOW/센서물리값 전체검증 아님.
- worker는 EOF→wait→exit0/forced=false로 정상종료. kill0. 프로젝트센서6개 및 SR차량2개 최종제거, 초기111개→최종112개(신규116 하나). 생성 직후/정리 직전 SR pool은 [112,113]뿐. 미확인Actor임의삭제0. settings/weather/view PASS와 전체Actor복원 FAIL을 분리한다.
- 초기 Town02, A~E World ID `343718626765867280` 동일, 공급한 프로젝트/SR Client 지도API시도·전달0/복원load0. settings/weather 일치·view오차0. 서버exit0/강제종료false/프로세스·포트0, 이번충돌관측없음/WER덤프0. Apply1/Restore1 각각exit0, 방화벽 Active/Persistent·WER 독립원복PASS.
- 실행 전 최소 보완은 새 승인/Run/예산 연결, 부모 session_id, spawn반환후 frame/time·Provider목록 및 cleanup직전 typed pool 기록/기록실패시cleanup유지다. 관련5검사+추가2대역PASS 및 Python/PowerShell 승인경계PASS; 전체회귀·모델워밍업0. 코어/PI/센서·2초·ActorPreparation·공식SR/XOSC 불변.

다음 하나: **새 지시 후 `scenario_runtime.py`의 `PacedWorld.spawn_actor`/`cleanup_manager_once` 경계에서 확인된 ChangeRoadFriction 생성 핸들의 소유권 등록·한 번 정리만 보완**. 광범위 static삭제/하드코딩116/공식SR수정 금지. 첫 RGB timeout은 미재현·원인OPEN으로 보존하고 이번에 warmup/timeout/정리정책을 변경하지 않는다. 정상FOLLOW NOT_RUN/M4미완료/재개06·08·12 NOT_PASSED/Unreal원인OPEN 유지.

실제 원본 `results/m4/m4sr-20261013-town02-brake-only-14/` 및 `-checks/`, `-server/`; 분석·영수증 `results/analysis/2026-10-12-m4-system-integration/resume-14/actual-assessment.json`. 상세 [M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md). V1·과거V2·원본/덤프·기존미커밋 보존, commit/push/Notion0. 승인된 단일진단 종료, 추가실행 없음.

---

## 2026-10-13 — M4 재개13: RGB timeout·Actor116 원인 구분 및 최소 계측

**오프라인 분석/최소 수정 완료. 첫 실제 RGB 지연의 내부 원인 UNKNOWN, 부모 failure→즉시 kill에 따른 worker-9 CONFIRMED, Actor116 실제 타입·생성자·정리 책임 UNKNOWN.** CARLA 서버/Client/RPC/추론/주행/UAC/시스템변경0. 정상 FOLLOW NOT_RUN/M4 미완료/Unreal 원인 OPEN 유지.

- READY는 모델 로딩·CUDA sync 완료지만 predict0회. 재개08 저장 warmup10회 합계3.088666s 후 live37.66ms/왕복66.81ms, 재개12 warmup0/첫live frame118851 응답2초 timeout. 개별 단계 시각 부재로 warmup 생략의 인과는 미확정. callback→최초센서정리2.298965934s는 순수추론시간이 아니다.
- 기존 실패분기는 협조적 EOF 이전에 즉시 kill한다. 정상 종료는 EOF/최대3초/fallback kill. 이 동작·실시간2초 기준을 유지하고 실제 EOF/wait/kill 이유와 시각을 기록한다. 강제종료를 정상PASS로 세지 않는다.
- 공식SR은 이 XOSC에 명시 EnvironmentAction이 없어도 기본friction1.0 Actor를 생성하며 pool에 미등록한다(코드/대역 확인). 역사적116과의 직접 대응은 LIKELY 가설. 임의destroy 없이 생성호출부·타입/ID와 최종 전체Actor목록을 기록하고 신규잔존/증거누락을 전체성공 차단에 반영했다. settings/weather/view 복원은 별도 판정.
- 변경: scenario_detector_process/worker의 단계 sidecar·READY 의미, scenario_lifecycle의 typed inventory, scenario_runtime의 spawn 계측·전체Actor gate. 코어/PI·센서·ActorPreparation·World/tick·모델·공식SR/XOSC 불변. warmup 자동추가0, 2초완화0.
- 최종 **44 PASS(신규10+관련34), exit0**, CARLA/ML 없는 IPC/대역 검사. 첫 기록 pid 충돌(errors18)과 수정,42PASS,추가IO보호후44PASS 로그를 모두 보존했다. 오프라인PASS가 actual 장애 해결은 아니다.

다음 하나는 **새 지시에 따른 동일World 무가속 계측 진단**이다. 첫 추론 단계와 실제 마찰Actor 생성/정리 책임을 식별하며, 전체 정리 문제가 해결됐다고 가정하지 않는다. 새 Run/정식 환경준비·기존 안전게이트 필요, FOLLOW는 차단한다. 이번에는 추가 실행하지 않는다.

재개12의 초기Town02/동일World/안정화/settings-weather-view/서버exit0/Windows원복 PASS와 전체NOT_PASSED, 재개06/08 실패 원본을 그대로 유지한다. V1 원문·과거V2·미커밋·actual/덤프 보존, Git HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. 상세: [기존 M4 보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), `results/analysis/2026-10-12-m4-system-integration/resume-13/`.

---

## 2026-10-13 — M4 재개12: 종료코드 수정·동일 Town02 World 복원 PASS / 센서 준비·전체 Actor 정리 미완료

**PowerShell 반환 오류는 실제 경로에서 해결됐다. 초기 Town02와 A~E 동일 World, 차량 안정화, settings/weather/view 복원, 서버 정상 종료 및 Windows 원복은 PASS. 실제 센서 준비와 전체 신규 Actor 정리는 미완료여서 전체 NOT_PASSED다.** 정상 FOLLOW NOT_RUN/M4 미완료 유지.

새 `m4sr-20261013-town02-brake-only-12`, Apply1/Restore1 각각exit0·독립readback PASS, 서버1회 PID24488/exit0·supervisor0·프로세스/포트0. Runtime1/상위1은 실제 `DETECTOR:BACKEND_TIMEOUT` 실패 전달이며 이전 미정의 `$LASTEXITCODE` 오류가 아니다. 재시도·양의throttle·정상주행0. 실제map `Carla/Maps/Town02`, A~E 모두 World ID `10247883297819353136`, 프로젝트/SR Client map API 시도·전달0/복원load0.

ActorPreparation1.30s/안정연속1.00s PASS·수평변위0. GNSS/IMU/RGB/Radar 각각2 callback(frame118850/118851), Radar60/67점. 첫 실제RGB 추론이 기존2s 응답제한을 초과해 센서readiness FAIL/4-origin 최종readiness 미확인, 저장RGB warmup0. 워커420은 종료-9/forced_kill, alive=false로 종료됐지만 정상정리FAIL. 센서·명시소유 차량/충돌센서8개는 제거, vehicle/walker/sensor 최종0. 다만 초기없던 **Actor116이 최종목록에 남아 전체 신규Actor잔존0 FAIL**. 타입·소유권 실측 미기록이며 공식 ChangeRoadFriction이 static.trigger.friction을 직접 spawn하는 코드와 관련 가능성만 있다(가설).

중간목록 차량2/센서6은 PENDING으로 보존하고 뒤 최종범주0과 구분했다. settings/weather 일치·view 위치/각오차0·같은World RPC readback은 PASS지만 모든 환경Actor 복원 완료로 확대하지 않는다. 이번 서버 충돌 관측없음·WER덤프0, 재개06/08 NOT_PASSED 및 Unreal 근본원인OPEN 유지.

실제 `resume-12/invoke-admin.ps1` 성공시exit0/실패자식code보존, `run-once.ps1`은 별도 PowerShell 자식의code를 직접수집. 실제helper/parent 대역8PASS 및 새승인분기PASS; 전체회귀·저장RGB재추론0. runtime/supervisor는 새승인·Run/예산 바인딩만 추가, 코어·PI·센서·Launcher기본/공식SR/XOSC/렌더/수치 불변. V1·과거V2·actual/덤프·미커밋 보존, commit/push/Notion0.

다음 하나: **저장 근거로 첫 실제RGB 응답 timeout과 추가Actor116의 생성·정리 소유권을 오프라인 점검**. 한 번 더 실행하거나 timeout/센서기준을 완화하지 않는다. 정상FOLLOW 재개는 아직 보류. raw `results/m4/m4sr-20261013-town02-brake-only-12/` 및 `-checks/`, `-server/`; 파생판정/검사/Windows영수증/보존대조 `results/analysis/2026-10-12-m4-system-integration/resume-12/`. 상세는 기존 M4 시스템통합 보고서 상단.

---

## 2026-10-13 — M4 재개11: UAC Apply·Restore PASS / 실행 보조 종료코드 전달 오류 / CARLA NOT_RUN

**이번에는 UAC를 통과했지만 실제 초기 Town02·동일 World 유지·Actor 정리·World 설정복원·서버 정상종료는 확인하지 못했다(NOT_RUN).** 새 `m4sr-20261013-town02-brake-only-11`의 Apply 관리자 프로세스 exit0/설정 적용·내부 readback PASS 후, 상위 스크립트가 미정의 `$LASTEXITCODE`를 읽다가 중단했다. 관리자 작업 실패가 아니라 성공 반환 전달 오류다. 정식 Restore도1회/exit0으로 완료하고 별도 독립 readback PASS를 확인했다. 서버·Client/RPC·Actor·센서·추론·양의throttle·정상FOLLOW·자동재시도0.

새 승인ID/Run/예산 연결만 runtime·supervisor에 추가; 재개10의 World/센서/안정화/제동 로직 및 Launcher 기본값 그대로. 새 승인 분기와 금지 범위 검사 PASS, 기존5PASS는 재실행 없이 재사용. 성공 helper의 명시적 `exit 0` 누락→StrictMode 오류를 작은 별도 PowerShell 대역으로 재현하고 `exit 0` 추가 시 반환 성공을 확인했다. 실제 호출 원본은 보존했으며 수정 대역으로 UAC/서버를 다시 호출하지 않았다.

방화벽 두 규칙은 양 저장소에서 원래 Any·DeferToUser 등 모든 필드 복원, 앱별 WER 키 제거, 관련 프로세스·포트0 독립확인. 새 덤프폴더의 쓰기 확인 파일은 보존. 상위 `execution-closed.json`의 ApplyExit/RestoreExit null은 전달 오류이며 실제 관리자 자식 exit0과 구분한다. 준비 완료 approval·서버 예산·runtime 원본은 생성되지 않았다.

다음 하나: **다음 실행 보조 스크립트에 성공반환 `exit 0`을 적용한 뒤 새 승인·새 기록으로 동일 무가속 진단**. 이번에는 추가 UAC/서버 재시도 없이 종료. 재개06/08 NOT_PASSED·Unreal 원인 OPEN·정상FOLLOW NOT_RUN/M4미완료 유지. V1·과거V2·raw/덤프·미커밋 보존, commit/push/Notion0. 재개10의 OS 취소 메시지는 직접 취소자나 창 표시 여부의 증거가 아니며, 사용자가 창을 놓쳤을 가능성도 미확정이다. 이번 UAC 통과를 모든 원격접속 방식의 호환성 증명으로 해석하지 않는다. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-11/`, 상세 보고서 상단.

---

## 2026-10-13 — M4 재개10: UAC 취소로 실제 진단 NOT_RUN

**실제 초기 Town02·동일 World·센서 준비·정리·설정 복원·서버 종료는 이번에 확인하지 못했다.** Windows 권한 요청이 `사용자가 작업을 취소했습니다`로 종료되어 설정 적용 전 차단됐다. 새 계획 Run `m4sr-20261013-town02-brake-only-10`, UAC Apply 요청1회, 상위 실행 exit1/`DIAGNOSTICS_APPLY_FAILED`; 서버·Client/RPC·Actor·센서·추론·정상주행·양의 throttle·자동 재시도 모두0. 서버 exit은 없음(NOT_RUN).

사후 독립 readback PASS: 방화벽 두 규칙의 PersistentStore/ActiveStore 모두 원래 Any·DeferToUser와 일치, CARLA WER 키·이번 덤프폴더 없음, 관련 프로세스·TCP/UDP 포트0. 설정을 적용하지 않았으므로 원복 호출도 NOT_RUN이며, 이를 실제 원복시험 PASS로 부르지 않는다.

실행 전 최소 보완: A~E의 서버 World.id·지도·frame·simulation time 기록과 동일성 검사, 공급한 SR/프로젝트 Client의 지도 변경 API 시도 기록·호출 전 차단, 재개10 저장 RGB 워밍업 생략, 새 승인·Run ID·서버1회 예산 분리. 관련 Python5PASS/exit0 및 PowerShell 구문·승인 분기 PASS. 코어·ActorPreparation·BRAKE_ONLY 최종 경계·센서 기준·Launcher 기본값 불변. 실제 적용효과는 미검증이다.

다음 하나: **새 재개 지시가 있을 때 정식 UAC부터 같은 무가속 M4Town02 진단을 새 기록으로 수행**. 현재 권한창 반복 요청·서버 실행0, 정상 FOLLOW 준비완료 판정 불가. 재개06/08 NOT_PASSED·World복원 NOT_VERIFIED, Unreal 원인 OPEN, M4미완료 유지. V1·과거V2·실제 원본·기존 미커밋 보존, commit/push/Notion0. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-10/`의 `preparation-assessment.json`, `admin-apply-result.json`, `execution-closed.json`, `post-cancel-readback.json`, `boundary-tests.log`, `preservation-check.json`.

---

## 2026-10-13 — M4 재개09: Town02 초기 실행 구조 준비 / native 충돌 원인 OPEN

**A안 준비: 실제 초기 Town02 → 공식 SR 같은 World → Actor·센서 정리 → 지도 재로딩 없이 초기 settings/weather/view 복원. 적용/crash회피 NOT_RUN, 근본원인 OPEN.** 기존 Legacy 기본값과 복원 판정 유지. 새 M4Town02 명시 profile은 run별 Engine INI 사본의 두 기본 map key만 변경하여 UE4 EngineIni 인자로 전달하고, 첫 실제 지도 Town02 및 초기/시나리오/종료 World ID를 엄격히 확인한다. 다르면 시나리오 차단·fallback load 없음. 설치 파일/렌더/코어/PI/센서 기준 수정0.

재개06/08 동일PDB·offset0x2331d26·지형렌더링함수/PCallStack, 접근주소는 다름. 복원 START 뒤 RETURN없음은08 직접근거이고06 실패API는 미확정. Ego135 즉시경고와 약55.9ms뒤 최종목록0 모두 보존. 개별destroy/조회frame/is_alive는 과거NOT_RECORDED. 새 코드는 중간PENDING와 최종잔존을 분리하고 map/WorldID/조회 전후frame/is_alive 기록; 최종잔존·서버소실은 계속 차단/NOT_VERIFIED. 추가tick/sleep/destroy0.

최종 scoped Python17PASS(신규9+기존8), PS신규13/Legacy26 assertions PASS, exit0. 최초기존대역 manager누락·XML UTF16 분석오류와 수정 로그 보존. 실제CARLA/RPC/추론/UAC/시스템변경0. V1 SHA256 fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94/519340bytes·과거V2·raw/덤프·미커밋 보존. HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0.

다음 하나: **새 승인 후 M4Town02 초기 지도 적용·무가속 정리/설정복원 단일진단**. 초기map불일치면중단, 기존08승인/예산재사용금지. B기존두전환은Legacy유지/비권고, C서버종료대체는계약변경이므로미구현·별도승인필요. 재개06/08 NOT_PASSED/World복원NOT_VERIFIED·정상FOLLOW NOT_RUN/M4미완료 유지. DDS기존PASS·속도제어PAUSED/C1–C3FAIL/C4actual미검증·환경B CLEAR/EXECUTE NOT_READY 유지. [상세](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md) 상단, 근거 `results/analysis/2026-10-12-m4-system-integration/resume-09/`.

---

## 2026-10-13 최신 — M4 재개08 무가속 안정화·실제 센서 PASS / 초기지도 복원 중 재충돌

**전체 NOT_PASSED. Actor 안정화 PASS, 실제 센서 준비 PASS. 프로젝트 센서·워커 정리 PASS/지도복원 직전 Actor목록0 확인. World복원 NOT_VERIFIED·정상서버종료 FAIL. 정상 FOLLOW NOT_RUN/M4 미완료.**

새 `m4sr-20261013-brake-only-08`, 서버1회/PID22756, 정상주행0·throttle양수0·재시도0. 명시적 BRAKE_ONLY로 기존 코어 미시작, 최종 적용0/1·실제명령29회 readback 확인, fullbrake32회 API반환(생성시1+경계31). 원래ActorPreparation 그대로: frame55090/t4.082524→55116/t5.382524, 준비1.30s에두차량3D≤.2m/s연속1s 달성. 안정구간시작55096/t4.382524, 수평변위둘다0. 이후 GNSS140/IMU141/RGB142/Radar143 각2/2(frame55117/55118), 4-origin READY, Radar반사점60/67. 실제RGB RF-DETR1회 SUCCESS(37.66ms/왕복66.81ms), 저장RGB warmup10회와분리. 기존lead선택 gap10.01816m·지원점37·ambiguity_present=true. 정상FOLLOW 성능 검증은 아님.

프로젝트센서6개 stop/destroy 오류0·worker408 exit0. SR cleanup 직후 Ego135잔존 readback 경고는 유지하고, 뒤 최종vehicle/walker/sensor0을 별도 확인. 멱등close재호출≠중복Actor삭제. 초기 `Carla/Maps/Town10HD_Opt`/settings/weather/view/Actor원값 저장 후 Town02공식 로딩. `RESTORE_LOAD_INITIAL_MAP` UTC10:39:10.590 START 뒤 RETURN없음, runtime139/서버3. 초기지도·설정복원RPC readback NOT_RUN → NOT_VERIFIED; 프로세스·포트0으로 대체PASS금지.

새 Unreal CrashGUID27A4880443DC2E1100E73EB5D366F448_0000, PID22756/TID24304, 0xC0000005 read0xffffffffffffffff. 재개06과같은PDB/offset0x2331d26 → FLandscapeRenderSystem::FGetSectionLODBiasesTask::AnyThreadTask+0x76. 근본원인OPEN; 이번Clienttimeout기록없음/native139, 충돌선후정밀시각미확정. 새600062byte덤프·CrashContext별도해시보존. WER덤프0/Application이벤트0과구별. Windows Apply/Restore각UAC1회exit0, 양방화벽저장소 원래Any/DeferToUser·WER키제거 독립PASS, 프로세스/포트0.

관련오프라인20PASS, 최초fixture/사후분석RGB채널hash오류보존. 변경: scenario_actuation/session/sensors/runtime·invoke_m4_scenario_session·test_scenario_resume08(무가속진단/기록/서버1회경계만). 코어·PI·기존센서/안전기준·XOSC불변. 상세 [M4_SYSTEM_INTEGRATION_2026-10-12.md](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md) 상단. 실제raw `results/m4/m4sr-20261013-brake-only-08/` 및-checks/-server, 파생assessment/새crash/검사/원복/보존대조는 `results/analysis/2026-10-12-m4-system-integration/resume-08/`.

다음하나: **새 충돌원본으로 World지도복원 native crash 및 즉시Actor readback 경고를 오프라인 검토**. 지금추가실행금지/정상FOLLOW재개보류. 재개06NOT_PASSED·M4미완료·DDS기존PASS/실제경로미경유·속도제어PAUSED/C1–C3FAIL/C4actual미검증·환경B CLEAR/EXECUTE NOT_READY유지. V1원문·과거V2·기존미커밋·actual원본보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce/commit·push·Notion0.

---

## 2026-10-13 최신 — M4 재개07 오프라인 수정 / 지형 렌더링 충돌 유발 원인 OPEN

**새 서버/Client·RPC/tick/센서·주행/UAC/시스템변경0. 재개06 NOT_PASSED, 정상 FOLLOW NOT_RUN, Actor전체정리·World복원 NOT_CONFIRMED 유지.**

확인된 준비문제: 공식 z0.5+0.2 spawn 후 `ProposalLoop.step(WAITING_FOR_FIRST_TICK)→record→ScenarioActuation.step/_supervise`가 안착확인 없이 lead3D속도1.47m/s를 정지위반으로 차단했다. t_sim4.20s는 Actor나이가 아니다. M4 actual Runner에 ActorPreparation을 필수연결: fullbrake 중 두차량3D≤0.2m/s 연속1s/제한2s, 기존배치·도로범위/수평이동·유한값 검사, 이후 센서생성→기존ReadinessGate→lead준비→core. SR tick 단일소유/추가tick0, GT는 준비감독만. 정상 STATIONARY_LEAD_MOVED·FOLLOW/Baseline/센서·평가기준 불변.

새 덤프분석: 로컬 PDB GUID/Age가 덤프와 일치. 0xC0000005 read0x1000002e0, exe+0x2331d26 = **FLandscapeRenderSystem::FGetSectionLODBiasesTask::AnyThreadTask+0x76**, thread16828 TaskGraphThreadNP4/PID15136. 저장된 RenderThread도 지형 렌더링 경로. 발생함수는 확정, 최초 잘못된 참조를 만든 원인은 OPEN. cleanup/World전환 인과·OOM/GPU오류 미확정, 이전0xC0000409와 별개. 새설치/심볼다운로드/덤프외부전송 없음.

정리수정: SR manager/provider1회, Provider가두차량삭제 단일소유, cached Ego2차삭제 차단 및 Actor재조회. 프로젝트는 센서/워커만 정리. World최종복원 runtime단일소유/지도로드뒤World재취득/기존비교필수. 각호출 UTC·monotonic·PID·thread START/RETURN/FAIL 기록. 서버응답소실은 RESTORE_NOT_VERIFIED_SERVER_UNAVAILABLE, native abort result부재는 INCOMPLETE_NO_RESULT로 별도 기록(과거raw수정0). 프로세스/포트0≠World복원PASS.

최종 **Python17PASS + PowerShell복원판정3/3PASS·구문PASS**, 명시적 대역/새actual검증아님. 최초fixture오류도 보존, 전체76반복0. 수정: scenario_preparation/lifecycle 신규, scenario_actuation/session/runtime, invoke_m4_scenario_session, 관련tests. 보고서 [M4_SYSTEM_INTEGRATION_2026-10-12.md](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md) 상단. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-07/`의 dump-analysis.json/inspect_dump.py/tests-final-17.log/supervisor-tests.log/보존대조. 실제원본은 resume06/동일Run의-checks/-server 및 unreal-crash 그대로.

다음 하나: **새 승인 전 무가속 Actor안정화→센서준비→정리·World복원 단일진단 범위 검토**. crash해결/정상FOLLOW재개가능으로 선언하지 않음. 이번지시로추가실행금지. V1 SHA256 fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94/519340bytes, 과거V2·기존미커밋·raw/FAIL 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce/commit·push·Notion0. DDS기존PASS·실제경로미경유/M4미완료·속도제어PAUSED/C1–C3FAIL/C4actual미검증/환경B CLEAR·EXECUTE NOT_READY 유지.

---

## 2026-10-12 최신 — M4 재개06: Town02 진입 / 준비중단·서버충돌 / World복원 미확인

**전체통합 NOT_PASSED. 공식 Town02 지도·Actor/센서 생성까지 실행했지만 정상 센서 FOLLOW 주행은 NOT_RUN.** 새 `m4sr-20261012-stopped-lead-06`, 서버1회(PID15136), 양의throttle 적용에 따른 주행시도0, 추가실행0. 실제관찰 NOT_CONFIRMED. 초기raw `Carla/Maps/Town10HD_Opt`→공식 XOSC 로딩후 `Carla/Maps/Town02`, 양쪽버전0.9.16/검사PASS. 초기 World 원값은 이번세션에서 저장했다.

Ego135/lead136·GNSS139/IMU140/RGB141/Radar142·collision137/138 생성. 초기gap9.9972709269m. frame54625/t4.2025186755s `WAITING_FOR_FIRST_TICK`에서 lead속도 `[0,0,-1.4700001478]m/s`로 기존 `STATIONARY_LEAD_MOVED` 안전중단. Ego도 `[0,0,-2.4500002861]`로 수직낙하 중이었다. 수평속도0이며 정상주행이 아니다. 준비 안정화 전 감독 진입 문제, 기준 완화0. fullbrake4회 API반환, throttle양수0. GNSS/IMU callback0·전방관측0행, 워커는 저장RGB warmup만PASS/실시간인지·LeadSelection·정상Behavior/Controller NOT_RUN. 접근·최종gap·정지속도/시간은 미측정, INVALID/STALE 미평가.

프로젝트센서cleanup 오류없음·worker PID402 exit0. 이후 정리/복원구간에서 같은 서버PID의 Unreal ACCESS_VIOLATION(23:28:39)과 Client TimeoutException/native exit134(23:28:47), 서버exit3 발생. 충돌유발함수는 미확정. `world-after`/복원비교/runtime result 미생성: Actor전체정리·초기World복원 NOT_CONFIRMED, 정상서버종료 FAIL. 사후프로세스/포트0. Windows Apply/Restore 각UAC1회·exit0 및 양쪽저장소/원래주소·포트·DeferToUser/WER제거 독립PASS. **재개04 World복원 미확인 유지.**

WER덤프0이나 Unreal 자체미니덤프595343bytes+CrashContext75102bytes+ini를 동일PID/시간으로 확인하고 해시대조 복사보존했다. `resume-06/unreal-crash/`. 원인 미확정 충돌/World복원 미확인이므로 2번째서버 금지조건에 따라 중단했다. runtime파일 부재를 가짜result로 채우지 않고 `partial-actual-assessment.json`에 부분근거 NOT_PASSED를 별도 기록. supervisor의 기본runtime_status NOT_RUN은 파일부재 표시이며 실제 지도/Actor생성을 부정하지 않는다.

실행전 수정: 새 승인 예산 분리, worker종료를 공식Actor정리/World복원 앞으로 이동. 관련2PASS/승인·예산구문PASS; 기존76/10/저장RGB근거 재사용. 실행후 기준·제어코드 수정0. 다음 하나는 **저장로그·덤프로 초기 Actor 안정화와 정리/복원 장애 오프라인 분석**이며 추가 실행은 새 지시를 기다린다. [보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), raw `results/m4/m4sr-20261012-stopped-lead-06/` 및 -checks/-server, 분석 `results/analysis/2026-10-12-m4-system-integration/resume-06/`. V1·과거V2·기존미커밋·actual/FAIL 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. DDS미경유/M4미완료/속도제어보류·환경B차단 유지.

---

## 2026-10-12 최신 — M4 재개05: 지도 로딩 전 Town02 검사 오류 재현·최소 수정

새 승인 읽기진단1회 `m4sr-20261012-session-diagnostic-05`: 실제 client/server 모두 `0.9.16`, raw map `Carla/Maps/Town10HD_Opt`, 기대 Town02. **MAP_MISMATCH 재현; 공식 XOSC의 지도 로딩 전 Town02를 검사한 순서 문제 확인.** 버전 불일치/표기만의 차이 아님. 재개04 자체 원값은 유실 상태로 유지하며 이번 값으로 소급 채우지 않는다. Launcher의 Town02 인자가 초기 지도를 선택하지 못한 내부 원인은 미확정/Launcher 변경0.

원값·모듈·인터프리터·기대값·phase·Run/session·시각·수집오류를 검사 전 저장. 초기 World는 기존 버전/빈Actor/설정 검사를 유지하며 복원 기준으로 보존하고, 공식 XOSC 지도 로딩 후 Actor·base settings/tick 전에 Town02를 엄격히 검사하도록 M4 경계만 수정했다. 공통 validate_snapshot/PI/센서/평가기준 불변. 최종 관련10 PASS/exit0; 최초 fixture 예상 오류1건·수정내용 보존. 수정후 실제 지도 로딩/주행/복원 NOT_RUN.

서버1회 PID10396·diagnostic/runtime/server/supervisor exit0, 강제종료0·프로세스/포트0. 실제 Client/RPC 조회만 수행; load_world/World쓰기/tick/Actor·센서/추론/명령/주행0. Apply/Restore 각UAC1회·exit0, 두 규칙 양쪽저장소/주소·포트·DeferToUser 및 WER제거 독립확인 PASS. 미복원0, 덤프/해당Windows오류0. 사용자관찰 NOT_CONFIRMED. **재개04 World복원 미확인은 그대로 유지**하며 이번 읽기진단을 복원PASS로 바꾸지 않는다.

다음 작업 하나: 새 승인 후 초기 World 복원근거→공식 Town02 로딩→최종 지도/버전 검사→기존 정지lead 단일시험→Actor/World/서버/Windows 원복 실검증. 자동 추가실행 없음. [상세](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), raw `results/m4/m4sr-20261012-session-diagnostic-05/`, `-checks/`·`-server/`, 분석 `results/analysis/2026-10-12-m4-system-integration/resume-05/`. V1·기존미커밋·actual/FAIL 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. M4 실제통합 NOT_RUN/DDS미경유/전체미완료.

---

## 2026-10-12 최신 — M4 재개04 방화벽 준비/원복 PASS, 실제 주행 전 버전·지도 검사 차단

**사용자 승인 범위 안의 실행에 대해 대화상 준비·관찰 여부를 재질문하지 않는다. 시작 전 알림 후 기술적 준비 조건과 정식 OS·도구 권한 절차에 따라 진행한다. 실제 사용자 관찰 여부는 확인하지 않은 사실로 남긴다.**

새 `m4sr-20261012-stopped-lead-04`: 승인된 기존CARLA 두 규칙을 Block→주소/포트 제한으로 적용하고 양쪽 저장소/앱WER/쓰기권한 readback PASS. 기존 서버 준비 게이트와 창 표시 PASS. **서버1회/주행시도0.** 실제 WSL RPC의 SessionObserver가 반환한 초기 상태를 기존 validate_snapshot으로 검사하던 중 `Session version/map mismatch`로 중단했다. 당시 초기 상태를 검증 뒤에 저장하도록 되어 있어 client_version/server_version/map 중 무엇이 달랐는지는 **미확정**이다. Town02 불일치라고 단정하거나 검사를 완화하지 않는다.

공식 ScenarioRunner 객체 생성과 별도 RF-DETR worker READY·저장RGB 워밍업은 실행됐다. 공식 XOSC 런타임 파서/시나리오Actor/실제센서/LeadSelection/차량명령/정상접근·정지는 NOT_RUN. 저장RGB 워밍업은 새 실시간 센서 인지가 아니다. 서버 PID6600 exit0, worker PID409 exit0, runtime exit1; 남은 차량·보행자·센서 목록 및 관련 프로세스·포트0. World 복원 실증은 false/미확인으로 유지한다.

종료 후 주소/포트→DeferToUser→앱WER 제거 순서 Restore exit0, 독립 Active/Persistent 백업 대조 PASS. 미복원 설정 없음, 덤프 폴더 보존/덤프0. 종료 집계 중 `supervisor-exit.json` 파일명 충돌도 발생해 원본 집계의 supervisor_exit_code는 null이고 finalize **NOT_PASSED/exit1**이다. 이는 주행 성능 FAIL이 아니다. 서버 exit0 원본과 집계 오류를 구분한다.

실행 종료 후 원본을 보존하고 기록 경계만 수정: 초기 snapshot은 검증 전에 저장(기존검사 유지), 부모의 supervisor 종료파일은 supervisor-process-exit.json으로 분리. 각각 오프라인1검사 PASS. 방화벽 순서/부분실패/동시변경5사례 대역PASS, 기존76 PASS·저장RGB2장 실제추론 근거 재사용. 두 번째 서버는 원인 미확정/World 복원 미확인 상태에서 시작하지 않았다. 소스 수정 후 재실행0.

다음 작업 하나: 실제 초기 client/server 버전·지도값을 먼저 보존하는 제한된 연결 진단으로 불일치 항목을 확인하고 동일 Town02 준비 경로의 최소 수정 여부를 결정한다. 새 실행은 해당 범위의 사용자 지시가 필요하며 일반적인 준비 질문은 하지 않는다. [보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), raw `results/m4/m4sr-20261012-stopped-lead-04/`, Windows `...-checks/`·`...-server/`, 준비/원복 `results/analysis/2026-10-12-m4-system-integration/resume-04/`. V1·기존미커밋·actual/FAIL 보존. DDS 미경유/M4 미완료, commit/push/Notion0. 아래 과거 원문 보존.

---

## 2026-10-12 최신 운영 지침 및 M4 재개03 결과

**사용자 승인 범위 안의 실행에 대해 대화상 준비·관찰 여부를 재질문하지 않는다. 시작 전 알림 후 기술적 준비 조건과 정식 OS·도구 권한 절차에 따라 진행한다. 실제 사용자 관찰 여부는 확인하지 않은 사실로 남긴다.** 이번 사용자는 이전 원격 접속 중 다른 작업을 하느라 관리자 창을 확인하지 못했다고 설명했다. 과거 취소 반환을 의도적인 취소나 창 미표시 증거로 해석하지 않는다. 아래 과거 관찰 재질문 방침은 최신 지시로 대체됐다.

새 `m4sr-20261012-stopped-lead-03` 승인으로 준비 적용 UAC1회가 허용되어 스크립트가 실제 실행됐다. 그러나 기존 CARLA 두 방화벽 규칙의 `EdgeTraversalPolicy=DeferToUser`와 추가 주소/포트 조건의 제약으로 첫 주소 변경이 거부됐다. Apply exit1, WER 앱별 키/덤프 폴더만 부분 생성. **기술적 준비 차단 / CARLA·RPC·주행0 / actual NOT_RUN.** 관리자 준비 검사가 EdgeTraversalPolicy를 사전에 확인하지 못한 누락이며 자율주행 성능 실패가 아니다.

승인된 Restore를 별도 정식 UAC로 실행(exit0)하고 독립 읽기로 검증했다. WER 앱별 키 없음, 두 규칙 Active/Persistent 값 원래 Any와 DeferToUser 유지, 관련 프로세스·포트0. 덤프 폴더에는 41byte 쓰기검사 파일만 보존; 충돌 덤프 없음. 미복원 설정 없음. 적용 재요청0, 서버0/주행0이라 runtime/finalize 미실행이다.

실제 관찰 확인을 위조하지 않도록 Python/PowerShell 승인 경계에 같은 Run ID·사용자 지시 해시를 가진 명시적 면제만 추가했다. `observation_ready:false`, `observation_status:NOT_CONFIRMED`; 실행·수치·진단·세션·센서·안전 게이트 유지. 기존76 PASS/저장RGB2장 추론 재사용. 변경 경계 Python2검사 및 PowerShell14사례 PASS/exit0, 코어·센서·모델·평가기 불변.

다음 작업 하나: 기존 정확한 CARLA TCP/UDP 두 규칙만 `EdgeTraversalPolicy`를 시험 중 `Block`으로 변경하고 종료 시 원래 `DeferToUser`까지 복원하는 추가 범위를 확정한 뒤, 준비 스크립트의 사전검사/백업/원복을 함께 수정한다. 이번에는 해당 속성 변경을 적용하지 않았고 동일 Apply를 반복하지 않는다. 주소172.29.80.1↔172.29.86.81·로컬2000–2002/기존 시험수치는 유지한다. 현재 스크립트를 그대로 반복 실행하지 않는다.

[보고서](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-system-integration/resume-03/`: `admin-apply-result.json`, `diagnostics-settings/apply-error.json`, `partial-apply-readback.json`, `admin-restore-result.json`, `post-restore-readonly.json`, `execution-closed.json`. V1·기존 M3/M4·actual 원본·FAIL 보존, commit/push/Notion0. DDS 미경유/M4 전체 미완료. 아래 기록은 과거 원문이다.

---

## 2026-10-12 21:20 KST 최신 — M4 재개 준비 / Windows 관리자 취소 반환, actual NOT_RUN

새 재개 지시와 현재 관찰·WER/방화벽 변경·원복 승인을 받았으나, 정식 Windows 관리자 확인 1회가 21:19:25 KST에 “사용자가 작업을 취소했습니다”를 반환했다. 이것은 Windows 반환값이며 사용자가 창을 직접 취소했는지 또는 다른 이유인지는 확인하지 않았다. 같은 창 재요청·우회 없이 이번 실행을 종료한다. **서버0/Client·RPC0/센서·추론·명령 적용0/주행 시도0. 실제 통합은 NOT_RUN이며 자율주행 성능 FAIL이 아니다.**

새 Run ID `m4sr-20261012-stopped-lead-02`. 보류 이후 실행 코드·설정 변화가 없어 기존 핵심76 PASS와 저장RGB2장 실제 추론을 재사용했다. 이번 코드 변경은 `scripts/prepare_m4_diagnostics.ps1`의 명시적 RunId 인자·해당 덤프 경로 분리뿐이며 구문/읽기 Plan PASS. 관리자 실행은 시작되지 않았다. 취소 후 재확인: 앱별 WER 키 없음, 기존 두 규칙의 Active/Persistent 값 유지, 새 덤프/설정영수증/실행 폴더 없음, 관련 프로세스·포트0. **원복 불필요(적용0)를 읽기로 확인했으며 실제 Restore 실행 PASS로 기록하지 않는다.**

[상세 보고](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), 근거 `results/analysis/2026-10-12-m4-system-integration/resume-02/`의 `admin-apply-result.json`, `post-uac-readonly.json`, `execution-closed.json`. 원본 runtime/result가 없으므로 finalize는 미실행. 다음은 사용자 재지시 후 Windows 관리자 확인 완료 가능 여부를 확인하고 같은 단일시험을 재개하는 것이다. 이번 승인파일·관찰 답변을 무인 후속 실행에 재사용하지 않는다. 기존 V1·M3/M4·actual 원본·이전 보류/UAC 기록·FAIL 보존, commit/push/Notion0. DDS 미경유이며 M4 전체 완료 아님.

---

## 2026-10-12 최신 결정 — 사용자 요청으로 실제 실행 보류

사용자가 **“이번에는 실행 보류·현재 결과 저장”**을 선택했다. 관리자 권한 확인창을 다시 열지 않고 CARLA 서버·Client/RPC·주행을 수행하지 않는다. 기존 승인·관찰 준비 답변은 보류 이후의 새 실행에 재사용하지 않는다. 추후 실제 실행은 새 재개 지시와 관찰 준비 확인 이후에 검토한다.

완료된 코드·핵심76 PASS·저장RGB2장 실제 추론 결과를 보존한다. 실제 CARLA 통합/정상 정지는 NOT_RUN이다. 직전 읽기 확인에서 WER/방화벽 변경 없음, 서버·관련포트0이며 이번 답변 이후 설정·코드 변경과 추가 시험도 없다. 아래의 권한창 재요청 대기 문구는 과거 상태다.

---

## 2026-10-12 최신 — M4 실행 경로 구현·실제 저장 RGB 추론 완료 / Windows 관리자 확인 차단

센서→별도 실제 인지 worker→기존 FOLLOW/Behavior/Baseline→독립 안전감독→단일 actuation→평가·정리·World 복원·소유 서버 종료를 코드로 연결했다. 기본 actuation은 비활성이고 새 상위 진입점/같은 session/승인 및 Windows 준비 영수증이 있어야 켜진다. 기존 XOSC/성공 설정은 유지한다. 실제 SR 주행에 DDS는 포함하지 않는다.

- 기존/신규 핵심 **76 PASS/exit0**, 공식 XSD/ActorControl hook PASS(명시적 대역). 실제 SR import와 기본 비실행 Plan PASS. **전체 runtime parser·실제 CARLA 센서/명령 적용/정상 정지 NOT_RUN**.
- 별도 M3 환경에서 기존 D2 RGB2장 실제 RF-DETR 추론·반환2/2 PASS. 원본 frame/time/센서/해시와 좌표 보존, worker exit0. 실제 주행 근거로 해석하지 않는다.
- 사용자에게 요청10km/h, 초기gap10±0.5m, 정상접근≥1m, 목표gap3m/최종GT2.5–4.5m, 최소GT2m중단, 양쪽속도≤.2m/s·1초, lead준비2초/관측창18초와 관찰준비를 **이번 답변으로 확인**했다. 기존 기본20km/h·PI/감속/센서 기준은 유지한다.
- CARLA 전용 WER+기존방화벽2개 제한 및 종료후원복도 승인받았다. 그러나 Windows UAC가 취소를 반환해 **설정 적용0·서버0·Client/RPC0·주행0**. `diagnostics_ready:false`. 동일 권한 확인 창을 다시 열지 사용자 답변을 기다린다. 과거 승인이나 취소를 우회하지 않는다. 읽기 재확인에서 앱별키 없음/기존규칙 그대로/프로세스·포트0 확인.
- 단독 CLI의 준비 게이트 우회, 오래된 결과, 준비중INVALID/STALE 숨김, 종료후 callback 유입을 차단했다. GT는 독립 평가/veto만. 초기정지·준비/예외/안전제동은 정상 FOLLOW 성공이 아니다.

보고서 [M4_SYSTEM_INTEGRATION_2026-10-12.md](docs/M4_SYSTEM_INTEGRATION_2026-10-12.md), 근거 `results/analysis/2026-10-12-m4-system-integration/`. 진입점 `scripts/invoke_m4_scenario_session.ps1`, `scripts/run_m4_scenario.py`; 종료후 `scripts/finalize_m4_scenario.py`로 원본을 바꾸지 않고 판정 병합. 서버최대2/정상주행1 예산은 아직 소비0. 다음은 **취소된 Windows 관리자 확인을 재시도할지 사용자 응답**이며 임의 추가 실행은 하지 않는다.

V1·M3/M4 원본·미커밋 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. 속도제어PAUSED/C1–C3 FAIL/C4 actual 미검증/overshoot OPEN/환경B CLEAR·EXECUTE NOT_READY 유지. 설치·commit/push·Notion0. 아래 기록은 과거 상태이며 소급 수정하지 않는다.

---

## 2026-10-12 최신 — M4 격리 SR 환경·공식 Ego hook 오프라인 연결

**새 WSL Python3.10 환경 준비, 핵심50 PASS/exit0, 공식 controller hook·XSD PASS. 실제 SR runtime parser/센서/추론/주행은 NOT_RUN이며 현재 실제 주행 진입점은 NOT_READY다.**

`/home/USER/.venvs/m4-scenario-runner-0916`에 공식 v0.9.16 요구와 Linux CARLA0.9.16을 격리 설치했다. numpy1.24.4, py-trees0.8.3, xmlschema1.0.18 및 pip check/import PASS. 기존 Windows Python·WSL ROS2·M3 인지 환경 변경 없음. 새 venv 파일합계577,157,888bytes. 공식 SR 소스94ff3b8a 유지.

같은 Town02 정지lead XOSC의 AssignControllerAction→공식 ActorControl→프로젝트 ScenarioController→ScenarioSession/센서 lease→기존 SensorFollowControl/Behavior/Baseline Controller를 연결했다. World/Actor/센서/모델 대역으로 공식 등록·호출·reset을 검사했다. Client/RPC/tick/apply_control0, borrowed Ego 제거0, 소유센서4개 정리. 명령은 applied:false로 계산·기록만 한다. SR은 World/차량/tick을 소유하고 프로젝트는 GNSS/IMU/RGB/Radar만 부착·정리한다.

실제 SensorEgoProvider가 이전·현재 GNSS/IMU의 origin4개를 만드는 것과 기존 bridge의2개 가정이 다른 점을 수정했다. 이전39 PASS를 실제 연결 PASS로 소급하지 않는다. READY 전 가속 차단, GT/INVALID/STALE/중복tick/중복제어 차단과 중간실패 정리를 검증했다. 정지 평가기는 실제 전진·접근, 센서/GT≤.2m/s 연속1초, 충돌/차체/명령/정리 증거를 요구한다. 접근1m·최종GT간격3m는 새 제안이며 승인false가 기본이다. 초기정지/시간종료는 성공이 아니다.

**남은 조건:** M3 numpy2.2.6 인지 스택과 새 SR 환경의 최소 추론 worker 전달(현재 Backend 주입 계약만 구현), 같은 프로세스의 명시적 session 등록 supervisor, 실제 파서·센서 검증, 독립 안전감독/명령적용 및 GT 평가 수집·World 복원 연결. 모델 worker/actuation/복원을 완료한 것으로 읽지 않는다. 원본 RGB 저장과 NO_CATCH_UP wall pacing도 실제 경계에서 확인해야 한다. 단독 CLI는 UNREGISTERED로 차단된다.

다음은 새 시나리오/추가 정책 대신 서버 덤프 준비·보호 검사와 위 잔여 연결을 포함한 **동일 단일 정지lead 실제시험 준비**를 별도 승인 범위로 진행하는 것이다. 준비 게이트와 새 관찰 확인 전 주행 금지. 이번 CARLA/Client/RPC/추론/주행/commit/push/Notion0. V1·기존 M3/M4 미커밋·actual 원본 보존. DDS5사례PASS, 환경B CLEAR/EXECUTE NOT_READY, Radar 인프라실패/검출미평가, 속도제어PAUSED·C1~C3FAIL·C4actual미검증·overshootOPEN 유지.

[구현·검사·남은 실제시험 조건](docs/M4_SCENARIO_HOOK_OFFLINE_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-scenario-hook/`. 아래는 당시 상태를 보존한 과거 기록이다.

---

## 2026-10-12 최신 — M4 ScenarioRunner 최소 오프라인 인터페이스

**신규·관련39검사 PASS/exit0 + 공식 OpenSCENARIO1.0 XSD PASS. 실제 ScenarioRunner/CARLA 실행은 NOT_RUN이다.** 공식 `v0.9.16` 태그/커밋 `94ff3b8af752bad2b9d464ad5105868906aa34c0`을 `results/dependencies/scenario_runner-v0.9.16/`에 분리 확보했다. 해당 이름 브랜치는 없으므로 릴리스 태그로 고정했다. 패키지 설치0. 기존 M3 인지 환경 numpy2.2.6과 SR 요구1.24.4가 달라 격리환경이 필요하며 runtime import 호환성은 미검증이다.

Town02 road12/lane−1, MKZ2020 두 대와 기존90m 경로를 재사용한 `config/scenarios/m4_town02_stationary_lead.xosc`/JSON을 추가했다. 실제 D2 run04 frame5455의 x/y/yaw·범퍼간격9.99727m를 근거로 삼았고, 새 시험은 **처음부터 정지한 lead**라 과거 감속 lead PASS와 다르다.18초 종료는 성공 판정이 아니다.

`adapters/scenario_bridge.py`는 센서 READY EgoEstimate/LeadSelection→기존 SensorFollowControl/Behavior/Baseline Controller→명령 proposal을 구현했다. GT·stale·invalid·누락·비연속tick 실패와 자동재개 차단, 소유센서 정리 계약을 검사했다. World/차량/tick은 SR 단독 소유, 명령 `applied=False`. **이 버전은 --agent와 --openscenario 병용 불가**: external_control 경계를 사용하며 실제 OSC callback/borrowed-Ego 센서 lease/안전감독·복원 연결은 NOT_READY다. 기존 M3 runner와 SR을 동시에 시작하면 안 된다.

공식XSD를 기존 WSL lxml로 검사했으며 Client/World를 요구하는 공식 runtime 파서는 미실행이다. 최초 테스트 모듈명 오류와 Windows/WSL 줄바꿈 검사의 차단은 기록을 남기고 검사 호출만 수정했다. [상세 결과/다음 실제시험 조건](docs/M4_SCENARIO_INTERFACE_OFFLINE_2026-10-12.md), 원본 `results/analysis/2026-10-12-m4-scenario-offline/`.

다음 작업은 별도 지시에 따른 격리 SR 환경 및 센서/OSC hook·안전/정리 연결이다. 이후 서버 정상화·새 실행승인과 관찰준비를 받은 단일 정지lead 시험을 제안한다. 이번 CARLA/Client/RPC/센서생성/추론/주행/설치/commit/push/Notion0. 기존 DDS5사례PASS, M3 환경B 미커밋, Radar 인프라실패/검출미평가, CLEAR/EXECUTE NOT_READY, 속도제어PAUSED·C1~C3FAIL·C4미검증·overshootOPEN 유지. V1과 아래 과거 기록을 보존한다.

---

## 2026-10-12 최신 — M4 Humble 설치 및 실제 DDS 통신 PASS

**실제 통신 계층 검증 완료. M4 전체/CARLA 통합은 미완료다.** 승인된 WSL Ubuntu22.04.5에 공식 ros2-apt-source와 Humble ros-base/rclpy/std_msgs/Fast DDS 및 의존성을 설치했다. 저장소 포함 신규301개·기존4개(libc6/libssl3/libexpat1/libsqlite3-0) 최소 업데이트·삭제0, systemd/udev 변경0. ROS 패키지 다운로드70,911,610bytes+저장소4,538bytes+apt 목록31.7MB(반올림), 패키지 설치 순증309,515,264bytes(dpkg 기준)로 승인 상한 이내. Windows/다른 WSL/쉘 시작 파일 변경0.

**실제 DDS:** 사례마다 독립 프로세스2개·새 session/Controller, 정상24개와 오류 준비8개를 합해 32개 명령이 기존 direct Baseline과 완전 일치했다. 합성 GNSS/IMU→SensorEgoProvider→실제 rclpy/Fast DDS→기존 Behavior/Controller→실제 DDS 결과 수신이다. World38/38·Clock37/37 원문/순서 보존. INVALID·STALE·Clock 누락·Publisher 종료 모두 기대한 정지 판정. 누락 후 정상 자료를 재전송해도 자동 재개하지 않았다. Publisher 종료 사례의 마지막 정상 출력→timeout0.244159699초, 이후 가속0/전제동/invalid·적분0 유지. 단일 실측이며 최대 지연/차량 안전 보장은 아니다.

모든 소유 프로세스10개 exit0, 사후 PID/관련 UDP listener0. 첫 ROS 경로 덮어쓰기 오류는 호출 수정으로 해결하고 원본 보존(재설치0). 첫 출력이 step 전 적분0이라는 사후검사의 잘못된 가정도 새 Baseline 재계산 대조로 바로잡고 최초 실패를 보존했다. 실제 DDS suite는1회,5사례PASS. 기존 Node 관련 오프라인16PASS/exit0.

**코드:** `scripts/check_m4_dds.py` 추가, `ros2_node.py`에 선택적 수신/출력 event_sink 로깅만 연결. 기존 코어/ros2_thin/ros2_contract·M3·기본 Baseline·watchdog 임계값 불변. 실제 actuator 경로 없음, M3 신호/곡률/종점/안전감독의 ROS 통합은 아직 미완료다.

**다음:** 별도 지시로 ScenarioRunner/OpenSCENARIO 최소 실행 구조 확인→CARLA 비의존 코어/시나리오 인터페이스→서버 안정성 확보와 별도 승인 실제 통합→환경A/B 잔여 기능. 이번 추가 기능/실험은 하지 않는다. CARLA 서버/Client/RPC·Radar·주행0, commit/push/Notion0. V1·기존 미커밋·actual 원본 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. 속도제어PAUSED/C1~C3FAIL/C4actual미검증/overshootOPEN, 최종A/B·35km/h·90% 유지.

[실제 설치·DDS 결과](docs/M4_ROS2_DDS_ACTUAL_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-dds-actual/`. 아래는 과거 시점의 대기/NOT_RUN 기록이며 삭제하거나 소급 수정하지 않는다.

---

## 2026-10-12 최신 — M4 Humble 환경 점검 완료 / 설치 승인 대기

실제 WSL Ubuntu22.04.5 LTS·amd64·Python3.10.12를 확인했다. /opt/ros·ros2·rclpy·설치 ROS 패키지와 ROS apt 저장소는 없다. Ubuntu universe 및 UTF-8는 이미 준비돼 있고 dpkg audit/hold 이상은 없었다. systemd/udev 설치3.17과 캐시 후보3.22 차이는 설치 전 모의 의존성 검사 대상으로 남긴다. WSL 저장 위치 D:/WSL/Ubuntu-22.04, 호스트 D: 여유 약181.6GiB.

**호환성:** 동일 핵심30개를 WSL Python3.10에서 새로 실행해 30PASS/FAIL·ERROR·SKIP0/exit0. ROS/DDS 실제 시험은 NOT_RUN이며 이전 오프라인 코드를 실제 통신 PASS로 승격하지 않는다. 소스·테스트 변경0.

**다음은 사용자 설치 승인이다.** WSL 안의 공식 ros2-apt-source 등록, apt 목록 갱신, ros-humble-ros-base/rclpy/std_msgs/Fast DDS 및 필수 의존성 설치·최소 버전 정합 업데이트를 요청한다. 모의 계산에서 삭제·무관한 변경·대규모 충돌이면 중단한다. 다운로드1GiB/추가설치3GiB는 제안 상한이며 정확한 크기는 승인 후 메타데이터 확인 때 산정한다. 전체 upgrade/Desktop/Windows 변경은 하지 않는다.

승인되면 같은 작업에서 두 독립 프로세스의 정상20개 이상·INVALID/STALE/누락·publisher 종료·timeout·자동 재개 방지를 실제 rclpy/DDS로 확인한다. 기존 monotonic watchdog과 simulation freshness를 구분하고 실제 actuator는 연결하지 않는다. 이번 sudo/설치/저장소 등록/apt update/CARLA·DDS 실행0, commit/push/Notion0. V1·기존 M3/M4·과거 결과 보존. 설치 문제 반복 시 OPEN으로 남기고 다음 CARLA 비의존 ScenarioRunner 인터페이스 작업을 제안한다.

[설치 승인 범위와 DDS 시험 계획](docs/M4_ROS2_ENVIRONMENT_PLAN_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-ros2-environment/`. 아래는 과거 기록이며 새 설치 승인으로 재사용하지 않는다.

---

## 2026-10-12 최신 — M4 ROS2 Thin Wrapper 최소 구현 / 실제 ROS 실행 대기

**우선순위 전환:** CARLA 장애는 덤프 수집 준비로 한정하고 M4 통신 계층을 구현했다. Windows 작업 Python과 WSL Ubuntu22.04에서 사용 가능한 ROS2를 찾지 못했다. 설치·레지스트리 변경·CARLA 서버/Client/RPC는 수행하지 않았다.

`ros2_contract.py`의 엄격한 변환, `adapters/ros2_thin.py`의 frame/time 결합·통신 소실 정지, `adapters/ros2_node.py`의 선택적 publish/subscribe 노드를 추가했다. EgoState를 기존 WorldState 관측·경로와 함께 전달하고 기존 decide/Baseline Controller.step을 호출한다. GT·기본 MOCK 거부, synthetic 세션 분리, 오류는 invalid/full brake와 원인을 유지하며 자동 재개하지 않는다. 관측 부재를 CLEAR로 채우지 않는다.

**검증:** 신규16+기존 Behavior11+Controller 핵심3=30 PASS, FAIL/ERROR/SKIP0, exit0. 합성 GNSS/IMU→기존 SensorEgoProvider→메시지 변환→기존 코어 출력과 Node callback/publish 대역 연결 확인. 실제 ROS2/DDS 왕복 NOT_RUN, CARLA–ROS2 통합 NOT_RUN, M4 전체 미완료다. M3 신호 GREEN2·안전감독·곡률/종점 cap은 이 최소 Node에 이식하지 않았으며 실제 차량 적용 경로는 열지 않았다. 이후 연결 시 기존 감독/속도제약과 수신측 watchdog을 유지해야 한다.

**CARLA:** 호출스택용 앱별 WER LocalDumps 설정안을 작성했다. ProcDump는 확인한 경로에 없고 WER 적용도 별도 권한 승인 전이다. 수집 설정/덤프 획득 NOT_RUN, 추가 PID 역할/충돌 유발 원인 UNKNOWN 및 보호 차단 유지. Radar 실패로 해석하지 않는다.

**다음 우선순위:** ROS2 최소 환경 범위 승인·준비 → CARLA 없는 실제 합성 메시지 왕복/오류 정지 → ScenarioRunner/OpenSCENARIO 연결 준비. 서버 수집 준비 정상화 후 별도 승인 정지 Radar, 실제 관측/안전 근거 이후 환경 B 차선변경. 이번 작업은 여기서 종료하며 추가 설치·실험을 시작하지 않는다.

[M4 구현·검증·재개 절차](docs/M4_ROS2_THIN_WRAPPER_2026-10-12.md), [덤프 수집 준비](docs/CARLA_CRASH_CAPTURE_PREPARATION_2026-10-12.md). 근거 `results/analysis/2026-10-12-m4-ros2-thin-wrapper/`. V1 원문·기존 미커밋 M3·actual 원본 보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, commit/push/Notion0. 속도제어 PAUSED/C1~C3 FAIL/C4 actual 미검증/overshootOPEN, A/B·35km/h·90% 목표 불변. 아래는 이전 시점 기록이며 과거 승인을 재사용하지 않는다.

---

## 2026-10-12 최신 — 환경 B 서버 종료 진단 / 재실행 보류

**추가PID12804 역할미확정,서버PID12884의fatal app exit확인,근본원인UNKNOWN.** Windows Application Error1000/WER1001에서같은서버PID·생성시각·경로/Report ID,오류모듈ucrtbase.dll10.0.26100.9444/offset0xa527e,예외c0000409·데이터7을확인했다. 코드7은FAST_FAIL_FATAL_APP_EXIT분류와일치하지만호출스택이없어유발CARLA함수·GPU/메모리/네트워크원인은미확정이다. WER Report.wer는확보,이벤트의임시덤프/메타데이터는조회시없었다.

추가PID는부모12884/생성16:51:41.082만확인,경로null/명령줄미기록. 정상자식오탐으로확인되지않아기존UNEXPECTED_RELATED_PROCESS차단유지. 원서버Application Error기록16:51:41.162는차단관찰16:51:41.600보다앞선다. observer는종료를호출하지않으므로검사가서버를죽였다는근거없음. 비로컬TCP소유PID12884/연결1건은확인됐으나원인·위협여부미확정.

최근정상3세션과executable경로/작업폴더/서버인자(실행별로그경로제외)동일. Launcher/준비도구도실패당시동일. 별도Unreal.log부재는정상세션에도있었음. 이번은observer의CARLA명령줄·null조회상태기록만추가,판정/차단조건불변. 관련기존66+신규2=**68PASS,exit0**,저장실패6표본차단재현.

**정지Radar 즉시재개NOT_READY.** 예외직전로그/호출스택확보방법·접속범위와새실행범위를먼저확정해야한다. 기존승인은종료됐고새승인/관찰준비/Run ID/manifest필수. 기존4장면위치·Radar배치·판정기준불변. 이번서버/Client/RPC/Actor/주행0,방화벽/드라이버/전역변경0,commit/push/Notion0.

[진단과다음실행조건](docs/M3_LANE_SERVER_DIAGNOSIS_2026-10-12.md). 근거 `results/analysis/2026-10-12-lane-server-diagnosis/`. V1·과거actual·미커밋보존,HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. Baseline/속도제어PAUSED/C1~C3FAIL/C4미검증/overshootOPEN유지. 아래는과거기록이다.

---

## 2026-10-12 최신 — 환경 B 정지 Radar actual 시도 / 준비 중 서버 비정상 종료

**BLOCKED_PRECHECK(인프라 실패), Radar 관측 NOT_RUN.** 이번 사용자 준비 답변 후 서버1회 시작(PID12884,16:49:58 KST), 약103초 관찰에 추가 동명 프로세스PID12804가 나타나 `UNEXPECTED_RELATED_PROCESS` 차단. 서버는16:51:45경 exit−1073740791(0xC0000409), supervisor/preparation exit1로 종료됐다. 추가프로세스의역할·비로컬TCP연결1건과종료의인과관계는미확정이다.

우리Client/RPC·Town06전환·Runner·Actor/Radar생성·주행·차선변경0, 재시작0. A빈공간/B전방/C측면/D후방모두NOT_RUN, 수신률N/A, RISK/UNKNOWN/검출판정NOT_EVALUATED. 센서실패나성공으로판정하지않는다. 화면Show단계도도달하지않았다.

사후관련프로세스0/포트0, Actor미생성으로cleanup/World복원NOT_EXERCISED. **포트해제확인과정상서버종료는별개이며정상종료PASS아니다.** 원본로그·실패보존,226개실행소스hash변경0. 기존핵심오프라인29PASS/과거PIhash검사1FAIL도보존한다.

**다음:** 저장된시작·OS·종료근거의좁은진단과로컬접속범위/서버안정성확인계획. 이번에는추가실행·네트워크설정변경없이종료. 새정지관측은별도승인대상이고실제차선변경/CLEAR허용은NOT_READY유지.

[실제 시도 결과 및 준비 기록](docs/M3_LANE_RADAR_STATIC_ACTUAL_2026-10-12.md), 근거 `results/m3/m3lane-20261012-radar-static-01-checks/final-assessment.json`. V1/과거actual/기존미커밋보존,HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce,commit/push/Notion0. 속도제어PAUSED,C1~C3성능FAIL,C4actual미검증,overshootOPEN. 아래는과거시점기록이다.

---

## 2026-10-12 최신 — 환경 B 실제 Radar 정지 관측시험 준비 / 이번 관찰 준비 답변 대기

**PREPARED, actual NOT_RUN.** 사용자가 정지관측1세션을 승인했고, 새 화면 관찰 준비 답변 이후에만 서버 시작하도록 조건을 정했다. 이번 답변은 아직 확인되지 않아 서버/Client/RPC/주행/차선변경0이다. 과거 준비 답변을 재사용하지 않았다.

한 Ego/full brake와 Radar2개를 유지하고 A빈공간→B전방s80→C측면s60→D후방s40 표적을 하나씩 관측하는 얇은 실행 진입점·소유 표적 Adapter를 추가했다. 장면당 준비20+관측60frame, 총320frame; GT는 독립평가·정지감독 전용이다. 기존 session/launcher/창표시/cleanup을 별도 정지 scope로 재사용하며 서버/Runner각1회 한도다. CLEAR와 실제 차선변경 허용은 계속NOT_READY.

핵심최종29 PASS/exit0. 기존session 포함 초기47검사는46PASS/1FAIL/exit1: 실패는10/11 과거PI소스hash와 현재4파일의불일치이며 이번시작대비4파일변경0을확인했다. 원검사·FAIL보존, 전체PASS로표현하지않는다. 실제data/수신률/FRONT·SIDE·REAR검출/정리·서버종료는모두NOT_RUN.

예정Run `m3lane-20261012-radar-static-01`, checks에226실행파일manifest·UserReady=false 준비서식 저장. 실제시작예산0, raw/server미생성. **다음은이번관찰준비답변→기존사전검사→정지1세션→정리/서버종료확인**이다. 새주행·반복시험·튜닝은하지않는다.

상세: [정지시험 준비·검사·남은 조건](docs/M3_LANE_RADAR_STATIC_ACTUAL_2026-10-12.md). V1/과거actual/기존미커밋보존, HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce. commit/push/Notion0, 속도제어PAUSED·C1~C3 FAIL·C4 actual미검증·overshootOPEN 유지. 아래는과거시점기록이다.

---

## 2026-10-12 최신 — 환경 B 센서 위험 관측·Adapter 오프라인 연결

**구현 완료 범위:** 실제 CARLA Radar 측정 형식의 callback→수집→관측 생성→차선변경 차단→기존 Behavior/Baseline Controller 연결. 합성/대역 검증 **80 PASS, FAIL/ERROR/SKIP0, exit0**. 신규12+기존 차선변경12+직접 관련56. 실제 센서 생성/수신·CARLA 서버/Client/RPC/주행은 NOT_RUN이다.

- Town06 road40/lane−3→−4는 **차량 기준 오른쪽3.5m**다. 기존 전방30° Radar 및 과거 좌측−45° 배치로 측후방을 충족하지 못한다. 새 설정은 오른쪽 차체 밖(0,1.018360,.8)m에 yaw+45°/+135°, 수평120°/수직10°/range60m Radar2개. 기존 정적 차체 설정 사용, 이번 실제 재측정/센서 설치 없음. 초기27개 점의 명목 시야는27/27이나 실제 가시성·점밀도·가림 보증이 아니다.
- `lane_change_sensors.py`가 raw sensor identity/frame/time·고정 mount·동일 frame 센서 EgoState·age를 보존하고 FRONT/SIDE/REAR의 목표차선 반사체 위험을 생성한다. source/ID/시간/FOV 위반은INVALID, age>.1초는STALE, 빈 검출/누락/가림/다른차선/불명확함은UNKNOWN. 반사체를 차량으로 확정하지 않으며 **CLEAR는 생성하지 않는다**.
- 원시 radial velocity를 차선방향 속도로 바꾸지 않는다. 차량 `longitudinal_relative_speed_mps`/`ttc_s`는None. 3개 연속 단일반사점의 변화율·점 도달시간은 불확실한 진단값으로 별도 기록하고 위험/허용 판단에는 사용하지 않는다. 후방 반사체 자체가 RISK이므로 속도 추정이 없어도 차단한다.
- `LaneChangeSensorAdapter`는 기존 M2ControlAdapter의 GNSS/IMU·단일tick·cleanup을 재사용한다. 실제 구성은 RISK_ONLY_COLLECTION, MOCK 입력 거부, full brake 전용이다. 기존 `assess_safety`에 SENSOR_RISK_ONLY 차단 연결만 추가했으며 실제 CLEAR/EXECUTE 허용은 계속 **NOT_READY**다. 이동 중 위험의 경로방향 유지 제동은 보존했고 실제 안전성은 미검증이다.
- 첫 검사 fixture의 .15 vs3*.05 시각 차이로1FAIL, import된 기존 테스트12개 중복 수집이 있었다. fixture/수집만 수정, freshness 완화 없음. 초기 로그와 수정 결과 모두 보존했다.

**다음:** 별도 승인 후 ego road40/lane−3/s60 정지 상태에서 센서 수신→lane−4 앞s80/옆s60/뒤s40 표적을 각각 관측한다. 빈 공간UNKNOWN, 지정 표적RISK, 누락/가림차단을 먼저 확인한다. 후방 접근의 차량속도/TTC와 자유공간·이동 중 전체시야는 추가 근거가 필요하다. 정지 수집용 설정/Adapter API는 준비됐지만 session/launcher에 연결하는 얇은 실행 진입점과 실제 종료 검증이 남아 있다. 센서 검증만으로10km/h 차선변경을 허용하지 않는다.

기존 경로·설정·Baseline/신호/Urban/종점 소스·V1·실제 원본과 미커밋 작업 보존. HEAD1a41596742b8e3f911b3768eb3d0894581fc3fce, 이번commit/push/Notion수정 없음. 속도제어PAUSED, C1~C3 actualFAIL/C4 actualNOT_VERIFIED, overshoot/anti-windupOPEN, 최종A/B·35km/h·90% 목표 유지.

상세: [센서 관측 및 Adapter 구현·검증·정지 시험계획](docs/M3_LANE_SENSOR_ADAPTER_OFFLINE_2026-10-12.md). 근거 `results/analysis/2026-10-12-lane-sensors-offline/`. 아래는 과거 시점 기록이며 실행 승인으로 재사용하지 않는다.

---

## 2026-10-12 최신 — M3 체크포인트 저장 완료 / 환경 B 첫 오프라인 구현

**저장 완료:** 코드 `e99788835ff2b39ba2391293acfcf555d6285eb7`, 문서 `3fab800880613b4078c5a4f3629f2e76c90996cc`, V1 바이트 보존 보완 `1a41596742b8e3f911b3768eb3d0894581fc3fce`. 기존 GitHub main에 일반 push 완료, 실제 원격 main과 마지막 HEAD 일치 확인. Notion 기존 프로젝트 루트·목표·다음 단계 3페이지 최신화 및 재조회 확인. raw/영상/weights/환경/임시물과 무관한 이력은 로컬 보존이며 GitHub 백업 범위가 아니다. V1 519340bytes/SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94` 유지, 최종 Git blob도 원문 동일.

**환경 B 새 작업:** Town06 road40 / section0 / lane−3→−4, 같은 방향 점선 허용 구간 s40→170m. 5차 연결 경로(횡이동70→120, 안정화120→145), 초기 목표10km/h. Route·Behavior·Baseline Controller와 SensorEgoProvider 출력 계약을 재사용했다. 로컬 OpenDRIVE/Map 대조10점 통과, 좌표 최대오차0.000016002m. 새 기능12+기존 관련50=62 오프라인 PASS/exit0. 기본 임시폴더27ERROR는 원본 보존 후 프로젝트 내부 경로에서 동일 검사를 통과했다. 기하/합성 입력 결과이며 실제 폐루프 주행 성공이 아니다.

**아직 NOT_READY:** 목표차선 앞/옆/뒤의 검증된 센서 여유 판정 producer가 없어 실제 차선변경은 기본 차단된다. 명시적 MOCK 안전 입력만 오프라인 실행 허용. UNKNOWN/INVALID/STALE/위험은 차단하고 이동 중 위험은 경로 방향을 유지하며 제동·중단한다. 자동 복귀 없음. 현재 COMPLETE는 차선 안정화이며 실제 종점/cleanup 성공을 뜻하지 않는다. actual Adapter·센서 범위/가림·접근속도/시간범위·실제 추종과 긴급제동 검증이 다음 최소 작업이다.

**속도제어 PAUSED 유지:** C1/C2/C3 actual 성능 FAIL, C4 offline 완료·actual NOT_VERIFIED, overshoot 및 anti-windup OPEN, 기본 Baseline. M0/M1/M2 정의된 범위 완료, M3 부분 완료, M4/M5 미완료. 기존 Urban/Endpoint actual PASS 보존. 최종 환경A/B·35km/h·정상 IN_ODD90% 목표 유지.

새 다차선 코드와 이 최종 기록은 위 체크포인트 이후 **미커밋 작업으로 분리**했다. 이번 서버·Client·RPC·실제 주행·센서 배치·튜닝은 실행하지 않았다. 다음 실제 실행은 별도 승인과 센서/Adapter 선행조건 확인 뒤 계획한다.

상세: [다차선 구현·계약·검증·다음 계획](docs/M3_LANE_CHANGE_OFFLINE_2026-10-12.md), [저장 체크포인트](docs/M3_CHECKPOINT_2026-10-12.md). 아래는 과거 시점 기록이며 실행 승인으로 재사용하지 않는다.

---

## 2026-10-12 최신 — 속도제어 보류 / 환경 B 개발로 우선순위 전환

사용자 결정: C4 actual 비교와 추가 속도제어 개발은 **PAUSED**, 완료가 아니다. C1/C2/C3 실제 성능FAIL, C4 오프라인92PASS·actual NOT_VERIFIED, overshoot OPEN, 기본Baseline 유지. 최종35km/h·대표환경A/B·정상IN_ODD 성공률90% 목표 유지. M0/M1/M2는 정의된 범위 완료, M3부분완료, M4 ROS2/ScenarioRunner·M5반복평가 미완료다.

기존 Urban ego-only 신호/회전 및10/10 Endpoint 실제PASS를 보존한다. 다음은 **환경B 인접 같은방향 차선변경 경로·측후방 관측 유효성 기반 허용/거부의 최소 오프라인 구현**이다. 측후방 관측 미구현이면 NOT_READY로 actual 차선변경을 차단한다. 이번CARLA 서버/Client/RPC/실제주행·센서실배치·튜닝은 승인되지 않았다.

코드 체크포인트 `e99788835ff2b39ba2391293acfcf555d6285eb7`: 관련56개 소스/설정/테스트 선별커밋. HEAD 아카이브와 선별파일로 만든 별도 복원 작업사본에서 핵심62PASS/exit0, 커밋 내용과 검사사본 일치 확인. C4를 정식 성능PASS로 승격하지 않았다. 경량근거 `docs/checkpoints/M3_CHECKPOINT_2026-10-12.json`. GitHub main 사전조회는 기존HEAD8f9914a와일치했으며 아래 문서커밋 후 정상push 결과를 별도 기록한다. raw/영상/모델/환경/임시물은 로컬보존이며GitHub백업범위가 아니다. 새다차선코드는 이체크포인트와분리한다.

아래는 이전시점의계획·상태이며C4 actual 실행승인으로재사용하지않는다.

---

## 2026-10-12 최신 — Candidate 4 출력 감쇠 구현·오프라인 검증 완료

**M3 부분 완료. Candidate4 `near_target_rise_throttle`는 명시적 출력 정책으로 구현·오프라인 PASS, actual NOT_RUN/성능 NOT_VERIFIED. 기본 Baseline과 C1/C2/C3 실제 성능 FAIL 유지.**

- Baseline 적분/P/I 이후 T=T0×(1−w), brake 그대로. q=clip(1−e/.5,0,1), g=q²(3−2q), r=max(필터 상승률,0), w=.5×g×r/(r+2). timestamp 기반 필터τ=.1초. 초기 계수 한 세트이며 감쇠는 최대50%, 목표에서 먼 구간0. 기존 적분정책과 조합하지 않음.
- 신규10+관련82=92 PASS, FAIL/ERROR/SKIP0, exit0. 저장6개 주행의3,339명령/stamp/기존 내부상태와 metrics 정확 재현. 실제 Runner 생성/step/기록/평가 및 session 게이트는 합성 입력·프로세스 대역으로만 확인.
- C3 입력 고정 재계산:4.50초 Baseline throttle .462183→C4 .404793(원본C3 .442325);8.50초 Baseline .055438→C4 .039175. 원본C3는 brake .046707이므로 정책간 적분 차이를 구분해야 한다. C4 brake는 동일 입력 Baseline과559행 모두 동일. 새 차량 궤적/최고속도/도달/MAE 예측 아님.
- **미해결 위험:** 감쇠 후 출력은 기존 anti-windup에 반영되지 않는다. 감쇠 중 적분 증가19행/15초와 합성 장기 입력I상한2 도달 확인. 수치 경계·기존 저장 계약은 유지했으나 실제 효과 상쇄·회복 후 초과 위험은 미검증. 새로운 적분 정책·Kp/Ki 수정 없음.
- 초기 잡음 테스트의 큰 속도 점프 혼입1FAIL은 입력 분리로 수정. 이후 기존 테스트 cp949 디코딩10ERROR는 실행 프로세스 `-X utf8`로 동일92개 재검사 통과. 과거 로그·오류·기준을 보존했고 테스트 제외/전역설정 변경 없음.
- 다음: 새 승인·관찰 준비 후 기존 도구로20km/h 새Baseline1회→게이트→C4 1회. 설정/Runner/평가 연결 준비됐으나 실제 승인 미부여. 최고≤21·초과≤1초·도달≤5초·추종8개/진동/안전/종점 기준 유지. 최종35 목표,25→30→35 미검증.

상세: [Candidate4 구현·검증·실행 준비](docs/M3_PI_CANDIDATE4_OFFLINE_2026-10-12.md), 근거 `results/analysis/2026-10-12-pi-candidate4-offline/`. V1 원문·아래 V2 과거 기록·기존 미커밋/actual 원본 보존. HEAD8f9914a86d1f831563b457260b7f434609dbcb03,원격main NOT_VERIFIED. CARLA 서버/Client/RPC·튜닝·추가구현·commit/push 없이 이번 작업 종료. 아래는 이전 시점 기록이다.

---

## 2026-10-12 최신 — PI 이득·출력·차량 응답 통합 진단 완료 / 오늘 작업 종료

**M3 부분 완료, Baseline 기본값 및 C1/C2/C3 실제 성능 FAIL 유지. 이번은 저장 로그 분석만 수행했으며 Candidate4 구현·이득/설정/평가기준 변경·CARLA 서버/Client/RPC·추가 실험·튜닝·commit/push 없음.**

- 3개 비교 쌍의6개 주행을 첫 정상 throttle simulation time으로 정렬. 3,339개 명령/stamp와 C2/C3 기록 trace 정확 재현. 분석 정합성 확인이며 새 actual PASS가 아니다.
- C3 첫GT20 도달4.50초: 센서19.122803/GT20.015473km/h, P+.134016+I항.308309=throttle.442325. I상태1.712827, 다음50ms GT가속+5.936889m/s². 8.50초 최고21.954086에서 I1.363088, P−.292063+I항.245356=brake.046707; 이 명령은 최고속도 관측 뒤 적용된다.
- Baseline은15초 brake0인데도 반복 진동한다. 도달 후 출력포화는모두0이며 출력0경계는 코드상 연속. 양의 적분잔량·관측의 구간 평균 성격·비균일한 차량응답을 함께 고려해야 한다. 변속/엔진 상태의 실제 원인과 순수 지연시간은 미확정.
- **다음 개선 방향 하나: 센서 상승률에 따른 제한된 양의 출력 감쇠.** PI 계산 후 throttle을 직접·일시적으로 줄이고 적분은 보존하는 최소 설계다. 아직 구현/계수선정/성능검증 전. 초기 먼 구간·감속 회복에서는 부드럽게 해제하고, 적분 제한과의 정합성·잡음·도달지연 부작용을 확인해야 한다. 관측 전 급가속은 예측하지 못하므로21상한 개선도 가설이다.
- 다음 승인 시 위 방향의 최소 오프라인 구현→별도 승인 후 기존20km/h 기준 그대로 새 비교시험. 또 다른 적분정책을 자동 추가하지 않는다. 최종35km/h 목표 유지,25→30→35 확장은 미검증/보류.

상세: [통합 진단 및 한 가지 개선안](docs/M3_PI_INTEGRATED_RESPONSE_DIAGNOSIS_2026-10-12.md), 근거 `results/analysis/2026-10-12-pi-integrated-response/`. V1 원문·과거 실행원본·기존 미커밋 변경 보존. HEAD8f9914a86d1f831563b457260b7f434609dbcb03, 원격main NOT_VERIFIED. **오늘은 이 보고서와 상태 저장으로 종료하며 추가 구현·실행 없음.** 아래는 이전 시점의 기록이다.

---

## 2026-10-12 최신 — Candidate 3 실제 비교 완료 / 성능 FAIL

**M3 부분 완료 유지. 새 Baseline1회→게이트PASS→새C3 1회: 비교 유효성PASS, 두주행 기능·안전·종점·정리PASS, C3제어성능FAIL.** Run ID `m3pi-20261012-candidate3-baseline-01` / `m3pi-20261012-candidate3-candidate-01`, 서버2회·재시도0·실행중코드/계수/기준수정0.

- 시간창GT최고22.165569→21.954086km/h,센서22.120976→21.933110:21상한FAIL. GT초과3.50→3.05초:1초FAIL. GT도달4.50→4.50초(센서4.55):5초PASS.
- 추종8개모두악화. 시간창GT MAE/RMSE1.454916/1.554276→1.632211/1.753673km/h,후기창도악화. 직접가속/제동0→8회(1초최대2로해당기준PASS),센서경계통과13→12회(≤2 FAIL),불필요제동0.
- 첫억제1.40초·센서18.454836km/h,w=.054456. 첫GT초과4.50초I1.712827/throttle.442325,센서초과4.55초I1.590135/throttle.142454. GT최고8.50초I1.363088/brake.046707. 도달후미달7.00→7.45초,1초정착미확인.
- collision/INVALID/ABORT/SAFETY_STOP0,종점거리약.248262/.249044m·양속도0·21관측1초이상정지,cleanup·복원·Runner/서버exit0·포트해제PASS. 새실제명령549+559=1108개정확재현(C3 trace실제기록,Baseline I재구성). 과거82오프라인PASS/1682재현과별도결과다.
- **다음결정: 적분정책추가중단, PI이득·출력변환·차량동역학응답종합분석으로전환.** 새Candidate4·튜닝·추가실행없음. C3미채택,기본Baseline,과거C1/C2 FAIL유지.25→30→35확장보류·미검증. 이번승인실행은완료됐고다음실행은새승인필요.

상세: [실제 비교 결과](docs/M3_PI_CANDIDATE3_ACTUAL_2026-10-12.md), `results/m3/m3pi-20261012-candidate3-pair-01-checks/comparison.json` 및final-assessment/preservation-after.json. V1원문·기존미커밋·과거원본보존,316소스/설정/테스트불변,HEAD8f9914a86d1f831563b457260b7f434609dbcb03유지,원격main NOT_VERIFIED,commit/push없음. 아래는이전시점기록이다.

---

## 2026-10-12 최신 — Candidate 3 최소 구현·핵심 오프라인 검증 완료

**현재 M3 부분 완료. Candidate 3 `near_target_approach_rise`는 구현·오프라인 PASS, actual NOT_RUN/성능 NOT_VERIFIED. 기본정책은 Baseline이며 C1/C2 과거 실제 성능 FAIL을 유지한다.**

- C2 초기5초 양의 유입 억제 .308173m, 잔량/trial 감소 .378197m. 고정 입력에서 먼 구간 억제만 제거하면 명령 차이 적분 +.152517초이며 전체 억제 제거 차이의65.53%다. 실제 도달 지연의 인과 비율은 아니다. GT 차분도 초기 높은 상승률을 보였다.
- C3는 `q=clip(1-e/delta,0,1)`, `g=q*q*(3-2*q)`, `w3=g*w2`. 기존 δ=.5m/s/Tp=.2s/τa=.1s/τI=.75s 유지, 추가 상태·튜닝계수 없음. 20목표에서18.2 이하 억제0,18.2~20 연속 활성화. 초기 회복을 돕는 대신 최고속도 초과를 악화시킬 위험도 남는다.
- Controller·직선 plan/후보 평가 식별·session candidate3 선택 연결, 별도 `config/m3_pi_straight_candidate3.json`. Kp/Ki·안전·신호·센서·종료·평가기준과 기존3정책 보존.
- 핵심82 PASS(신규8+관련74), FAIL/ERROR/SKIP0, exit0. 최초 신규 session 테스트대역 파일 누락으로1FAIL 후 대역을 보완했으며 원본로그 보존. 실제 CARLA 실행 없음.
- 새 Baseline549+C2563=1112명령 우선 재현, C1570 포함 총1682개 명령·timestamp·I·trace 정확 일치. 원본metric3개와 최신comparison도 동일. 저장 입력 C3 명령 재계산은 실제 성능 예측이 아니다.
- 다음: 새 승인 후 fresh Baseline1회와 조건부C3 1회의20km/h 비교. 21상한/1초초과/5초도달/8추종/진동/안전 기준 유지. 결과가 같은 문제를 보이면 적분 변형 반복보다 PI이득·출력변환·차량응답을 함께 검토한다.25→30→35는 미검증, 단계별 기준·승인 필요.

상세: [집중 분석·구현·검증 및 다음 실행계획](docs/M3_PI_CANDIDATE3_OFFLINE_2026-10-12.md). 근거 `results/analysis/2026-10-12-pi-candidate3-offline/`. V1 원문, 기존 미커밋 내용·과거 실제 원본 보존. HEAD8f9914a86d1f831563b457260b7f434609dbcb03, 원격main NOT_VERIFIED, commit/push 없음. 아래는 이전 시점 기록이다.

---

# CHATGPT HANDOFF V2 — 최신 활성 인계

## 최신 결과 — 2026-10-12 기록 / 2026-10-11 Candidate 2 actual

**현재 M3 부분 완료. 새 Baseline 1회 + Candidate 2 1회 실제 비교 완료: 비교 유효성 PASS, 두 주행 기능·안전·종점·정리 PASS, Candidate 2 제어성능 FAIL.**

- Run ID: `m3pi-20261011-candidate2-baseline-01` / `m3pi-20261011-candidate2-candidate-01`. 각 새 세션, 서버 총2회, 재시도0. 사용자 이번 관찰 준비 답변을 확인해 실행했으며 과거 승인을 재사용하지 않았다.
- 시간창0~15초 GT 최고22.165569→21.736745km/h, 센서22.120976→21.691411km/h:21상한 FAIL. GT 초과3.50→1.00초는 Candidate 2 PASS(원값1.0000000149초, 기존1e-6초 허용오차).
- GT 도달4.50→7.15초, 센서4.50→7.20초:5초 기준 FAIL. GT 추종 MAE/RMSE1.454916/1.554276→1.478942/1.596559km/h. 거리·시간×센서·GT×MAE·RMSE 총8비교 모두 악화. 후기10~15초 오차도 악화.
- 첫 억제1.15초/센서14.11km/h. 목표 통과 순간 적분0 초기화는 없지만 조기 억제·도달 지연과 잔량·재가속이 공존. 원인 기여는 가설이며 개별 인과 입증 아님. 시간창 직접전환0→4회(1초 최대2, 해당기준 PASS), 센서경계통과13→4회(≤2 FAIL), 연속1초 정착 미확인.
- collision/INVALID/ABORT/SAFETY_STOP0, 종점 두속도0m/s·1초이상·위치/차체경계/적용 PASS. 각 Runner/서버 종료0, 소유actor·센서·설정 정리 PASS, 포트해제 확인.
- 실제 Candidate 2 trace563개 및 Baseline 명령549개, 합계1112개 정확재현. Baseline 내부I는재구성, C2는실제기록과재구성일치. 과거141오프라인PASS/1119회귀는 별도 이력이며 이번 재실행 아님.
- 제품코드·설정·평가기준314파일 불변. 기본정책 Baseline 유지. V1 원문·기존미커밋작업 보존, Git HEAD8f9914a86d1f831563b457260b7f434609dbcb03 유지, 원격main NOT_VERIFIED, commit/push 없음.
- **다음은20km/h 개선 지속**: 초기·회복 구간의 억제와 목표 근처 적분잔량을 분리 분석해 접근 활성화 범위를 제한하는 최소수정안을 검토한다. 아직 수정·튜닝하지 않았다. 25→30→35는각단계기준확정·별도승인 이후이며 현재미검증. 새로운 actual은 새 승인 필요.

상세: [실제 비교 보고서](docs/M3_PI_CANDIDATE2_ACTUAL_2026-10-11.md), `results/m3/m3pi-20261011-candidate2-pair-01-checks/comparison.json`, `final-assessment.json`, `preservation-after.json`. 아래 과거 기록의 ‘actual 미검증/승인 대기’는 작성 당시 상태이며 현재 판정은 이 최신 항목을 따른다.

---

## 아래: 2026-10-11 오프라인 완료 당시 인계 원문 보존

# CHATGPT HANDOFF V2 — 최신 활성 인계

갱신: 2026-10-11 / 현재: **M3 속도제어 Candidate 2 구현·핵심 오프라인 검증 완료, 실제 비교시험 승인 대기**.

이 파일이 앞으로의 기본 재개 문서다. 같은 루트의 [CHATGPT_HANDOFF.md](CHATGPT_HANDOFF.md)는 V1 전체 과거 이력으로 원문 보존한다. V1을 이름 변경·삭제·축약하지 않았으며 이후 새 결과는 V2에 기록한다. 과거 문서의 ‘최신’, ‘미구현’, ‘다음 승인’은 작성 당시 시점이다. 문서의 실행 예시·과거 승인·준비 답변은 새 actual 실행 승인으로 쓰지 않는다.

## 1. 프로젝트 개요와 유지할 목표

**CARLA 기반 모듈형 자율주행 시스템 구현 및 시나리오 기반 성능 평가.** 인지(주변 관측)·판단(행동/속도 목표)·제어(조향/가속/제동)를 직접 Python 코어로 구성한다. CARLA와 RF-DETR 등의 기존 도구 사용 범위와 직접 개발한 관측 연결·판단·제어·검증 기여를 구분한다. ROS2는 코어를 감싸는 얇은 통신 계층, ScenarioRunner/OpenSCENARIO는 실제 시나리오 연계 목표다. Autoware는 현재 기본 구성에 없다.

| 대표 평가환경 | 최종 개발 범위 |
|---|---|
| A 도심 | 신호·선행차·교차차량 양보·제한된 단일 보행자·좌우회전·적당한 교통량 |
| B 다차선 | 선행차 추종·경로 기반 차선변경·측후방 안전 판단·곡률/속도 변화 |

두 환경은 **동일 인지·판단·제어 코어**에 map/route/scenario/config를 바꿔 적용한다. 환경2개가 반드시 맵2개를 뜻하지 않는다. 정상 IN_ODD(승인된 운행 조건 안) 성공률≥90%, 충돌0·적색위반0·중대 센서고장 뒤 불안전 주행 지속0을 별도 목표로 둔다. 반복 수는 파일럿 실행시간·분산 확인 후 본 평가 전에 확정한다. 과거3환경/99%/100회 문구는 현재 확정 기준이 아니다.

**최종 clear 조건 목표속도35km/h는 미달성 목표. 현재20km/h는 속도제어 중간 검증 단계**다. 20 통과 후25→30→35로 확대하되 단계별 최고속도·도달시간·정지거리·안전·반복 기준은 실행 전에 별도로 정의한다. 내부 완성 목표12월10일에 맞춰 기존 약속을 구현·증명하는 데 집중한다.

Core: 출발지/목적지 경로 생성·추종, 선행차 감속/정지, 신호 정지/재출발, 경로 기반 차선변경과 측후방 확인, 교차차량 양보, 비신호 횡단보도 단일 보행자의 충돌위험 시 감속/정지 및 이탈 확인 후 재출발, 목적지 정지, ODD/fault 대응, ROS2 thin wrapper, ScenarioRunner/OpenSCENARIO 최소 실제 실행, 재현 가능한 반복평가·실패 분석. 동적 재탐색·악천후 확대·공격적 gap acceptance는 확장 후보이며 LiDAR는 Core 제외. 정확한 최종 센서 수·배치, Town15 도입은 미확정이다.

10/8 발표 뒤 신규 기능·Core·정량 목표 변경은 없다는 사용자 지침을 유지한다. 구현량·실제 실행·팀원별 이해·검증 증거가 중요하다는 피드백이며 특정 화자 귀속이나 공식 신규 요구로 확대하지 않는다. 상세 [개발 재개 점검](docs/DEVELOPMENT_RESUME_2026-10-10.md).

## 2. 실제 개발 상태 — M0~M5

| 단계 | 상태 및 제한 |
|---|---|
| M0 | 완료 이력 보존. 재초기화 대상 아님 |
| M1 | GT(Ground Truth, 시뮬레이터 정답) 기반 경로·제어 폐루프의 정의된 범위 완료. 센서 인지 완료로 부르지 않음 |
| M2 | GNSS/IMU EgoState를 실제 제어에 쓰는 센서 폐루프 완료(정의된 범위). Town02 약90m/20km/h N0정상3/3·편차2/2·N1세seed3/3 및 GNSS availability loss 안전중단. [공식 범위](docs/M2_COMPLETE_2026-09-21.md). Town04 완만곡선 별도 제한 검증 이력은 V1 참조 |
| M3 | **전체 미완료**. 제한된 직선 lead·signal·Combined·Urban ego-only 및 목적지 정지 actual 존재. 최고속도/추종 개선과 Urban lead 통합, 나머지 Core 미완료 |
| M4 | ROS2 thin wrapper 및 ScenarioRunner/OpenSCENARIO 실제 코어 통합 미검증. 설치 가능성만으로 통합 완료 처리 금지 |
| M5 | 두 대표환경의 Baseline/Ablation/Proposed 비교·최종 반복평가 미완료 |

인지·통합의 검증 경계:

- 선행차: 전방 RGB/Radar 기반 센서 관측, 제한된 직선 FOLLOW 및 정지 선행차 대응. [9/27 정지차 PASS](docs/M3_D2_NO_CATCH_UP_2026-09-27.md)는 `m3d2-20260927-stopped-lead-04` 한 번의 제한 통합이다. 9/23 원본·corrected·retry03 세 FAIL을 소급 변경하지 않는다. 일반 차량 추종·곡선 앞차 완료가 아니다.
- 신호: RGB ROI(영상 영역)/HSV(색상·채도·명도) 분류, static/session 신호 연결, source/frame/timestamp/freshness 및 서로 다른 fresh GREEN2 검증. 지정된 지도·신호·조건의 실제 검증이며 범용 조도/가림 인식 완료가 아니다. [신호 실제 검증](docs/M3_SIGNAL_CONTROL_2026-09-29.md).
- Combined: [GREEN+정지 앞차/재출발](docs/M3_COMBINED_CORRECTED_2026-09-30.md), [RED+움직이는 앞차의 신호 제한](docs/M3_COMBINED_RED_512_2026-09-30.md) actual. detector384/명시적512 등의 조건을 구분한다. 직선 전제의 결과를 Urban 곡선 lead로 확대하지 않는다.
- **곡선 lead는 RESEARCH/PAUSED**. Urban 성공 run은 lead OFF. 측후방 계약의 오프라인 존재가 실제 차선변경 완료를 뜻하지 않는다. 범용 출발지/목적지 planner, route-driven 차선변경/측후방, 교차차량, 제한 보행자, 통합 ODD/fault 상태관리가 남아 있다.

## 3. Urban 실제 근거와 Endpoint

| 실제 실행 | 판정과 정확한 범위 |
|---|---|
| `m3urban-20261002-ego-only-02` | LIMITED ACTUAL PASS. A RED→GREEN2→약90.37° 좌회전→B RED 정지. lead OFF, endpoint 당시 NOT_EXERCISED, GTmax22.040094km/h, B UNKNOWN8cycle. collision/INVALID/ABORT0. [보고서](docs/M3_URBAN_EGO_ONLY_CORRECTED_ACTUAL_2026-10-02.md) |
| 10/3 시연 | DEMO/VIDEO_CAPTURE_REPRODUCTION. 10/2 정량 검증 대체 아님. 최종 OBS 파일/화질은 별도 미확인 |
| `m3urban-20261010-endpoint-01` | **Baseline ego-only Endpoint actual PASS**. A RED20.90s→GREEN2→좌회전90.04°→B RED26.50s→GREEN2/B 통과→종점 정지. [보고서](docs/M3_URBAN_ENDPOINT_ACTUAL_2026-10-10.md) |
| `m3urban-20261010-endpoint-pi-release-01` | C1 **주행 기능 PASS / PI 성능 NOT_EVALUATED·NOT_COMPARABLE / 종합 D**. 초기 A 신호 안전정지로 고정 CRUISE 비교창 불충족. 전체 관측 GTmax21.668653km/h지만 공식 성능 개선 PASS 아님. [보고서](docs/M3_URBAN_PI_INTEGRAL_RELEASE_ACTUAL_2026-10-10.md) |

10/10 Baseline Endpoint: 센서/GT 종점거리 각0.249176m, 최종속도0/0m/s,21표본1.000000015s 정지. collision/INVALID/ABORT/관측적색위반0, 명령1691/1691/1691, 차체 최소여유+0.443895m, cleanup/복원/runner·server exit0. **센서 최고22.019349 / GT22.040094km/h overshoot는 OPEN**. SAFETY_STOP24=A UNKNOWN2+B UNKNOWN19+GREEN1대기3이며 원관측 invalid도 별도 존재한다. ROI/가림·HSV의 독립 원인은 미확정이다. fault 주입을 모두 검증했다는 뜻이 아니다.

종료모드: 기존 `config/m3_urban_ego_only.json`은 B-stop을 보존한다. 별도 `config/m3_urban_ego_endpoint.json`은 B RED에서 완료하지 않고 GREEN2→B통과→목적지 정지까지 요구한다. `EndpointCompletion.observe`는 두 속도≤.2m/s 연속≥1s, 센서/GT 평면거리 및 경로잔여≤.5m, 승인 차체 경계, 명령 실제 적용, 정상 endpoint 상태를 검사하고 cleanup/복원/server exit를 별도로 확인한다. 원본 `PASS_PENDING_SERVER_EXIT`는 수정하지 않고 별도 assessment를 읽는다.

원본: [Baseline Endpoint raw](results/m3/m3urban-20261010-endpoint-01/), [최종 checks](results/m3/m3urban-20261010-endpoint-01-checks/), [Urban C1 checks](results/m3/m3urban-20261010-endpoint-pi-release-01-checks/).

## 4. PI 제어 개발 — 기본값과 실제 FAIL 보존

Controller는 bounded PI(적분값을 제한하는 비례·적분 제어)이며 PID가 아니다. Kp=.55, Ki=.18, 적분±2, 기존 포화 시 저장 규칙·출력상한·조향을 유지한다.

| 정책 | 선택 이름 / 상태 |
|---|---|
| Baseline | `baseline` — **Controller 기본값 유지**, 기존 PI |
| Candidate 1 | `release_positive_on_target` — 목표 통과 시 양의 적분을 즉시 해제. 별도 보존, 직선 실제 성능 FAIL, 미채택 |
| Candidate 2 | `approach_rise_continuous` — 목표 접근·상승 추세에 따른 연속 양의 적분 억제. **이번 구현·오프라인 검증 완료, 실제 성능 NOT_VERIFIED** |

유효 actual 비교는 10/11 `m3pi-20261011-straight-baseline-05`와 `m3pi-20261011-straight-candidate-05`다. 둘 다 기능 PASS, 비교조건 유효, 서버 정상 종료. Candidate 1 성능 FAIL이며 Baseline 역시 아래 후보 성능목표를 충족한 것이 아니다.

| 기존 actual 15초창 | Baseline | Candidate 1 |
|---|---:|---:|
| GT 최고속도 km/h | 22.165569 | 21.827316 |
| GT>20km/h 시간 s | 3.500000 | 1.450000 |
| 최초 GT 목표도달 s | 4.500000 | 4.500000 |
| 도달후 GT MAE km/h | 1.454916 | 1.895795 |
| 도달후 GT RMSE km/h | 1.554276 | 2.096513 |
| 유의미 가속↔제동 전환 | 0 | 5 |

MAE는 평균 절대오차, RMSE는 제곱오차 평균의 제곱근이다. 공간/시간×센서/GT×두 오차지표의 **8개 비교 모두 C1 악화**. 목표 경계통과13→6이며 후보 기준2회를 넘는다. collision/INVALID/ABORT/SAFETY_STOP 각0, 명령549/570개, 각 종점속도0/0·1초 유지. 이 한 쌍으로 강건성·성공률을 주장하지 않는다.

확인된 계산 원인: 첫 적분 해제4.50초에는 GT21.278332km/h로 이미21을 초과했다. 양의 I1.800760을 없애면서 동일 입력의 throttle .195756 대신 brake .128381이 생겼다. 이후8.65/12.60초 해제가 반복됐다. 목표미달 체류7.00→9.05초와 오차 기여 악화를 재구성했다. 차량 엔진/기어·액추에이터 지연의 독립 원인은 미확정이며 ‘모든 진동이 변속 때문’이라고 단정하지 않는다. GNSS 차분속도의 구간평균 성격은 stale 증거와 다르다. [원인 분석·당시 수식 설계](docs/M3_PI_TRACKING_CAUSE_AND_NEXT_POLICY_2026-10-11.md).

actual 원본 [Baseline](results/m3/m3pi-20261011-straight-baseline-05/), [C1](results/m3/m3pi-20261011-straight-candidate-05/), [pair checks](results/m3/m3pi-20261011-straight-pair-04-checks/), [실행 보고서](docs/M3_PI_STRAIGHT_SESSION_REPAIR_ACTUAL_2026-10-11.md). pair 폴더명은04이지만 유효 주행은05다. 그 이전 RPC/관찰기/인자/UTC 창 검사 차단·실패도 원본대로 보존하며 성능 FAIL과 구분한다.

## 5. Candidate 2 이번 구현과 검증

현재·직전 센서속도와 실제 timestamp 차이 h로 부호 있는 상승률을 지수 필터링하고 양의 부분 a+만 사용한다. `e=목표−센서속도`, `w=clip((δ+Tp*a+−e)/δ,0,1)*clip(Tp*a+/δ,0,1)`. 양의 적분 유입을 `(1-w)`배로 줄이고 `w*(1-exp(-h/τI))` 비율로 양의 trial 잔량을 줄인다. 목표 통과 자체로 I를0으로 만들지 않는다. 상승이 약해지거나 하강하면 w가 줄어 정상 적분이 회복을 담당한다. P와 출력 산술은 유지하며 GT/미래입력은 없다.

고정 초기값: δ=.5m/s, Tp=.2s, 필터τa=.1s, 감소τI=.75s. 한 세트만 선택, 파라미터 탐색 없음. 정상dt.05에서 최대 잔량감소 약6.45%/cycle. dt·연속frame·시간일치·유한성 검증, stop/invalid/목표없음 및 목표변경의 새 상태 초기화가 있다. 기존 목표하향 시 I 처리와 모든 안전 우선권을 유지한다. 빠른 상승에서는 고정 폭보다 멀리서 억제될 수 있어 도달 지연 위험이 남는다.

**최종 오프라인 141 PASS, FAIL/ERROR/SKIP0, exit0**(신규15+관련126). 기본 PI/C1/Urban 신호·Endpoint/직선 Runner/평가기/예외·정리 회귀 포함. 기존1,119명령·timestamp·내부적분과 과거 metric/pair JSON 완전 동일. 최초 신규 부동소수 비교 FAIL1과 cp949 읽기 ERROR10은 로그를 남기고 신규 테스트 허용오차 및 프로세스 UTF-8 옵션으로 해결했다. 기존 테스트나 평가 기준을 완화하지 않았다.

저장 과거 입력에서 C2 명령을 재계산한 진단도 저장했다. 첫 통과에서 I1.215319가 남고 throttle .092443/brake0이 계산됐다. **과거 차량 궤적에 대한 명령 재계산일 뿐 C2 최고속도·MAE 개선 실측이 아니다**. 새 차량 모델·성능 예측 PASS 없음. 실제 C2/35km/h 모두 NOT_RUN·NOT_VERIFIED.

설정: [m3_pi_straight_candidate2.json](config/m3_pi_straight_candidate2.json), [핵심 테스트](tests/test_controller_approach_integral.py), [구현·수식·검사·actual 계획](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md), [이번 전체 오프라인 근거](results/analysis/2026-10-11-pi-candidate2-offline/).

## 6. 핵심 코드·데이터 흐름

```text
CARLA sensors → Adapter/collector → SensorEgoProvider(GNSS/IMU) → EgoState
RGB/Radar → 신호·lead 관측(source/frame/time/validity) → WorldState
Route + WorldState → 행동/신호·lead·곡률·endpoint 속도제약 → MotionTarget
Controller.step → ControlCommand → Adapter.apply_control → 다음 sensor tick
GT → 별도 평가·로그·차체 안전감독·종료 검사 (정상 제어 입력 대체 금지)
```

| 실제 파일 | 역할/주요 경계 |
|---|---|
| `src/autonomy/types.py`, `sensor_contract.py` | 내부 단위 m/m·s⁻¹/s/rad, Stamp/source/time/frame/validity와 데이터 계약 |
| `src/autonomy/localization.py` | `SensorEgoProvider.update` GNSS/IMU 자기상태·차분속도 |
| `src/autonomy/route.py` | `Route.project/at` 경로 투영·추종점. 범용 목적지 planner와 구별 |
| `src/autonomy/behavior.py`, `m3_urban.py` | `decide`, `constrained_target` 제약 합성·MotionTarget |
| `src/autonomy/m3_urban_ego.py` | `UrbanEgoControl.step`, 신호 cache/binding·경로/센서 상태 결합 |
| `src/autonomy/controller.py` | PI 세 정책, 조향, endpoint 속도 함수. C2는 명시적 파라미터 필수 |
| `src/autonomy/m3_urban_completion.py` | `termination_mode`, `EndpointCompletion` 평가용 완료·실패 원인 |
| `src/autonomy/adapters/m3_urban_ego.py`, `pi_straight_adapter.py` | Urban/직선 CARLA 경계. 객체를 코어 밖에서 변환 |
| `src/autonomy/m3_pi_straight.py`, `m3_pi_metrics.py`, `pi_trial_io.py` | 계획 비교/Controller 생성, 고정 지표·판정, 독점 생성 파일/partial 보존 |
| `scripts/run_m3_urban_ego.py`, `run_m3_pi_straight.py` | 실행 생명주기, 명령 시도/반환/완료 기록, finally 제동/cleanup/복원 |
| `scripts/evaluate_m3_pi_straight.py` | 저장된 새 두 run의 오프라인 비교. 프로세스 exit0만으로 성능 PASS 판단 금지 |

신호 관련성/사전관측 경계·fresh GREEN2·신호 누락/stale/UNKNOWN 정책은 유지한다. 앞차 대상 없음과 관측 실패를 구분한다. 기존 `MotionTarget`·bounded PI·gain/감속/분류 threshold·freshness·안전 감독은 이번 C2 작업에서 바꾸지 않았다. 직선 시험은 신호를 가짜 GREEN으로 만들지 않고 승인 경로의 정적 부재+live 중단 감독을 쓴다.

실행 도구: `scripts/start_m1_town02.ps1` launcher, `invoke_m3_pi_session.ps1` session, `m3_pi_session.py` precheck/run/assess, `invoke_m3_pi_preparation.ps1` 독립 PowerShell caller, `observe_m3_pi_preparation.ps1` 준비 관찰, `m3_pi_window.ps1` 소유 창 표시/종료. `Policy=baseline/candidate/candidate2`가 각 직선 JSON으로 연결된다. C2도 새 Baseline gate 없이는 시작 금지다.

중요 설정: `config/m3_pi_straight_baseline.json`, `m3_pi_straight_candidate.json`(C1), `m3_pi_straight_candidate2.json`, `m3_pi_straight_route.json`, `m3_pi_straight_criteria.json`. Urban은 `config/m3_urban_ego_only.json`, `m3_urban_ego_endpoint.json`, `m3_urban_ego_endpoint_pi_release.json`을 구분한다.

## 7. 다음 작업과 완료 기준

**다음 한 가지: 별도 승인 후 동일 현 소스의 fresh Baseline–Candidate 2 20km/h 직선 실제 비교 한 쌍.** 과거 baseline-05는 원인 참고용이며 새 소스와 공식 pair로 쓰지 않는다. 이번 승인 범위는 오프라인 구현·검증 및 V2 작성으로 소진했으며 실제 실행은 시작하지 않았다.

기존20 기준 유지: 40.1m/15초 두 창에서 GT·센서최고≤21km/h, GT>20≤1s, GT도달≤5s, GT도달 후 공간/시간×GT/센서×MAE/RMSE8개 모두 Baseline 이하. 불필요 제동(max(sensor,GT)≤19.5km/h에서 brake>0)0, 유의미 throttle↔brake(≥.01) 전환은 반개구간1초당4회 미만, 센서 목표 경계통과≤2. ±.5km/h1초 정착은 진단이며 필수 gate로 바꾸지 않는다. 유효조건·안전·명령·종점·정리·server exit도 필수다.

Baseline 기능/비교조건 실패면 Candidate를 실행하지 않는다. Candidate가 유효창에서 기준을 못 맞추면 성능 FAIL, 조건·주행 실패면 그 원인대로 별도 기록한다. 문턱 변경/표본 삭제/창 이동/자동 튜닝 재시도로 PASS를 만들지 않는다. 실행 계획/정확한 인자는 [이번 구현 보고서 5절](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md)에 있다.

이후20 통과·반복성 확인→Urban 신호/곡률/endpoint 회귀→25/30/35 단계별 기준 확정·실행. Urban lead는 곡선 거리/속도 인지 검증에 의존한다. ROS2 통신·ScenarioRunner/OpenSCENARIO 최소 실행 가능성은 이 작업들과 조기에 별도 점검하되 설치와 통합 완료를 구별한다. 남은 lane change/측후방·yield/pedestrian·ODD 및 두 환경 M5가 일정의 큰 위험이다. 팀원별 코드 이해·독립 재현·다른 사람 검토를 갖추되 이름/인원을 추정해 배정하지 않는다.

## 8. 개발 환경과 재개 방법

- 프로젝트: `C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex`. ZIP의 project/는 과거 사본이므로 현재 트리에 덮어쓰지 않는다.
- Windows CARLA 설치 `D:/CARLA/0.9.16`, 기존 서버 exe `D:/CARLA/0.9.16/CarlaUE4/Binaries/Win64/CarlaUE4-Win64-Shipping.exe`. Python `D:/CARLA/client-check/Scripts/python.exe`(3.12.14), 기존 client/server0.9.16. 이번에는 CARLA 모듈 import/Client/RPC로 다시 확인하지 않았다.
- 오프라인 검사에는 `-B -X utf8`, 프로젝트 내부 새 격리 TEMP/TMP를 사용한다. 기존 Windows 권한·전역 환경·OneDrive 설정 변경 없음. 핵심 import/테스트는 CARLA/ROS2 없이 동작해야 한다.
- 이전 lead/Combined 추론은 WSL 환경을 쓴 이력이 있으나 이번 직선 PI는 Windows·lead/추론 OFF다. 과거 gateway/weights/배포판 경로를 새 승인 없이 실행하지 않는다. 관련 정확한 버전·명령은 각 actual 보고서 참조.
- HEAD/main `8f9914a86d1f831563b457260b7f434609dbcb03`. **GitHub 실제 main NOT_VERIFIED**. 로컬 origin/main과 실제 원격이 같다고 가정하지 않는다. 이번 commit/push/stage/설치 없음.
- 작업 시작 tracked modified12/untracked138, Git 가시657파일. 기존 미커밋 작업을 보존하면서 이번 C2 관련 변경을 추가했다. 새 대화에서는 `git status`와 미커밋 차이·lock부터 다시 읽는다. 최종 변경/해시 목록은 [preservation-after.json](results/analysis/2026-10-11-pi-candidate2-offline/preservation-after.json)을 기준으로 확인한다.
- actual마다 fresh session, tick 주체 하나, dt.05/NO_CATCH_UP, 실제 창/콘솔·PID/exe/생성시각·포트 소유권, 지도·actor0·원본 설정을 확인한다. 자신이 만든 actor만 정리하고 설정/날씨/관찰자/지도 복원과 서버 정상 종료를 독립 확인한다. 과거 준비 게이트·PID·인자·서버 receipt 재사용 금지. Source manifest 변경 시 새 비교 기준점을 준비한다.

읽기 순서: **AGENTS.md → 이 V2 → PROJECT.md/STATUS.md/NEXT_ACTIONS.md → 이번 구현 보고서 → 필요한 실제 원본·V1**. STATUS 등의 상단이 현재이고 아래는 누적 과거다. 과거 자동화/실행 승인은 현 작업 권한이 아니다. 사용자 지시에서 새 범위를 확인하고 최소 작업부터 이어간다.

안전한 설정 확인 명령(시뮬레이터 호출 없음):

```powershell
& 'D:/CARLA/client-check/Scripts/python.exe' -B -X utf8 scripts/run_m3_pi_straight.py --config config/m3_pi_straight_candidate2.json
```

이번 테스트의 정확한141개 명령·1,119 재생 스크립트 및 결과는 [구현 보고서 3절](docs/M3_PI_CANDIDATE2_OFFLINE_2026-10-11.md)에 있다. 산출물을 덮어쓰지 않도록 재검사에는 새 출력 경로를 쓴다.

## 9. V1·원본 보존과 운영

V1 [CHATGPT_HANDOFF.md](CHATGPT_HANDOFF.md)는 **519,340bytes / SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94`**를 유지한다. 상세 의사결정·실패·코드 수정·실험 이력이 필요할 때 V1과 원본 보고서를 함께 읽는다. V2에 요약했어도 원문은 삭제되지 않았다. 앞으로 V1에 새 결과를 계속 누적하지 않는다.

과거 성공/실패 result·config·tests를 성공으로 소급 수정하지 않는다. 원격 Git은 로컬 대용량 results의 전체 백업이 아니며 OneDrive 경로만으로 동기화 완료를 주장하지 않는다. [DEVELOPMENT_LOG](docs/DEVELOPMENT_LOG.md), [DECISIONS](docs/DECISIONS.md)는 누적 기록이며 발표 자료는 [PRESENTATION_EVIDENCE_PLAN](docs/PRESENTATION_EVIDENCE_PLAN.md)에 따라 구현·검증 수준을 구분한다. 새 기능은 모의 입력 PASS만으로 actual 완료로 부르지 않는다.
