## 2026-11-10 F01 실제 출발 차단 수정 / 새 단일 관찰시험 인계

**OBSERVATION_RECOVERY_FOCUSED_OFFLINE_PASS / MANUAL_ENTRY_READY / NEW_ACTUAL_NOT_RUN / M4_INCOMPLETE.** 실제 Run `b72c88deedc7499380155eba410cb7c2`는 관리자 Apply·세션·Restore exit0, 정상 요청/readback563회였지만 Ego·walker 이동0m였다. Q 종료·최종제동 readback·코어/센서/Actor/World/서버 정리 및 Windows RESTORED_READBACK_PASS, WSL 최종 Running은 별도 상태로 보존한다. 아래 과거 실행 전 문구를 실제 성공으로 소급 수정하지 않는다.

frame114203~114209의 원시 person 제안은73/72/75/66/81/78/77개지만 .5 몸체 분류 기준 유효 후보는0개, 기존 conflict 전달 객체는1~2개·overflow=false였다. clearance 생산기가 .05 수집 후보 전체를32와 비교해 PERSON_CAPACITY_UNKNOWN을 만들었다. 과거33/32 wire 오류와 다르다. 이 reason은 당시 fault latch가 아니었고114208까지 APPROACH였다. 초기 target0의 직접 원인은 Depth 연속 가시구간0m이며114209의 confidence .106 후보+Radar 위험 판단에서 HOLD로 전환했다. 독립 객체 수나 실제 보행자 오인 여부는 확정하지 않는다.

실제 Depth 보정/결속은 유효했지만 첫 통로행이 Ego 보닛에 가렸다. 저장 원본19프레임 재처리에서도0m를 유지하며 자유공간으로 바꾸지 않았다. 새 선택형 resume20에만 기존 .5 몸체 confidence를 위험/이탈에 공통 적용하고 정확히 같은 bbox만 중복 제거한다. 애매한 후보는 UNKNOWN, 유효 독립 후보>32는 명시 CAPACITY_STOP이다. Depth를 Ego 앞끝 밖 [2.54,0,4]m/pitch−40°/FOV120°로 이동해 자기 차체 가림을 피한다. RGB/Radar·기존 영구정지 F01·Controller·기한은 그대로다. 신규 실장 실제 가시성은 다음 실행에서 확인해야 한다.

집중 고유8개 최종 PASS. 실제19프레임 old/new 생산기·strict codec·원격 코어/Controller 비교,32/33/100개·정확 중복·소실/가림/재진입·결속 오류를 확인했다. 변경한 Depth 실장+보수적 전체 차체 가림 모델+실제73개 잡음 후보를 추가한 운영 종단은 정상/Controller/apply/readback 각563·ACK1689, 접근→위험→1초정지→몸 전체 이탈/연속 공간확인→재출발→79.780m/목적지 정지→Q 종료제동·코어/센서 정리 PASS. 외부 물리/영상·Bus는 합성이며 실제 CARLA/DDS/Windows 원복 검증이 아니다. 기존24개 전체검사/과거563결과를 반복 또는 복사하지 않았다. 최초 검사 fixture/실장 실패 원본은 보존했다.

운영353개 중5개 변경/348개 동일, 검사1개 신규, Git index 보존. 새 Run `m4sr-live3-6075b106a94e44338b65035ed2f03dae` source353/helper6, 미게시 단일사용 승인 초안·명령 준비 완료. Town02 road12 약80m/Ego1·walker1/monitor없음/목표20·25주의/단방향 횡단/60simulation초/추적화면/Q·UAC 원복 유지. 초기 접근은 fresh RGB/Radar/Depth 결속·보정과 실제 연속 전방 가시거리/제동거리 제한으로만 허용한다. 위험 이후에는 기존1초정지+몸전체 이탈+0.5초 연속 공간근거가 필요하며 소실은 해제 근거가 아니다. 새 실제 고속 인식/물리정지/재출발은 ACTUAL_NOT_VERIFIED. [근거·수정·새 명령](results/analysis/2026-11-10-f01-observation-fix/README.md). 사용자 OBSERVE/UAC 전 실제 실행0·자동재시도0.

---

