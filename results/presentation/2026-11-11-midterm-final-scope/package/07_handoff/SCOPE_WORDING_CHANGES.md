# 최종 현재 범위 문구 변경 목록

현재 우선 범위는 P1A~P1F·보행자 대응·자동 경로 생성·차선 변경이다. 목표속도20km/h를 유지하며, 35km/h 확대·교차차량 대응은 보류한다. 2개 환경·정상 IN_ODD 성공률90% 이상·clear35km/h와 파일럿 후 반복 횟수 확정은 당시 계획으로 보존하며, 현재 필수 후속 개발로 자동 승계하지 않는다. P1F는 사용자 지정 우선 범위에 포함하되, 기존 자료의 독립 기능명 대응 미확인을 유지하며 정의·구현·실측 완료를 추정하지 않는다.

- S03·S12: 과거 목표 / 현재 우선 / 보류를 분리했다.
- S07 대본·Q&A·비교표의 현재/후속 열·관련 안내: 같은 표현을 일치시켰다.
- S09: 실측 본문·대본·스틸·그래프는 그대로 두고 빈16:9영상영역+기존대체안 배치 지시만 추가했다.
- Design House: S1~S4 프로토타입 우선, 검토 후 나머지 제작.
- 실험·코드·이미지·그래프·원본CSV·기존PPTX·과거목표열은 변경하지 않았다. 비교표 CSV에서 현재/후속 열만 예외적으로 문구를 갱신했다.
- 기존 correction_validation·validation_report·preservation_check·changed_files는 이전 정정 당시 기록이다. 이번 판본 결과는 scope_package_integrity.json,최신manifest를 따른다.

## 파일별 변경 전후 SHA-256

|파일|변경 전|변경 후|
|---|---|---|
|00_START_HERE.md|4d6632ddcc3d6e6d628d0719d0f0ae6076ee326c3679e7f9bfdd4f7d31a62bfe|695f6ed4c12edd8ef30be6d2c8be65e0c921882e2b2cb62e9bbe06bf5d614ce8|
|01_requirements/README.md|8e1f9aef6a6281132a3aa8e64d7e421aadad27113f2808e015cc7185eb9c3a2a|c7fbdef9747cfcf147725801933c60aa0af8ddbd8f9eaf0f7ddc59277a3ce5fc|
|02_previous_and_delta/plan_vs_actual.csv|286f2cd3a20b43ec7d7279a2a216606615f4d275e3727997af3a1aea3a81ed32|fd8c0679972fa686e5821c00a698b69c7405939e5a87fea10a4fc32f60b3ef8f|
|02_previous_and_delta/previous_to_current_narrative.md|596f4bb977ffd54fa24b40a6d0cfeadeb0e43b9b4761ee180cf8a3c21eb1dc32|bd1830dbb11e4bd9809d6388e5f2ae5ffc5909dacd10d3ca050bd8a49a7e87bd|
|02_previous_and_delta/README.md|5d3ace3b361d7d99040727959a1618d2d68b08c3a12df3e9bd966ffa8421e0ac|b525e19c6fd018c29aea0ce7b2f223ca4d0e0c0c39528a93bb032fcde0d819bb|
|02_previous_and_delta/schedule_and_contribution.md|16b5d5d16bed03333c8469dc9734bbdcb5bb39905ec6ad427bf113c1f262916b|67724465e33ba4c19ff5738b82f7591970e715a53c6aab77f6d1a77937709325|
|03_slide_content/questions_and_answers.md|663681670fa54af0aaa27eccd9121ad484c04f1ffdf7be625bdc438e671dfab6|9b6dde1bb1d5720759196a6e4ca1b02480479af65076efef0b280651008a5bac|
|03_slide_content/slide_content.md|0f2bc61b1893c68f8e53570a6ec4e0b5833c15cc60edf1c3749494473c7d7e22|2be2c00ca2bbf102268688a125d7a948d35237837f74e831a5ea620624625cf2|
|03_slide_content/slides.json|da9cde4a7115cbff2f0edbea1c5022df1a5388cbb8f0347e945cdf41511ce1ab|f8accfe4128b168659c82650cde83d049aa2a17bcc87a15d734cf0d42560f28d|
|03_slide_content/speaker_script.md|41d5bc57a9b46279858724f22af3dd4abb0240265147e4afb36a72cc289fb619|beb3cdc25896d2b53e3a2350b441ef0adbc754b475a04f4ea7f3bc5a27ee0b79|
|03_slide_content/technical_appendix.md|a94e17211668c87ae4b79b8f6587faf714a9323e77f4f93e839c777c2323b69f|4599c8cd01400f17d9e3fd154f6952b9d75adf46de41e529a325a289d748f4d9|
|07_handoff/DESIGN_HOUSE_INSTRUCTIONS.md|279835e8cfc5b70321a102d160654d310be4ef2d7f279c48f443e2ef255997c5|4215cbc368b324a76d799d86739013ee8359663ded2f3345ee3e91442402ea68|
|07_handoff/missing_items.md|666b4842710c4ef62077c675d71db0087bc0654be41b4b39122c155408922166|92dfbb2b42fb2c9ac1b5ee4bf5e21878b7dba7c27f1658157e3b11bc675bf931|
|07_handoff/upgrade_notes.md|5a42c80c1dc8279a171e34ac164bd44d662aed823a4e4e837b433ae67f293e68|8bdc4c6407ecfabc9aefa9156ed114e77a99e7e800617a82c8a30b775100831b|

정확한 문구 전후 대조는 scope_wording_changes.diff를 참조한다. 이 diff의 삭제행은 이전 문구 이력이며 현재 지침이 아니다.
