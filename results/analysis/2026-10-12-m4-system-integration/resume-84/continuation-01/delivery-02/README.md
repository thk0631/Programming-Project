# R84 continuation-01 — SENSOR_PRODUCER_IMPLEMENTED / ACTUAL_RESTART_BLOCKED

## 기능 결과
새 실제시험0. R84 실제 위험정지·위험해소·녹색·재출발·차량 적용/readback·거리·속도 모두 NOT_RUN. R83 과거 실제 성공 유지. 기존 R84 후보/최초오류 보존. 실제 승인 소진/Run 발급0, WSL/CARLA/SR/DDS참여자/UAC0, Git commit/push0.

## 직접 구현한 연결
- adapters/restart_observations.py: 실제 raw RGB/Radar 및 센서 EgoEstimate를 받는 RestartObservationProducer. 보정 투영으로 81개 바닥표본의 RGB/Radar 시야, bbox 가림 가능성, 실제 BGR pixel(시야 안 표본만), 근거리 높이범위의 양의 Radar 장애점, 근거frame/time/source/expiry 기록. 미관측 영역은 UNKNOWN; 희소 반사점을 자유공간으로 바꾸지 않음.
- 기존 FrontPipeline의 선택 restart_observer 및 _restart_detail 연결. 매 실제 수신 frame의 raw를 사용, stride2 검출 재사용을 신규 검출로 세지 않음. 기본None으로 R83 경로 유지.
- 기존 m3_signal.observe_signal 및 sensor ROI 투영 재사용. 저장 등화함8꼭짓점과 동일frame의 GNSS/IMU 센서측위로 signal466/road8/-1 ROI 생성. HSV는 기존 M3 임시calibration 그대로. GT 신호 색 미입력.
- config/scenarios/m4_restart_observation.json 별도 생성. 과거 M3 actor32는 재사용하지 않음. 과거road8/-1 stop참조와 R83 signal466 매핑 근거는 보존; 새 actual lamp box readback은 NOT_RUN. 색상 결과는 저장 실제 RGB 재처리이며 새로운 현장검증이 아님.

## 저장 실제센서 결과
R83 116502~116743의 242개 RGB SHA검증, 원본 Radar 및 원래 DDS 요청의 센서 EgoEstimate 사용. 새 RF-DETR 실행0, 기존 저장 검출만 사용. RED241/UNKNOWN1/GREEN0. ROI 최초[716,322,729,364], 최종[723,318,737,364]. 새로운 센서 관측이라고 표시하지 않음.
81개 floor표본 모두242프레임에서 RGB/Radar frustum 밖. CLEAR0. 이유는 단순 producer 미구현이 아니라 구체적인 근거리 사각영역 및 양의 공간증거 부재.

## 좌표·능력 한계
센서원점 기준 corridor x2.45~4.45m, y±1.25m. 카메라 x1.5/z2m, pitch0, 1280x720/FOV90. Radar x2.5399018/z.8m, pitch0, HFOV30/VFOV10. 센서Ego z.2153776 및 static road8 z0 평면에서 바닥 가시 시작: RGB x5.438449m, Radar x14.145721m. 가장 먼 corridor바닥도 image v840.624>719. Radar는 앞범퍼2.45보다앞에 있어 구간 일부는 센서뒤쪽.
지도의 평면/도로 존재는 free space가 아니며 dynamic GT occupancy를 사용하지 않음. 위 계산은 level-road/yaw-only 센서보정 가정; 완전3D 자차 pitch/roll 가림까지 검증했다고 주장하지 않음.

## 기술적으로 필요한 구체적인 해결
R84 전용 근거리 관측으로 바닥/장애물까지의 양의 거리를 측정해야 한다. 제안: 기존 전방RGB(신호용)와 Radar를 유지하고 하향 광각 depth camera 또는 보정된 stereo를 별도 R84 프로필에 구성. corridor 전폭·가장가까운앞범퍼·정지후최대이동2m 및 여유가 모두 시야에 들어오는 배치 필요. pitch변경만으로 RGB도로색을 CLEAR로 간주하지 말 것. Depth는 CARLA sensor.camera.depth의 거리 측정값(Actor GT 주입 아님)을 사용할 수 있으나 이번에는 새 센서 설치/생성하지 않음. 연결 전 intrinsics/extrinsics·거리오차·ego차체가림·셀별positive return·미수신/가림 UNKNOWN·연속3신규프레임 검증 필요. 신호466의 live light-box 정적매핑 readback과 자연 GREEN 실제 RGB 확인도 필요. 초록으로 강제설정 금지.

## 원격 연결 상태
현재 실제 두 생산기가 출발 조건을 충족하지 못하므로 신규DDS 가속계약/actual profile은 활성화하거나 구현완료로 표시하지 않았다. 기존 v4/ApproachConstraint 영구정지 및 R84 RestartConstraint 그대로 유지. 본 작업은 센서 생산과 파이프라인 연결까지 진전했으나 요청한 자동 재출발 완성은 미완료다. 조건부 실제시험은 안전선행조건 미충족으로 수행하지 않음.

## 집중 검사와 최초오류
신규6PASS + 직접영향 기존2PASS = 고유8PASS. 기존 R84 6개는 재실행0.
저장재생 최초 INVALID_IMAGE_STORAGE: payload와reference 동시입력한 재생helper 오류; reference=None으로 고쳐 원본hash는 별도로그에 유지. 최종source로242재생 완료, 최초로그 보존.
기존 live-path 대역검사 첫 ModuleNotFoundError m4_dds_startup: 시험PYTHONPATH에 scripts 누락. scripts 포함해 해당1개만 재검증PASS. 종료tempfile 잠금경고 원문 보존. 운영 소스/검사조건 우회없음. DDS는 대역이며 actual참여자 생성0.

## 제출·보존
모든자료는 OFFLINE 구현 및 R83 stored actual 재처리로 구분. 새R84 actual/capture/원복 자료는 NOT_RUN이고 복제 R83 자료는 그 Run 경로 유지. 기존 source-before 중 scenario_sensors.py만 수정, 신규3파일. 기존 R84 후보와 R83 기록/미커밋/V1 보존. M4 INCOMPLETE. 분할ZIP 인덱스에 원본/재처리/판본 명시.


| ZIP | bytes | files | SHA-256 |
|---|---:|---:|---|
| [00_SUMMARY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/00_SUMMARY.zip) | 485275 | 16 | `f144e1ac7d1c43ecd969748c0aca6f97cd01a831c1e2448e54d02ab09d3d4575` |
| [01_SOURCE.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/01_SOURCE.zip) | 40797 | 15 | `667448181a1c60f9dda717f14b495f0f2b25ff3cc6eeda4cc7c00daa8b63ff76` |
| [02_RUNTIME_LOGS.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/02_RUNTIME_LOGS.zip) | 5533 | 9 | `6d4efb411510f97ec1a1ba5273e2eec9e3ae2d553960c5c2e23b0771f5871189` |
| [03_SENSOR_DATA_001.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/03_SENSOR_DATA_001.zip) | 20084659 | 17 | `3c48bcbd2849e4eef2a18f84aedab35c97dc93bdfee238ad80cf1d6c615a0d2a` |
| [03_SENSOR_DATA_002.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/03_SENSOR_DATA_002.zip) | 40774446 | 28 | `ee8059d4727854a9ead4ef041addf3abd55134c0a3a85dfe4b4b3f2d8dc75359` |
| [03_SENSOR_DATA_003.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/03_SENSOR_DATA_003.zip) | 40203004 | 27 | `73f85daf831ce310b1be5457d47732d351c70fef018ed1b12ce39de5e678e76c` |
| [03_SENSOR_DATA_004.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/03_SENSOR_DATA_004.zip) | 40445877 | 27 | `c154d0fde945347667caffe9b31402813aded5bcbc390f7e228952bdc5628812` |
| [03_SENSOR_DATA_005.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/03_SENSOR_DATA_005.zip) | 40610867 | 27 | `d4d449ecdebe27251f036758411e2298dfff70cd4db1c768697ea053e4a130a2` |
| [03_SENSOR_DATA_006.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/03_SENSOR_DATA_006.zip) | 40799556 | 27 | `ab8d3ea33c5d221733459881a788447c55bfae6e93d86f2efeba2225bbe158be` |
| [03_SENSOR_DATA_007.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/03_SENSOR_DATA_007.zip) | 40979979 | 27 | `4dbac7d1d7de690e899af338f78e16c6c0cda68ee89f60b27197b89b69de8723` |
| [03_SENSOR_DATA_008.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/03_SENSOR_DATA_008.zip) | 40990972 | 27 | `e29aa420e2e431fb02bb70536824714e1601e88c2d23c0ef211dbe1b7c9dcf1d` |
| [03_SENSOR_DATA_009.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/03_SENSOR_DATA_009.zip) | 40968460 | 27 | `423ad1406b385b26294d57d70ccf6a3c355064b715c586e83e5b56d47a63b96e` |
| [03_SENSOR_DATA_010.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/03_SENSOR_DATA_010.zip) | 18211707 | 13 | `859e92e1c18193321719bf88f934ded19d11195bf4cef6795e0c849d5cb4b819` |
| [04_DDS_CONTROL.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/04_DDS_CONTROL.zip) | 283486 | 1 | `4e9240ca0315605b358ed20e03cbeaa361b56e69c3910505f5495fe83e12d942` |
| [05_SCENARIO.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/05_SCENARIO.zip) | 10662 | 4 | `78abe850d302ebbad77b62e85d40388fd1bcbb0646e44c29827d3d0cb2d966ac` |
| [06_RECOVERY.zip](C:/Users/USER/OneDrive/Desktop/2026-2-2/프로그래밍프로젝트-Codex/Codex/results/analysis/2026-10-12-m4-system-integration/resume-84/continuation-01/delivery-02/06_RECOVERY.zip) | 531 | 1 | `a5307a2116897e6aaf1de787cdf1d2c05833fa44e1bb078dc50004de8fee8409` |