## 2026-11-02 — M4 재개67: 반복 소스검증 경계 수정 / 실제 승인 대기

**OFFLINE_READY_PENDING_ACTUAL_APPROVAL**. Live3 core/peer 요청별 전체파일 검증을 READY 이전 및 자원정리 이후 checkpoint로 이동했다. SessionSourceCheckpoint 메모리 권한/manifest/binding 검사는 요청마다 유지하고 .2초 정상/Abort 기한은 불변이다. runtime 3파일+준비예산1파일 최소변경, 신규검사2파일. 기존 준비 cap3만 허용하던 검사를1~3의 더 엄격한 예산도 허용하게 보완해 이번 준비/WSL 각1회 후보를 구성했다. 기본direct/Controller/모델/phase기준 변경0.

집중 **30고유 PASS/0FAIL/0ERROR**,16+14 각첫실행. 실제Python 코어 대역3주기 step/consume/apply/readback각3·ACK9, 잘못된binding·중복/지연응답·Abort/제동후정리·source불일치·helper원시바이트·단일예산 검증. 대역은 CARLA/DDS actual이 아니다. R66의 정확한 해시시간은UNKNOWN, Windows 실제1회112.338ms와 가상250ms IO 병목 재현을 구분. coreexit1은 deadline실패 전달로 보존; 정상으로 위장하지 않음.

무결성 차이: active중 디스크를 읽지 않으므로 파일변경 즉시검출/변경후복원 검출은 보장하지 않는다. 실행 중 소스동결이 필요하고 종료 후 변경발견은 전체FAIL. 불변 실행사본/OS잠금 아님. 다음 사용자 승인에 이 차이를 명시한다.

새 후보Run `m4sr-live3-0eab3edcdebf4de3bf3b878c7d86db74` / execution_authorized=false·observation_ready=false, 승인·소진0. 실제 WSL/UAC/CARLA/DDS/추론0, 정상3주기 actual NOT_RUN·제동 NOT_EXERCISED. 재개66실패·62실패·기존28직접FOLLOW/56C7/50DDS 당시범위 유지. M4 INCOMPLETE. 다음 하나: 재개67 지시6절에 따른 **소스동결 조건의 무가속3주기 단일 실제시험 직접 승인 및 관찰준비 확인**. 승인 후 같은 작업의 기존공식진입점으로 이어간다.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-67/README.md`, ROOT_CAUSE.md, implementation.diff, test-summary.json, source-manifest.json, preservation.json, prepared-entry.json. Git/Notion/설치0·V1/과거본문/미커밋 보존.

---


## 기능별 상태

|기능|상태|범위|
|---|---|---|
|M3 신호/센서 기반 FOLLOW/Urban Endpoint|ACTUAL_PASS|각 과거 제한시험 범위, 전체ODD 보장아님|
|M3 PI 속도성능·35km/h|INCOMPLETE|C1~3FAIL/C4 actual미검증·PAUSED|
|M3 환경B 차선변경|OFFLINE_ONLY|관측Adapter offline, CLEAR/실제EXECUTE 미준비|
|M4 DDS A/C 및 기존phase 지속성|ACTUAL_PASS|당시 승인/소스/시험별 범위|
|M4 SR 직접 센서FOLLOW|ACTUAL_PASS|재개28, ROS2 미포함|
|M4 CARLA–ROS2 정상3주기|INCOMPLETE|R66 0/3, R67 actual NOT_RUN|
|M4 R67 검증위치 수정|OFFLINE_ONLY|30 PASS, 실제효과 미검증|
|M5 반복평가·최종제출|INCOMPLETE|과거 누적시험을 최종완료로 환산하지 않음|

목표:11/9~15 구현률80%는 목표일 뿐 달성률을 파일/검사개수로 산출하지 않음.
