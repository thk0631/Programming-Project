# P1A 20km/h 원격 목적지 실제시험 — 2026-11-07

**20km/h 도달·실제59.752554m 이동·목적지0.247444m 앞 정상정지 PASS. 목표속도 유지 별도 미달.**
전체 `P1A_20KMH_ACTUAL_PARTIAL_CRUISE_HOLD_NOT_PASSED`, 원본runtime `FAILED_OR_INCOMPLETE` 및 `ENDPOINT_20_CRUISE_HOLD_NOT_CONFIRMED` 보존.

- Run `m4sr-live3-69555df531f64ad49b4ed20abd43bf57`. 새프로필 `remote_prepared_endpoint_20kmh_v1`, 기존low-speed source/config·R85보류 소스 보존.
- 최고속도GT22.150947km/h·센서22.127019km/h,25이상주의0.20km/h실제첫도달4.90simulation초.22.x초과자체로FAIL/Abort판정한것이아니다.
- 원격target20km/h는206요청/10.25simulation초 유지. 가속2초이후 이구간GT속도17.288~22.147km/h,평균19.098km/h로반복변동했다. 사전기록된두속도19~21대역연속3초중최장0.200초로유지판정미달. 순간최고속도를정속유지성공으로확대하지않는다. 이대역은 이번시험평가정의이며22.x속도상한/안전Abort기준이아니다.
- 종점GT오차0.247444m,센서오차0.247444m,두속도0·21표본연속1.000000015초. 기존위치≤0.5m/속도≤0.2m/s/1초기준충족.
- 실제 DDSrequest/reply·원격Controller.step·consume·normalapply·다음frame readback각326,phaseACK978. 정상제어16.30simulation초. 양의throttle294회.
- 정상CYCLE평균68.160ms/최대93.943ms,요청생성→consume RTT평균12.769ms/최대23.463ms.0.2초위반0,Abort0. 정상종료제동API/tick/readback34.624ms확인; 공유event명ABORT_READBACK_OBSERVED는kindTERMINAL이며비상Abort시험이아니다.
- Actor신규잔존0·동일Town02/World ID1342112954858040261·지도load0·settings/weather/viewRPC복원PASS.
- SR/peer는성능미달평가에따라exit1(정상제어중충돌이나프로세스crash아님). core/인지worker/서버/holder exit0,forcedtermination없음. 성능exit1을정상exit0으로바꾸지않음.
- UACApply1/Restore1모두exit0,방화벽양Store/WER독립원복PASS. holderSTOP LF/exit0직후WSLRunning과후속독립조회Stopped분리기록. 최종소유프로세스/포트0.
- 실행전운영12파일의프로필연결·평가추가/새config1,실행중·후운영수정0,manifest324전수일치. 집중고유18PASS와최초fixture3오류원본보존. 실제시험1회/자동재시도0,Git변경0,P1B/다른기능개발0.

## 최초 미충족과 다음 최소 작업
정상주행·종점정리후 `speed_evidence`의연속유지평가에서미충족. 이전10km/h하드차단이나늦은DDS응답이원인은아니다. 같은20목표에서실제속도변동과출력변화를원본으로확인했으나Controller/차량동역학각기여의근본원인은아직분리하지않았다.
다음은저장된326요청의sensor/GT속도·원격proposal·적분상태와apply/readback을이용해유지변동의직접원인을확인하는최소오프라인작업이다. 이번에PI튜닝·새시험을하지않았으며새실행은별도승인필요.

## 원본과 제출
`assessment.json`, `request-timing.json`, `speed-control-timeline.json`, `official-functional-assessment.json`, `actual-original-manifest.json`, `actual-source/`, `implementation.diff`, `prepare-attempt-01/`, `independent-final-state.json`.
`delivery/TABLE.md`와`BUNDLE_INDEX.json`은범주별ZIP목록·개수·SHA256/원본경로·판본을제공한다. 과거저속PASS/실패원본미변경. 무결성PASS는20km/h유지성공이아니다.

---
아래는 실행 전 준비기록 원문이다.

# P1A 20km/h 목적지 주행 준비 — 새 승인 대기

판정: **P1A_20KMH_READY_AWAITING_APPROVAL**. 실제 주행/WSL/DDS/UAC는 모두0회, 승인 소진0. 현재 실제 성공 근거는 기존10km/h 시험뿐이다.

## 새 단일시험
- Run/Session: `m4sr-live3-69555df531f64ad49b4ed20abd43bf57`
- 전용 프로필 `remote_prepared_endpoint_20kmh_v1`, 기존 `REMOTE_PREPARED_ENDPOINT` 실행/센서/DDS/Controller/종료 경로 재사용.
- Town02/ClearNoon road12/lane−1 같은 시작점; 목적지만40→60m 연장. 기존 stationary monitor는시작점80m, 새종점뒤20m. 기존10km/h config·Controller·phase/기한·R85소스 보존.
- 목표20km/h;19~21km/h 대역을 센서와GT 각각 연속3simulation초 확인. 이는 속도 유지의 사전 평가 정의이며 실제20km/h 도달 여부와 최고속도도 따로 보고한다.22.x 단독FAIL/Abort없음,25이상 SPEED_CAUTION기록·원인분석. 모든 기존 충돌/차선/GT최소gap/신호/유효성/기한 차단 유지.
- 종점 sensor/GT 위치오차≤0.5m, 두속도≤0.2m/s 연속1초, 정상 apply/다음frame readback 필수. 목적지 완료 시 종료하며 속도유지가 미충족이면20km/h전체성공으로 표시하지 않는다.
- 요청≤1201, 제어창60simulation초, 전체600wall초·정리20초. CYCLE/Abort각0.2초,guard0.05초,단일SRtick/원격Controller,실제시험1회/자동재시도0.
- 승인 대상: WSL·CARLA·SR각1회,ROS2peer/core·인지worker각1개,UACApply/Restore각1회. 기존 CARLA TCP/UDP두규칙 Windows172.29.80.1↔WSL172.29.86.81·2000–2002·EdgeTraversalBlock, 앱별WERType1/Count2 적용/원복/독립확인. 실제주소는 승인후 기존검사로 확인하며 다르면중단, 범위확대없음.
- Actor·World/settings/weather/view·Windows·WSL정리와 독립확인. 이전 취소/복구 이력과 영수증 재사용없음.

## 거리 근거와 검증 범위
기존 실제 map route의 같은 road/lane 직선31점(약60m)을 사용한다. 지형·신호·동적차량의 실제조건은 새승인 실행에서 Actor생성 전 `verify_map` 및 기존안전감독으로 확인한다. 현재 CARLA/RPC를 실행하지 않았다.
기존 endpoint_target의1.5m/s² 계산상 감속 시작 잔여거리10.538m,0.2초간20km/h 이동1.111m,3초유지16.667m. 가속도0.5/1/2m/s² 가정별 전체 필요거리는 `route-plan.json`에 분리했다. 이는 설계 계산이며20km/h 실제동역학 성공근거가 아니다.

## 변경 및 집중 확인
운영12파일의 프로필 선택/권한결속/경로전달과 전용 속도측정만 수정, 새config1·집중test2 추가. `implementation.diff`는 작업직전 미커밋판과 비교한다. 보존한 기존532개 중520개 바이트동일.
고유18PASS(Python13=신규10+기존관련3,PowerShell5). 최초 대역3오류는 기록 보존 후 첫위치/순간점프 fixture만 수정해3PASS; 운영안전검사완화없음. 기존30전체·P0전체·C7시험 반복없음.
실제 공식 PowerShell권한검사·최상위live3선택·WSLargv와 Python actualruntime/remote loader/SRfactory를 외부대역으로 확인했다. 대역 `Controller.step/consume/apply/readback/ACK` 성공을 실제주행으로 표현하지 않는다.
최종폴더 helper6와운영소스324해시 일치. Launcher읽기전용디스크/프로세스/포트PASS,방화벽양Store/WER초기값일치,UbuntuStopped. 필수도구권한으로읽기조회만수행; OS설정변경0.

## 다음 실행
`approval-draft.json`은 execution_authorized=false. 새사용자직접승인 후에만 지시해시/관찰면제결속 및 공식 `record_approval` 경로로 승인파일을 생성하고 `prepare-attempt-01/run-once.ps1`을1회 수행한다. 승인전 pending승인파일·실행소진영수증·WSL기동없음. 준비후소스가 바뀌면 기존manifest확인에서 차단하며 임의재봉합하지 않는다.
최종보고는 이동/최고속도/20도달·유지/종점오차/step·DDS/readback/지연/Abort/원복을 분리한다. 실행후기존범주ZIP제출. P1B·기타기능·Gitcommit/push는이번범위밖이다.
