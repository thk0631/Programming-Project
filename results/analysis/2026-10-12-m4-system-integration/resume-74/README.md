## 2026-11-02 — 재개74 continuation-03: Windows 복구 및 실제 CARLA–ROS2 무가속3/3 PASS

**LIVE3_FUNCTIONAL_V2_3_OF_3_PASS**. Run `m4sr-live3-4ed30fa37b8645f4a4ffda05ecc0c9a7`. R73 복구 전 새 조회 미복구 확인 후 신규 복구 UAC1회(PID15036 exit0), 독립 Store4/4·WER 부재 PASS. 이어 미사용 R74 단일시험을 공식 경로로 수행했다. 실제 센서→DDS→원격 Controller.step→consume→CARLA full-brake apply→다음 frame readback 각3, phase ACK9. 양의 최종 throttle0. 입력114260~114262→readback114261~114263.

BEGIN→END ACK 65.968554/64.686513/57.987422ms, 요청생성→consume 약13.05~13.28ms. CYCLE_DEADLINE 재발0. 실행 프로필은 functional_v2(10초); strict.2초는 측정상3/3 충족일 뿐 별도 strict 실행 PASS가 아니다. Abort NOT_EXERCISED; 정상terminal 제동35.909986ms 별도 확인. 기존 유효 전방 관측 재사용(age.05/0/.05초)을 유지했으며 새 RGB 추론3회로 표현하지 않는다.

RPC0.9.16/Town02, World8593303002402161950 A~E 동일·load/reload0·ClearNoon·settings/weather/view 복원 PASS, 신규Actor0. runtime/core/인지worker/서버/holder exit0·Context/IO PASS·강제종료0·관련프로세스/포트0. 시험 Apply/Restore 각1회 exit0·독립원복4/4 PASS. Ubuntu 최초Stopped→holder직후Running→후속독립Stopped. 기존290 운영소스/3테스트·6helper 동결 확인, 새 운영수정·재검사0.

관찰 NOT_CONFIRMED/명시적 면제 유지. 과거 실패·PARTIAL 원본/V1/V2/미커밋 보존. R74 실제예산 소진·재시도0, 원격 가속/FOLLOW 이번NOT_RUN, M4 INCOMPLETE. 다음은 별도 지시·승인 하 원격 출력의 제한된 FOLLOW 연결/시험. 사용자 수동복구 불필요.

근거: `results/analysis/2026-10-12-m4-system-integration/resume-74/continuation-03/`의 README.md, assessment.json, cycle-timing.json, preservation.json. 통합ZIP은 같은 경로 package/CARLA_M4_R74_RECOVERY_AND_LIVE3_CONTINUATION03.zip, 최종크기/해시/CRC/누락은 package/INTEGRITY.json. 추가 실제 실행 없음.

---

Current assessment: continuation-03/assessment.json. Root assessment.json remains historical.

# 재개74 이어가기 01 — 파일 문맥 수정 / Windows 원복 대기 PARTIAL

실제 정상0/3, step/consume/apply/readback/ACK 모두0. 새 WSL/UAC/CARLA/SR/DDS/인지 실행0.
기능진단 v2·strict0.2초는 NOT_RUN, Abort제동 NOT_EXERCISED, CYCLE_DEADLINE 미검증.
2026-11-02 17:20:14 KST 독립 조회에서 R73 두 방화벽규칙의 두 Store 및 앱별 WER는 아직 원복되지 않았다.
현재 승인은 재개74 합계 실제1회 조건부 범위이며 미사용이다. 복구 완료 전 새 자원/actual Run 발급0.

## 수정 및 확인
- tests/check_m4_r74_pipeline.ps1: Get-R74FileContextText + Render-OfflineText. 전체 명령 치환 안에 들어간 실제 변수 AST를 원본 파일 문맥으로 치환한다. 작은따옴표 리터럴은 보존하고 확장문자열은 표현식으로 처리한다.
- tests/check_m4_r74_pipeline.py: 실행 전 테스트 사본/해시, 실제 호출argv·시각·exit 기록, 관찰 미확인 면제 fixture. 운영 소스290개는 R73 post-execution manifest와 동일하며 새 운영결함 수정은 없다.
- tests/check_m4_r74_context.ps1: 제공되지 않은 REVIEW_REFERENCE 검증기 대신 만든 국소 검사. 현지 원문 해시 f333014320de275e70b8400bf6f48772dcd71604500460c1d9d83224e95f311d 일치. PowerShell7.6.5에서 실제 run-once 호출의 수정전 Join-Path 빈 Path 재현, 수정후 정확한 helper 경로 반환. 한글/공백/따옴표/문자리터럴 4사례 PASS.
- 연결사례: R71/R73 저장 RPC 각각 일반 관찰 fixture 2 PASS + observation_ready=false/NOT_CONFIRMED·동일Run 면제 fixture 2 PASS. 합계 이번8사례 PASS. 전체49/65/80 재실행0.
- AGENTS.md에 관찰 재질문 금지·정식 OS권한 유지·시도별 PARTIAL 포함 진단ZIP 규칙을 추가했다. 관찰을 true로 꾸미지 않는다.

## 도달 경계와 한계
공식 delivery/metadata/notification writer → 실제 approval/source/Launcher Plan 함수 → 실제 run-once/invoke-admin helper 본문 → 실제 session 실행 본문 → 실제 RPC 판정/창 consumer → 공식 dispatch writer/argv → 실제 Python argparse/approval/validate_preparation까지 연결했다.
UAC/Windows readback/네트워크/서버·RPC 요청/native 창/프로세스 시작은 명시적 외부 포트 대역이다. 사전 WSL 수집 루프 전체나 Linux Bash 실행, 실제 rclpy Context, SR/CARLA native 동작을 검증했다고 주장하지 않는다. Runtime 시작 직전에 의도적으로 멈추며 session/entry exit1이 예상값이다; harness exit0과 구분한다. 원본 saved RPC의 값은 보존하되 fixture Run/PID/시각은 별도 재결합된 대역이며 새 실행증거가 아니다.

정적 문맥누락과 현지 동일식 실패는 CONFIRMED. 과거 rehearsal06의 최초 전체 caught stack은 없으므로 그 오류의 직접 인과는 LIKELY로 남긴다. 01~06 최초 오류와 이전 ZIP은 수정하지 않았다.

## 남은 한 가지
사용자가 기존 R73 before.json에 연결된 관리자 PowerShell 원복 명령을 실행해야 한다. 명령은 채팅에 Set-Location 포함해 직접 안내했다. 독립 비교 전 actual 차단. 복구 후 현재 승인 범위의 새 실제폴더/manifest를 고정하고 기존 v2 단일시험으로 이어간다; 이미 사용한 R73 승인은 재사용하지 않는다.

## 부분 패키지
package/CARLA_M4_R74_PARTIAL_CONTINUATION01.zip. 원본과 현재코드/테스트/설정 및 호출·오류·인덱스·누락 포함. 실제실행 없음으로 센서/DDS/명령 raw는 NOT_CREATED. ZIP은 로컬 생성물이며 채팅 첨부나 새 성공판정이 아니다.

이전 결과: rehearsal01~06, 앞선 검토 ZIP은 과거 단계 그대로 보존한다. 최신 상세는 continuation-01/을 따른다.
