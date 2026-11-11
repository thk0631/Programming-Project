# 편집 가능한 도식 제작 지시

`architecture.json`의 id·process·source를 기준으로 PPT 도형을 만든다. 아래 Mermaid는 배치 참고이며 본문의 한국어 설명과 수치를 우선한다.

## 도식 A — 실행 프로세스와 실제 통신

```mermaid
flowchart TD
  A["Windows CARLA 서버"]
  subgraph W["WSL Ubuntu 22.04"]
    B["ScenarioRunner + scenario_peer"]
    C["Detector subprocess / ROS node 아님"]
    D["독립 core + scenario_core"]
  end
  A -->|"센서 callback / world frame"| B
  B -->|"Ego 명령 적용 / SR tick"| A
  B -->|"RGB / pipe"| C
  C -->|"bbox·label·confidence / pipe"| B
  B -->|"request·phase_request / DDS"| D
  D -->|"reply·phase_ack / DDS"| B
```

ROS node는 B의 `scenario_peer`, D의 `scenario_core`다. RGB·Radar·Depth 생산기와 판단 함수·Controller를 각각 ROS node로 늘려 그리지 않는다. 실제 raw RGB는 detector pipe로 전달하며, core DDS에는 파생 관측·결속과 명령을 교환한다. 실선은 실제 데이터/명령 전달, 점선을 추가한다면 정적 Map/초기배치/NPC환경/평가감독만 표시한다. 점선 GT에서 person CLEAR 판정으로 화살표를 그리지 않는다.

## 도식 B — one-shot 상태 전이

```mermaid
stateDiagram-v2
  [*] --> Approach
  Approach --> Yield: 최초 경로 위험
  Yield --> Hold: 센서속도 0.2m/s 이하
  Hold --> Confirm: 1초 정지 + 경로 위험 해소
  Confirm --> Hold: 새 위험·공간 미확인
  Confirm --> Resume: 연속 안전 0.5초
  Resume --> Completed: 적용·다음 frame readback·END ACK
  Completed --> Destination: 지속 주행 + 목적지 제약
  Destination --> [*]: 1초 정지 + 최종 제동·종료
```

`Completed`부터 person 전용 yield 정지는 비활성이다. 새 사람이나 재진입에도 이 전용 기능은 작동하지 않는 제한된 단일 횡단 실험이다. Depth 장애물·freshness·통신·ACK/readback·Abort 보호는 모든 상태 옆의 공통 보호 띠로 그린다. 안전 오류는 어느 상태에서도 긴급 제동/종료를 유발할 수 있다. 목표 달성 화살표와 안전 중단 화살표를 섞지 않는다.

4초 소실 정책은 Hold→Confirm의 선택적 근거 중 하나다. 현재 고신뢰 보행자가 경로 밖으로 안전하게 관측되는 경우에는 4초 소실 없이 Confirm으로 갈 수 있다. Completed 이후 단순 소실 때문에 4초 대기로 되돌리는 화살표는 넣지 않는다.

## 도식 C — 지표를 세는 단위

- 실제 Run: 하나의 승인된 CARLA 실행. 기능 성공/전체 종료 판정은 분리한다.
- 제어 주기: 한 request/Controller/apply/readback의 반복. 실주행 횟수가 아니다.
- ACK: 상태 전이 통신 계약 확인. 실주행 횟수나 인지 정확도가 아니다.
- 합성 full07: 공식 운영 함수의 연결 검증. 외부 World/픽셀/Detector/버스/종방향 plant가 합성이다.

캡션 고정: “현재 운영 구조의 도식. 여섯 기능의 실제 연속 CARLA 주행은 미검증.”
