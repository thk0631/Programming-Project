# 지표 정의·분모·검증 수준

| 지표 | 계산/출처 | 단위와 해석 |
|---|---|---|
| 실측 최고속도 | 해당 실제 Run의 확인된 GT속도 표본 최대×3.6 | km/h. GT는 독립 평가값이며 온라인 동적인지 입력으로 썼다는 의미가 아님 |
| 진행거리 | 저장 route projection 기반 `progress_m` | m. Euclidean 변위·차량 주행 누적거리와 혼용하지 않음 |
| 목적지 잔여거리 | 원본 endpoint의 `gt_remaining_m` 또는 sensor_remaining_m | m. live10 원본은0.249145625m, 표시상80−79.750851=0.249149m와 수 μm차이는 실제 route길이79.999997m 때문; 발표에는 약0.25m 권장 |
| 물리 정지 유지 | speed≤0.2m/s,유효표본의 simulation timestamp 연속 차이 | s.21개 표본을1초로 무조건 가정하지 않고 원본duration 사용 |
| 20km/h 도달 | GT속도≥20 최초 확인 | 첫4.900000073simulation초. 정속성공 아님 |
| 정속 유지 | 19~21km/h 대역 연속3.0초 요구 | P1A20최장0.200000003초로 미달 |
| lead 최소간격 | 해당 P1E 실측 평가 `minimum_gap_m` | m. 최소3.27746954; 센서/GT·차체 기준은 원본계약 유지 |
| 제어주기/readback/ACK | 공식 메시지·적용 횟수 | 주행횟수 아님. full07 1651주기/4953ACK은 한 합성 흐름 |
| 실제시도1 | 각 실제 assessment.actual_attempts/actual_count | 각 Run의 시도이며 전체 성공률 분모가 아님 |
| 25km/h 이상0회 | live10 734개 확인된 readback 중 속도≥25 표본수 | 관측된 표본 범위. 연속시간 또는 미래 모든 주행의 보장 아님 |
| offline unsafe_resume=0 | 당시 저장입력 및 명시된 경로위험 판정 기준에 대한 재계산 | ground-truth 정확도/미검출률/모든 보행자 안전보장 아님 |

## 기준 시점 및 최신 외부 상태

- 최신 공식 통합 소스 목록은366개, full-07 합성PASS. 이전 live10 실제 성공 소스는359개로 별도 manifest에 결속되어 있다.
- 통합 실제 주행은 이 패키지 기준 NOT_RUN이다. 과거 결과파일의 `ACTUAL_ENTRY_BLOCKED`는 생성 당시 기록이며 그대로 보존한다.
- 사용자가2026-11-11T03:51:15Z(12:51KST)에 실행한 읽기 전용 Windows조회는Source366·디스크·프로세스·포트·방화벽/WER PASS였다. `wsl --list --verbose`는Ubuntu-22.04 Stopped로 보고됐다. 이것은 ROS2/ScenarioRunner 의존성 probe나 실제시험 승인·실행 결과가 아니다.
- 최신 사용자의 Windows 조회는 과거 접근거부·디스크미달 기록보다 뒤의 관측이다. 과거 미달을 현재 미달로 표현하지 않는다. 이 자료 수집에서 외부 환경을 다시 조회하지 않았다.
- 새로운 실제 통합 Run ID·승인·실행명령을 이 패키지에 만들거나 넣지 않는다.
