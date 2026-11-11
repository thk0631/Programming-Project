# 시간 해석 정정 및 유지 계약

처음 진행 설명에서 센서 처리0.2초 초과를 전체 제어기한 초과와 연결한 부분은 수정한다. 측정 수치는 보존한다. 실제 소스에서는 `scenario_session.py`의 `phase.prepare` → `lease.read` → `bridge.observe` 순서이고 `scenario_dds.py`가 그 뒤 `phase.begin_request`를 호출한다. Depth와 RGB/Radar 처리는 PREPARE에 속한다. 일반 PREPARE2초, BEGIN 전부터 END ACK까지 CYCLE0.2초, Abort0.2초/guard0.05초는 서로 다른 책임이다.

선택 후보의 실제 경로 좌표+합성 depth Windows CPU 측정은0.291~0.457초/프레임(5회,중앙0.385초). 이 값만으로 CYCLE 위반이라고 하지 않는다. 반대로 PREPARE통과도 증명하지 않는다: RGB/Radar추론·수신·저장·pose RPC·기록은 추가된다. 기존300/600초전체수명과20초정리 여유,현재freshness/phase계약은 유지한다.

5회는 성능 보장에 충분한 통계가 아니며 Windows 번들Python/NumPy의 오프라인 CPU 측정이다. WSL실제환경·GPU렌더링·DDS·SR·제어·tick은 미실행. 원시저장20Hz는simulation시간기준 상한이다. 동기식tick사이wall시간이 길면 실제초당프레임수는 낮다.

`selected-candidate-analysis.json`의 초기 reason에 있는 '.2s 초과'는 측정 사실이며 정상 CYCLE 위반 판정이 아니다. 최종 의미는 이 문서와 timing-contract-assessment.json을 따른다. 최초 측정 및 판단 기록은 삭제하지 않았다.
