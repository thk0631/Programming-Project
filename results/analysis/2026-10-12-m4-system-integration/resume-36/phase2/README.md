# M4 재개36 Phase 2 — 실제 Scenario DDS A163 PASS

**실제 Scenario DDS에서 재개28의 전체 정상 입력163개를 처리했고, 원본 명령·목표 및 direct Controller 상태를 모두 일치시켰다.** 2026-10-26 새 직접 승인으로 단일 세션을 수행했다. Phase1 결과와 이번 actual은 별도로 보존한다. B/C 및 CARLA–ROS2 실제 차량 통합은 NOT_RUN, M4 전체는 미완료다.

## 실행 및 계약

- Ubuntu-22.04 신규기동1, ROS2 자식2(core PID403 / peer PID404), DDS세션1, 재시도0. 실제 사례9.772604449초/상한40초. 환경감독 PID389, 유지 PID306. Windows launcher·환경감독·자식·유지프로세스 모두 exit0. 강제종료0/소유잔존0.
- 새 EntrySession `m4dds-entry-resume36-a163-7767f7bc53d5424cb7fae1066a53bf9b`.
- 새 DDS Run `m4dds-resume33-b9e4c5334a064fdfa68b7046fc20dbb6`, Session `scenario-smoke-4deec59e61b7450a8a09deb281858d13`. 기존 감독기 문자열 접두어만 유지하며 UUID·nonce·승인 모두 신규다. 승인 사용 기록과 순수 Plan의 `ENTRY_APPROVAL_USED_NO_RETRY` 거부로 재사용 차단 확인. 추가 WSL 호출이나 실제 재시도 없음.
- 실제 호출: `scripts/invoke_m4_scenario_dds.ps1 -ApprovalPath <이 폴더/approval.json> -OutputDirectory <이 폴더> -EntrySession <위 신규값> -ExecuteApproved`. 실행 인자 원문은 `phase2-invocation.json`, Python argv는 `phase2-entered.json`, 자식 argv는 `actual-01/*-born.json`에 있다. **이 명령/소진 승인을 다시 실행하지 않는다.**
- `/usr/bin/python3` 3.10.12, Ubuntu22.04.5/x86_64, ROS2 Humble/rclpy3.3.22/std_msgs4.9.2/FastDDS2.6.12/rmw_fastrtps_cpp6.2.10 확인. system Python과 기존 SR venv의 제한 import 모두 PASS; DDS 참여자는 시스템Python 자식2개뿐이다. SR/CARLA actual 호환 완료라는 의미가 아니다.
- 환경감독과 두 자식의 실제 `os.getcwd()`는 모두 `/mnt/c/Users/thk0631/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex`이며 기대ROOT와 일치. 실제 Python 대상은 일반 스크립트 파일이며 argv·working directory 검증 PASS.
- domain142 및 새 session namespace의 정확한 core/peer2 노드, 실제 HELLO1→READY1 확인. 기존 충돌 프로세스 없음, 종료 후 관련 프로세스 없음. ROS context/통신 객체 정리 PASS.

## 163개 검증

Frame112727~112889, CRUISE40→FOLLOW123, simulation time265.16983122751117~273.2698313482106초의 원본 순서 유지. 요청/응답 송수신 원문 각163개, Run/Session/World/Ego/Request ID·frame/time 일치. source/validity, Ego origins4개 및 LeadSelection 전체 근거도 wire와 원본이 일치한다. 기존 stride 관측81개 재사용은 과거 입력 자체의 내용이며 이번에 새 보간/재사용 정책을 추가하지 않았다.

- 기존 ScenarioCoreBridge DDS endpoint의 Controller.step163회, 요청당1회. 소비163회, 요청당1회. 정상 요청을 다음 요청 전에 소비하여 outstanding 최대1 유지.
- 원본 command/target163개와 DDS 결과 정확히 동일. peer의 독립 direct 참조 및 Phase1 기대값과도 동일. 전체 Controller 내부상태163개는 **direct 재계산**과 동일하며 과거 raw에서 실측한 상태라고 표현하지 않는다.
- 모든 reply는 `command_is_proposal=true`, `applied=false`, `actuation_enabled=false`. 차량명령 적용0. 오프라인 참조 코어 계산은 DDS core의 요청별 계산 횟수와 구분한다.
- 중복·누락·역행·ID/상태/명령 불일치0. 요청별 결과와 각 프로세스의 로컬 시각은 `per-request-verification.json`에163행으로 보존.

## 시간 실측

단위 ms. 평균/p50/p95/p99/최대는 같은 프로세스 monotonic 시계의 차분이며 percentile은 `(n-1)*p` 선형보간이다. 서로 다른 프로세스의 절대시각을 차감해 편도 전송지연으로 해석하지 않는다.

| 항목 | 표본 | 평균 | p50 | p95 | p99 | 최대 | 200ms 초과 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 요청 제출→유효 응답 소비 RTT |163|13.804824|13.751341|14.775594|15.153449|21.106045|0|
| 연속 요청 시작 간격 |162|50.094888|50.088159|50.121924|50.252157|50.288065|0|
| 실제 DDS publish 시작 간격 |162|50.081539|49.828007|53.155418|53.473890|60.073055|0|
| publish 시작→reply callback |163|5.784734|5.774763|5.920590|6.127119|6.494417|0|
| Core 계산 |163|2.638687|2.566037|3.241122|3.646002|4.534197|0|
| 응답 validation 시작→consume |163|0.967859|0.949278|1.213644|1.339772|1.403991|0|

요청 pacing 목표.05초는 유지했고 실제 publish 간격은42.230467~60.073055ms다. request 시작과 publish 사이 처리시간 때문에 두 간격의 분포가 다르다. RTT는 코덱·대기·코어·검증을 포함하며 publish→callback 값도 순수 네트워크 편도지연이 아니다. Core queue 평균.669597ms/최대1.215327ms, 요청→enqueue 평균1.925558ms/최대9.437290ms도 별도 보존.

HELLO publish 시작→READY 확인6.534904ms, peer graph-ready→READY11.169970ms. 이는 프로세스 시작/import/graph discovery 전체시간을 포함하지 않는다. 원본은 `timing-summary.json`, `actual-01/*-timeline.jsonl`, processing/roundtrips 배열에 있다.

모든163개 deadline=request_start+.2초, 소비가 deadline 이내. 기존 watchdog.2초/guard주기.05초 불변. 정상 처리 중 timeout·guard fault0. 실제 timeout 검출시각/검출지연은 발생하지 않아 null이며, 장애 주입 검증(C)은 NOT_RUN이다. .05초 검사 주기를 .2초 이내 대응 보장으로 표현하지 않는다.

## 종료와 보존

정상 IO/context/worker close, 부모의 자식 exit0 확인, Linux 관련/소유잔존0, Windows 소유PID 잔존0. 기존 STOP LF bytes[83,84,79,80,10] 수신, 유지프로세스 OWNER_STOP/exit0. WSL Stopped→Running→Stopped를 읽기 전용 목록으로 최종 확인했다. 타 사용자 프로세스 종료0, WSL shutdown0. CARLA/UAC/추론/차량적용/설치/시스템설정 변경0.

Phase1 전체 소스 manifest와 입력/기대값163개를 대조하고 기존66 PASS의 코드 상태 그대로 실행했다. 운영 소스 변경0, 기본smoke10·Controller·direct·센서·WeatherGate·codec·timeout 변경0. 이번 신규 기록용 prepare.py에서 load_samples의 `(samples,identity)` 반환을 리스트로 잘못 사용한 사전 분석 오류1건은 승인 파일/WSL/진입점 생성 전에 수정했다. `preparation-error-01.txt`로 최초 오류를 보존했다. 실제 실행 실패나 실제 재시도는 아니다.

V1 원문, 과거 V2·문서, Phase1 원본, 재개33 실패·34/35 결과·28 원본·기존 미커밋 작업 보존. HEAD `d5ee2cd3da9906111880d63cc96d5e5c07f30a13` 유지. 상세 해시/문서 추가 방식은 `preservation-check.json`, 현재 결과 해시는 `raw-manifest.json`. commit/push/Notion0.

이번 승인 소진·세션 종료. 다음 작업은 **B 실제 관측 간격 시험의 별도 범위와 실행 승인 검토**다. B/C 또는 CARLA 실제 통합으로 자동 확대하지 않았다. 과거19 FOLLOW NOT_PASSED,28 direct FOLLOW PASS 및 다른 OPEN 상태를 변경하지 않는다.
