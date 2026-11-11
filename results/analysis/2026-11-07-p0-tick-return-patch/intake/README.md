# CARLA–ROS2 P0 반환기한 안전경계 — 오프라인 후보 패치

- **범위:** `src/autonomy/adapters/scenario_phase.py`의 `PhaseContract.tick_returned()`에서 정상 native 반환 후 World 조회에 앞서 `PhaseGuard._check()`를 호출하여 만료를 동기 검출한다. 0.200초 strict `>` 원칙 유지.
- **동작:** 이미 발행된 native tick의 반환 여부와 snapshot 검증 완료를 구분한다. 늦은 반환에서 유효한 native 반환을 관측하면 `ABORT_RETURNED`를 기록하되, 읽지 않은 World snapshot/브레이크 적용을 성공으로 표시하지 않는다.
- **보존:** 새 tick, guard, Controller 추가 없음. 기존 WSL/CARLA/DDS/UAC actual 전혀 실행하지 않음. R85 보류, 목표20km/h/주의25km/h 유지.
- **검증:** 별도 입력을 요구하지 않는 관련 오프라인 대역 검사는 59/59 PASS. `tests/test_phase_return_pre_rpc_deadline.py` 6/6 포함. 일부 광범위 phase 테스트는 인계 SOURCE ZIP에 없는 저장 센서 원본 때문에 이 환경에서 실행 불가 (기능 FAIL로 집계하지 않음).
- **유의:** 이 ZIP은 Windows 실제 작업 저장소에 반영한 것이 아니다. Codex는 현재 미커밋 상태/현장 파일 SHA와 아래 기준 SHA를 먼저 대조하고, 차이가 있으면 덮어쓰지 말고 13행 변경의 의미만 포팅한 뒤 직접 관련 테스트를 실행해야 한다.

## SHA-256

- 인계 원본 `scenario_phase.py`: `e8f8354d0f9b786141a5de1a228e11df9d3ff4d220503a3572c57647e976d919`
- 후보 수정 `scenario_phase.py`: `9f1697ab02671ac501755353b27b8949841b7bff14d7d3de93fd2b2a054262f6`
- 신규 오프라인 테스트: `f9820f94e64096dd9d23a42714e17e10173a37d881013df024d5b2252c4a0921`

## 통과 조건

1. 0.199s / 0.200s: 정상 조회 허용
2. 0.201s, 이전 fault 없음: World 조회 0; 최초 CYCLE fault latch; 재개 금지
3. 0.401s, Abort 이미 만료: 추가 조회 0; 제동 확인 미검증
4. native tick 미발행 / 잘못된 port: 성공 receipt 금지
5. 실제 차 움직인 시험, Abort 제동 검증, 통합 5기능 PASS라고 선언 금지

## 다음 개발

과거 10월 3일 시연의 신호등 정지→GREEN 재출발→좌회전→다음 RED 정지는 실제 M3 직접제어 성공으로 보존. 이후 P0 현행 실행기의 추가 안전 계측과 **그 영상에서 검증하지 않은** 원격 연결 경계(우회전/종점 종료/이동 lead/일반신호 remote)를 우선한다.
