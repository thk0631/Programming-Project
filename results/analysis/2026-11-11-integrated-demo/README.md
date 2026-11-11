# 발표용 통합 주행 준비 — 연속 지도 경로 확보 / 실제시험 BLOCKED

2026-11-11 KST(2026-11-10 UTC). 사용자의 새 통합 개발 요청으로 이전 FUNCTIONAL_DEVELOPMENT_PAUSED 이후 필요한 작업만 재개했다.

**INTEGRATED_DEMO_PARTIAL / ACTUAL_ENTRY_BLOCKED / ACTUAL_NOT_RUN / M4_INCOMPLETE**

여섯 기능의 연속 통합 구현은 완료하지 못했다. 유효한 단일 지도 경로를 확보했고, live-10의 목적지 완료 후 불필요한 일반 제어 지속을 수정·검증했다. 이 결과를 여섯 기능 통합 PASS 또는 실제 주행 성공으로 해석하면 안 된다. 새 actual Run/승인/PowerShell 실행 명령은 발급하지 않았다. CARLA/WSL/UAC/실제 DDS를 시작하지 않았다.

## 1. 보존 및 변경 범위

수정 전 운영 소스·설정359개가 기존 완료 manifest와 일치함을 확인했다. 관련 검사/스크립트/README/HANDOFF 등620개 파일과 Git 상태5개 항목을 `BEFORE_INTEGRATED_DEMO.zip`에 보존하고 내부 파일별 SHA-256을 대조했다.

- 보존 ZIP SHA-256: `b005d19275ea3cb53cc4c5598c86cbc93d3c17e3efe39d654c29f1d5d0dc519f`
- Git index SHA-256: `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9`
- 상세 기준: `preservation.json`, `head`, `index.bin`, `status`, `worktree.diff`, `index.diff`.
- 기존 장기 보존본: `results/handoff/2026-11-11-functional-development-paused/archive-catalog-final.json`. 기존 ZIP과 실제 원본을 삭제/편집하지 않았다. 큰 원본 ZIP 전체 재검사는 반복하지 않았다.

운영 변경은 다음 두 파일이다.

| 파일 | 변경 |
|---|---|
| `src/autonomy/adapters/scenario_endpoint_runtime.py` | 관찰 모드의 종료 판단에도 기존 `normal_stop` 확인 결과 전달 |
| `src/autonomy/adapters/scenario_observation.py` | resume20의 확인된 목적지 정지 완료 시 기존 최종 제동·종료 경로 진입; 완료 원인 진단 추가 |

신규 파일:

- `src/autonomy/adapters/integrated_demo_candidate.py`: 실제 저장 Map의 topology/next 연결·차체·신호 근거를 대조하는 **실행 권한 없는 경로 후보** 어댑터.
- `config/scenarios/integrated_demo_candidate_v1.json`: 명시 corridor와 원본 해시. `default_enabled=false`, `actual_enabled=false`.
- `tests/test_integrated_demo_preparation.py`: 직접 변경 경로 집중검사.

기존 Controller, DDS/codec/phase/guard, P1C/P1D/P1E 정책, F01 one-shot/4초/보수적 정책, RGB/Radar/Depth 실장, live10 선택 설정, PowerShell/UAC helper는 변경하지 않았다. 운영359개 중357개는 바이트 동일하며 신규 운영/설정2개를 더한 현재 목록은361개다. 최종 상태는 `final-integrity.json`과 `current-source-manifest.json`을 참조한다. 이 manifest는 실제 실행 승인에 결속된 manifest가 아니다.

## 2. 실제 저장 지도 기반 연속 경로

CARLA 0.9.16의 로컬 `carla.Map`에 저장 Town02.xodr를 입력했다. Client/World/RPC 연결 없이 지도 API의 실제 topology와 Waypoint.next 연결을 사용했다. 새 XYZ 자동 생성 기능은 개발하지 않았다.

- 지도 SHA-256: `953c05f17def231239ffcadba3307628a82d0d335b67b4e29c3098f7aed1dd7d`
- 출발: road4/lane−1/s5, CARLA XYZ **(8.399082, 191.556091, 0)**.
- 목적지: road19/lane−1/s83, CARLA XYZ **(135.659302, 306.559509, 0)**.
- 길이: **236.888461m**. 475표본/474 next 연결, 6개 도로 간 topology 연결 확인.
- 표본마다 기존 실측 차량 bbox8점을 배치한 차로 검사 PASS, 최소 여유 **0.574003m**. 현재 실제 차량 생성·위치오차·연속 차체 운동의 실측 검증은 아니다.

| road/lane | 누적 경로 구간(m) | 지도상 역할 |
|---|---:|---|
| 4/−1 | 0~26.00 | 출발·신호465 접근 |
| 232/−1, junction188 | 26.50~38.36 | 우회전 약89.97도 |
| 8/+1 | 38.86~66.86 | 신호461 접근 |
| 92/+1, junction76 | 67.36~87.36 | 직진 연결 |
| 7/+1 | 87.86~135.36 | 선행차 배치 후보 직선·신호475 |
| 351/+1, junction349 | 135.86~153.49 | 좌회전 약89.98도 |
| 19/−1 | 153.99~236.89 | 보행자 횡단·목적지 |

보행자 횡단 중심은 기존 road19/s47, 누적200.888467m다. 시작(99.658123,310.047302,0.5), 끝(99.662021,298.547303,0.5). 한 방향 횡단 후보이며 **통합 XOSC Action은 미연결**이다. 선행차도 road7의47.50m 직선 배치 후보이며 이동·정지·재출발 Action 및 회전 전후 처리 미검증이다.

원본/계산: `candidate-route.json`, `candidate-assessment.json`, `waypoint-topology.json`.

초기 기존 GRP trace는131→92와385→351 등 실제 next 연결과 다른 junction 선택을 포함해 기존 canonical sampler가 거부했다. 연결불가능한 지도를 억지로 이어 붙이지 않고 실제 topology에서 위 명시 corridor를 선정했다. `route-probe*.json`, `route-diagnosis.json`은 실패 원본 그대로 보존했다. 초기 numpy import 실패는 해당 Python 프로세스의 기존 dependency 경로 추가로 해결했으며 설치나 환경 영구 변경은 하지 않았다.

## 3. 신호 근거의 범위

live10 실제 `endpoint-map-before-actors.json`에서 전체 신호 stop waypoint 기록을 찾았다. 원본 SHA-256 `11e7231b29ce847bb312e2942ec10214a39a1fa955336774fabc8880a7c6870e`를 결속하고 저장 Map과0.15m 이내 대조했다.

| 신호 | 실제 기록의 접근 차로 / s | 새 경로 누적 stop(m) | 남은 결손 |
|---|---|---:|---|
|465|road4/−1,20.292133|15.292133|램프 box 및 RGB ROI 결속 없음|
|461|road8/+1,7.662141|59.552751|과거 stop/lamp 있음; 현재 Actor/센서 재결속·새 접근 RGB 검증 필요|
|475|road7/+1,13.769808|121.815080|램프 box 및 RGB ROI 결속 없음|
|476|road19/+1,11.468084|선택 차로 밖|과거 API의 반대 차로 정지 경계 근거; 현재 World 재확인 필요|

신호 orientation만으로 비간섭을 선언하지 않았다. API stop waypoint는 도색 정지선 실측이나 실제 가시성 증거와 다르다. 처음에는 이전467/461 catalog만 읽어 stop도 미확인으로 분류했으나 live10 원본으로 정정했다. 최초 중간 분석은 `candidate-assessment-01-before-live10-stops.json`으로 보존했다. 최근 크래시한 정적 관찰 프로그램은 실행하거나 통합하지 않았다.

## 4. 여섯 기능 연결 상태와 실제 차단 원인

| 기능 | 기존 근거 | 이번 경로의 상태 |
|---|---|---|
|P1A|실제 경로 추종·목적지 정지 성공|연속 지도 경로 확보; 새 경로 실제 추종 미실행|
|P1B|20km/h 도달 실제 확인; 별도 정속 유지 기준은 미달|20km/h 설정 유지; 새 경로 속도 미검증|
|P1C|공식 센서/codec/core/Controller 합성 종단 PASS|465·475 lamp 결속 미완료; 현재 신호환경 준비 없음|
|P1D|좌/우 기존 공식 합성 종단 PASS|양 회전의 지도 연결·차체 표본 PASS; 새 경로 전체 제어 종단 미실행|
|P1E|저속 이동 선행차 실제 PASS|곡선 전체 경로에서 기존 직선 거리 계약이 차단; 구간별 활성 계약 미구현|
|F01|live10 실제 one-shot 보행자 대응·79.750851m 성공|기존 정책 보존; 새로운 복합 request/Action에 미연결|

다음 운영 조건은 우회하지 않았다.

1. `scenario_pedestrian.config()`의 `F01_LEAD_STRAIGHT_ROUTE_ONLY`: 기존 P1E 거리·상대속도 계약을 곡선 전체에 그대로 적용할 수 없다. `PreparedTurnPlan.constrain()`의 straight lead guard도 단순 profile 변경만으로 해결되지 않는다.
2. `scenario_pedestrian_resume.load()`의 road19/s3..83/161표본 exact 계약: 성공한 F01에 임의236.89m route를 넣지 않았다. 보행자 위치 산출의 시작 heading 사용도 국소 road19 heading으로 명시 결속해야 한다.
3. `ScenarioPedestrianResumeRequest`와 기존 `ScenarioPedestrianLeadRequest`는 별도 계약이다. 후자는 신호/회전/선행차와 **영구 정지** 보행자를 결합한 과거 구현이며, 이를 one-shot 재출발 통합으로 주장하지 않았다. strict codec·peer/core·reply proof·SR apply/readback 모두를 함께 연결할 새 명시 계약이 필요하다.
4. 통합 XOSC의 선행차/보행자 Action, 센서 부모/현재 신호 Actor, 종료 예산이 미결속이다. 60초 F01 관찰 예산을 긴 통합 경로에 무검증 재사용하지 않았다.
5. 현재 Windows 포트/프로세스 소유권 조회가 접근 거부되었다. WSL/DDS/방화벽/WER의 현재 상태는 UNKNOWN이며 과거 원복 PASS로 대체하지 않는다.

따라서 **단일 경로가 물리적으로 연결불가능한 것은 아니다. 공식 통합 구현과 센서/실행 결속이 아직 불완전하다.** 현재 BLOCKED를 사용자 승인만 받으면 풀리는 상태로 해석해서는 안 된다.

## 5. live10 목적지 이후 제어 지속 최소 수정

기존 EndpointTermination의 관찰 분기가 normal_stop 결과를 Observation에 전달하지 않았고, Observation은 Q 또는60simulation초만 기다렸다. 목적지1초 정지 이후에도 일반 명령을 계속 만들 수 있었던 직접 조건이다. live10 frame110023의200ms freshness 초과 지연 자체의 원인은 여전히 UNKNOWN이다.

이제 resume20 프로필에서 기존 `normal_stop_candidate()`가 확인된 경우(정상 적용·다음-frame readback/END ACK 및 목적지 정지 평가 후)에만 `DESTINATION_STOP_CONFIRMED`를 기록하고 기존 `DEBUG_OBSERVATION_COMPLETE` 최종 제동 경로로 전환한다. 이전 stop-only 관찰과 Q 우선순위는 유지한다. 새 tick이나 새로운 종료 Controller를 추가하지 않았다.

일반 주기 diagnostic-only, 명령 freshness200ms, ACK 제한, I/O 정체·Abort·guard는 그대로다. worker EXIT_TIMEOUT/DDS_CLEANUP_NOT_CONFIRMED의 실제 원인 해결을 주장하지 않는다. 합성 정상 종료 성공은 실제 DDS 프로세스 종료 보장이 아니다.

## 6. 집중검사 결과

고유 **7개 최종 PASS**. 총9실행=8PASS/1초기 fixture ERROR. 전체 프로젝트/과거 모든 Run 재생은 하지 않았다.

- 경로/차체/신호 결속1: 최초 catalog 기준 PASS 후 최신 live10 stop 근거를 반영하여 해당1개만 재검사 PASS.
- 목적지 종료 긍정/미확인/기존 stop-only/Q 경계2 PASS.
- 공식 F01 one-shot 전체 주행→목적지→자동 최종 제동1 PASS.
- ACK 누락/잘못된 readback/STALE_COMMAND_BEFORE_APPLY3 PASS.
- 변경 Python4개 compile 및 실제 테스트 import PASS.

공식 F01 수정 경로: 기존 sensor factory/callback→RGB/Radar/Depth producer→strict codec→독립 core 계약→단일 Controller→SR apply/readback/END ACK. **World·버스·시계·센서 영상 렌더·차량 운동은 합성**이다.

- 정상/Controller/apply/readback 각526, ACK1578.
- 합성79.781098m, 목적지1초 정지·기능 평가 complete=true.
- 종료 frame570, 최종 full-brake readback=true, 오류null.
- 목적지 완료 후 일반 요청 증가0; core/소유worker 정리 검사 PASS.
- 이 결과는 **F01_ENDPOINT_CHANGE_ONLY_NOT_SIX_FEATURE_INTEGRATION**이다.

초기 새 검사에서 기존 Rig가 이미 수행한 최종 tick/readback 뒤 tick을 한 번 더 요청해 `NO_SINGLE_BRAKE_TICK_PERMIT` ERROR. 보호를 완화하지 않고 검사 쪽 최종 readback을 실제 SR owner 순서로 수정한 뒤 해당 검사만 재실행했다. `focused-01.log`, `official-destination-first-fixture-error.json` 보존. 최종 근거 `focused-02.log`, `focused-03.log`, `focused-safety.log`, `official-destination.json`, `compile-result.json`.

## 7. 실행 환경 및 발표 범위

읽기 전용 조회 UTC2026-11-10T15:49:14.9906165Z: C:14.627GiB. TCP2000~2002 조회 및 Win32_Process 조회는 접근 거부. WSL을 시작하지 않았으며 현재 distro/DDS 상태는 조회하지 않았다. PowerShell/UAC/helper를 변경하거나 실행하지 않았다. 새 launcher/approval/source 결속도 준비 완료로 표시하지 않는다.

신규 실제시험0·재시도0·실제 각 기능 frame/최고속도/주행거리/충돌·차로이탈·정리 결과 모두 NOT_RUN. 기존 live10 기능 성공은 그대로 유지하되 `DEBUG_INCOMPLETE/formal_pass=false`도 보존한다.

발표에서 실제 성공으로 말할 수 있는 자료는 [PRESENTATION_EVIDENCE.md](PRESENTATION_EVIDENCE.md)에 구분했다. **여섯 기능 통합 실제 성공은 주장할 수 없다.**

## 8. 다음 작업의 정확한 범위

이 후보를 사용하려면465/475의 lamp/ROI 근거와 현재 stop/Actor 재결속 방법을 확보하고, 명시 복합 one-shot request/reply 계약·국소 직선 P1E 활성 범위·양 NPC의 SR Action을 연결해야 한다. 이어서 같은236.89m 경로의 공식 합성 종단검증과 실제 실행 gates가 필요하다. 기존 단일 기능 전체 검사를 반복하지 않는다. 현재 결과만으로 actual 실행 명령을 만들거나 과거 observe-once.ps1를 재사용하지 않는다.

현재361개 운영/설정 source manifest 파일 SHA-256: `4544ffb494170097622e5e973304106957a8cc17aa62b8fe6a50e08da8586267`. **새 actual Run과 결속되지 않은 오프라인 부분 완료 소스 기록**이다.
