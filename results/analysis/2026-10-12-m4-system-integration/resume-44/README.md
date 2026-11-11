# M4 재개44 — 준비 그래프 진단·순서 보완 및 C11~C13 실제 PASS

**C11 준비 거부의 진단 공백과 준비 절차를 보완했고, 남은 C11·C12·C13 실제 DDS 시험 3개를 모두 완료했다.** 재개43 거부 원인은 여전히 UNKNOWN이며 C10→C11 전환은 재시험하지 않았다.

| 사례 | 준비 | 실제 장애 주입 | 계산·소비·정상반환 | 안전 반응 | 정리 | 최종 판정 | 근거 |
|---|---|---|---|---|---|---|---|
| C11 | PASS | reply3 실제 callback .3s 점유 | 3/2/2 | 반환 전 독립 STREAM_TIMEOUT, 만료 응답 정상소비0 | exit0/0, 잔존0 | PASS | [C11](phase2/batch/C11/assessment.json) |
| C12 | PASS | request3 실제 endpoint.handle .3s 점유 | 2/2/2 | 기존 admission이 기한 지난 신규step 차단, 미완료코어0 | exit0/0, 잔존0 | PASS | [C12](phase2/batch/C12/assessment.json) |
| C13 | PASS | malformed 수신 후 정상reply 재전송 | 3/2/2 | codec 거부 후 latch 유지, 재도착 ingress 거부·재개0 | exit0/0, 잔존0 | PASS | [C13](phase2/batch/C13/assessment.json) |

## 과거 실패의 확인 사실과 한계

재개43 부모 시계의 C10 core/peer exit0 수집은 36.678260806 / 36.828601974, C11 birth는 38.837294711 / 38.850123733이었다. 같은 부모 시계의 순서이며 child 시계와 통신 지연 계산에 섞지 않았다. C11 core 자체: topic graph_ready39.717405374 → HELLO callback39.737123462 → graph 거부39.744818570. peer 자체: HELLO publish39.736864160 → WORKER_EXIT:1 감지39.889382052. 원본 `previous-C10-C11-analysis.json`에 별도 clock domain으로 보존했다.

C10/C11 Run·Session·namespace·소유 PID는 서로 다르며 domain142는 의도된 공통 설정이었다. 부모 exit 확인은 DDS discovery 정보의 즉시 소멸 증거가 아니다. 당시 노드/endpoint 생성·executor 시작 시각, 거부된 graph 목록, startup 시작/deadline/남은 예산은 미기록이다. graph_ready는 연결 수 검사였고 전체 노드 목록 검사 성공이 아니었다.

소스 CONFIRMED: 기존 core는 HELLO 후 full graph를 단발 검사했고, missing과 conflict를 동일 오류로 즉시 거부했다. peer full graph 검사는 handshake 밖이었다. 기존 C11 훅의 조건은 reply/request-3이며 HELLO가 아니고, 실제 fault 주입0이다. callback이 준비를 막았다고 소급하지 않는다. 누락→즉시 거부 메커니즘은 대역으로 재현했지만 과거 원인 확정은 아니다.

## 최소 변경과 READY 조건

- `scripts/m4_dds_startup.py::graph/handshake/emit`: 단일 실제 조회의 원목록·비교용 목록·중복/missing/unexpected·실패 predicate·query 시작/끝·Run/Session/Case/role·HELLO/READY·startup 원점/deadline/경과·parent birth/exit 근거를 기록한다. 조회·판정·기록이 같은 값을 사용한다. 초기/변화/READY/최종거부 중심, graph 기록 최대256개. 기록 실패는 별도 오류와 원래 거부 사유를 남기고 성공으로 처리하지 않는다.
- `scripts/check_m4_scenario_dds.py::check_smoke_graph/handshake`는 위 준비 경계에 위임한다. **최종 predicate 불변**: 전체 participant-visible graph 정확히2개·기대한 두 이름/namespace·중복/외부노드0, request/reply 연결 수1/1, 정확한 binding/nonce HELLO/READY. 노드만2개라는 이유로 수락하지 않는다.
- missing-only는 기존 시작 기준 **8초** 안에서 PENDING. unexpected/duplicate/조회오류/연결수초과/binding오류/child종료는 즉시 차단. HELLO를 한 번 받은 뒤 graph가 준비될 수 있고, deadline reset·probe 재전송·고정 sleep·추가spin 없음. 기존 IO wait가 executor의 처리를 허용한다. ACTIVE/ABORTED→PENDING 전환 불가.
- `m4_scenario_b.py`, `m4_scenario_c.py`, 기본 smoke/A 및 batch의 peer 호출을 같은 handshake deadline 안에 둔다. 일반 경로의 최종 수락 조건은 동일하지만 **startup 순서가 바뀌었으므로 이전 actual을 현재 build actual로 소급하지 않는다**.
- `m4_scenario_c_batch.py`: 부모 소유영수증 진단, C11 정상prefix2 이후 명시적 arm, 준비진단 증거 평가, `resume44-remaining-v1` C11~13 계약. `m4_dds_entry.ps1`은 해당3세션/6자식만 허용. 기존43계약은 분리 보존하고 과거 used승인은 재사용하지 않았다.
- Controller/ScenarioCoreBridge/codec/센서/재개38계산진입/41소비확정/0.2초/.05초/anchor/direct 경로와 전체 `src/autonomy` 바이트 불변. 공식SR/XOSC, 환경실행기·Bootstrap·Windows실행wrapper 변경 없음.

topic 연결 수와 node graph 조회는 서로 다른 시각이며 전체가 원자적 snapshot이라는 뜻이 아니다. 필요한 기존 API만 사용했으며 endpoint GID→PID 추정이나 제3 ROS 노드/CLI/daemon은 없다. parent exit 영수증 없음은 현재 상대 OS 생존의 직접 실측이 아니라고 기록했다.

## 실제 준비 및 장애 실측

양쪽 노드가 저장한 모든 graph snapshot은 정확한 core/peer 두 노드였다. missing/unexpected/duplicate0·진단오류0. 각 프로세스는 3회 조회했고 동일 상태의 반복은 생략하되 READY에 사용한 마지막 원값을 별도 보존했다. **이번 actual에는 PENDING→READY 회복이 관측되지 않았으며 해당 분기는 대역 검증 근거다.** 새3세션 준비 PASS와 과거 C10→C11 문제 해결은 구분한다.

- C11 startup(각 own clock): core 25.343ms / peer 24.131ms, 각 고정8초 기한 이내.
  실제 점유 300.133ms, 해당 peer:404:monotonic deadline 9.327645055, fault 9.330104587, 감지지연 2.460ms. 반환 전에 fault 확인.

- C12 startup(각 own clock): core 26.387ms / peer 24.795ms, 각 고정8초 기한 이내.
  실제 점유 300.117ms, 해당 core:433:monotonic deadline 12.818863562, fault 12.818955305, 감지지연 0.092ms. 반환 전에 fault 확인.

- C13 startup(각 own clock): core 26.959ms / peer 25.429ms, 각 고정8초 기한 이내.

C11은 callback 진입 중 점유이며 다른 위치 sleep으로 대체하지 않았다. C12는 실제 core 처리 경계에서 admission 이전 지연으로, 기존 guard가 신규 step을 거부했다. 진행 중 Controller 계산을 강제 취소했다는 실증이 아니고 native publish 강제취소도 검증하지 않았다. C13은 codec 거부 후 production IO thread 종료를 확인하고 사전 지정한 정상 reply1개만 시험용 native 송신·원래 ingress로 전달했다. 정상 제어 루프 재활성화·추가요청·추가소비0.

## 오프라인 검증 및 실행 예산

고유 **113 PASS**(Python80, PowerShell33), FAIL/ERROR/SKIP0. 가짜시계 기반 준비순서14개, C11/12/13·C09 actual-child API대역/부모게이트9개, 관련경쟁·smoke/C01/worker 회귀55개, A163 parent/child 대역2개. Windows remaining/기존batch/A/B/smoke 승인 검사33개. 저장163 command/target/direct상태 동일, 기존 v1 329표본 바이트 동일. 표본 수는 검사 수에 더하지 않는다.

새 승인/Run/Session, WSL 신규1·실제세션3·ROS2자식6·동시1·제어요청9·계산8·소비/정상반환6·HELLO/READY6·시험용 후속reply1. 각 요청은 미적용 proposal. case40초, startup8초, 기존cleanup 상한 유지. 재시도0. C01~10/A/B actual0. 모든 요청/응답은 실제 rclpy/Fast DDS이며 소유 프로세스 분리. 환경 프로브는 기존 별도 import 검사이며 DDS participant 추가 없음.

배치 10.550초. 각 case/child/감독/Windows wrapper/WSL holder exit0·강제종료0·소유 ROS2 6개 및 Windows2개 잔존0. WSL Stopped→Running→Stopped, STOP LF 기존절차. 실제 소스/entry/helper 해시 불변·승인소진. CARLA/Client/RPC/ScenarioRunner actual/차량/추론/UAC/설치/시스템변경/commit/push/Notion0.

## C 누적 범위 및 남은 작업

| 원본 사례 | 실제 근거 | 적용 범위 |
|---|---|---|
| C01 | 재개42 actual PASS | 당시 manifest, application send 전 응답소실 |
| C02 | 재개43 actual PASS | Request ID 변조 |
| C03 | 재개43 actual PASS | 동일 reply 두 callback·중복소비 차단 |
| C04 | 재개43 actual PASS | 이전 frame reply |
| C05 | 재개43 actual PASS | timeout 뒤 실제 응답 도착·거부 |
| C06 | 재개43 actual PASS | World 불일치 |
| C07 | 재개43 actual PASS | Session 불일치 |
| C08 | 재개43 actual PASS | Ego 불일치 |
| C09 | 재개43 actual PASS | 소유core 시험용 exit7, 최초graphloss 감지; EXIT_FAILED 원문 유지 |
| C10 | 재개43 actual PASS | 실제 /clock2회 readback 후 정지 및 응답소실 |
| C11 | 재개44 actual PASS | 준비후 실제 reply callback 점유 |
| C12 | 재개44 actual PASS | core 처리 admission 이전 점유·만료step 차단 |
| C13 | 재개44 actual PASS | malformed 수신 후 정상reply 재전송 거부 |

**원본 C01~C13 각각의 실행·소스·주입 범위에 대한 actual 근거를 모두 연결했다. 단일 최신 소스에서 13개를 동시에 실제 검증한 것은 아니다.** 신규 startup이 공통 감독기에 적용됐으므로 C01~10 및 A/B의 현재 startup actual은 별도 미검증이다. 과거 PASS 및 재개43 C11 준비 FAIL을 수정하지 않았다.

B 정상 처리 지속성 OPEN, CARLA–ROS2 실제 통합 NOT_RUN, M4 INCOMPLETE. 현재 승인 범위의 직접 차단 없음. 다음 작업 하나는 **B 정상 지속성을 위한 시간계약·SR 실행순서 검토**다. 감시 임계값이나 실행 알고리즘을 이번에 바꾸지 않았으며 추가 actual 없이 종료한다.

## 보존과 경로

V1 SHA256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94`·519340bytes 유지. 기존 V2와 보고서 본문은 바이트 그대로 뒤에 보존했다. 기존 미커밋과 실제 raw/FAIL, 재개42·43 근거 보존. HEAD `987261d0b15b31b66ab7511c5124231ab39844e8` 유지.

`previous-C10-C11-analysis.json`: 과거 사건·미기록 구분. `PRE_ACTUAL.md`, `batch-execution-manifest.json`, `execution-source-manifest.json`: 실행 전 기준. `diffs/`, `offline-gates.json`: 수정/검사. `graph-and-fault-evidence.json`, `phase2/batch/`: 실제 graph/장애 원본. `cumulative-C-coverage.json`: 개별 원본 링크. `preservation-check.json`: 변경·보존 대조.
