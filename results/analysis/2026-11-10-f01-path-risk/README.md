# F01 road19 — 경로 위험 기반 재출발 및 새 단일시험 준비

**F01_PATH_RISK_OFFLINE_PASS / NEW_SINGLE_TRIAL_PREPARATION_READY / ACTUAL_NOT_RUN / M4_INCOMPLETE.**

최신 실제 Run `m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e`의 미커밋 운영354파일과 정확히 같은 상태에서 시작했다. 운영 **2파일 수정·352파일 동일**, 관련 검사1파일 추가. Git index 해시 및 재처리 원본 2202개 해시 동일. 과거 성공/실패/크래시·소진된 승인과 실행 폴더는 수정하지 않았다.

## 운영 변경

| 파일 | 변경 |
|---|---|
| `src/autonomy/adapters/pedestrian_clearance.py` | 승인된 person 후보 각각의 RGB 전체 박스와 Depth 지지로 종·횡 위치 오차 범위를 계산하고 원본 RGB 영역을 전달한다. 복수 후보 자체의 veto 제거. |
| `src/autonomy/pedestrian_resume.py` | strict 후보 계약, 차체 경로 침범 veto, 연속 관측 연결, 미확인/소실 후보 보존, 안전 확인과 재진입 정지를 기존 단일 상태 소유자에 연결한다. |
| `tests/test_f01_path_risk.py` | 복수 안전/위험/미확인/재진입, 연속 연결과 미확인 후보 소실, strict wire/통신, 공식 생성→목적지 경로 집중검사. |

기존 .5 confidence·정확히 같은 박스의 중복 제거만 유지한다. 서로 다른 두 후보는 병합하지 않는다. 전체 RGB 실루엣을 근거리 Depth±.65m 및 기존 .4m 위치 여유로 둘러싼다. 후보 위치는 현재 센서 Ego 자세와 고정된 road19 직선 경로에 투영한다. 경로 반폭은 `max(1.5m, 실제 Ego 반폭+.5m)`이다. 정상 Depth의 지면/차체 공간/prefix 알고리즘과 실장은 그대로이며 재처리 각 정상 프레임의 prefix가 이전 결과와 일치했다(초기 지면 안정화2프레임 제외).

기존 1m 이상의 성인 몸체 높이 조건을 위치 지지 조건으로 바꿨다. 온전한 박스/기존 aspect 제한·20개 이상 coherent Depth·세로 .15m 이상·박스 가로와 세로 각각70% 이상 Depth 지지를 요구한다. road19의 두 번째 후보는 frame116832에서 높이 약.76m, 가로/세로 약92%/93%를 측정했다. 이는 객체의 정확한 신원이나 완전한 실제 몸체를 보증하지 않는 센서 실루엣 가정이다. 가림/잘린 박스·부족한 Depth는 UNKNOWN이다.

각 후보의 경로 밖 위치와 비접근/이탈 경향을 연속 확인한다. 프레임마다 가능한 모든 이전 대응을 유지하고, 확인 구간의 시작 후보를 같은 연속 연결로 전달한다. 정지1초 이후 .5초 연속 확인과 기존 전방 Depth 거리 조건이 모두 성립해야 출발한다. .1m 이내 위치 변동은 기존 .4m 오차 여유 안에서 처리하며, 느린 안쪽 이동도 전체 확인 구간 변화로 차단한다. 미확인 RGB 후보가 사라지면 기억하고, 관련 없는 새 박스가 수만 채워도 해제하지 않는다. 새 관측의 겹치는 RGB 영역으로만 해당 미확인을 해소한다. 후보/연결 메모리는 유한하며 넘치면 HOLD한다.

안전 해제 뒤에도 Depth 제동거리 제한을 계속 적용하고, 측정 후보의 재침범이나 새 미확인 후보는 다시 정지한다. 이미 안전 해제된 뒤 사람이 시야 밖으로 나가는 것 자체를 새 CLEAR 근거로 쓰지 않는다. HOLD 중 검출 소실로 재출발하지 않는다. 온라인 판단에는 장애물 GT, NPC 완료 상태, 시나리오 보행자 수가 들어가지 않는다.

유지: road19/lane−1 80m·횡단44m·20km/h 목표/25 주의, RGB/Radar/Depth 실장·factory/callback, DDS·단일 Controller·SR 단일 tick/apply, .2초 정상/Abort·.05 guard, 목적지1초 정지, spectator/Q/원복. 공통 codec/Controller/SR 소스는 바꾸지 않고 기존 typed converter로 확장된 clearance를 운반한다. 구 wire는 실제 경로에서 거부하고, 과거 입력의 명시적 변환은 오프라인 재처리에서만 사용한다.

## 실제 저장 입력 비교

| 입력 | 수정 전 | 수정 후 |
|---|---|---|
| road19 정상554프레임 | 재출발 해제 없음, 복수 후보 veto | frame **116839**에서 .5초 확인 후 해제, 마지막117132까지 유지 |
| road19 경로 침범 | 기존 위험 정지 | 측정 침범61프레임 모두 target0/HOLD |
| road19 미확인 | HOLD | 위험 이후 위치 미확인1프레임도 target0/HOLD |
| road12 정상547프레임 | 최초110026 해제, 과거 실제 목적지 성공 | 최초109943 해제,109963의 미확인 추가 후보 이후 HOLD |

road19 frame116839 두 후보의 오차 포함 횡 범위는 **6.919~8.904m**, **8.801~10.689m**이다. 반폭1.5m 경로 경계에서 각각 최소5.419m/7.301m 떨어져 있다. frame116832도 두 후보 각각을 측정·투영했다. 상세 좌표와 상태는 `replay-assessment.json` 및 `road19-final-policy.json`에 있다.

요청 구간 중116792~117132의 저장 RGB/Depth/person을 처리했다. **117133은 마지막 명령의 다음-frame readback이며 새 정상 RGB/Depth/person 요청 원본은 없다.** 이를 관측 입력으로 만들어 내지 않았다.

총1,101개 저장 입력을 운영 생산기→strict codec→독립 core/Controller로 재처리했다. 상태 연결 수정 후에는 같은 투영 결과를 재사용하되 원본 검출 박스를 운영 normalize 함수로 결속하고 codec/core/Controller 전부 다시 실행했다. 최종 생산기의 원본 재검사116829~116841에서도 후보 좌표·박스·Depth prefix가 캐시와 정확히 일치했다. 원본 해시와 처리 방법은 `replay.py`, `replay-policy.py`, `assess-replay.py`에 남겼다.

**한계:** 저장 입력 재처리는 새 명령에 따른 실제 차량 움직임이 아니다. road12 과거 성공 원본은 그대로 유효하지만, 새 정책은 미확인 추가 후보를 더 엄격히 차단하므로 같은 입력 전체의 재출발·목적지 성공을 주장하지 않는다. road19 수정 후의 실제 목적지 성공·인식 정확도·DDS 지연·물리 제동은 새 시험에서 확인해야 한다.

## 집중검증과 진입 검사

- 최종 Python 집중 **6개 PASS**. 모든 후보 안전→재출발, 하나라도 침범/미확인→정지, 미확인 후보 소실/다른 후보 대체 차단, 가림/Depth 무효·stale·session 혼합·응답 중복/지연/잘못된 상태 소유자 차단.
- 공식 센서 factory/callback→관측→strict codec→독립 core→Controller→SR 적용/다음-frame readback→목적지 정지: 정상/Controller/apply/readback **각490**, ACK **1470**. 위험 감속/1초 정지/재출발/목적지1초/최종 제동·소유 센서 및 core 정리 PASS. World/센서 이미지·운동/Bus는 합성이며 실제 DDS/물리 PASS가 아니다.
- PowerShell **9파일** parse, 실제 승인검사 함수의 메모리상 실행,60초 초과 거부, 관리자 오류 기록/finally 결속 PASS. 실제 관리자 경로 함수의 `ValidateRecordPathOnly`로 한글 경로 PASS(Apply/UAC 아님).
- Windows Python import·필수 파일·선택 road19·source/helper/entry 해시·새 승인초안 검증 PASS. 사용자 Windows 현재 process/port/disk/WSL/firewall/WER 상태는 **이번에 조회하지 않았다**. 새 명령에서 OBSERVE 전에 읽기 전용 gate로 확인하고 실패하면 중단한다. WSL imports/network는 OBSERVE 후 기존 공식 준비에서 UAC/CARLA 전에 확인한다.
- 초기 fixture/재처리 API·wire 연결 오류와 후보 연결 실패 로그는 그대로 보존했다. 최종 결과는 `tests-completed-source.log`, `replay-assessment.json`, `local-entry.json`, `final-powershell-02.json`, `admin-path-check-03.json` 기준이다. 과거 전체 프로젝트 회귀는 반복하지 않았다.

지도/신호/차체·walker 배치 및 기존 원복 경로는 변경되지 않았다. 이전 road19 저장 지도 검증과 직전 실제 생성/readback 근거를 재사용하며, 현재 신호 stop-waypoint와 차체/sensor readback은 실제 준비 gate로 다시 결속한다. orientation476만으로 간섭 없음을 판단하지 않는다. 도색 정지선과 전체80m 가시거리 일반 검증은 UNKNOWN 유지. 정적 관찰 프로그램은 연결하지 않았고 RenderThread 재발이 불가능하다고 보장하지 않는다.

## 새 단일시험

- Run: `m4sr-live3-0bbb32806c3544c499a38521fc2d43ed`
- source354 고정 manifest: `verified-source-final.json`
- 위 manifest 파일 SHA-256: `91ab1620ada41f75d4880b7b7c6b84275b0118a8636986c2ddf019d95015fd02`
- helper6 manifest SHA-256: `87b1a778ab4a9dfed948dba82cddccbcc1a6c09bb0dea726947bcf4e8520377e`
- 새 진입: `f01-road19-live-04/observe-once.ps1`
- 승인초안 미공개, claim0·CARLA/WSL/SR/DDS/UAC 실행0. 사용자의 OBSERVE·UAC 확인 전에는 실행하지 않는다. 기존 Run/승인/소진 명령 재사용0.

일반 Windows PowerShell에 붙여넣기:

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-road19-live-04\observe-once.ps1'
```

현재 상태 검사 통과 후 `OBSERVE` 입력, UAC Apply/Restore 창의 **예**를 각각 확인한다. 재출발만 보고 Q를 누르지 말고 목적지 도착·1초 정지까지 관찰한다. 기존 관찰 창은 최대60 simulation초이며 Q/Ctrl+C는 안전 정리 요청이다. 원복 확인까지 콘솔을 열어 둔다. 서버 사망 시 원본 크래시와 제동/World 원복 NOT_VERIFIED를 분리해 남기고 자동 재시도하지 않는다. 소스 변경 시 이 명령의 manifest 결속이 깨지므로 새 준비가 필요하다.
