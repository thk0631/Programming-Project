# P1A 검사와 원본 오류

## 최종 유효 결과

- 신규 명시적 endpoint 연결 **25/25 PASS**: [최종 원본](verified-endpoint/test-output.txt), [각 테스트·입력 해시](verified-endpoint/test-summary.json).
- 관련 기존 검사 **85개 PASS**: M3 FOLLOW 9, M3 Urban endpoint 22, ScenarioBridge 11, 기존 codec 15, R75 remote FOLLOW 9, 위험 정지 15, R84 LocalCore 4. [원본](final-focused/test-output.txt). 이후 운영 변경은 endpoint 전용 deferred-cleanup 오류 veto 한 줄뿐이며 기본 분기는 변하지 않았다. 해당 추가 분기는 최종 신규 검사에 포함했다.
- 추가 기존 R84 fixture 1개는 오류이며 PASS로 집계하지 않았다. 아래 별도 구분 참조.
- 종합 유효 검사 고유 **110개 PASS**는 위 25+85이다. 전체 이력은 8회 호출·223개 검사 실행·고유 ID 111개·중복 실행112개, 누적206 PASS/1 FAIL/16 ERROR. 이 누적 수를 최종 성공 수처럼 사용하지 않는다. 각 판본·명령(argv)·Python 경로·종료코드는 [검사 색인](test-summary.json)에 있다.
- subprocess/network/CARLA/rclpy/rfdetr/torch 진입을 차단하는 기존 Phase0 기록기를 재사용했다. 실제 외부 호출 시도0. unittest의 함수 및 synthetic 외부 API만 실행했다. 새 검사 프레임워크나 DDS 감독기를 만들지 않았다.

## 정상 연결 대역의 구체적 결과

[연결 원본 JSON](verified-endpoint/test_scenario_prepared_endpoint-evidence.json)에 다음을 기록했다.

- 단일 core의 25요청·25 step·25 consume·25 apply/readback, 요청당 각각1회, phase ACK75.
- 최초 자유주행 목표20/3.6 및 양의 command 생성; 남은 경로 약10m에서는 기존 endpoint cap으로 더 낮은 목표, 종점 .2m 전에서는 속도목표0/full brake.
- 센서/GT 종점 직접거리 및 잔여거리 약.2m, 두 속도0, 21표본, simulation1.3~2.3s의 연속1초. API 반환만 있는 표본은 hold에 미포함.
- 정상 terminal brake는 Abort를 꾸미지 않고 별도 기존 SR tick/readback으로 확인; 정리/worker stop 중복 호출 없음.
- 센서/GT 위치·속도 불일치, 누락·중복·역행 clock/frame, 늦은 응답, binding/progress 변조, Actor 소실, 예상 밖 신호, late tick, 읽기값 불일치, 정리 오류는 성공 금지.

위 수치는 **합성 위치·시각을 주입한 외부 대역**이다. 실제 위치·신규 GNSS/RGB/Radar 입력, 실제 OS worker, ROS2 DDS나 차량 성능 기록이 아니다. 기존 P0 68/68, 실제 R75/R78/R84 성공을 이번 actual로 계산하지 않는다.

## 실패 이력(삭제·덮어쓰기 없음)

| 실행 폴더 | 결과 | 원인과 처리 |
|---|---|---|
| focused-01 | 14 PASS/12 ERROR | 새 factory가 인자0개 세션 validator를 actor 인자1개 호출 경계에 직접 넘김. endpoint factory에서 `lambda actor:validate()`로 맞추고 arm 실패 정리 추가. 기존 validator API는 그대로. imported TestCase 11개가 부수 수집됐던 것도 테스트 모듈 alias로 수정 |
| focused-02 | 15 PASS | 첫 수정판 연결 확인 |
| focused-03 | 21 PASS | 기한/cleanup 부정 사례 추가판 |
| final-focused | 107 PASS/2 ERROR | 새 cap 검사 및 변경 전부터 존재한 R84 fixture 오류 |
| baseline-r84-fixture | 1 ERROR | **수정 전 snapshot**에서도 동일 `BorrowedSensorLease.driving` 누락 재현 |
| final-endpoint | 24 PASS/1 ERROR | cap 검사에 0→30m 한 프레임 순간이동이 남음. 실제 Route.project의 이전 segment 주변 탐색 계약을 벗어남 |
| cap-diagnostic | 1 FAIL | 원래 예외가 core에서 `CORE_EXCEPTION:ValueError`로 중단됨을 추가 관측. 이전 '시작 위치' 추정만으로 확정하지 않음 |
| verified-endpoint | 25 PASS | 0/10/20/30m 대역 순서로 지역 projection hint를 갱신. 30m 순간이동이 `ENDPOINT_SENSOR_ROUTE_CORRIDOR`로 거부됨도 검사. 기존 projection/안전조건은 변경하지 않음 |

Controller의 `previous_target`는 정상 속도 제어 상태이며 full brake 분기에서0으로 덮어쓰는 필드가 아니다. 종점 검사는 정상 목표/명령/완료 표본을 사용하도록 했다. 운영 Controller는 미수정이다.

R84 기존 검사는 `BorrowedSensorLease.__new__`로 생성자를 생략하고, R85 생성자에 이미 존재하는 `driving=False` 설정을 빠뜨렸다. 원래 검사/운영 코드는 수정하지 않았다. 새 회귀에서는 실제 생성자 기본값만 대역에 제공하여 같은 기존 읽기/보정 거부 검사를 실행했고 PASS했다. 원문 오류는 [변경 전](baseline-r84-fixture/test-output.txt)·[변경 후](final-focused/test-output.txt)에 남아 있다. 이것을 실제 R84 회귀 실패나 새 기능 실측으로 확대하지 않는다.

각 실행 폴더의 `source/`는 해당 시점 변경 소스이며 `runner-used.py`는 사용 기록기다. 첫 실행 주 오류는 원본 test-output에 보존됐다. 콘솔에 출력된 임시파일 finalizer 경고는 완전한 stdout 파일이 없으므로 재생성하지 않는다. 이후 실행의 출력으로 첫 오류를 대체하지 않았다.

## 보존

[before.json](before.json), [source-preservation.json](source-preservation.json), [preservation.json](preservation.json)을 확인한다. 시작 운영 소스536개 사본·해시, 신규4개 포함 최종540개 해시, 기존525개 바이트 동일을 검증했다. P0 함수 바이트·P0 검사파일·기존 P0 산출물과 V1 동일. Git HEAD/branch/index 보존, 실제 실행0. 기존 대규모 raw 전체를 다시 해시·재포장한 것은 아니다.
