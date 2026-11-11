# F01 road19 Windows 원복 전용 요청

**RESTORE_ONLY_ENTRY_PREPARED / RESTORE_NOT_EXECUTED_BY_CODEX.**

사용자 새 지시: “일단 원복절차 밟아줘.”

대상 Run은 `m4sr-live3-69adc78ee1a344d9901827464ec681fa`이다. 실제 주행은 약21.77m 이동·보행자 위험 감속/1초 정지 후 HOLD로 60simulation초 관찰을 마쳤다. 정상 요청/readback1173·최종 제동/Actor/World/서버 정리는 확인됐지만 자동 재출발/목적지 완료는 실패했다. Apply exit0, Restore UAC는 관리자 자식이 시작되지 못해 원복 미완료다. 기존 실패 원본은 그대로 보존한다.

이번에는 기존 `scripts/prepare_m4_diagnostics.ps1 -Action Restore`와 해당 Run의 `prepare-attempt-01/diagnostics-settings/before.json`을 사용한다. 새 원복 지시·백업·원복 소스·독립 readback·새 부모/자식 스크립트를 SHA-256으로 결속했다. 소진된 주행 승인이나 UAC Restore 영수증을 재사용하지 않는다. `recovery-request-consumed.json`은 새 원복 UAC1회에만 생성한다.

원복 범위는 백업에 있는 기존 CARLA 방화벽2규칙과 이 Run에서 생성한 CARLA 전용 WER 키뿐이다. 기존 스크립트의 동시 변경 거부, 프로세스/포트 검사, PersistentStore/ActiveStore 비교를 유지한다. 덤프 원본은 남긴다. Apply, CARLA/WSL/SR/DDS 시작, 주행 재시도, 다른 프로세스 종료를 하지 않는다. 별도 부모 프로세스의 기존 readback으로 원복을 다시 검증한 뒤에만 `RESTORE_AND_INDEPENDENT_READBACK_PASS`로 보고한다.

Codex에서 필수 `Get-CimInstance Win32_Process` 조회가 CIM 접근 거부로 실패했다. 이를 생략하거나 다른 경로로 우회해 원복을 실행하지 않았다. 사용자 PowerShell에서 같은 필수 검사를 통과해야 UAC를 요청한다. 이번 현재 Windows 상태의 원복 완료는 아직 확인하지 않았다.

오프라인 검사: PowerShell4파일 parse·기존 포트 분류4사례·실제 원복 함수의 record 경로만 검증 PASS. 운영354파일/Git index 및 기존 준비/실행 기록 해시 보존. UAC0·원복 실행0. 관련 근거는 `before-recovery.json`, `binding.json`, `offline-validation.json`이다.

일반 Windows PowerShell에 붙여넣고 UAC **예를 한 번** 누른다. OBSERVE 입력은 없다.

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-road19-live-05\recovery-01\restore-once.ps1'
```

완료까지 콘솔을 유지한다. 실패/취소 시 자동 재시도하지 않고 새 결과를 확인한다. 성공하면 원래 diagnostics-settings에 `restored.json`, 원래 준비 폴더에 `restored-readback.json`, 이 폴더에 새 원복 실행/자식/결과 기록이 추가된다. 기존 `admin-restore-result.json`, `execution-closed.json`, `network-result.json`의 실패 기록을 수정하지 않는다.
