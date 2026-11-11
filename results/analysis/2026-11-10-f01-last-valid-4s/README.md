# F01 선택형 4초 소실 정책 — 구현·합성 종단 PASS / 실제시험 BLOCKED

**EXPERIMENT_IMPLEMENTED_OFFLINE_PASS_ACTUAL_BLOCKED.** `pedestrian_last_valid_4s_v1`를 별도 선택형으로 구현했다. 기존 이동 가능 영역 정책은 보존했으며 기본 선택도 유지했다. 새 정책의 합성 정지→4초 소실→0.5초 확인→재출발→80m 목적지 정지 및 재진입 대응은 통과했다. 실제 live-06에서는 4초 조건이 성립하고 H1~H6의 마지막 위치 조건도 통과하지만, 낮은 신뢰도 후보의 미관측 경로 영역이 남아 HOLD다. **새 실제시험 Run·승인·PowerShell 실행 명령은 생성하지 않았다.**

## 1. 변경 전 보존

보존 이름: `F01_REACHABLE_REGION_UNBOUNDED_BLOCKED`.

- [복원 가능한 ZIP](F01_REACHABLE_REGION_UNBOUNDED_BLOCKED.zip)
- ZIP SHA-256: `72a71a92d0a64da63bd059cc04611aa7866f0efa170e4412d96f7cf0559bad68`
- [파일별 SHA-256·보존 범위](preservation.json)

운영354개, src/config/tests/scripts/docs, 루트 문서, 직전 reachable-memory 및 lost-candidate 분석·재처리 결과·H1~H6 진단, Git index 원본·HEAD·작업트리/staged diff·status를 내용 그대로 ZIP에 보존했다. ZIP 전체 CRC와 파일별 SHA-256을 검증한 **뒤에만** 운영 편집을 시작했다. 실측 RGB/Depth·크래시 등 대용량 실제 원본은 원위치 보존이며 ZIP 안의 기존 해시 목록으로 대조 가능하다. ZIP에 실제 센서 원본 전체를 중복 수록했다고 주장하지 않는다. 복원 시 별도 디렉터리에 풀어 해시를 확인할 수 있다. 현재 Git index에 덮어쓰는 복원은 수행하지 않았다.

## 2. 구현 및 선택

기존 운영 수정3개:

- `src/autonomy/pedestrian_resume.py`: 새 정책의 typed 센서 근거와 검증 연결, 명시 선택 시 새 상태관리자 사용. 기존 `PathDeparture` AST 동일.
- `src/autonomy/adapters/pedestrian_clearance.py`: 선택형 정책에만 confidence·Depth 거리 및 낮은 confidence bbox의 가능한 경로 영역을 전달. 기존 고신뢰 person 측정 기준·RGB/Depth 실장·투영·callback·Depth 공간 생산기는 유지.
- `src/autonomy/scenario_pedestrian_resume.py`: 명시 정책 선택, 설정 내용 검사, 정책 설정을 endpoint config SHA-256에 결속.

신규 운영3개:

- `src/autonomy/pedestrian_last_valid_4s.py`
- `config/scenarios/pedestrian_last_valid_4s_v1.json`
- `config/scenarios/f01_resume_policy_selection.json`

선택 파일의 `resume_policy`가 `pedestrian_last_valid_4s_v1`일 때만 새 정책이 활성화된다. 현재 기본값은 기존 `pedestrian_observed_resume_v1`다. 오프라인 검사는 `load(..., resume_policy='pedestrian_last_valid_4s_v1')`를 생산기와 독립 core 양쪽에 동일하게 전달했다. 선택 변경은 소스/설정 해시를 바꾸므로 구 Run으로 실행할 수 없다.

신규 `loss_4s` 근거는 기존 strict typed codec으로 전달한다. 구 정책에서는 `None`이며 신규 정책은 근거 누락·frame/time 불일치를 거부한다. 과거 저장 wire는 분석 과정에서만 명시적으로 새 필드와 실험 endpoint hash를 결속했다. 구 wire나 소진 승인을 운영 진입에 재사용하지 않았다.

## 3. 이전 정책과 차이

| 항목 | 기존 보존 정책 | 새 선택형 실험 정책 |
|---|---|---|
| 소실 위치의 의미 | 검증된 속도 상한 없는 도달 영역은 unbounded | 마지막 유효 위치를 정적 실험 가정으로 사용 |
| 4초 조건 | 없음 | 새 고신뢰 person 없는 연속4.0 simulation초 |
| 마지막 위치 기록 | 마지막 유효 이력 유지 | `LAST_VALID_MEASUREMENT`, confidence·Depth·범위·시각·이격·추세 유지 |
| 재출발 조건 | 이동 영역 분리 근거 필요 | 마지막 후보가 여유2m 포함 경로 밖·비접근, 현재 공간 관측, 1초 정지, 추가0.5초 확인 |
| 저신뢰 후보 | 기존 정책의 경로 판단 | 가능한 경로 영역이 미관측이면 HOLD; 소실만으로 삭제하지 않음 |
| 재진입·Depth 오류 | 제동 | 기존 Controller 제동으로 복귀, 4초 확인 새로 시작 |

4초는 무동작의 증거가 아니다. 마지막 위치가 현재 실측값이라고 표시하지 않는다. RGB confidence0.5, 기존 몸체 Depth 지지·불확실성·차체/경로 여유를 낮추지 않았다. confidence≥0.5인 새 RGB person은 Depth가 불충분해도 확인 구간을 초기화한다. 마지막 정상 위치 저장에는 유효 RGB+Depth가 필요하다.

저신뢰 후보는 confidence만으로 버리지 않는다. 현재 RGB bbox의 수평 시야 원뿔과 남은 전방 경로 통로의 교차 가능 구간을 보수적으로 계산한다. 세로 위치로 배제하지 않고2px 외곽 여유를 포함한다. 교차 구간 전체가 기존 Depth 통행 공간 안에서 관측된 경우와 관측 밖에 남은 경우를 구분한다. 이 범위는 실제 객체 위치가 아니라 **미확인 가능 영역**이다. 가림/절단 bbox는 UNKNOWN이다. 미해소 저신뢰 구간도 타이머로 지우지 않고 현재 관측 공간으로 해소해야 한다.

H6별 예외, 강제 병합, GT/NPC 완료/시나리오 사람 수 입력은 없다. 기존 가설별 기록과 동일 관측 공유 진단은 유지한다.

## 4. live-06 저장 입력 재처리

Run: `m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809`.

운영 RGB/Depth 생산기로 전체464입력 재계산, 원본928개 해시 확인, strict codec→독립 core 계약→단일 Controller로 전달했다. 원본 detector 결과를 재사용했으며 검출 신경망을 새로 추론한 것은 아니다. 기존 측정 기하/Depth 결과는 유지됐다.

| frame | 확인된 입력 | 새 정책 판단 |
|---|---|---|
| 116704 | H6 마지막 정상 RGB+Depth 위치, confidence0.501091, Depth22.0369m, lateral8.7263~10.6848m | 마지막 유효 측정 보존 |
| 116710 | 마지막 고신뢰 person 검출; H6 세로 Depth 지지67.91%<70%, 다른 person은 유효 | 4초 타이머 초기화 |
| 116711 | 고신뢰 person0, timestamp286.6064452007413 | 소실 확인 시작 |
| 116790 | 연속3.950000059초 | 4초 미달 |
| 116791 | 연속4.000000060초 | H1~H6 마지막 위치 조건 통과; 저신뢰 미관측 후보15개로 HOLD |
| 116801 | 연속4.500000067초 | 저신뢰 후보14개로 HOLD; 안전 확인 상태에 진입하지 못함 |
| 116804 | 연속4.650000069초 | 저신뢰 후보13개로 HOLD |

116805는 최종 다음-frame readback이며 새 센서 요청으로 만들지 않았다. 마지막 저장 제어 입력은116804다.

116791에서 전방 Depth 관측은 차량 전방 기준27.6m다. 예를 들어 confidence0.13063의 bbox `[618.4983,357.4308,626.1914,371.7593]`는 보수적인 가능한 경로 구간 s26.2124~82.4500m를 갖는다. 현재 관측 끝 s53.8124m 이후까지 가능 영역이 남는다. 이는 사람의 실제 거리나 실제 사람 수를 확정한 결과가 아니다. 불확실성을 무시하지 말라는 조건에 따라 `LOW_CONFIDENCE_UNOBSERVED_PATH_REGION`으로 차단했다.

**새 정책에서 H6의 마지막 위치 이력이나 이동 상한 미결속이 직접 차단하는 상태는 해소됐다. 그러나 실제 입력에서 전체 재출발 허가는 발생하지 않았다.** 최초 실제원본 재계산 RESUME frame 없음, 마지막 목표속도0, throttle0/brake1. [프레임별 원본 근거·명령](key-transitions.json), [전체 재처리](live06-4s-replay.json).

live-05는 검증된 원본 투영 캐시·Depth 지지와 원본 detector를 현재 정책/codec/core로1173입력 비교했다. 고신뢰 검출 부재의 최장 구간3.600000054초로4초 조건 미달, release없음. road12 성공 원본은547입력의 RGB/Depth를 다시 처리했다. 비교 전용으로 기존 road12 경로에 새 정책을 적용한 반사실적 계산이며 실제 road12 선택을 활성화한 것은 아니다. 최대 소실5.400000080초지만 일부 과거 후보의 유효 위치·공간 근거 부족으로 HOLD다. 과거 실제 road12 성공 판정은 변경하지 않는다.

저장 입력은 원래 Ego 궤적을 따른다. 새 정책으로 차량이 실제 그 위치까지 주행했다는 증거가 아니다.

## 5. 집중검사 및 공식 종단

고유 **9개 최종 PASS**: 단위/선택6개 + 공식 경로3개. [단위 최종 로그](unit-final.log), [공식 경로 최종 로그](e2e-03.log).

- 안전한 마지막 위치·4초 소실, 새 검출 시 초기화, 여러 후보 모두 안전/세 번째 후보 미확인 구분.
- 경로 내부·미확인·접근 후보, 저신뢰 미관측 구간, 절단/가림·Depth 결손, stale·frame/time/session·codec 오류·전송 지연/중복의 HOLD/제동.
- 실제 운영 factory/callback→관측 생산기→strict codec→독립 core→단일 Controller→SR apply→다음-frame readback 연결.
- 정지1초,4초 소실 후 추가0.5초 확인. 합성 입력371에서 CLEARANCE_CONFIRM(4.0초),381에서 RESUME(4.5초),382 readback. 최초 목표0.05m/s 후 기존 Controller로 증가.
- 공식 정상/Controller/apply/readback **각664회·ACK1992**, 목적지 진행79.7811m에서 기존 허용오차 내1초 정지·최종 제동·정리 PASS. [완주 근거](complete-flow.json).
- 별도 재진입→정지→두 번째4초 소실→재출발, 이어서 Depth 무효화 시 제동: **각573회**, 두 번의 release와 최종 제동·정리 PASS. [반복 상태 근거](reentry.json).

외부 World·운동·센서 장면·버스는 합성이다. 실제 CARLA/DDS 지연이나 새 실제 주행 성공이 아니다. 마지막 소스 수정은 이전 정책의 `blocking` 진단과 새 정책의 차단 여부를 분리하는2개 대입문뿐이다. 해당 진단 단위검사 및 live-06 전체 재처리를 다시 확인했고 제어 명령/상태가 이전 계산과 동일하다. 이미 통과한 긴 합성 주행을 이 진단 변경 때문에 반복하지 않았다.

초기 공식 검사에서 peer/core 정책 선택 불일치로 정상 차단됐고, fixture 양쪽 선택을 일치시켰다. 두 번째 fixture는7.9 경계의 부동소수점 오차로 소실이 생성되지 않아 중단하고7.8에서 검출이 사라지는 연속 장면으로 수정했다. 생산 측정 기준은 완화하지 않았다. 비교 스크립트의 private import 누락, 구 manifest의 예상된 source-set 거부 로그도 보존했다. 기존 정책이나 실제 원본 오류로 소급하지 않는다.

## 6. 실행 준비·보존 상태

현재357개 운영 manifest: 기존354개 중3개 수정·351개 동일,3개 신규. 관련 검사1개 신규. [현재 검토용 manifest](source-manifest.json). Python compile/import·정책 설정 결속·관련 PowerShell 구문·구 manifest 거부 PASS. 공통 Controller/ROS2 DDS/codec 구현/SR tick·apply/`scenario_pedestrian_trial.py`/종료 경로는 변경하지 않았다. 목표20km/h·25km/h 주의·road19/lane−1/80m·횡단44m·정상/Abort0.2초·guard0.05초는 유지한다.

Git index SHA-256: `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9`. reset/clean/stash/commit/push 없음. 과거 소진 명령·승인·Run 변경/재사용 없음. README/HANDOFF는 과거 바이트를 보존해 최신 기록만 앞에 누적한다.

**다음 실제시험 BLOCKED.** 실제원본의 미확인 후보 해소와 기능 비교 조건을 충족하지 못했으므로 새 Run을 만들지 않았다. Windows 현 포트/PID/WSL/디스크/방화벽/WER 조회·UAC도 실행하지 않았다. 정적 검사나 과거 복원 기록을 현재 환경 PASS로 간주하지 않는다. 향후 실제시험 준비가 가능해지면 최종 선택·source/helper를 새 Run에 결속하고, 실행 직전 조회 및 Apply/Restore를 각각 표시하는 사용자 진입을 준비해야 한다. 네이티브 크래시는 사전 정적 검사로 보장할 수 없다.

이번 결과는 **새 선택형 실험 정책 구현 및 합성 종단 완료**다. 실제 저장 데이터의 저신뢰 후보를 안전하게 무시할 근거는 확보하지 못했다. 신뢰도 기준을 낮추거나 이를 모두 배경으로 단정해서 READY를 만들지 않았다.

[종합 기계 판정](assessment.json). **새 Run 없음·실행 명령 없음·CARLA 실제 실행0.**
