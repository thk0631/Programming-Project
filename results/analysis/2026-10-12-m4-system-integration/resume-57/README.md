# M4 재개57 — live3 runtime 연결 / LIVE3_OFFLINE_PARTIAL

1. 운영 코드에 Live3PhaseRuntime.bind/create_session/session_options, 별도 profile·source/world binding, 공통 DDS service factory와 IntegratedRunner 선택·세션 생성 연결을 구현했다.
2. 새 관측을 매 프레임 생성하는 외부 센서/ROS/World 대역에서 기존 Session→원격 Core→Actuation→다음 frame readback→END3→terminal을 통과했다. **실제 센서·DDS·차량은 NOT_RUN**이다.
3. 실제 세션 고정 수명 전달, 별도 sealed live 권한, 실제 owned core child/Context 생성과 actual launcher dispatch는 아직 닫혀 있다. C7 authority/40초를 이 용도로 사용하지 않았다.
4. **다음 실제 실행 승인만으로 즉시 실행할 수 없다.** 아래 정확한 연결 구현과 수명계약 확정이 먼저 필요하다. 전체 재감사나 C7 재실행을 제안하는 것이 아니다.

## 구현·검증
운영 기존3파일 수정 + 신규1파일; 테스트 fixture1 수정 + 신규1파일. 정확한 경계는 CONNECTION_IMPLEMENTATION.md, 증분 원문은 implementation.diff.
새 프로필 `phase_brake_only_live3_v1`은 기본 비활성. 외부 API 대역의 명시적 runtime 주입으로만 검사한다. actual 승인 파일/Run 영수증 생성0.

고유29개 최종 PASS. 시험 메서드 실행59(첫29+환경수정후29+오류검사1), 중복실행30. 최초2 PASS/28 error events(27개 고유검사; 1개는 본문·tearDown 오류 둘 다), 다음28 PASS/1 assertion FAIL, 최종 해당1 PASS. 첫 오류와 수정 전 기대값은 test-run-01/02에 보존.
- 첫 오류: 기본 Windows Temp 접근 거부, 기존 NORMAL3 검사에 필요한 M4_OFFLINE_EVIDENCE 누락. 테스트 프로세스의 TEMP/TMP/TMPDIR만 프로젝트 내부 temp-local-02로 지정하고 증거 경로를 제공했다. 전역 설정/ACL 변경0. 기본 Temp 문제를 해결했다고 주장하지 않는다.
- 두 번째 오류: 한 번에 한 callback을 처리하는 대역에서 첫 정상 reply는 duplicate 도착 전에 소비될 수 있었다. 잘못된 zero-consume 기대를 원래 at-most-once 계약에 맞춰 수정. 다음 frame/END 처리 후 duplicate가 다음 요청을 차단하고 step1/consume1/apply1을 유지함을 확인했다. 운영 기준 변경0. 이 검사만 다시 실행했다.

3주기 원본은 test-run-02/pipeline-evidence.json의 NORMAL3(index18)와 뒤따르는 live3 test 종료행. live3-three-cycle-evidence.json은 그 파생 사본이다.
- synthetic frame201/202/203 → readback202/203/204, 각각 step/consume/diagnostic apply/readback3, ACK9.
- proposal throttle1/brake0 보존, 최종 apply throttle0/brake1, 양의 명령0. 정상 FOLLOW requests0.
- bootstrap3 + 정상3 + terminal1 = SR 대역 tick7. terminal은 Abort와 구분, 단일 stop/owned child stop. 실제 물리 정지시간 검증이 아니다.
- INVALID/stale/provenance/World/Ego 혼합, duplicate/ACK소실/reply소실/coreexit/native진행불명, WeatherGate와 종료/소유권 검사 포함.
- owner/world 오류에서 제동 readback NOT_VERIFIED 또는 cleanup-before-confirmation 기록은 정상 성공으로 바꾸지 않았다. 테스트 PASS는 의도된 차단 확인이다.
- IntegratedRunner 실제 클래스의 session/ActorPreparation/WeatherGate/Actuation 생성도 별도 검사하고 로컬 Controller 생성 금지를 확인했다. 3주기 검사는 센서 lease 대역을 사용한다. 실제 GNSS/RGB 변환·추론을 실행했다는 뜻이 아니다.
- legacy 직접 경로, 기존 offline 조립, 기존 phase NORMAL3/actual권한 차단 관련6검사 포함. 289/threaded163/저장163/C7 actual 재실행0.

## 보존·판정
HEAD/main `987261d0b15b31b66ab7511c5124231ab39844e8` 유지. 변경 전 원문·hash before/, before-state.json. 이전 체크포인트를 새로 복제하지 않았다.
재개55 전환 전 및 재개56 원본과 V1 합계346파일 SHA 보존. 과거52/53FAIL·54원본간격NOT_PASSED·56C7 actual7/7·28direct actual PASS는 각 당시 범위 그대로다. 새 actual 결과로 소급하지 않는다.
이번 WSL/ROS2/DDS/CARLA/RPC/추론/UAC/설치/시스템변경/Git commit·push/Notion 0. CARLA–ROS2 NOT_RUN, M4 INCOMPLETE.
