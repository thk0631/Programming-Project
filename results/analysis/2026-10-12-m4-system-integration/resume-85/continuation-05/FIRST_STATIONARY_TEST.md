# 첫 정차 관측시험 제안 — 이번 실제승인 없음

선택: sensor-settings-candidate.json의1920×1440/pitch−56.5°/FOV120/xyz(2.35,0,3.2),기존depth한대만대체.현재R85Town02 junction76 접근위치를사용하고R84junction188구성은수정하지않는다.새Run/Session·승인·manifest필요.이파일은실행승인/실행기가아니다.

실제적용전: R85전용config와센서선택경계에후보를연결하고R85경로조회30m(진단범위)를연결해야한다.현재운영호출은4.5m이므로각도만바꾸어도요청범위상한이남는다.30m조회는CLEAR요청이아니며첫UNKNOWN에서제동거리기반허용속도를제한한다.현재생산기CPU부하의동일계산최적화와원본재생동등성검증을권장한다.실제기한을연장하지않는다.

시험은Ego/NPC정차·Ego최종throttle0/brake1로제한한다.녹색/무검출을보정증명으로사용하지않고기존정차준비경로에서실제센서를취득한다.임의SRtick/추가프로세스/기존R84프로필전역덮어쓰기금지.정차전용R85선택을실제운영경계에연결한후새승인범위를확정한다.

확인순서:
1. blueprint실제attributes(해상도/FOV/sensor_tick/lens),parent/actor/worldID,같은frame의image/ego/sensorpose,단일tick소유권.
2. 신규3프레임지면보정과R84근거리2m영역(600바닥/600체적),몸체여유/분포/잔차.합성PASS를대체하지않음.
3. 신규실제depth0~30m구간별시야/유효성/지면픽셀지원/체적여유.20필요11.329m연속지원여부를판정.미달이면정차유지;UNKNOWN을해제하지않음.
4. raw취득→저장/hash→pose→RGB/Radar→depth→request준비를PREPARE단일시계로계측.별도로BEGIN/remote/consume/apply/native/검증/END ACK의CYCLE0.2초,Abort0.2초/guard0.05초를확인.CPU/GPU/WSL환경차이를기록.
5. 실제제동apply/기존다음tick/readback및정차native/반환검증분리.호출불명/기한초과시새tick추가금지.원인미확인Abort를정상으로표시하지않음.
6. 종료/소유Actor0/World초기설정/Windows/WSL원복을각각확인.안전정리후범주별ZIP보존.

이번설계의정차시험에20km/h주행·35km/h주행·추가원거리센서는포함하지않는다.최종실제정차승인은다음요청에서별도확정한다.현재실행준비완료나허용가속으로해석하지않는다.
