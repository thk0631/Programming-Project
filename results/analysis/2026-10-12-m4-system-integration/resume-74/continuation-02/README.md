# 재개74 continuation-02 — 현재 Windows 미복구 / PARTIAL

실제 정상 **0/3**, Controller.step·consume·정상 apply·readback·phase ACK **각 0**.
기능진단 v2 및 strict 0.2초 NOT_RUN, Abort 제동 NOT_EXERCISED. 새 프로세스/Actor/World 정리 NOT_RUN.

## 현재 독립 확인
2026-11-02 **17:48:23 KST**(08:48:23 UTC), PowerShell 7.6.5, 읽기 전용 조회 exit 0.
실제 운영 Get-RuleRecord를 사용하여 R73 before.json의 PersistentStore/ActiveStore 각각을 비교했다.
정확한 CARLA TCP/UDP 2개 규칙 × 2 Store **0/4 일치**. EdgeTraversal Block, local 172.29.80.1,
remote 172.29.86.81, local port 2000–2002가 남아 있다. 초기값은 DeferToUser/Any였다.
앱 WER도 Type1/Count2와 R73 dump 경로가 남았다(초기에는 키 없음). **NOT_RESTORED**.
17:20:14 과거 조회나 영수증 부재로 추정한 결과가 아니다. 사용자 실행 여부/과거 UAC 화면 표시 여부는 추정하지 않는다.
현재 restored.json/restored-readback.json 및 사용자 성공 출력도 없다. 그 부재는 독립 확인과 별도로 기록했다.

## 재사용 및 실행 경계
운영 소스 290개와 최종 테스트 3개 SHA-256은 continuation-01과 동일하다.
국소 4 + 연결 2 + 관찰면제 2 PASS를 재사용하고 **새 검사/소스 수정 0**.
REHEARSAL_STOP_BEFORE_RUNTIME_PROCESS/SESSION_EXIT_1은 의도된 대역 중단이다.
native WSL/Bash/rclpy/CARLA 전체 검증으로 확대하지 않는다. 과거 미보존 테스트 판본의 한계는 기존 누락 목록에 유지한다.

복구 미완료이므로 WSL/UAC Apply/Restore/CARLA/SR/DDS/추론 **모두 0회**, 새 actual Run/승인/소진 영수증 0.
재개74 기존 조건부 단일시험 예산은 미사용이다. 관찰 미확인과 명시적 면제 경로를 유지하며 재질문하지 않았다.
사용자에게 기존 백업 연결 원복 명령과 필요한 Set-Location을 안내했다. 자동 Restore/UAC 반복 없이 이 상태에서 종료한다.
실제 실행 결과가 없으므로 원격 제어/차량 제동/정상 종료 PASS를 생성하지 않는다. M4 INCOMPLETE.

## 전달물
`RECOVERY_ACTION.md`: 사용자 대화형 관리자 PowerShell에서 실행할 기존 명령 하나.
`windows-readback-current.json`: 현재 원문 비교값. `query-execution.json`: 실제 명령·exit.
`source-manifest.json`, `test-source-manifest.json`, `reused-evidence.json`, `preservation.json`.
새 ZIP: `package/CARLA_M4_R74_PARTIAL_CONTINUATION02.zip`; 해시·크기·CRC는 `package/INTEGRITY.json`.
이전 ZIP·R73 실패 원본·V1·과거 V2 본문·미커밋 소스는 보존한다.
