# 재개74 continuation-03 — 복구 실행 및 실제 무가속 3주기 PASS

복구 UAC 요청1회·관리자 자식 PID15036 exit0, 현재 독립 확인4/4·WER 초기 부재 PASS 후 기존 R74 실제시험1회를 수행했다.
**LIVE3_FUNCTIONAL_V2_3_OF_3_PASS**. 실제 step/consume/정상 full-brake apply/다음 frame readback 각3, phase ACK9.
Run: `m4sr-live3-4ed30fa37b8645f4a4ffda05ecc0c9a7`. 관찰은 NOT_CONFIRMED이며 기존 명시적 면제 경로를 사용했다.

## 실제 경로와 범위
공식 준비 writer와 함수 → WSL import/네트워크 → UAC Apply → 소유 서버 → 읽기전용 RPC → 창 표시 → SR/runtime →
실제 GNSS/IMU/RGB/Radar → DDS 원격 ScenarioCoreBridge → Controller.step → proposal consume → full-brake override → CARLA API → 기존 SR 다음 tick/readback → END ACK.
새 승인·Run/Session 및 source manifest를 결합했다. 과거 R73 승인을 재사용하지 않았다.
프로필은 기존 phase_brake_only_live3_functional_v2: CYCLE/요청10초, strict.2초 별도 계측, Abort.2초·guard.05초, runtime600초/정리20초 유지.

| 요청 | 입력 frame → readback frame | BEGIN→END ACK(ms) | 요청 생성→consume(ms) | DDS publish→reply receive(ms) | core 계산(ms) |
|---|---|---:|---:|---:|---:|
| request-1 | 114260 → 114261 | 65.968554 | 13.053519 | 5.724875 | 2.803382 |
| request-2 | 114261 → 114262 | 64.686513 | 13.092894 | 5.868928 | 3.076358 |
| request-3 | 114262 → 114263 | 57.987422 | 13.284005 | 5.780261 | 2.791414 |

위 시간은 저장 actual 로그에서 같은 프로세스 시계 내 차이로 재구성했다. 프로세스 간 monotonic 절댓값 차이를 통신 지연으로 해석하지 않는다.
3주기 모두 측정상 .2초 이하이며 CYCLE_DEADLINE 발생0. **strict 프로필을 별도로 실행한 PASS는 아니다.**
정상 종료 제동 API→다음 tick/readback 확인은 35.909986ms. Abort가 없었으므로 **Abort 제동 NOT_EXERCISED**.
준비/정상/terminal 제동을 분리했다. 전체 APPLICATION34회 중 양의 최종 throttle0, 모두 brake1이다. 원격 proposal throttle1은 적용되지 않은 원본으로 남았다.

## 센서·소스 검증
GNSS/IMU/RGB/Radar callback 각각7회. 입력 Ego frame114260/114261/114262는 실제 센서4-origin과 결합됐다.
lead 관측 frame은114259/114261/114261, age .05/0/.05초로 기존 freshness 계약을 유지한다. 114260/114262의 전방 결과는 기존 유효 관측 재사용이며 세 번의 새 RGB 추론으로 표현하지 않는다.
첫 실제 RGB 응답1.473523468초, 초기 PREPARE 관측1.765735180초. 새 인지 모델 실행/재추론은 시험에 포함된 기존 worker 외 추가0.
core의 READY 전 전체 source 검증1.315810292초, 종료 후1.301092857초를 기록했다. active 요청의 core receive→process_once 약0.248/0.654/0.255ms, 계산 약2.8–3.1ms.
R67의 checkpoint 위치가 실제 경로에 반영됐다. 과거 실패와 달라진 모든 조건을 통제한 실험은 아니므로 해당 변경만이 개선 원인이라고 확정하지 않는다.
운영290개와 테스트3개는 이전 검증본과 동일하고, helper6개도 실행 전후 일치. 새 운영 수정·테스트 재실행0.

## 정리와 원복
- RPC: 0.9.16/Town02 PASS, World ID8593303002402161950, readonly 응답0.060408956초. 기존240초 정책 뒤 조회됐다. native Windows Listen 판정은 NOT_CONFIRMED였으나 정확한 소유권과 실제 RPC 응답을 별도로 검증했다.
- A~E 동일 World ID, 지도 load/reload0. settings/weather/view 복원 PASS(위치·각도오차0). ClearNoon gate PASS.
- 새 Actor 잔존0. friction Actor는 등록 후 한 번 destroy. 전체 World Actor 수를0으로 주장하지 않는다(기존111개 유지).
- SR/runtime, peer/core, 인지worker, 서버, holder exit0. Context/IO 정리 PASS, 강제종료0, 관련 프로세스·포트잔존0.
- R73 복구용 UAC1회와 이번 시험 Apply1/Restore1은 별도다. 각각 exit0. 두 번의 복구에 독립 Store4/4·WER 부재 PASS를 남겼다.
- Ubuntu 최초Stopped → holder 종료 직후Running → 18:20:49 KST Windows 독립조회Stopped. STOP LF 정상. 배포판 강제종료0.

## 한계와 다음 작업
이전 R62/65/66/67/68/69/70/71/72/73 실패를 소급 변경하지 않는다. 재개74 continuation01/02 원복대기 판정은 당시 결과로 유지한다.
현재는 실제 센서 기반 **무가속 통신·계산·적용 경계** 성공이다. 원격 출력으로 가속·조향하는 FOLLOW는 이번 NOT_RUN, M4 전체 INCOMPLETE.
다음 작업은 별도 지시/승인 하에 원격 Controller 출력의 제한된 정상 FOLLOW 연결·시험 범위를 정하는 것. 이번 예산은 소진되어 추가시험0.
사용자 수동 Windows 복구는 더 필요하지 않다. 새 설치·Git commit/push·Notion·M3/M5 확장0.

## 근거/전달
assessment.json, official-live3-assessment.json, cycle-timing.json, world-boundaries.json, final-independent-resources.json,
recovery-admin-result.json/restored-readback.json, execution/prepare-attempt-01/, pre-execution-snapshot/, pre-execution-helpers/.
actual 원본은 results/m4/<위 Run> 및 -checks/-server, authority/budget 기록에 있다. actual-evidence-manifest.json에 전부 인덱싱했다.
기존 R74 수집 인덱스를 재사용한 통합 ZIP: package/CARLA_M4_R74_RECOVERY_AND_LIVE3_CONTINUATION03.zip.
CRC/각 파일 SHA-256 및 누락/제외 목록은 package/INTEGRITY.json와 _package/를 따른다. 과거 ZIP은 덮어쓰지 않는다.
