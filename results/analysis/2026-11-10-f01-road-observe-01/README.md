# F01 도로 환경 관찰 — 사용자 PowerShell 준비 완료

**MANUAL_STATIC_OBSERVATION_READY / ACTUAL_NOT_RUN / ROAD_NOT_SELECTED.**

새 관찰 Run: `f01-env-77a31757f56a42098fc8c9ca10d12ff0`. 과거 주행 Run/승인/소진 명령 재사용 없음. 이 폴더의 `execution/`은 사용자 실행 전에는 존재하지 않는다. 현재 운영353파일과 Git index는 조사 전 기준과 동일하다. 관찰 코드4파일의 별도 소스 결속을 새 preparation.json에 저장했다. 주행 시나리오/센서 설정/Depth 알고리즘/Controller/DDS 수정0.

## 일반 Windows PowerShell 명령

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-11-10-f01-road-observe-01\observe-once.ps1'
```

관리자 실행이 기본 조건이 아니다. 스크립트는 UAC/RunAs를 요청하지 않으며 방화벽/WER/WSL 설정을 변경하지 않는다. 기존 CARLA에 대한 Windows 방화벽 변경 승인이 새로 요구되면 승인 범위를 확대하지 말고 Q로 중단한다.

## 기존 경로와 필수 검사

기존 `scripts/start_m1_town02.ps1`의 Get-M1Environment/Get-M1LaunchPlan 및 M4Town02 서버 시작/로그/종료 영수증을 그대로 사용한다. 사용자 환경에서 동일한 `.NET GetActiveTcpListeners()` 조회를 실제 수행한다. 조회 실패 시 실행하지 않는다. 기존 C22GiB/D25GiB 디스크 여유·CARLA 관련 프로세스·포트 검사도 유지한다. 추가 TCP/UDP 로컬 결속 검사에서 실제 로컬 점유를 차단하고 remote port2000만 있는 연결을 서버 점유로 단정하지 않는다.

실행파일·PID·생성 UTC·부모 Launcher PID가 일치해야 단1회 RPC를 허용한다. 기존 정상 경로의240초 startup age와300초 준비 상한을 유지한다. 이 대기 중10초마다 진행 상황을 표시한다. 정확히 소유한 endpoint를 관측한 것은 RPC 성공이나 Listen 상태와 구분한다. 실제 `get_world()`/지도 해시 확인 실패 시 중단하며 재시도하지 않는다.

필수 검사 후 `OBSERVE`를 입력하면 관찰 전용 확인 파일이 이번 preparation 해시에 결속된다. 서버 최대1회, 차량/보행자/SR/ROS2 DDS/WSL0. 초기 지도는 프로세스 로컬 EngineIni로 Town02를 요청하며 설치 설정은 수정하지 않는다. 다른 지도가 나오면 load_world하지 않고 중단한다. 외부 traffic/sensor Actor가 있거나 관찰 사이 Actor 집합이 바뀌면 중단한다.

## 위치·센서·판정 범위

road19/lane−1 s3→83, 진행0/16/32/44/56/68/80m가 기본 최대7위치다. road19에서 측정 지면 모델이 안정됐고 유효거리가12m 미만이며 실제 유효 Depth 가림 반사점이 확인되면 남은 예산만 road0의44/0/80/16/32/56/68m 순서로 배정한다. 두 도로 **합계7곳 이하**, 서버 재실행 없음.12m는 추가 관찰 도로 분기 조건이며 주행 안전 허가/새 정지 기준이 아니다. 마지막 위치에서 문제가 발견되면 잔여 예산0으로 추가 road0 관찰은 하지 않는다. 무효 Depth/지면 미확인은 UNKNOWN으로 기록하며 확정 가림으로 바꾸지 않는다.

각 위치에서 서로 부모가 없는 임시 카메라3개만 생성한다. Depth와 대응 RGB는 가상 Ego 기준 `[2.35,0,2.4]m / pitch−40° / FOV135° / 960×720`으로 일치시킨다. 별도 context RGB는 뒤6m/위9m/pitch−28°/FOV110°로 도로변과 양쪽 보도를 본다. spectator도 context 시점으로 옮긴다. 가상 Ego는 저장 지도 차로 노면 기준이고 실제 차량의 서스펜션·차체 가림·센서 측위는 없다. 기존 실제 Lincoln bbox는 분석 체적 기준으로만 재사용한다. Actor ID나 가상 자세를 실제 보행자/차량 인식으로 주입하지 않는다.

기존 운영 `DepthCorridor`와 `ClearanceProducer`를 변경 없이 호출해 실제 Depth를 분석한다. 가상 자세의 Source.MOCK, ego_id=None을 명시하고 결과는 주행 codec/core/Controller로 보내지 않는다. RGB person 추론 및 재출발 판단은 이번에 실행하지 않는다. 센서결속/동일 frame·timestamp/실제 transform·속성 readback 뒤 연속3프레임으로 지면 안정과 전방 prefix를 검사한다. 관찰 소유 tick만 있고 제어 루프는 없다.

## 저장 결과

`execution/station-XX-roadN-pM/`마다 마지막 연속3개의 원본 Depth/RGB BGRA와 해시·frame·timestamp·실제 sensor pose/속성, 최종 context BGRA, `rgb.png`, `context.png`, `rgb-rejections.png`, `depth-0-40m.png`, `calibration.json`, `analysis.json`, `sensor-cleanup.json`을 저장한다. Depth PNG는0~40m 시각화이며 판정 입력은 원본 packed-depth다.

`analysis.json`은 전방 유효거리, 첫 실패 행/체적/지면 사유, 거부 픽셀4이웃, 카메라 좌표·실제 월드 반사점, 가상 차로 중심에 대한 lateral과 실제 Map waypoint/차로폭 비교를 담는다. 지도는 사후 위치 비교에만 쓰며 CLEAR 입력이 아니다. 첫 거부 반사점이 나뭇잎/가로등/경계석인지 자동 확정하지 않는다. RGB와 Depth 표시를 `execution/index.html`에서 나란히 대조한다. 실제 traffic light state/stop waypoint는 읽기 전용으로 별도 저장한다.7개 위치는80m 연속 시야의 완전한 증명이 아니다.

## 종료와 원복

콘솔 Q 또는 Ctrl+C는 stop-request를 전달한다. 콘솔을 닫지 않는다. 정상 완료/오류/중지 모두 임시 센서 stop/destroy→다음 관찰 frame 제거 확인→초기 spectator·World settings 복원/readback→초기 Actor 보존 확인을 수행한다. 관찰은180초 유한 창, 부모는210초 상한 뒤 정리를 요청한다.

부모 PowerShell은 생성 영수증과 현재 PID/시각/경로/부모를 대조한 서버에만 CloseMainWindow를 전송하고 최대60초 정상 종료를 기다린다. kill/강제종료/외부 프로세스 종료는 하지 않는다. 실패하면 잔존 및 원복 미검증을 기록한다. 최종 프로세스/포트 readback, 자식 stdout/stderr/exit, 최초 PowerShell 오류, `execution-closed.json`과 `observation-result.json`을 보존한다. 방화벽/WER/UAC 변경0이므로 해당 Apply/Restore는 없다.

첫 사용자 실행 시도부터 단일사용이므로 사전검사에서 실패해도 같은 명령을 재실행하지 않는다. 이번 command는 관찰만 수행하며 도로 선정/시나리오 변경/20km/h 주행으로 자동 연결되지 않는다.

## 준비 검사

Python 고유8 + PowerShell6 = **14개 직접 영향 검사 PASS**. 외부 World/센서 입력은 대역: 실제 콜백 수집 코드·원본 저장·운영 Depth 생산기·거부좌표 변환·소실/무효/혼합 프레임·7위치 및 조건부 대안·사용자 중지·정상/오류 자원 정리 검사를 수행했다. PS는 구문 및 로컬/원격 포트 의미, PID/부모/시각/경로/포트 소유권을 대역 값으로 확인했다. 최초 편집의 Read-SurveyStop 닫는 괄호 누락은 구문 단계에서 고쳤다. 실제 query/서버/Windows 권한/이미지 검증을 PASS로 표기하지 않는다. 기존 전체 검사나 주행 성공 기능을 재실행하지 않았다.
