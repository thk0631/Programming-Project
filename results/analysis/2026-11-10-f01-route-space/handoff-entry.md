## 2026-11-10 F01 실제 재출발 성공 보존 / 목적지 전 공간 차단 수정

**ROUTE_SPACE_FOCUSED_OFFLINE_PASS / NEW_VIEW_ACTUAL_NOT_VERIFIED / MANUAL_ENTRY_READY / M4_INCOMPLETE.** 실제 Run `m4sr-live3-6075b106a94e44338b65035ed2f03dae`는 센서19.92/GT19.47km/h 신규 위험, 실제 감속·1초정지·CLEARANCE_CONFIRM·물리 재출발·보행자11.473m 횡단을 확인했다. 정상/readback583회, Ego47.128m에서 Depth2m로 다시 정지해 목적지32.872m 미달. Q 종료·마지막 제동 일치, Actor/World/core/서버 정리와 Windows RESTORED_READBACK_PASS. WSL Running은 별도 상태, 정식 PASS/M4완료 아님. 이 Run/명령/승인은 소진됐다.

요청한 실제7프레임을 원본 Depth로 재현했다. 고정 횡단 영역/좌표 변환 때문에 horizon이 남은 것이 아니다. Ego 기준2.65~37.45m 탐색은 이미 이동한다. 실제 Depth의 높은 반사면(후반부 CARLA world x약83m,z약2.72m; RGB 수목 위치와 일치)이 높이4m 카메라에서 전방 체적을 가렸고, 고정 상단2.25m 검사가 실제 Ego 높이와 결속되지 않았다. 고정 세계 표면에 접근한 수치적 경향을 고정 검증 영역 버그로 오인하지 않는다.

운영3파일만 수정: clearance 생산기는 실제 자기 bbox를 현재 측정 바닥에 대조한 높이+.20m 여유로 검증 체적을 구성한다. 폭±1.5m·시작2.65m·길이35m·표본간격·.02m Depth여유·바닥/전체체적 검사와 보행자 몸전체 이탈/정지/재출발 정책은 유지한다. 새 실장은 기존 Depth1개를 [2.35,0,2.4]m/pitch−40°/FOV135°/960×720으로 조정한다. 낮은 시점에서도 첫 통로행과 전폭이 보여야 하므로 근거리 시야를 함께 검증했다. RGB/Radar/Controller/센서수/단일SR tick·.2/.2/.05·2m감독은 그대로다. Ego 기준/월드 기준 탐색 시작·끝점, 행별 판정, 최초 거부 표본을 운영 로그에 추가했다.

동일 실제 입력의 체적 수정 결과:116648 가시거리2.0→2.8m일 뿐 가림은 남는다. 새 시점의 관측값을 과거 영상에 합성해 실제 결과로 표시하지 않는다. 기존 위험·몸체 이탈 경계5개 원본에서는 body/reason 결과 동일. strict codec→기존 단일core/Controller 상태를 실제 요청 순서로 재구성해 제약 변화를 기록했다. 집중 고유3개 최종 PASS, 초기2실패 원본 보존(낮은 시점의 측면FOV 결손, 장애물 위치 대비 검사 기대값 오류). 변경 시점·차체 가림·세계 고정 높은 가림 모델을 넣은 공식 생성/콜백/독립 peer/core/Controller/apply/readback/ACK 종단은 각563회·ACK1689, 위험정지→센서해제→재출발→목적지1초정지→Q 최종제동·소유 센서/core 정리 PASS. 외부 센서/물리/Bus는 합성이며 실제 새시점/DDS/물리 주행 PASS가 아니다. 기존24개 전체나 이전 실제시험을 반복하지 않았다.

운영353중350동일·3수정, Git index/기존 원본 보존. 새 Run `m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361` source353/helper6, 미게시 승인초안·사용자명령 준비. Town02 road12 약80m/Ego1·walker1/monitor없음/목표20·25주의/60sim초/추적화면/Q·UAC 원복 유지. 현재 Windows 상태는 사용자 명령의 첫 읽기전용 gate에서 새로 조회하며 이 작업에서 WSL/UAC/CARLA/DDS 실행0. 새시점의 실제 가림·인지·목적지까지 물리 주행은 다음 단일 관찰에서 검증해야 한다. [근거·변경 전후·새 명령](results/analysis/2026-11-10-f01-route-space/README.md). 아래 과거 기록은 작성 당시 원문으로 보존한다.

---

