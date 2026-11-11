# 다음 단일 작업

이번 실제예산은 소진됐다. 오늘 새시험/35km/h는 없다.

R85의 첫 정상 DDS 연결은480회 확인됐으므로 다시 작성하지 않는다. `BoundedObjectProducer.observe`의 경로연결 실패가 실제 가림과 합쳐져 녹색에서도 출발을 막는 현재 데이터를 기준으로, 미연결 객체·진짜 가림·관측된 지역 경로 여유를 구분하는 최소 producer 수정을 먼저 검토한다. 안전근거 없이 occluded=false나 CLEAR를 넣지 않는다. 신호 GREEN200프레임 원본과 request269를 회귀 입력으로 사용한다.

실제 재시험 전 함께 해결할 두 번째 조건: 기존 `PacedWorld.tick`의 native호출과 `PhaseContract.tick_returned/_world_clock/_binding` 검증 지연을 구분한다. 이번 로그의 local_s 일부는 guard의 마지막 시각이라 native duration을 단정할 수 없다. 기한은0.2초 유지, 별도틱/무조건재호출 금지. 이미 수행한신호/전체코어회귀를 관성적으로 반복하지 않는다. 실제 재시험은 새명시승인 필요.
