# F01 CARLA 비종료 관찰 디버그 — 오프라인 완료 / 새 사용자 실행 준비

**F01_DIAGNOSTIC_OBSERVE_OFFLINE_PASS / MANUAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE.**
최신 사용자/첨부 지시가 이번 디버그 실행의 과거 즉시 종료 정책을 대체한다. 정식 프로필 기본 동작은 유지하고, `remote_pedestrian_stop_live5_v1` 승인에 정확한 `observation_policy=diagnostic_observe_v1`을 선택한다. 실행 대상은 CARLA 가상 차량뿐이다.

## 실제 변경

- Ego/monitor 수평 주행 속도와 원래 3D 속도·수직 속도를 분리. 실제 실패 `(0,0,-2.450000286)m/s`를 주행 8.82km/h로 오판하지 않는다. 원시 속도를 0으로 덮지 않는다.
- Ego·walker·monitor 모두 같은 snapshot의 유한 pose/velocity로 준비. 디버그 준비 최대5sim초, 마지막 연속1초 안정. bbox 하단0.2415m는 접촉 센서가 아니며 정밀 높이 일치로 READY를 막지 않는다. 높이·배치의 기존 기준 비교값은 진단으로 남긴다. 안정화 실패는 PREPARATION_NOT_READY·기존 제동 후 관찰 유지. 정식 기본 준비2초 유지.
- 충돌 callback, 실제 수평 과속, 차체/경로 이탈, 2m 미달 등은 값과 최초frame·횟수를 기록하며 유효한 정상 원격 명령을 그대로 적용. 시험 감독의 강제 제동으로 바꾸지 않는다. 유효하지 않은 collision callback은 충돌 품질 위반과 구별해 제어 중단한다.
- 센서·binding·freshness·DDS·명령 오류는 기존 단일 Abort 제동, 다음frame readback 및 재출발 차단. 이후 SR owner의 명시적 관찰 tick만 허용; 정상 admission/DDS 상태/Abort기한을 초기화하지 않는다. native진행 불명·서버불능·소유권 상실 등 관찰 불능은 종료한다.
- F01 PedestrianStopHold/Controller/실제 RGB person+Radar 경로는 그대로. 성공·UNKNOWN·관측 소실 후 유지 중에도 60sim초 관찰을 계속하며, 새로운 accelerator/controller/가짜 센서/자동주행 대체 없음.
- NPC 시작1m와 종료6m는 수평 이동으로 판정해 기존 SR parameter condition/보행자 action에 전달. GT는 이 시나리오 구성·평가에만 사용하고 인지 패킷에 주입하지 않는다.
- 60초 검사 중 기존 association 기록256개 소진을 발견하여 P1C/P1D의 유한 예산 방식을 디버그에 재사용(1201). history/stride/freshness는 그대로다. 차선 이탈 시 평가기 예외도 디버그에서만 결과 기록으로 전환하며 endpoint 합격으로 세지 않는다.
- 정상/Abort0.2초, guard0.05초,600wall/cleanup20초, 단일 SR tick/apply, 전역20km/h 및 이번 목표4km/h 유지. 이번 디버그의5km/h는 기록 기준이다.

## 집중 검증

고유 **Python unittest 10개(신규8+기존 영향2) 최종PASS**, PowerShell 구조/계약/콘솔 검사 **9개 PASS**. Python18회 실행=13PASS·초기FAIL2/ERROR3이며 로그01~10을 원문 보존했다. 추가 파일 전용 새Run source/직렬화/helper 검증 PASS(위19개 검사 수와 별도). 새 승인 게시·claim·외부프로세스 실행 없음.

| 흐름 | 결과 |
|---|---|
| 세 Actor 서로 다른 초기 낙하→연속 안정→공식 센서→첫 정상 Controller/apply/readback | PASS; Ego vz=-2.45, walker bottom=.2415 포함 |
| 전진→신규 person 위험→제동→물리속도 대역 감소→1초정지→person소실→60초 계속 | 정상/Controller/apply/readback 각 **1167**, ACK **3501**, 최종 제동 PASS |
| 충돌·5km/h초과·2m미달·차선/도로 reference 결손 | 원격 정상 제어 계속, 위반기록, 조기종료 없음 |
| World/부모 결속·stale·DDS무응답·readback불일치·nonfinite·collision callback오류 | 기존 제동 후 관찰 유지, 추가 정상 Controller/가속 없음 |
| 느린 안정화/5초내 준비 실패 | 각각 READY/출발불가 제동관찰, 사용자 종료 연결 |
| 실제 저장 SR ParameterRef/CheckParameter 및 XSD | 수평1m 시작·6m 종료, 수직변화만으로 trigger 안 됨 |
| 영향 회귀 | P1A/P1E 공식 준비→첫요청 각1/ACK3, 정식 F01 초기위험·속도/근접 감독·평가 정책 보존 |

`evidence-05/full-window.json`은 외부 World/Actor·시계/위치/속도·검출 backend·ROS Bus 대역을 사용한다. 운영 factory·collector·strict codec·독립 peer/core·ScenarioCoreBridge·Controller·SR boundary·readback/ACK·종료/센서worker정리는 실제 운영 코드를 호출했다. CARLA physics, GPU person 정확도, 실제DDS, 실제SR전체 프로세스·원복 PASS가 아니다. 실제 화면/가림/낙하시간/프로세스/UAC 원복은 이번 새 실행에서만 판정한다.

## 새 단일 실행

Run `m4sr-live3-29c992c79f63409db8841aee9bcfebfa`. `../2026-10-12-m4-system-integration/f01-debug-live-01/`에 source347/helper6 및 직접 지시·release·콘솔 진입 해시 결속. 과거 Run/승인/소진영수증 재사용 없음. observation_ready=false, pending승인/claim/Launcher/WSL/UAC/CARLA/SR/DDS 모두0. 형식·전달 검증 완료는 현재 포트·Windows 권한·CARLA 상태 통과를 의미하지 않는다. 기존 Launcher가 당시 필수 조회부터 다시 수행한다.

`POWERSHELL_COMMAND.txt`의 한 명령이 `observe-once.ps1`을 호출한다. OBSERVE→정식 기존 preparation1회→UAC Apply→필수조건·초기 제동→관찰60sim초→기존 종료/정리→UAC Restore→평가기·독립 원복 결과 출력. 실행 중 콘솔 Q 또는 Ctrl+C(입력으로 처리)는 Run-bound STOP 파일을 단1회 게시하고 SR owner 종료로 연결한다. 시작 전 Q는 runtime 디렉터리가 생길 때까지 대기한다. 부모 콘솔을 닫는 행위의 원복은 보장하지 않는다. 강제kill/재시도 없음. 창은 원복 출력까지 유지한다.

콘솔: phase/frame/남은sim초·request/readback·수평km/h·vz·walker gap/bbox 높이·준비/F01 상태·위반코드/횟수·차로값. `debug-status.json`, `sensors/f01-geometry.json`, 운영commands/phase/endpoint/F01 평가 기록에 실패값 보존. 높이 기준 초과 기록은 시각 bbox 진단이지 지면 접촉 실패 확정이 아니다.

디버그 평가기는 `DEBUG_OBSERVATION_COMPLETED`, `DEBUG_COMPLETED_WITH_VIOLATIONS`, `DEBUG_INCOMPLETE`를 사용한다. `formal_pass=false`, `m4_complete=false`; F01 기능 관측과 관찰/정리 성공을 별도로 기록한다. 원복은 `execution-closed.json`/`restored-readback.json`/`network-result.json`의 실제값으로 구분한다.

## 변경·보존

시작 운영346개 중334동일/12변경, 신규 `scenario_observation.py`1개로 현재347. 정확한 목록과 해시는 `final-source.json`; Controller/인지/strictcodec 정책 파일·Git index 보존. 검사파일2개 신규 및 분석/새Run 준비 파일 추가. 과거 actual/실패 원본은 수정하지 않았다. README/HANDOFF는 이번 항목을 prepend했다. 정식 F01전체 재검사나 P1C/P1D대형검사·과거전체해시·ZIP·권한진단은 하지 않았다.

현재 판정은 **사용자 새 단일 디버그 실행 준비 완료**이며 실제 주행 성공은 미검증이다. LEFT s5/RIGHT465·R85·35km/h·20km/h정속·자동재출발 보류와 M4 미완료 유지. 다른 기능을 시작하지 않는다.
