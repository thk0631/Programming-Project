# F01 single preparation — ACTUAL_NOT_RUN

## 2026-11-09 F01 목표4·상한5 — 실행 전 권한 차단

**F01_TARGET4_LIMIT5_OFFLINE_PASS / ENTRY_PERMISSION_BLOCKED / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 이번 직접 실행 지시에 따라 F01 자유주행 목표4km/h와 sensor/GT 감독 상한5km/h를 분리했다. 전역20km/h·기존 Controller/PI·안전기한·NPC1m trigger/통로는 유지했다. 영향 검사 고유 Python3+PowerShell3=6개 최종PASS, 공식 합성 정상/Controller/apply/readback 각70·ACK210. 기존14개 전체/복합 전체 회귀는 반복하지 않았다. 초기 부분편집 fixture ERROR2 원본 보존·해당2개 재검증 완료.

새 Run `m4sr-live3-2fe1b6429fde46b5ada14a7852fe4ff5`, source346·helper6·직접 지시 원문 해시/유효 승인으로 정식 준비1회 호출. 19:58 KST Launcher `GetActiveTcpListeners` 접근 거부로 `LAUNCHER_PREFLIGHT_QUERY_FAILED` exit1. 읽기 전용 포트 조회의 정식 권한 상승 요청도 도구 정책 `sandbox_approval=false`로 자동 거절됐다. **WSL/UAC/CARLA/SR/DDS·실제 위험/제동/정지 모두0·NOT_RUN**, claim/실행 소진0, 실제 변경0·원복NOT_NEEDED(외부 현재 상태 독립확인 아님). 재시도0·우회0이며 이 준비 시도는 종료한다.

8파일 최소 수정, 시작581소스 중573동일. Git HEAD/index·기존 미커밋과 원본 보존. 실제 센서/물리/DDS 검증과 전체 M4 미완료 유지. 현재 차단은 사용자 일반 승인 부족이 아니라 정식 필수 조회가 금지된 도구 권한이다. 권한이 허용되는 환경의 새 후속 지시 전까지 실제시험·기존 준비 재사용·다른 기능을 자동 시작하지 않는다.

[최종 결과·변경 범위·오류 원본·실제 단계별 구분](results/analysis/2026-11-09-f01-target4-actual/README.md). 아래 과거 기록은 원문 그대로 보존한다.

---

