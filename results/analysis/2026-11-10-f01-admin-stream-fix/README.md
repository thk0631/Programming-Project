## 2026-11-10 F01 관리자 로깅 충돌 수정·새 수동 실행 인계

**ADMIN_STREAM_FIX_FOCUSED_PASS / MANUAL_ENTRY_CONDITIONAL / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 직전 Run `m4sr-live3-97d74f453bc44d30b6d0b000b1060309`은 08:41:42 KST 관리자 로거의 동일 파일 다중 리디렉션으로 `System.IO.IOException / FileOpenFailure`가 발생했다. `invoke_m4_diagnostics_logged.ps1` 구 line82, SOURCE_APPROVAL_BINDING, MutationStarted=false, 설정 본체 호출 전이다. 이전 작업에서 추가한 로거 결함이며 26개 검사가 실제 리디렉션 호출을 빠뜨렸다. 원본과 소진 상태를 보존한다. 08:15의 더 이전 Run `3db628...` 최초 예외는 여전히 UNKNOWN이다.

운영 수정은 로거1파일뿐이다. 스트림을 한 번 병합하여 순차 기록하고 실제 ErrorRecord/최초 예외/exit/finally를 보존한다. 새 `tests/check_f01_admin_streams.ps1`로 옛 오류 실제 재현, 수정 후 6스트림, terminating/continuing 오류, exit7, 로그 쓰기 실패와 정리 등 고유6개 PASS. focused-01의 검사 변수 scope 충돌 실패도 보존하고 검사만 고쳐 focused-02에서 통과했다. Windows/UAC 대역 실행이 아니라 실제 PowerShell 스크립트 스트림 경계이며 대상 스크립트 내용만 무해한 fixture이다. 실제 관리자 설정 적용 성공으로 승격하지 않는다. F01 24검사/563주기/ACK1689는 기존 합성 근거 재사용, 재실행0. 운영353 중352동일, Git index 유지.

사용자 실행 중 저장된 08:41:04 KST Windows 조회: 마지막 부팅08:00:17, PID22784=Notion 네트워크 프로세스/생성08:09:53, 조회 당시2000–2002연결 없음. 방화벽 양Store 기준 일치/WER없음. 부팅은 두 Apply 실패보다 앞서지만 재부팅 인과는 입증되지 않았다. 연결이 재부팅을 넘어 유지됐다는 해석은 하지 않는다. 이번 실패 뒤 firewall unchanged/WER없음/holder exit0, 배포판 Running을 별도 기록한다. Restore 미호출이며 원복 PASS로 표기하지 않는다.

새 Run `m4sr-live3-b72c88deedc7499380155eba410cb7c2` source353/helper6, 승인 초안만 생성/OBSERVE 미게시/실제 실행0. `f01-resume20-live-04/observe-once.ps1`에서 현재 Windows 재조회→OBSERVE→공식 Launcher/UAC Apply→60sim초 관찰·Q 종료→소유 자원 정리/UAC Restore·독립 readback/평가를 기존 경로로 수행한다. Ego1/walker1/monitor없음, Town02 약80m/목표20/25주의/센서 위험정지·이탈확인 재출발·목적지/추적화면 불변. 모든 gate가 통과해야 실제 진입하며 실제20 주행 성공은 미검증이다. [상세·새 명령](results/analysis/2026-11-10-f01-admin-stream-fix/README.md). 아래 과거 기록을 보존한다.

---

수정·근거:
- 운영: `scripts/invoke_m4_diagnostics_logged.ps1`
- 집중검사: `tests/check_f01_admin_streams.ps1`, `focused-02/result.json` (6 PASS); 최초 fixture scope 실패 `focused-01/` 보존.
- `completion.json`: 실제 실패 상세, 사용자 Windows 조회, source/helper 검증, Git index 보존.
- 기존 Run03 `admin-apply-detail.json`, `current-environment.json`, `execution-closed.json`, `network-result.json`은 읽기만 했고 변경하지 않았다.
- 새 helper 검증은 미게시 승인 초안을 메모리에서 읽힌 것으로 수행했다. 승인/claim/실제 프로세스를 생성하지 않았다.

일반 Windows PowerShell에서 한 번만 실행하고 OBSERVE 및 UAC Apply/Restore를 직접 승인한다. Q로 정리를 요청하며 원복이 끝날 때까지 창을 닫지 않는다. 자동 재시도 없음.

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-resume20-live-04\observe-once.ps1'
```
