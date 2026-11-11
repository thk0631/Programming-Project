# M4 재개39 Phase2 — 실제 B 원본간격 prefix / 예상 안전중단 PASS

실행일 2026-10-27 Asia/Seoul(원본UTC2026-10-26 보존). 새 사용자 통합 승인, 신규 승인/Run/Session, WSL기동1/ROS2참여자2/DDS1세션/재시도0. 실행시소스변경0.

**EXPECTED_FAIL_CLOSED + cleanup PASS**. 실제 정상응답은4개(frame112727~112730). 요청5개 발행·Controller.step5회, consume4회. 5번째(frame112731)는 core-local deadline 전에 승인·계산·응답발행됐으나 peer stream deadline을 넘어서 정상소비되지 않았다. 이후158개는 미발행. 미완료suffix159개를 PASS에 포함하지 않으며, 163개 전체 원본시간표 재생 성공이라고 표현하지 않는다.

## 시간·계산 근거

- peer 정상소비anchor12.414817305, stream deadline12.614817305, latch12.614851575초. STREAM_TIMEOUT 감지지연0.000034270초. request5의 별도 reply deadline12.801221142보다 앞선 stream 만료다.
- peer clock: request5생성12.601218647 → publish12.602965317 → reply callback12.608699115 → validation시작12.613998237 → timeout. 정상consume없음. 단순 반사실적 성능 예측/근본원인 튜닝은 하지 않았다.
- core clock: 기존anchor12.408392849, step승인12.605315707(기존anchor+0.2 전), core완료12.607177931, 새anchor12.607188823, reply publish12.608493722. 다른 프로세스 시계의 절댓값 차이를 지연으로 계산하지 않았다.
- 정상4개 command/target=저장원본/direct, Controller전체상태=direct재계산과 일치. 계산된5개상태도 일치. 원본에없던상태를과거실측으로표현하지 않는다.
- 만료후신규step/Abort후step/만료consume/Abort후request/reply위반0. 단일guard/admission/latch와0.2초/0.05초/`>` 유지.
- 정상4개 submit→consume RTT 평균14.063071ms, p95 14.497420, 최대14.585422ms. 측정발행간격4개 최대198.642657ms(0.2초초과0), 개별재생오차최대5.129906ms≤사전10ms. 누적drift최대15.043474ms는별도값이며숨기지 않는다.
- 원본전체162간격 중 첫0.2초초과위치까지 진행한 것이 아니다. 소비anchor기준 deadline으로 실제중단위치가 정해졌다. decode내부시간NOT_VERIFIED.

## 환경과 종료

실제 /usr/bin/python3 3.10.12·Ubuntu22.04·ROS2Humble·rclpy/std_msgs/FastDDS import, 실제HELLO_READY양방향통신, 환경감독/core/peer cwd일치. SR전용venv 제한import도PASS이나 CARLA통합호환성완료는아니다.

사례3.723212362초. core408/peer409/환경감독395 및WSL유지프로세스 모두exit0, 강제종료0, 소유Linux/Windows잔존0. STOP LF OWNER_STOP exit0, WSL Stopped→Running→Stopped 독립조회. 초기사용자프로세스 종료0. 승인소진, 자동재시도0. CARLA/Client/RPC/SRactual/추론/차량apply/UAC/설치/시스템변경0.

## 원본과 판정

`actual-01/`은실제DDS원본, `assessment.json`은오프라인재조회판정, `per-request-verification.json`은163입력별정상/미소비/미발행구분, `timing-summary.json`, `execution-closed.json`, `raw-manifest.json`, `preservation-check.json`을보존했다. Phase1파일덮어쓰기0. actual전후소스hash일치. 기존V1·19FAIL·28/35/36PASS·37최초2FAIL·38수정·39Phase1보존.

B의 제한된시간계약·안전중단검증PASS이며 차량제동PASS가아니다. C장애주입·CARLA–ROS2통합NOT_RUN, M4미완료. A163 actual은재개36당시소스의결과이며 재개38보호수정까지소급actual검증하지않는다.

다음하나: 별도지시로 C장애주입시험의 오프라인 준비·범위확정. 이번B재시도/추가실행/튜닝없음. 누적Git/GitHub/Notion저장상태는 `docs/GIT_CHECKPOINT_2026-10-27.md`에서별도확인한다.
