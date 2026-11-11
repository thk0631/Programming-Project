## 2026-11-09 F01 실제 결과 — Ego 초기 낙하의 주행속도 오판

**F01_PREPARATION_EGO_VERTICAL_SPEED_MISCLASSIFIED / NOT_PASSED / M4_INCOMPLETE.** 새 Run `m4sr-live3-5cf38f461dac4398b312085fe799a319`은 사용자 PowerShell로 실제 실행되었고 종료·소진됐다. 재사용/자동재시도 금지. 아래 준비 기록의 ACTUAL_NOT_RUN은 준비 당시 상태다.

최초 실패 frame111492 PREPARATION의 F01_GT_SPEED_CAP. Ego velocity=(0,0,-2.450000286)m/s로 수평주행0인데 공통 _collect의 3D norm=8.820001km/h를 F01 _supervise가 준비 중에도 5km/h 상한과 비교했다. 직전 수정이 보행자 수직 안정화만 다루고 Ego 속도 감독의 준비/주행 구분을 누락한 운영 연결 결함이다. 합성 낙하 fixture도 walker만 낙하하여 이 결함을 검출하지 못했다. 정상 주행 과속이나 보행자 위험 정지가 아니다.

보행자 절대z1.171500m·도로 상대bbox하단0.241500m, gap11.734873m, along0.000006m/lateral4.000001m, 유한성/road/height/gap/corridor/speed predicate 모두PASS. 초기 기하는 PENDING이었으며 이번 직접 실패 사유는 Ego 속도 cap이다. 다만 하단0.2415m가 READY0.2m보다 높고 다음frame에도 동일하므로, 기준면/접촉 형상과 준비 완료 기준의 추가 검토가 필요하다. 관측2frame뿐이며 2초timeout이나 끝내 안정화 불가를 실제 확인한 것은 아니다.

actual_driving=NOT_EXERCISED, 정상 요청/확인0·core미생성, F01 신규위험→감속/1초정지 NOT_RUN. Abort full-brake 다음frame111493 일치, 20.735274ms로0.2초이내(명령 readback이며 물리감속 증명 아님). SR/runtime exit1, 서버exit0/강제종료false·소유WSL runner 종료, 신규Actor잔존0·World/settings/weather/view복원PASS. 사용자 UAC Apply/Restore exit0·방화벽/WER독립원복PASS. 23:05:59 KST 최종 배포판은 Running, holder종료0으로 WSL Stopped를 주장하지 않는다. 기록 시 CARLA 프로세스/포트0.

이번 결과 확인은 저장 원본/운영 코드 읽기와 문서 갱신만 수행했다. 운영수정·검사재실행·새Run/승인·실제실행0. 다음 최소 수정은 Ego 준비 속도 의미와 실제 관측 기반 NPC READY 높이를 함께 검토하고 두 Actor의 초기 수직 상태를 재현하는 집중검증이다. 목표4/상한5·기존 안전기한/2m/권한과 과거 원본은 보존한다. 근거: `results/m4/m4sr-live3-5cf38f461dac4398b312085fe799a319/result.json`, `sensors/f01-geometry.json`, `world-restoration.json`, `final-result.json` 및 본 준비 폴더의 원복 기록. [결과 요약](results/analysis/2026-10-12-m4-system-integration/f01-live-03/actual-assessment.json).

---

# F01 수정판 단일 실제시험 사용자 실행 준비

**MANUAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE**

Run `m4sr-live3-5cf38f461dac4398b312085fe799a319`. 목표4km/h/감독5km/h·보행자1·시도1/재시도0. 수정/검증 근거: `../../2026-11-09-f01-geometry/README.md`.

`POWERSHELL_COMMAND.txt` 전체를 일반 Windows PowerShell에 붙여넣는다. 기존 PS7 경로와 Launcher를 사용한다. OBSERVE 이후 source/helper/지시문 해시를 확인하고 관찰 준비 승인을 게시한다. 사용자 UAC Apply/Restore 승인과 모든 필수 gate 통과 후, 같은 Run에서 초기 제동·기하 준비→주행→평가→원복을 수행한다. 창을 닫지 않는다. 실패해도 반복 실행하지 않는다.

아직 operator-confirmation/pending approval/claim/Launcher query/WSL/UAC/CARLA/SR/DDS/actual Run outputs 없음. 승인 초안은 observation_ready=false. offline-delivery-check.json은 미게시 초안의 읽기전용 내용/해시 검사이며 실제 실행권한 통과나 환경 준비 PASS가 아니다.

기하 기록은 `results/m4/m4sr-live3-5cf38f461dac4398b312085fe799a319/` 아래 `f01-geometry.json`이며 실행 명령 끝에서 최초 실패 또는 준비 상태를 출력한다. 주행평가 final-result와 execution-closed/restored-readback/network-result는 별개로 판정한다. 기존 window-show 및 F01 spectator와 종료 view 복원을 사용한다.
