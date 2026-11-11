# F01 road19 20km/h 단일 실제시험 준비 — 2026-11-10

**F01_ROAD19_SINGLE_TRIAL_PREPARATION_READY / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 운영 변경과 집중 오프라인 검증을 완료했다. 실제 Windows 현재 상태/WSL 실행 환경/새 도로 가시성은 현재 PASS가 아니며 사용자 진입 시 필수 gate로 확인한다. 이번 작업의 CARLA/WSL/SR/DDS/UAC 시작·승인 공개·claim·actual은 모두 0이다.

## 최종 Run과 실행

- 최종 Run: `m4sr-live3-12dcf6ae6f864246b0584a21c967a485`
- 준비 폴더: `../2026-10-12-m4-system-integration/f01-road19-live-02/`
- Source **354**, helper **6**. 출발점은 마지막 실제 Run `m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361`의 353개 source와 전부 동일했으며 그 승인/Run/실행 명령은 재사용하지 않았다.
- 최종 source 증거: `verified-source-final.json`, SHA-256 `b6f46335ca54c8477fc532a193cbd742cb04d1ae650b4a2db64ec75336c6f81c`.
- helper delivery manifest SHA-256: `dba2c498d5225a43568dfd1e075f16198704b39ebff2921f2357ed1b55b3f178`.
- 승인 초안 SHA-256: `70dce7c7ce2fa7e0f926d6d90082e878e223eb4d4c5997244e34b8e03baba207`. `execution_authorized` 필드는 미공개 초안 안에만 있다. `observation_ready=false`, `diagnostics_ready=false`; OBSERVE와 공식 준비 절차 전 실행 권한으로 소비할 수 없다.
- `f01-road19-live-01`의 미사용 초안은 heading 수정 전 소스에 결속되어 SUPERSEDED 처리했다. 명령 미발급·실행/claim 0이며 사용하지 않는다.

사용자 Windows PowerShell에서 아래 명령 **한 번만** 실행한다.

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-road19-live-02\observe-once.ps1'
```

새 Windows 읽기 전용 조회가 통과한 뒤 `OBSERVE`를 입력한다. 기존 공식 Launcher→WSL import/네트워크 검사→UAC Apply→CARLA→SR/DDS 단일시험→Restore/독립 readback 흐름이다. 최대 **60 simulation초**, 목표20km/h·25km/h 주의 기록. Q/Ctrl+C는 SR 종료·최종 제동/확인·자원 원복을 요청한다. UAC Restore와 최종 결과까지 창을 유지한다. 자동 재시도·road0 대체는 없다. 명령 발급 후 운영 소스 또는 entry/helper 변경 시 이 결속은 무효이며 새 manifest/Run이 필요하다.

## 실제 운영 변경 범위

기존 **7개 수정**, **346개 바이트 동일**, route **1개 신규**. 전체 353개 재개발이나 이전 전체 회귀를 하지 않았다.

- `config/scenarios/remote_pedestrian_resume20_v1.json`
- `src/autonomy/adapters/scenario_actuation.py`
- `src/autonomy/adapters/scenario_pedestrian_resume.py`
- `src/autonomy/adapters/scenario_pedestrian_trial.py`
- `src/autonomy/scenario_endpoint.py`
- `src/autonomy/scenario_pedestrian_resume.py`
- `src/autonomy/scenario_pedestrian_trial.py`
- 신규 `config/routes/f01_road19_resume20_v1.json`

road12 P1A route를 잘라 쓰던 선택을 road19 저장지도 161점/.5m 명시 경로로 분리했다. road/lane·차체·NPC 감독은 선택된 config에 결속했다. RESUME20의 보행자 생성 heading만 횡단 진행 방향과 일치시켰다. 기존 road12 저속 F01/P1A 선택은 보존했고 세 profile의 map 결속 직접 영향검사도 PASS다. 공통 파일의 road12 값은 그 legacy 선택에 남아 있으며 road19의 선택 경로로 사용하지 않는다.

RGB/Radar/Depth factory·callback·blueprint·부모/session/frame 계약, strict codec·독립 peer/core·DDS 코드, Controller·PI, SR 단일 tick/apply, 위험/공간 확인 정책, spectator, Q/finally/원복 운영 경로는 기존 그대로다. 새 카메라·별도 tick·새 rendering 경로 및 정적 환경 관찰 프로그램 연결은 0이다. 준비 폴더의 entry 4개와 file-only 생성기, 집중검사 2개, 본 증거/문서만 추가했다.

## 지도·신호·방향·차체

| 항목 | 확인 결과 |
|---|---|
| 경로 | Town02 road19/lane−1 s3→83, 79.999997m, 횡단 progress44m/s47 |
| 출발/목적지 CARLA XY | (55.659309,306.532379) → (135.659302,306.559509) |
| 보행자 CARLA XY | (99.658121,310.047302) → (99.662018,298.547303) |
| 방향 | Ego +0.019417°, walker −89.980583°; Depth 전방 투영 양수·pitch −40° |
| Ego 실제 저장 bbox | 시작/끝 포함 161위치×8=1,288꼭짓점, 모두 road19/−1 비교차로. 최소 차선 측면 여유 1.080023m |
| walker 실제 저장 bbox | 실제 역변환 XY 반폭 약 0.187681m < 검사 envelope .3m; 횡단 Action 연장점까지 504개 모서리 검사 |
| 신호 | 저장 실제 traffic-light 24개 actor pose↔지도 landmark 결속. 476 정지 waypoint는 road19/+1 s11.468084, (64.128754,302.535248). 선택 −1차로 stop 없음 |
| 새 실제 진입 | 매번 현재 모든 traffic-light stop을 읽고 −1차로 s0..87.5 간섭·목록/정지점 누락·476 반대차로 결속 실패 시 Actor 생성 전 차단 |
| 남은 관측 | 도색 정지선 픽셀·80m 연속 가시성·새 실제 차체/센서/접지·물리 제동 미측정 |

신호 무간섭은 orientation 정보만으로 결론 내리지 않았다. 저장 실제 stop-waypoint 근거와 현재 실행 재확인 조건을 구분한다. 기하 제동 모델은 20km/h·감속2m/s²·지연.35s에서 필요11.660494m/여유공간16.300839m이며 실제 제동 보장이 아니다. `geometry-signal-proof.json`, `body-direction-proof.json`에 수치와 원본 SHA가 있다.

## 집중검사와 실행 전 결함

고유 Python **6개 최종 PASS**, PowerShell **21개 조건 PASS**, 최종 PS **9개 구문 PASS**. 최종 local import/file/source/helper 검증과 한글을 포함한 실제 관리자 record 경로 검증 PASS. 이들은 현재 Windows 포트/프로세스·WSL 실제 import 성공을 대체하지 않는다.

- 저장 지도/XOSC schema/production `prepare_xosc`·기존 SR NPC parser/PedestrianControl·횡단 Action 연결 PASS.
- 운영 sensor factory/callback→RGB/Radar/Depth 관측→strict codec→독립 core→단일 Controller→SR apply→다음 frame readback: **각563**, ACK **1689**. 신규 위험→감속→1초 정지→완전 이탈/연속 공간 확인→재출발→목적지1초→최종 제동/정리 PASS. NPC 11.4m. 자료·World·Bus·물리는 합성으로 공급했으므로 실제 ROS DDS 전송/렌더링/물리 성능의 PASS가 아니다.
- Depth 무효 시 target0/가속 차단, 잘못된 frame/codec·중복/지연/owner 오류 시 정상 제어 중단, active server 사망 시 제동 전달·World 복원을 확인했다고 기록하지 않음 PASS.
- 실제 entry의 권한 조회 실패·잔존 worker/PID/포트·디스크 부족·WSL 목록/파일 import 오류·방화벽/WER drift·서버 조기 사망을 대역 입력으로 검사했다. 빈 조회 배열이 null이 되는 연결 결함을 수정했다.
- 기존 road12 hardcode/선택 route 불일치와 walker 반대 heading을 수정했다. heading 변경의 직접 영향을 확인하려고 종단 1개만 다시 실행했다. 과거 24개 전체 회귀는 반복하지 않았다.
- 초기 검사 환경 numpy import 누락, 중복 signalReference ID 처리, XOSC 증거 파일 재사용 오류는 각각 검사 PYTHONPATH·고유 ID 대조·새 증거 하위폴더로 수정했다. 초기 ERROR/FAIL 원본 로그는 보존했다. 관리자 경로 출력 인코딩은 원본 `admin-path-check-02.json`과 별도로 UTF-8 정확 일치 `admin-path-check-03.json`으로 확인했다.

최초 정상 가속 전 기존 유효 RGB/Radar/Depth, 센서 부모/session·동일 frame/readback·전방 가시거리/제동거리 gate를 유지한다. 1초 정지·완전 이탈·0.5초 연속 안전 확인을 완화하지 않았으며 재출발 뒤에도 현재 전방 공간 검사를 계속한다. 미관측은 CLEAR가 아니다. 기존 충돌/차선/속도 `RECORD_CONTINUE` 진단과 기술 오류/보행자 위험 안전 제동은 별개다. 결과 `formal_pass=false`는 기존 진단 관찰 정책이며 모든 정식 평가를 완료했다는 뜻이 아니다.

## 사용자 실행 시 새로 확인할 사항

`capture-current.ps1`는 OBSERVE 전 Windows boot·관련 프로세스 소유권·TCP2000–2002 listener/연결·UDP·디스크 C22GiB/D25GiB·WSL2 Ubuntu 목록·현재 방화벽 양 Store/WER·필수 파일/Windows import를 읽는다. `wsl --list --verbose`는 목록 조회이며 배포판 실행은 아니다. 실패하면 최초 오류와 snapshot을 저장하고 중단한다. 이 작업에서는 해당 OS 조회를 실행하지 않았다.

실제 WSL IP/네트워크·Linux peer/core import는 OBSERVE 후 기존 Launcher의 필수 단계로, UAC/CARLA 이전에 검사한다. 이를 사전 완료라고 주장하지 않는다. UAC Apply/Restore는 기존 허용 record 경로·최초 stdout/stderr/exit 기록·finally·독립 Windows readback을 그대로 사용한다.

최근 두 정적 관찰의 RenderThread 크래시는 각 execution 원본/해시와 `static-observation-crashes/`, `static-observation-crash-originals.json`으로 보존했다. 두 번째 관찰도 영상0·서버 사망·World/spectator/sensor 원복 NOT_VERIFIED다. 현재 관련 프로세스가 없다는 독립 새 조회는 하지 않았다. 정상 F01 경로 재사용이 네이티브 크래시 재발 방지를 보장하지 않는다. 서버 사망 시 Windows crash 원본/종료와 제동 전달 불명·World 원복 불능을 별도로 기록하며 자동 재시도하지 않는다.

## 보존과 산출물

`original-sources/`와 `before.json`에 시작353개 원본을 보존했다. 마지막 실제 Run 및 정적 관찰 두 execution 해시 재확인 PASS, Git index `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9` 동일. HEAD/index 수정·reset/clean/add/commit/push 0. README/HANDOFF에는 이번 최신 상태만 앞에 추가하고 과거 본문은 바이트 그대로 보존한다.

검사 원본: `geometry-test-05.log`, `flow-test-01.log`(Depth/통신), `flow-test-02.log`(최종 heading 종단), `server-loss-test-01.log`, `entry-check-01.json`, `final-binding-02.json`, `final-powershell-02.json`, `local-entry-check-02.log`, `admin-path-check-03.json`. 현재 준비 완료는 사용자 단일시험 진입 준비를 뜻하며 실제 road19 주행 성공/가시성/M4 전체 완료를 뜻하지 않는다.
