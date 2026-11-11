# P1C 자연 신호 실제 단일시험 — 차체 통과 / 센서 결속 차단

**P1C_NATURAL_RED_BODY_PASS_SENSOR_BINDING_BLOCKED / 전체 NOT_PASSED.** Run `m4sr-live3-818f0a8904964965a2dee17af95b6c7a`. 실제시험1회·재시도0·승인소진. 정상주행·Controller.step/consume/정상apply/readback/ACK 모두0. 목적지 정지와 GREEN2는 NOT_RUN이며 실제 최고속도·이동거리로 준비 중 정착 움직임을 대신하지 않는다.

Town02 RPC·ClearNoon·자연RED **55tick / 2.750000041sim초** PASS. 이는 RPC 환경 확인이며 RGB 인식이 아니다. 신호 설정 변경0·복원NOT_NEEDED. Ego112/monitor113 실제 차체8꼭짓점 각각 road5/lane1/비교차로, ActorPreparation1초 안정화 PASS. 이전 차로 결함이 이번 실제 배치를 막지 않았음을 확인했다.

첫 실패는 `BorrowedSensorLease → FrontPipeline → RadarStartupCollector → FrontShadowCollector` 생성 중 `Two distinct front sensors on the same ego required`. P1C에서 RGB를 계획 camera로 치환하여 부모가 `m4sr-live3-818f0a8904964965a2dee17af95b6c7a-hero`, Radar는 실제 Ego `112`를 유지해 동일부모 검사가 거부했다. 저장된 실행소스와 Run/Ego ID로 원인 CONFIRMED; 당시 두 config 전체가 별도로 직렬화된 것은 아니다. `FIRST_FAILURE.json` 참고. 운영 수정·재시험은 하지 않았다.

ROS2 peer/core는 graph·HELLO→READY까지 실제 연결, 정상 request/reply와 core step은0. GNSS/IMU/RGB/Radar117~120 생성 후 생성자 실패, Abort tick에서 각callback1회만 수신. RGB/원시Radar 저장·신호색 판정·RF-DETR추론0. `sensors.cleanup`의 중간 NOT_CREATED 문구와 실제 defer된4센서 제거기록을 구분한다. 원본은 수정하지 않았다.

Abort full-brake116100→116101 다음frame readback 일치, 최초Abort부터 **8.703093ms**(.2초 이내). 양의최종throttle0. 이는 제동명령 확인이며 이동 중 제동성능 성공이 아니다. 정상CYCLE_NOT_RUN·CYCLE_DEADLINE재발0, 27 normal_frames는 준비callback이다.

신규Actor0·초기111 ID보존, 동일World `2015313259574031130`·load/reload0·settings/weather/view복원PASS. SR/peer호스트exit1 유지, core/인지worker/서버/holder exit0·강제종료0·Context/IO종료PASS. UACApply1/Restore1exit0·방화벽양Store/WER독립원복PASS. holderSTOP LF 후 즉시Running/후속Stopped, 잔존프로세스·포트0. 정상실행실패와 자원원복PASS를 분리한다.

운영337소스/실행snapshot/종료후 해시일치·운영수정0·기존검사반복0·GitHEAD/index/branch보존. 기존P1A/P1E성공·과거P1C실패·P1D미완료·R85보류·M4미완료 유지. 다음은 **P1C planned camera와 actual sensor의 동일Ego 식별 연결 최소수정**이다. 동일부모 검사를 제거하지 않는다. 새 실제시험은 별도 승인 필요. 범주별 증거는 `delivery/TABLE.md`와 `BUNDLE_INDEX.json` 참조.
