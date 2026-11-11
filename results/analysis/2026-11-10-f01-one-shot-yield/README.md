# F01 live-09 follow-up — one-shot pedestrian yield

**READY_FOR_NEW_USER_SINGLE_TRIAL / ACTUAL_NOT_RUN / M4_INCOMPLETE**

## 보존

수정 전 357개 운영 소스 전부 이전 manifest와 일치. 소스/설정/검사/README/HANDOFF/이전 결과/진입 코드/Git index와 diff 등765파일을 `F01_LIVE09_BEFORE_ONE_SHOT.zip`에 보존하고 파일별 SHA-256으로 재검증했다. live-09 원본1100파일은 원래 위치에서 보존·해시 대조했다. 과거ZIP5개와 Git HEAD/index 불변. 원본 목록은 preservation.json.

- ZIP SHA-256: `4a508e86082acbf46f1fed3d6877d912f5246f766462452eb863c8fcaa48fd78`
- Git index SHA-256: `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9`

## 구현과 범위

선택은 `config/scenarios/f01_resume_policy_selection.json`의 `pedestrian_one_shot_yield_v1`이다. 새 모듈 pedestrian_one_shot.py와 exact 설정 파일을 추가했다. 기존4초/도달영역 정책은 선택 가능하게 보존했다.

최초 위험·정지1초·안전한 이탈/필요시4초소실·0.5초확인까지 기존 정책. 최초 양의 RESUME 제안만으로 완료하지 않는다. SR apply와 다음framereadback 후 END, 독립 core의 일치 END ACK publish 확인에만 완료 상태를 영속 기록한다. SR도 자체 readback latch를 가지고 조기/위조된 완료 응답을 거부한다. 새 owner/Run은 false에서 시작한다.

완료 뒤 보행자 후보, confidence, 추적소실, nonclosing, 신규person, 타이머는 보행자 전용 감속/HOLD를 만들지 않는다. 원본 detection 및 현재 clearance 로그는 유지한다. **신규/재진입 사람의 보행자 전용 제동도 비활성화되는 제한된 실험**이며 일반 자율주행 안전성PASS가 아니다.

독립 Depth 장애물/가시거리·제동거리 제한, 비보행자 crossing 위험, freshness/frame/session, DDS ACK·명령/readback, Abort/guard, 목적지1초·최종제동 유지. F01 normal cycle diagnostic_only, ACK200ms/command freshness/I/O2s/Abort200ms/guard50ms 그대로다. GT/NPC 좌표/횡단완료는 온라인 판정에 추가하지 않았다.

## live-09 실측 재처리

Run `m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e`의506입력, RGB·Depth1012파일 해시 확인, 실제 detector 출력과 운영 projection/codec/core/Controller 사용. 최초2개 normal입력은 오프라인 producer cold-start 때문에 calibration 미완료이며, 두 정책 모두 같은 재투영 입력으로 비교했다. 생산 당시의 준비 warm-up과 구분한다.

| frame | 이전 정책 | 새 정책 |
|---|---|---|
|118115|RESUME|RESUME — 최초 조건 동일|
|118116|RESUME|재계산 명령의 합성 readback 영수증 후 완료 상태|
|118137/118144|소실에도 RESUME|RESUME|
|118151|H5 약18cm 접근 추정, HOLD/target0|RESUME, target1.85m/s, throttle0.5087208314, brake0|
|118151~118278|HOLD|128프레임 모두 양의 목표; 보행자 HOLD0|

최초RESUME 전 목표 모두 동일. 최신 최종 코드로506targets/commands를 다시 대조해 동일PASS. 최초118115의 readback frame은118116이다. 과거 Ego 궤적에 대한 반사실적 명령이며, 새 실제 주행/새 명령의 물리적 적용으로 보고하지 않는다. 원래 live09는 사용자STOP,22.537m,Windows원복PASS였다.

## 검사

집중 고유14개 최종PASS. 최초 정상정지 이전 및 단순RESUME계산 시 latch금지, 틀린영수증/조기peer완료거부, 새Run초기화, 첫정지1초/확인0.5초, 이후person경로침범·고신뢰RISK 입력 무시를 검사했다. Depth실측물체·전방거리부족·calibration실패·stale/session/탐지입력오류·비보행자위험에는 제동한다. DDS 중복/지연/잘못된owner·ACK누락·readback불일치·일반strictdeadline 차단PASS.

기존4초/현재가시이탈 정책 및 원래live09 H5 HOLD 재현PASS. P1A/P1E·P1C·P1D좌우 첫 공식센서/core제어 진입PASS; 전체 프로젝트 회귀나 과거 전체원본 재처리는 하지 않았다.

공식 합성 factory/callback→producer→strict codec→독립core→Controller→SR apply/readback 정상각**526**,ACK**1578**. 최초RESUME frame243→readback244에서 한번만 완료. 이후 검출/소실/횡위치변동에도 유지, **79.781097753m**,목적지1초 정지·최종제동·소유센서/core/worker정리PASS. 외부World/물리/센서렌더/ROS버스는 합성이다. 완료 뒤 비보행자 위험 보존·완료proof 필수화의 마지막 보강은 해당부정검사와506입력 재계산으로 검증하고, 이미 통과한 전체합성주행은 반복하지 않았다.

초기 새owner exact-type연결 실패와 replay의 calibration비교 오류 원본 로그는 보존했다. 해당 결함만 수정·재검증했다.

## 변경 파일

기존357 중10변경/347동일,신규2→최종359 운영 소스. Controller/PI·DDS transport/codec·센서실장·NPC Action/route·실제시간기한은 불변이다. m3_follow는 명시선택에 따른 owner type허용만 변경. scenario_phase는 기존 검증된 END ACK 완료 callback만 추가했다.

- `config/scenarios/f01_resume_policy_selection.json`
- `src/autonomy/adapters/pedestrian_clearance.py`
- `src/autonomy/adapters/scenario_backend.py`
- `src/autonomy/adapters/scenario_pedestrian_trial.py`
- `src/autonomy/adapters/scenario_phase.py`
- `src/autonomy/m3_follow.py`
- `src/autonomy/pedestrian_last_valid_4s.py`
- `src/autonomy/pedestrian_resume.py`
- `src/autonomy/scenario_pedestrian.py`
- `src/autonomy/scenario_pedestrian_resume.py`
- `config/scenarios/pedestrian_one_shot_yield_v1.json`
- `src/autonomy/pedestrian_one_shot.py`

신규 검사: tests/test_f01_one_shot.py 및 tests/test_f01_one_shot_boundaries.py. 상세diff: operating-changes.diff.

## 새 실행 준비

- Run: `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`
- 최종 source359 manifest SHA-256: `20f4e15d5c9b9455f337e27001f80f1309db44ff00c96199c561950e733b53b1`
- helper6 manifest SHA-256: `839231ef84ecafb58a96c6e79307d928766881b41c30f50b3b6cb44fd4b3e7d5`
- Python compile/import·exact policy/road19설정·source/helper/entry해시·PowerShell구문/승인함수·관리자 Unicode기록경로 검사PASS.
- 사용자 현재 Windows/포트/프로세스/디스크/WSL/방화벽/WER 조회는 아직 수행하지 않았다. 새 명령이 OBSERVE 이전에 조회하고 실패시중단한다. WSL 의존성검사는 사용자승인 후 기존 launcher에서 Apply/주행 전에 수행한다.
- UAC Apply/Restore를 각각 직접 승인. 원복 readback 실패는 PASS가 아니며 재주행 없이 원복전용 절차가 필요하다.
- 최대60simulation초,시도1,자동재시도0. CARLA/WSL/UAC/승인게시/claim 실행0. native crash나 실제 인식/물리/DDS 성능은 사전검사로 보장할 수 없다.

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-road19-live-10\observe-once.ps1'
```

READY는 실행 준비 완료이며 실제 완주 성공이 아니다. OBSERVE와 UAC 두 승인은 사용자가 직접 수행한다. Q/Ctrl+C 정리는 유지하며 종료/원복까지 창을 열어 둔다.
