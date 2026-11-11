# F01 실제 주행 복구 — 관측 패킷·초기 가속·코어 종료 동시 수정

2026-11-10 KST 현재 사용자 직접 요청의 실행 범위. 실패 Run m4sr-live3-29c992c79f63409db8841aee9bcfebfa는 소진되어 재사용하지 않는다.

최신 미커밋 소스와 HANDOFF, PowerShell 원본 기준으로 관측33개 출처·분류·중복·전달 경로를 확인하고 위험을 누락하지 않는 결정적 정규화/중복 제거/범위 제한을 적용한다. 근거 없는 상한 확대나 앞32개 자르기는 금지한다. 표현 불능은 명시적 불확실 정지이며 원본 수/처리 후 수/제외 이유를 기록한다.

최초15개 요청의 base/final target, throttle/brake/steer, 적용/readback, 정지 제약/원인, 수평속도/진행거리/sim time/F01 위험을 대조한다. 강제 throttle나 별도 Controller는 금지하며 기존 Controller로 정상 전진·Ego1m 이후 NPC 횡단이 연결되는지 집중검증한다.

opt-in diagnostic_observe_v1은 충돌/과속/차선/간격 성능 위반을 기록하며 관찰을 유지한다. 센서/계약/DDS 제어 무효 후 임의 가속은 금지하고 기존 소유자 제동 후 가능한 범위에서 관찰한다. F01 신규 센서 위험/정지 유지, 단일 SR tick/적용, 정상0.2초/Abort0.2초/guard0.05초는 유지한다. 높이 동일 경고는 최초/상태변화/횟수로 기록한다. 최초 제어 오류와 코어 종료 실패를 분리하며 종료 실패를 성공으로 바꾸지 않는다.

필수 집중검증은 저장 관측 또는 동등 재현 입력32/33/다수, 공식 센서/콜백/codec/독립 core/Controller/적용/readback/ACK, 양의 가속, Ego1m 이후 실제 SR NPC 제어, 신규 위험정지/관측소실 후 유지, 정상/오류 코어 DDS 종료를 포함한다. 전체 회귀 반복은 금지한다.

검증 후 새 Run/새 승인/최신 source_manifest로 사용자 PowerShell 직접 단일시험 준비를 완료한다. Town02 기존40m, 목표4km/h, 감독5km/h, Ego1/보행자1/정적monitor1, 실제CARLA/ROS2 DDS/ScenarioRunner, 시도1/자동재시도0. 디버그5km/h 초과는 위반 기록이며 목표/Controller를 바꾸지 않는다. 기존spectator/관찰60simulation초, 성공/위반만으로 조기종료 금지, Q로 SR owner 종료/제동/Actor/World/Windows UAC Apply/Restore/소유프로세스 정리/독립readback을 수행한다. 기존 Launcher 필수 포트/환경 조회는 사용자 PowerShell에서 수행한다. UAC Apply/Restore는 사용자가 각 승인한다. 기존 성공 소스/미커밋/Git index/실패 원본 보존, reset/clean/commit/push 금지.

Codex는 실제시험을 시작하지 않는다. 새 승인 초안의 observation_ready=false를 유지하고 사용자가 이 수정판 명령에서 OBSERVE를 입력한 경우에만 새 Run 승인을 게시한다. 과거 승인/실행/영수증 재사용과 자동 재시도는 금지한다. 이번 단일시험과 기존 제한된 준비/원복 외 기능 재개나 추가시험을 허용하지 않는다.
