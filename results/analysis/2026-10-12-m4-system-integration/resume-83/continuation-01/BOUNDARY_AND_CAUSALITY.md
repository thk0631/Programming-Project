# 실제 정지 위치, 경계 및 위험제동

차량 진행방향은 CARLA y 감소(road8/lane−1, yaw≈−90.004967°), 도로 s 및 새 route progress 증가이다. 아래 progress 원점은 road8 s0.379999161이다. 정지선 표시는 눈으로 추정하지 않고 CARLA TrafficLight stop-waypoint 참조를 사용한다.

|지점|도로/차로|OpenDRIVE s 또는 참조|새 route progress(m)|CARLA y(m)|
|---|---|---:|---:|---:|
|경로 원점|8/−1|0.379999161|0|227.209839|
|Ego 생성 중심|8/−1|3.380000114|3.000000|224.209839|
|생성 앞끝+sensor .25m 여유|8/−1|중심+2.45+.25|5.700000|약221.509839|
|설계 no-go|8/−1|실제 stop s−1|15.415985|211.793854|
|실제 신호466 stop 참조|8/−1|16.795991898|16.415985|210.793854|
|기하 junction 진입|8→junction188|기하 경계|28.000000|약199.209839|

이전 R83 비교의 양쪽 값(옛 원점): design15.858708668 < stop9.415985143 → FALSE. 신호 기둥은 약(48.519978,203.279953)이며 stop 참조 y210.793854와 다른 위치다. CARLA0.9.16의 [공식 GetStopWaypoints 구현](https://raw.githubusercontent.com/carla-simulator/carla/0.9.16/LibCarla/source/carla/client/TrafficLight.cpp)은 신호 Actor의 trigger volume을 지도에 투영하므로 기둥 좌표를 정지 참조로 대신할 수 없다.

새 actual 양쪽값: design15.415985169 < stop16.415985169 → TRUE, margin1.0m. junction28.000000108−design=12.584014939m. actor의 OpenDRIVE ID466, 반환 road8/lane−1/s16.795991897583026, (45.85185623168945,210.79385375976562,0), 저장 actual과 XY오차0/s오차1.78e−14m. 이 값은 `ego-stop-boundary-actual.json` 원본이다. 과거 R83 미보존 반환값을 새 로그로 소급 채우지는 않는다.

초기 앞범퍼2.45m+sensor여유.25m를 제외한 no-go room9.715985m > 유지된brakingbudget6.3m, 허용 접근3.415985m. 기존 R75 정상FOLLOW 감속5.466828m에서5km/h 기준 센서.1+cycle.2+Abort.2+guard.05초 여유를 더한 설계값6.3m를 줄이지 않았다. 이것은 비상제동 최대거리 측정이 아니다. 실제 footprint로 lane·no-go·속도·최소차체간격도 매프레임 독립 감시했다.

## 직접 인과

첫 이동중 신규 RISK `request-84/frame116585`: Ego GT0.545559m/s, sensor0.530094m/s, NPC2.409082m/s. base0.6→target0, reason/최초 latch CONFLICT_RISK_STOP. controller 원본 brake1/throttle0과 차량API/다음frame116586 readback 동일. 당시Ego신호Red는 독립 기록이며 no-go/stop참조 위반0; 위험 직전 양의 정상명령83회, 경계제약 최초latch 아님. 최종정지 앞끝progress6.973266, stop참조9.442719m/no-go8.442719m/junction21.026734m 여유, 정지유지7.85s. 종단간242주기 전수대조 및 source/provenance/시간·상태는 `ego-risk-stop-timeline.jsonl`과 `sensor-risk-to-control.jsonl` 참조.

RGB116585 표시용 PNG에서 좌측→우측 교차차량이 보임을 확인했다. 신규 추론/이미지 조작 없이 원본 BGRA를 손실없는 RGB PNG로 변환했다. 시각검토는 객체ID나 자유공간 증명이 아니며 위험판정은 실제 수신한 bbox/Radar support를 재사용한다.
