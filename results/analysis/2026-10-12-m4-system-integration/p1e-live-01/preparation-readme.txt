# P1E 저속 실제시험 준비

READY_FOR_NEW_DIRECT_APPROVAL. 실제시험 아님. Run `m4sr-live3-28e911310ecc43df8e6ed46887614f33` / profile `remote_straight_moving_lead_v1` / scope `REMOTE_MOVING_LEAD_LIMITED`.

Town02/ClearNoon road12 lane-1, 기존 SR Ego/lead 각1. Ego상한10km/h(전역목표20 유지), lead FOLLOW_ACTIVE 이후0/4/7/12초에2/.5/0/1.5m/s. 초기범퍼gap9.5~10.5m·안전최소2m. 실제 이동/감속/양 차량 및 센서속도≤.2m/s 1초정지/gap2.5~4.5m/fresh departure/재접근1m를 순차 확인하고 final full brake 다음frame readback으로 종료. 시간만료는 성공 아님. GT는 독립 감독/평가, 정상 core입력은 기존 RGB/Radar/GNSS/IMU와v1 codec. controller/behavior/threshold 변경 없음.

한 Run: WSL/CARLA/SR 각1, ROS2 peer/core 각1·인지worker1. 정상601요청·30초simulation, 기존600초wall/정리20초, 자동재시도0. 정상/Abort.2초·guard.05초 유지. Windows172.29.80.1↔WSL172.29.86.81, 포트2000–2002 기존TCP/UDP 두 규칙·EdgeTraversal Block·앱WER Type1 Count2의 UAC Apply/Restore 각1 및 독립원복. 실제 주소가 다르면 확대하지 않고 차단.

## 다음 승인 후 공식 진입

`approval-draft.json`은 미승인(false)이며 실행 불가. 새 직접 승인을 기록한 후 기존 `m4_live3_delivery` 승인/관찰면제·검증·UAC 알림 절차를 사용한다. 관찰 여부는 미확인으로 유지한다. 최종 폴더는 `C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/p1e-live-01/prepare-attempt-01`. 공식 진입은 `scripts/invoke_m4_live3_preparation.ps1 -RecordDirectory <해당 폴더> -Execute`. 기존Run/권한/used/receipt 재사용 금지. 승인 전 호출 금지.

운영source334개와 helper6개는 manifest에 고정. `before.json`은 소스 메타데이터이며 Windows설정백업으로 대체 사용하지 않는다. 실제 설정백업은 승인 이후 기존 diagnostics-settings 절차가 생성한다. 실행 직전 source/helper 다시 확인, 준비 전/정리 후 기존해시계약 유지. 실제 지도check→SR유일NPCAction·동일World·WeatherGate·ActorPreparation·센서freshness→단일원격 Controller→apply/readback/ACK→종료/소유Actor/World/Windows/WSL 원복은 기존경로.

집중17고유PASS: Python12(13실행, 최초fixture world_restored누락FAIL1 보존), PowerShell5. 공식XSD검증 포함. 실제 API·DDS·주행·승인0. 최초읽기전용 Launcher 포트조회 ACCESS_DENIED는 정상 도구권한 절차로 읽기만 완료. 원복/프로세스/포트/디스크 readback PASS. WSL은 조회/기동하지 않았고 주소·ROS환경은 승인 후 확인한다. 예상성공·합성근거를 actual로 표시하지 않는다. 불필요한 전체검사/ZIP/다른기능개발 없음.

`test-01.txt`~`test-03.txt`, `powershell-entry.json`, `source-manifest.json`, `implementation.diff`, `before/`, `windows-readonly.json`, `launcher-plan-readonly.json` 참조. P1A/C/D/E 원본·미커밋·R85·Git HEAD/index 보존.
