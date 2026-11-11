# CARLA–ROS2 중간발표 — 25장 실제 이전 발표 기준 CORRECTED

**CONTENT_READY_CORRECTED / PRIOR_ACTUAL_25_SLIDES / INTEGRATED_SYNTHETIC_E2E_PASS / INTEGRATED_ACTUAL_NOT_RUN**

실험 근거 기준 시점은 **2026-11-11 13:00:48 KST**이며 기존 실측·합성 결과는 유지했다. 이 판본은 25장 기준 정정을 유지하면서 현재/향후 개발 범위와 제작 순서 표현만 정리한 최종 인계본이다. 정정 시각은 ZIP 이름과 manifest에 기록한다. 새로운 실제시험 결과는 추가하지 않았다. 본 패키지의 READY는 디자인을 시작할 콘텐츠가 준비됐다는 뜻이며, 실제 통합시험 실행 승인이나 프로젝트 전체 PASS가 아니다.

이 자료는 **최종발표가 아닌 중간발표**다. 실제 지난 팀 발표 기준본은 **`프로그래밍프로젝트_일단주행_조장김태호.pptx` 25장**이다. `02_previous_and_delta/reference/prior_25_reference_no_video_redacted.pptx`에 원래 25장 시각 구성과 포스터를 보존한 개인정보·동영상·내장폰트 제외 참고본을 포함한다. `02_previous_and_delta/reference/prior_25_text_redacted.txt`는 실제 문단을 추출한 25장 텍스트다. 원본 파일 전체 SHA-256과 편집범위는 reference_derivation.json을 따른다.

확정된 이전 목표는 **2개 환경(도시형 복합 상호작용·다차선), 정상 IN_ODD 성공률90% 이상, 반복횟수 파일럿 후 확정, clear최고35km/h**다. **비신호 횡단보도 보행자는 기존 Core 목표**였다. 상세 역할은 원본23번의 계획으로 인용하며 실제 수행 증거와 구분한다.

`02_previous_and_delta/originals/ex.pdf` 23쪽 및 관련 PNG/텍스트는 **다른 계획판의 보존 자료**이며 실제 지난 발표의 목표·구성·역할 근거로 사용하지 않는다. 파일은 삭제하거나 덮어쓰지 않았다. 정정표는 `07_handoff/CORRECTION_LOG.md`를 읽는다.

## 현재 범위와 이번 제작 순서

현재 우선 범위는 P1A~P1F·보행자 대응·자동 경로 생성·차선 변경이다. 목표속도20km/h를 유지하며, 35km/h 확대·교차차량 대응은 보류한다. 2개 환경·정상 IN_ODD 성공률90% 이상·clear35km/h와 파일럿 후 반복 횟수 확정은 당시 계획으로 보존하며, 현재 필수 후속 개발로 자동 승계하지 않는다. P1F는 사용자 지정 우선 범위에 포함하되, 기존 자료의 독립 기능명 대응 미확인을 유지하며 정의·구현·실측 완료를 추정하지 않는다.

**S1~S4 프로토타입을 우선 제작**하고 사용자 검토·후속 지시 후 S5~S12를 제작한다. S09에는 사용자가 나중에 영상을 삽입할 **16:9 빈 영역**을 마련하며, 기존 live10 스틸6장·그래프 대체안을 보존한다. 영상 미제공은 제작 장애가 아니며 스틸 대체안으로 발표 흐름을 유지한다. `timing.csv`·`slide_asset_map.csv`는 기존 대체안 자료로 보존하고 영상 영역 배치는 이 지침을 따른다.

## 바로 제작할 순서

1. `07_handoff/DESIGN_HOUSE_INSTRUCTIONS.md`: 디자인·숫자·검증 수준·금지사항.
2. `03_slide_content/slide_content.md`: **본문 12장**, 그대로 사용할 화면 본문·결론형 제목·도식 의미·대본·제한. `slides.json`은 같은 내용의 구조화본이다.
3. `03_slide_content/speaker_script.md`, `timing.csv`: **570초(9분30초)**. 별도 30초 여유. 실제 녹화 영상 재생은 0초이며 S09의 동일 Run 스틸 관찰·그래프 설명 100초를 포함한다. 리허설로 실측한 발화시간은 아니다.
4. `07_handoff/slide_asset_map.csv`, `06_assets/asset_index.csv`: 각 슬라이드에 사용할 실제 파일. 로컬 프로젝트가 없어도 열 수 있도록 핵심 파일을 동봉했다.
5. `05_evidence/claim_evidence.csv`, `feature_status.csv`, `run_catalog.csv`: 문구·수치·Run·검증수준·원본 필드와 한계.
6. `04_technical/technical_dossier.md`, `03_slide_content/technical_appendix.md`: 실제 함수·식·단위·프로세스·GT 범위. 부록은 본문 570초에 포함하지 않는다.
7. `01_requirements/requirements_matrix.csv`, `02_previous_and_delta/plan_vs_actual.csv`: 교수 요구사항·배점 및 이전 목표 대비.
8. `03_slide_content/questions_and_answers.md`: 15개 답변. `07_handoff/missing_items.md`와 `upgrade_notes.md`: 누락·대안·추후 교체 조건.

## 발표에서 바꾸면 안 되는 다섯 가지

- **현재 ROS2 실측:** P1A 경로·목적지 정지,20km/h 목표 도달(정속3초 미달),P1E 이동 선행차 대응,F01 live10 단일 보행자 대응·목적지 기능.
- **과거 직접 Python 실측:** 신호 RED/GREEN 및 제한된 좌회전. 현재 ROS2 신호·회전 실측 성공으로 승계하지 않는다.
- **현재 공식 합성:** P1C·P1D와236.888461m 6기능 통합 full07. 1651제어/readback·ACK4953은 실제주행횟수가 아니다.
- **F01 live10:** 기능 성공과 `DEBUG_INCOMPLETE / formal_pass=false`가 공존한다. 목적지 이후 stale-command와 DDS/worker 종료 확인 문제는 남았다.
- **one-shot:** 첫 안전 RESUME 적용·다음-frame readback·END ACK 후 새 사람/재진입까지 보행자 전용 정지를 끈다. 독립 Depth와 freshness·ACK·Abort·목적지 보호는 유지하나 일반 보행자 안전성 PASS는 아니다.

## 패키지 범위

본문/대본/부록/Q&A, 요구·증거 표, 실제 소스 발췌, 환경·라이선스·공식 자료 링크, 실제 센서 스틸과 저장 검출/Depth, 그래프3종(PNG/SVG/PDF)·CSV, 계획 경로 SVG/CSV를 제공한다. F01 live10의 같은 Run 영상은 발견되지 않아 실제 스틸로 대체했다. 실제 지난 PPTX19번의 영상은 과거 직접 Python 시연이며 최신 F01이나 통합 영상이 아니다. 120MB 원영상은 원본 PPTX에만 남기고 인계 ZIP에 중복 복사하지 않았다. 성공 장면을 다른 Run에서 가져오거나 보간하지 않았다.

프로젝트 전체 또는 실행 가능한 배포본이 아니다. 운영 소스 전체·모델 가중치·패키지 바이너리·폰트 파일·인증/승인·실행 스크립트는 포함하지 않는다. `.py.txt`는 줄 번호가 붙은 설명용 발췌이고 실행 파일이 아니다. 원본 경로는 저장소 상대경로이며 필요한 핵심 결과는 이 ZIP에 함께 있다.

`manifest.json`은 파일별 SHA-256/크기, `SHA256SUMS.txt`는 manifest를 포함한 검산 목록이다. 자기 자신을 해싱하는 순환은 제외한다. ZIP 전체 SHA-256은 ZIP 옆 `.sha256` 파일 및 전달 답변을 따른다. 무결성은 파일 내용 보존 확인이며 실험의 새로운 PASS가 아니다.

이번 문구 변경 목록과 판본별 파일 해시는 `07_handoff/SCOPE_WORDING_CHANGES.md`·`scope_wording_changes.json`을 따른다. 이전 정정 검수·보존 보고서는 당시 기록으로 유지하며 이번 판본의 포장 무결성은 `scope_package_integrity.json`과 최신 manifest를 따른다.
