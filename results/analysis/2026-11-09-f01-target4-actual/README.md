# F01 목표4·상한5 — 실행 전 권한 차단

**F01_TARGET4_LIMIT5_OFFLINE_PASS / ENTRY_PERMISSION_BLOCKED / ACTUAL_NOT_RUN / M4_INCOMPLETE.**

2026-11-09 19:58 KST, 정식 준비 진입 1회가 Launcher 포트 조회에서 차단됐다. `GetActiveTcpListeners`가 액세스 거부를 반환했고, 추가 읽기 전용 조회의 정식 권한 상승 요청도 현재 도구의 `sandbox_approval=false` 정책으로 자동 거절됐다. 필수 검사를 생략하거나 다른 실행 경로로 우회하지 않았다. 실제시험은 수행되지 않았으며 자동 재시도·추가 Run은 없다.

## 실제 단계별 결과

| 단계 | 결과 |
|---|---|
| 새 Run | `m4sr-live3-2fe1b6429fde46b5ada14a7852fe4ff5` |
| 새 지시·승인 결속 | 직접 사용자 실행 요청을 원문 파일로 보존하고 그 바이트의 SHA-256 사용. 기존 scope/source/helper 검증 PASS |
| 정식 준비 진입 | 1회, `LAUNCHER_PREFLIGHT_QUERY_FAILED`, exit1 |
| 최초 원인 | `GetActiveTcpListeners: 액세스가 거부되었습니다` |
| 권한 상승 요청 | 읽기 전용 포트 조회 1건, 자동 승인 정책에서 실행 전 거절 |
| delivery claim/실행 소진 영수증 | 생성0; Launcher gate가 그 이전에 차단 |
| WSL·UAC Apply/Restore·CARLA·SR·ROS2 DDS | 전부 실행0 |
| 실제 접근·최고속도·위험시 속도 | NOT_RUN, 관측값 없음 |
| 실제 RGB/Radar 위험 → 정지 요청 → apply/readback | 전부0·NOT_RUN |
| 실제 제동거리·감속·1초 정지·관측 소실 후 유지 | NOT_RUN; 합성 결과로 대체하지 않음 |
| Actor/World/Windows/WSL 원복 | 이번 작업의 실제 변경0, 원복 동작 NOT_NEEDED/NOT_EXERCISED. 현재 외부 상태를 독립 확인했다는 뜻은 아님 |
| 재시도 | 0. 이 준비 시도는 종료되었으며 기존 preflight 파일이 재호출을 차단함 |

실행 승인 파일은 사용자 직접 요청에 근거한 새 파일이고, 관찰 여부는 `false/NOT_CONFIRMED`다. 첨부 지시문의 반복 관찰 질문 면제는 관찰 완료 주장이 아니다. UAC 알림도 준비 절차 호출 전에 전달했다. 승인·소진·시험 수행은 서로 다른 상태이며 승인 파일 존재를 실제 실행으로 세지 않는다.

## 최소 코드 변경

이번 프로필 `remote_pedestrian_stop_live5_v1`의 `requested_speed_mps=4/3.6`, `speed_limit_mps=5/3.6`을 분리했다. 승인 계약에도 requested_speed_kmh4와 speed_limit_kmh5를 명시해 Python/PowerShell이 검사한다. 같은 source/config hash를 peer/core/actuator가 사용한다. Actor 감독은 실제5km/h 초과를 차단하고, 정상 core 목표는 최대4km/h다. 더 낮은 F01·경로·목적지 제약이 우선한다. 전역20km/h·다른 프로필·기존 Controller/PI 계수·PedestrianStopHold·ScenarioCoreBridge·Phase/0.2초/guard0.05초는 변경하지 않았다.

수정8파일:

- `config/scenarios/remote_pedestrian_stop_live5_v1.json`: 목표4, 별도 상한5.
- `src/autonomy/scenario_pedestrian_trial.py`: 정확한 설정과 목표/상한별 기하 계산 구분.
- `src/autonomy/scenario_endpoint.py`: 기존 sealed authority의 요청 목표4 확인.
- `src/autonomy/adapters/scenario_live3_authority.py`: requested4·limit5 명시 scope.
- `src/autonomy/adapters/scenario_pedestrian_trial.py`: sensor/GT 상한5와 최종 목표4의 별도 검증.
- `scripts/invoke_m4_scenario_session.ps1`: 동일 목표/상한 승인 gate.
- `tests/test_f01_live_entry.py`, `tests/check_f01_live_entry.ps1`: 영향받은 fixture·목표/상한 전달 검증만 조정.

## NPC 시점·정적 여유와 검증

기존 s14m/lateral4→0→4, NPC1m/s, Ego 실제 전진1m 후 출발, NPC이동6m 후 정지, 기존 차체/차로/2m 감독은 그대로다. 목표4km/h의 등속 가정에서는 Ego1m까지0.9simulation초, NPC의 위험영역 진입은 출발2.5초 후이며, 영역 앞 명목 여유는5.782320m다. 가속·trigger/제어 지연과 실제 검출 시점은 이 계산에 포함되지 않는다.

상한5km/h 가정의 기존 보수적 계산도 유지했다: 0.35초와2m/s² 가정에서 필요거리2.968364m, 명목가능5.087876m, 모델여유2.119512m. **실제 제동거리·최악 wall 지연 보장이 아니다.** 정적 RGB10.583741°/Radar12.115122° 수평각은 기존 시야 안이지만 실제 가림·검출·반사 PASS가 아니다.

집중 **Python 고유3 + PowerShell3 = 6개 최종 PASS**. Python은5회 실행(3PASS/2ERROR)이다. 최초 일괄 편집의 중복 문자열 방어 assert에서 일부 변경만 적용되어 fixture가 아직 목표5인 두 검사에서 ERROR가 났고, 나머지 적용 후 해당2개만 재검증했다. 초기 로그 및 임시 대역 종료의 파일 잠금 경고를 보존했다. 이는 실제 실행 실패가 아니다. 기존14개나 복합 전체 회귀는 반복하지 않았다.

최종 공식 생성→콜백→운영 person/Radar→strict codec→독립 peer/core→단일 Controller→SR 적용·다음 frame readback/ACK→정지 유지·종료·센서/worker 정리 흐름은 **정상요청/Controller/apply/readback 각70, ACK210**이다. Controller 목표4 전달, 상한5 설정, 정상 접근 중 조기 종료 없음, 신규 위험 후 정지, 소실 후 유지, 기존 최종 평가를 확인했다. World/Actor/센서/검출/Bus/궤적은 합성이고 실제 인식/물리/DDS 성공으로 표시하지 않는다.

## 원본과 종료 상태

- 직접 요청: `direct-user-instruction.txt`; 첨부 식별자 `libfile_134a61f848508191b52494943bdb20c3`의 전체 지시를 읽고 적용.
- 오프라인: `target4-01/`, `target4-02/`, `powershell-target4.json`.
- 진입 원본: `official-entry.log`, `official-entry-exit.json`, `permission-block.json`.
- 실제 준비 폴더: `../2026-10-12-m4-system-integration/f01-live-01/prepare-attempt-01/`; 새 helper6·source346 manifest·지시/승인 결속·`launcher-preflight.json` 보존.
- 보존/변경 목록: `preservation-final.json`, 시작 스냅샷 `before/`.
- 제출: `delivery/TABLE.md`. 실제 센서·DDS·Windows 실행 원본은 생성되지 않아 해당 actual ZIP을 만들지 않는다.

정리할 신규 실제 자원이 없으므로 안전 정리/원복 프로세스를 임의 실행하지 않았다. Git index/HEAD·기존 미커밋/미추적 작업·이전 성공/실패 원본은 보존했다. 불필요한 과거 증거 전수 감사는 하지 않았다.

**잔여 차단은 필수 포트 조회를 수행할 수 있는 정식 실행 권한이다.** 사용자 실행 승인을 반복해서 받을 문제가 아니라 현재 도구의 권한 정책이 허용하지 않는 문제다. 현재 시도/승인을 자동 재사용하지 않는다. 권한이 허용된 실행 환경에서의 별도 후속 지시 전까지 중단한다. 실제 F01 위험 인식·물리 정지·원복은 미검증이며 전체 M4 미완료와 기존 보류 항목을 유지한다.
