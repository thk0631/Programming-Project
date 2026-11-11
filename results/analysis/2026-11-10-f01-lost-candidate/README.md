# F01 road19 — 소실 후보의 무기한 HOLD 수정

**ROAD19_SINGLE_TRIAL_PREPARATION_READY / FOCUSED_OFFLINE_PASS / ACTUAL_NOT_RUN / M4_INCOMPLETE.**

live-05 `m4sr-live3-69adc78ee1a344d9901827464ec681fa`의 실패 원본과 최신 미커밋 354개 소스에서 시작했다. 운영 3파일 변경, 351개 동일. Git index SHA-256 `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9` 보존. 새 실제 주행이나 WSL/CARLA/SR/DDS/UAC 실행은 하지 않았다. 이번 READY는 **road19 단일시험 준비** 판정이다. 실제 자동 재출발·목적지 성공이나 road12 새 정책 재현 성공을 뜻하지 않는다.

## 최초 원인과 프레임

추가 후보 H5의 마지막 검출 입력은 **103840**, 최초의 지속적인 소실 차단은 **103841**이다. 기존 `PathDeparture.observe()`는 이전 후보 전체가 현재 후보에 연결되어야 통과했다. 연결되지 않은 후보를 `previous`에 계속 넣고 확인 시간을 초기화했으며, 마지막 안전 위치와 현재 Depth 공간으로 그 후보를 해소할 경로가 없었다. `PATH_CANDIDATE_LOST_OR_ASSOCIATION_UNKNOWN`이 103841~104760에서 계속 유지됐다.

콘솔의 frame은 다음-frame readback 시각이다. 사용자 출력의 **103801 / 103841 / 103861**에 해당하는 판단 입력은 **103800 / 103840 / 103860**이다. 따라서 콘솔에서 CLEARANCE_CONFIRM을 본 직후, 다음 입력 103841부터 소실 차단이 시작된 것이다. 이는 이전 Run 결과를 혼동한 것이 아니다.

| 판단 입력 → readback | 수정 전 | 수정 후 |
|---|---|---|
| 103800 → 103801 | PERSON_CLASSIFICATION_AMBIGUOUS / HOLD | 동일 HOLD |
| 103840 → 103841 | CLEARANCE_CONFIRM, 주 후보 lateral 최소 6.697m | 새 관측 연결 확인 / HOLD |
| 103841 → 103842 | 소실 H5 때문에 HOLD 초기화 | H5의 경로 공간 근거 유지, CLEARANCE_CONFIRM |
| 103851 → 103852 | HOLD / target 0 | 0.500000007s 확인 후 RESUME / target 0.05m/s, throttle > 0 |
| 103860 → 103861 | HOLD | RESUME / target 0.50m/s |
| 마지막 104760 | released=false | 저장 입력 재처리에서는 released=true |

## 후보별 근거

아래 번호는 **추적 가설 번호이며 실제 사람 수나 신원 번호가 아니다**. H1~H4는 초기 불충분한 위치 관측과 이후 겹치는 관측의 이력이다. 같은 실제 객체일 수 있으나 신원을 확정하거나 하나로 강제 병합하지 않았다.

| 가설 | 최초 검출 | 최초 3D 위치 근거 | 마지막 검출 | 최종 위험 상태 |
|---|---:|---:|---:|---|
| H1 | 103662 | 103820 | 104760 | 현재 관측, 경로 밖 |
| H2 | 103670 | 103828 | 104760 | 현재 관측, 경로 밖 |
| H3 | 103679 | 103839 | 104760 | 현재 관측, 경로 밖 |
| H4 | 103686 | 103686 | 104760 | 현재 관측, 경로 밖 |
| H5 | 103693 | 103762 | 103840 | 소실, 마지막 경로 밖 근거 + 현재 경로 공간 확인으로 해소 |

H5의 마지막 RGB bbox는 `[356.894, 387.154, 369.071, 416.238]`, confidence 0.54773이다. Depth 표본88개 중 근거리 일관 표본36개, 수직 범위0.705m, bbox 가로/세로 지지비96.96%/71.45%다. 기존 ±0.65m range 대역 및 ±0.4m 투영 여유를 포함한 경로 좌표는 **s44.410~46.511m, lateral8.718~10.502m**다. 1.5m 경로 반폭에 대한 최소 이격은7.218m이다. 9회의 위치 관측에서 불확실성 허용폭 내 비접근 경향을 유지했다. 마지막 국소 변화율은 약−0.072m/s로, 이를 실제 접근/이탈 속도나 보행자 신원으로 확정하지 않는다.

H5가 차지할 수 있는 마지막 종방향 구간에 추가2m 여유를 둔 **s42.410~48.511m**를 현재 Ego 센서 위치와 Depth prefix로 대조한다. live-05의 Ego progress21.768m, 전방 기준2.45m, prefix26.8m는 s51.018m까지 근거를 제공한다. 화면 소실 자체나 시간 만료로 해제한 것이 아니다. 실제 사람인지 배경 오검출인지, 소실 후 객체가 실제로 어디에 있는지는 **UNKNOWN**이다.

후보별 모든 frame의 bbox·Depth 지지·좌표·불확실성·이동 경향·마지막 안전 근거·현재 위험 구간·차단 여부는 `live05-replay.json`에, 요약과 전이는 `replay-assessment.json`에 있다. 도로 안 소실/미확인/연결 모호성 가설은 근거 없이 해제하지 않는다.

## 운영 변경

| 파일 | 변경 |
|---|---|
| `src/autonomy/pedestrian_resume.py` | 마지막 객체 근거와 현재 경로 공간 근거를 분리한 유한 가설 메모리. 2회 이상 경로 밖 비접근 관측, 추가2m 여유, 현재 Depth 공간 연속0.5초를 요구. 미확인·위험·부족한 공간·stale/gap은 차단. 모호한 연결은 소실 가설을 지우지 않으며 재진입은 target0. 상태 진단을 strict reply에 연결. |
| `src/autonomy/adapters/pedestrian_clearance.py` | 후보별 Depth 표본 수·지지비·불확실성 진단 추가. 센서 실장·projection·prefix 판단은 그대로. |
| `src/autonomy/adapters/scenario_pedestrian_trial.py` | 적용/다음-frame readback 후 실제 메모리 차단 이유와 후보 상태를 기록. 측정 사유와 제어 차단 사유를 분리. |
| `tests/test_f01_lost_candidate.py` | 직접 영향 집중검사7개. |

경로/속도/차체/센서 factory와 callback/RGB·Radar·Depth/독립 core와 단일 Controller/ROS2 DDS/SR 단일 tick·적용 권한/0.2초 정상·Abort 및0.05초 guard/정지1초/안전확인0.5초/제동거리/목적지1초/Q·원복은 기존 구성이다. GT 보행자 위치, NPC 완료 상태, 시나리오 사람 수는 온라인 판단에 추가하지 않았다. 기존 관찰 프로그램이나 새 카메라를 연결하지 않았다.

인증은 현재 유한 주행 공간에 대한 것이며 소실 객체의 미관측 위치를 CLEAR로 선언하지 않는다. 재출발 후에도 전방 Depth 제동거리 제한과 새 위험 제동을 계속 적용한다. 이미 지나간 경로 구간은 향후 직선 주행 구간과의 교집합이 비어 있음을 구분한다.

## 검증 결과와 한계

- live-05 전체 **1173개** RGB·Depth·저장 person 입력을 운영 producer→strict request codec→독립 core→Controller로 재처리했다. 원본 센서2346파일 SHA-256 재확인. 초기 producer 지면 안정화2입력 이후 **후보 좌표/Depth prefix 등 clearance 전체가 기존 저장값과 일치**했다.
- 위험 또는 경로 침범 **61개 입력 모두 target0**, 현재 위치 미확인 3개 입력도 HOLD. 재출발 확인0.5초 및103851 양의 목표/명령 확인. 원래 기록의 실제 물리 정지와 새 명령에 따른 물리 재주행은 구분한다.
- **집중검사 고유7개 PASS**. 두 현재 후보가 안전해도 세 번째가 미확인/경로 안/접근 중/여유 부족/단일 관측/Depth 범위 밖이면 HOLD한다. Depth 축소·무효·시간 불연속, 관측 소실, 새 재진입, stale·session 혼합, 응답 지연/중복/잘못된 상태 소유자 및 종료 제동/정리를 확인했다.
- 공식 sensor factory/callback→strict codec→독립 core/Controller→SR 적용/다음-frame readback→목적지1초: **각494회 / ACK1482**, 첫 재출발 시 이미 소실된 후보의 유효 공간 인증 확인. 전진→신규 위험→감속/정지1초→연속 확인/재출발→80m 목적지 정지→종료 제동·정리 PASS. **외부 World·픽셀/Depth renderer·차량 운동·Bus는 합성이며 실제 물리/DDS 성능 판정이 아니다.**
- 직전 road19 554입력은 이전 검증된 원본 projection을 재사용해 변경 상태/core를 확인했고116840에서 해제했다. road12 547입력은 과거 성공을 보존하되 새 정책에서 **재출발을 재현하지 못했다**. 초기 미확인 소실 가설 및 1회만 측정된 추가 가설의 해소 근거가 부족하다. 이 비교는 새 정책의 보수적인 HOLD 차이를 기록한 것이며 road12 기능 재현 PASS가 아니다. 저장된 Ego 움직임은 새 정책의 반사실적 주행 결과로 해석하지 않는다.
- 초기 검사에서 진단 tuple의 strict JSON 거부를 발견해 list로 변환했다. 가까운 복수 가설의 모호한 연결 보완도 부정 사례로 확인했다. 초기 종단 fixture의3.5m 순간이동은 위험 소실 가설을 남겨 차단됐으므로 연속 관측 이동으로 수정했다. 별도 소실 후보가 Depth 범위 밖인 fixture의 HOLD도 유지했고, 긍정 종단 사례는 실제로 공간이 관측되는 배치로 구성했다. 이력 로그는 보존한다. 안전조건을 낮춰 통과시키지 않았다.

## 새 실행 준비와 원복

live-05 recovery-01 원본 `RESTORE_AND_INDEPENDENT_READBACK_PASS`, exit0, **2026-11-10 18:11:56 KST** 확인. 과거 Restore 취소 원본은 유지하며 원복을 반복하지 않았다. 현재 Windows 상태를 다시 확인했다는 뜻은 아니다.

PowerShell 9개 parse, 실제 승인검사 함수 메모리 검증,60초 확장 거부, 관리자 로그/finally 경로 결속, `ValidateRecordPathOnly`의 한글 경로 검증 PASS. Apply/UAC는 실행하지 않았다. 필수 파일·Python import/compile·road19 설정·354 source/helper6/entry SHA 결속·미소진 상태 PASS. 사용자 진입 시 **OBSERVE 전에 새 읽기 전용 프로세스/포트/디스크/WSL inventory/방화벽/WER/소스 검사**를 수행하고 실패하면 중단한다. WSL 실제 import와 통신은 OBSERVE 후 공식 준비 경로에서 검사한다. 실제 프레임/센서·DDS 지연·물리 제동·실제 목적지는 다음 시험의 확인 항목이다. RenderThread 크래시가 절대 없다고 보장하지 않는다.

- 새 Run: `m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809`
- 고정 manifest: `verified-source-final.json`
- manifest 파일 SHA-256: `c6140de118d6c0706100027074927447baeb95137cb3910945664badc75f16fd`
- helper manifest SHA-256: `018c3ed31c798eda821e0c8fdabcfc73d6d08b16b2d280b69769f58536c28f29`
- 승인 대기 초안만 생성. OBSERVE 게시/claim/실제 자원 시작 모두0. 소스 변경 시 새 결속 필요.

일반 Windows PowerShell:

```powershell
& 'C:\Users\USER\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\powershell\pwsh.exe' -NoProfile -File 'C:\Users\USER\OneDrive\Desktop\2026-2-2\프로그래밍프로젝트-Codex\Codex\results\analysis\2026-10-12-m4-system-integration\f01-road19-live-06\observe-once.ps1'
```

새 읽기 전용 검사 후 **OBSERVE**를 정확히 입력한다. UAC Apply와 Restore의 **예**를 각각 확인하고, 원복 완료까지 콘솔을 열어 둔다. 자동 재시도는 없으며 한 번만 실행한다. 안전상 중단이 없으면 재출발 직후 Q로 끝내지 않고 목적지 완료까지 관찰한다. 최대60 simulation초, Q/Ctrl+C는 기존 제동·정리 요청이다. 서버 사망 시 원본 오류와 Actor/World 원복 검증 불능을 별개로 기록한다.
