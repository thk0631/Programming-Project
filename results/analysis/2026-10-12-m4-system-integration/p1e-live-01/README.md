# 실제 결과 및 증거 — 2026-11-08

최종 `P1E_LOW_SPEED_ACTUAL_PASS`. 사용자 직접 승인에 따른 단일시험이며 추가 실행/자동재시도 없음.

| 관측 항목 | 실제 결과 |
|---|---|
| 선행차 | 실제 RGB/Radar 신규 측정132개. 이동·감속·정지·fresh departure 확인, GT 최고7.663km/h는 독립평가 |
| Ego | 총12.163m, 최고9.082km/h, 감속 후≤0.2m/s 정지1.050초, 재가속 후1.019m 추가진행 |
| 범퍼간격 | 초기9.997m, 최소3.277m, 정지구간3.277~3.294m |
| 원격제어 | DDS/Controller.step/consume/apply/다음frame264회씩·ACK792, frame86460~86723 |
| 시간 | 정상주기 평균73.630ms/p95 79.948ms/최대98.044ms; 요청생성~consume RTT 평균13.810ms/최대29.476ms |
| 안전 | 정상0.2초 위반0·Abort0, 마지막 throttle0/brake1 명령 다음frame 확인37.414ms |
| 원복 | 신규Actor0, 초기111 Actor ID보존, 동일World/설정/날씨/관찰자 복원, 전체소유프로세스exit0·강제종료0 |
| Windows/WSL | UAC Apply1/Restore1 exit0 및 독립방화벽/WER원복PASS. STOP LF/holderexit0, 최종UbuntuStopped |

중간 정상정지는 실제 양 차량/센서속도로 확인했다. 시험 마지막의 제동은 명령 API와 다음frame readback 증거이며, 별도의 두 번째 물리정지나 비상Abort 성공으로 표시하지 않는다. 정상 완료로 이번 단일 실행은 소진됐다.

명목 lead Action은 기존 XOSC 0/4/7/12초에2/.5/0/1.5m/s이다. 별도 SR 내부 Action 활성시각 기록은 없으므로 이 명목값을 실제 활성시각으로 대체하지 않는다. 실제 차량/센서 연속값과 원본 실행 XOSC를 보존한다. 정상 제어에는 GT 주입 없음.

`assessment.json`, `official-functional-assessment.json`, `moving-lead-control-timeline.json`, `request-timing.json`, `actual-original-manifest.json`, `actual-source/`, `independent-final-state.json`, `preservation-final.json`을 참조한다. 실행 소스334개와 사용테스트3개를 별도 보존했고 실행중/후 운영수정0이다. 실행 전 준비의 최초 fixture 실패와 ACCESS_DENIED 기록도 유지했다. 실제 단계는 추가검사 없이 승인된1회만 수행했다.

제출 범주ZIP 목록/해시는 `delivery/TABLE.md`, 전수 원본색인은 `delivery/BUNDLE_INDEX.json`. 압축은 전체 종료/원복 확인 이후 수행한다. 무결성PASS는 다른 기능이나 반복평가PASS를 뜻하지 않는다. 기존 P1A/C/D/E·R85·실패 원본 및 미커밋 작업을 보존했다.

---
아래 실행 전 준비 기록은 원문 그대로 보존한다.

# P1E 저속 실제시험 준비

READY_FOR_NEW_DIRECT_APPROVAL. 실제시험 아님. Run `m4sr-live3-28e911310ecc43df8e6ed46887614f33` / profile `remote_straight_moving_lead_v1` / scope `REMOTE_MOVING_LEAD_LIMITED`.

Town02/ClearNoon road12 lane-1, 기존 SR Ego/lead 각1. Ego상한10km/h(전역목표20 유지), lead FOLLOW_ACTIVE 이후0/4/7/12초에2/.5/0/1.5m/s. 초기범퍼gap9.5~10.5m·안전최소2m. 실제 이동/감속/양 차량 및 센서속도≤.2m/s 1초정지/gap2.5~4.5m/fresh departure/재접근1m를 순차 확인하고 final full brake 다음frame readback으로 종료. 시간만료는 성공 아님. GT는 독립 감독/평가, 정상 core입력은 기존 RGB/Radar/GNSS/IMU와v1 codec. controller/behavior/threshold 변경 없음.

한 Run: WSL/CARLA/SR 각1, ROS2 peer/core 각1·인지worker1. 정상601요청·30초simulation, 기존600초wall/정리20초, 자동재시도0. 정상/Abort.2초·guard.05초 유지. Windows172.29.80.1↔WSL172.29.86.81, 포트2000–2002 기존TCP/UDP 두 규칙·EdgeTraversal Block·앱WER Type1 Count2의 UAC Apply/Restore 각1 및 독립원복. 실제 주소가 다르면 확대하지 않고 차단.

## 다음 승인 후 공식 진입

`approval-draft.json`은 미승인(false)이며 실행 불가. 새 직접 승인을 기록한 후 기존 `m4_live3_delivery` 승인/관찰면제·검증·UAC 알림 절차를 사용한다. 관찰 여부는 미확인으로 유지한다. 최종 폴더는 `C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/p1e-live-01/prepare-attempt-01`. 공식 진입은 `scripts/invoke_m4_live3_preparation.ps1 -RecordDirectory <해당 폴더> -Execute`. 기존Run/권한/used/receipt 재사용 금지. 승인 전 호출 금지.

운영source334개와 helper6개는 manifest에 고정. `before.json`은 소스 메타데이터이며 Windows설정백업으로 대체 사용하지 않는다. 실제 설정백업은 승인 이후 기존 diagnostics-settings 절차가 생성한다. 실행 직전 source/helper 다시 확인, 준비 전/정리 후 기존해시계약 유지. 실제 지도check→SR유일NPCAction·동일World·WeatherGate·ActorPreparation·센서freshness→단일원격 Controller→apply/readback/ACK→종료/소유Actor/World/Windows/WSL 원복은 기존경로.

집중17고유PASS: Python12(13실행, 최초fixture world_restored누락FAIL1 보존), PowerShell5. 공식XSD검증 포함. 실제 API·DDS·주행·승인0. 최초읽기전용 Launcher 포트조회 ACCESS_DENIED는 정상 도구권한 절차로 읽기만 완료. 원복/프로세스/포트/디스크 readback PASS. WSL은 조회/기동하지 않았고 주소·ROS환경은 승인 후 확인한다. 예상성공·합성근거를 actual로 표시하지 않는다. 불필요한 전체검사/ZIP/다른기능개발 없음.

`test-01.txt`~`test-03.txt`, `powershell-entry.json`, `source-manifest.json`, `implementation.diff`, `before/`, `windows-readonly.json`, `launcher-plan-readonly.json` 참조. P1A/C/D/E 원본·미커밋·R85·Git HEAD/index 보존.
