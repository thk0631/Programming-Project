## 2026-11-10 F01 관리자 Apply 최소 복구 — 새 사용자 실행 조건부 준비

**ADMIN_RECOVERY_FOCUSED_PASS / MANUAL_ENTRY_CONDITIONAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.** F01 운영 기능/Controller/목표20·기존24검사/합성563·ACK1689는 보존하고 재실행하지 않았다. 기존 운영2파일(`prepare_m4_diagnostics.ps1`, `m4_live3_delivery.py`)과 신규 관리자 기록 wrapper1개만 변경했다. 관리자 첫 ErrorRecord/InnerException/파일·줄·단계/변경 시작 여부/stdout·stderr·exit를 설정 백업 생성 전부터 기록한다. 로그 실패는 기존 원복 finally를 방해하지 않는다. remote-port-only/명시 Closed와 로컬 Listen·Bound·활성/불명확 바인딩을 구분하고 후자는 계속 차단한다. 기존 CARLA 소유권/포트/방화벽/원복 보호 유지, kill·우회0.

직접 영향26사례 PASS(포트·기록15/기존 부분적용 rollback5/delivery1/읽기전용 진입gate5). 기존350운영소스 동일·Git index 보존. 실패 `3db628...`의 관리자 최초 예외는 여전히 UNKNOWN. 사용자가 개발 중 PC 재부팅을 보고했으나 현재 CIM 조회는 Boot/PID22784/TCP/UDP/IP/방화벽에서 접근 거부됐다. WER 키 없음만 확인했으며 우회/반복하지 않았다. 실패 당시 주소/라우팅 일치와 현재 상태를 혼동하지 않는다. 재부팅 인과·현재 PID 정체/생성 시각은 UNKNOWN이다.

새 Run **`m4sr-live3-97d74f453bc44d30b6d0b000b1060309`**, source353/helper6, OBSERVE 미게시/실행0. 사용자 명령: `results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-03/POWERSHELL_COMMAND.txt`. 먼저 사용자 일반 PowerShell에서 부팅/PID 생성시각·포트·IP·방화벽/WER를 읽기 전용 수집하고 오류/불일치면 OBSERVE·WSL·UAC 전에 중단한다. 통과해야 OBSERVE/UAC 및 기존 단일시험1회·60sim초/Q·종료·원복으로 이어진다. 현재 Windows 환경과 실제 주행 성공을 미리 PASS로 보지 않는다. 과거 Run/승인 재사용 금지. [수정·검사·잔여 UNKNOWN·새 실행 인계](results/analysis/2026-11-10-f01-admin-recovery/README.md). 아래 과거 원문은 보존한다.

---

