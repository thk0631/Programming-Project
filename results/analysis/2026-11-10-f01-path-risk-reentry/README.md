# F01 road19 — OBSERVE 오입력 후 새 진입 준비

**NEW_SINGLE_TRIAL_PREPARATION_READY / ACTUAL_NOT_RUN.**

사용자는 OOBSERVE를 입력했다고 보고했다. 이전 Run `m4sr-live3-0bbb32806c3544c499a38521fc2d43ed`의 기록은 2026-11-10T08:35:14Z 읽기 전용 환경 검사 PASS까지이며, operator-confirmation/승인 발행/Launcher 준비/claim/실제 Run 폴더가 없다. 입력 자체의 콘솔 원문은 저장되지 않았으므로 사용자 보고와 파일 근거를 구분한다. 승인 전 중단이며 실제 주행을 다시 시도한 것이 아니다. 기존 환경 snapshot의 재사용 방지 때문에 새 진입을 준비했다. 기존20파일의 해시를 보존했다.

- 새 Run: `m4sr-live3-69adc78ee1a344d9901827464ec681fa`
- 새 진입: `f01-road19-live-05/observe-once.ps1`
- 운영354파일 모두 직전 완료판과 동일. Git index 동일. 새 source 수정0·전체 기능 회귀 반복0.
- Source manifest: `../2026-11-10-f01-path-risk/verified-source-final.json`와 새 `prepare-attempt-01/approval-awaiting-operator.json`의 source_manifest가 동일.
- helper6 SHA/새 Run/선택 road19 결속 PASS. 새 Windows Python 파일/import 검사 PASS, PowerShell9파일 parse·메모리상 실제 승인 함수·60초 초과 거부·관리자 finally 결속 PASS. 관리자 record 경로만 검증 PASS(실제 Apply/UAC 아님).
- helper manifest SHA-256: `d846f19791d3276858a0cd7b3481b557b3df89646e6635f8b478f347d9bee1b8`
- 승인 미발행·claim0·실제 CARLA/WSL/SR/DDS/UAC0. 현재 Windows 상태는 이번 Codex 작업에서 조회하지 않았으며 새 명령에서 OBSERVE 전에 다시 조회한다.

경로 위험 기반 재출발 구현, 원본 재처리, 집중6PASS·공식 합성490/ACK1470 및 road12 미확인 후보 HOLD라는 한계는 [직전 완료 보고서](../2026-11-10-f01-path-risk/README.md)를 그대로 적용한다. 성공 원본·실패·크래시 기록은 수정하지 않았다.

일반 Windows PowerShell에서 새 명령을 한 번 실행한다:

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-road19-live-05\observe-once.ps1'
```

환경 검사 통과 후 **OBSERVE**를 정확히 입력한다. UAC Apply/Restore의 예를 각각 확인하고, 재출발 후에도 목적지 도착·1초 정지까지 관찰한다. 최대60 simulation초, 자동 재시도0. Q/Ctrl+C는 안전 정리 요청이며 원복 확인까지 창을 유지한다. 이전 live-04 명령은 다시 실행하지 않는다.
