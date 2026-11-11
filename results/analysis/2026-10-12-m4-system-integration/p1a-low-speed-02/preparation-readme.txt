# P1A 새 저속 단일시험 준비 — 2026-11-07

**P1A_ACTUAL_READY_AWAITING_APPROVAL. 실제 자원 기동0, 운영 소스 변경0.**

- 새 Run/Session: `m4sr-live3-3872de9e2f694931a9c1821e842e9f4a`.
- 프로필 `remote_prepared_endpoint_v1` / `REMOTE_PREPARED_ENDPOINT`. Town02/ClearNoon road12/lane−1 약40m, Ego 최대10km/h, 목적지 정상정지. 기존 SR 소유 정차 monitor는 목적지 약40m 뒤.
- 최종 준비 폴더: 이 폴더의 `prepare-attempt-01/`. `prepare_m4_diagnostics.ps1 -ValidateRecordPathOnly`의 실제 허용경로 검사 PASS. 사후 수정된 공식 준비 진입점을 사용한다.
- 기존30검사는 재실행하지 않았다. 기존 사후 source manifest와 현행 운영323파일 일치, 공식 scope/source consumer 검사 PASS, 신규 helper6개 해시·형식·구문·Run binding 및 소스 메타데이터 확인. `prepared-source/`는 준비 시점 판본이며 실제 실행판 성공을 의미하지 않는다.
- 읽기 전용 공식 Launcher Plan: C/D reserve 충족, CARLA 프로세스/리스닝 포트0, M4Town02 설정 읽기 PASS. Windows 두 방화벽 규칙의 양 Store가 직전 원복 상태와 일치하고 앱별WER키 없음. 첫 제한된 도구의 포트조회 접근거부 로그는 보존하고, 정상 도구 권한의 읽기 전용 조회로 확인했다. 검사 조건이나 운영 코드는 바꾸지 않았다.
- `approval-draft.json`은 `execution_authorized=false`, `criteria_confirmed=false`, `diagnostics_ready=false`. 과거 승인 미사용, 새 실제 승인파일·소진 영수증·claim 없음. 관찰 상태는 NOT_CONFIRMED이며 기존 명시적 면제 경로를 사용한다.
- 새 승인 후에만 기존 공식 순서대로 네트워크/ROS환경 확인, UAC Apply/독립확인, CARLA/SR/DDS를 기동한다. WSL·CARLA·SR 각최대1회, peer/core/인지worker 각1개, UAC Apply/Restore 각최대1회, 정상1201요청/60simsec·600wall/정리20초, 자동재시도0. 제어/Abort0.2초·guard0.05초·단일tick·다음frame readback 유지.
- 정상 목적지 성공은 센서/GT 위치각0.5m 이내, 속도각0.2m/s 이하 연속1초, 실제 양의 이동, 정상 명령/readback 및 최종제동·정리에 의존한다. 실제 지도/센서/차량 동역학/Abort 제동은 이번 준비에서 검증하지 않았다.
- 승인 후 사용할 공식 진입점: `scripts/invoke_m4_live3_preparation.ps1 -RecordDirectory results/analysis/2026-10-12-m4-system-integration/p1a-low-speed-02/prepare-attempt-01 -Execute`. **아직 실행 금지:** 새 직접 승인 기록과 필수 UAC 시작 알림을 먼저 결속해야 한다.

다음 작업은 이 Run의 저속 단일시험에 대한 새 직접 승인이다. P1B·20km/h시험·다른 기능·Git 변경은 제외한다. 직전 실패 Run과 증거 ZIP은 보존한다.
