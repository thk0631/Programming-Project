# 2026-10-27 누적 개발 종료 체크포인트

현재 기술 상태: 재개39 Phase2 실제B **EXPECTED_FAIL_CLOSED·cleanup PASS**, 정상4개/5발행·계산/4소비. M4전체미완료. 정확한원본·경량근거는 [경량인덱스](checkpoints/2026-10-27-m4-resume39/README.md)와 [M4보고서](M4_SYSTEM_INTEGRATION_2026-10-12.md) 참조.

## 독립 시작점

| 대상 | 확인된 시작점 | 누적반영 대상 |
|---|---|---|
| 로컬Git | main/HEAD d5ee2cd3da9906111880d63cc96d5e5c07f30a13, staged0 | 재개23~39 코드·도구·시험·문서와 경량증거 |
| GitHub | origin=https://github.com/thk0631/Programming-Project.git, 실제ls-remote main=d5ee2cd… | 로컬과동일. 캐시를원격확인으로대체하지않음 |
| Notion루트·01·04 | 실제내용2026-10-12상태 | M3기존제한유지+M4환경/직접FOLLOW/DDS/실패수정/이번B/다음단계 |
| Notion02·03 | 수정시각과별개로본문상9/11상세·9/13후속 | 환경·검증연대기누락을해당본문이후부터확인 |

기존13979d9/d5ee2cd 체크포인트는M3 C4·환경B 및M4재개22까지포함했다. 시험기간이전미반영재개23~34도이번대상에포함한다. 약2주시험기간은사용자설명이며일별활동/기간을새로만들지않는다. 관련조교메모는원본의사용자기억·추론·확정요구를구분하고목표/채점규칙을바꾸지않는다.

## 이번 기술결과와 제한

- Bactual:4개정상응답, request5계산후peer STREAM_TIMEOUT으로소비차단, 이후158개미발행. 전체159미완료를성공으로세지않는다. .2/.05초·단일Core·no-auto-resume유지.
- 실제source/frame/time/validity·4origin/LeadSelection·proposal, 정상command/target/directstate일치. publish4간격만원본오차≤10ms, 전체162재생미완료. decode내부시간NOT_VERIFIED.
- core/peer/감독/holder정상종료·잔존0·WSLStopped. 실제CARLA/차량명령/추론/UAC/설치0. 추가actual/튜닝없음.
- 재개28은ROS2미경유직접FOLLOW PASS.35/36은그당시소스의smoke10/A163actual PASS.37deadline2FAIL→38동일2PASS/107PASS→39Phase1 93PASS와이번제한Bactual을서로구분한다.
- M3속도PAUSED/Baseline기본/C1~3FAIL/C4actual미검증/overshoot·anti-windupOPEN. 환경B CLEAR/EXECUTE NOT_READY.35km/h·IN_ODD90%는미달성최종목표. M3잔여/M4/M5미완료.

## 자료분류와 저장범위

선별COMMIT: 관련자체소스/설정/테스트/도구/누적문서/작은검증요약·manifest·요청별결과. 파일목록·이유·누적대상표는경량패키지에보존한다. 검토없는git add . 또는 -A는사용하지않는다.

LOCAL_ONLY: raw/RGB/영상/dump/모델/env/백업/캐시와실제승인영수증. 원본을이동·삭제하지않으며원본경로·hash/크기근거만남긴다. 원격에없는raw링크를생성하지않고OneDrive동기화완료도추정하지않는다. 일부회귀/실제도구는로컬raw·보조파일을필요로하므로GitHub clone만으로전체실행재현이완료된것은아니다.

## 저장 진행 상태 — 기술 체크포인트 작성 시점

Git선별commit PENDING / GitHub push PENDING / Notion쓰기 PENDING. 원격실조회는시작SHA만확인했다. 완료여부는실제저장후누적구간과로컬최종영수증으로갱신한다. 자기커밋SHA를본문에재귀적으로넣지않는다.

다음개발작업하나: **C장애주입시험의오프라인준비·승인범위확정**. 오늘은저장완료후추가개발/실험/자동예약없이종료한다. 재개시활성HANDOFF V2와이체크포인트를먼저읽는다.
