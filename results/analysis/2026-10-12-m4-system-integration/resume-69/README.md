## 2026-11-02 — M4 재개69 종료: 준비 관측 수정·재관측 실측 / Live3 차단 / M3 교차차량 후보 구현

**실제 정상0/3, LIVE3_PREFLIGHT_BLOCKED**. 새 직접승인으로 Run `m4sr-live3-2fed114eee4741c3ac2338e038b15b4d` 단일시험. WSL/CARLA 각1, UAC Apply/Restore 각1(exit0); RPC/SR/ROS2 peer·core/인지/센서/Actor 생성0. step/consume/apply/readback/ACK 모두0. 정상 CYCLE 자체가 미진입이므로 R67 소스검증 이동 효과와 CYCLE_DEADLINE 재발은 NOT_VERIFIED. 재시도0·승인소진.

관측기 실제 개선은 확인했다: enum FinWait1을 올바르게 정규화하고 불완전 관측을 즉시오류 대신 재관측했다. 총 **15개 OS관측**, RPC Listen관측 7개, 불완전관측 14개, FinWait1 정상정규화행 5개. 그러나 null이 남아 **PREPARATION_DEADLINE_300** 종료. null/미확인을 Listen이나 PASS로 바꾸지 않았다. 독립OS조회에서 adapted null의 CIM 원값 UInt8 **0**을 저장했으며 왜 그렇게 관측되는지는 UNKNOWN. 일반권한 CIM조회 거부1은 원본기록 후 승인범위 읽기전용 승격조회로 확인; actual 재시도가 아니다.

서버 정상창닫기·exit0/강제종료0·프로세스/포트0. Windows Persistent/ActiveStore 두규칙·WER 독립원복 PASS. holder STOP LF/exit0, 즉시Running 이후 **13:18:09 KST 독립조회 Stopped**. World/Actor복원은 RPC미진입으로 NOT_VERIFIED/NOT_RUN; 제동 NOT_EXERCISED. 운영284·helper6해시불변, 소스동결 유지. 관측기 운영1파일 최소수정·집중29/기존관련67 첫실행PASS, 전달/코어전체 반복0.

지시D에 따라 준비 분석에서 멈추지 않고 서버종료/소스검증 후 **`experiments/m3_crossing_yield/`에 교차차량 양보 후보를 별도 구현**했다. 충돌구역·센서자료형, 차체크기/위치불확실성을 포함한 제한된 등속 진입구간, 접근감속→정지유지→신선한 명시적 자유공간근거·연속확인 후 해제, 관측소실/가림UNKNOWN·invalid/stale/시계오류FAULT latch, 기존lead/signal 속도최솟값·이유 보존. 기존Controller로 HOLD proposal 계산까지 오프라인 연결. **26검사 첫실행PASS**, 합성26입력 YIELD/HOLD/RELEASE 추적 저장. 운영 import0·기본DISABLED·차량명령0. 이 결과는 실제 인지나 안전주행 PASS가 아니며 실제producer/지도adapter/free-space근거는 미구현/미검증이다.

다음 기능 우선순위: **M3 비신호 횡단보도 단일 보행자 점유·이탈확인 후보**를 같은 분리 원칙으로 구현하고 교차차량 sensor producer와 연결한다. M4 잔여 핵심은 CIM State0과 독립 OS 리스닝 근거의 한정된 교차확인·정확한 endpoint/PID 결합이며 null전체허용·추가actual자동실행은 금지. M5는 기능별 성공/안전중단/미실행 분리 및 대표환경 A/B 반복평가 연결. 35km/h·IN_ODD90%·11/9~15 핵심80%는 목표이며 달성률을 임의 산정하지 않는다.

V1·과거V2·재개68/이전실패·재개28직접FOLLOW/56C7원본·미커밋보존. Git/Notion/설치0, M3부분/M4·M5미완료. 근거 `results/analysis/2026-10-12-m4-system-integration/resume-69/assessment.json`, preparation-timing.json, cleanup-derived.json, first-blocker.json, m3-offline-assessment.json, preservation-final.json 및 `experiments/m3_crossing_yield/README.md`.

---

# 재개69 오프라인 수정 및 실제 승인 대기

## 2026-11-02 — M4 재개69: 준비 관측기 수정 완료 / 새 단일 실제 승인 대기

**OFFLINE_PREPARATION_FIXED_READY_FOR_APPROVAL**. 운영 `scripts/observe_m3_pi_preparation.ps1`의 ConvertTo-M3TcpState/Get-M3PreparationAssessment만 수정. 실제enum FinWait1·정수6·문자열의 정규화 일치, null/누락은 Listen으로 바꾸지 않고 기한 내 재관측, Listen+FinWait1 동시 존재를 구분한다. 로컬2000–2002 외부PID 점유·서버신원/종료·Fatal/Crash는 즉시차단. RPC2000 Listen 증거·240/300초·단일tick/제어기·.2/.2/.05 계약 유지.

R68의 같은 raw 값/기록된 enum형으로 수정전 UNKNOWN_TCP_STATE → 수정후 WAITING_FOR_COMPLETE_OBSERVATION 재현. 이후 합성 정상관측에서 공식 caller Replay 진행, 계속 불완전하면300초차단. 집중29 + 직접 관련 기존67 = **96개 검사 첫 실행 PASS**, helper3개parse PASS. 전달36전체·코어전체회귀 재실행0. 소스1파일·기존검사1파일 수정/신규집중검사1파일; manifest284개 중 운영변경1개뿐. R68 raw/실패판정과 최초실패 원인은 보존한다. null/FinWait1 실측발생 원인은 여전히 UNKNOWN.

새 후보Run `m4sr-live3-2fed114eee4741c3ac2338e038b15b4d`의 실제 사용할 최종 prepare-attempt-01 폴더를 기존 deliver_helpers/write_preparation_metadata로 완성했다. before/preflight-sources·helper6·manifest·경로·한글/바이트/LF 확인, 승인서는execution=false/관찰false, 소진0. 새 직접 승인 질문을 보냈고 승인 전 WSL/UAC/CARLA/DDS/추론0·정상3주기 NOT_RUN. 준비복구는 자원기동 전 오프라인 파일수정만, 기동/시험 재시도0. 새시험 예산 WSL/CARLA/SR 각1, peer/core/인지worker 각1, UAC Apply/Restore 각1, 새센서3주기·최종throttle0/brake1. 소스동결·READY전/정리후전체해시 한계 유지.

다음 구현 우선순위: M4는 승인 후 같은 작업의 실제3주기·CYCLE계측. 준비장애가 또 막으면 동일분석 반복 대신 별도 M3 영역의 교차차량 양보→보행자→측후방 차선변경 중 실제 미구현 계약부터 오프라인 기능 개발; 검증 전 정상주행 활성화 금지. M5는 A/B 시나리오의 성공·안전중단·미실행을 구분하는 통합 반복평가 연결이며 완료 아님. 이전 직접FOLLOW/C7 성공과 새actual을 구분한다. V1·V2본문·미커밋 보존·Git/Notion/설치0, M3부분/M4·M5미완료.

근거 `results/analysis/2026-10-12-m4-system-integration/resume-69/README.md`, implementation.diff, test-summary.json, PORT_AND_READINESS_CONTRACT.md, final-folder-check.json, source-manifest.json, preservation-offline.json.

---

# R69 포트·준비 계약

실제 기준: R68 server-started.json / Plan.Arguments에 -carla-rpc-port=2000, streaming/secondary 별도 override 없음. Launcher Get-M1LaunchPlan도 같은 인자. M4Town02 Engine.ini는 지도 프로필이며 이 포트의 역할을 바꾸지 않음.

공식 CARLA 0.9.16 [CarlaSettings.h](https://raw.githubusercontent.com/carla-simulator/carla/0.9.16/Unreal/CarlaUE4/Plugins/Carla/Source/Carla/Settings/CarlaSettings.h) L74–82: RPC2000, Streaming2001, Secondary2002. [CarlaSettings.cpp](https://raw.githubusercontent.com/carla-simulator/carla/0.9.16/Unreal/CarlaUE4/Plugins/Carla/Source/Carla/Settings/CarlaSettings.cpp) L113–128: RPC 지정 시 streaming=RPC+1, secondary=RPC+2, 각각 별도 override 가능. 2026-11-02 읽기 확인.

기존 준비 게이트는 **서버 소유 RPC2000 Listen 하나**, 프로세스 경로·PID·생성시각·부모, 비충돌 로그, age240 이상300 미만을 요구한다. 이번에는 세 포트 Listen 강제를 추가하지 않는다. 2001 센서스트림과 실제 연결 가능 여부는 이후 RPC/센서 readiness에서 별도 확인한다. 2002 secondary Listen은 RPC 대체 증거가 아니다. 같은 포트의 FinWait1은 리스너가 아니라 종료 중 연결이며, 별도 유효 Listen과 함께 존재할 수 있다.

정규화는 enum에 정의된 정확한 이름(대소문자 무시)과 정수/정수문자열만 허용한다. null/필드누락/owner0은 준비완료를 차단하는 불완전 관측으로 저장하고 기존 루프에서 재관측한다. 알 수 없는 비null 상태/잘못된 숫자형은 계약위반으로 즉시 차단한다. 유효한 Listen이 다른 행에 있어도 불완전 행이 남아 있으면 PASS하지 않는다.

로컬2000–2002 외부 양의PID 점유는 Listen뿐 아니라 FinWait1/null 상태여도 즉시차단한다. 원격 포트만2000–2002인 외부 클라이언트의 로컬ephemeral port는 서버 포트 점유와 구분한다. PID0/누락은 소유권 미확인으로 기다리며 허용하지 않는다. 서버 종료·다른실행파일·다른부모·추가관련프로세스·Fatal/새Crash는 불완전 소켓보다 먼저 차단한다. 기존240/300초와20초 관측주기는 변경하지 않았다.

운영 연결: invoke_m4_scenario_session.ps1 → invoke_m3_pi_preparation.ps1 → observe_m3_pi_preparation.ps1 → Invoke-M3PreparationObservation → Get-M3PreparationAssessment/ConvertTo-M3TcpState. 실제 상위 caller를 Replay로 실행했고 invocation.ObserverSha256가 새 운영파일과 일치한다. 이 경로의 PASS는 OS 실측 또는 RPC PASS가 아니다.
