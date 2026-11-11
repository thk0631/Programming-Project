# 출발지·목적지 경로 생성 / 공통 경로 계약 오프라인 개발

**AUTO_ROUTE_PARTIAL_WITH_GAPS / ACTUAL_NOT_RUN — 전체 요청 완료 아님.**

현재 P1D 완료 미커밋 판본 위에 저장 지도 경로 어댑터와 공통 실행 계약을 구현했다. 명시한 지도 통로의 정규 재표본화부터 공식 센서·독립 JSON 계획·원격 계산·목적지 종료·정리까지 통과했다. **실제 GlobalRoutePlanner의 경로 탐색은 NetworkX 미설치로 실행되지 않았다.** 정해 둔 통로의 연결 검증을 자동 탐색 성공으로 계산하지 않는다.

## 1. 기준과 보존

- 기준: `main`, HEAD `e905c75dc44f44325c549273e84308286c946217` 및 작업 시작 당시 미커밋 소스. 시작 562파일의 해시는 [baseline.json](baseline.json).
- 기존 운영 338개 중 5개 수정·333개 동일, 운영 어댑터 1개 추가. 기존 검사 1개를 재사용할 수 있게 매개변수화하고 검사 1개 추가. 최종 src/config/tests/scripts 합계564개. [이번 변경만 담은 diff](implementation.diff), [파일 해시](source-manifest.json).
- Controller, P0/phase/기한, 공식 센서 생성기, 기존 actuation/endpoint/session, 기존 설정/XOSC는 바이트 동일. Git HEAD/branch/index/staged/lock 동일. [보존 확인](preservation.json).
- CARLA 서버/Client/RPC, WSL, 실제 ROS2/DDS 참가자, UAC, 새 실제시험 Run/승인/준비, 과거 Run 재사용, Git add/commit/push는 수행하지 않았다. 저장 XODR을 `carla.Map`으로 읽은 것은 지시문에서 허용한 서버 없는 지도 연산이다.
- 과거 성공·실패·P1C 미승인 준비본은 갱신하지 않았다. 과거 전체 증거를 다시 해시 검사하거나 기존 검사 전체를 반복하지 않았다.

## 2. 구현한 경계

| 경계 | 구현 / 확인 |
|---|---|
| 입력→지도 | `SavedMapRouter`: 명시적 x/y/z/yaw, 요청점과 도로 투영점·주소·오차를 분리. 프로젝트 좌표는 CARLA y/yaw 부호 반전. Town02 XODR SHA-256 고정 |
| 경로 탐색 | 설치된 CARLA 0.9.16 `GlobalRoutePlanner` 호출 코드. A* 재구현 없음. `_lane_change_link`를 비활성화하여 차선변경 간선을 만들지 않고, 반환 옵션도 다시 검사. **실행 미검증** |
| 경로 정규화 | 선택된 road/lane/junction 통로에서 `.next()`를 0.5m씩 사용. 마지막 간격은 목적지 s까지 축소. 기존 `canonical_signal_target`와 `validate_urban_route`로 canonical s, 좌표, 방향, 연결성 확인. 임의 직선 종점 연장 없음 |
| 공통 경로 | `PreparedMapRoute`: 기존 P1D의 곡률·제동 제한, 경로 진행·차로/차체 감독, endpoint 계약을 재사용. LEFT/RIGHT 전용 방향 조건은 기존 프로필에 그대로 유지 |
| 독립 입력 | 운영 함수 `load_selected_map_route`가 각 수신측에서 같은 선택 문서와 저장 지도를 다시 검사하고 서로 다른 plan/route/signal 객체 생성. 기본 road12/LEFT/RIGHT 재로딩 없음 |
| 메시지 | `remote_prepared_map_route_v1` / `autonomy.scenario.prepared_map_route.v1` 별도 버전. 기존 P1D 메시지 구조는 유지하고 프로필↔버전 불일치를 거부. 경로·신호·설정 hash는 기존 endpoint/turn 결속으로 전달 |
| 센서→종료 | 기존 공식 factory/콜백/GNSS·IMU/RGB/Radar/collector/peer/core/Controller/apply/다음 frame readback/END ACK/EndpointCompletion/cleanup 재사용 |
| 신호와 제한 | 경로만 만든 결과는 `UNBOUND_NOT_SIGNAL_FREE`. 선택된 합성 신호·카메라·monitor가 명시된 오프라인 연결만 허용. 120s/0.05s와 유한2401표본 유지, 곡률 제한상 최소 이동시간으로도 창을 넘는 계획 거부. 복수 회전의 합계 yaw가0이어도 lead 추종을 허용하지 않음 |

지도 파일: `results/analysis/2026-10-12-m4-system-integration/resume-82/package/_references/Town02.xodr`

SHA-256: `953c05f17def231239ffcadba3307628a82d0d335b67b4e29c3098f7aed1dd7d`.

신규 운영 파일은 `src/autonomy/adapters/generated_route.py`. 공통 계약은 `src/autonomy/scenario_turns.py`; 연결 지점은 `m3_follow.py`, `ros2_contract.py`, `adapters/scenario_bridge.py`, `adapters/scenario_dds.py`다. API는 `SavedMapRouter.generate(start, goal)` → 명시적 센서/신호/monitor 선택 → `load_selected_map_route(xodr_path, selected)` 순서다. actual 런처나 실행 허용목록은 확장하지 않았다.

## 3. 실제로 검증한 범위

**외부 World·센서 측정·모델·시계·Bus만 대역이다. 경로 지도 연산과 센서 생성/수집/계약/codec/Controller/종료 운영 함수는 실제 코드다.** peer/core는 별도 JSON 복원 객체이지만 같은 검사 프로세스에서 메모리 Bus를 사용한다. 실제 프로세스 분리·DDS 지연 검증은 아니다.

| 검사 대상 | 결과 |
|---|---|
| 명시 통로의 LEFT 경로 | `(road5,lane1,s63) → (road8,lane1,s5)`, connector224. 205점·104.928788m. 자동 A* 탐색 결과 아님 |
| 위 경로의 공식 전체 흐름 | step/consume/apply/readback 각489, ACK1467. RGB 신호 A/B RED1s·UNKNOWN·GREEN1 정지/GREEN2 해제, 곡률/조향 제한, 종점앞0.20m에서 두 속도0 연속1s, 정상 최종 제동 확인·소유 센서 정리·늦은 콜백 무시 PASS |
| 별도 STRAIGHT 입력 | `(road12,lane-1,s10) → (road12,lane-1,s40)`, 약30m. 공식4센서와 독립 peer/core에 정상2요청. 새 schema 전달·구 schema 오표기 거부·다른 plan hash의 core 진입 거부 PASS. 전체 목적지 종료는 이 사례에서 재검사하지 않음 |
| 입력/지도/경계 음성검사 | 다른 map hash, 도로 밖, 높이/투영 오차, 역방향, NaN, 교차로 내부 시작·종점, 차선변경 옵션, 뒤쪽 목적지, 끊긴 지정 통로, 경로 변조, 미결속 신호, 무한/변경된 창, 창을 넘는 최소 이동시간 거부 |
| 재현·목적지 민감도 | 같은 입력과 명시 통로의 정규 결과 동일. 목적지 s5→s8 변경 시 종점/경로 길이 변화. **GRP의 재현성 검사와 구별** |
| 기존 P1D 영향 회귀 | 기존 LEFT506/ACK1518·RIGHT303/ACK909의 공식 생성→종료 전체 흐름 및 관련9검사 PASS |
| 기존 P1C 영향 회귀 | 공식 전체 흐름759요청/ACK2277·신호 정지/재출발·종점·정리 PASS |
| P1A / P1E 영향 회귀 | 각3개 관련 계약·목적지·원격 동작 검사 PASS. 기존 P1A/P1E 프로필의 공식 센서 전체 흐름까지 새로 검증한 것은 아님 |
| 실제 GlobalRoutePlanner | 수락검사1개가 import 단계 `ModuleNotFoundError: networkx` / `AUTO_ROUTE_PLANNER_DEPENDENCY_MISSING`. 탐색0회, 생성된 직진/좌/우 경로 및 생성 결과 E2E **미완료** |

합성 위치는 경로를 따라 정해 넣었다. 적용 명령으로 차량 물리가 적분되는 폐루프 주행, 20km/h 성능, 현장 신호 설치/ROI/monitor 차체 배치, 현재 World의지도 일치·안전성을 증명하지 않는다. 시간 하한 검사는120초 내 완료 가능성의 필요조건이며 신호대기까지 포함한 충분조건이 아니다.

최종 **고유23개 PASS + 실제 생성기 검사1개 환경 차단(ERROR)**. 총34회 실행. 전체를 PASS로 표현하지 않는다. [검사 집계·정확한 명령·종료코드](test-summary.json).

| 실행 폴더 | 개수 / 종료코드 | 원본의 의미 |
|---|---|---|
| [stage-initial](stage-initial/unittest.log) | 5 / 1 | 3PASS, 새 공통 타입의 follow 연결 FAIL1, NetworkX ERROR1 |
| [flow-connect-02](flow-connect-02/unittest.log) | 2 / 1 | 공통 경로 전체 흐름 PASS1, 검사기의 tracker 필드 이름 ERROR1 |
| [straight-connect-03](straight-connect-03/unittest.log) | 1 / 1 | 잘못된 hash는 차단됐으나 검사기가 내부 오류명 대신 공개 오류명을 확인해야 했던 FAIL1 |
| [selected-final](selected-final/unittest.log) | 23 / 1 | 22PASS, 기존 LEFT 회귀의 증거 폴더 이름 충돌 ERROR1 |
| [evidence-collision-fix](evidence-collision-fix/unittest.log) | 3 / 0 | 명시 통로 재현·고유 이름의 공통 경로 전체 흐름·기존 LEFT 전체 회귀 PASS |

첫 오류/실패를 삭제·성공으로 교체하지 않았다. 연결 결함은 `m3_follow`의 기존 P1D 전용 정확 타입 검사가 신규 공통 타입을 차단한 것이며, 명시한 두 타입만 허용하도록 수정했다. 결과 저장 충돌은 서로 다른 검증이 같은 session 이름을 사용한 검사기 결함이었고 고유 이름으로 수정했다. 원본 폴더를 덮어쓰지 않았다.

검사 명령 형태: `python -B results/analysis/2026-11-09-auto-route/run_offline_checks.py <새 증거 이름> <명시 unittest 이름...>`. 사용 인터프리터와 전체 인수는 각 summary.json 및 test-summary.json에 있다. 이 runner는 기존 P1D runner를 재사용하며 Client/외부 process/socket/ROS2/model 런타임을 차단하고 저장 Map만 허용한다. 금지된 외부 호출 시도0.

## 4. 남은 결손과 필요한 파일 하나

**필요 파일: `networkx-3.4.2-py3-none-any.whl`.** 설치된 공식 경로 생성기의 그래프 탐색 의존성이다. Windows 기본 Python, CARLA client venv, 알려진 로컬 도구·패키지 캐시에서 찾지 못했다. WSL에 있는 환경을 꺼내려고 WSL을 시작하지 않았다. 검사 폴더에만 wheel을 내려받으려 했으나 PyPI DNS `getaddrinfo failed`로 종료1, 브라우저 대체 경로도 연결 실패였다. Python/CARLA 설치 변경·패키지 설치0. [누락 경로·관측 근거](dependency-gap.json).

파일을 첨부하거나 다음 정확한 경로에 제공하면 된다:

`C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\tmp\auto-route-deps\networkx-3.4.2-py3-none-any.whl`

runner는 해당 wheel을 검사 프로세스의 import 경로에만 추가한다. 기존 환경에 설치할 필요가 없다. 파일을 받은 뒤 출처/내용을 확인하고 다음의 **미완료 범위만** 이어간다:

1. 실제 GRP의 직진/좌/우 서로 다른 입력 생성, 같은 입력 재현, 목표 변경 민감도, 차선변경 없는 그래프 및 도달불가 사례 확인.
2. 실제 생성 결과로 적어도 한 회전의 공식 센서→독립 peer/core→신호→Controller→종점→cleanup, 다른 입력의 공식 생성자·core 결속을 확인. 현재 canonical-stage 통로를 자동 생성 성공의 대체물로 쓰지 않음.
3. 이 과정에서 발견되는 연결 결함만 수정·영향 회귀. 자동 탐색 출력 검증 전 `AUTO_ROUTE_COMMON_CONTRACT_OFFLINE_CONNECTED`로 올리지 않음.

실제 지도 신호/카메라 ROI 자동 결속, 일반 시작·종점의 monitor 차체 배치, P1A/P1E 공식 전체 흐름 확대는 남은 결손이다. 측후방/차선변경·동적 재계획·곡선 lead·신호+lead 실제 통합, R85 교차차량·35km/h·보행자 보류는 자동 재개하지 않았다. P1A10/P1E 과거 actual PASS, P1A20 정속유지 미달, P1C 과거 실패/신호복원 FAIL, P1D actual 미완료, M4 미완료는 그대로다.

다음 시작 문장: **“NetworkX wheel을 확인하고 현재 AUTO_ROUTE_PARTIAL_WITH_GAPS 판본에서 실제 GlobalRoutePlanner 생성과 생성 결과의 공식 경로 종단검증만 오프라인으로 이어가줘.”**
