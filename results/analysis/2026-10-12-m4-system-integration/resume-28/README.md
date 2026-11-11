# M4 재개28 — ClearNoon 정상 FOLLOW 단일 실제시험

2026-10-14. **기존 기준의 단일 FOLLOW PASS / Windows·WSL 원복 PASS.** ClearNoon 실제 조건에서 유효한 차량 선행 관측을 유지하며 목표 간격에 정지했다. M4 전체 완료, 인지 강건성, 20/35km/h 속도제어 성능 또는 과거 오분류·Unreal 충돌 근본 원인 해결을 뜻하지 않는다.

## 승인과 실행 범위

- 새 승인 `m4-resume28`, 새 Run ID `m4sr-20261014-town02-clearnoon-follow-28`. 시작 전 해당 분석/실행/서버/checks 경로 미사용 확인. 요청 원문과 SHA256, 소스 사전 manifest 148파일, 실제 runtime/launcher manifest 보존.
- 이번 관찰 준비 답변을 새로 받았다. 최초 도구 요청은 자동 승인 검토가 첨부 파일의 실행 권한을 인정하지 않아 프로세스 생성 전 거절했다. 사용자 본문 답변 **“재개28의 위 실행·준비 변경·원복을 직접 승인합니다”** 이후 정식 승인 경로로 시작했다. 권한 우회 없음, 거절된 요청의 실제 실행0회.
- WSL 배포판 기동1, 유지 세션1; 같은 세션 내 종료 프로토콜 대역 프로세스1은 LF STOP/exit0으로 종료. 읽기 Plan1/exit0, UAC Apply1/Restore1, CARLA 서버1, ScenarioRunner/FOLLOW1, 자동재시도0. 모델/PI/센서/안전 임계값 변경0. Git commit/push/Notion0.

## 최소 수정과 필수 오프라인 검사

- `src/autonomy/adapters/scenario_runtime.py`: 등록 승인 ID 검사, 새 Run ID와 승인 ID 교차 확인, `same_world_session`에28 추가, `validate_approval`의 FOLLOW 고정조건 연결. 동일 World/WeatherGate 필수, warmup0, 서버1/주행1/재시도0, load/reload0, SR tick 소유를 명시적으로 검증한다.
- `scripts/invoke_m4_scenario_session.ps1`: 동일 새 승인/Run·FOLLOW/M4Town02 고정조건, 미등록 ID 차단, resume28 전용 예산, 두 번째 서버 및 runtime 진입 차단. 기존 등록 ID별/BRAKE_ONLY 경로는 유지한다. 새 ID에 과거 승인을 쓰면 거부한다.
- `tests/test_scenario_resume28.py`, `tests/check_m4_resume28_dispatch.ps1` 추가. 기존 runtime 테스트의 합성 승인에 등록된 legacy ID를 명시했다(미등록 허용을 유지하지 않기 위한 fixture 계약 갱신). 기존 테스트의 안전 기대값은 완화하지 않았다.
- 최종 Python **60 PASS / FAIL0 / ERROR0 / SKIP0 / exit0**. 기존 날씨/정상 readback/안전중단/18초 종료, 공식 환경 update 대역, 미등록/과거 ID·warmup fallback·예산·WeatherGate/동일 World 위반, 소진 runtime 영수증, tick/정리 순서를 포함한다.
- PowerShell: 새 분기 PASS, 금지변경14건 거부, 두 예산 가드 PASS, 5개 파서 PASS, Apply 실패 시 서버 차단/실패 후 Restore finally 유지, 독립 자식 Apply0·Restore0·Apply7·모의 UAC실패1 반환 확인. 실제 UAC0인 대역 검사다.
- 최초 PS 검사에서 helper의 try/finally를 잘못 선택했고, 다음 대역은 내부 script 종료코드를 외부 테스트 wrapper로 전달하지 못했다. 검사 선택/반환 전달만 수정한 뒤 통과. 최초·2차·3차 로그 모두 보존했다. 검사 실패를 PASS로 소급 수정하지 않았다. 최초 Python58과 최종60은 중복 포함이며 합산한 검사 수로 보고하지 않는다.
- 새 실행 전용 `invoke-admin.ps1`은 검증된 원래 준비 스크립트를 독립 `-File` 프로세스로 호출하고 Process.ExitCode를 수집한다. 원래 Restore 함수는 수정하지 않았다. 새 before.json만 사용하며 UAC 각1회 소진 기록 후 요청, 거부 시 재요청 없음.

## 실제 결과

| 항목 | 이번 실행의 실제 근거 |
|---|---|
| 네트워크 | Windows172.29.80.1/20, Ubuntu172.29.86.81/20, NAT. 기본 gateway172.29.80.1/eth0, 동일172.29.80.0/20 및 독립 경로 대조 PASS. Plan exit0 |
| 서버/시나리오 | 서버PID3744, 시작05:18:58.962151 UTC. 기존240초 준비 gate 후 runtime 진입1. M4Town02 초기Town02, A~E World ID **17474855519469859596** 동일 |
| 지도 | 실제 공급한 SR/프로젝트 Client의 load/reload 시도0/전달0, 복원 map load0 |
| ClearNoon | M3 저장 기준14필드·절대오차1e-5. 공식 초기환경 완료 출처 확인 및 적용1회. 적용직후1, 센서생성전1, readiness190, FOLLOW진입전1, 정상명령전162, 초기날씨복원1 readback PASS. 목표조건 확인355건+초기복원1건 |
| ActorPreparation | 두 차량3D≤.2m/s 연속 **1.0000000149s**, 준비 총 **1.3000000194s**, 기존 제한2s 이내 PASS |
| 센서/추론 | GNSS·IMU·RGB·Radar 각166 callback. 실제 RGB 추론82회, 첫/최대응답 **1.453432720s**, 2초 이내. 저장 RGB warmup0 |
| 정상 제어 | **163/163 readback PASS = CRUISE40+FOLLOW123**. 모두 다음 기존 SR frame, 다음 정상 요청 이전 확인. 센서 EgoState origin4·SENSOR_ONLY163개. 정상 양의 throttle163회, BRAKE_ONLY로 성공을 대체하지 않음 |
| 정상 종료 | FOLLOW_ACTIVE frame112727/sim265.1698312275 → 정지후보112890/sim273.3198313490, **8.1500001214s**. 마지막 제동 readback112891. 정상 정지이며 timeout/18초 만료가 아님 |
| 간격/접근 | 초기GTgap **9.997270927m**. 마지막 정상 접근 **6.841645968m**, GTgap **3.155048609m**. 마지막 안전제동 확인 시 접근6.846055783m/GTgap **3.150138807m** |
| 속도/유지 | GT최고 **8.736362624km/h**, 센서최고8.704470566km/h. 연속21개 정지표본 **1.0000000149s**, 그 구간 최대 센서/GT **.177311354/.184770796m/s**. 마지막 정상 센서/GT **.078130333/.076833831m/s**. 마지막 제동 후 GT .000736416m/s(동시 새 센서 추정값으로 바꿔 표현하지 않음) |
| 안전 | 충돌0, GT안전 veto0, 인지소실 중단0, 정상명령 적용/readback 오류0. 기존 신호 DISABLED 시나리오 범위를 유지하며 다른 주행상황 검증 아님 |
| Actor 정리 | 프로젝트센서/워커→SR manager/provider→등록 friction1회 destroy. 초기111개·최종111개 ID/type 집합 동일, 신규잔존0 |
| World 복원 | 초기 settings/weather/view 복원 PASS, 위치/각도오차0. 시험의 ClearNoon 값 대신 그 실행 초기날씨 복원 |
| 종료/원복 | worker484 exit0, runtime456 exit0, 서버/감독 exit0, 강제종료0·관련프로세스/포트0. Apply PID14564 exit0, Restore PID22760 exit0. 기존2규칙 Active/Persistent4건 before.json 일치, WER 앱키 없음 |
| WSL | 소유 유지프로세스 WindowsPID408/LinuxPID306 LF STOP/exit0·잔존0. 종료직후 목록 Running 기록은 보존; 후속 **05:25:13 UTC 읽기 조회에서 Stopped**, 재기동/강제종료 없음 |

`result.json.pending_evaluation`의 외부 종료 미확인 항목은 그대로 남아 있다. 서버 종료 이후 독립 `supervisor-result.json`을 기존 `finalize_result`에 결합해 **새 `final-result.json` PASS**를 작성했다. 당시 pending 원본을 덮어쓰지 않았다. Windows/WSL 원복은 주행 판정과 별도로 `final-assessment.json`에 결합한다.

## 인지 연속성 및 한계

- 정상163개 명령 모두 VALID_LEAD/exists/on_route/valid/fresh 유지. 새 추론82개+기존 stride2의 원본 관측 재사용81개이며 원본 frame/timestamp 보존, 최대 age .050000000745s. 이번에 추적기·재사용 완화 정책을 추가하지 않았다.
- 선택된 차량 label은 **car161/truck2**. truck은 한 새 추론 frame112757/confidence **.164205536**와 그 다음 기존 재사용에 해당한다. 선택 신뢰도 범위 .164205536~.959539294, 최소 Radar 지원29점.
- raw에 suitcase 후보26개가 있었다. 선택된 차량 bbox와 IoU(겹침 비율)≥.5인 후보22개/20개 추론 frame, 최대 confidence **.129106134**(frame112875/IoU .99625). 따라서 **suitcase 오분류 후보가 사라졌다고 보고하지 않는다.** 이번에는 기존 차량 클래스 후보도 유지돼 유효 lead 소실로 이어지지 않았다. suitcase를 차량으로 강제 인정하지 않았다.
- 재개19와 같은 큰 영역 오분류에 따른 유효차량 소실/중단은 이번 실행에서 관측되지 않았다. 이것만으로 날씨가 과거 실패의 원인이라고 단정하지 않는다. confidence .1, RGB/Radar 연결, sensor freshness, 2초 추론 제한, Baseline은 그대로다.
- 마지막 유지조건은 저속(.2m/s 이하) 기준이다. 순간 물리속도가 항상 정확히0이라는 의미가 아니다. 차량 정체성 추적 전체·통계적 재현성·다른 날씨/시나리오·35km/h 성능 검증 아님.
- scratch 집계는 재사용 frame에 새 selection 객체가 있다고 가정해 KeyError가 발생했다. 최종 `check_recognition.py`는 실제 명령의 원본 관측 frame으로 연결하고 fresh82/reused81을 분리해 검증했다. 소스/실제 원본/평가 기준을 고친 것이 아니다.

## 저장·보존 및 다음 하나

- 상세: `actual-assessment.json`, `weather-comparison.json`, `recognition-continuity.json`, `final-assessment.json`, `actual-evidence-sha256.json`, `preservation-check.json`.
- 새 실제 원본: `results/m4/m4sr-20261014-town02-clearnoon-follow-28/` 및 `-checks/`, `-server/`. RGB 원본·hash·raw 검출/클래스/bbox·Radar returns/투영·선택·명령·next-frame 확인·정리·서버/Windows 증거 보존.
- V1 원문, V2 이전 전체 바이트, 과거 raw/덤프/성공·실패, 기존 미커밋 변경, Git HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13 보존. 이번에는 허용된2개 운영 경계 외 Controller/센서/모델/원본XOSC/공식SR/날씨설정 변경0.
- 재개19 FOLLOW NOT_PASSED/64확인PASS, 재개20 분류소실 CONFIRMED/근본원인UNKNOWN, 재개21 과거 주행날씨UNKNOWN, 재개26 최초Restore실패 및 후속복구PASS 그대로 유지. 재개12 timeout·Unreal 충돌 근본원인OPEN. 실제18초 만료 검증은 여전히 NOT_EXERCISED.
- **다음 작업 하나 제안:** 이번 제한된 SR–센서–코어 FOLLOW PASS를 기준으로, 아직 차량 제어 경로에 들어가지 않은 ROS2 thin wrapper와 SR 사이의 입력/명령·tick·timeout 소유권을 사전검토한다. 이번에는 추가 구현/실행하지 않으며 새 지시를 기다린다.
