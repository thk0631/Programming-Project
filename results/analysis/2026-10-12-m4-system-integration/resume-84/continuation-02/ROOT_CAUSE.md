## 최초 오류와 사후 수정
CONFIRMED: 실행본 `_setup_depth`가 spawn 직후 Actor.get_transform 값을 비교하고 수치 기록 전에 예외를 발생시켰다. CARLA getter는 마지막tick 캐시이므로 아직 새Actor를 포함하지 않는 snapshot일 수 있다. 저장원본에 실제 행렬이 없으므로 당시 정확한 값과 캐시가 유일한 원인인지는 UNKNOWN.
공식 API 근거: https://carla.readthedocs.io/en/latest/python_api/#carla.Actor.get_transform
사후에는 spawn 시 pending보정·listen만 하고, **기존 SR의 다음 프레임에서 depth 영상/Ego snapshot/sensor snapshot의 동일frame·World·장착행렬을 검증**한다. 추가tick/sleep/GT관측대체 없음. 실패행렬 및 차이도 로그로 남긴다. 정차 평면3회 확인은 별도 유지한다.
실제코드 비교대역: spawn 캐시identity/다음snapshot정상 입력에서 실행본FAIL_EXPECTED→수정본PASS. 실제 재실행하지 않았으며 `pre-execution-snapshot`과 `post-actual/source`를 혼동하지 않는다.

