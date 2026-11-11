## 2026-11-10 F01 실제 재출발 성공 보존 / 목적지 전 공간 차단 수정

**ROUTE_SPACE_FOCUSED_OFFLINE_PASS / NEW_VIEW_ACTUAL_NOT_VERIFIED / MANUAL_ENTRY_READY / M4_INCOMPLETE.** 실제 Run `m4sr-live3-6075b106a94e44338b65035ed2f03dae`는 센서19.92/GT19.47km/h 신규 위험, 실제 감속·1초정지·CLEARANCE_CONFIRM·물리 재출발·보행자11.473m 횡단을 확인했다. 정상/readback583회, Ego47.128m에서 Depth2m로 다시 정지해 목적지32.872m 미달. Q 종료·마지막 제동 일치, Actor/World/core/서버 정리와 Windows RESTORED_READBACK_PASS. WSL Running은 별도 상태, 정식 PASS/M4완료 아님. 이 Run/명령/승인은 소진됐다.

요청한 실제7프레임을 원본 Depth로 재현했다. 고정 횡단 영역/좌표 변환 때문에 horizon이 남은 것이 아니다. Ego 기준2.65~37.45m 탐색은 이미 이동한다. 실제 Depth의 높은 반사면(후반부 CARLA world x약83m,z약2.72m; RGB 수목 위치와 일치)이 높이4m 카메라에서 전방 체적을 가렸고, 고정 상단2.25m 검사가 실제 Ego 높이와 결속되지 않았다. 고정 세계 표면에 접근한 수치적 경향을 고정 검증 영역 버그로 오인하지 않는다.

운영3파일만 수정: clearance 생산기는 실제 자기 bbox를 현재 측정 바닥에 대조한 높이+.20m 여유로 검증 체적을 구성한다. 폭±1.5m·시작2.65m·길이35m·표본간격·.02m Depth여유·바닥/전체체적 검사와 보행자 몸전체 이탈/정지/재출발 정책은 유지한다. 새 실장은 기존 Depth1개를 [2.35,0,2.4]m/pitch−40°/FOV135°/960×720으로 조정한다. 낮은 시점에서도 첫 통로행과 전폭이 보여야 하므로 근거리 시야를 함께 검증했다. RGB/Radar/Controller/센서수/단일SR tick·.2/.2/.05·2m감독은 그대로다. Ego 기준/월드 기준 탐색 시작·끝점, 행별 판정, 최초 거부 표본을 운영 로그에 추가했다.

동일 실제 입력의 체적 수정 결과:116648 가시거리2.0→2.8m일 뿐 가림은 남는다. 새 시점의 관측값을 과거 영상에 합성해 실제 결과로 표시하지 않는다. 기존 위험·몸체 이탈 경계5개 원본에서는 body/reason 결과 동일. strict codec→기존 단일core/Controller 상태를 실제 요청 순서로 재구성해 제약 변화를 기록했다. 집중 고유3개 최종 PASS, 초기2실패 원본 보존(낮은 시점의 측면FOV 결손, 장애물 위치 대비 검사 기대값 오류). 변경 시점·차체 가림·세계 고정 높은 가림 모델을 넣은 공식 생성/콜백/독립 peer/core/Controller/apply/readback/ACK 종단은 각563회·ACK1689, 위험정지→센서해제→재출발→목적지1초정지→Q 최종제동·소유 센서/core 정리 PASS. 외부 센서/물리/Bus는 합성이며 실제 새시점/DDS/물리 주행 PASS가 아니다. 기존24개 전체나 이전 실제시험을 반복하지 않았다.

운영353중350동일·3수정, Git index/기존 원본 보존. 새 Run `m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361` source353/helper6, 미게시 승인초안·사용자명령 준비. Town02 road12 약80m/Ego1·walker1/monitor없음/목표20·25주의/60sim초/추적화면/Q·UAC 원복 유지. 현재 Windows 상태는 사용자 명령의 첫 읽기전용 gate에서 새로 조회하며 이 작업에서 WSL/UAC/CARLA/DDS 실행0. 새시점의 실제 가림·인지·목적지까지 물리 주행은 다음 단일 관찰에서 검증해야 한다. [근거·변경 전후·새 명령](results/analysis/2026-11-10-f01-route-space/README.md). 아래 과거 기록은 작성 당시 원문으로 보존한다.

---

## 재현과 제한

콘솔은 다음 frame readback에서 직전 요청의 progress/clearance를 표시한다. 따라서 사용자가 제시한 표시 frame과 같은 번호의 센서 원본은 한 주기 차이가 날 수 있다. 이 표는 해당 번호 원본의 같은-frame 입력을 사용했다. `probe-before.json`에는 이전 검사 바닥/체적 행별 판정·원시 Depth 반사점·원래 월드 탐색 시작/끝점, `world-occluder.json`에는 저장 동일-frame Ego matrix로 변환한 차단 반사점이 있다. 전후 포즈 readback은 PASS이며, 원본 RGB/Depth SHA를 대조했다.

| 요청 frame | 센서 progress(m) | 이전 가시거리(m) | 같은 영상/새 체적(m) |
|---|---:|---:|---:|
| 116508 | 31.413665 | 19.4 | 21.0 |
| 116528 | 36.389512 | 14.0 | 16.0 |
| 116548 | 41.489054 | 8.6 | 10.4 |
| 116568 | 44.733828 | 4.8 | 6.4 |
| 116588 | 46.466525 | 2.8 | 3.8 |
| 116608 | 46.955020 | 2.2 | 3.0 |
| 116648 | 47.128360 | 2.0 | 2.8 |

`saved-comparison.json`은 기존 및 수정 생산기, 원시 입력 해시, 초기 접근/위험/정지/해제/재출발 경계5개와 요청7개, strict codec/ScenarioCoreBridge/Controller의 target/명령을 담는다. 시간 상태 비교에 필요한 실제 요청 prefix만 코어로 재생했고 World/실제시험583주기는 재실행하지 않았다. 같은 영상은 2.8m 이상을 증명하지 못하므로 과거 입력으로 목적지 주행 가능을 주장하지 않는다.

새 시점은 별도 `complete-flow.json`의 합성 근거다. canopy 모델은 실제 차단 반사점의 대략적인 위치/높이를 참고한 유한 상자이며 수목 전체 형상이나 가려진 공간의 실측 복원이 아니다. 모델 위치 progress51.4~54m/lateral.85~3m/height2.5~5m, 자체 차체 전체 bbox 가림을 포함했다. 새 시점에서는 이 모델 아래 공간이 직접 관측돼 접근/재출발 시 가시거리26.4m, 원래 제동 모델의20km/h 필요거리 약11.66m(지연.35s, 감속2m/s², 여유2m)보다 길었다. 실측 제동능력/가림 해소 보장은 아니다. 현실 센서가 다른 가림이나 무효 표본을 만나면 계속 제한·제동한다.

`obstruction-check.json`은 가까운 실제 체적 장애물 모델과 무효 Depth에서 target0/throttle0 및 종료제동을 확인한다. `test-01.log`의 저장 재현 PASS, `test-03.log`의 경계·변경 장면 종단2개 PASS를 합쳐 고유3개다. 초기 test-01 시점후보 FOV 실패, test-02 장애물을 제동 여유 밖에 두고 무조건 target0을 기대한 검사 실패는 원본 보존했다. 불필요한 안전정책 완화 없이 센서 근거리 FOV와 해당 fixture 위치를 수정했다.

## 수정 파일과 변경하지 않은 범위

- `src/autonomy/adapters/pedestrian_clearance.py`: 자기 차체 높이/현재 지지면 기반 체적과 유한 진단(175행·최초 거부 최대8표본·세계/차체 좌표). person 정규화/몸전체 이탈 알고리즘은 그대로.
- `src/autonomy/scenario_pedestrian_resume.py`, `config/scenarios/remote_pedestrian_resume20_v1.json`: 같은 실장과 .20m headroom을 명시적 선택 설정/해시에 결속.
- `tests/test_f01_route_space.py`: 실제 원본 비교와 바뀐 시점의 직접 영향 검사.
- `before.json`, `verified-source.json`, `completion.json`, `entry-parse.json`: 운영353/변경3/동일350·index 보존, helper6와미게시승인검증, PowerShell5개 구문 오류0.

보행자 위험영역은 세계 고정 횡단 영역, 전방 공간은 현재 Ego 기준 영역으로 이미 분리되어 있었다. 새 재출발 정책·Controller·별도 tick이나 sensor bypass를 만들지 않았다. `pedestrian_resume.py`·`scenario_sensors.py`·Controller를 포함한 나머지 운영350개 바이트 동일. 원본 성공/실패·Git index·미커밋 작업 보존.

## 새 사용자 실행

파일 준비 완료이며 새 시점 실제 주행은 NOT_RUN이다. Helper 검증에서 unpublished draft를 메모리로만 치환했으며 승인 게시/claim은 하지 않았다. 사용자 PowerShell의 현재 Windows 읽기전용 gate→OBSERVE→공식Launcher/UAC Apply→단일 실제 관찰→Q 또는 유한 기한→최종제동/Actor·World·spectator·core·프로세스 정리→UAC Restore와 독립readback→평가기 흐름을 유지한다. 1회·자동재시도0회다. 콘솔을 Restore 완료 전에 닫지 않는다. WSL Running과 시험 소유 프로세스 종료를 별도 기록하고 무관한 배포판을 종료하지 않는다.

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-resume20-live-06\observe-once.ps1'
```
