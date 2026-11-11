# F01 live-08 후속: 재출발 유지·CARLA 디버그 주기 경고 모드

**READY_FOR_NEW_USER_SINGLE_TRIAL / ACTUAL_NOT_RUN / M4_INCOMPLETE**

새 Run `m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e`. 실제 CARLA/WSL/UAC 실행 없이 운영 수정·저장 원본 재처리·공식 합성 종단·Windows 진입 정적 검사를 완료했다. READY는 사용자 단일시험 준비 상태이며 실제 80m 성공이 아니다.

## 보존

수정 전 952파일을 [F01_LIVE08_BEFORE_CONTINUITY.zip](F01_LIVE08_BEFORE_CONTINUITY.zip)에 내용+파일별 SHA-256으로 보존하고 ZIP 내부까지 확인했다. 운영357·관련설정/검사/문서·live08 진입/종료 원본·직전 개발 결과·Git index와 diff/status를 포함한다. 대용량 live08 실측851파일은 제자리 원본을 유지하고 [preservation.json](preservation.json)의 SHA-256으로 고정, 작업 종료 시 모두 동일함을 확인했다. 이전 보존 ZIP들도 동일하다.

- 보존 ZIP SHA-256: `5e9f6047d05f59bfd83a323b808f40f4aca236959930ba4beadc2936a73ff977`
- Git index SHA-256: `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9`
- HEAD/index 변경 없음. reset/clean/stash/revert/commit/push 없음.
- 기존 README/HANDOFF는 아래에 원문 유지하고 새 결과만 앞에 덧붙였다.

## 운영 변경 (357개 중6변경,351동일)

| 파일 | 변경 |
|---|---|
| src/autonomy/pedestrian_last_valid_4s.py | 실제 재출발 승인 이후 cleared track ID 집합 유지. 같은 후보의 단순 소실은4초 대기로 복귀하지 않음. 새 후보에는 승인 자동 상속 금지. 현재 측정 위험·접근·불명확 위치·연결 위험·Depth 공간은 계속 확인. 과거 보행자를 이미 지나쳤어도 현재 속도 제동 공간+최소6m 전방 prefix 재확인. |
| src/autonomy/pedestrian_resume.py | 기존 단일 상태 owner만 승인 기록/해제. 새 위험/센서 실패로 허가 취소 시 기존 정지 시각을 새 위험 에피소드에 재사용하지 않음. 오류 시 release 취소. |
| config/scenarios/pedestrian_last_valid_4s_v1.json | released_departure 선택을 정확한 설정 해시에 결속. |
| src/autonomy/adapters/scenario_phase.py | 명시 F01 debug 승인에서만 normal_cycle_deadline_mode=diagnostic_only.200ms는 주기별1회 경고. 단계 이벤트의 wall-clock 누적 시간 기록. strict 기본 유지. |
| src/autonomy/adapters/scenario_live3_authority.py | 다른 profile/관찰 opt-in 없는 진단모드 승인 거절. |
| scripts/invoke_m4_scenario_session.ps1 | PowerShell 승인 진입도 동일 모드/범위 검사. |

[정확한 차이](operating-changes.diff). sensor factory/callback·RGB/Radar/Depth 실장·생산기·codec·Controller·DDS 구현·SR tick/apply 실행 및 종료 원복 구조는 보존했다. 테스트는 tests/test_f01_resume_continuity.py 신규1개이며 과거 검사 파일은 보존했다. GT/NPC 정보는 온라인 정책에 추가하지 않았다.

## 재출발 판단

현재 고신뢰 후보가 유효 RGB/Depth로 경로 밖·비접근이고 다른 미확인 위험이 없으면 기존 물리1초 정지+.5초 안전 확인으로 RESUME한다. 그때 확인된 가설들만 승인 집합에 기록한다. 이후 해당 가설의 소실/저신뢰화만으로 승인을 취소하지 않는다. 신선한 현재 경로 관측과 제동거리가 계속 필요하며 위치 불명·새 위험·재접근·Depth 부족·stale 등은 취소와 제동으로 이어진다. 승인 이력은 현재 위치 측정 또는 객체 신원 확정이 아니다.

아직 재출발하지 않은 경우에는 기존4simulation초 소실 조건을 유지한다. live08 frame116544의 확인→116545 HOLD는 당시 다른 가설H5의 소실 확인이4초 미만이어서 발생했다.116624에서 해당 조건 충족,116634에서.5초 확인 후 RESUME하며 이 구간은 바꾸지 않았다. H5/H6 등 특정ID 예외는 없다.

## live08 저장 원본 재처리

실측 RGB·Depth bytes와 detector 입력382프레임을 운영 producer→strict codec→독립 core 계약→Controller에 통과시켰다. 이후 추가 Depth 부정 사례 보완에서는 검증된 투영 캐시를 재사용해 최종 운영 정책/core만 재입력했으며 모든 상태/목표/명령이 동일함을 확인했다. 원본과 캐시 해시 연결은 [replay-assessment.json](replay-assessment.json)에 기록했다.

| frame | 수정 전 | 최종 정책 | 목표속도/명령 |
|---|---|---|---|
|116634|RESUME|RESUME|0.05m/s, throttle0.02795, brake0|
|116656|검출 소실 HOLD|RESUME 유지|1.15m/s, throttle0.453024, brake0|
|116662|HOLD|현재 안전 재검출, RESUME 유지|1.45m/s, brake0|
|116673|HOLD|소실 중 RESUME 유지|2.00m/s, throttle1.0, brake0|

최초 재출발 frame은 유지하며 이후40개 입력에서 release가 유지된다. 기존과 달라진 제어 목표는 마지막18개다. 실제 저장 Ego는 정지했던 궤적이므로 새 throttle을 실제 물리 이동으로 해석하지 않는다. **RGB/Depth 원본은116673에서 끝나며116674 이후 입력이 없다.** 이후 주행은 아래 합성 종단으로만 검사했다.

live07 386·live06 464·live05 1173·road12 547과 합쳐 **2952프레임**, 측정된 경로 침범319프레임에서 부적절한 RESUME/양의 목표0. 비교4개Run의 목표는 직전 정책과 모두 동일하다. 최초 RESUME은 live07=110560/live06=116801/live05=103930. road12의 과거 실제 성공을 선택형4초 정책이 재현하지 못하는 기존 한계(547목표 동일)는 유지한다. 실제 후보의 사람 여부는 별도 정답이 없으면 UNKNOWN이며 검사 자료 밖 미래 성능을 보장하지 않는다. 최대 strict reply62762문자로 기존65536 한도 이내다.

## 주기 지연과 오류 보호

live08 epoch382에서 요청 시작→BEGIN ACK18.598ms→제안 소비165.453ms→apply181.407ms→tick 반환188.518ms→readback191.847ms→중단200.091ms. END ACK 완료 전에 만료했다. live07의 완료 뒤 남은 deadline 문제와 다르다.

110.403ms 구간은 request_created 이후 request 생성 마무리·RequestTracker.submit의encode/decode/sequence·guard.begin까지이며 I/O send 전이다. ACK 대기라고 단정할 수 없다. 내부 개별 처리 및 OS 스케줄링 시간은 미기록으로 UNKNOWN. [기존 로그 분석](live08-deadline-analysis.json).

| 보호 | F01 diagnostic_only |
|---|---|
| 정상 총 주기200ms | 경고 및 단계 wall-clock 기록, 조건부 계속 |
| 응답 미도착/소비 기한 | 기존200ms 유지 |
| 적용 직전 명령 나이 | 요청 생성부터200ms 초과 차단 |
| 각 phase ACK |200ms의 별도 유한 대기; 누락/중복/역순/결속 확인 필수 |
| 미완료 주기 I/O 정체 |2초에서 CYCLE_IO_STALL_TIMEOUT; 무한 대기 없음 |
| PREPARE/세션 | 기존 유한 예산 유지 |
| Abort/guard |200ms/50ms 유지 |
| 센서 freshness·frame/session·apply/readback | 그대로 유지 |
| 일반 운용 strict | 기존 CYCLE_DEADLINE 그대로 |

총 주기가200ms를 넘겨도 신선하고 검증된 명령·readback·ACK가 있어야 진행한다. timeout이 전부 없어지는 설정이 아니다. 위 보호 위반이나 네이티브 크래시는 여전히 안전중단할 수 있다.

## 집중검증과 공식 합성 종단

고유16개 검사 최종 PASS(이미 통과한 해당 검사 재사용 포함). 첫 테스트 대역의 no-reply 전달 실수와 동일 session 중복 생성 오류는 원본 focused-01.log에 보존하고 해당 사례만 수정·재검사했다. 새 음성 사례에서 과거 보행자를 지나친 뒤 짧은 전방 Depth가 재출발 상태를 취소하지 않는 결함을 재현(depth-prefix-before.log)하여 수정했다. 최종 정책 검사와80m 흐름만 재검사했다.

- 보이는 안전 후보→release, 소실/재검출 반복 유지 PASS.
- 미확인/위험 신규 후보·재접근·stale/Depth무효·새 제동공간 부족 차단 PASS.
- 재출발 전4초, 물리1초, 추가.5초 유지 PASS.
-200ms 초과+유효 ACK/readback 계속, 응답 없음/누락ACK/오래된 명령/틀린 readback/무한 정체 차단, strict 모드 보호 PASS.
- 공식 실제 운영 factory/callback→producer→strict codec→독립 core 계약→단일Controller→SR apply/readback: **526주기/ACK1578**,79.781097753m, 목적지1초 정지·최종 제동·정리 PASS.
- 정상 주기 초과5회가 경고만 발생했고, 소실 중 지속 주행으로 종점까지 완료했다.
- 별도 공식4초 소실→재출발→재진입 정지→두 번째 재출발→Depth무효 제동 PASS.

외부 World/운동/Bus/시계/센서 렌더링은 합성이다. 실제 CARLA 물리나 DDS 부하 성능 PASS가 아니다. [최종 합성 기록](official-continuity.json), [반복 위험 기록](absence-reentry.json), [최종 판정](final-assessment.json).

## 실행 준비·최종 결속

Run `m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e`

[Source manifest](source-manifest.json),357개. SHA-256 `1c0a7745105996e06ead1bef82bad2341980401664aeb0f4bee09b991c206d8a`.
helper6개 SHA-256 manifest `597028e33ae420ca3a213776ac642bdb2038dbb9384873902d865d7554824c2e`.

Python import/compile·설정·road19·선택형 정책·소스/helper/entry/승인 초안 결속 PASS. PowerShell parse·실제 승인 함수의 정상/금지 모드·61초 거절 검사 PASS. 관리자 경로는 ValidateRecordPathOnly로 한글·허용 경로 확인 PASS(Apply/Restore/UAC 미실행). 최초 오류 기록/finally/Restore 기존 구조 유지. 실행 직전 일반 PowerShell에서 현재 프로세스/포트/디스크/Windows 원복 baseline을 읽기 전용으로 새 조회한 뒤 OBSERVE. WSL/ROS 의존성은 기존 공식 진입에서 UAC/CARLA 전에 검사한다. 과거 기록으로 현재 외부 상태 PASS를 주장하지 않는다.

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-road19-live-09\observe-once.ps1'
```

새 OBSERVE와 UAC **Apply, Restore 각각** 사용자 직접 확인. 최대60simulation초, 단일시험1회, 재시도0. Q/Ctrl+C는 정리 요청이며 창을 닫지 않는다. 소진 live08 명령은 재사용 금지. 현재 승인 게시/소진/CARLA/WSL/UAC0. 원복 실패 시 성공 처리하지 않고 원복 전용 절차로 구분한다.
