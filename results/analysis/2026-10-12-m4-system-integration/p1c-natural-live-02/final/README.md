# P1C 자연 신호 실제 단일시험 — RED 확보 PASS / 주행 전 차단

**P1C_NATURAL_PHASE_ACQUIRED_DRIVING_BLOCKED / 전체 NOT_PASSED.** Run `m4sr-live3-0cf2c84881aa4f2b8dd9595c5392970a`. 승인된 단일시험1회·재시도0. 자연 신호 대기는 실제 **112 tick / 5.600000083 simulation초**에 RED를 확보했다(상한911 tick/45.55초 이내). 신호467(actor10), 그룹8/9/10, 초기Green→자연Red, 서로 다른 다음frame에서 확인. 이는 준비 RPC 관측이며 RGB 신호 인식 성공이 아니다. 신호 setter·시간·freeze 변경0, 신호복원 `NOT_NEEDED`.

차량112/113, 충돌센서114/115, 마찰Actor116 생성 뒤 첫 ActorPreparation 관측에서 **TURN_BODY_LANE_NOT_APPROVED**. `scenario_actuation.py:_collect`가 사용하는 `scenario_turn_geometry.py:body_geometry`의 차체 꼭짓점 waypoint 허용 튜플 검사에서 차단됐다. 실제 실패 꼭짓점·튜플·Ego/monitor 구분은 저장되지 않았으므로 배치 오류인지 자료 표현 불일치인지 근본 원인은 UNKNOWN. 초기 배치 gap 검사는 PASS였지만 차체 차로 검사를 대체하지 않는다. 실패 근거: `result.json`, `sensors/follow-termination.json`, `sensors/actuation-evaluation.jsonl`; 실행 당시 코드 전체 포함.

정상 RGB/Radar/GNSS/IMU 센서·추론·DDS request/reply·원격Controller.step·consume·정상apply/readback·ACK **각0 / NOT_RUN**. 원격core 미생성, 인지worker는 모델로딩만·추론0. `normal_frames:1`은 준비 callback이며 정상 제어 1회가 아니다. 실제 이동·최고속도·적색 정지 위치/시간·GREEN2·재출발·목적지 정지는 NOT_RUN(실측0으로 바꾸지 않음).

Abort full-brake API와 다음frame **114310→114311** readback 일치, 최초Abort부터 **18.162143ms**, .2초 이내. throttle0/brake1, 양의 최종throttle0. 이는 **제동 명령 확인이며 물리 정지 성능 검증이 아니다**. 정상 CYCLE 지연은 NOT_RUN; 기한 완화 없음.

동일World `2831198231721603146`, load/reload0, ClearNoon 사전확인PASS. 신규Actor잔존0·초기111 ID보존·최종111, settings/weather/view 실제복원PASS. SR/peer호스트exit1은 실패로 보존, peerContext/IO종료PASS·core미생성, 인지worker/서버/holder exit0·강제종료0. UAC Apply1/Restore1 exit0·양Store/WER독립원복PASS. holder STOP LF 후 즉시Running/후속Stopped를 구분. 소유프로세스·포트잔존0. **자원원복PASS와 정상실행실패를 별도 판정한다.** 추가 복구승인 필요없음.

운영337소스와 실행snapshot/종료후 해시 일치·운영변경0·검사반복0·Git이력/index/branch 변경0. 승인소진·재사용금지. 기존 P1A/P1E 성공·P1C 이전실패·P1D actual미완료·R85보류·M4미완료 유지.

다음 최소 작업: **P1C 허용 차로 튜플과 Ego/monitor 차체 waypoint의 일치 계약 확인·최소 수정**. 이번에는 수정·추가검사·추가실행하지 않았다. `assessment.json`, `preservation-final.json`, `actual-original-manifest.json`, `MISSING_OR_NOT_RECORDED.json`에 근거/미기록을 구분. `delivery/BUNDLE_INDEX.json`과 `delivery/TABLE.md`에 범주별ZIP·CRC/해시 검증을 제공한다. 03_SENSOR_DATA 원본은 생성되지 않았으며 빈 성공자료로 채우지 않는다.
