# R83 — Codex 전달용 전체 지시문 및 실행 승인 메시지

## 1. 상세 개발 지시문

# 재개83 (R83) — 실제 교차로에서 Ego 저속 접근 → 센서 위험에 따른 원격 양보 정지

## 0. 이번 작업의 목표와 명시적인 제외

R82 continuation-01 실제 성공을 보존한다. 성공 당시: Town02 junction 188, NPC road4/lane-1 → connection199/lane-1 → road5/lane-1, Ego road8/lane-1 정차, NPC 25.242058m 완전 통과, 신규 RISK 45프레임, 연속성 12쌍, 원격 step/consume/apply/readback 각 242회, 정상주기 최대 109.139912ms, World·Windows·WSL 복원 PASS. 이 기록을 다시 만들기 위해 R82를 재시험하지 않는다.

새 목표는 **Ego가 동일한 교차로의 정상 진입 차로를 저속으로 실제 전진하다가, 실제 RGB/Radar로 관측한 움직이는 NPC의 위험이 원격 Controller의 목표속도를 제한해 교차로에 들어가기 전 감속·정지하는 것**이다. ScenarioRunner는 제어명령을 재판단하지 않고 안전 veto/적용/평가를 담당한다.

이번에는 Ego 교차로 진입, NPC 통과 후 자동 재출발, CLEAR·자유공간 확정, 객체 ID 확정, 보행자 대응, 차선변경, 20Hz 성능 주장, M4 전체 완료를 구현/판정하지 않는다. **R83 성공 = Ego 접근→센서 위험 기반 정지이며, 양보 후 재출발 성공이 아니다.**

이 지시문/부속 ZIP 자체는 실제시험 실행 승인 영수증이 아니다. 사용자가 채팅 본문에서 아래 범위를 명시적으로 승인해야 실제시험을 시작한다. 해당 메시지와 새 Run/Session·정식 UAC 승인 기록을 남긴다.

## 1. 기존 자료와 기준 확인 — 불필요한 재수집 금지

1) 작업 시작 시 AGENTS.md, 최신 CHATGPT_HANDOFF_V2, R82 continuation-01 FINAL_ASSESSMENT·README_FIRST·실제 실행소스·Git 변경상태·권한/원복 현재상태를 확인. 원본 수정 없이 실행 당시 source manifest를 기준으로 한다. 현재 로컬 ZIP은 다음 위치를 우선 확인:
`results/analysis/2026-10-12-m4-system-integration/resume-82/continuation-01/package/CARLA_M4_R82_CONTINUATION01_ACTUAL_EVIDENCE_m4sr-live3-0c842c46f8b143a084f90d36ba054801.zip`.
2) 성공한 R75 원격 FOLLOW·R78 위험 정지·R80 v3 선행차 없는 위험 입력·R81 이동 관측·R82 실제 교차로 통과를 재구축하지 않는다. 관련 구현과 저장센서·테스트는 필요한 부분만 사용한다.
3) 첨부 package/reference_only 파일은 R82 실행본의 **검토용 사본**이다. 현지 파일을 이 사본으로 덮어쓰지 않는다. 현지 수정판과 해시가 다르면 diff로 차이를 확인한다.
4) R82의 정차 Ego 보호는 분명히 유지한다. `intersection_crossing_stop_v1` 및 기존 `remote_follow_limited_v1`의 실행 권한·타이밍·판정·실제 안전·원복 동작을 변경하지 않는다. 새 기능은 별도의 명시적 opt-in profile/approval scope에서만 작동하도록 최소 변경한다.

## 2. 확인된 코딩 경계 — 이 부분을 놓치지 말 것

R82 실제 소스에서 다음은 정상적이지만 **정차 전용**이다. 복사하여 일부 검사만 무력화하면 안 된다.
- `src/autonomy/scenario_intersection.py`: 기존 프로필/`ego_speed_limit_mps == .2`/기존 route hash 고정.
- `src/autonomy/adapters/scenario_intersection_scene.py`: `safety_errors`의 `INTERSECTION_EGO_MOVED`, Ego .2m/s 제한. 실제 신호등 및 차체 전체 궤적 검사 존재.
- `src/autonomy/adapters/scenario_actuation.py`: `self.conflict_stop` 정지전용 `_apply()` 및 `step()`의 `(0,1,0)` 강제, R82의 정지 전용 정상 판정.
- `src/autonomy/adapters/scenario_phase.py`: 기존 정지 전용 apply/readback 일치 계약.
- `src/autonomy/adapters/scenario_live3_authority.py`: R82 범위는 `max_positive_throttle_applications=0`, `actual_driving=NOT_RUN` 전제.
- `src/autonomy/adapters/scenario_runtime.py`: 진입·후퇴 조건, 기존 SR/ROS2 진단 프로필 분기.
- `src/autonomy/ros2_contract.py` 및 원격 코어: v3 교차 위험/선행차 비의존 경로, Controller 1회 계산.

각 경계를 모두 검토해 **새 R83 범위로만** 합법적 양의 throttle/정상 readback/원격 위험 제약을 연결한다. phase guard·단일 SR tick/actuator·명령 소유권·late response/fault 이후 적용 금지·Run/Session/World/Clock 결합·정상 CYCLE0.2초·Abort 제동0.2초·guard0.05초는 유지한다. direct/local Controller fallback 또는 두 번째 Controller.step을 추가하지 않는다.

## 3. 교차로·경로·안전 조건

- 현지 Town02 junction188 지도를 그대로 재사용. NPC의 검증된 도로 경로 road4→connection199→road5, 공식 SR SpeedAction, NPC 신호 녹색 조건, 실제 출구 차로 완전 이탈 평가를 보존한다.
- Ego는 road8/lane-1의 검증된 직진 접근 경로 위에 두고 junction188 **밖에서만** 진입 전 접근한다. 필요하면 초기 위치를 같은 합법 차로의 검증된 상류 지점으로 소폭 조정하되, 실제 waypoint/전 차체 footprint/방향/연속 route 증거를 고정한다. 고정 장애물을 겹쳐 놓거나 타 도로·중앙선에 생성하지 않는다.
- Ego의 교통신호를 독립 확인하고 **적색 신호에서 교차로 진입 금지**. 신호등 상태를 조작하지 않는다. 실제 차체 앞끝이 junction 또는 stop/no-go boundary에 닿기 전에 정지할 충분한 물리적 공간을 남긴다.
- 새 별도 접근 프로필의 Ego 최고속도 **5km/h**. 측정된 주기/실제 braking 지연·감속 능력·차체 크기·센서 지연을 고려하여 정지 경계와 접근거리·속도상한을 실측 기반으로 정하고, 시작 전 static route/footprint 경계와 braking budget을 확인한다. 임의의 확정 숫자(정지선 좌표·제동거리)를 만들어내지 않는다.
- 독립 GT/지도/신호·차체 위치는 **안전 감시·배치 검증·사후 평가**에만 사용한다. 원격 판단에 NPC GT 위치·ID·속도를 주입하거나, GT로 만들어낸 RISK/CLEAR를 센서 RISK로 기록하지 않는다.
- 준비/추론 워밍업 전 양의 throttle 금지. 최초 전진은 실제 GNSS/IMU/RGB/Radar와 원격 core 준비, 정상 Run binding, 독립 supervisor의 진입전 주행 구역 경계가 충족된 뒤로 제한한다.
- `UNKNOWN`을 `CLEAR`로 치환하거나 표적 소실을 출발/재출발 허가로 취급하지 않는다. 기존 UNKNOWN 정지 정책을 조용히 비활성화하지 않는다. 제한된 진입전 접근을 허용하려면 오로지 명시된 R83 프로필에 안전 근거(교차로 밖의 검증된 접근 구역, 충분한 제동 여유, 독립 경계·신호 veto, 단일제어 소유권)를 추가하고, 그 판단을 원격 입력/출력과 독립 보호로 분리해 기록한다. 보호근거가 부족하면 **STOP/NOT_PASSED**로 판정한다.
- NPC 출발과 Ego 접근의 실제 시간 관계를 동기화하되, Ego가 신호/위험이 없는 척 출발하게 만든 합성 센서 입력·GT 주입은 금지한다. 필요하다면 NPC 시작을 안전한 정해진 시나리오 조건에 맞춰 조절하고, 실제 simulation clock 기준 타임라인을 보존한다.
- 두 차량이 실제 충돌하거나 유효 안전 거리·차로·정지 경계를 위반할 가능성이 생기면 즉시 기존 안전 중단/제동을 수행한다. 자원/Windows 원복 문제는 우선 정리하고 실제시험을 추가로 시작하지 않는다.

## 4. 실제 기능 구현: 오직 하나의 새 주행 경로

1) v1/R82 정지전용 프로필은 정확히 불변. 새로운 명시 프로필 `intersection_ego_approach_yield_v1`(명칭은 기존 명명 체계에 맞춰 조정 가능)을 구성하여 승인/contract/ScenarioRunner/phase/actuation/remote 계산에 동일하게 바인딩한다.
2) 기존 원격 Controller의 정상 전진 command를 승인 구역·속도상한 안에서 **Ego에 실제 적용/다음frame readback**한다. 기존 PI·Follower를 새 알고리즘으로 대체하지 않고, 필요한 제한만 조합한다.
3) NPC 위험을 실제 센서가 관측하면 기존 RISK→base target>0→constrained target=0→원격 brake proposal→SR 적용/다음 프레임 확인이 실제로 연결돼야 한다. R82처럼 RISK가 나오는 중에도 정차한 Ego만 재검증한 것은 R83 접근→정지 성공으로 세지 않는다.
4) RED_SIGNAL/STOP_LINE_BOUNDARY/UNKNOWN/RISK를 모두 기록하되, **정지의 직접 동기**가 무엇인지 분리한다. 적색신호 또는 단순 지오펜스 제동만으로 멈췄다면 RISK 기반 양보 정지의 PASS로 올리지 않는다. 외부 supervisor의 full brake 덮어쓰기를 정상 원격 정지로 세지 않는다.
5) 위험 후 정지하면 최소 1초 이상 정지 유지, 양의 throttle 0, 자동 재출발·교차로 진입 모두 금지. 정상 종료 제동과 fault Abort 제동은 별도로 측정/판정한다.

## 5. 최소 집중 검증 및 바로 실제시험으로 이어가기

- R82 저장 소스/입력 중 관련된 회귀만 선택: 이전 정차 프로필은 여전히 전진 금지, R75 FOLLOW 그대로, R82 센서 RISK→원격 정지 그대로.
- 신규 profile 실제 함수에 대해: Run/lease scope, Ego speed/route/stop boundary, 녹색/적색 조합, UNKNOWN이 CLEAR로 바뀌지 않음, RISK로 원격 target0, Controller 1회, 실제 normal positive apply/readback, late/duplicate/fault veto, 정지 hold와 Actor/World/Windows 원복 계약 등 수정한 경로에 해당하는 최소 검사만 한다.
- 사소한 형식·경로·코드 오류는 원본 보존→국소수정→관련 테스트→같은 작업에서 진행. 전체 옛 회귀/새 범용 검증 프레임워크/장시간 준비 분석 금지. 실행 중 동시에 Python 분석 프로세스 띄우지 않음.

## 6. 실제시험 (별도 사용자 승인 후 **단 1회**)

위 2~5 범위의 안전 계약 및 집중 검증을 만족한 경우 **1회만** 실시한다. 기본 원칙: Town02/ClearNoon, junction188, Ego1 + NPC1, Ego 최고5km/h, NPC 최고10km/h, 정상요청 최대600, NPC 이동 simulation 시간 최대40s, 전체 런타임 기존600s/정리 예약20s. 새 Run/Session, WSL·CARLA 서버·SR 각각 최대1회, ROS2 peer/core·인지 worker 각1개, 공식 UAC Apply/Restore 최대 각1회, 실제 주행 자동 재시도0. 기존 Guard/Time 계약 그대로 사용. 별도 창 관찰 준비 질문·작동 완료 보고 대기는 하지 않으며 실제 UAC 승인은 정식 절차 사용.

**R83 전체 기능 PASS 조건 (모두 충족해야 함):**
A. NPC가 R82처럼 실제 적법한 junction 진입→충돌구역 통과→출구 차로 전체차체 이탈을 실측하며, Ego와 NPC가 정상 차로에 존재.
B. Ego가 단지 준비 제동만 한 게 아니라, **실제 원격 계산 양의 throttle/정상 apply/readback으로 1.0m 이상 전진**하고 속도>0.2m/s인 프레임을 기록. Ego는 junction/정지선 이전에 머묾; 최고5km/h, 신호 위반/충돌0.
C. 이동 중인 NPC의 서로 다른 신규 실제 RGB/Radar RISK 근거 3개 이상 및 tentative 연속성 2쌍 이상이 실제 DDS→원격 코어에 도달. 센서 표면 연속성이 객체 ID/이탈 증거는 아님.
D. 최소 한 번 Ego가 실제 이동 중인 시점의 신선한 RISK 때문에 **원격에서** 양의 base target이 정지 target으로 낮아지고, 원격 brake proposal이 실제 정상 control apply/readback으로 이어짐. 이후 Ego 실제 속도<=0.2m/s로 감소, 정지 상태>=1simulation s 유지. 단순 'UNKNOWN'·적색신호·고정 정지선 veto·별도 종료 full brake만으로 멈춘 것은 기능 전체 PASS 불가.
E. 모든 적용 명령·다음frame readback과 제어 owner 일치, 정상 cycle 최대0.2s, Abort 시 실제 제동 0.2s/guard0.05s; 초과/late/fault 동작은 그대로 별도 실패 처리. 안전 정리 및 World·Windows·WSL·Actor 완전 원복 확인.

전체 조건을 충족하지 못하면 `R83_EGO_APPROACH_YIELD_NOT_PASSED`로, 통과한 개별 기능(예: 실제 이동, remote stop, NPC traversal)은 별도로 기록한다. 충돌/신호/권한/소유권/원복 문제라면 즉시 안전 중단. 실제 R83 결과를 거짓으로 PASS 승격하거나 R82의 PASS를 수정하지 않는다.

## 7. 실행 증거 ZIP 및 최종 보고

실제 성공·실패·준비단계 중단 모두 새 통합 증거 ZIP 하나로 제공한다: 실제 Run/Session/승인/정식 UAC·명령/exit code, 시뮬레이션 clock별 Ego/NPC 궤적/속도/차체 footprint·junction/stop boundary·신호, NPC SR Action 상태/제어명령, raw RGB/Radar·GNSS/IMU 원본과 측정 frame, DDS request/response/Controller.step/phase ACK, base target/constraint reason/proposal, 정상 apply/readback, timeout/Abort, source config/test/helper 실행 당시 판본·hash, 변경 후 diff, 원복·독립 확인, HANDOFF·누락 목록. 특히 센서추론 RISK 시간과 Ego 제동 시작 시점의 인과를 빠르게 검토할 수 있는 단일 타임라인을 포함한다.

현재 수집/압축 도구를 재사용하고 ZIP CRC·파일별 SHA-256·최종 ZIP SHA-256·바이트/항목수를 보고한다. 대용량 관계없는 과거 자료·설치본 전체는 제외하고 참조 경로+해시로 연결한다. ZIP 생성보다 제동·자원 종료·원복을 우선한다. 실행 당시와 사후 수정판을 구분한다. Git commit/push, Notion 쓰기, R84 재출발 구현, 새 모델 설치/튜닝, 사용자의 새 승인 없는 추가 실제시험은 진행하지 않는다.

**최종 보고 맨 앞에는** Ego 전진거리/최고속도·전진 정상 control 횟수, NPC 교차로 완전이탈 여부, 신규 RISK/연속성, '실제 이동 중 위험으로 원격 제동' 여부와 최초 관련 요청/frame, 교차로 진입·신호 위반·충돌 0 여부, 정상 cycle/Abort/원복 판정, 증거 ZIP 경로/크기/해시를 명시한다.

이 프로젝트의 최우선 과제는 자율주행 **기능 구현**이다. 검사나 지시문 작성 자체를 성과로 대체하지 않는다.

---

## 2. Codex에 ZIP과 함께 전달할 직접 승인 메시지

첨부한 R83 지시문·참고 증거를 검토하고, 기존 R82 실제 교차로 원격 정지 성공 경로를 보존하면서 **Ego 저속 접근→위험 감지→원격 양보 정지** 기능을 구현해 주세요.

**R83의 제한된 실제시험 1회와 필요한 Windows 설정 적용·원복을 직접 승인합니다.** 새 Run/Session, Town02/ClearNoon junction188, Ego 최대5km/h·NPC 최대10km/h, 정상요청 최대600회, NPC 이동 simulation 시간 최대40초, WSL·CARLA 서버·ScenarioRunner 각 최대1회, ROS2 peer/core 및 인지 worker 각1개, 정식 UAC Apply/Restore 각 최대1회, 실제시험 자동 재시도0회를 승인합니다. 기존 정상주기/Abort 제동 0.2초, guard0.05초, 전체 runtime600초·정리20초, 단일 제어 소유권·교차로 진입 금지·신호 준수·원복을 유지하세요.

원격 제어 결과로 Ego가 실제 이동하고, 움직이는 NPC의 신선한 센서 RISK가 원격 목표속도와 제동 명령을 바꿔 교차로 전에 정지한 사실이 확인돼야만 전체 PASS입니다. UNKNOWN, 적색신호, 고정정지선만으로 정지했다면 별도로 기록하고 전체 PASS로 판정하지 마세요. 자동 재출발·Ego 교차로 진입은 금지합니다.

이미 성공한 오프라인·실제시험의 반복, 불필요한 관찰 준비 질문, 무관한 검증 체계 재구축을 하지 마세요. 사소한 오류는 같은 작업에서 수정하고 승인 범위에서 계속 진행하세요. 안전·권한·원복 문제가 발생하면 즉시 정리하고 추가시험 없이 보고하세요. 실제 UAC는 정식 절차로 요청하세요.

종료 후 실행 당시 소스·실제 센서/DDS/원격 제어·차량 이동·신호·안전·원복 결과와 원본 로그 전체를 통합 증거 ZIP으로 전달하세요. Git commit/push·Notion 변경·후속 R84 개발은 하지 마세요.
