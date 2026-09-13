# 개발 이력 (누적)

## 2026-09-13 승인된16개 파일 커밋·push

사용자 확인 후 게시 승인 수신. 허용된 실행 환경의 git ls-remote exit0, 원격 main=f1c04a3으로 로컬 기준과 일치. 설치/인증 수집/설정 변경 없이 이전 helper 오류 해소. 명시한16개만 stage, staged 목록 완전 일치 및 diff --check exit0. ca5518f 생성 및 git push origin main exit0. 전체 원본/설치파일 제외 유지, M1 구현 없음. 직전25개 테스트 PASS 이후 코드 변경 없어 반복 실행하지 않음. 게시 완료 기록은 같은 승인 파일 내 후속 커밋으로 게시한다.

## 2026-09-13 노트북 인계 Git 사전 검토

9/16까지 데스크톱 사용 불가·노트북 이동 결정 수신. main/origin/HEAD와 수정8·미추적5개, staged 없음·루트 lock 없음 확인. 원격 ls-remote exit128: HTTPS helper 부재, 원격 HEAD 미확인. README 오래된1C 미실행 수정 및 현재 문서 갱신. 전체1C JSON은 삭제 없이 Git 제외하고 작은 요약 생성. 출처 해시/샘플 수·결과 대조와 단위 테스트로 검증. 상세 GIT_HANDOFF_REVIEW.md. 새 기능/설치/CARLA 실행/stage/commit/push 없음.

## 2026-09-13 Notion 진행 총정리·장비 이동 판단

필수 문서·실제 미구현 본체 Adapter·1A/1B/1C 근거·Git 상태·결과22개 파일 대조. Notion 스킬 적용, 기존 과목 아래05/06 작성·재조회 및 허브/과거02~04 후속 갱신. 상세 HANDOFF_2026-09-13.md. Git 원격 읽기 조회는 HTTPS helper 부재로 실패, 로컬 조회는 정상. 새 테스트/시뮬레이션/설치/설정 변경/commit/push 없음. 실제 주행 우선이면 데스크톱 M1 후 이동, 문서/Python 우선이면 현시점 인계 후 이동 제안. 결정은 사용자 대기이며 설계/환경 전환 확정 아님.

## 2026-09-06 M0-1: 로컬 환경과 원본 확인

작업 루트는 사용자 지정 로컬 Windows Codex 폴더. Get-Location/Get-ChildItem -Force 결과 비어 있었고 기존 AGENTS/프로젝트 파일 없음. 번들 Git rev-parse는 기존 저장소 없음(exit128)을 반환. 바로 위 폴더에는 Orientation.pdf(3,951,853 bytes), 요청 PPTX는 확인 범위에 없음. 전체 PC 검색/다른 폴더 수정 없음.

일반 PATH의 git/python/py/docker/ros2/nvidia-smi 발견 실패. Codex workspace dependency 조회로 Python3.12.14 및 Git2.53.0.windows.3 실행기를 찾아 --version 실행 성공. 새 설치 아님.
CIM OS/CPU/GPU 첫 조회는 샌드박스 접근 거부. 승인된 읽기 전용 재조회로 Windows11 Home, Intel Core Ultra5 226V, RAM/GPU 값을 확보. 디스크 최초 약21.66GiB에서 Python/호스트 재조회 약154.18GiB로 달라져 최초값과 재조회값 모두 ENVIRONMENT.md에 기록. 변화 원인은 추정하지 않음.

PDF 스킬을 읽고 pypdf로31쪽 텍스트 추출. 첫 시도는 cp949 출력 인코딩 오류로3쪽에서 중단(exit1). 원인 확인 후 -X utf8과 stdout UTF-8로 수정하여31쪽 추출 성공(exit0). Poppler pdftoppm으로 p5~6/28~30을 tmp/pdfs에 렌더링하고 시각 확인. PDF29쪽의 예제 명시, p5 일정 눈금, p6 평가표, p28/30 도구 목록 확인. 원본 이동/변경/공개 없음; 임시 이미지는 Git 제외.

공식 CARLA 릴리스/0.9.15 문서, bridge 문서, SR release/tag/지원 문서 및 UE5 native 문서를 읽음. ROS Humble 페이지는 차단 본문이라 확인 실패로 기록. 조합 전체를 선정하거나 설치하지 않음.

## 2026-09-06 M0-2: 문서·최소 코드 생성과 첫 검사

사용자 요구의 루트/docs/config/src/scripts/tests/results 구조 생성. 추가 config.py로 설정 검증 공유. 공통 dataclass, behavior의 최소 속도 제약 결합, MAE/RMSE/TTC/성공률, JSON 구조/실행 준비 검사, 명시적 미구현 adapter, doctor, unittest 실행기를 작성. 지도/경로/출발 위치 및 시나리오 필수값은 null로 보존. 제어기/실제 주행/ROS2/OpenSCENARIO는 구현하지 않음.

첫 테스트 명령: 번들 python.exe -X utf8 -S scripts/run_tests.py. 25개, 0.632s, OK, exit0. CARLA/rclpy 없이 import하는 별도 프로세스와 잘못된 설정 CLI 종료 코드를 포함.
git init -b main 실행 성공. 전역 작성자/원격/커밋 없음. doctor의 Git 조회는 호스트와 샌드박스 계정 차이로 dubious ownership(exit128) 발생. 연결된 루트에만 명령 단위 -c safe.directory를 추가해 해결; 전역 설정 변경 없음. 잘못된 scenario kind가 목록인 경우 예외 대신 오류 목록을 반환하도록 보강하고 테스트 입력 추가.

## 2026-09-06 M0-3: 최종 코드 검사 및 기록

2026-09-06 23:57:53+09:00부터 최종 코드 검증. 정확한 실행기/명령/작업 경로/출력은 m0_verification.txt에 저장, 환경은 m0_environment.json에 저장. 결과:

- 프로젝트 밖에서 절대경로 run_tests.py: 25 tests, 0.559s, OK, exit0. 실패/오류/건너뜀0.
- doctor.py: root_read_write=true, exit0. 현재 Python carla/rclpy/srunner 미발견. 서버 접속 시도 없음.
- check_config.py --draft: DRAFT VALID (not runnable), exit0.
- check_config.py: CONFIG NOT READY, exit2. map/route/spawn/map_route_verified, 신호 경계/빨강 지속시간, 앞 차량 spawn/속도 미설정 차단.
- Git status: main, no commits, 신규 파일 untracked; check-ignore: 수업 원본/.env/mock 결과/서버 실행 파일/tmp 렌더 제외; remote: 빈 결과, exit0.
- 코드/설정18개 파일의 SHA256를 증거 파일에 기록. 커밋 해시가 없는 현재 버전을 식별하기 위한 자료이며 성능 결과가 아님.

STATUS/NEXT_ACTIONS와 문서를 결과에 맞게 작성. 실제 CARLA/ROS2/OpenSCENARIO는 NOT_RUN, results에는 README만 있음. 학생 다음 행동은 터미널에서 M0 테스트1회 실행 후 결과 전달. 큰 설치/시스템 변경/GitHub/push/다른 프로젝트 수정 없음.

## 2026-09-07T00:00:26.903323+09:00 M0-4: 문서 포함 마감 검사

필수 경로31개 존재, 검증한 코드/설정 해시18개 일치, results는 README만 존재, Git lock 없음 확인. 최종 git status exit0: main/no commits, STATUS.md와 NEXT_ACTIONS.md를 포함한 신규 파일은 untracked. 코드 변경 없이 문서만 추가했으므로 테스트 중복 실행은 하지 않음.

## 2026-09-07T00:32:15.711296+09:00 M0-5: 학생 재실행 확인과 M1 준비 문서

사용자 요청: 학생 제공 이미지의 M0 결과 확인, 상태 문서/Git 확인, 큰 설치 없이 학교 환경과 M1 확인 사항 정리. AGENTS/PROJECT/STATUS/NEXT_ACTIONS 및 관련 환경/수업/결정/개발 기록을 읽고 이어서 수행.

첨부 이미지 codex-clipboard-8e9d4136-f2db-40ed-bfdb-e0e26fb26220.png에서 Windows PowerShell의 번들 Python 및 스크립트 절대 경로 실행, Ran 25 tests in 0.382s, OK와 프롬프트 복귀를 시각 확인했다. 화면에 종료 코드/실행 시각은 없어 추정하지 않았다. 이미지 수신/검토일은 2026-09-07. 이미지 자체를 저장소로 복사하지 않았고 테스트 성공 사실만 기록.

생성: docs/M1_PREPARATION.md (학교 문의문, 답변 항목/결정 영향, 분기, M1 단계별 증거, 짧은 behavior 학습 예). 갱신: STATUS.md/NEXT_ACTIONS.md/docs/ENVIRONMENT.md/docs/COURSE_REQUIREMENTS.md. 학교 문의는 전송하지 않음. 설계/버전 선정 변경이 없어 DECISIONS 기존 결정을 유지.

검증: 번들 git.exe -c safe.directory=<연결 루트> status --short --branch 및 remote 실행 모두 exit0. main/no commits, 신규 파일 untracked, remote 없음, .git 잠금 파일 없음. Python 읽기 검증에서 기존 m0_verification.txt의 코드/설정 18개 SHA256 모두 일치, 변경 문서5개 UTF-8 재읽기 통과. 명령 실행은 아래 PowerShell→번들 Python 표준라이브러리 검사로 수행했고 exit0 확인. 코드 변경이 없으므로 unittest는 이번 세션에서 다시 실행하지 않음(NOT_RUN); 학생 이미지의 PASS와 기존 자동 검증을 구분. CARLA/ROS2/OpenSCENARIO 실행 NOT_RUN. 설치/다운로드/시스템 변경/GitHub/커밋/push 없음.

다음 학생 행동 하나: M1_PREPARATION.md의 문의문을 수업에서 안내한 조교/교수님 채널에 보내기. 답변이 오면 다음 요청에서 전달.

## 2026-09-08T09:21:06.413366+09:00 프로젝트 경로 변경 확인

현재 루트: `C:\Users\thk06\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex`. 이전 상위 폴더 이름이 프로그래밍프로젝트-Codex로 변경됨. 이 경로를 명시한 터미널 실행과 문서 쓰기/재읽기로 접근을 확인했다. 세션의 기본 작업 경로는 여전히 이전 위치여서 명시적 workdir가 필요했다. 새 경로가 세션의 기존 쓰기 허용 목록에 반영되지 않아 이 문서 갱신 명령에 한정한 권한 승인을 사용했다. 앱의 기본 경로나 지속 권한 설정을 변경한 것은 아니다.

README/NEXT_ACTIONS/ENVIRONMENT의 현재 경로를 갱신했다. 과거 m0_environment.json/m0_verification.txt의 경로는 당시 증거로 유지. 기존 코드/설정 18개 해시 일치. 코드 변경 없음, 단위 테스트 및 CARLA 실행은 이번 작업에서 NOT_RUN.

검사 명령: Get-Location, Get-Content, git -c safe.directory=<현재 루트> status --short --branch; Python 표준라이브러리 SHA256/문서 재읽기 검사. Git main/no commits 확인. 현재 경로 수정 외 설치/코드/설정/커밋/push 변경 없음. 다음 학생 행동은 기존 학교 문의문 전달을 유지한다.

## 2026-09-10T18:18:13.423939+09:00: A 방향 및 조교 답변 문서 반영

사용자 승인: 기존 M0를 유지하며 직접 판단·제어, ROS2/OpenSCENARIO 통합, 반복 정량 평가 목표를 누락/과장 없이 문서에 반영. 코드/설치 작업은 범위 밖.
시작: AGENTS/PROJECT/STATUS/NEXT_ACTIONS 및 관련 문서/Git 읽기. main/no commits, 신규 파일 untracked. 이전 쓰기 허용 루트가 남아 명시적 새 workdir와 문서 갱신용 권한 승인을 사용.
수정 대상13개: README, AGENTS, PROJECT, ARCHITECTURE, STATUS, NEXT_ACTIONS, COURSE_REQUIREMENTS, M1_PREPARATION, ENVIRONMENT, TEST_PLAN, DECISIONS, SOURCES_AND_LICENSES, 본 로그. 과거 문의/결정/환경 자료는 역사 기록으로 보존하며 현재의 필수 여부 대기 안내를 갱신.
출처 구분: 사용자 전달 조교 답변/사용자 목표와 A 선택/과거 공식 자료 조사. Humble은 권장, 장비는 미확보, AI와 제출 상세는 미정. 원문 작성일을 몰라 면담 상대 날짜를 환산하지 않음.
검증: 정확한 문자열 위치 확인, 쓰기 전 동시 변경 검사, 문서 UTF-8 재읽기, 코드/설정/과거 증거 해시 비교. 기존 코드/설정18개 해시 일치. 테스트 재실행 NOT_RUN, 실제 CARLA/ROS2/OpenSCENARIO NOT_RUN. 설치/다운로드/commit/push 없음. 다음 행동은 설치 없는 A 호환성 조사 요청.

마감 검증 2026-09-10T18:18:13.911399+09:00: 문서13개 쓰기/재읽기 PASS. M0 코드/설정18개 해시 일치, 소스/스크립트/테스트/설정/과거 증거 변경 없음. 새 테스트 실행 없음.

## 2026-09-10T18:31:11.177759+09:00 설치 없는 호환성 조사

작업: 기존 문서/Git 상태를 읽고 공식 릴리스·태그·wheel 목록·의존성·ROS 플랫폼 자료 비교. 명령: Get-Content, git --no-optional-locks -c safe.directory=<현재 루트> status --short --branch, Get-ChildItem .git -Filter *.lock -Recurse, 번들 Python -X utf8 -B - 로 문서 쓰기/재읽기와 SHA256 비교. Git 조회 exit0, main/no commits/untracked, lock 출력 없음. 보고서 신규 및 상태/다음 행동/환경/출처/결정 갱신. 18개 코드/설정 해시 일치. 테스트 재실행 NOT_RUN, 실제 CARLA/ROS2/SR NOT_RUN, 설치/다운로드 실행 없음. 일부 웹 경로 접근 실패는 공식 태그 소스와 대체 공식 문서로 보완, 실패 페이지는 읽었다고 하지 않음. 새 루트가 세션 쓰기 목록 밖이므로 문서 갱신 명령 한정 권한 요청을 사용함.

## 2026-09-10T19:20:54.365739+09:00 집 데스크톱 검토

작업: 사용자 제공 집 데스크톱 사양과 공식 CARLA/ROS/SR/WSL 자료를 비교해 D1/D2/D3 선택안 기록. 명령: Get-Content, git --no-optional-locks -c safe.directory=<현재 루트> status --short --branch (exit0, main/no commits/untracked), Get-ChildItem .git -Filter *.lock -Recurse (출력없음), 번들 Python -X utf8 -B - 문서 쓰기/재읽기와18개 SHA256 대조. 저장 후 문자열 재읽기 PASS, 코드/설정 해시18개 일치. 실제 데스크톱에 접속/실측하지 않음. 테스트/설치/서버/통합 NOT_RUN. 새 루트 문서 쓰기만 한정 권한 요청; 기존 기록 보존.


## 2026-09-10: D1 최소 검증 및 D2 전환 계획
AGENTS/PROJECT/STATUS/NEXT_ACTIONS, 호환성/결정/개발 기록과 Git를 읽고 공식 WSL 위치/네트워크, CARLA 동기 실행, Humble/SR 자료 확인. Get-Content 및 git --no-optional-locks status --short --branch 조회 exit0, main/no commits/untracked, .git *.lock 출력 없음. 같은 대화의 실측값을 출처로 사용하며 이번 하드웨어 재측정은 하지 않음.
D1_VALIDATION_PLAN.md 신규 작성, STATUS/NEXT_ACTIONS 최신 안내 추가 및 과거 기록 보존, DECISIONS/본 로그 누적. 문서만 갱신하고 파일 내용 재읽기 및 변경 대상 외 SHA256 일치 검사를 수행하는 명령을 사용. 실제 결과는 도구 출력에 기록. 코드/설정 수정 없음. 단위테스트·CARLA·ROS2·SR NOT_RUN. 다운로드/설치/시스템 설정/프로젝트 복제/커밋/push 없음.


## 2026-09-10: D1 1차 설치 전 체크리스트 확인
필수 문서/계획/Git 재읽기 exit0(main/no commits/untracked, lock 없음). 22:45+09:00 CIM 디스크/선택 기능, 경로 존재, .wslconfig, TEMP 드라이브, TCP2000/2001 대기, VC++ 런타임을 읽기 조회(exit0). 번들 Python -B -c 버전 조회 exit0(3.12.14 x64). 공식 HEAD/릴리스 API/PyPI JSON으로 설치파일 크기 확인(exit0). Python3.10.11 설치파일도 HEAD 조사했지만 최종 진단 설치 후보에서 제외.
원격 ZIP 메타데이터 진단은 요청 범위 최대2MiB/ResponseHeadersRead로 제한했으나 HTTP206 대신200 수신, 본문 읽기 전 예외·연결해제(exit1). 미확정 해제 크기를 성공으로 표시하지 않고 후속 승인된 다운로드 후 목록 조회로 진단 계획 변경. D1 호환성 실패 아님.
체크리스트/메타데이터 JSON 신규 및 STATUS/NEXT_ACTIONS/계획/결정/본 로그 갱신. 설치/대용량 파일 저장/설정/재부팅/프로젝트 복제/커밋/push 없음. 문서 재읽기·JSON 파싱·src/scripts/tests/config SHA256 전후 비교 명령으로 검증. 단위테스트 및 실제 CARLA/ROS2/SR NOT_RUN.


## 2026-09-10 22:53~23:05: 승인된 D1 1A
AGENTS/PROJECT/STATUS/NEXT_ACTIONS/체크리스트와 Git/lock/디스크 읽기 후1A수행. curl 공식ZIP 다운로드 exit0(7,812,252,810bytes). Python zipfile32,841항목/18.066GiB/경로검사/예산PASS, SHA256기록·CRC해제 exit0. 격리venv/pip wheel해시검사/import exit0. Windows 서버PID10664 시작, 실제 초기Town10HD_Opt였고 API로Town02 전환. 최초/재검증은 삭제판정 exit1, snapshot/actor목록/get_actor 불일치 진단 exit0, 판정 수정 후최종140frame/이동·정지/삭제/복원 PASS exit0. 상세명령·시각·실패/최종JSON은 docs/D1_1A_RESULT.md. 원본 실패는 보존.
기존25 tests PASS(exit0), 진단 모듈 CARLA 미로딩 import PASS. 실행경로로 PID확인 후이번서버만 종료. 마감 C:27.23/D:136.00GiB. WSL/방화벽/드라이버/시스템설정/재부팅 변경 없음. 문서·새 진단코드·실제JSON증거 기록, 본체src/config 수정 없음.1A완료와M1/WSL/ROS2/SR미실행을 구분. 다음은1B승인 여부결정.

## 2026-09-11: Notion 상세 진행 기록 작성
사용자 요청에 따라 기존 과목 페이지의 기록 경계 안에 상세 문서 4개를 생성했다. 목표·수업 근거·설계·완료 기준, 기술 호환성·D1/D2·실측·설치 예산, 개발 연대기·실패 원인·1A 실제 결과, 후속 단계·전환 조건·Git/GitHub/Notion 역할을 정리했다. 근거는 프로젝트 Markdown과 1A JSON이며 실제 실행일 2026-09-10과 문서화 날짜를 구분했다.
상위 페이지 https://app.notion.com/p/3ce5985bbc7d81969642dac929cfc928 의 진행 현황/다음 할 일/개발 로그/결정만 부분 수정. 기존 9월 7일 기록·과목 속성·완료 후 정리 양식 보존. 하위 페이지 4개의 ID는 3d85985b-bc7d-812b-ab73-d3d07408f4ad, 3d85985b-bc7d-81df-a7d2-de2506e35eb0, 3d85985b-bc7d-8189-883e-ee64578a6bd1, 3d85985b-bc7d-8170-836d-f2a0833328a9.
검증: Notion create_pages/update_page 성공 응답 후 상위/하위 총 5페이지 fetch로 저장 내용·목차·부모 경로 확인. 파일명이 웹 주소로 자동 변환된 표시를 인라인 코드로 보정. PowerShell Get-Content 및 git status --short --branch exit0, main/no commits/untracked. 문서만 변경하므로 단위 테스트와 CARLA 재실행 NOT_RUN. 설치·다운로드·WSL·시스템 변경·GitHub 생성/commit/push 없음. 다음은 상세 문서 04 확인; 1B 미승인, D1 최종 확정 보류 유지.

## 2026-09-11 11:03: 1B 승인 전 재점검
CIM 첫 제한 환경 조회 접근 거부, 읽기 전용 제한 밖 재조회 exit0. C:21.790/D:135.763 GiB, WSL 관련 기능 비활성. 공식 API/HEAD 크기 확인 exit0. D1_1B_PREAPPROVAL.md에 변경·재부팅·스왑·D:40/C:6 예산 기록. C: 잔여 기준 미달로 보류. 1B 설치/1C 연결 단계 구분 정정. 문서만 변경; 설치·시스템 변경·테스트/CARLA 실행 없음. STATUS/NEXT_ACTIONS 갱신.


## 2026-09-11 11:12 +09:00 공간 확보 후 재확인
사용자 공간 확보 완료 알림 후 Get-PSDrive C,D 읽기 조회(exit0). C:65.337 GiB(70,154,866,688bytes), D:135.763 GiB(145,774,198,784bytes). 기존 1B 추가 예산 C:6/D:40 GiB 차감 시 C:59.337/D:95.763 GiB로 잔여 기준20/25 GiB 모두 통과. 이전 C: 공간 부족 보류 사유 해소. 실제 설치 크기 확정이나 설치 승인은 아님. WSL 기능은 이번에 재조회하지 않았으며 이전 비활성 기록과 구분. 설치·설정·삭제·이동·CARLA 실행 없음.


## 2026-09-11 11:14~11:17: 승인된 1B Windows 단계
공식 파일2개 다운로드/해시/Microsoft 서명 PASS, 사용자 .wslconfig D:스왑4GB 생성. 관리자 helper로 MSI exit0, VMP DISM exit3010(재부팅 필요), 기능 Enabled 및 WSL파일2.7.13.0 확인. 자동 재부팅 없음. Ubuntu는 이미지 준비만 완료, 사용자 재부팅 후 기존 승인 범위로 설치 계속. scripts/install_1b_windows.ps1 구문 PASS, JSON/설정/문서 재읽기. 상세 docs/D1_1B_RESULT.md, 관리자 결과 JSON 보존. C:64.258/D:135.184 GiB. 1C/ROS2/SR/방화벽/본체 코드 변경·테스트 실행 없음.


## 2026-09-11 재부팅 후: Ubuntu·Python·일반 계정 준비
실제 LastBootUpTime 11:20:50.5+09:00, VMP InstallState1(Enabled), WSL2.7.13.0/status exit0. 설치 전 배포판 없음(exit4294967295). WSL help가 옵션을 출력하면서 exit4294967295 반환, 한국어 표시 깨짐은 ASCII 옵션/등록 정보와 실제 결과로 보완.
Ubuntu 이미지 공식 SHA256 재일치, 대상 부재 확인 후 wsl --install --from-file D:\WSL\downloads\ubuntu-22.04.5-wsl-amd64.wsl --location D:\WSL\Ubuntu-22.04 --name Ubuntu-22.04 --version 2 --no-launch 실행 exit0. Lxss BasePath D:\WSL\Ubuntu-22.04, Version2 확인. Ubuntu22.04.5 x86_64, Python3.10.12.
apt-get update 목록47.7MB. apt-get --assume-no --no-install-recommends install python3-venv python3-pip에서 다운로드11.2MB/추가10.1MB, 신규6·필수 Python 의존성 갱신5·삭제0·138개 미갱신 확인. assume-no exit1은 의도된 중단. 예산 확인 후 -y로 같은 패키지 설치 exit0. 전체 업그레이드 없음. 최초 dpkg-query 미설치 패키지 exit1은 설치 전 상태이다.
python3 3.10.12/pip22.0.2/venv·ensurepip import PASS, dpkg --audit 출력 없음. D:\WSL\swap.vhdx 존재 및 Linux swapon SIZE4294967296bytes(4GiB) 활성. 동적 스왑 VHDX 파일 Length37,748,736bytes는 논리용량4GiB와 다르다. Ubuntu ext4.vhdx 측정 당시1,790,967,808bytes. C:63.705/D:133.481GiB(사용자 venv 생성 전).
사용자 선택 taeho 수신 후 adduser --disabled-password --gecos 빈값 및 기본 WSL 일반 그룹 adm,cdrom,sudo,dip,plugdev 추가. wsl --manage Ubuntu-22.04 --set-default-user taeho 성공. 실제 기본 whoami taeho. /home/taeho/.venvs/carla-project를 해당 계정으로 생성, Python3.10.12/pip22.0.2/pip check PASS(exit0), 소유권 taeho:taeho.
passwd taeho만 실행하는 로컬 대화형 창 PID25384를 열었다. 비밀번호 수집/로그/해시 조회 없음. 최초 상태 조회 L(잠김)로 아직 로컬 입력 대기, 후속 P 확인 전 전체 완료로 표시하지 않는다.
로컬 문서 기록 명령에서 따옴표 구문 오류(exit1)가 한 번 발생했고 해당 명령은 실행되지 않았다. here-string으로 수정하여 기록. 설치 실패와 구분한다.
1C/CARLA/ROS2/SR/방화벽·미러 네트워크/전체 프로젝트 복제 미실행. 본체 src/tests/config 수정 없음. 일반 계정 환경 검증은 수행했으며 프로젝트 unittest/CARLA는 NOT_RUN.


## 2026-09-11 1B 최종 완료
로컬 비밀번호 입력 후 passwd --status taeho가 P(설정됨)를 반환(exit0). 비밀번호 문자열이나 해시를 읽지 않았다. 이전 L 상태는 입력 대기 당시 기록. WSL2/Ubuntu22.04/Python3.10/사용자venv/pip/기본 일반 사용자/D:배포판과4GiB스왑 활성 검증 모두 완료. 마감 C:63.739/D:133.419GiB. 1B PASS,1C·ROS2·SR·CARLA 실행 NOT_RUN 및 방화벽 변경 없음. 본체 폐루프 완료나 D1 최종 확정으로 해석하지 않는다.

## 2026-09-12 GitHub 비공개 첫 업로드 준비
사용자 요청으로 Programming-Project 비공개 저장소 생성/첫 커밋 업로드 승인 확보. 필수 문서·Git·lock 읽기, main/no commits/remote 및 작성자 없음 확인. GitHub connector/gh 없음. Browser 스킬로 사용 가능한 브라우저 확인: Codex 브라우저만 있으며 github.com/new에서 로그인 화면. 로그인 정보를 추정하거나 비밀번호/토큰을 수집하지 않았다.
번들 Python -X utf8 -S scripts/run_tests.py:25개 PASS,0.219초. git ls-files --others --exclude-standard 기반 파일 크기 확인, 최대 약50KB. 대표 토큰/개인 키 패턴 rg -l 결과 없음(exit1은 일치 없음). README의 최신1A/1B 상태 보완, .gitignore MSI/WSL/VHD/VHDX 제외 추가. 문서/무시 규칙만 변경하고 기존 코드 보존. GitHub 생성·commit·push는 로그인 전 미실행, 자동 업로드 미설정. 사용자 로그인 후 기존 승인으로 계속.

## 2026-09-12 발표용 자료 확보·기록 방침

사용자 제안에 따라 문서 방침 반영. 필수 문서/ARCHITECTURE/TEST_PLAN/types.py/behavior.py 및1A JSON 항목을 읽고 현재 자료형/순수 판단 함수/본체 adapter/Controller와1A 진단 경계를 확인. 시작 Git main...origin/main, 미커밋 변경·lock 출력 없음.
PRESENTATION_EVIDENCE_PLAN.md 신규: 우선순위, 단계별 자료 확보, 설계/구현/검증 표기, 실제 렌더링 촬영, run_id/frame 기반 영상·로그 연결, 정량 그래프/결측/실패 보존, GUI 후순위, 저장 위치/대용량 원본 분리. AGENTS/PROJECT/ARCHITECTURE/TEST_PLAN/STATUS/NEXT_ACTIONS/DECISIONS 연결. 기능 코드/설정 변경 없음. 1C는 사용자 요청으로 보류. 문서 diff·공백 검사와 참조 파일 존재로 검증; unittest·CARLA·새 시각자료 제작 NOT_RUN. GitHub/Notion 갱신·commit/push 없음.

## 2026-09-12 1C 승인·실행 완료

WSL venv carla0.9.16 설치 exit0. Windows/WSL API 조회 성공, 방화벽 변경 없음. 신규 carla_wsl_probe.py로 Town02 차량 및 RGB320×180,300tick 반복3회 PASS. 초기1회 설정 문자열 비교 FAIL: None 시간 간격의 비정상 문자열 관측, 실제 속성 비교로 수정 후 재검증. 실패 원본 유지. 50tick 의도적 KeyboardInterrupt 정리 PASS, 자신의 서버 재시작 후300tick PASS. 서버 종료. PNG16장과 원본/통합 JSON 확보. 상세 D1_1C_RESULT.md. unittest 직접 호출 src경로 오류3개/exit1 후 기존 scripts/run_tests.py25개 PASS/exit0. 기존 문서 변경 보존, GitHub/Notion 업로드 없음. M1/ROS2/SR 미실행.

## 2026-09-12 GitHub 첫 코드 업로드 완료
브라우저에서 thk0631/Programming-Project의 Private 표시와 사용자 초기 커밋27688627e0124ef295caa313d434482a81e1ec61(README만)을 확인했다. 저장소를 중복 생성하지 않았다. 기존 Git Credential Manager 인증으로 fetch exit0. 원격 초기 커밋에서 작성자 thk0631 및136639603+thk0631@users.noreply.github.com 확인, 이 저장소 로컬 설정만 적용.
원격 초기 커밋을 부모로 main을 연결하고 read-tree로 index만 초기화해 로컬 파일 보존. README의 원격 과목 설명도 보존. 명시한 프로젝트 파일54개 stage, git diff --cached --check PASS. 첫 코드 커밋7ee5301 생성 및 push -u origin main exit0. 강제 push/이력 삭제/전역 작성자 변경 없음. LF/CRLF 경고는 Git 줄바꿈 안내이며 실패 아님. 후속 문서 커밋으로 업로드 완료 상태를 갱신한다. 1C/CARLA/WSL/ROS2/SR 실행 및 설정 변경 없음. 지속 자동 업로드는 미설정.
