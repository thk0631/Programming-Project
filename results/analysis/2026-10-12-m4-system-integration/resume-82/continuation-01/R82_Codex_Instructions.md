# R82 후속 작업 — 실제 교차로 시나리오 단일 재검증 (R82-CONTINUATION / 새 Run)

## 이번 작업의 목적
R82에서 검증된 Town02 junction 188의 실제 교차로 배치와 R75/R78/R80/R81 성공 경로를 유지한다. R82의 `LifecycleJournal.record()` 호출 오류를 사후 수정한 소스를 기준으로, 공식 ScenarioRunner의 교차차량 출발→실제 교차로 진입·통과·출구 차로 이탈→실제 센서 RISK→원격 Controller 정지 명령→CARLA 적용/다음 프레임 readback을 **새로 승인된 실제시험 1회**로 끝까지 검증한다. R83 신규 기능, 보행자, Ego 양보 후 재출발은 이번 범위가 아니다.

## 1. 현지 증거와 정확한 소스 확인 — 반복 작업 금지
- 현재 Git 상태·AGENTS.md·최신 CHATGPT_HANDOFF_V2.md·R82의 FIRST_ERROR.json, FINAL_ASSESSMENT.json, implementation-postactual.diff, postactual-repair-PASS.log, postactual-test-summary.json, 원복 영수증과 최신 운영 소스를 확인한다.
- Codex 로컬의 `results/analysis/2026-10-12-m4-system-integration/resume-82/` 기록을 사용한다. 이 패키지에 R82 전체 증거 ZIP을 중복 복사하지 않았다.
- R82 실제 실행 당시 소스(`pre-execution-snapshot-final`)와 **실행 종료 후** 수정본(`post-execution-source`)을 혼동하지 않는다. 사후 수정이 현재 운영 소스에 이미 반영되어 있으면 다시 덮어쓰거나 중복 패치하지 않는다. 미반영이면 diff에 근거해 해당 호출 한 줄만 적용하고 변경 전후 해시를 보존한다.
- 실행 당시 오류: `scenario_runtime.py` `release_crossing`에서 `LifecycleJournal.record('INTERSECTION_SIGNAL_RELEASE','OBSERVED',..., **proof)`가 `proof['state']`와 위치 인자 `state`를 중복 전달해 `TypeError` 발생. **현재 기대 수정은 `..., signal=proof)`**. `green` 및 `ready` 판단이나 이동 신호의 자료형을 바꾸지 않는다.
- 사후 테스트가 실제 `LifecycleJournal`과 production callback을 사용해 원래 오류 재현 FAIL→수정 후 녹색 해제/적색 대기/대기 시간 초과 PASS를 기록했음. 해당 결과를 재사용한다. 관련 코드가 달라졌을 때에만 짧은 국소 검사. R75/R78/R80/R81 실제 주행이나 R82 20개 오프라인 검사를 습관적으로 반복하지 않는다.
- 기존 scenario/config/Launcher/UAC writer/World/RPC/parser/DDS/ROS2 core/PI/Controller를 재설계하거나 새 범용 검증계를 만들지 않는다. 병행 Python 분석 프로세스는 실제 서버 실행 전 종료하고 실행 중 새로 만들지 않는다.

## 2. 실제 교차로 조건과 이동 완료 기준 보존
- Town02/ClearNoon, junction 188. 교차차량의 합법 경로는 `road 4 / lane -1 → junction connection 199 / lane -1 → road 5 / lane -1`; Ego는 `road 8 / lane -1`의 지정된 정차 지점. R82에서 확인한 실제 CARLA Map API와 공식 XODR 기준 좌표·방향·도로 접속·차체 전체의 합법 위치를 사용한다. 임의의 직선도로 가로세우기, 텔레포트, 이동 GT 주입 금지.
- NPC만 공식 ScenarioRunner의 기존 `vehicle_longitudinal_control`/SpeedAction·route 경로를 따라 움직인다. NPC는 Ego의 판단에 반응하도록 제어하지 않는다. 최대 NPC 10km/h(2.77778m/s).
- NPC 출발 전 해당 신호의 실제 Green/남은 시간과 `projectCrossingMove`의 자료형·비교·SR Action 활성화를 기존 코드로 검증하고 실행 로그에 남긴다. 시간 초과·적색 신호·잘못된 경로이면 억지로 녹색/성공을 만들지 말고 안전하게 종료한다.
- NPC의 실제 연속 위치·속도·타깃 throttle/brake·SR Action 상태·junction entry/exit의 GT는 **독립 평가용**으로만 사용한다. full body가 유효한 출구 차로까지 실제 이탈했는지 검증한다. 0.1m 또는 0.63m 이동, 출발 플래그, 정지 명령만으로 CROSSING_PASS를 선언하거나 조기 종료하지 않는다.
- R82 정적 시야 기하에서는 NPC가 출발 직후 RGB/Radar 중심 시야 밖일 수 있었음. 가시화 시점을 기다리되, 실제 RISK가 없으면 GT로 RISK를 합성하거나 센서 임계값·FOV를 근거 없이 완화하지 않는다. RISK가 확보되지 않아도 NPC 이동 성공과 인지 실패를 별도 판정한다.

## 3. 반드시 실측할 자율주행 기능
- 신호 해제 → SR Action start → NPC throttle/speed → 위치 이동 → junction 진입·통과·이탈의 각 관측 기록.
- Ego 실제 GNSS/IMU/RGB/Radar 콜백 및 새 측정 프레임. 교차차량의 **실제 센서 RISK 3프레임 이상, 연속성 2쌍 이상**과 원격 core까지의 동일 binding/시간/출처 보존 확인. 추론 stride의 재사용을 새 관측으로 오인하지 않음. UNKNOWN과 RISK를 구분하며 실제 인지하지 못한 경우 NOT_PASSED 그대로 기록.
- 정상 DDS request → remote Controller.step(요청당 정확히 1번) → proposal consume → Ego throttle=0/brake 명령 → CARLA 다음 프레임 readback. 가능하면 위험 때문에 base target이 양의 값에서 0m/s로 변한 근거·reason 기록. SR의 강제 full-brake 덮어쓰기를 원격 RISK 성공으로 판정하지 않음.
- 정상 0.2초 제어주기, Abort 제동 0.2초, guard 0.05초, 기존 단일 tick/actuation owner·late response 차단·World/Session/Run 결합을 유지한다. 응답시간과 request 발행률을 혼동하지 않음.
- Ego는 이 범위에서 정차·제동 유지. **양의 최종 throttle 0회**, 충돌 0. 교차로 접근·재출발·보행자·자유공간 인지는 이번 성공으로 보고하지 않는다.

## 4. 실행 승인과 중단 범위
- **문서 자체는 승인 영수증이 아니다.** 사용자가 첨부 ZIP과 함께 보낸 명시적 승인 메시지를 확인한 뒤 실제 작업을 시작한다. 신규 Run/Session·새 승인 기록을 사용하고, R82 기존 승인·예산을 재사용하지 않는다.
- 요청할 승인 범위는 기존 R82와 동일: WSL 1회, CARLA 서버 1회, ScenarioRunner 1회, ROS2 peer/core 각 1개, 인지 worker 1개, 정식 Windows UAC Apply/Restore 각 최대 1회, 실제 교차로 시험 1회, **재시도 0회**. 정상 요청 최대 600개, NPC 이동 시뮬레이션 시간 최대 40초, 전체 실행 최대 600초, 종료·원복 기존 20초 계약 유지. 도구/OS가 별도 승인을 요구하면 실제 승인을 따른다.
- 불필요한 '관찰 준비가 되었나요?' 질문은 하지 않는다. UAC처럼 실제 사용자 권한 조작이 필요한 상황만 명확히 안내한다.
- 사소한 파일/형식/기록 오류는 **실제 시험 시작 전** 동일 작업에서 최소 수정·국소 검증 후 이어간다. 안전·권한·자원 소유권·원복이 불명확하면 정리·복구를 우선한다. **실제시험 1회 소진 후** 새 오류를 수정해도 자동으로 두 번째 시험을 실행하지 않는다. 시험 중단과 완료 판정을 명확히 구분한다.
- R82의 actor/World/Windows 방화벽·WER/WSL 원복 계약과 외부 시스템 설정 복구를 바꾸지 않는다. 원복 실패는 성공으로 포장하지 않으며 독립 조회·영수증 확보. Git commit/push, Notion 변경, 무관한 설치·모델 교체·R83 확장 금지.

## 5. 결과와 인계
- 결과 첫머리에 ① NPC 실제 이동거리·최고속도·junction 진입/통과/정상 출구 이탈, ② 신규 RISK와 연속성 개수 및 실제 frame, ③ Controller.step/consume/apply/readback/ACK 실측 횟수, ④ normal/Abort 시간·Ego throttle·충돌·중단 원인, ⑤ world/Actor/Windows/WSL 원복을 **각각 분리**해 기록한다.
- 기능 전체 성공은 `NPC full-junction traversal` + `실제 센서 RISK≥3 및 연속성≥2` + `해당 근거가 원격 정지 proposal을 만들고 CARLA에 apply/readback` + `정상 종료·원복`이 모두 충족될 때만 가능하다. 일부만 통과하면 PARTIAL/NOT_PASSED로 분리한다.
- 실제 실행 1회 종료마다 기존 수집 도구로 **통합 진단 증거 ZIP 하나**를 만든다. 원본 stdout/stderr/명령/종료코드·Action/차량 GT 경로·센서·DDS/Controller trace·readback·실행 당시 소스/config/helper/test hash·수정 전후 diff·HANDOFF V2·누락 목록·독립 원복 근거를 담는다. 압축 CRC·파일별 SHA-256·ZIP SHA-256/크기/파일 수 확인. 현재 작업에서 나온 로그만 완전 보존하고 무관한 대형 바이너리/과거 ZIP 중복 수집 금지.
- 앞으로 R83의 Ego 접근→양보→재출발을 진행할 근거인지, 아니면 NPC 이동/시야/위험 판단 중 어디가 아직 막혔는지를 구체적으로 판정한다.

## 절대 하지 말 것
새로운 전면 재설계, 이미 성공한 기능의 무작정 재검증, 생략된 센서 위험의 합성, 확인되지 않은 Green 신호 통과, 실제 승인 없이 자동 UAC/실제 실행, 실행 실패를 HANDOFF 업데이트만으로 성공 처리.
