# F01 road19 — UAC 취소 후 새 단일시험 준비

**NEW_SINGLE_TRIAL_PREPARATION_READY / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 사용자의 새 준비 요청에 따라 동일 완료 소스를 새 Run에 결속했다. 실행·WSL 시작·UAC 요청·CARLA/SR/DDS·승인 공개·claim 모두0. 현재 OS 상태 조회는 사용자 명령의 OBSERVE 전 필수 단계이며 이번 준비에서 새 조회를 하지 않았다.

- 새 Run: `m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e`
- 새 폴더: `f01-road19-live-03/prepare-attempt-01`
- 운영 **354개 전부 동일**, helper **6개** 새 Run/manifest 결속 PASS. 기존 entry/capture/release/check-entry 4개는 바이트 동일.
- helper manifest SHA-256: `3c38baaf8e34034d036cf0bc0741833f4faf2108caed3f7eb8067507e8a6daed`
- 새 사용자 지시 SHA-256: `34e888c5aa61a90a390a34bc9aed9f3e5b01b7e957297ce652f050b272cd9769`
- 파일/Windows Python import·소스/승인초안/helper 검증 PASS. PowerShell9개 구문·실제 승인검사 함수의 메모리상 대조·60초 초과 차단·admin finally 연결 PASS. 한글 포함 관리자 record 경로를 실제 검증 함수의 ValidateRecordPathOnly로 확인 PASS(Apply 실행 아님).
- 변경된 운영 코드가 없어 기존 road19 집중검사6개/종단563·ACK1689를 반복하지 않았다. 해당 근거는 `../2026-11-10-f01-road19/README.md`에 있다. 실제 가시성/렌더링/물리/DDS 성능은 여전히 실제시험에서 확인해야 한다.

이전 Run `m4sr-live3-12dcf6ae6f864246b0584a21c967a485`은 2026-11-10 16:17:55~16:19:57 KST UAC 요청 후 Windows의 '사용자가 작업을 취소했습니다'로 관리자 자식 PID를 얻지 못했다. Apply wrapper exit1, 실제 관리자 child exit는 null. CARLA session 미진입·승인 소진이며 재사용하지 않는다. 종료 기록상 방화벽 동일·WER key 없음·CARLA 프로세스/연결 없음, holder exit0·배포판 Running. Restore PASS라고 소급하지 않는다. 이전 폴더 원본 79개와 Git index 해시 동일을 확인했다.

사용자 실행 명령(새 Run 한 번만):

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-road19-live-03\observe-once.ps1'
```

읽기 전용 검사 통과 후 `OBSERVE` 입력. 이후 관리자 권한 UAC 창이 나타나면 **예**를 선택한다. 준비에 시간이 걸릴 수 있으므로 관찰할 수 있을 때 실행하고, UAC Apply와 종료 시 Restore 확인까지 창을 유지한다. Q/Ctrl+C는 안전 종료 요청이다. 최대60 simulation초·한 번·자동 재시도0. 같은 entry가 실패/소진되면 재실행하지 않는다. 이전 승인/현재상태 snapshot은 복사하지 않았다.

기존 road19/−1 s3→83·횡단44m·목표20/주의25·RGB/Radar/Depth·Controller·SR 단일tick·.2/.2/.05·정지1초/공간확인.5초·재출발/목적지·추적 spectator·Q/원복 조건은 그대로다. 안전조건 완화·road0 대체·정적관찰 프로그램 연결0. 소스를 변경하면 새 manifest 결속이 필요하다.
