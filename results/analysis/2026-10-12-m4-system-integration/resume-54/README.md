# M4 재개54 — END→다음 PARK core 기한 책임 수정

END 로컬 완료 책임을 수정했고, SR 주기·제동 안전계약을 유지하면서 C7 7사례 및 wall-time threaded163 오프라인 회귀를 통과했다. **OFFLINE_C7_EXECUTION_READY**. 실제 DDS/CARLA NOT_RUN, M4 INCOMPLETE.

## 실제 변경

| 파일 | 함수/변경 |
|---|---|
| src/autonomy/adapters/scenario_phase.py | PhaseGuard.bind_session_deadline/_check: 기존 owner의 고정 시험 수명 연결·만료 감시. RemotePhase.receive: END_ACK_PENDING. end_ack_published: 기한 내 발행 반환 후만 원자적 COMPLETE. OfflinePhaseLink.exchange: 대역 ACK 반환 책임 대응 |
| src/autonomy/adapters/scenario_phase_dds.py | publish_once: ACK_END 반환 후 검증·local completion. handle_remote: publish 중 다음 PARK 큐 보류. close: 동일 guard lock에서 종료 latch, 완료 commit 경쟁 차단 |
| src/autonomy/adapters/scenario_ros2_node.py | assemble_phase_child: actual sealed authority의 남은 기존 만료시간 또는 API 대역 기존 case40초만 core에 한번 연결 |
| tests/test_scenario_phase.py | 외부 시계 fixture의 고정 수명, offset 좌표 일치; END 후 기한 종료 기대 |
| tests/test_scenario_phase_c7.py | 재개53 결함 기대를 완료 후 지연 PARK 성공으로 교체. SR의 다음 PREPARE 시작 뒤 전송 지연을 주입하며 원본 관측간격을 압축하지 않음 |
| tests/test_scenario_phase_end.py | 결정적 경계27개: END 직전/동일/직후, pending/지연/실패/잘못된 식별/중복/경쟁/close/유한 idle/graph loss |

수정 전: END 수신 즉시 COMPLETE지만 이전 CYCLE deadline이 다음 PARK까지 남음. 수정 후: END_ACK_PENDING 동안 이전 기한 유지 → native publish 반환 및 검증 → COMPLETE에서 CYCLE 종료. 큐 enqueue나 publish 시작을 SR ACK 소비로 오해하지 않는다. SR authoritative deadline은 변경하지 않았다. 상세 사건/허용메시지/소유권은 **STATE_CONTRACT.md(코드 수정 전에 작성)** 참조.

유한 완료 대기는 현재 TestWorld 시험 조립에서만 기존 authority/case40초를 연결한다. core active25/33초 및 부모40초 정리도 그대로다. 고정 bound는 메시지로 갱신할 수 없고, bound가 없는 직접 조립은 END 해제를 거부한다. peer graph 소실은 기존 IO 감시가 latch한다. 미래 CARLA live 통합은 별도 수명/소유권 검증이 필요하다. native 호출 강제취소나 OS 최악 지연 상한을 보장하지 않는다.

## 검사 결과와 범위

- 고유 실제 테스트 289개 최종 PASS. 유효 테스트 실행 379회, 중복 90회. loader 오류1슬롯을 별도로 포함하면 unittest 전체 380슬롯. `test-summary.json`에 고유 ID·원본 결과·최초 실패를 모두 남겼다.
- C7 정확한7사례 최종 `evidence-test-08/<case>/offline-assessment.json` 모두 PASS. 실제 프로젝트 child 함수/외부 ROS·World API 대역이며 ROS 프로세스가 아니다. C09 의도된 exit7/graph loss를 원문으로 유지한다.
- 정상3 full brake override·proposal/readback/종료: test-06 및 최종 source test-10. direct/기존 BRAKE_ONLY/WeatherGate/legacy: test-07와 saved-regression/legacy-B-comparison. legacy 원본간격56 후 STREAM_TIMEOUT 유지.
- 저장163 command/target=과거 원본, Controller상태=direct 재계산, v1직렬화329 동일. 과거 raw에 없던 상태를 실측값으로 표현하지 않는다.
- phase163 합성 시계 두 경로: test-09의 실제 두 테스트 PASS. 세 번째 잘못된 클래스 선택 loader 오류는 별도 test-10의 실제 PhaseBrakeTests 메서드 PASS로 해결. 첫 결과를 덮어쓰지 않았다.
- wall-time threaded163 최종 소스 단독1회: test-11 exit0; 163 publish/step/consume/END, 489 ACK, 마지막 END 포함. core/peer exit0, guard/IO/core/worker 정리 PASS, 대역 node 잔존0. control/phase RTT 최대 각각63.000/63.000ms, 주기 최대188.000ms, 주기0.2초 위반0. core_end_complete163 기록. 반복 실행0.
- **원본 관측 간격 충실도 NOT_PASSED**는 별도 보존한다. 기존 판정기가 명시한 PROTOCOL_CONTINUITY_AND_CLEANUP 범위만 PASS이며, 시간 충실도/실제 DDS 성능 PASS가 아니다. `original_interval_fidelity` 전체 row와 raw 유지. TEST_NORMAL_END의 generic lateness는 종료 사건의 legacy anchor 값으로 cycle 초과시간이 아니다.

## 최초 오류와 수정

1. test-01: 기존 offset 검사에서 시계만 이동하고 고정 bound를 이동하지 않은 fixture 오류; 동일 좌표로 맞추고 END 후 deadline None 검사. 다음 PARK 검사에서 SR PREPARE 전 시간을 넘긴 부적절한 주입은 SR의 기존 기한을 정상적으로 차단시켰음.
2. test-02: pending 요청 fixture가 arm을 생략함. 기존 arm→begin 순서로 수정, 안전코드 변경 없음.
3. test-04/05: PARK 다음 정상 요청까지 실행하여 원본 입력 간격 압축 방지에 걸림(ORIGINAL_SCHEDULE_COMPRESSED). 대상 경계인 PARK ACK까지만 검사하고 step은 기존1 유지. 정상 지속성은 별도163으로 검증.
4. test-09: BrakeTests라는 존재하지 않는 클래스 선택. 실제 PhaseBrakeTests의 동일 메서드를 test-10에서 실행. 두163 검사는 재실행하지 않음.
5. freeze.py 최초 보조 점검은 test-*.json glob이 evidence 리스트까지 포함하여 TypeError. test-??.json으로 범위를 고쳐 해시 고정. 이때 threaded163은 아직0회였으며 수정 후 단독1회만 실행함. 선택적 읽기 전용 CIM조회는 접근 거부; 프로세스 종료/권한 상승 시도 없음.

## 보존 및 다음 경계

시작 snapshot UTC 2026-10-28T13:15:33.017694+00:00; 완료 기록 UTC 2026-10-28T13:33:08.382669+00:00. HEAD 987261d0b15b31b66ab7511c5124231ab39844e8. before.json 및 before/에는 기존 미커밋 소스·문서 바이트를 보존한다. 이번 source 변경6파일만 implementation.diff로 구분. V1 유지, V2/M4/STATUS/NEXT 최상단 누적, 개발일지/결정기록 끝에 추가. 과거52/53 실패와19FAIL/28PASS는 그대로이며 actual 결과를 수정하지 않았다. `preservation.json` 및 historical-files.json 참조. 최종 threaded 전 source manifest와 종료 해시 일치.

새 실행 승인/Run 영수증 없음. offline50/53 이름은 기존 대역 fixture 식별자이며 실제 승인 재사용이 아니다. WSL/DDSactual/CARLA/RPC/SRactual/추론/차량적용/UAC/설치/시스템변경/Git commit/push/Notion 모두0.

다음은 별도 사용자 승인으로만 **C7 DDS7세션·동시1/세션당2자식·누적14, 기존 사례40초·배치600초·holder1200초, 재시도0** 검토 가능. 기존 phase_brake_only_c7_v1 한정 TestWorld/API 경계이며 CARLA/실제 차량 명령은 제외. 이번에는 승인 요청을 실행하거나 actual을 시작하지 않는다. 이후 실제 결과 전까지 새 C7/새 CARLA 경로는 NOT_RUN, M4 전체 미완료, OS/Python 지연 유발 원인 UNKNOWN이다.
