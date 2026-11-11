# R81 이동 연결 보완
CONFIRMED: R80 실행 ZIP의 XOSC에는 교차표적 Controller/직선경로 지정이 없다. 공식 SR ActorControl 기본 선택은 NpcVehicleControl이며 LocalPlanner는 차로 waypoint를 생성한다. 도로에 직각인 -90도 차량을 직선 이동시킨다는 기존 기하 계획과 실행 제어 책임이 다르다. R80의 0m 직접 원인은 command/tree 증거가 없어 UNKNOWN을 유지한다.
CONFIRMED: 기존 termination은 신규 RISK3 및 surface link2로 이동 없이 종료 가능. R80 해제후 .35초 종료.
수정: 이동 실행사본만 공식 VehicleLongitudinalControl 지정(현재 방향·steer0 유지, SpeedAction 1m/s). 공식 SR 원본 및 Ego Controller 변경 없음. 실제 SR tree tick 직후 condition/action status·controller ownership·target speed·target control throttle/brake/steer/gear·snapshot velocity 기록. 추가 tick/target writer 없음.
종료: 독립 GT 최소수평이동 .1m PASS 이후 측정frame에서 신규RISK3/연결2 및 .3simulation초 관측을 요구. 미달시 기존40요청 상한으로 실패; GT는 정상원격입력에 넣지 않음. R75/R78 종료분기 불변. 기존2초 센서준비/.2초cycle/Abort/.05guard 불변.
지형: 기존 R79 설치 Town02 xodr swept geometry 재사용. x123.14,y108.5,yaw-90,1m/s, 2.1초 범위, 차체 도로여유>=.487m, Ego x간격>=10.002m; 실제 매frame 도로/위치/속도 안전검사 유지.
