**F01 실제 CARLA 주행시험을 지금 진행해줘. 이번 요청은 실행 절차 조사나 권한 진단이 아니라, 새 Run의 실제 단일시험 실행 요청이야.**

작업 폴더:\
`C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex`

최신 HANDOFF, F01 권한 차단 README, 기존 `scripts/invoke_m4_scenario_session.ps1`, `scripts/m4_live3_delivery.py`를 기준으로 진행해.

**실행 조건**

- 프로필: `remote_pedestrian_stop_live5_v1`
- 목표속도 4km/h, 감독 상한 5km/h
- Town02 기존 40m 경로, 보행자 1명, 기존 정적 monitor 유지
- 새로운 Run 및 승인 결속 생성. 이전에 차단된 Run과 승인 파일 재사용 금지
- CARLA·WSL·ScenarioRunner 각각 최대 1회 실행
- 자동 재시도·추가 시험 금지
- 기존 포트 검사, 2m 안전거리, 제동·시간 제한, UAC Apply/Restore 및 정리 절차 유지
- 기존 소스 수정, 기능 재개발, 전체 오프라인 검사 반복 금지

**권한 문제 처리**

Codex 실행환경에서 `sandbox_approval=false`로 차단된 명령을 다시 시도하거나 다른 도구로 몰래 우회하지 마.

대신 현재 사용자 계정의 일반 Windows PowerShell 또는 필요한 경우 사용자가 승인한 관리자 PowerShell에서 기존 공식 Launcher를 직접 실행할 수 있도록 준비해.

기존 스크립트의 실제 매개변수와 공식 승인·전달 절차를 확인한 후, 사용자가 그대로 복사해서 실행할 수 있는 **정확한 PowerShell 명령 전체를 제시해줘.** 존재하지 않는 매개변수나 스크립트를 추정하지 마.

Codex에서 정식으로 실행 가능한 경우에는 기존 Launcher로 바로 실제 단일시험을 진행해. Windows UAC 승인이 필요한 단계에서는 나에게 직접 승인받아.

Codex 실행 정책 때문에 직접 실행할 수 없다면, 권한 문제를 다시 진단하지 말고 사용자가 Windows PowerShell에서 실행할 정확한 명령을 제시해줘. 그 명령에는 기존 필수 검사와 원복 절차가 포함되어야 해.

실제시험은 필요한 정식 권한과 필수 사전검사가 통과한 경우에만 시작해.

**결과**\
실제 RGB/Radar 보행자 인식, 정지 요청, 제동 적용·readback, 실제 감속, 1초 정지 유지, 원복을 기존 평가기로 판정해줘.

실패하면 최초 실패 지점과 실제 원복 결과를 보존하고 자동 재시도하지 마.

이번 작업의 최우선 목표는 추가 진단 보고서가 아니라 **실제 F01 주행시험 1회 수행**이야.
