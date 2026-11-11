# 실행 후 수정, 실제 미검증
모든 원복 종료 뒤에만 수정. scenario_sensors._setup_depth의 blueprint width/height/FOV를 config에서 읽도록 연결. _verify_depth_pose에 실제 영상 intrinsics와 요청값을 기록·비교하는 검사 추가. 위치 허용오차/시간/소유권 조건은 그대로.
테스트는 더 이상 FOV120 packet을 독립 주입하지 않고 실제 factory가 설정한 attrs로 packet을 만든다. config와 attrs 같음,110도 frame 거부, 기존 동일frame pose/Actor/World/정리 확인. 원본 실행함수에 새 검사를 붙이면 실제와 동일한120 !=110 FAIL 재현. 수정후 관련2PASS. 실제 재시험0.
