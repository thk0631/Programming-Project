# 실제 지난 25장 발표와 현재 개발의 차이

**AUTHORITATIVE_PREVIOUS_PRESENTATION_25_SLIDES**

실제 지난1차계획발표 기준은 `프로그래밍프로젝트_일단주행_조장김태호.pptx` **25장**이다. 원본 SHA-256은 `743c277d18aa35246a2ceb2b2bd4a319dbea15c873949d5184d89aebf8ac8836`이다.

읽는 순서: `reference/prior_25_reference_no_video_redacted.pptx` 및 `reference/prior_25_text_redacted.txt` → `previous_to_current_narrative.md` → `plan_vs_actual.csv` → `schedule_and_contribution.md` → `saved_map_grp_evidence.md`.

`plan_vs_actual.csv`는 실제25장 전부와6장 정량항목6개를 연결한 **31행**이다. 원본의2개환경·정상IN_ODD90%이상·반복파일럿후확정·clear35km/h를 유지한다. 보행자는 원래 Core 목표였으며 이번에 새로 추가한 목표가 아니다.

- 과거 직접 Python 실측: 제한 신호·좌회전 성공, leadOFF·endpoint미실행.
- 현재 ROS2 공식 실측: P1A·목표속도 도달·P1E·F01live10 개별 기능 근거.
- 최신 여섯 기능 통합:236.89m 공식 합성 종단PASS, actualNOT_RUN.
- 저장 지도GRP:직진·좌·우 생성 및 생성LEFT 공식 합성. 임의XYZ실제완주/차선변경 검증 아님.
- one-shot과DEBUG_INCOMPLETE는 성공 설명의 본문에 남긴다.
- 원본 슬라이드23번에는 계획상 기능 담당이 명시되어 있다. 실제 이번 기여·공동재현 실적은 별도 증거로 확인한다.

## 다른 계획판의 보존과 사용 금지

`originals/ex.pdf`23쪽 및 그 파생 텍스트·기존 개인정보 처리 기록은 **NON_AUTHORITATIVE_ALTERNATE_VERSION**이다. 실제 지난 발표25장과 다른 계획판이므로 현재 비교·본문·대본·Q&A의 지난 목표 근거로 인용하지 않는다. 기존 자료 자체는 보존한다. 그 자료에 있는 다른 환경수·성공률·반복횟수·보행자 범위는 실제 발표목표로 승계하지 않는다.

## 영상 및 개인정보

새 참조PPTX는 원본의 시각 구성을 참고하기 위한 개인정보 제거·영상 제외 파생본이다.19번 내장 영상은 과거 직접 Python 제어 시연이며 F01live10이나현재6기능통합실측영상이 아니다. 대용량 영상은 중복 배포하지 않으며, 재생이 필요하면 보존된 원본PPTX를 별도로 사용한다. 새 참조본 편집 상세와 원본추적은 reference의 provenance 기록을 따른다.

## 현재 우선 범위와 비교표 해석

현재 우선 범위는 P1A~P1F·보행자 대응·자동 경로 생성·차선 변경이다. 목표속도20km/h를 유지하며, 35km/h 확대·교차차량 대응은 보류한다. 2개 환경·정상 IN_ODD 성공률90% 이상·clear35km/h와 파일럿 후 반복 횟수 확정은 당시 계획으로 보존하며, 현재 필수 후속 개발로 자동 승계하지 않는다. `plan_vs_actual.csv`의 과거 목표 열은 그대로 보존했고 현재/후속 설명만 최신 지시와 맞췄다. P1F는 사용자 지정 우선 범위에 포함하되, 기존 자료의 독립 기능명 대응 미확인을 유지하며 정의·구현·실측 완료를 추정하지 않는다.
