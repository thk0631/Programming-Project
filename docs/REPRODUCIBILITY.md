# 원본 추적과 재현 범위

이번 작업은 기존 개발 기록의 보존·게시이며 새 실제시험이나 검사 실행을 포함하지 않는다. 아래 경로는 저장소 루트 기준이다.

## 먼저 확인할 근거

1. `docs/CURRENT_STATUS.md`: 현재 실제/합성/미완료 범위.
2. `docs/architecture/README.md`: 운영 함수와 프로세스·메시지 경계.
3. `docs/development-history/overview.md`, `failures.md`: 변경·실패·수정 흐름.
4. 게시용 실험/파일 인덱스와 업로드 상태: 실제 게시 파일과 NOT_UPLOADED 원본을 구분한다. manifest나 링크만 있는 것을 raw 데이터 업로드로 계산하지 않는다.
5. 각 `results/m4/<Run>/result.json` 및 `results/analysis/<작업>/README.md`, source manifest, 변경 diff, 원본 로그.

## 판본 결속

`results/analysis/2026-11-11-integrated-system/verified-source-final.json`은366개 최종 운영 파일을 결속한다. 해당 manifest 파일 SHA-256은 `c14e9abaf6564cd39db34bdfb5c7fac720de52cff25eea8fb22d2079fba97f23`이다. `full-07.log`·`full-flow-07.json`·`result.json`과 함께 읽는다.

실제 Run의 소스는 각 Run이 참조한 manifest가 기준이다. live-10 당시359개 판본과 현재366개 판본은 동일하지 않다. 현재 소스로 과거 센서 입력을 재처리한 결과는 반사실적 명령 계산이며 새 물리 주행의 성공이 아니다.

보존 ZIP 복원은 원본을 읽기 전용으로 유지하고 별도 디렉터리에서 내부 경로·manifest를 검산해 진행한다. `.git/index`, 승인을 소비하는 receipt, 소진된 Run 명령을 현재 작업트리나 새 실행에 덮어쓰지 않는다. 중간 소스가 없는 경우 당시 manifest만으로 내용을 복원할 수 있다고 주장하지 않는다. 이미 존재하는 과거 commit/ZIP만 역사 근거이며, 새 게시 commit의 날짜를 과거 개발 시각으로 조작하지 않는다.

## 검증 단계 구분

|종류|증명하는 것|증명하지 않는 것|
|---|---|---|
|MAP_ONLY|저장 Town02 road/lane/Waypoint 연결|실제 센서 가림·물리 주행|
|OFFLINE_REPLAY|저장 센서 입력에 대한 해당 정책의 재계산|다른 명령 이후 실제 차량 위치·속도|
|SYNTHETIC_E2E|공식 운영 함수·strict codec·core·Controller·apply/readback 계약의 합성 종단|실제 CARLA 물리 조향·인지 정확도·DDS 성능·OS 정리|
|LEGACY_DIRECT_LIVE|과거 direct Python 경로의 제한된 actual|새 ROS2/SR 경로의 actual|
|ROS2_LIVE|해당 Run의 실제 CARLA 센서·DDS·차량 제어 근거|전체 ODD·모든 미래 사례·반복 성공률|
|IMPORT_ONLY|해당 환경에서 확인된 모듈 import|DDS participant·CARLA 연결·SR 실제 주행|

초기 실패·fixture 오류·중간 PASS와 최종 PASS는 각 파일을 보존해 연결한다. full-05의 잘못된 종료 질문, full-06의 종료 확정 전 close 오류는 full-07 최종 PASS로 덮어쓰지 않는다. 현재 코드와 입력이 다르면 과거 PASS를 현재 PASS로 재사용하지 않는다.

## 실행 전 환경 조건 — 실행 명령은 발급하지 않음

기존 환경은 Windows CARLA0.9.16, WSL2 Ubuntu22.04, ROS2 Humble/`rmw_fastrtps_cpp`, ScenarioRunner0.9.16, 사전학습 RF-DETR 및 project adapter다. 패키지 전체 설치나 재구성 없이 저장 의존성 기록과 실행 당시 환경을 대조해야 한다.

마지막 저장 import 검사 `results/analysis/2026-11-11-integrated-entry-preflight/attempt-20261111T0355150288163Z/peer.json`은 lxml 누락으로 FAIL이다. 일부 rclpy/carla/py_trees import 정보가 있다고 SR parser 전체 준비 PASS는 아니다. 그 검사에서 CARLA client·DDS participant·context는0, 실제시험 NOT_RUN이다. 이후 해결 근거가 없는 상태에서 READY라고 선언하지 않는다.

향후 실제시험을 사용자가 요청하면 현재 포트·잔존 worker/프로세스·디스크·방화벽/WER·WSL 의존성을 새로 확인하고, source/helper/config SHA·새 Run·새 단일사용 승인으로 결속한다. 일반 PowerShell에서 OBSERVE와 UAC Apply/Restore를 사용자가 직접 확인하며 자동 재시도하지 않는다. 과거 명령은 모두 재사용 금지다.

통합 후보의 유한 예산은 최대180 simulation초/3601요청이며 기존600 wall초·정리20초 owner 상한이 별도로 존재한다. 정상 완료는 목적지1초 정지 뒤 최종 제동·종료로 전환한다. full-07 합성 완료시간은 실제 처리시간 보장이 아니다.

## 보안과 대용량 근거

원본의 사용자 경로·환경 구성·승인 상태·비밀정보는 공개 정제본과 분리한다. 정제한 파일은 원본 SHA와 게시본 SHA, 적용한 정제 내용이 필요하다. source manifest는 원본의 내용을 결속하므로 정제본과 바이트 동일하다고 쓰지 않는다. 실행 승인을 포함한 과거 receipt를 새 승인처럼 사용하는 동작은 금지한다.

대용량 센서·영상·보존 ZIP은 Git LFS/Release 등 실제 사용 가능한 위치에 게시됐는지 확인한다. 권한·용량·네트워크로 게시하지 못했다면 NOT_UPLOADED와 원본 위치·크기·SHA를 남긴다. 같은 데이터를 여러 압축파일로 중복 업로드하지 않는다. 저장소/Release를 직접 읽어 다운로드·해시까지 확인한 항목만 게시 완료로 센다.

## 이 문서 작성 시 수행한 작업

기존 technical dossier·운영 함수 정의·저장 result/환경 기록의 읽기 대조와 문서 작성만 수행했다. CARLA/WSL/ROS2/UAC, 새 모델 추론, 회귀검사, 설치, source 변경은0이다. 원격 최신 조회와 게시 성공은 별도 동기화 결과에 따른다.
