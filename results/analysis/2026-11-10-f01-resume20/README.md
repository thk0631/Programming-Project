## 2026-11-10 08:15 KST F01 목표20 — 관리자 Apply 실패, 주행 미진입

**F01_RESUME20_ADMIN_APPLY_BLOCKED / DRIVING_NOT_RUN / RUN_CLOSED_NO_RETRY / M4_INCOMPLETE.** 사용자 실행 Run `m4sr-live3-3db62883c45648fe85a06abddd62f009`은 OBSERVE 게시·WSL holder/계획·UAC 자식 시작 후 Apply exit1로 종료됐다. `DIAGNOSTICS_APPLY_FAILED`, SessionExit=null; 공식 주행 세션 호출 전이며 runtime 결과가 없다. 아래 준비 당시 미사용/실행가능 문구는 과거 상태다. 이 Run과 명령은 다시 실행하지 않는다.

관리자 PID25872는 시작/exit1이 기록됐으나 최초 예외/stderr가 저장되지 않아 정확한 원인은 UNKNOWN이다. diagnostics-settings 디렉터리/백업이 없고 Restore도 호출되지 않았다. 방화벽 전후 파일 바이트 동일/WER 키 없음은 확인되지만 RESTORED_READBACK_PASS로 바꾸지 않는다. holder exit0/종료 확인과 최종 배포판 Running은 별개다.

종료 기록의 PID22784 local2000 관련2행은 포트2000~2002의 임의 TCP 연결 필터 결과이며 CARLA 소유로 확인된 항목이 아니다. 실제 CARLA 프로세스 목록은 비어 있다. 관리자 Assert-NoCarla가 이러한 연결을 차단하는 코드이므로 원인 후보지만, 실패 시점 예외/연결 스냅샷이 없어 확정하지 않는다. 임의 프로세스 종료·포트 검사 우회·UAC 재실행·새 Run 생성·주행 코드 수정·검사 재실행은 하지 않았다.

최소 후속 범위는 관리자 초기 예외 및 포트의 protocol/state/주소/소유자 기록 결손 보완이다. 기존 합성563/ACK1689와24검사 PASS는 유지하며 실제20km/h 인식/정지/재출발/목적지 성공으로 승격하지 않는다. 근거: `results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-02/actual-assessment.json` 및 같은 폴더 `prepare-attempt-01/` 원본.

---

# F01 목표20 · Ego1/walker1 · 센서 기반 재출발 · 목적지 관찰 준비

**F01_RESUME20_OFFLINE_CONNECTED / MANUAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE.**

새 선택 `remote_pedestrian_resume20_v1`의 공식 센서→독립 peer/core→단일 Controller→SR 적용/readback/ACK→위험 정지→센서 확인 재출발→목적지 정지→Q 종료 제동/정리를 오프라인으로 연결했다. 실제 CARLA/WSL/DDS/UAC를 실행하지 않았다. 이번 결과는 실제 고속 인식·물리 제동·재출발 PASS가 아니다.

새 Run: `m4sr-live3-3db62883c45648fe85a06abddd62f009`. 소스352/helper6, observation_ready=false, 승인 게시/claim/실행0. 기존 Run과 소진 승인은 재사용하지 않는다. 최종 콘솔 대조에서 경로 투영이 처음18m에 고정되는 결함을 발견해 고쳤다. 미게시 초안 `f01-resume20-live-01`은 SUPERSEDED로 보존했고, 수정판은 별도 새 Run의 `f01-resume20-live-02`다.

## 기준판 실제 결과 갱신

이전 준비 기록의 ACTUAL_NOT_RUN은 작성 당시 상태다. 이후 실제 Run `m4sr-live3-4e95b6f8bbf14540a2753572652e1789`의 `result.json`/`final-result.json`은 **DEBUG_OBSERVATION_COMPLETED / F01_FUNCTIONAL_OBSERVED**, formal_pass=false다. Ego 약3.672m, 보행자 약6.086m, 신규 위험→물리 감속/1초 정지→관측 소실 후 유지가 관찰됐다. 정상/Controller/apply/readback1171·ACK3513. 이 결과는 자동 재출발이나 완전한 단방향 횡단 성공이 아니다. 기존 원본과 문서 본문을 소급 수정하지 않았다.

P1A 목표20 Run `m4sr-live3-69555df531f64ad49b4ed20abd43bf57`의 약59.753m/목적지 정지와17.288~22.147km/h 변동·정속 유지 미달은 설계 참고일 뿐 F01 고속 성공으로 바꾸지 않는다.

## 선택 장면과 근거

Town02 **road12/lane-1**, 저장 `config/m1_route.json`의 s47~127, 길이79.999999m. `Town02.xodr`의 직선 s44.509841677~131.307487321와 CARLA.Map 로컬 재구성으로 경로 및 양측 보행 공간을 확인했다. CARLA Client/서버는 사용하지 않았다. [지도 근거](stored-map-proof.json), [제동 모델](geometry.json).

아래는 CARLA 좌표(m), 경로 지면 z=0 기준이다. XOSC 생성 높이 z=.5는 기존 준비·침하 확인을 거치며 실제 발바닥 높이를 뜻하지 않는다.

| 위치 | x | y | 경로 진행 |
|---|---:|---:|---:|
| Ego 출발 | 134.501373 | 105.448074 | 0m |
| 횡단 중심 | 90.501383 | 105.418144 | 44m |
| 목적지 | 54.501392 | 105.393661 | 80m |
| 보행자 시작 | 90.503764 | 101.918145 | lateral -3.5m |
| 반대편 보행 공간 목표 | 90.495942 | 113.418142 | lateral +8.0m |

Ego1/walker1만 생성한다. monitor=None은 정식 선택 계약이며 가짜 ID/무한 간격/숨겨진 차량은 없다. 센서5종(GNSS/IMU/RGB/Radar/Depth), 충돌 센서, spectator와 지도 Actor는 교통 참여자 수와 구분한다. 기존 두 차량 프로필은 변경하지 않는다. 기존 시나리오 식별자 `m4_town02_stationary_lead`는 Launcher 호환 식별자로 남지만 선택 XOSC의 lead entity/초기화/action을 제거한 뒤 hero1/walker1을 검사한다.

현재 서버의 점유 상태는 조회하지 않았다. 기존 단일 실행 내 **차량 생성 전에** 실제 Town02 재결속 및 vehicle/walker 목록을 검사한다. 외부 교통 참여자가 있으면 출발하지 않으며 다른 작업의 Actor를 destroy하거나 World를 reload하지 않는다.

## 속도·횡단·재출발 의미

- 자유주행 목표20/3.6m/s. 25km/h는 기록/사후 평가용 주의 기준이며 디버그 즉시 종료 조건이 아니다. 옛4/5 프로필과 전역 Controller/PI는 보존했다.
- 횡단지점까지30~34m, 실제 접근속도4.5~6.944m/s, TTC4~7.6초를 함께 만족할 때 SR가 보행자 이동을 시작한다. Ego1m/벽시계 지연을 사용하지 않는다. 속도 부족 등으로 창을 놓치면 횡단 성공을 꾸미지 않는다.
- 보행자1.2m/s, lateral -3.5→+8.0의 단방향. SR 도착 반경1m를 고려해 trajectory 끝은+9.0m 보행 공간 안에 놓고 선택 stop parameter가+7.85m 이상에서 정지시킨다. 실제 종료 위치/거리로 평가하며 순간이동·삭제로 길을 비우지 않는다. 첫 waypoint는 생성점과 동일하지 않아 SR 영벡터 정규화 오류를 피한다.
- 위험 판단은 기존 RGB person/Radar 생산기와 공통 conflict packet을 사용한다. GT Actor 위치는 배치·NPC 시작·독립 평가/감독 전용이다.
- 재출발은 별도 선택 `pedestrian_observed_resume_v1`. 위험 이후 센서 속도≤.2m/s 1초 정지, fresh RGB **전체 비절단 person box**의 Depth 지지 및 오차를 포함한 몸체 lateral 하한≥6.3m, 현재 Depth 전방 진행 공간 확보가 **연속 .5초** 확인돼야 한다. 전방 필요 거리는 max(6m, 횡단 잔여−차체 전방+3m)이다.
- Depth는960×720/FOV90, 장착(0,0,4m)/pitch−20°. 기존 packed-depth/지면 추정 구현을 재사용한다. 3프레임 안정 지면, 유한35m 전방 체적과 지면 지지, 센서 오차·pixel footprint를 검사한다. 체적 표본 간격은 종방향.2/횡방향.15/높이.15m다. 도시 전체 자유공간·완벽한 신체 분할·동일 객체 ID 추적을 증명한다고 주장하지 않는다. 이는 불확실성을 제한한 **센서 해상도 기반 silhouette 가설**이며 실제 정확도는 미검증이다.
- 소실·UNKNOWN·다중/모호한 person·잘린 몸체·가림·유효하지 않은 Depth는 정지 해제 근거가 아니다. 용량/계약 오류 latch도 해제하지 않는다. 재진입은 다시 제동하며 재출발 후에도 매 요청 전방 Depth 제한과 새 위험을 반영한다. 다른 base 정지원인은 min 제약으로 유지된다.
- 단일 `ScenarioCoreBridge`가 상태를 소유하고 같은 Controller.step만 요청당1회 호출한다. 재출발 목표는1m/s²로 복구하며 throttle 직접 주입은 없다. 경로 진행은 유지하고 기존 목적지 정지 정책을 사용한다. 옛 영구정지 `pedestrian_stop_hold_v1`은 별도 선택으로 보존한다.

20km/h 모델: 처리 지연.35초, 감속2m/s², 여유2m라는 **가정**에서 필요11.66049m/가용16.30084m/명목 여유4.64035m. 25km/h 모델 필요16.4869m로 동일 여유를 보장하지 않는다. 실측 감지거리/제동거리/지연은 이번 실제 관찰에서 평가할 항목이다. 기존 .2초 정상/.2초 Abort/.05초 guard는 완화하지 않았다.

## 운영 연결과 집중검증

`scenario_runtime` 선택 XOSC/단일 Ego 준비 → `scenario_sensors` 공식 GNSS/IMU/RGB/Radar/Depth callback/collector → 기존 conflict 생산기 + `ClearanceProducer` → strict `autonomy.scenario.pedestrian_resume.v1` → 독립 peer/core → `ScenarioCoreBridge`/`PedestrianObservedResume` → 기존 Controller → SR `PedestrianTrialActuation` → 다음 frame readback/END ACK → 기존 목적지 판정/디버그 관찰 → Q 또는 유한 시간 종료/최종 제동/소유 리소스 close.

**고유 Python15 + PowerShell9 = 24개 최종 PASS.** [검사별 원본 목록](verification-summary.json). 초기 fixture/구현 실패와 최종 검사 로그는 모두 보존했다. 이미 통과한 전체 프로젝트 검사는 반복하지 않았다.

| 직접 영향 검사 | 결과/근거 |
|---|---|
| 단일 Ego/walker 공식 생성/준비/센서/첫 정상 가속 | PASS, monitor 없음, 기존 Controller 양의 throttle |
| 저장 지도·시나리오 schema·20 목표·NPC 단방향 | PASS, 외부 교통 점유 차단 포함 |
| 접근→위험→정지→관측 해제→재출발→목적지→Q 종료/정리 | **563정상=Controller=apply=readback / ACK1689** |
| 합성 종단 운동 | 위험 시점20.06364km/h, 최고20.84353km/h, Ego79.78032m, 목적지앞.21968m/정지1초, walker11.400m |
| 경로 투영 보완 | 센서/코어 progress를 매 프레임 외부 위치와 대조, 횡단 후 ROUTE_CRUISE 확인; test-18 |
| 소실·모호한 분류·가림·Depth 무효·재진입·다른 정지원인 | 정지/재출발 금지 또는 재제동 PASS |
| source/frame/session/world/부모·혼합·stale | strict 경계 차단 및 기존 제동/소유 close PASS |
| 중복 요청·응답 지연/소실·소유자 중복·readback 불일치 | 실패 제동/관찰/정리 PASS |
| 32/33/100/중복 정규화 직접 영향 | 기존 지원 입력 PASS; 표현 불가 입력은 새 정책에서도 capacity stop latch |
| 영향 회귀 | 옛 F01 공식27/ACK81, P1A/P1E 공식 첫 요청, 기존3Actor 준비/초기 낙하, 오류 후 core close |
| 공식 평가기 | 기능 관찰 완료와 formal PASS/M4 완료 분리 PASS |
| PowerShell | 옛4/5 scope3 + 새20/no-monitor scope4 + 새 helper parse/최종 progress표시2 PASS |

종단 근거: [complete-flow.json](complete-flow.json). World/Actor/운동·RGB 검출 backend·센서 renderer·ROS Bus/시계는 **합성 외부 대역**이다. 운영 생성자·callback·생산기·codec·peer/core·Controller·apply/readback/ACK·종료 코드는 실제 코드다. 합성 운동은 적용된 throttle/brake에만 반응하며 기대 궤적이나 강제 속도를 주입하지 않았다. 실제 DDS, CARLA 물리, YOLO 정확도, 전체 SR 프로세스 정리는 이번 오프라인 PASS 범위가 아니다.

신규 생산기 오프라인 CPU6샘플 평균45.74ms/최대49.41ms는 실제 GPU/RPC/DDS 포함 .2초 처리시간 PASS가 아니다. RGB+Depth 원시 최대 예산 약7.75GB/1201프레임, 기존22GiB 디스크 gate 유지. 60simulation초/최대1201 정상 요청/association·로그 예산을 결속했다. 기능 완주 검사는 약28.15sim초에서 Q 정리를 검사했고, 60초 관찰 지속 자체의 기존 검사 근거를 재사용했다. 카메라는 완료된 SR 주기에서5Hz로 Ego 뒤9m/위7m, pitch−20° 추적하며 추가 tick/제어 writer는 없다.

## 수정 범위와 보존

운영 기존21파일 수정, 신규 운영/config5파일, 기존 검사1파일 수정 및 신규 검사3파일. [정확한 변경 목록](changes.json). 핵심 신규 파일은 `src/autonomy/pedestrian_resume.py`, `src/autonomy/scenario_pedestrian_resume.py`, `src/autonomy/adapters/pedestrian_clearance.py`, `src/autonomy/adapters/scenario_pedestrian_resume.py`, `config/scenarios/remote_pedestrian_resume20_v1.json`이다. 기존 factory/계약/bridge/actuation/준비/종료·승인 및 delivery allowlist를 선택형으로 연결했다.

기준584개 중562개 동일/22개 수정(검사1 포함). 기존 `.bash` bootstrap은 최초 스냅샷 열거 확장자 밖의 기존 파일이며 신규 생성으로 세지 않는다. Git index SHA 그대로, add/commit/reset/clean/push0. 과거 실제 원본을 변경하지 않았다. 마지막 표시 검증에서 발견한18m 투영 결함과 그때의 합성 결과는 `complete-flow-projection-defect.json`로 보존했고 후속3개 집중검사만 재실행했다. 게시 후용 verifier를 게시 전 호출한 파일 누락도 기록했으며, 승인 게시 없이 미게시 draft를 메모리 입력으로 사용해 파일 무결성 검사만 완료했다.

## 실제 실행 인계와 남은 조건

사용자는 일반 Windows PowerShell에서 아래 파일의 **한 줄 전체**를 실행한다.

`results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-02/POWERSHELL_COMMAND.txt`

같은 폴더의 `observe-once.ps1`은 해시/일회성 검사 → OBSERVE → 새 승인 게시 → 기존 `invoke_m4_live3_preparation.ps1 -Execute` → 기존 포트/환경/준비/UAC Apply → 단일 CARLA/WSL/SR 실행 → 콘솔 상태/추적 화면 → Q/Ctrl+C stop 요청 또는60sim초 종료 → 제동/readback/소유 프로세스·Actor·World/spectator 정리 → UAC Restore/독립 Windows readback → 기존 평가기를 연결한다. Q는 **PowerShell 콘솔에 포커스**를 둔 상태에서 누른다. 종료와 UAC Restore가 끝날 때까지 창을 닫지 않는다. 자동 재시도0, CARLA/WSL/SR 각각 최대1회다.

정식 사전 검사와 실제 장면 준비 gate 통과가 주행 조건이다. 현재 외부 점유/포트/WSL 주소·실제 센서의 가림/전체 몸체 검출·Depth 공간 관측·20km/h 처리기한·물리 정지/재출발/목적지·CARLA 화면 및 원복은 **ACTUAL_NOT_VERIFIED**. 센서가 이탈/공간을 증명하지 못하면 정상적인 결과는 정지 유지이며 가짜 재출발을 만들지 않는다. 기술적 오류는 제동 후 가능한 진단 관찰을 유지하되 서버 자체 장애까지 화면 유지를 보장하지 않는다. WSL 배포판 전체 상태와 시험 소유 프로세스 종료는 별도 기록하며 무관한 배포판을 종료하지 않는다.

실제 실행/승인 소진 없음: [새 준비 확인](preparation-final.json), [콘솔 검증](handoff-powershell-final.json). 전체 M4 미완료. 다른 기능을 자동 시작하지 않는다.
