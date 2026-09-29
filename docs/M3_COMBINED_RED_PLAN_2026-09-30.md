# 다음 RED + 움직이는 앞차 시험 — 실행 전 설계 메모

**설계만 작성. 새 실행/구현 승인이 아니며 현재 배치의 그대로 재실행은 추천하지 않는다.**

## 목표와 필요한 판별

Fresh RGB RED가 앞차 이동/공간 확보와 무관하게 ego 진행을 제한하고, 정상 STOP_SIGNAL 감속·정지를 만드는지 확인한다. RED와 움직이는 앞차가 같은 frame에 등장했다는 사실만으로 PASS가 아니다. 신호 cap이 앞차 cap과 endpoint cap보다 실제로 작아 최종 목표속도를 결정한 구간이 필요하다.

## 기존 배치의 한계 — 재사용은 수집/제어 기반까지

현재 road15/lane1, ego 요청2m/s, MKZ 길이 약4.892m, lead는 최초 정지선6.671m 앞에서 2.5m만 이동해 약4.215m 여유를 남긴다. 같은 직선축에서 `ego 정지선 거리 d ≈ gap + lead 길이 L + lead 정지선 거리`다.

기존 Behavior는 신호 cap `sqrt(4*max(0,d-2))`, 앞차 cap `min((gap-3)/1.5, sqrt(v_lead²+4*(gap-3)))`(room≤0이면0)을 사용한다. 요청2m/s보다 신호 cap이 작아지는 곳은 **d<3m**다. 그런데 lead 전체가 정지선 앞이고 gap≈3m를 유지하면, 앞차를 정지선 바로 앞까지 보내더라도 d≥3+4.892=7.892m이다. 현재 lead 최종위치라면 d≈12.1m다. 신호 cap은 요청속도보다 높고 FOLLOW가 먼저 정지시킨다. **이 배치는 GREEN 보호에는 적합하지만 독립적인 RED 정지 증명에는 기하상 부족하다.** 이 계산은 기존식/정적 차체와 실제결과에 근거하며 새 margin/threshold가 아니다.

## 최소 대안과 변경 범위

기존 센서/HSV/추정기/Behavior/gain은 그대로 두고, 앞차가 이전 자연 GREEN에 먼저 진행하여 ego 앞의 정지선 접근 공간을 비우고 ego는 다음 RED에서 멈추는 scenario가 가장 직접적이다. 다만 d≈2m에서 gap3m를 유지하려면 lead front가 정지선보다 약5.892m 이상 앞에 있어야 하므로 **앞차 교차로 진입**이 필요하다. 현재 “두 차량 모두 정지선 앞” 범위를 벗어난다. Lead 이동경로/신호주기 정합/교차로 안전/가림·카메라범위 이탈/valid absence 대 missing의 처리 범위를 별도 승인받아야 한다. Ego route 변경 필요성도 endpoint와 ROI를 다시 대조해 결정한다. 신호색 mutation이나 GT로 lead absence를 만들어서는 안 된다.

현재 runner는 GREEN에서 움직임을 시작하는 기존 성공시험용이며 이 대안을 실행할 준비가 된 RED runner가 아니다. 앞차를 같은 lane의 정지선 앞에 둔 채 freeze/속도/threshold만 바꾸는 우회는 추천하지 않는다.

## 판정 로그와 실행 전 조건

- independent source frame/time/age, RGB RED/validity, lead exists/gap/velocity/validity.
- signal·lead·endpoint cap, 최종 target/이유, 정상 STOP_SIGNAL 및 command 호출/반환/완료.
- 실제 ego 감속·기존 정지기준 유지와 정지선 여유; startup/UNKNOWN/ABORT/endpoint 정지 제외.
- lead 실제 이동·경로/신호주기 정보는 evaluator/scenario로 분리. Sensor loss와 genuine absence 구분.
- 실행 전 승인된 lead continuation의 local-map 기하, signal-dominant 구간, endpoint 비지배, ROI·gap·충돌 여유·자연 RED window·수집 budget을 고정한다. 현재 이 확장 기하/시간 조건은 미확정이다.

**다음 시작 문장:** “RED가 지배하는 감속·정지를 검증하기 위해 앞차의 이전 GREEN 교차로 선행 통과 범위를 검토하고, 승인 가능한 단일 시나리오를 확정한다.”
