# 현재 개발 상태 — 2026-11-11 KST

**개별 실제 기능 성과 확보 / 여섯 기능 공식 합성 종단 PASS / 통합 실제 주행 NOT_RUN.** 이 문서는 저장된 실행 결과와 현재 소스의 구분을 설명한다. 이번 게시 작업에서는 CARLA·ROS2·WSL 실행, 재시험, 운영 코드 변경을 하지 않았다.

본문의 경로는 모두 저장소 루트 기준이다. 원본 자체가 게시되지 않은 경우 게시용 evidence 인덱스의 `NOT_UPLOADED` 상태와 로컬 보존 정보를 함께 확인한다. 로컬 파일이 존재한다는 사실만으로 GitHub 게시 완료라고 해석하지 않는다.

## 기능별 상태

|기능|구현·오프라인 상태|실제 CARLA 근거|남은 한계|
|---|---|---|---|
|P1A 경로 추종·목적지 정지|공식 sensor→core→Controller→SR 연결|`m4sr-live3-3872de9e2f694931a9c1821e842e9f4a`: 약39.751466m 주행, 종점 약0.248535m 앞 연속1초 정지|지정 경로의 제한된 실측|
|P1B 20km/h 목표속도|기존 PI·목적지 상한 통합|`m4sr-live3-69555df531f64ad49b4ed20abd43bf57`: 4.90 simulation초에 목표 도달, 최고 약22.151km/h|19~21km/h 연속 유지0.20초로 별도3초 기준 미달. 원본 오류 `ENDPOINT_20_CRUISE_HOLD_NOT_CONFIRMED` 보존|
|P1C 신호|공식 합성759주기 및 통합 RED→GREEN2|과거 직접 Python 신호 대응 실측은 별도 존재|현재 ROS2 경로 실제 신호 대응 성공으로 승계하지 않음|
|P1D 좌·우회전|저장 지도 연결, LEFT506·RIGHT303 공식 합성 및 통합 양 회전|과거 직접 Python 제한 좌회전 실측은 별도 존재|현재 ROS2 통합의 물리 조향·차선 유지 미검증|
|P1E 이동 선행차|직선 전용 센서 lead 계약·정지 유지·fresh 출발|`m4sr-live3-28e911310ecc43df8e6ed46887614f33`: 최소gap3.277470m, 정지1.05초, 재출발 후1.018761m|곡선 전반의 lead 추적으로 일반화하지 않음|
|P1F 복합 기능 통합|사용자가 이번 게시 지시에서 P1F를 복합 통합으로 명명. 236.888461m 여섯 기능 공식 합성 PASS|통합 실제 주행 `NOT_RUN`|옛 문서의 P1F 식별 미확인은 당시 이력이며 소급 변경하지 않음|
|F01 보행자|경로 위험·4초 소실·저신뢰 필터·one-shot 정책 계열 보존|live-10 실제 정지·재출발·79.750851m 목적지 기능 성공|전체 `DEBUG_INCOMPLETE / formal_pass=false`, 일반 보행자 안전성 PASS 아님|
|자동 경로 생성|저장 Town02의 실제 GRP 생성 및 생성 경로 공식 합성 근거|임의 출발/목적지를 넣는 통합 actual 성공 근거 없음|현재 통합은 검증된 고정 경로 사용|
|차선 변경|과거 lane sensor/radar/offline 개발 기록 존재|현재 ROS2 통합 actual 완료 근거 없음|현재 우선 후속 범위, 통합 경로에는 미포함|

근거: `results/m4/<Run ID>/result.json`, 해당 `endpoint-speed-evidence.json`·`moving-lead-readbacks.json`, `results/analysis/2026-11-08-p1c-sensor-flow-fix/`, `2026-11-09-p1d-contract-e2e/`, `2026-11-09-final-offline/`, `2026-11-11-integrated-system/`, `2026-10-12-lane-change-offline/`.

## F01 live-10: 기능 성공과 전체 미완료를 함께 보존

Run `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`, 당시359개 source 판본, Town02 road19/lane−1, 단일 횡단 보행자, 목표20km/h.

- 보행자 감속·물리적1초 정지 → frame109631 RESUME →109632 적용/readback/END ACK 뒤 one-shot 완료.
- 이후 보행자 전용 HOLD0, 진행79.750851m, 잔여 약0.249149m, frame109985 목적지 연속1초 정지 완료.
- GT 평가 최고22.185067km/h, 저장 표본의25km/h 이상0회. 인지 정확도나 반복 성공률로 바꾸지 않는다.
- 목적지 완료 뒤 frame110023 `STALE_COMMAND_BEFORE_APPLY`; 긴급 제동 확인. 정확한 지연 근본 원인은 미확정.
- worker `EXIT_TIMEOUT`, `DDS_CLEANUP_NOT_CONFIRMED`, core/runner/supervisor 종료 확인 미통과. Actor/World·CARLA·Windows 방화벽/WER 복원 근거는 별도 존재한다. WSL Running만으로 누수 또는 완전 정리를 단정하지 않는다.

`pedestrian_one_shot_yield_v1`은 첫 정상 RESUME 적용·다음-frame readback·matching END ACK 이후 **새 사람과 재진입 사람을 포함한 보행자 전용 정지 기능을 비활성화**한다. 독립 Depth 장애물·전방 거리·freshness·DDS/ACK·readback·Abort·목적지 제동은 유지한다. 한 명이 한 방향으로 횡단하고 돌아오지 않는 F01 실험의 제한이다.

## 최신 여섯 기능 합성 판본

Town02 `4/−1 →232/−1(우) →8/+1 →92/+1 →7/+1 →351/+1(좌) →19/−1`, 경로236.888461386m. 시작road4 s5, 목적지road19 s83.

`results/analysis/2026-11-11-integrated-system/full-07.log`, `full-flow-07.json`, `result.json`, `verified-source-final.json`:

- 운영 소스366개, 정상 요청·Controller·적용/readback 각1651회, phase ACK4953회.
- 합성 진행236.673688911m, 잔여0.214772474m, 목적지1초 정지82.7~83.7 simulation초.
- 최종 제동 확인 → 종료 확정 → 소유 센서/worker/버스 정리까지 PASS.
- 신호461만 RGB RED/GREEN2 인지 대상. 465·475는 환경 GREEN setter/readback이며 인식 성공이 아니다.
- road7만 선행차, road19만 F01. 앞 곡선 전체에 새 Depth 자유공간 안전성을 주장하지 않는다.
- World·픽셀·Detector·ROS API/버스·종방향 plant는 합성이다. 실제 물리 조향, 인지 정확도, DDS 지연, Windows 정리의 PASS가 아니다.

## 실제 진입 조건의 최신 저장 기록

통합 README의 Windows 접근 거부는 당시 실패 기록이다. 이후 저장된 자료를 순서대로 구분한다.

1. `results/analysis/2026-11-11-integrated-system/user-environment-20261111T0351195031218Z.json`: 조회2026-11-11 03:51:15 UTC(12:51:15 KST). source366·디스크·관련 프로세스·포트·Windows 원복 읽기 전용 PASS. 실제 시작·실행 승인은 아님. 이 과거 관측을 현재 외부 상태로 소급하지 않는다.
2. `results/analysis/2026-11-11-integrated-entry-preflight/attempt-20261111T0355150288163Z/result.json`: `BLOCKED / IMPORT_FAILED_peer / Actual=NOT_RUN`.
3. 같은 폴더 `peer.json`,03:55:21 UTC: `ModuleNotFoundError: No module named 'lxml'`. CARLA·py_trees·일부 프로젝트 모듈/rclpy import 정보는 존재하지만 selected SR parser의 전체 준비 완료가 아니다. contexts_created=0,dds_participants=0,carla_clients=0,UacCalls=0,CarlaStarts=0.

따라서 최신 실제 진입 장애는 **저장된 WSL peer 의존성 검사에서 lxml 누락**이며, 이 게시 작업은 설치·수정·재확인을 수행하지 않았다. 새 source/helper/Run·승인 결속과 당시 환경 확인도 실제시험 전에 필요하다.

## 현재 우선 범위와 보류

현재 우선은 P1A~P1F·보행자 대응·자동 경로 생성·차선 변경이며 목표속도20km/h를 유지한다. 35km/h 확대와 R85 교차차량 대응은 보류·보존한다. 과거2환경·정상 IN_ODD 성공률90% 이상·clear35km/h·파일럿 후 반복횟수 확정은 당시 계획이며 현재 필수 후속으로 자동 승계하지 않는다.

다음 개발에서는 통합 실제 진입 결손, 실제 종료·정리 확인, 우선 기능의 미완료 연결을 다룬다. 이번 GitHub 기록 작업은 개발 또는 시험을 시작하는 승인이 아니다.

## 게시 상태의 별도 판정

이 문서 작성 시 Git 직접조회는 DNS 해석 실패, 연결된 GitHub 조회는 저장소404로 현재 원격 head/공개 범위를 확정하지 못했다. 로컬 cached `origin/main=e905c75…`를 현재 원격 최신으로 단정하지 않는다. 최종 `SOURCE_SYNC_STATUS`, `DEVELOPMENT_HISTORY_STATUS`, `EVIDENCE_ARCHIVE_STATUS`는 게시 작업의 독립 결과에서 확인한다. 준비된 문서와 로컬 commit만으로 원격 동기화 완료라고 보고하지 않는다.
