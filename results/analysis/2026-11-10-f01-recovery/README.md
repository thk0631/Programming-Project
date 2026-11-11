# F01 관측 패킷·전진·코어 종료 복구 — 2026-11-10 KST

**F01_RECOVERY_OFFLINE_PASS / MANUAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE.**

새 Run `m4sr-live3-4e95b6f8bbf14540a2753572652e1789`. 준비/실행/승인 소비는 수행하지 않았다. 기존 사용자 PowerShell Launcher, OBSERVE, UAC Apply/Restore, 단일 CARLA/WSL/SR 실행·재시도0, 필수 포트/환경 검사·원복을 재사용한다. 이 판정은 오프라인 준비 완료이며 실제 CARLA 인지/물리/DDS PASS가 아니다.

## 실패 Run에서 확인한 사실

실패 Run `m4sr-live3-29c992c79f63409db8841aee9bcfebfa`와 승인/명령은 소진된 원본으로 보존한다. 실제 초기 준비와 정상 제어15회 후 객체 상한 오류, 제동 후60sim초 관찰, 원격 종료 실패 `DEBUG_INCOMPLETE`가 있었다. World/Actor/CARLA/Windows 방화벽·WER 복원은 확인됐으나 코어 exit -6·runner exit1, 당시 마지막 WSL Running을 성공으로 바꾸지 않는다.

1. frame120201 RFDETRNano CUDA 저장 검출145개 중 기존 신뢰도>=.1/분류 선택으로 crossing16·person33이 만들어졌다. RGB raw index1/2/8의 person 후보만 Radar 위치 근거가 있고 총5개 반사점, 위험영역 내부점0이다. 나머지30개는 위치 근거가 없다. 최고 신뢰도 .830867 후보(index0)도 Radar 위치 근거가 없으므로 실제 Actor로 인식했다고 간주하지 않는다. 같은 상자의 car/bus/truck/person 분류 및 서로 겹치는 person 후보는 독립 객체 수나 같은 사람이라는 증거가 아니다. 기존 association은 동일 feature에 겹치는 상자의 반사점을 최고신뢰도/최저index 대표에 한 번 배정하고 provenance를 남긴다. 생산기는 최대300 raw 후보를 받지만 공통 표면 codec은 feature당32개이므로 RGB-only 항목까지 전송하던 연결이 불일치했다.
2. 최초15요청 모두 base/final=4km/h, brake0, throttle .5018~.7411이며 정상 적용값/다음frame readback이 일치했다. 앞13개 readback 기어0·속도0, 마지막2개 기어1·GT속도 .184725/.553535m/s였다. 진행 .026199m 직후(.75sim초)에 패킷 오류가 발생했다. 출발을 막는 target 제약은 발견되지 않았으며 자동변속 내부 지연의 세부 물리 원인은 계측되지 않았다. Controller/PI/기어/목표속도를 바꾸거나 직접 throttle를 주입하지 않았다.
3. peer는 request16 BEGIN ACK 이후 codec 상한 오류로346.255396s에 Abort, 다음frame 제동 readback은346.264785s에 확인했다. 부모가60sim초 관찰 종료까지 코어 STOP을 미뤄 remote cycle이 pending 상태로 남았고 CYCLE_DEADLINE이 발생했다. 이어 stdin buffered reader daemon이 남아 Python `_enter_buffered_busy`로 exit -6. 최초 오류와 후속 종료 오류를 분리해 보존한다.

연결 표 원본: `saved-failure-analysis.json`(15요청 base/final/proposal/API/readback/gear/속도/거리/F01), `failure-order.json`(Abort→제동→코어 종료), 과거 Run의 raw RGB/Radar/commands/phase/worker 자료. 과거 전체 해시 검사는 하지 않았다.

## 운영 수정

- F01 공식 factory 선택에만 bounded surface 정규화를 연결했다. 원본 RGB 검출은 그대로 기록한다. Radar 측위 없는 후보는 UNKNOWN 진단으로 보존하며 wire 표면 객체에서 제외한다. 정확히 동일한 표면 측정만 중복 제거하고, 상자 겹침으로 독립 객체를 합치지 않는다. supported 점/위험점은 누락하지 않는다. 기존32개 상한은 유지한다.
- 정규화 후32개 초과는 앞32개 절삭 대신 `UNKNOWN / CONFLICT_CAPACITY_STOP`으로 전송한다. 기존 단일 `PedestrianStopHold`가 영구 정지로 제한하고 독립 peer의 proof 검증도 같은 의미를 확인한다. 관측 소실로 해제되지 않는다. capacity 정지를 실제 신규 person 위험에 의한 성공으로 평가하지 않는다. 원본수/위치근거유일수/전달수/제외index와 이유/overflow를 `front-observations.jsonl`에 기록한다. 다른 기존 conflict profile의 생산 의미는 바꾸지 않았다.
- 디버그 제어 오류 후 제동/readback 시도를 마치면 기존 peer→OwnedScenarioWorker→STOP LF→core/IO 정리 경로를 즉시 호출한다. 관찰 종료까지 pending remote cycle을 방치하지 않는다. 남은 화면/tick/제동 관찰은 기존 SR owner만 수행하며 정상 제어를 재개하지 않는다. 실제 deadline을 넘은 오류는 여전히 실패다.
- core의 stdin daemon을 없애고 같은 운영 owner loop에서 Linux stdin pipe를 nonblocking select/os.read로 확인한다. STOP LF·잘못된 종료·EOF를 구분하며 예외를 정상 성공으로 바꾸지 않는다. 정상/Abort .2초, guard .05초, core close5초 및 cleanup reserve20초는 변경하지 않았다.
- bbox 하단 .2415m와 지도면의 차이를 측정된 발 접촉 실패로 판정하지 않는다. debug에서는 도로 reference 상태·최초/마지막 값·상태 변화 횟수·누적 횟수를 별도 진단으로 기록한다. geometry/finite/부모/World·센서/제어 계약은 유지한다. 충돌/속도/차선/간격 성능 위반의 RECORD_CONTINUE 선택은 유지한다.
- 콘솔에 Ego 진행거리, NPC start/stop/이동거리, 확인된 base/final target·throttle/brake·readback frame·제약 원인과 마지막 적용을 추가했다. 과거 확인된 throttle와 현재 Abort 제동은 frame과 LAST APPLY로 구분한다.

운영 source347개 중 **9개 변경/338개 동일**. 신규 운영 프레임워크/Controller/ROS node 없음. 변경 목록/해시: `verified-source.json`. 기존 Controller·20km/h 전역 목표와 이번4km/h 목표/5km/h 감독값, 기존 안전 시간 계약·Git index 보존. 새 검사 `tests/test_f01_recovery.py` 및 새 Run별 인계 파일만 추가했다.

## 집중검증 결과

고유 **Python11 + PowerShell9 = 20개 최종 PASS**. Python method 실행27회=24PASS/2FAIL/1ERROR; 초기 실제 연결 결함 F01_TARGET_PROOF와 검사 fixture/기대값 오류 원본은 test-01~08.log에 보존했다. 전체 프로젝트 검사를 반복하지 않았다. 추가 source/helper/미게시 승인 결속 검증은 `new-run-binding.json` PASS.

| 범위 | 결과 |
|---|---|
| 저장145 raw 검출/33person 정규화 및 최초15 actual 제어 연결 | person33→3, 반사점5 모두 보존, 모든15 정상가속/API/readback 대조 |
| 위치근거32/33/100 및 동일box중복64/66 입력 | 정상32 표현 또는 capacity UNKNOWN 정지, codec/원격core/단일Controller/적용/readback/ACK/정리 PASS |
| 공식 센서/콜백→저장 검출 재현→codec/독립 peer-core→Controller→command-driven 외부 물리 | 정상 **176/Controller176/적용176/readback176, ACK528**; Controller 명령을 외부 물리 대역의 유일 Ego 구동 입력으로 사용 |
| Ego1m→NPC→신규위험→감속/정지→소실 유지 | 첫13주기 지연 재현 뒤42번째 추가주기에1m 트리거; 저장 SR ParameterRef/CheckParameter·trajectory parser·PedestrianControl로 NPC **6m** 횡단/복귀/정지; Ego 최종5.295m, 합성 위험 시1.222584m/s, 실제 운영 F01 평가의1초정지/소실유지 PASS |
| 원래 상한 결함을 remote BEGIN 이후 재현 | 정상1/ACK3 후 request2 BEGIN, 상한 오류/Abort/다음frame 제동; remote cycle deadline 이전 core close, 추가 Controller0; 관찰 **60sim초** 유지/최종 정상 owner 종료·정리 |
| core stdin 종료 | 실제 로컬 Python pipe 정상exit0 / 의도적 오류exit1, buffered-reader fatal 없음. 실제 Linux/DDS 자식 실행은 하지 않음 |
| spectator/콘솔/Q | 운영 runner의 실제 spectator 설정 호출·Ego/횡단 지점 투영, 정상/오류 콘솔 렌더링·Run-bound STOP 1회 게시 검증. 실제 창/가림은 미검증 |
| 영향 회귀 | 기존 F01 공식27/ACK81, F01+P1E38/ACK114, P1A/P1E 공식 첫요청 각1/ACK3, 기존5종 제어오류 후 관찰/재출발 차단 PASS |

주요 종단 `motion-integrated.json`, `capacity-remote.json`, `error-cleanup.json`, `native-stop-input.json`, `spectator.json`; PS validator/console JSON와 log. 외부 World/Actor·ROS API Bus·시계·물리는 대역이며 실제 sensor backend 정확도·CARLA 물리·DDS 실시간 성능의 PASS가 아니다. 인지에 GT/Actor ID를 주입하지 않았고 합성 위험 입력은 실제 저장 검출과 명시적으로 구분했다. NPC 명령은 기존 SR 구현을 호출했고 Ego 제어는 기존 Controller/actuation만 호출했다.

## 새 단일시험 인계

- 새 Run `m4sr-live3-4e95b6f8bbf14540a2753572652e1789`, profile `remote_pedestrian_stop_live5_v1`, Town02/40m/Ego1·walker1·정적monitor1, 목표4·감독5km/h, diagnostic_observe_v1 60sim초, 단일실행/재시도0.
- source347/helper6와 새 승인 초안/새 지시 범위/새 release/새 콘솔 entry SHA256을 결속했다. `approval-awaiting-operator.json`의 observation_ready=false; 승인 미게시, claim/Launcher/WSL/UAC/CARLA/SR/DDS 실행0. 이전 승인·실패 Run·실행 소진 기록을 복사하지 않았다. 기존 helper 코드 template만 재사용했다.
- 명령: `../2026-10-12-m4-system-integration/f01-debug-live-02/POWERSHELL_COMMAND.txt`. 일반 사용자 PowerShell에서 실행, OBSERVE 후 기존 UAC Apply/Restore를 사용자가 승인한다. 필수 조회/초기 제동·준비가 통과한 동일 실행에서 바로 주행한다. Q 또는 Ctrl+C 입력은 Run-bound STOP→SR 종료 제동/정리→UAC 원복으로 이어진다. 콘솔 창은 원복 결과가 나올 때까지 유지한다. 자동 재시도 없음.
- 런타임 최초/정상/실패값은 새 Run sensors/commands/front-observations/actuation-evaluation·debug-status·phase·core stdout/stderr에 보존하고 기존 evaluator와 execution-closed/restored-readback/network-result로 주행·코어·World/Actor·Windows·WSL 상태를 분리 판정한다.

남은 실제 확인: 현재 사용자 환경의 필수 포트/WSL gate, 실제 GPU person 정확도/가림/Radar 결합, CARLA 출발·제동·1초정지, Linux stdin/실제 DDS 종료 타이밍, 실제 spectator 화면과 UAC/WSL 최종 복원. 초기 gear0 체류 시간이 재발해도 가속을 인위적으로 주입하지 않는다. 관측 근거가 부족하면 UNKNOWN 경계 접근/정지 유지 정책을 유지한다. LEFT s5/RIGHT465/R85/35kmh/정속 튜닝은 범위 밖이며 **전체 M4 미완료**다.
