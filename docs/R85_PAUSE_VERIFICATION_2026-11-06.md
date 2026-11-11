# R85 개발 중단·인계 문서 확인 — 2026-11-06

**PAUSED / R85_C06_IMPLEMENTED_GATE2_BLOCKED_ACTUAL_NOT_RUN**. 문서·파일 무결성 대조이며 새로운 기능검사/실제 PASS가 아니다.

## 첨부와 로컬 대조

- 스냅샷 출처 `C:/Users/USER/Downloads/R85_PROJECT_RESUME_SNAPSHOT_2026-11-06.md` → [프로젝트 사본](PROJECT_RESUME_2026-11-06.md), bytes 동일. SHA-256 `1c9ad4b48b179e7e2f2c0a3cb7afee67b32675941e51feb1a6c14fb353371b5a`.
- 중단 지시 `C:/Users/USER/Downloads/CODEX_R85_PAUSE_AND_HANDOFF_2026-11-06.md`, SHA-256 `0915052b06a2bf7493f52a0be43951f31be8c90b67acf9ce74aa18035fe9b859`.
- [c06 README](../results/analysis/2026-10-12-m4-system-integration/resume-85/continuation-06/README.md)·assessment·resource-budget·turn-near-volume·mount-proposals-high·route-pitch-sensitivity·manifest·preservation·diff와 대조했다. 주요 수치와 판정 불일치 없음.
- c06 운영319파일 현재 SHA 전부 일치. 4파일 변경/고유82 PASS/최초오류3/실제0/2는 c06 과거 결과이며 이번에 재실행하지 않았다.
- 원본 REVIEW.zip SHA-256 `e5fbeb6754fd076038edf9e49086a39c33a94713c9315a22eb3cd515c9a121af`. 이번 읽기 전용 확인에서 CRC 및407멤버 SHA-256 전수 일치. ZIP 재생성0.
- 직선20km/h 필요11.328549m와 회전2m/s 필요3.0125m의 구분은 c06 README에도 존재한다. 스냅샷의 강조는 과거 판정 수정이 아니다.
- 현높이3.2m/회전0m결손 유지. 높이3.7m는9위치 합성 후보, 미승인·미적용. Gate0 PARTIAL/Gate1 대역한정PASS/Gate2 FAIL/Gate3·4 NOT_RUN, tick원인UNKNOWN/actualAbort NOT_VERIFIED 유지.
- 최근 results/m4 항목은 c02 `m4sr-live3-b350938b39074e1b9993b04701de7d69` 및 checks/server/authority 관련 기록이었다. mtime만으로 실행 성공을 판정하지 않았다.

## 보존 확인

- Git branch `main`, HEAD `e905c75dc44f44325c549273e84308286c946217` 전후 동일. index SHA-256 `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9` 전후 동일. GIT_OPTIONAL_LOCKS=0의 읽기 전용 조회만 사용.
- 기존 미커밋 항목과 상태 유지. 새로 추가한 문서는 스냅샷 및 이 확인서2개. git add/commit/push/pull/checkout/reset/stash/clean0.
- src/scripts/tests/config/experiments **531파일 집합·bytes/hash 동일**(rg 인벤토리, 기존 ignore된 캐시 제외). fingerprint `d04c8363fcc9165b2d3da2d9c9ccda19c71257c308bb339d44ac536a8ac966c3`.
- c06 **407파일 해시 동일**, 원본 폴더 쓰기0. fingerprint `198f2ffeca1a0e648cb0d351178399edc47aa1ce3dbf7c99c92a327291102fca`.
- V1 SHA-256 `fc18118726a656bd3100cb5d3694be8b72ca5ba8fceceba1870f64bc0a0fde94` 동일. V2 등 과거 본문은 아래처럼 전체bytes보존.
- results/m4 직하 이름·크기·mtime 전후 동일. 대용량 actual raw 전체를 다시 해시·재수집하지 않았다. 이번 쓰기 대상은 아래 문서에 한정한다.
- 첨부 원문은 그대로 복사했다. 새 재개 앵커의 모든 링크는 파일 생성 완료 후 실제 경로와 대조한다.

| 문서 | 이전 SHA-256 | 기존 본문 보존 |
|---|---|---|
| `CHATGPT_HANDOFF_V2.md` | `3a35a1eecde257c51559fc77a9606367b048d83aa4c5da3f7ff703e9f557590f` | 뒷부분 bytes 유지, 새 구획 앞에 추가 |
| `STATUS.md` | `d2247ea332d9c6fbe1b91c473fc907a65e57d9a42d5dd05710ddd277e6cd9350` | 뒷부분 bytes 유지, 새 구획 앞에 추가 |
| `NEXT_ACTIONS.md` | `0472d1a6edc8896e611c663dc2e6fc3a1560539f0312f1cc00b5ed89290aed2a` | 뒷부분 bytes 유지, 새 구획 앞에 추가 |
| `docs/NOV2026_DELIVERY_PLAN.md` | `6ab41ec516a3ef199c2a3c11e916671a62683876dedb59cfc3ce77742769222e` | 뒷부분 bytes 유지, 새 구획 앞에 추가 |
| `docs/DEVELOPMENT_WORKFLOW_NOV2026.md` | `a3db169e0c0abff047864b6c7d7bc493de4c61a28c8cbeaaff9cc5179a173060` | 뒷부분 bytes 유지, 새 구획 앞에 추가 |
| `AGENTS.md` | `0d903f4e8a0fdd42cd3d4ae385cc8bb8d34dd28d041fae8804f7e7e0fa84faf8` | 뒷부분 bytes 유지, 새 구획 앞에 추가 |
| `PROJECT.md` | `d70a19a8238cbf3a0d00e7ca9b086293db0d7041cd0ebc8f923136d83e573e3e` | 뒷부분 bytes 유지, 새 구획 앞에 추가 |
| `docs/M4_SYSTEM_INTEGRATION_2026-10-12.md` | `6dfb511cda36805bddff8300edcd58707ef05febfc0c63dae902285b91737395` | 뒷부분 bytes 유지, 새 구획 앞에 추가 |
| `docs/DEVELOPMENT_LOG.md` | `d4bbbd9a800af54a44964081f50f3e1cce4a2d1b5fa707905a95b17f4dbccbf6` | 앞부분 bytes 유지, 끝에 추가 |

## 작업·재개 제한

기능검사·기하계산·데이터재생·벤치마크·프로젝트 import0, CARLA/WSL/SR/ROS2/DDS/인지worker/UAC0, 새Run/Session·승인소비0, 시스템·외부 서비스 변경0. 표준 파일/JSON/ZIP 읽기만 상태 확인에 사용했다.

최초 문서 확인에서 아직 생성 전이던 이 확인서의 링크를 먼저 검사하여 중단했다. 당시 생성물은 첨부 스냅샷 사본뿐이었다. 문서 생성 후 링크 검증 순서로 바로잡았으며 운영 코드·시험에는 영향이 없다.

c06 0/2는 과거 조건부 계획의 기록으로 보존하며 새 실행 허가가 아니다. 새 요청 시 속도별 관측 Gate→FOV 결손 설계부터 재개한다. 높이3.7m 적용과 정차→주행 actual은 그때의 명시적 범위 승인 필요. 35km/h 보류, A/B 기타 필수 범위·.2/.2/.05 계약 유지. 11월30일 목표는 재개 시 재평가한다.

확인 시각(UTC): 2026-11-05T16:40:21.423168+00:00.
