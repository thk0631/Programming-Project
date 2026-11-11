# F01 정적 환경 관찰 크래시 — 관찰 전용 최소 복구

**OFFLINE_RECOVERY_READY / ACTUAL_NOT_RUN / NATIVE_CRASH_ROOT_CAUSE_UNKNOWN.**

새 Run `f01-env-0f01c7e876b44fee93fbe0653f73798e`. 별도 사용자 승인과 당시 포트·프로세스 검사를 통과해야 실행한다. 이전 Run·승인·명령은 소진 상태로 보존한다. 도로 선정·F01 주행시험 준비 완료가 아니다.

## 실패 원본과 순서 (UTC; 한국시각은 +9시간)

| 시각 | 실제 기록과 의미 |
|---|---|
| 04:42:14.040976 | 소유 서버 PID24232 시작. 필수 포트·권한 검사 통과. |
| 04:46:14.516155 | PID/부모/경로/생성시각 결속 gate. ListenObserved=false이며 RPC 성공으로 표시하지 않음. |
| 04:46:14.977885 | world-before.json 작성: Town02 연결 완료, 초기 synchronous=false, fixed_delta=None, rendering 활성, spectator_as_ego=true. 파일 기록시각이며 RPC 정확한 완료시각은 아님. |
| 04:46:15.005845 | traffic-lights-read-only.json 작성. 이후 코드상 sync=true/fixed_delta=.05 설정 및 readback, 카메라 생성. |
| 04:46:15.028~.035 | 서버 stdout의 RenderFence 설정 출력3회. 카메라별 생성시각으로 단정하지 않음. |
| 04:46:15.268074 | 원본 CrashContext 생성/수정시각. PID24232, RenderThread 1 (23500), EXCEPTION_ACCESS_VIOLATION 0x0, SecondsSinceStart240, bIsOOM0. |
| 04:46:15.270074~.446333 | 원본 UE4Minidump 생성/쓰기 완료. |
| 정확한 시각 미기록 | worker SENSOR_CALLBACK_MISSING:rgb. 대기5초는 Town02·신호 기록 이후 시작하므로, 같은 시스템 시계의 원본 파일 시각과 코드 대기시간을 대조하면 native 크래시 기록이 callback timeout보다 먼저다. timeout의 직접 UTC와 개별 RPC 호출시각은 UNKNOWN. |
| 04:46:24.367 | 서버 stdout: UE4 fatal dialog closed. |
| 04:46:25.162 / .290586 | 서버 exit3 관찰 / 부모 SERVER_EXIT_DURING_CAPTURE 기록. 예외 발생시각과 프로세스 사망시각은 다르다. |
| 04:47:00.077831 | sensor-cleanup.json: destroy false112/113/114, removal tick timeout. 제거 확인 실패이며 사망 서버에 Actor가 현재 살아 있다는 뜻은 아니다. |
| 04:47:05.696613 | 부모 종료: worker 종료 미확인. OS기록 CARLA관련 process0, PID376 local4522→remote2001 SynSent. 로컬2000 서버 점유 증거가 아니다. |
| 04:48:10.133320 | worker observation-result.json 추가 작성. 부모 종료 뒤에도 worker가 정리 코드를 수행했다는 근거이며 최종 프로세스 종료 증거는 아니다. |

실제 root cause는 native RenderThread의 null-address 접근 위반까지 확인됐다. 함수 심볼/특정 blueprint/standalone parent/드라이버 원인은 UNKNOWN이다. bIsOOM0와 당시 stdout의 여유 메모리 기록만으로 GPU VRAM 상태를 판정하지 않는다. 3개 동시 카메라가 원인이라는 실험 증거도 없다. 크래시 XML/덤프/INI를 failure-evidence에 복사했고 원본 해시를 보존했다. Windows Application Error1000/1001, 현재 CIM PID·포트 조회는 접근 거부되어 별도 원인/현재 잔존 상태를 확정하지 않았다. 재조회·권한 상승·우회0.

## 센서 호출 경로 비교

실패 관찰의 코드 경로: world.apply_settings(sync=true,.05)→readback→RGB sensor.camera.rgb→Depth sensor.camera.depth→context sensor.camera.rgb 순서로 spawn/listen→spectator 변경→관찰 thread world.tick→snapshot→RGB queue 최대5초 대기. 생성 순서와 attach_to 없음은 당시 소스 근거다. 임시 ID112/113/114는 실패 정리 기록에 남았지만 센서별 실제 transform·첫 frame·listen UTC는 미기록이다. 요청 RGB/Depth는 가상 차체 기준 [2.35,0,2.4], pitch−40, FOV135,960×720, context는 뒤6/위9,pitch−28,FOV110,1280×720이었다. 실제 readback된 개별 자세처럼 보고하지 않는다.

성공한 src/autonomy/adapters/scenario_sensors.py는 Ego에 attach한 RGB/Depth, sensor_tick0/lens_k0/lens_kcube0, 운영 callback 큐·frame/time/pose 결속을 사용한다. tick은 SR 소유이며 센서 factory는 tick하지 않는다. 정적 관찰은 실제 Ego가 없고 관찰 thread가 단독 tick한다. 이 차이를 숨기려고 가짜 차량/부모를 만들지 않았다. 센서·world snapshot 시각 검증은 유지한다.

## 최소 수정

- observe_environment.py: RGB만 생성하고 실제 callback2프레임 확인 후 Depth 추가. 세 번째 context 센서 제거(화면 spectator 뒤/위 시점은 유지). RGB/Depth 실장값·운영 분석기·정책 불변.
- GPU callback 지연을 고정5초 첫 tick 대기로만 처리하지 않고, 단일 thread의 최대32tick 단계에서 수집. 각 이미지의 원래 snapshot으로 frame/time/pose를 확인하고 연속3쌍만 분석한다. 지연 허용은 정적 관찰 전용이며 주행 기한0.2/0.05초를 바꾸지 않는다.
- 기존 synchronous World 또는 다른 tick 개입은 차단. tick 소유권 상실 뒤 정리 tick이나 추가 World 변경도 하지 않으며 정리 미검증으로 남긴다. 생성·listen·tick·callback·오류·정리 UTC/monotonic journal 추가. 첫 예외를 finally 오류로 덮어쓰지 않는다. 기록 실패도 정리를 막지 않는다.
- 서버 exit 영수증 확인 뒤 server-dead marker를 전달. 서버 사망 시 RPC 복원 호출을 반복하지 않고 CLEANUP_NOT_VERIFIED를 유지. 일반 정리 RPC timeout2초, 첫 통신 실패 뒤 불필요한 후속 복원 차단.
- observe-once.ps1: 새 worker PID/생성시각/실행파일/argv 기록. cooperative stop30초 후 서버 사망이 확인된 경우에만 보유한 해당 child Process handle을 종료하고5초 확인. 프로세스 트리·이름 검색 kill 금지. 강제 종료를 정상 정리/원복으로 승격하지 않는다. 이전 관찰 worker 발견 시 목록 저장 후 새 서버 실행을 차단하며 임의 종료하지 않는다.
- candidates.json/body-calibration.json은 이전 파일 그대로. 운영353개·Git index·실패 원본 동일. tests/manifest/README 등은 이 새 관찰 폴더에만 추가했고 프로젝트 README/HANDOFF에는 최신 상태를 앞에 추가했다.

## 집중검증

고유 Python10 + PowerShell9 = **19개 PASS**. Python13회 실행은 기존7 + 보강된 stop1 + 신규3 + tick 변경 영향 지연callback1 + 외부tick 후 정리tick 금지 보강1; PowerShell은8개 이후 이전worker gate를 추가해9개 확인했다. 실패 실행0. 전체 프로젝트 검사/과거24개/563주기 반복0.

운영 관찰 코드의 RGB 선행 확인→Depth 추가→3쌍 분석→7위치 owner loop→센서 제거/World/spectator 복원을 합성 World/이미지로 연결했다. 늦은 callback, 누락, 잘못된 timestamp, 외부 tick, 기존syncowner, mid-tick 서버 사망, 첫 오류 보존, 기록 실패, Q 정리, 서버 죽음 확인 전 강제종료 금지, 자식 identity불일치, 정확한 소유 handle 종료, 이미 종료된 child 재종료 금지를 검증했다. 실제 렌더 크래시가 해결됐다는 PASS는 아니다.

## 다음 단일 관찰

road19/lane−1 s3→83 우선, road0/lane−1 s5→85는 유효한 짧은 가림 관측 때만 남은 위치 예산으로 사용. 총7위치·서버1회·재시도0·차량/보행자/SR/DDS/WSL0. Windows/UAC/방화벽/WER 변경0. 실제 RGB/Depth 원본·시각·자세·거부픽셀·월드좌표·HTML을 저장한다. 별도 context RGB 이미지는 없고, 동일한 넓은 FOV RGB와 spectator 화면으로 본다. 가상 Ego 자세와 실제 센서 입력은 구분한다. 7위치가80m 연속 시야를 증명하지 않는다.

현재 worker 잔존 여부는 **UNKNOWN**이다. 사용자 환경의 필수 조회에서 잔존 worker/외부 CARLA/포트 점유가 확인되거나 조회가 거부되면 실행 전 차단한다. 관리자 권한을 자동 요청하지 않는다. Q/Ctrl+C는 cooperative stop·소유 자원 정리로 연결된다. 서버 크래시 시 World 원복은 미검증으로 남긴다.

다음 환경 관찰을 별도로 승인한 뒤 일반 Windows PowerShell에서 아래 명령을 한 번 실행하고 `OBSERVE`로 이 새 Run을 확인한다. 이 작업에서 명령을 실행하지 않았다. UAC 단계는 없다.

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-11-10-f01-road-observe-02\observe-once.ps1'
```
