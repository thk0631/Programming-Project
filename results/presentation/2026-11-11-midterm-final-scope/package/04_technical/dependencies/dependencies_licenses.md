# 실행 환경·외부 도구·라이선스 근거

기준: F01 live10 `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`의 보존 기록과 현재 운영 소스. 새 환경 조회·설치·모델 로딩·추론은 수행하지 않았다. **과거 실제 환경과 다음 통합시험 환경의 현재 검증은 서로 다르다.**

## 발표용 확정 문구

“CARLA 0.9.16과 ScenarioRunner, ROS2 Humble을 실행 기반으로 사용하고, RF-DETR Nano 사전학습 모델의 검출 결과를 센서 계약·경로 위험 판단·단일 Controller에 연결했습니다. 모델 자체를 새로 학습한 성과가 아니라, 입력 결속과 제어 및 검증 체계를 구현한 프로젝트입니다.”

|항목|live10 근거|
|---|---|
|GPU|NVIDIA GeForce RTX 4060 Ti|
|모델|RFDETRNano-384-fp32-eager / rfdetr 1.10.1 / cuda:0|
|가중치 식별 SHA-256|`d8d6b9ee57d4d0ed2b1f305163624712a0532cb7bce0c747317984fc5457440d`|
|worker Python|3.10.12 (실제 READY record)|
|worker PyTorch|2.10.0+cu128|
|worker NumPy|2.2.6|
|peer/core|Ubuntu-22.04, ROS_DISTRO=humble, rmw_fastrtps_cpp, Python 3.10 계열|
|ScenarioRunner|v0.9.16 디렉터리; source-manifest의 commit `94ff3b8af752bad2b9d464ad5105868906aa34c0`|

READY record는 **모델 로딩 완료·첫 추론 전** 기록이다. 이 파일 단독으로 검출 정확도나 주행 성공을 증명하지 않는다. 주행 성과는 패키지의 기능/Run 근거표를 따른다.

## Detector 전처리와 문턱값을 혼동하지 않기

- 카메라 BGRA 원본의 RGB 변환 뒤 1280×720 RGB 배열을 worker로 전달한다. 전달 전 임의 이미지 축소를 추가하지 않는다.
- `scripts/scenario_detector_worker.py:32`는 RFDETRNano를 resolution=384, CUDA, eval로 구성한다. `src/autonomy/m3_detector_input.py:5`의 hook은 **실제 모델 입력 [1,3,384,384], FP32**를 검사한다. 모델 라이브러리 내부 전처리는 존재하므로 “어디에서도 리사이즈하지 않는다”라고 쓰면 틀리다.
- 같은 파일 `predict`: 라이브러리 호출 `threshold=.05`, `include_source_image=False`. 원본 좌표계 bbox를 반환한다.
- `src/autonomy/adapters/scenario_sensors.py:45`: vehicle collection 문턱도 0.05, class mapping은 car/motorcycle/bus/truck→VEHICLE. 이 값은 사람 존재의 최종 채택 기준과 다르다.
- Radar-camera association 및 최종 lead selection은 별도로 confidence≥0.10을 적용한다 (`m3_radar_camera.py:15`, `m3_sensor_lead.py:132`). collection0.05/association0.10/person0.5를 혼동하지 않는다.
- `src/autonomy/adapters/pedestrian_clearance.py:normalize_persons`: 선택된 F01 경로에서 사람 confidence 0.5와 정확한 중복 silhouette 규칙을 적용한다. confidence는 정답확률/검출정확도가 아니다.
- 프로젝트 출력 어댑터는 추가 NMS/재스케일을 수행하지 않는다. 최종 라이브러리 내부 알고리즘과 프로젝트 후처리를 구분한다.
- 가중치는 기존 파일 SHA로 고정하며 이 작업에서는 가중치를 복사하거나 실행하지 않았다. 훈련 데이터 구축/직접 재학습/파인튜닝 성과는 주장하지 않는다.

## 인용할 1차 자료

1. CARLA versioned documentation: https://carla.readthedocs.io/en/0.9.16/ (2026-11-11 조회; UE4 계열 문서 확인)
2. Dosovitskiy et al., **CARLA: An Open Urban Driving Simulator**, CoRL 2017, https://arxiv.org/abs/1711.03938 . 시뮬레이터의 배경 문헌이며 이 프로젝트의 실험 성능 근거는 아님.
3. RF-DETR 1.10.1 release: https://github.com/roboflow/rf-detr/releases/tag/1.10.1 (2026-11-11 조회). 실제 버전은 live10 record와 동일.
4. Robinson et al., **RF-DETR: Neural Architecture Search for Real-Time Detection Transformers**, https://arxiv.org/abs/2511.09554 . 배경 문헌이며 논문의 AP/지연은 본 프로젝트 결과에 전용하지 않는다.
5. RF-DETR official repository: https://github.com/roboflow/rf-detr ; 공식 라이선스 설명: https://roboflow.com/model-licenses/rf-detr . Nano 코드/모델은 Apache 2.0으로 안내된다. 현재 공식 안내와 로컬 설치본 원문 확보는 별도이며, 설치본 원문은 이번 패키지에서 미수집이다.
6. ROS2 Humble docs: https://docs.ros.org/en/humble/ . 이번 웹 조회는 접근 차단되어 본문을 확인하지 못했다. Humble/RMW 주장은 local import evidence를 따른다.
7. ROS official package index Fast DDS: https://index.ros.org/p/fastdds/ (Apache-2.0 표기 확인).
8. ScenarioRunner official repository: https://github.com/carla-simulator/scenario_runner . 이 프로젝트가 사용하는 로컬 LICENSE는 아래 파일에 포함한다.

## 포함 원문과 배포 범위

- `CARLA_0.9.16_LICENSE.txt`: 로컬 CARLA 배포본의 MIT License 원문.
- `ScenarioRunner_LICENSE.txt`: 로컬 SR의 MIT License 원문.
- `dependencies_licenses.csv`: component별 버전·근거·라이선스 확정 수준.
- `live10_worker_ready_excerpt.json`: 원본 requests.jsonl의 첫 줄을 그대로 보존한 작은 증거. 전체 대용량 request 파일은 중복 복사하지 않음.
- peer/core 환경 발췌 JSON은 필요한 환경 필드만 추출했고 사용자 홈·argv 등 불필요한 식별 정보는 생략했다. 원경로·SHA를 추적용으로 기록했다.

CARLA 코드의 MIT를 Unreal Engine 또는 모든 에셋의 배포 허가로 확대하지 않는다. 모델 가중치·패키지 바이너리·폰트는 인계 ZIP에 포함하지 않는다. 프로젝트가 공식 라이선스 감사를 통과했다는 주장은 하지 않는다. 발표는 ‘외부 도구 및 라이선스 출처를 기록했다’까지로 제한한다.
