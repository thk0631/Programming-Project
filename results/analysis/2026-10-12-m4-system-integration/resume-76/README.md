# R76 — 위험 관측→원격 정지 구현 / 실제 준비 차단

**CONFLICT_REMOTE_OFFLINE_READY_ACTUAL_PREFLIGHT_BLOCKED**. 실제 위험 정보는 원격 코어에 도달하지 못했다. 새 기능의 DDS 요청/Controller.step/consume/normal apply/readback/새 RISK/ACK는 **모두0**이다. Run `m4sr-live3-aea13825ee9e4349b848e83e114eb813`에서 서버1회는 시작했지만 `UNEXPECTED_RELATED_PROCESS`로 RPC·SR·DDS 이전에 종료됐다. 새 기능 actual은 NOT_RUN이며 오프라인 PASS로 대신하지 않는다.

| 구분 | 결과 |
|---|---|
| 위험 packet·v2 codec·원격 target 제약·단일 Controller | 구현 완료, 집중 오프라인 PASS |
| RISK와 UNKNOWN의 원격 정지 이유 분리 | OFFLINE PASS; actual NOT_RUN |
| 정상 proposal 그대로 apply/readback, 3개 새 RISK 종료 | OFFLINE PASS; actual0 |
| 검증 | 고유61 PASS(Python58+PS3); 실행77·중복16·FAIL0 |
| 기존 R75 기능OFF 입력167 재생 | command/target 원본 동일, v1 wire/Controller state 변경전후 동일 |
| WSL/UAC Apply/서버/UAC Restore | 각각1회; SR/peer/core/worker0 |
| 최초 차단 | 서버 준비 age114.2587362초, 예상외 Python2개 |
| .2초 주기·실제 제동 | NOT_RUN, 소요시간 없음 |
| 서버/Windows/holder | server0/Apply0/Restore0/holder0, 강제종료0 |
| 원복 | 방화벽 Store4/4·WER 초기부재 PASS; 후속UbuntuStopped·프로세스/포트0 |
| Actor/World | 프로젝트Actor 생성0; World RPC 복원 NOT_VERIFIED |

추가 Python은 제가 준비 중 분석 helper를 작성한 시각·실행경로와 일치하여 병행 분석 작업의 간섭이 **LIKELY**다. command line이 없어서 동일성은 미확정이다. 직접 차단 조건(프로세스3개)은 CONFIRMED. 그 전에도 포트 State 불완전 관측으로 준비를 기다리고 있었으며 원인은 UNKNOWN이다. 이 간섭만 없으면 준비 PASS였을 것이라고 주장하지 않는다. 상세는 ROOT_CAUSE.md, 원본51회 관측과 preparation-timeline.json에 있다.

핵심 코드/상세 흐름은 IMPLEMENTATION_NOTES.md와 implementation.diff, 검사 원본은 test-summary-complete.json, 실행당시 소스는 pre-execution-snapshot-final/ 및 helper-final/, 원본 실행 자료 목록은 actual-evidence-manifest.json이다. before-source/는 R75 끝의 실제 로컬290파일이다. 실행전292파일/테스트14/helper6은 사후에도 동일하며 actual 종료후 운영변경0. 미실행 첫 준비후보와 float 경계 보완도 원본으로 남겼다.

원격 위험→정지 기능의 실제 성공은 아직 확보하지 못했다. R75 `REMOTE_FOLLOW_LIMITED_ACTUAL_PASS`/167회와 과거 실패는 유지한다. 실제 교차차량·보행자 통과/이탈/재출발 NOT_RUN, M4 INCOMPLETE. 추가 설치·Git commit/push·Notion 변경0, actual 재시도0.

통합 증거: package/CARLA_M4_R76_CONFLICT_REMOTE_STOP_EVIDENCE.zip. 크기·SHA256·CRC·전멤버SHA·누락은 package/INTEGRITY.json 및 _package/FILE_INDEX.json, MISSING_OR_NOT_RECORDED.json. 과거 전체ZIP/설치본/모델을 복제하지 않으며 R75 비교에 사용한 원본2개와 참조목록을 포함한다. 새로운 actual 성공 판정을 만드는 수집이 아니다.
