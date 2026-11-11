# 발표 자료에서 사용할 수 있는 주장과 원본

현재 여섯 기능 단일 연속 실제시험은 **NOT_RUN / BLOCKED**다. 아래는 서로 다른 과거 Run의 성과이며 하나의 통합 주행 영상으로 소개하지 않는다. 이미 소진된 실행 명령은 재사용하지 않는다.

| 기능 | 발표에 사용할 수 있는 검증 결과 | 원본 |
|---|---|---|
|P1A 경로 추종·목적지 정지|실제39.751466m, 최고9.868978km/h, 목적지 약0.249m 앞1초 정지 PASS|`results/analysis/2026-10-12-m4-system-integration/p1a-low-speed-02/README.md`; Run `m4sr-live3-3872de9e2f694931a9c1821e842e9f4a`|
|P1B 20km/h 목표속도|실제 최고22.150947km/h,25이상0,59.752554m·목적지1초 정지. 19~21km/h 연속 유지0.2초로 별도3초 성능 기준 미달|`results/analysis/2026-10-12-m4-system-integration/p1a-20kmh-01/README.md`; Run `m4sr-live3-69555df531f64ad49b4ed20abd43bf57`|
|P1C 신호등|공식 센서→Controller 연결 및 RED/GREEN2 재출발 합성759주기/ACK2277. 실제 자연RED 확보 기록은 있으나 실제 신호 주행 성공 아님|`results/analysis/2026-11-08-p1c-sensor-flow-fix/README.md`; 실제 준비 실패는 `results/analysis/2026-10-12-m4-system-integration/p1c-natural-live-03/README.md`|
|P1D 좌/우회전|저장 Town02 지도·공식 합성 LEFT506/RIGHT303주기, 각 목적지1초 정지. 실제 회전 주행은 미완료|`results/analysis/2026-11-09-p1d-contract-e2e/README.md`|
|P1E 이동 선행차|실제12.162524m, 최고9.081973km/h, 최소간격3.277470m,1.05초 정지 후1.018761m 재접근 PASS|`results/analysis/2026-10-12-m4-system-integration/p1e-live-01/README.md`; Run `m4sr-live3-28e911310ecc43df8e6ed46887614f33`|
|F01 보행자|live10 실제 위험 정지·1초 유지·자동 재출발·79.750851m 목적지1초 정지 기능 성공. 전체판정DEBUG_INCOMPLETE 유지|`results/analysis/2026-10-12-m4-system-integration/f01-road19-live-10/README.md`; `results/m4/m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa/`|

F01 실제 frame:109631 RESUME,109632 apply/readback/ACK 후 one-shot 완료,109985 목적지1초 정지 판정(다음109986 readback). 최고22.185067km/h,25이상0,one-shot 이후 보행자 전용HOLD0. 이후110023 freshness 오류·worker/DDS 종료 미확인은 별도로 설명한다.

one-shot은 한 명이 한 방향으로 횡단하고 돌아오지 않는 제한된 실험이다. 첫 재출발 완료 뒤 **새로운 사람/재진입을 포함한 보행자 전용 제동이 비활성화**된다. 독립 Depth 장애물·가시거리·freshness·DDS/ACK/readback·Abort·목적지 제동은 유지된다. 일반적인 보행자 안전성 검증으로 주장하지 않는다.

이번 새 성과는236.888461m의 실제 저장 지도 연결 경로 선정과 F01 목적지 종료 전환의 합성 검증이다. 단일 연속 통합 시연 준비 완료나 새 CARLA 물리적 완주로 표현하지 않는다.
