# 이번 검증의 실행 범위

모든 명령은 프로젝트 루트의 기존 Windows Python에서 실행했다. WSL·CARLA Client·서버·DDS·UAC 없음. CARLA 라이브러리는 마지막 blueprint 검사에서 Location/Transform/BoundingBox 값 객체만 사용했고 실제 World·센서는 대역이다.

기본 인터프리터:
`C:/Users/USER/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`

프로세스 한정 PYTHONPATH: `src;tests;scripts`. 최초 관련64개는 아래 모듈의 unittest 검사다.

```
test_r85_c04_depth_diagnostics
test_r85_c03_boundaries
test_intersection_driving
test_intersection_driving_connection
test_intersection_signal_connection
test_intersection_driving_integration
```

추가17개는 `test_r85_c06_depth_candidate.CandidateTests`, `IndexedDepthTests`의8개와 `test-summary.json`의 phase9개다. 마지막 `ProductionSensorTests` 1개는 같은 Python의 PYTHONPATH 뒤에 기존 `D:/CARLA/client-check/Lib/site-packages`를 덧붙여 실행했다. 설치 없이 같은 Python3.12 ABI의 기존 CARLA 값을 사용했다. 최초 import2오류와 테스트clock역순 오류는 원본 로그 그대로 보존했다.

`verify_depth.py`는 c05보다 범위를 좁힌 전후 동일성/5회 CPU 비교 및 경로·pitch민감도 분석이며 CARLA/WSL 환경 성능 측정이 아니다. `replay_production_chain.py`는 c03 원본 replay를 재사용하면서 저장자료의 **원래640×480 설정**으로 새 생산기를 검사한다. RGB 모델 재실행 없음. `compare_mount_proposals*.py`는 설정 파일에 쓰지 않는 높이 대안 계산이다.

각 분석은 출력파일을 x모드로 생성하여 기존 결과를 덮어쓰지 않는다. 그대로 재실행하면 출력 중복으로 종료하므로 새 분석 폴더를 사용해야 한다. 본 작업에서 반복 성공을 위한 재시도는 하지 않았다. 필수 추가검사에서 발생한 import/fixture 오류만 원인을 보존한 뒤 해당 검사에 한정해 수정했다.

후보 소스 판본은 `candidate-source/`, 시작 판본 변경부는 `before/`, 당시 실패 테스트는 `first-errors/`, 실제 변경은 `implementation.diff`다. `source-manifest-candidate.json`은 실행 승인 영수증이 아니다.

오프라인 REVIEW 패키지는 이번 코드/보고서/분석/검사와 사용한 실제 depth3장·보정 원본을 포함한다. c02 전체 RGB/Radar·DDS 원본은 재수집하지 않고 기존 저장소에 보존한다. 그 경로와 SHA는 `preservation.json`에 있다. 전체 저장 replay는 그 원본을 참조하므로 REVIEW만으로 전체 원본 실행을 독립 재생할 수 있다고 주장하지 않는다.
