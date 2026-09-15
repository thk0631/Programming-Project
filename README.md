# CARLA 기반 모듈형 자율주행 시스템 구현 및 시나리오 기반 성능 평가

충북대 2학년 2학기 프로그래밍프로젝트

비공개 저장소: https://github.com/thk0631/Programming-Project

개발 목표 (2026-09-10 반영): CARLA 환경에서 경로 추종·신호 대응·전방 차량 대응을 위한 판단·제어 로직을 직접 구현하고, ROS2와 OpenSCENARIO를 연동하여 반복 가능한 시나리오에서 직접 구현한 로직의 성능과 개선 효과를 정량적으로 평가한다.

기본 추진 방향 A: CARLA + Python 직접 구현 + ROS2 + OpenSCENARIO. 목표와 스택 방향을 선택한 것이며 호환 버전·OS·설치 방식이나 실제 통합 성공을 확정한 것은 아니다. Autoware는 현재 기본 구성에 포함하지 않는다. M0 완료 유지. CARLA 직접 경로 추종 정상조건3/3 PASS이며 ROS2/OpenSCENARIO 통합은 미실행이다.

학부 프로그래밍 프로젝트. **M1 정의 범위 검증 완료: 정상3/3·초기 ±0.5m 편차2/2·실제 Ctrl+C1/1 PASS. Town02 약90m 거의 직선 경로·20km/h·Ground Truth·capture=true 범위이며 전체 자율주행 프로젝트 완료가 아니다. 곡선·신호·앞차·ROS2·OpenSCENARIO는 미검증이다.**

[최종 M1 검증 보고](docs/M1_FINAL_VALIDATION_2026-09-15.md) · [발표 표·그래프·대표 CARLA 화면](docs/evidence/m1-final-2026-09-15/README.md) · [전체 정밀도·원본 해시](docs/evidence/m1-final-2026-09-15/summary.json). 정상/편차5회는 촬영 중단 보완 전 코드, Ctrl+C 재시험은 보완 후 코드에서 PASS했다. 관련 오프라인85/85 PASS 기록을 보존한다. 첫 N2 준비FAIL 및 Ctrl+C01 outer FAIL도 보존하며, 전체 PNG/JSONL은 로컬에 둔다. GitHub에는 대표 PNG2장과 작은 JSON/도표만 포함한다.

실제 결과: [1A Windows 시험](docs/D1_1A_RESULT.md), [1B 설치·검증](docs/D1_1B_RESULT.md), [1B 최종 상태](docs/D1_1B_FINAL_RESULT.json), [1C 결과](docs/D1_1C_RESULT.md), [1C 작은 요약](docs/D1_1C_SUMMARY.json), [노트북 인계](docs/GIT_HANDOFF_REVIEW.md). 과거 기록의 미실행 표기는 당시 상태이며 최신 상태는 STATUS.md를 따른다. 노트북에서는 아래 데스크톱 절대 경로를 복사하지 말고 실제 Python 실행기를 먼저 확인한다.

현재 Windows 프로젝트 루트: `C:\Users\thk0631\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex`. 다른 PC에서는 이 저장소를 내려받은 폴더를 루트로 사용한다.

## 처음 실행하기

프로젝트 폴더에서 PowerShell(명령을 입력하는 터미널)을 연다. 이 컴퓨터는 일반 PATH에서 Python을 찾지 못해, 실제 확인한 Codex 번들 실행기의 절대 경로를 사용한다. 설치나 코드 복사는 필요 없다.

```powershell
& 'C:\Users\thk0631\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -X utf8 -S scripts/run_tests.py
```

`&`는 해당 실행 파일을 호출한다. `-X utf8`은 한글 출력 인코딩을 지정하고 `-S`는 추가 패키지 자동 로딩을 끄므로 표준라이브러리만으로 테스트할 수 있는지 확인한다. 테스트 개수는 코드 상태에 따라 달라진다. M1 관련85개 선택 회귀의 기존 PASS 기록은 docs/M1_CTRLC_CAPTURE_FIX_2026-09-15.md를 따른다. `OK`와 종료 코드0을 확인한다. 테스트의 숫자는 mock(시험용 합성 입력)이며 실제 도로/시뮬레이터 주행 성과가 아니다.

추가 점검 명령도 로컬에서 검증했다.

```powershell
& 'C:\Users\thk0631\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -X utf8 scripts/doctor.py
& 'C:\Users\thk0631\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -X utf8 scripts/check_config.py --draft
& 'C:\Users\thk0631\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -X utf8 scripts/check_config.py
```

doctor는 로컬 경로·실행기·패키지 발견 여부를 JSON으로 출력하며 CARLA를 실행하지 않는다. `--draft`는 구조 검사를 통과하지만 기본 검사는 지도/경로/출발 위치 미설정으로 `CONFIG NOT READY`, 종료2를 반환한다. 의도된 실행 차단이다. 완료된 명령 직후 `$LASTEXITCODE`로 종료 코드를 볼 수 있다. 실행 증거는 STATUS.md와 docs/DEVELOPMENT_LOG.md에 있다.

다른 PC의 일반 Python으로 실행할 때의 명령 형식은 `python scripts/run_tests.py`지만 그 PC에서는 아직 검증하지 않았다. 번들 경로는 Codex 업데이트 후 달라질 수 있다. 전체 CARLA 설치 버전과 이 Python의 호환성은 미확정이다.

## 파일 읽는 순서

1. STATUS.md와 NEXT_ACTIONS.md: 현재 결과와 학생 행동 하나.
2. PROJECT.md: 범위/단계/수업 확인 사항.
3. ARCHITECTURE.md와 src/autonomy/types.py: 데이터가 이동하는 방식.
4. src/autonomy/behavior.py와 tests/test_behavior.py: 판단 규칙과 기대 결과.
5. docs/: 수업 근거, 환경, 테스트 계획, 결정/개발 이력, 출처.

config/project.json과 config/scenarios/에는 미설정 초안이 있다. results/에는 로컬 실제 M1 주행 원본이 있으며 GitHub에는 선별한 작은 증거만 보존한다. 1A 진단의 실제 JSON 증거는 docs/에 있다. scripts/는 실행 진입점이며 src/autonomy/는 외부 시뮬레이터 없이 검사하는 핵심 코드다. .git은 Git(파일 변경 이력을 관리하는 도구)의 로컬 저장소다. 2026-09-12 비공개 GitHub 원격에 첫 코드 커밋을 업로드했고 main이 origin/main을 추적한다. 자동 업로드는 설정하지 않았다.

공식 참고: [CARLA0.9.15](https://carla.readthedocs.io/en/0.9.15/start_quickstart/), [ROS bridge](https://github.com/carla-simulator/ros-bridge), [ScenarioRunner](https://github.com/carla-simulator/scenario_runner). 확인한 범위와 미확인 항목은 docs/SOURCES_AND_LICENSES.md에 누적한다. 수업 PDF는 로컬에서만 참고했고 공개 저장소에 포함하지 않는다.
