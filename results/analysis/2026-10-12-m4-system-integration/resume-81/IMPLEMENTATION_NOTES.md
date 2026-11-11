# R81 최소 변경

- scenario_crossing_scene.py: configure_xosc의 이동profile 실행사본만 공식 target ControllerAction 추가; summary의 최초수평0.1m 시점; record_sr_motion의 읽기전용 실제Action/소유권/control/velocity 증거. 기존구역/속도/도로안전유지.
- scenario_runtime.py: IntegratedRunner의 공식 manager.load_scenario 이후 실제 tree.tick_once를 감싸 원함수를 정확히1회 호출한 뒤 읽기전용 기록. 추가tick 없음. 최종 crossing motion 미달시 전체 실패 유지.
- scenario_session.py: 이동 profile만 독립 motion summary를 종료평가 callback으로 연결. 원격요청/Controller입력에 GT를 추가하지 않음.
- scenario_termination.py: moving-only 완료조건에 실제 최소변위와 이동후 신규위험3/연속성2/관측0.3simulation초를 요구. 40요청 상한·fullbrake·normal/fault종료책임 유지. v1/v2 및 R75/R78 분기 불변.
- tests/test_scenario_crossing_motion.py 신규6개; 기존 R80 NoLeadLivePath fixture를 새 종료조건에 맞게 보완. 구R79 integration fixture는 기존 v3 부트스트랩자료가 부족해 시도기록을 남기고 원문복원했으며 PASS로 주장하지 않음. 총12고유 PASS, 실패원본 OFFLINE_ERRORS.json·focused-tests01..06.
- 모델/PI/Behavior/Controller 내부/인지·Radar연결/코덱/phase/.2초/.05초/공식SR/원본XOSC/Launcher 변경0. actual종료후 운영수정0.
