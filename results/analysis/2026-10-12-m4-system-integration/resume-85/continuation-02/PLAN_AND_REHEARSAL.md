# R85 continuation-02 — 마지막 실제시험 1회

2026-11-04 KST. 첨부 지시의 최대2회는 후속 직접 지시에 따라 **최대1회**로 대체한다.35km/h actual은 금지하며 이번 승인에서 추가 주행은 없다. 사용자는 지도 질의 결과를 확인한 뒤 **기존 좌회전 경로 유지, 오늘 통합 기능 검증**을 선택했다. 직진 성공으로 보고하지 않는다.

기준 manifest 파일SHA256:6ddbcc5e9ee8801aa84e9d69decfecc64cfe556ff8e72d6d6af61f24ab84ed68. 변경 전319 운영파일 모두 일치 확인. 이전 snapshot/raw/승인 영수증은 참조만 하며 재사용하지 않는다.

## 실제시험 전 집중 연결

기존 실제 SignalEstimate fixture→운영 BorrowedSensorLease 조립→ScenarioDrivingRequest→RequestTracker.submit→JSON→ScenarioCoreEndpoint→ScenarioCoreBridge→Controller.step→응답JSON→RequestTracker.receive/consume. 저장된 실제 RED 신호/path/crossing 자료를 사용했고 Ego 위치·4origin은 명시적인 합성 대역이다. 실제 DDS/CARLA 성공으로 표시하지 않는다. 각 유효 요청 step1/consume1, 응답 proposal 유지. 실제 RED PASS, 합성 GREEN 가속 PASS, 합성 UNKNOWN 정지 PASS, 만료·다른RGB origin 차단 PASS. 관련 기존 실제 adapter/적용/readback 대역 포함12검사PASS.

첫 리허설 오류 MALFORMED_SENSOR_INPUT의 직접 원인: 경로 뒤쪽3m 추가 후 코어 탐색 hint0이 남아 첫 요청의 sensor_progress3m를2.25m로 투영했다. R85에서만 정적 생성위치에 해당하는 초기 segment12를 센서 경로 생산기와 코어에 일치시켰다. 이후 위치는 센서 Ego로 계산하며 GT 동적 관측은 사용하지 않는다. 최초 오류 로그를 보존한다.

최신 지시의 준비·적색 대기 요구에 맞춰 교차로 진입 전 RGB RED/UNKNOWN은 거리 여유가 있어도 정지한다. 기존 정지선 검사/신호 provenance/Abort 기한은 유지한다. 기존 다른 프로필에는 적용되지 않는다.

## 지도 및 거리 근거

공식 저장 XODR의 junction76에서 incoming road11/lane−1은 connector99→road7(약+90도) 또는118→road8(약−90도)만 있다. 직진 연결은 없다. 사용자 답변에 따라 기존99 좌회전 유지. 기존 실제 검증된 경로479 Ego/198 NPC 샘플, 뒤쪽3m 및 signal460 정지선은 변경하지 않는다.

초기 앞범퍼–정지선 약53.908m. 과거 M3의20km/h 가속거리18.2246m는 참고값이며 이번 실측이 아니다.20km/h 2초 정속거리11.111m를 빼면 약24.57m의 정지선 여유가 남는다. 설계 감속2m/s²,센서0.1초+명령0.2초,속도오차0.3m/s,위치1m에 따른20km/h 정지거리 약11.62m는 가정이다. 위험 인지 위치/제동거리는 실제 로그로 따로 판정한다. NPC는 정속2초와RGB GREEN 이후에만 출발하며 그 신호 자체를 Ego 위험 입력으로 사용하지 않는다.

실제 정상속도 보호는 기존20km/h 프로필의23km/h 상한을 유지한다(사용자 최대35보다 보수적).1600요청/80sim초/600wall초/정리20초,제어0.2/Abort0.2/guard0.05초는 변경하지 않는다. 각 진행 단계에서 전체 예산을 다시 시작하지 않는다.

실행 중 운영 소스 동결. 실제 시작 뒤 실패하면 제동·정리·원복 후에만 별도 사후판본으로 수정한다. 본 문서는 실행 계획/오프라인 근거이며 actual 판정 문서가 아니다.
