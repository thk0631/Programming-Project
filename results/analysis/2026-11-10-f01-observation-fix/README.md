## 2026-11-10 F01 실제 출발 차단 수정 / 새 단일 관찰시험 인계

**OBSERVATION_RECOVERY_FOCUSED_OFFLINE_PASS / MANUAL_ENTRY_READY / NEW_ACTUAL_NOT_RUN / M4_INCOMPLETE.** 실제 Run `b72c88deedc7499380155eba410cb7c2`는 관리자 Apply·세션·Restore exit0, 정상 요청/readback563회였지만 Ego·walker 이동0m였다. Q 종료·최종제동 readback·코어/센서/Actor/World/서버 정리 및 Windows RESTORED_READBACK_PASS, WSL 최종 Running은 별도 상태로 보존한다. 아래 과거 실행 전 문구를 실제 성공으로 소급 수정하지 않는다.

frame114203~114209의 원시 person 제안은73/72/75/66/81/78/77개지만 .5 몸체 분류 기준 유효 후보는0개, 기존 conflict 전달 객체는1~2개·overflow=false였다. clearance 생산기가 .05 수집 후보 전체를32와 비교해 PERSON_CAPACITY_UNKNOWN을 만들었다. 과거33/32 wire 오류와 다르다. 이 reason은 당시 fault latch가 아니었고114208까지 APPROACH였다. 초기 target0의 직접 원인은 Depth 연속 가시구간0m이며114209의 confidence .106 후보+Radar 위험 판단에서 HOLD로 전환했다. 독립 객체 수나 실제 보행자 오인 여부는 확정하지 않는다.

실제 Depth 보정/결속은 유효했지만 첫 통로행이 Ego 보닛에 가렸다. 저장 원본19프레임 재처리에서도0m를 유지하며 자유공간으로 바꾸지 않았다. 새 선택형 resume20에만 기존 .5 몸체 confidence를 위험/이탈에 공통 적용하고 정확히 같은 bbox만 중복 제거한다. 애매한 후보는 UNKNOWN, 유효 독립 후보>32는 명시 CAPACITY_STOP이다. Depth를 Ego 앞끝 밖 [2.54,0,4]m/pitch−40°/FOV120°로 이동해 자기 차체 가림을 피한다. RGB/Radar·기존 영구정지 F01·Controller·기한은 그대로다. 신규 실장 실제 가시성은 다음 실행에서 확인해야 한다.

집중 고유8개 최종 PASS. 실제19프레임 old/new 생산기·strict codec·원격 코어/Controller 비교,32/33/100개·정확 중복·소실/가림/재진입·결속 오류를 확인했다. 변경한 Depth 실장+보수적 전체 차체 가림 모델+실제73개 잡음 후보를 추가한 운영 종단은 정상/Controller/apply/readback 각563·ACK1689, 접근→위험→1초정지→몸 전체 이탈/연속 공간확인→재출발→79.780m/목적지 정지→Q 종료제동·코어/센서 정리 PASS. 외부 물리/영상·Bus는 합성이며 실제 CARLA/DDS/Windows 원복 검증이 아니다. 기존24개 전체검사/과거563결과를 반복 또는 복사하지 않았다. 최초 검사 fixture/실장 실패 원본은 보존했다.

운영353개 중5개 변경/348개 동일, 검사1개 신규, Git index 보존. 새 Run `m4sr-live3-6075b106a94e44338b65035ed2f03dae` source353/helper6, 미게시 단일사용 승인 초안·명령 준비 완료. Town02 road12 약80m/Ego1·walker1/monitor없음/목표20·25주의/단방향 횡단/60simulation초/추적화면/Q·UAC 원복 유지. 초기 접근은 fresh RGB/Radar/Depth 결속·보정과 실제 연속 전방 가시거리/제동거리 제한으로만 허용한다. 위험 이후에는 기존1초정지+몸전체 이탈+0.5초 연속 공간근거가 필요하며 소실은 해제 근거가 아니다. 새 실제 고속 인식/물리정지/재출발은 ACTUAL_NOT_VERIFIED. [근거·수정·새 명령](results/analysis/2026-11-10-f01-observation-fix/README.md). 사용자 OBSERVE/UAC 전 실제 실행0·자동재시도0.

---

이번 운영 변경:
- `src/autonomy/adapters/pedestrian_clearance.py`: 공통 선택·정확 중복 제거·원본/유효/전달 매핑과 제외 사유, 실제 가시거리 차단 진단.
- `src/autonomy/adapters/scenario_sensors.py`: resume20 공식 FrontPipeline에서만 같은 person 선택을 위험 관측에 적용. 구 프로필 선택은 그대로.
- `src/autonomy/pedestrian_resume.py`: 진짜 clearance 용량 초과의 실패 제동 latch.
- `src/autonomy/scenario_pedestrian_resume.py`, `config/scenarios/remote_pedestrian_resume20_v1.json`: 동일 Depth 실장 설정 양끝 결속.
- `tests/test_f01_observation_recovery.py`: 이번 직접 영향8개 검사.

근거 위치:
- `first-block-summary.json`, `actual-replay.json`: 저장 RGB/Depth 해시·후보수·기존/수정 생산기 비교. 같은 기존 입력의 가시거리는0m/제동 유지.
- `actual-wire-core-comparison.json`: 저장19개 요청의 old/new strict codec·ScenarioCoreBridge·단일 Controller 결과. 새 위험 입력도 운영 생산기로 생성.
- `depth-before.json`, `new-mount-first.json`: 실제 보닛 가림과 새 실장 보수적 차체 가림 모델/최초 양의 목표·throttle. 새 실장의35m 관측은 합성 결과다.
- `complete-flow.json`: 변경 구성 운영 종단563/1689. 사전 위험 속도5.573m/s는 합성 운동의 결과이며 실제20km/h 달성 증거가 아니다. World/Actor 제거·서버/Windows 복원은 실제 실행 시 외부 readback이 필요하다.
- `clearance-errors.json`, `capacity-fault.json`, `lineage-fault.json`: 실패 제동·재출발 차단·소유 코어 종료 근거.
- `test-01.log`~`test-09.log`: 초기 실패/fixture 오류도 보존. 최종 고유8개는 completion.json의 로그 매핑을 따른다. test-06 임시 수동 packet 비교는 test-07 실제 생산기 비교로 대체하며 최종 검증 수에 별도 가산하지 않는다.
- `before.json`, `verified-source.json`, `completion.json`, `entry-parse.json`: 수정 범위·Git index·새 source/helper 결속·PowerShell5개 구문 오류0. 전체 Git index 쓰기/실제 프로세스 실행 없음.

준비 판정: 새 사용자 단일시험 진입 파일 준비 완료, 실제 센서/물리 성능은 미확인. 현재 Windows 상태를 재조회했다고 주장하지 않는다. 사용자 명령이 시작 시 포트/IP/방화벽/WER 읽기 전용 gate를 새로 기록하고, 통과 후 OBSERVE와 UAC Apply/Restore를 요청한다. 검증에 사용한 승인 초안은 메모리에서만 치환했으며 실제 승인·claim은 게시하지 않았다.

운영 조건: 유효 실제 Depth 통로가 확보되지 않으면 계속 제동한다. 모델상 가시구간/제동 여유를 초과한 강제 가속은 없다. 센서 분류 신뢰도와 새 실장 바닥/공간 모델은 실제 실행에서 판정한다. 기존 소스·실제 실패 원본·영구정지 프로필은 보존하며 M4 미완료다.

아래 명령을 일반 Windows PowerShell에서 한 번 실행한다. OBSERVE 입력 및 UAC 승인 후 최대1회이며 자동 재시도0회다. Q는 기존 소유권 정리 요청이다. UAC Restore와 독립 readback까지 콘솔을 닫지 않는다. WSL 전체 Running 여부와 시험 소유 프로세스 종료는 별개이며 무관한 배포판을 강제 종료하지 않는다.

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-resume20-live-05\observe-once.ps1'
```
