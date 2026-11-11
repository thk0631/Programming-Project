# M4 재개59 — LIVE3_PREFLIGHT_BLOCKED / actual 0/3

**CARLA 서버 생성 전 기존 디스크 reserve 검사에서 차단됐다. ROS2 Context/core/peer·센서·실제 3주기는 NOT_RUN이다.**
Run/Session `m4sr-live3-a4c85851ea22483697cb1671f979b000`, approval `m4-live3-a4c85851ea22483697cb1671f979b000`. 기존58소스282개 그대로, 새 승인 및 이번 화면 관찰 준비 답변 사용. 서버 dispatch1/실제 CARLA 생성0을 구분한다. 같은 승인으로 재시도하지 않는다.

## 수행과 최초 원인
- 운영282파일 SHA·집합 및 HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 일치. 새 실행 기록의 PowerShell4파일 구문/정확한 live3 scope 확인, 기존 단위/통합 회귀 재실행0.
- 기존28 holder/관리자/readback 절차를 새 ID에만 인자화한 실행 기록으로 사용. `invocation-records.diff`에 차이 보존. 별도 LF대역probe 반복 없음, 실제 종료에서 STOP LF 확인.
- Ubuntu 새 기동1, Windows172.29.80.1/20 ↔ Ubuntu172.29.86.81/20, nat/라우팅 일치. 기존 진단 Plan exit0.
- 지정 SRvenv 및 시스템Python import-only 각각exit0: Humble/rclpy/String/Clock/FastDDS 및 필요한 SR모듈. cwd 확인. Context/participant 생성0. 기존 관련 프로세스0. ROS_DOMAIN_ID/RMW 새 설정0, ROS_LOCALHOST_ONLY=0 원값 유지.
- UAC Apply1 exit0, 독립 readback PASS. 이후 공식 Windows dispatcher1 → ServerWorker PID33764 → `Invoke-M1Launcher` → `Get-M1LaunchPlan`의 **Disk reserve not met**. Start 경로는 CanStart=false일 때 디렉터리·INI·`Start-M1Process` 생성 전에 throw한다. server/raw폴더와 server-started 영수증 없음. runtime-attempt 없음.
- 상위 `SERVER_RECEIPT_TIMEOUT`은 자식이 먼저 종료돼도 사용하는 공통 메시지다. 실제 최초 원인은 disk gate이며 CARLA 충돌·ROS2 실패가 아니다. supervisor exit1, runtime/server exitcode null.
- 실패 당시 정확한 free bytes는 Start 경로가 저장하지 않았다. 종료 후 읽기 전용 PlanOnly도 CanStart=false/동일 blocker. 이때 C `22066872320` bytes = **20.551GiB**, 기준22GiB보다 **1.449GiB 부족**. D `260474425344` bytes = 242.586GiB, 기준25GiB 충족. 사후 수치를 실패 순간 값으로 소급하지 않는다.

## 실제 검증 범위와 정리
| 항목 | 결과 |
|---|---|
| 신규 센서 정상주기 | 0/3, NOT_RUN |
| step / consume / apply / readback / ACK | 모두0; 미실행이며 성공률이 아님 |
| 정상주기 .2초 / 제동확인 / 실제 ROS Context | NOT_RUN |
| Actor / World 복원 | NOT_RUN. 기존 외부 `RESTORE_NOT_VERIFIED` 원문 유지; 서버가 없으므로 실제 복원 PASS로 표시하지 않음 |
| Windows Apply / Restore | 각각1회, exit0, 독립 readback PASS; 기존 두 규칙 Active/Persistent 값 동일, 앱별WER키 부재 복원 |
| holder | STOP\n bytes83,84,79,80,10 / exit0 / 소유WindowsPID 잔존0 / 강제종료0 |
| WSL | 초기Stopped → 유지Running → holder종료 직후Running → Windows독립 후속조회Stopped |
| CARLA | 실제프로세스생성0·RPC0·센서0·추론0·양의throttle0·FOLLOW0·관련프로세스/포트0 |

서버 정상종료 exit0를 주장하지 않는다(서버 미기동). 실행 wrapper exit1은 사전조건 차단 결과이며 Windows 원복 실패가 아니다. 승인과 서버 dispatch 예산은 소진됐고 재사용 금지. 원래 `execution-closed.json`, supervisor/lifecycle 원본을 그대로 보존하고 최종 통합 정리는 `execution-final.json`에 별도 저장했다.

## 다음 하나
C: 기존22GiB 최소 여유 공간을 보존 정책 안에서 확보/확인해야 한다. 파일 삭제·이동이나 임계값 완화는 이번에 하지 않았다. 다음 준비 변경이 승인되면 기존 `start_m1_town02.ps1 -Mode PlanOnly`를 UAC 이전 사전검사에 연결해 이 실패를 먼저 확인할 수 있다. 본체 live3 코드 결함을 이번 결과로 확정하지 않는다. 실제 재실행은 새 승인 필요하며 같은 승인 재시도0이다.

## 보존
운영 코드/Controller/인지/phase/기한 변경0. V1,55전환전,56/57/58,기존 미커밋/실패 원본 보호. 19FAIL/28directPASS/54원본간격NOT_PASSED/56C7actual7/7/58offline58PASS 그대로. CARLA–ROS2 NOT_RUN, M4 INCOMPLETE. Git commit/push·Notion·설치0. 수정된 것은 새 실행 자료와5개 상태문서의 상단 누적뿐이다.

## 원본 위치
- 사전조건/모듈/주소/Apply·Restore/holder: 이 폴더의 JSON·stdout/stderr.
- 실제 dispatcher 및 최초 오류: `results/m4/m4sr-live3-a4c85851ea22483697cb1671f979b000-checks/`.
- 단일사용: `results/m4/live3-authorities/m4-live3-a4c85851ea22483697cb1671f979b000.used.json`, `results/m4/live3-budgets/m4-live3-a4c85851ea22483697cb1671f979b000/server-attempt-1.json`.
- `assessment.json`, `execution-final.json`, `source-manifest-after.json`, `preservation.json`.
