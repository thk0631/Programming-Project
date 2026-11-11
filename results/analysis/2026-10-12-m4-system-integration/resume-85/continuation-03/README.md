# R85 continuation-03 — 부분 수정 / 실제시험 미실행

2026-11-05 KST. **PARTIAL_OFFLINE_APPROACH_FIXED_ACTUAL_NOT_RUN**.

## 원인과 수정
request269/frame117092의 RGB 녹색은 유효했다. 실제 저장 crossing 측정117091에는 객체5개가 있지만 모두 INSUFFICIENT_ROUTE_SUPPORT, track0이었다. BoundedObjectProducer가 이를 occluded=true로 합치고 IntersectionDrivingConstraint가 독립 depth 공간까지 무효화했다. 원격 최초 출발과 양보 해제를 구분해, 위험 이력 없고 정지선 상류의 정지 여유가 있는 초기 접근만 현재 depth 거리로 제한한다. occluded/coverage/free_space 값을 변경하거나 CLEAR를 만들지 않았다. 생산기에는 연결 실패·연속성·모호성 사유와 물리 가림 미측정 정보를 추가했다. YIELD 해제·진입·적색·필수 공간 누락 차단은 유지한다.

동시에 기존 controlled_single_crossing 분기의 cap=self.cruise가 관측거리 제동 상한을 대체하던 문제를 수정했다. 저장 녹색 wire의 실제 생산기 feature surfaces를 다시 운영 차체 생산기에 통과시키고, codec→원격 core→step1→consume1로 연결했다. 과거 target0/brake1에서 후보 target2.889459m/s(10.402km/h), throttle1/brake0 proposal이 나왔다. 실제 차량 명령은 아니다. 원본 RGB 추론·최초 RGB/Radar feature 생성은 재실행하지 않았으며 저장된 중간 생산 자료를 사용했다.

## 20km/h 실측에 진입하지 않은 구체적 이유
같은 원본 depth117090~117092의 해시·실제 보정·pose readback을 사용해 요청거리30m로 확대 조회했다. 신규3측정 보정 후 연속 확인4.5m; 다음4.5m slice의 floor480/480은 유효하나 volume_in_view=false였다. 단순 요청거리4.5 제한 때문에만 잘린 것이 아니다. 현재 가정 감속도2m/s²·지연0.3초·여유1m·속도오차0.3m/s에서는20km/h에11.328549m가 필요하다. 이 제동값도20km/h 실제 보정값은 아니다.

현재 NPC는 Ego18~22.5km/h 정속2초 후 release하므로 현 관측 안전상한10.402km/h와 함께는 통합 시퀀스에 도달할 수 없다. 이미 알려진 저속HOLD를 반복하는 actual은 실행하지 않았다. 새 센서/배치 변경은 이번 범위 밖이며, 현재 RGB/Radar 미검출을 장거리 자유공간으로 인정하지 않았다. 센서 배치를 바꾸지 않는 장거리 공간 생산 방법은 아직 확보하지 못했다. 따라서 기능 완성·20km/h 준비완료로 보고하지 않는다.

## tick·Abort
PacedWorld.tick에 같은 monotonic 시계의 native 시작/반환, 후속 검증 종료를 메모리 이벤트로 추가했다. 기존1.231811초의 세부 원인은 여전히 UNKNOWN이다. 정상 native 호출 중 Abort 예산까지 이미 만료된 반환에서는 추가 _world_clock/settings 검증을 시작하지 않고 NOT_VERIFIED를 유지한다. 고정0.2초·guard0.05초·단일tick·추가호출 금지는 그대로다. owner 종료 콜백의 후속 경로는 별개이며 모든 RPC 지연을 제거한 것은 아니다. 실제 native stall 중 제동 성공은 미검증이다. 대역 검사나 기한 후 호출 축소를 실제 Abort 성공으로 표시하지 않는다.

## 검사와 판본
고유60개 최종PASS, 실행68개. 첫 로그의 테스트 오류1개·경로환경 오류2개와 수정 후 로그를 모두 보존했다. 새 테스트의 잘못된 clock 대역은 수정했고 운영 조건을 완화하지 않았다. 저장 재생 첫 실행의 numpy 누락은 설치 없이 기존 bundled Python으로 해결했다. pipeline은 실제session/codec/core/apply/readback/ACK이며 외부ROS/CARLA·물리감독은 대역이다.

운영4파일·새테스트1파일 변경, 이전319 manifest 중 나머지315파일 동일. before 원문·후보 snapshot·diff·manifest 포함. 실행 당시 후보판은 없다(실제0회). WSL/CARLA/DDS/UAC/모델추론/차량명령/Git변경0. 기존 R84 성공·R85 실패 및 미커밋 보존.

## 다음 하나
현재 카메라 자세/광학 가시 범위에서11.329m 이상의 진행 체적 관측을 확보할 최소 변경을 설계·승인 범위에 반영하고, 움직이는 시험 전 native tick/Abort 실측을 포함한다. 지금 후보는 저속 접근 연결을 확보했지만 실제 배포·20km/h 통합 완료판이 아니다. 이번 실제 예산0/2 사용, 미사용 승인을 이후 별도 작업의 자동 승인으로 넘기지 않는다.
