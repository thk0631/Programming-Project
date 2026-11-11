# 실행 후 수정 — 실제 미검증
원복 종료 후 수정. 실행 당시 코드는 pre-execution-snapshot 및 source-manifest-final.json 그대로 보존.

- scenario_sensors.py:_setup_depth: R84 연계 관측 기록 한도를 승인 요청수1600+준비64=1664로 설정. 과거 기본256 및 관측 freshness/history/신뢰도 기준은 그대로.
- run_m4_scenario.py: 소유 프로세스 argv를 /proc/self/cmdline에서 기록. Python sys.argv는 python_argv에 별도 보존. 기존 strict PID/start_ticks/전체argv 소비 검사를 완화하지 않음.
- 실제 바닥 기준·공간 허가·시간·제어·상태전이는 수정하지 않음.
- 집중 대역2 PASS, 실제 센서 lease 함수 검사1 PASS. 실제 CARLA/DDS 재실행0.
