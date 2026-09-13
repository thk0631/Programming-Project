# 최신 상태 — 2026-09-13 노트북 인계 게시 완료

사용자가 승인한16개 파일만 ca5518f 커밋으로 생성하고 origin/main push exit0. 사전 원격 main은 f1c04a3으로 로컬과 일치했다. 앞선 HTTPS helper 오류는 허용된 실행 환경에서 조회하여 해소했으며 설치/설정 변경 없음. M0 완료 / 1A PASS / 1B PASS / 1C PASS / M1 직접 경로 추종 미착수 유지.9/16까지 노트북 작업 예정. 다음은 노트북에서 최신 main과 필수 문서를 확인하고 실제 Python으로 작은 테스트부터 검증하는 일이다. 전체 프레임/PNG·CARLA/WSL은 Git 제외·데스크톱 로컬 보존. 이 완료 기록도 승인된 파일 안에서 후속 커밋으로 게시한다.

# 과거 상태 — 2026-09-13 노트북 인계 준비·커밋/push 확인 대기

**M0 완료 / 1A PASS / 1B PASS / 1C PASS / M1 직접 경로 추종 미착수.** 사용자는9/16까지 데스크톱을 사용할 수 없어 노트북에서 이어가기로 결정했다. 현재는 Git 인계 정리만 승인, 새 M1 기능/설치 없음. README의 오래된1C 미실행 표기를 수정했다. 전체1C 프레임 JSON과 results 원본은 로컬 보존·Git 제외, 작은 D1_1C_SUMMARY.json으로 결과/설정/원본 해시를 인계한다. 상세 docs/GIT_HANDOFF_REVIEW.md. stage/commit/push 미실행, 사용자 검토 대기. 원격 조회 exit128(HTTPS helper 부재), 현재 원격 HEAD 미확인.

# 과거 상태 — 2026-09-13 Notion 정리·장비 이동 결정 대기

Notion 과목 아래 진행 총정리05/장비 이동 판단06 작성 및 재조회, 허브와 과거02~04 후속 링크 갱신. 상세 docs/HANDOFF_2026-09-13.md. M0/1A/1B/1C 완료 유지, M1 미착수. 다음 작업 중심(데스크톱 실제 M1 vs 노트북 문서/Python) 사용자 선택 대기. 1C/발표 방침은 아직 미커밋, results 원본22개 약2.32MiB는 별도 인계 대상. 오늘 원격 Git 조회는 HTTPS helper 부재로 실패하여 최신 원격 상태 미확인. 새 개발/시뮬레이션/설치/설정 변경/commit/push 없음.

# 과거 상태 — 2026-09-12 1C 최소 연결 시험 PASS

사용자 승인으로 WSL Python carla0.9.16 설치 및 Windows↔WSL 실제 제어·카메라 시험 완료. 300tick×3회, 의도적50tick 중단 정리, 서버 재시작 후300tick PASS. 초기 설정 문자열 비교 FAIL1회는 보존하고 실제 설정 속성 비교로 수정·재검증했다. 기존 단위 테스트25개 PASS. RGB 이미지16장/프레임 로그 확보, GUI 영상은 미확보. 서버 종료, 방화벽/시스템 설정 변경 없음. D1 우선 유지·최종 확정 보류, M1/ROS2/SR 미실행. 상세 docs/D1_1C_RESULT.md 및 D1_1C_EVIDENCE.json. 이번 변경은 로컬이며 commit/push 없음. 아래는 과거 기록이다.

# 과거 상태 — 2026-09-12 발표용 시각자료 기록 방침 반영

사용자 제안에 따라 docs/PRESENTATION_EVIDENCE_PLAN.md에 우선순위·M0~M5 확보 시점·렌더링 촬영·영상/로그 연결·실패/결측 보존·설계/구현/검증 구분을 기록했다. 기존 AGENTS/PROJECT/ARCHITECTURE/TEST_PLAN에 연결. 현재1C는 논의·실행 보류, M0/1A/1B 완료 유지. 이번은 문서 변경이며 도식/영상/GUI/그래프 제작·CARLA 실행·설치·설정 변경 없음. 현재 발표용 주행 영상 확보 증거 없음. 이번 변경은 로컬이며 commit/push하지 않았다.

# 최신 상태 — 2026-09-12 GitHub 첫 코드 업로드 완료

비공개 저장소 https://github.com/thk0631/Programming-Project 에 코드·설정·진행 기록·실제 검증 증거54개 파일을 업로드했다. 사용자가 만든 초기 커밋2768862를 보존하고 첫 코드 커밋7ee5301을 추가, git push exit0. origin/main 추적 설정 완료. 작성자는 기존 원격 커밋의 thk0631 및 GitHub noreply 이메일을 확인해 이 저장소에만 설정했다. 전역 작성자 변경 없음. 업로드 전25개 테스트 PASS, 설치 파일·수업 원본 제외 확인. 현재 M0/1A/1B 완료·1C 미실행은 유지. 자동/지속 업로드는 설정하지 않았으며 후속 작업의 로컬 변경은 별도 커밋과 push가 필요하다.

# 과거 기록 — 2026-09-12 GitHub 첫 업로드 준비

사용자가 비공개 저장소 생성 및 현재 프로젝트 첫 커밋 업로드를 승인했다. 요청 이름 Programming Project는 GitHub 저장소명 Programming-Project로 정규화할 계획. 계정 로그인 대기이며 저장소 생성·커밋·push는 아직 하지 않았다. 로컬 작성자 정보와 remote 없음. 업로드 전 단위 테스트25개 PASS(0.219초), 토큰/개인 키 대표 패턴 검사 발견 없음(완전한 비밀 정보 부재 보증은 아님). README에 1A/1B 결과를 반영하고 MSI/WSL/VHD 제외 규칙 보강. GitHub 로그인 후 계정·저장소 중복 여부를 확인해 이어간다. 지속 자동 업로드는 설정하지 않았다.

# 최신 상태 — 2026-09-11 1B 완료

재부팅 후 Ubuntu22.04.5 x86_64를 D:\WSL\Ubuntu-22.04에 WSL2로 설치(exit0). WSL2.7.13/VMP활성, D:4GiB스왑 실제 활성, 기본 일반 사용자 taeho(UID1000) 및 로컬 비밀번호 설정 상태P 확인. 비밀번호 수집 없음. /home/taeho/.venvs/carla-project의 Python3.10.12/pip22.0.2/pip check PASS, 사용자 소유권 확인. 마감 C:63.739/D:133.419GiB. 1B 완료,1C 미승인·미실행. ROS2/SR/방화벽 변경 없음. D1 최종 확정 보류. 상세 docs/D1_1B_RESULT.md. 아래는 과거 기록이다.

# 최신 상태 — 2026-09-11 1B 재부팅 대기

1B 승인에 따라 WSL2.7.13 설치 exit0, VirtualMachinePlatform 활성화 exit3010(재부팅 필요). D: 스왑4GB 설정 저장, 실제 적용은 WSL 실행 후 검증 예정. Ubuntu22.04.5 이미지는 D: 다운로드·공식 SHA256 검증 완료, 배포판 설치는 아직 미실행. 사용자 직접 재부팅 후 기존 승인 범위로 계속한다. 1B 전체 완료 아님. 마감 C:64.258/D:135.184 GiB. 상세 docs/D1_1B_RESULT.md 및 D1_1B_WINDOWS_RESULT.json. 1C/ROS2/SR/방화벽 변경 없음, D1 최종 확정 보류.

# 최신 상태 — 2026-09-11 11:12 공간 기준 통과

C:65.337/D:135.763 GiB 재측정. 1B 예산 차감 후59.337/95.763 GiB로 잔여 기준 모두 통과. 공간 부족 보류 사유 해소, 1B 설치 승인은 대기. 사용자 공간 확보 알림을 설치 승인으로 해석하지 않음. 상세 docs/D1_1B_PREAPPROVAL.md 후속 기록 참조. 설치/시스템 변경 없음.

# 최신 상태 — 2026-09-11 1B 승인 전 재점검

[1B 변경 항목과 공간 예산](docs/D1_1B_PREAPPROVAL.md) 작성. C:21.790/D:135.763 GiB 실측. 추가 예산 C:6/D:40 GiB 적용 시 C:15.790으로 기존20 GiB 잔여 기준 미달 → 설치 보류. C: 최소26 GiB 필요(현재 약4.210 GiB 부족). WSL 기능 비활성, 배포판 위치/.wslconfig 없음. 1B는 환경 설치, 연결 시험은1C로 구분. 설치/설정 변경 없음, D1 최종 확정 보류.
# 최신 기록 — 2026-09-11 Notion 상세 문서화 완료

기존 Notion 「내 대시보드 / 대학생활 / 수강과목 / 프로그래밍프로젝트」 아래 상세 문서 4개(목표·설계, 호환성·실측·공간 예산, 개발 연대기·1A 실패/최종 결과, 다음 단계·D2 전환·GitHub 기록 운영)를 작성했다. 과목 페이지의 진행 현황·다음 할 일·개발 로그도 갱신하고 2026-09-07 기록과 과목 속성은 보존했다.

[Notion 진행 기록](https://app.notion.com/p/3ce5985bbc7d81969642dac929cfc928)

실행 근거는 2026-09-10 기록이며 이번에 하드웨어를 재측정하거나 CARLA를 재실행한 것은 아니다. 1A PASS와 두 차례 삭제 판정 FAIL, 미실행 WSL/ROS2/SR를 구분했다. D1은 우선 선호이며 최종 확정 아님. 1B 설치·재부팅·시스템 변경은 미승인 상태를 유지한다. GitHub 생성/commit/push 없음.

# 최신 상태 — 2026-09-10 23:04 D1 1A 완료

사용자 승인한1A만 수행:공식 CARLA0.9.16 ZIP 다운로드/해제, D:격리 Python3.12.14+carla0.9.16, Windows 내부 실제 연결·차량 가속/정지·정리·설정 복원 PASS. docs/D1_1A_RESULT.md 및 JSON 증거 참조. ZIP7.276GiB, 해제18.066GiB, 마감 C:27.23/D:136.00GiB 여유. 시험 서버 종료.
초기2회 삭제 판정 FAIL 보존. snapshot/차량목록과 get_actor 조회 차이를 실측해 판정 수정 후 최종exit0. 실제 Town02에서140개 연속frame, 이동0.501m, 최종0m/s. 이는 사전 정의 제어명령 연결 진단이며 M1 직접 경로추종 완료 아님. M0 단위테스트25개PASS/exit0. WSL/ROS2/SR 및1B/1C NOT_RUN, 미승인. D1최종 확정 아님. 아래 과거 NOT_RUN 표기는 이1A 실측 결과와 구분.

# 최신 상태 — 2026-09-10 D1 1차 설치 전 점검

D1 우선 후보 유지, 최종 확정/설치 승인 없음. docs/D1_PREFLIGHT_CHECKLIST.md와 D1_PREFLIGHT_METADATA.json에 설치 목록·공식 크기·변경 범위·미확정 항목 기록. 재조회 C:27.28 GiB/D:161.45 GiB, VirtualMachinePlatform/WSL 선택 기능 비활성, 기본 포트 대기0. WSL MSI/Ubuntu/양쪽 client 포함 확인 다운로드7.889 GiB(추가 apt/OS 전송 별도). D:1차90 GiB/C:6 GiB 예산 제안 및 D:스왑4GB 제안; 실제 설치 크기 상한 보장 아님.
CARLA ZIP Range 조회가200으로 반환되어 헤더에서 중단(exit1). 해제 크기는 승인 후 ZIP 목록으로 확인할 미확정 항목. 설치/설정 변경/프로젝트 복제 없음. 코드와 테스트 변경 없음, CARLA/ROS2/SR/단위테스트 NOT_RUN. 다음 행동은 체크리스트 검토 후 1A 착수 승인 여부 결정. 아래 과거 계획의 여유 수치/다음 행동은 이 항목으로 갱신.

# 최신 상태 — 2026-09-10 D1 우선 검증 계획

M0 완료 유지, M1 실제 실행 미착수. 같은 대화에서 집 데스크톱 사양과 디스크/드라이버/WSL 미설치를 실측 확인했다. C:28.37 GiB, D:166.27 GiB 여유는 그 시점 값이다. 사용자는 D1을 우선 선호하되 최종 확정하지 않고 중대한 Windows↔WSL CARLA 문제 확인 시 D2 전환 검토를 요청했다.
설치 위치·최소 연결/제어/반복 검증·D2 전환 조건을 docs/D1_VALIDATION_PLAN.md에 기록. 설치/설정 변경 승인 없음. 이번 변경은 문서만이며 단위 테스트/CARLA/ROS2/SR는 NOT_RUN. 다음은 1차 설치 범위와 실제 용량을 확인하는 승인 전 체크리스트 작성.
아래는 보존한 과거 기록이며 '장비 실측/선호 대기'는 이 최신 항목으로 갱신한다.

# 현재 상태

계획 갱신 2026-09-10T18:18:13.423939+09:00: M0 완료 유지, M1 호환 후보 조사 완료, 실행 장비/조합 선정 대기. A 방향과 조교 답변을 문서에 반영했다. 기존 단위 테스트 증거를 보존하고 실제 주행·ROS2·OpenSCENARIO는 NOT_RUN이다.

마지막 코드 검증: 2026-09-06 23:57:53~23:57:56 +09:00. 문서 포함 마감 검사: 2026-09-07 00:00:26 +09:00.

후속 확인: 2026-09-07. 학생 제공 PowerShell 화면에서 `Ran 25 tests in 0.382s`, `OK`와 프롬프트 복귀를 확인. 화면에 종료 코드와 실행 시각은 표시되지 않아 별도로 추정하지 않았다. M1 준비 사항 정리 완료, 실제 구현/설치는 미착수.

**M0 완료: 로컬 파일 생성, 환경 점검, 순수 Python 테스트 PASS. M1~M5 미착수.**

## 완료

- 연결된 빈 로컬 Codex 폴더를 루트로 사용. 기존 프로젝트/저장소/미커밋 변경은 시작 시 없었음. 타 작업자 파일/lock 흔적은 확인 범위 내 없었음. 동시 실행 작업 전체를 조사한 것은 아님.
- 요청 문서·코드·JSON·scripts·tests·results 구조 생성. 기존 코드 삭제나 덮어쓰기 없음.
- 자기 상태/관측/경로/목표/명령 자료형, 제약을 결합하는 작은 behavior 함수, 수치 지표, 설정 검증, adapter 명시적 미구현 처리.
- 수업 PDF31쪽 텍스트 및 관련 페이지 시각 확인. PPTX 원본은 발견 못함. 필수 도구와 예제, 일정 눈금과 발표 설명을 구분해 기록.
- Windows/CPU/RAM/GPU/디스크 조회. 일반 PATH와 Codex 번들 Python/Git를 구분. 설치 조합은 미선정.
- 로컬 Git main 초기화. 커밋 없음, 신규 파일은 untracked(아직 이력에 넣지 않은 파일). remote 없음. 작성자/전역 설정/push 없음.
- .gitignore의 원본 수업자료·비밀 파일·대용량 결과/실행 파일 제외 확인.

## 검증 증거

실행기 Python3.12.14: `C:\Users\thk06\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`

| 실행 | 결과 |
|---|---|
| -X utf8 -S scripts/run_tests.py | PASS: 25 tests, failures0/errors0/skipped0, exit0 |
| 같은 테스트 실행기를 프로젝트 밖에서 절대 경로로 호출 | PASS: 25 tests, 0.559 s, exit0 |
| -X utf8 scripts/doctor.py | PASS: root_read_write=true, exit0; CARLA 적합 판정은 아님 |
| -X utf8 scripts/check_config.py --draft | PASS: 초안 구조 유효, exit0 |
| -X utf8 scripts/check_config.py | EXPECTED_BLOCK: 미설정 지도/경로/spawn/검증 표시 및 신호/앞 차량 설정, exit2 |
| Git status/check-ignore/remote | PASS: main/no commits, 무시 규칙 적용, 원격 없음 |
| 실제 CARLA/ROS2/OpenSCENARIO 통합 | NOT_RUN |
| 학생 본인 PowerShell 재실행 (2026-09-07 이미지 확인) | PASS: 25 tests, 0.382 s, OK; 종료 코드 미표시 |

정확한 명령·작업 경로·출력·종료 코드·검증한 코드/설정 SHA256는 `docs/m0_verification.txt`에 저장했다. `docs/m0_environment.json`은 그 시점 환경 스냅샷이며 이후 문서 추가분은 당시 Git 목록에 없을 수 있다. 현재 코드 식별은 커밋 대신 이 해시 목록을 사용한다.

## 미완료/제약

CARLA 서버 설치 위치/실행 적합성, 검증 지도/경로/좌표, controller/Safety Guard 실행부, logger/evaluator, ROS2, OpenSCENARIO 실제 실행 전부 미완료. results에는 README만 있고 실제/가짜 주행 결과가 없다.
GPU 명칭8GB와 CIM 메모리 약2GiB 불일치, 초기/후속 디스크 여유 변화 원인은 미확정. 일반 PATH의 Python/Git 부재는 번들로 M0를 진행했으므로 M0 차단이 아니다. 큰 설치/시스템 변경을 하지 않았다.

## 요구사항 확인 상태

사용자 전달 조교 답변 수신 및 직접 구현 목표 확인 완료. 기본 추진 방향 A: CARLA + Python 직접 구현 + ROS2 + OpenSCENARIO. 목표와 스택 방향을 선택한 것이며 호환 버전·OS·설치 방식이나 실제 통합 성공을 확정한 것은 아니다.
초기 Ground Truth 판단·제어 검증은 긍정 답변, Humble은 권장이다. CARLA 서버/클라이언트/Python 조합, ROS2 연결 방식, ScenarioRunner/OpenSCENARIO 지원 조합, OS/설치 방식, 실행 장비, 최종 센서 인식 및 Ground Truth 사용 범위, 실제 제출 날짜·평가 세부 사항·AI 사용/공개 규정은 미정이다. 수치 합격 기준도 미정이다. 이전 학교 문의 전송과 학생 테스트 재실행은 완료된 과제다. 설치 없는 A 호환 후보 조사는 완료했다. 다음은 실행 장비 정보를 확보한 뒤 조합/OS를 선정하는 일이다.

## 2026-09-07T00:32:15.711296+09:00 후속 마감 검사

코드/설정18개 해시 일치, 변경 문서5개 재읽기 통과. Git main/no commits, remote/lock 없음. 문서만 변경하여 이번 세션 unittest 재실행은 NOT_RUN. 학생 이미지 PASS는 위에 별도 기록.

## 2026-09-08T09:21:06.413366+09:00 프로젝트 경로 변경 확인

현재 루트: `C:\Users\thk06\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex`. 이전 상위 폴더 이름이 프로그래밍프로젝트-Codex로 변경됨. 이 경로를 명시한 터미널 실행과 문서 쓰기/재읽기로 접근을 확인했다. 세션의 기본 작업 경로는 여전히 이전 위치여서 명시적 workdir가 필요했다. 새 경로가 세션의 기존 쓰기 허용 목록에 반영되지 않아 이 문서 갱신 명령에 한정한 권한 승인을 사용했다. 앱의 기본 경로나 지속 권한 설정을 변경한 것은 아니다.

README/NEXT_ACTIONS/ENVIRONMENT의 현재 경로를 갱신했다. 과거 m0_environment.json/m0_verification.txt의 경로는 당시 증거로 유지. 기존 코드/설정 18개 해시 일치. 코드 변경 없음, 단위 테스트 및 CARLA 실행은 이번 작업에서 NOT_RUN.

마감 검증 2026-09-10T18:18:13.911399+09:00: 문서13개 쓰기/재읽기 PASS. M0 코드/설정18개 해시 일치, 소스/스크립트/테스트/설정/과거 증거 변경 없음. 새 테스트 실행 없음.

## 2026-09-10T18:31:11.177759+09:00 호환 후보 조사

공식 출처 비교를 docs/COMPATIBILITY_RESEARCH.md에 저장. 0.9.16/Python3.10/Humble/SRv0.9.16/XML1.0을 우선 검증 후보로 제안했으며 채택하지 않았다. native ROS2와 자체 통신 계층, 이전0.9.15의 제약을 분리했다. 코드/설정18개 기존 해시 일치. Git main/no commits, 신규 파일 untracked, 확인 범위 lock 없음. 단위 테스트 재실행 및 CARLA/ROS2/SR 실행 NOT_RUN. 설치 없음.

## 2026-09-10T19:20:54.365739+09:00 집 데스크톱 검토

M0 완료 유지. 집 데스크톱 제공 사양 기반 실행 환경 선택안 작성 완료, 실측/채택 대기. 현재 다음 행동은 해당 데스크톱에서 프로젝트 폴더를 연결해 읽기 전용 점검 요청. 학교 장비 문의는 선행 조건 아님. D1 Windows+WSL2, D2 Ubuntu 단일환경 비교 및 기존 A1 버전/통신계층 제안 유지. 코드/설정18개 해시 일치, 문서만 갱신, 테스트/통합실행 NOT_RUN.
