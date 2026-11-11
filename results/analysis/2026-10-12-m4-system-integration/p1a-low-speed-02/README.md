# P1A 10km/h 원격 목적지 주행 실제 결과 — 2026-11-07

**P1A_ACTUAL_LOW_SPEED_PASS.** Run `m4sr-live3-3872de9e2f694931a9c1821e842e9f4a`. Town02/ClearNoon road12/lane−1 약40m, 기존 원격 Controller를 통해 실제 39.751466m 진행하고 목적지 0.248535m 앞에서 정상 정지했다. 최고속도 GT 9.868978km/h / 센서 9.868472km/h. 센서·GT 속도0, 연속 1.000000015초/21표본 정지. 20km/h나 다른 기능의 성공은 아니다.

- 실제 DDS 정상 요청/응답·원격 Controller.step·consume·apply·다음frame readback **각367회**, phase ACK1101. frame61626~61992, 정상 제어구간18.35simulation초. 원격 proposal의 실제 양의 throttle 적용 337회.
- 제어주기 최대 0.106329초, .2초 기한 위반0. 요청측 생성→consume 왕복 최대 0.028867초. 시간측정은 각각 같은 프로세스 단일 monotonic 시계로 계산. 기존 제어/Abort.2초·guard.05초 변경0.
- Abort/fault 없음. 정상 종료 `ENDPOINT_STOP_CANDIDATE`의 최종제동 API/tick/readback 확인. 공용 이름 `ABORT_READBACK_OBSERVED`는 이 실행에서 kind=TERMINAL·abort_s=null이다. 비상 Abort 실제 성능을 검증한 것으로 확대하지 않는다.
- Actor 신규잔존0, 동일 World 11674020107778476178·지도전환0, 초기 settings/weather/관찰자 복원 실제 RPC PASS. SR(peer)/remote core/인지worker/CARLA 서버 exit0, 강제종료0. WSL holder STOP LF/exit0, 최종UbuntuStopped, CARLA프로세스·포트0.
- **원복 이력 구분:** UAC Apply1 exit0. 최초 Restore1은 취소 반환해 상위 wrapper exit1/원복대기였으며 원본을 보존했다. 사용자의 새 직접 요청 “다시 요청해줘. 실수로 잘못눌렀어”로 Restore전용 추가1회→exit0. 기존 before.json으로 복구하고 방화벽 양 Store·WER 독립 `RESTORED_READBACK_PASS`를 확인했다. 차량시험/WSL/서버 재실행0.
- 운영 코드 변경0, 기존30검사 재실행0, source323/helper6의 실행판 보존 및 실행 전후 해시 일치. Git HEAD/main/index·미커밋·직전 실패Run·R85보류판 보존. P1B·다른기능·Git commit/push0.

실제 명령: 공식 `scripts/invoke_m4_live3_preparation.ps1 -RecordDirectory results/analysis/2026-10-12-m4-system-integration/p1a-low-speed-02/prepare-attempt-01 -Execute`. 해당 Run과 승인 예산은 소진했으며 재실행하지 않는다. 원본 runtime `results/m4/m4sr-live3-3872de9e2f694931a9c1821e842e9f4a/result.json`의 `RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP` 및 원복취소 로그는 수정하지 않았다. 현재의 기능/복구 종합판정은 `assessment.json`, 기존 공식 판정함수 결과는 `official-functional-assessment.json`이다.

실행 당시 소스 `actual-source/`, 원본센서·DDS·Actor/World/서버 증거는 이Run의 `results/m4/` 세 폴더, 처음과 추가원복 증거는 `prepare-attempt-01/`과 `recovery-01/`에 있다. 범주별 ZIP과 전수 파일/해시는 `delivery/BUNDLE_INDEX.json`에 제공한다. 준비 당시 기록은 `preparation-readme.txt`로 보존했다.

다음은 별도 지시·승인 하의 P1A 20km/h 확대 여부 결정이다. 이번 작업에서 추가 시험은 수행하지 않는다. 이전 native tick/RPC 지연의 근본 원인은 UNKNOWN으로 유지한다.
