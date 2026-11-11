# R81 실제 Action 연결과 R80 해석의 한계

- CONFIRMED(설정): R80 실행 XOSC에는 target controller가 없었고 공식 기본 NpcVehicleControl/LocalPlanner는 차로경로 제어다. R79 직각 직선 sweep 계획과 달랐다. R81 실행사본에 공식 VehicleLongitudinalControl(steer0·현재방향 종방향제어)을 명시했다. 공식 SR 코드/원본 XOSC는 변경하지 않았다.
- CONFIRMED(조기종료): R80은 이동을 요구하지 않고 RISK3/연결2로 해제 후0.35simulation초 종료했다. R81은 기존 최소수평변위0.1m 이후 신규위험3·연결2·0.3simulation초를 기다리는 독립 종료조건을 붙였다. 센서·명령의 .2초 계약은 늘리지 않았다.
- CONFIRMED(실제): 해제115439, 공식 Condition SUCCESS/Action RUNNING115440, SR 소유 target throttle1이115441부터 관측됨. 115450 미소변위, 115451속도0.459m/s, 115453변위0.100998m,115460최종0.632851m. 실제 command→물리 이동 및 같은 구간 센서위험/원격정지 모두 보존했다.
- UNKNOWN(과거인과): R80 실제 Action/target명령이 미기록이므로 기본controller 미진입인지 출발지연/조기종료인지 단일원인을 소급확정하지 않는다. R81의 관측상 Action 활성에서0.1m이동까지0.65simulation초지만 다른controller를 쓴 R80의 속도/기어상태를 대신하지 않는다.
- 수신된 CARLA get_control은 적용상태 readback이며 모든 내부 apply_control 호출횟수의 별도 추적은 아니다. 실제 공식controller/Action 상태, command, 속도·위치 변화를 함께 근거로 삼는다.
