# 노트북 인계 — 커밋/push 전 검토 (2026-09-13)

## 게시 완료 후속

사용자16개 승인 후 ca5518f 생성·push exit0. 사전 원격 HEAD f1c04a3 일치 확인. 이전 helper 오류는 허용된 실행 환경에서 해소됐고 설치/설정 변경 없음. 아래는 승인 전 검토 기록이다. 다음은 노트북 기존 변경을 보존하면서 최신 main을 받아 실제 Python/작은 테스트를 확인하는 일이다. 완료 기록 후속 커밋 역시 승인된 파일에만 한정한다.

## 현재 상태와 권한

M0 완료 / 1A PASS / 1B PASS / 1C PASS / M1 직접 경로 추종 미착수.
9/16까지 데스크톱을 사용할 수 없어 노트북에서 이어가기로 결정했다. 이번 작업은 인계 준비만이며 새로운 기능/설치/시뮬레이션을 시작하지 않았다. **stage·commit·push는 실행하지 않았고 사용자 확인 대기**다.

- branch: main
- remote: origin → https://github.com/thk0631/Programming-Project.git
- HEAD: f1c04a3d41a29e921aa58fe8ad0b6f8b8009a835
- 로컬 origin/main도 같은 값. 원격 최신값을 뜻하지는 않는다.
- git ls-remote origin refs/heads/main: exit128, git-remote-https helper 부재. GitHub 현재 HEAD는 미확인이며 push 전에 읽기 확인 필요. 강제 push 금지.
- 시작 시 수정8개/미추적5개, staged 없음. .git 루트 *.lock 발견 없음. 최종 후보 수정10개/신규6개.

## 포함할 변경 목록 (명시적으로 이 16개만 검토)

| 종류 | 파일 | 변경 이유 |
|---|---|---|
| 수정 | .gitignore | 전체1C 프레임 집계 JSON을 로컬 보존·Git 제외 |
| 수정 | AGENTS.md | 이미 요청한 발표용 증거 확보 규칙 |
| 수정 | ARCHITECTURE.md | 진단 검증과 미구현 본체 구분 |
| 수정 | PROJECT.md | M0/1A/1B/1C 결과, 노트북 인계 상태 |
| 수정 | README.md | 오래된1C 미실행 정정, 작은 결과/인계 링크 |
| 수정 | STATUS.md | 최신 완료 상태와 게시 대기, 과거 이력 보존 |
| 수정 | NEXT_ACTIONS.md | 장비 선택 대기에서 커밋/push 검토 대기로 갱신 |
| 수정 | docs/DECISIONS.md | 1C 후 D1 우선 유지 및 발표 기록 결정 |
| 수정 | docs/DEVELOPMENT_LOG.md | 1C/Notion/인계 작업 누적 |
| 수정 | docs/TEST_PLAN.md | 기존 발표용 증거 기록 방침 연결 |
| 신규 | scripts/carla_wsl_probe.py | 이미 실행한1C 진단 코드, 새 M1 기능 아님 |
| 신규 | docs/D1_1C_RESULT.md | 실제 결과·실패·한계·실행 조건 |
| 신규 | docs/D1_1C_SUMMARY.json | 6회 결과/설정/표본 수/원본 SHA256, 전체 샘플 제외 |
| 신규 | docs/PRESENTATION_EVIDENCE_PLAN.md | 단계별 화면/로그/수치 보존 방침 |
| 신규 | docs/HANDOFF_2026-09-13.md | Notion 링크와 이전 인계 판단 기록 |
| 신규 | docs/GIT_HANDOFF_REVIEW.md | 이 검토 문서 |

이 변경은 현재 로컬 HEAD에 들어 있지 않다. 본 세션에서 GitHub로 게시하지 않았다. 외부에서 같은 내용을 게시했는지까지 원격 확인한 것은 아니다. M0 본체 src/tests는 변경하지 않았다.

## 제외하고 로컬에 보존할 것

- docs/D1_1C_EVIDENCE.json: 820,770bytes 전체 프레임 집계, 삭제하지 않고 .gitignore로 제외. 작은 요약만 게시 후보.
- results/1c-20260912: 원본 JSON6개/PNG16개, 총2,435,162bytes. Git 제외 유지, 이번 전송 없음. 원본이 노트북에 필요하면 별도 인계 승인 후 전송·해시 확인.
- CARLA 설치 디렉터리/ZIP/실행파일, WSL 이미지/VHDX/스왑, venv, 대용량 영상·원본 데이터, 수업 원본.
- 토큰/비밀번호/개인키/.env. 검사 결과는 아래 범위 내 결과이며 비밀정보 부재를 절대 보증하지 않는다.

현재 새 원본 자료를 과거 커밋에 넣거나 과거 이력을 다시 쓰지 않았다. 기존1A의 이미 커밋된 작은 JSON 증거는 보존한다.

## 검증

- 6회 원본 JSON SHA256이 기존 집계 기록과 모두 일치한 뒤 요약 생성. 초기 FAIL/EXPECTED_INTERRUPT/PASS 구분 유지.
- python -X utf8 -S scripts/run_tests.py: 25개 PASS,0.228초,exit0. CARLA/ROS2 없이 기존 핵심 테스트 재검증.
- 후보 파일의 대표 토큰/개인키/인용된 비밀번호 할당 패턴을 검사. 내용 노출 없이 파일·행만 보고하도록 검사하며 발견 없음.
- git diff --check 및 제외 규칙 확인. LF/CRLF 경고는 Git 줄바꿈 안내이며 코드 실패와 구분한다.
- 새로운 CARLA/WSL 실행·설치·시스템 설정 변경 없음.

## 승인 후와 노트북 재개

사용자가 목록을 확인한 뒤 커밋/push를 승인하면, 먼저 원격 조회 도구 문제를 해결하고 원격 변경을 확인한다. 후보16개만 명시적으로 stage하고 staged diff/비밀정보/크기를 재확인한 뒤 커밋한다. 게시한 원격 커밋과 로컬 커밋이 일치하는지 확인하기 전에는 인계 완료라고 보고하지 않는다.

노트북에서는 기존 폴더·미커밋 변경을 먼저 확인한다. 확인된 커밋을 받아 필수 문서와 이 문서를 읽고 실제 Python 실행기로 scripts/run_tests.py부터 검증한다. 데스크톱 절대 경로/WSL 주소/가상환경을 그대로 사용하지 않는다. Git은 소스와 문서 인계이며 CARLA/WSL 실행환경 전체 이동이 아니다. M1 구현·추가 설치는 별도 후속 작업이다.
