# 대표 실패 3건: 문제 → 원인 → 수정 → 검증 → 한계

이 문서는 기존 실패 원본 및 당시 완료된 분석을 요약한다. 이번 자료 수집에서는 센서 재처리, 코드 실행, 실험을 다시 하지 않았다. 아래 재처리 결과는 반사실적 명령이며 새 CARLA 차량이 실제 이동한 결과가 아니다.

## 1. 사람이 보인다는 사실과 경로 위험을 혼동한 재출발 차단

**문제.** live-07 `m4sr-live3-fcaec198ed694bc5b524e1975aacc2d6`, frame110603에서 현재 RGB·Depth로 관측된 고신뢰 person은 경로 최소 이격 약5.51m, `nonclosing=true`, `last_safety_proven=true`, 현재 후보 `blocking=false`였는데도 `CONFIDENT_PERSON_DETECTED_TIMER_RESET`으로 HOLD했다.

**확인된 코드 원인.** 선택형 4초 정책이 고신뢰 검출을 소실 타이머 초기화 사유로 삼으면서, 현재 보이는 후보가 안전하게 경로 밖인 경우까지 함께 차단했다. 사람의 존재와 차량 경로 침범 위험은 서로 다른 조건이다.

**수정.** A: 현재 유효 위치가 경로 밖·비접근이고 모든 후보 위험과 전방 공간 조건이 해소되면 1초 물리정지 및0.5초 연속 안전 확인 뒤 재출발. B: 현재 관측이 없으면 기존4초 소실·마지막 유효 위치 조건. A는4초 소실을 요구하지 않는다. 온라인 GT/NPC 신원은 판단에 넣지 않았다.

**검증.** 당시 저장386입력 재처리에서 기존 첫 RESUME 없음 → 수정판 첫110560, 목표0.05m/s, throttle0.02795, brake0. 측정된 경로 위험62frame에서 `unsafe_resume=0`. 현재 패키지 `excerpts/live07_fix.json`의 `data.replays[label=live07]`에 연결한다. 이것은 이 데이터/정의 내 결과이며 미래 누락률0%나 일반 안전성 보장이 아니다. 실제 물리 재출발 성공은 다음 live-08의 별도 실측에서 확인됐다.

**한계.** H1~H6는 실제 사람 수가 아닌 추적 가설이다. 과거 소실 후보의 실체·신원을 원본 근거 없이 오검출이라고 단정하지 않는다. live-06 H6 frame116710은 Depth 표본0이 아니라129개/지지율 약67.91%<70%로 기준 미달이었다. 이후 위치는 UNKNOWN이다. `excerpts/f01_historical_timeline.json`을 참조한다.

## 2. 안전 재출발 후 검출 소실·측정 변화로 다시 정지

**문제.** live-08 `m4sr-live3-4df0c5bf05ef436787611c32f3439570`은 frame116634에 실제 재출발했으나116656에 같은 안전 후보의 검출 소실 때문에 HOLD했다. 연속성을 보완한 live-09 `m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e`는118115재출발 및118137~118144소실 중 주행을 유지했지만118151 H5의 `nonclosing=false`로 재정지했다. 이때 최소 경로 이격은 약7.12m였고 횡방향 중심 변화 약18cm가 있었다.

**원인 범위.** 재출발 전의 안전 확인 상태와 재출발 후 상태가 충분히 구분되지 않았던 것은 코드에서 확인됐다. H5의 작은 변화가 실제 접근인지 측정 흔들림인지는 확정되지 않았다. 배경 오검출이라고 단정하지 않는다.

**수정.** 먼저 안전 확인을 마친 후보의 단순 소실은 재출발 상태를 유지하도록 했다. 이후 사용자의 단일 보행자·한 방향 횡단·되돌아오지 않음 실험 조건에 맞춰 `pedestrian_one_shot_yield_v1`을 별도 선택형으로 추가했다. 최초 안전 RESUME의 실제 적용·다음-frame readback·정상ACK 완료 후 해당 Run의 보행자 전용 감속·HOLD를 비활성화한다. 기본 정책과 보수적/4초 정책은 보존했다.

**검증.** 당시 live-09 저장506입력 재처리에서 최초RESUME118115, 완료118116, 과거 재정지118151에서 목표1.85m/s·throttle0.5087208313944525·brake0; 이후128입력의 보행자 HOLD0. `excerpts/one_shot_replay.json`. 이어 실제 live-10에서109631RESUME,109632완료, 이후 보행자HOLD0,79.750851m진행과 목적지1초 정지 확인. `excerpts/f01_live10_measured_events.json`, `f01_live10_endpoint_completion.json`.

**반드시 표시할 한계.** 최초 정상 재출발 뒤에는 **새 사람 및 기존 사람 재진입도 보행자 전용 정지가 비활성화**된다. 독립 Depth 장애물·전방 가시거리·freshness·DDS/ACK·readback·Abort·목적지 정지는 유지한다. 이는 한 명의 되돌아오지 않는 횡단 시나리오를 위한 단순화이며 일반 자율주행 안전 정책 개선이나 인지 정확도 향상으로 발표하지 않는다.

## 3. 기능 주행과 시간기한·종료 계약을 분리해야 했던 문제

**문제와 확인 범위.** live-07 frame110604 CYCLE_DEADLINE은19.3simulation초를 한 주기 처리시간으로 읽어서는 안 된다. 마지막 정상 주기 완료 뒤 이전 deadline을 계속 감시하는 경계 문제를 수정했다. 다음 live-08 epoch382는 요청frame116673/readback116674에서 readback까지191.847112ms, 권한회수까지200.091460ms였고 END ACK가 만료 전 완료되지 않았다.

**원인을 과장하지 않는 설명.** live-08의 약110.402739ms는 요청 구성·strict codec/순서등록·guard.begin 사이, I/O 전송 전 구간으로 식별됐다. 내부 세부시간이 없어 CPU 비용인지 스케줄링 중단인지 미확정이며 ACK 대기 지연이라고 단정할 수 없다. `excerpts/live08_deadline.json`.

**수정.** 일반 운용은 strict를 유지하고, F01 CARLA 디버그에만 정상200ms 주기 초과를 diagnostic-only로 선택했다. reply/command freshness200ms, ACK 교환200ms, I/O 정체 watchdog2s, Abort200ms, guard50ms는 유지했다. 실패한 통신·미확인 readback을 성공 처리하는 변경이 아니다.

**실측 결과와 남은 결손.** live-10은 목적지1초 정지를 요청frame109985/readback109986에서 완료했다. 이후110023 `STALE_COMMAND_BEFORE_APPLY`로 정상 명령이 차단됐고 최종 제동은 확인됐다. Worker EXIT_TIMEOUT·DDS_CLEANUP_NOT_CONFIRMED, Core/Runner/Supervisor 종료 확인은 남았으므로 원본 `DEBUG_INCOMPLETE`, `formal_pass=false`를 유지한다. Actor/World/CARLA 정리는 확인됐고 Windows방화벽/WER는 별도 독립 readback PASS였다. WSL최종Running만으로 누수를 확정하지 않는다.

**후속 검증의 한계.** 목적지1초 완료 뒤 일반 주기 종료 전환 및 최종 제동 이후 종료 확정 호출은 통합full-07에서 합성 환경으로 PASS했다. 이는 live-10 당시 실패를 소급 PASS로 바꾸거나 실제 Windows/DDS 종료가 해결됐다고 증명하지 않는다. `excerpts/integrated_full07_synthetic.json` 및 `integrated_full07.log`.

## 발표용 문장

- “단순히 사람이 보이는지보다 경로와의 충돌 가능성을 판단하도록 조건을 분리했습니다.”
- “단일 횡단 실험은 one-shot 정책으로 목적지까지 성공했으며, 재진입 보행자 전용 제동은 이번 정책 범위 밖입니다.”
- “주행 기능 성공과 전체 실행 종료 성공을 구분해서 기록했습니다. 실제 통합 주행과 종료 안정성 검증은 다음 단계입니다.”
