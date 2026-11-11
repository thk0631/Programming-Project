## 2026-11-10 08:15 KST F01 목표20 — 관리자 Apply 실패, 주행 미진입

**F01_RESUME20_ADMIN_APPLY_BLOCKED / DRIVING_NOT_RUN / RUN_CLOSED_NO_RETRY / M4_INCOMPLETE.** 사용자 실행 Run `m4sr-live3-3db62883c45648fe85a06abddd62f009`은 OBSERVE 게시·WSL holder/계획·UAC 자식 시작 후 Apply exit1로 종료됐다. `DIAGNOSTICS_APPLY_FAILED`, SessionExit=null; 공식 주행 세션 호출 전이며 runtime 결과가 없다. 아래 준비 당시 미사용/실행가능 문구는 과거 상태다. 이 Run과 명령은 다시 실행하지 않는다.

관리자 PID25872는 시작/exit1이 기록됐으나 최초 예외/stderr가 저장되지 않아 정확한 원인은 UNKNOWN이다. diagnostics-settings 디렉터리/백업이 없고 Restore도 호출되지 않았다. 방화벽 전후 파일 바이트 동일/WER 키 없음은 확인되지만 RESTORED_READBACK_PASS로 바꾸지 않는다. holder exit0/종료 확인과 최종 배포판 Running은 별개다.

종료 기록의 PID22784 local2000 관련2행은 포트2000~2002의 임의 TCP 연결 필터 결과이며 CARLA 소유로 확인된 항목이 아니다. 실제 CARLA 프로세스 목록은 비어 있다. 관리자 Assert-NoCarla가 이러한 연결을 차단하는 코드이므로 원인 후보지만, 실패 시점 예외/연결 스냅샷이 없어 확정하지 않는다. 임의 프로세스 종료·포트 검사 우회·UAC 재실행·새 Run 생성·주행 코드 수정·검사 재실행은 하지 않았다.

최소 후속 범위는 관리자 초기 예외 및 포트의 protocol/state/주소/소유자 기록 결손 보완이다. 기존 합성563/ACK1689와24검사 PASS는 유지하며 실제20km/h 인식/정지/재출발/목적지 성공으로 승격하지 않는다. 근거: `results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-02/actual-assessment.json` 및 같은 폴더 `prepare-attempt-01/` 원본.

---

