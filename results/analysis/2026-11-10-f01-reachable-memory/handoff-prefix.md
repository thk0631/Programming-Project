## 2026-11-10 F01 live-06 소실 대응 — 운영 보완 / 실제시험 BLOCKED

**REACHABLE_MEMORY_PARTIAL / FUNCTIONAL_REGRESSION_NOT_PASSED / BLOCKED / ACTUAL_NOT_RUN_THIS_TASK.** 최근 actual `m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809`는 116604·116684 두 번 재출발 후 H6 소실 HOLD, 목적지 미완료·사용자 STOP으로 종료했다. 원본 최종정리 및 별도 Windows readback PASS(19:03:58 KST), 당시 WSL 최종 Stopped는 미검증이다. 아래 live-06 준비 READY/NOT_RUN은 과거 기록이며 현재 상태가 아니다. 소진 Run 재사용 금지.

H6의 116710 실패는 Depth0이 아니라 세로 지지67.91%<70%(129표본/전경54)이며,116711에는 person0.3485<0.5로 채택되지 않았다. 116704 마지막 유효 lateral8.726–10.685m·이격7.226m는 보존한다. 배경 소화전 오검출 가능성은 추론이며 실제 신원/가림 원인은 UNKNOWN. 운영2파일에 마지막 유효 근거 유지·조건부 도달 가능 영역·구체적 지지 실패 진단을 추가했다. 익명 후보 이동 상한은 미입증이라 운영 기본은 unbounded/HOLD. 전방 Depth 거리만으로 횡방향 소실 공간을 CLEAR로 인증하지 않는다.

live-06 원본464/928해시 재처리에서 116603까지 명령 동일, 이후 H5부터 차단되어 새 release없음. live-05 전체1173요청+raw66프레임 및 road12 저장투영547요청 비교에서도 재출발 기능 미충족. 고유7 집중 최종PASS(초기 fixture1FAIL 보존·해당1개 수정 재검증), 공식 합성 소실 제동/Controller/apply-readback 각238·최종제동/정리PASS. 이는 소실 해제→80m 완주PASS가 아니다. Python import/compile·PS정적구문·구 manifest 거부 확인. 현재 Windows 외부 상태 조회/새 Run/실행 명령/CARLA/WSL/UAC0. 시작354소스 중352동일·Git index/기존 미커밋/성공실패원본 보존.

[확인된 원인·변경·회귀 한계·검사·인계](results/analysis/2026-11-10-f01-reachable-memory/README.md). 현재 소스는 미완성 수정판이다. 안전 근거와 기능 회귀 해결 전 READY 선언·실제시험 준비/자동 실행 금지. 아래 과거 원문은 보존한다.

---

