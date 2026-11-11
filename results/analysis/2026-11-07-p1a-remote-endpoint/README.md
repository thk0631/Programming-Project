# 2026-11-07 P1A — 준비 경로·목적지 정지 원격 연결

**P1A_REMOTE_ENDPOINT_OFFLINE_CONNECTED. ACTUAL_NOT_RUN.**

기본 비활성 `remote_prepared_endpoint_v1`에서 기존 M3 Route·endpoint_target·EndpointCompletion·Controller를 재사용했다. 실제 운영 codec/core/session/actuator와 외부 API 대역을 연결하여 정상 요청·계산·소비·apply·다음 frame readback 각 25회, phase ACK 75회 및 종점 정지 21표본/연속 1.0초를 확인했다. 위치·속도는 합성 대역이며 실제 차량 움직임이나 DDS 통신이 아니다.

- 최종 신규 검사 **25/25 PASS**, 관련 기존 회귀 **85/85 PASS**. 기존 R84 `__new__` 대역의 `driving` 누락 오류 1개는 변경 전·후 모두 재현됐으며 원문 그대로 남겼다. 실제 생성자의 기본값을 제공한 동등 검사는 신규 25개에 포함해 PASS했다. 전체 실행을 모두 PASS로 재분류하지 않는다.
- 기존 운영 536개 중 **11개 최소 수정·525개 바이트 유지**, 신규 소스/설정/검사 4개. 총 540개 manifest. 536은 이전 인계 535개에 이미 완료된 P0 검사 파일 1개가 추가된 현재 기준이다.
- P0 `tick_returned` 함수와 `PacedWorld.tick` 바이트 동일. phase 파일 전체는 endpoint 정상 종료 사유 1개 추가 때문에 해시가 달라졌다. P0 68검사·163재생·threaded 전체 회귀는 반복하지 않았다.
- 현재 프로필은 외부 API 대역만 허용한다. 실제 Launcher/authority/Run 허용목록은 확장하지 않았다. CARLA/RPC/ROS2/DDS/WSL/UAC·새 actual Run/승인 영수증 0회.
- 20km/h는 자유주행 **요청**만 검증했다. 실제 도달·정속·제동과 새 25km/h 평가 정책은 이번 결과가 아니다. native tick 실제 지연 원인 UNKNOWN, 실제 Abort 제동 NOT_VERIFIED.

읽을 파일:

1. [구현 및 변경 경계](01_IMPLEMENTATION_AND_DIFF.md)
2. [검사·최초 오류·증거](02_TEST_AND_EVIDENCE.md)
3. [다음 P1B 작업·한계](03_NEXT_TASK_AND_LIMITS.md)
4. [최종 판정](assessment.json), [검사 색인](test-summary.json), [변경 diff](implementation.diff)
5. [소스 해시](source-manifest.json), [P0/원본 보존](source-preservation.json), [Git/문서 최종 보존](preservation.json)

`before/`는 시작 당시 미커밋 원문, `final-source/`는 이번 변경 파일의 최종본이다. 각 검사 폴더 `source/`는 그 검사를 실행한 당시 판본이다. 후속 수정본을 최초 실패 판본으로 바꾸지 않았다. 기존 P0·R75·R78·R84·R85 raw와 Git 이력을 재작성하지 않았다.
