# 재개75 — 실제 원격 Controller 기반 제한 FOLLOW PASS

**REMOTE_FOLLOW_LIMITED_ACTUAL_PASS**. Run `m4sr-live3-5e473b51dedf4c3d8830c7b4f473a6d5`.
실제 원격 Controller.step/consume/양의 throttle apply/다음 frame readback **각167회**, phase ACK501.
정상 CRUISE39 + FOLLOW128을 모두 포함했다. 실제 전진 **6.886383m**, 주행 GT 최고 **8.513208km/h**,
최소·최종 GT 범퍼 gap **3.109620m**, 충돌0. 최초 실제 실행 오류 없음, 정상 종료 및 전체 원복 PASS.

## 구현과 소유권
별도 `remote_follow_limited_v1`/`REMOTE_FOLLOW_LIMITED` 승인 경로를 추가했다.
기존 R74 brake-only의 final throttle0/brake1 및3주기 종료를 유지한다. 기존 v2의10초 주기를 원격 주행에 사용하지 않는다.
정상 주기 .2초, Abort 제동 .2초, guard .05초, PREPARE2초 및 승인된 초기 준비 관측 정책을 보존한다.
한 SR tick owner/Actuation writer, 독립 원격 ScenarioCoreBridge/Controller를 사용했다. 원격 core는 proposal만 반환하고 CARLA를 호출하지 않는다.
현 GNSS/IMU4-origin·RGB/Radar LeadSelection이 DDS 입력이며 GT는 안전 veto와 평가 전용이다. local Controller fallback0.
sealed 권한·Run/Session/World/Ego·source/hash·단일사용 범위를 그대로 확인한다.
수정 파일/함수10개는 IMPLEMENTATION_NOTES.md, 변경 전 원문은 before-source/, diff는 implementation.diff.
Controller/PI/센서/모델/공식SR/원본XOSC/WeatherGate 알고리즘 변경0.

## 실제 주행 근거
입력117520~117686 → 다음 frame117521~117687, 정상167개 모두 원격 proposal와 최종 API 명령 일치(기존 steer 부호변환/float32 제외).
각 요청 step1·consume1·ACK3. 최종 명령에 안전 veto가 개입한 정상 요청0. 실제 양의 throttle167회.
초기 gap9.997271m. 정상 입력 마지막 progress6.879837m, terminal 제동 다음snapshot까지6.886383m.
GT 최고8.513208km/h, 센서 최고8.483643km/h. 준비 첫snapshot의 수직 낙하3D속도2.45m/s는 주행 최고속도에 섞지 않았다.
기존 정상 정지 조건(센서·GT≤.2m/s 연속1초)을21표본/1.000000015초 충족했다.
해당 구간 마지막 센서 .115662m/s/GT .109978m/s, 정상 FOLLOW 감속은 양의 throttle 감소로 이루어졌고 정상 brake>0 명령은0회다.
이후 정상 terminal full brake API→다음SR tick/readback **37.187578ms**, GT .001216717m/s, gap3.109620m.
정상 정지 후보 발생은 FOLLOW_ACTIVE 이후8.350000124초. 18초 만료 경계는 이번 actual 미실행이다.
전체 APPLICATION198/CONTROL_CONFIRMED197에는 초기 arm·준비·terminal가 포함되며 정상167과 구분한다. 초기 arm 제동의 별도 다음-frame확인 부재를 정상명령 누락으로 바꾸지 않는다.

## 시간 계측
| 항목 | 평균 ms | p95 ms | 최대 ms |
|---|---:|---:|---:|
| BEGIN→END ACK | 60.581330 | 65.730997 | 70.288349 |
| 요청 생성→consume | 13.042993 | 13.524811 | 17.759526 |
| DDS publish→reply receive | 5.786150 | 5.916190 | 10.120239 |
| core receive→process_once | 0.380548 | 0.826109 | 0.998352 |
| core 계산 | 2.620617 | 3.054376 | 8.979415 |
| 연속 요청 발행 간격 | 214.273230 | 286.330307 | 324.996356 |

정상 CYCLE .2초 위반0, CYCLE_DEADLINE0. R74와 달리 이번 remote profile의 실제 strict.2초 계약이다.
**연속 요청 발행 간격은 별개**:166개 중83개가 .2초 초과(최대324.996356ms). 센서/인지 PREPARE가 포함되는 phase 계약이며 실시간 wall-clock20Hz를 검증했다고 주장하지 않는다.
SR simulation dt는 .05초다. 같은 프로세스 monotonic 차이만 계산했다. 다른 프로세스 시계 차이를 일방 통신 지연으로 사용하지 않았다.
첫 실시간 RGB응답1.490605초, 초기 PREPARE1.761219초(모두 기존2초 관측 이내).
core/peer 전체 소스 검증은 READY 전·자원close 후 각 PASS; request 처리에서는 반복하지 않았다. R67 변경의 단독 인과를 입증한 비교실험은 아니다.
Abort 미발생/NOT_EXERCISED, 정상 terminal 제동을 Abort actual 검증으로 대체하지 않는다.

## 센서와 정리
GNSS/IMU/RGB/Radar callback 각171, 저장 RGB169프레임(117518~117686). 기존 freshness 내 전방 관측 재사용을 유지했으며167개 새 추론으로 표현하지 않는다.
같은 실행의 초기/최고속도/정지hold RGB를 presentation/에 무손실 디코딩했다. 원본 BGRA와 SHA가 제공되고 새 모델 추론0, 화면 동영상은 미녹화다.
RPC0.9.16/Town02, World3040864637875519956 A~E 동일, 지도 load/reload0, ClearNoon PASS.
settings/weather/view 실제 복원 PASS(위치·각도 오차0). 신규Actor0, 초기111개와 최종111개 ID집합 일치.
중간 cleanup snapshot의 Actor잔존과 최종 empty 판정을 분리했으며 마찰Actor 단일정리 계약을 유지했다.
runtime/peer/core/인지worker/서버/holder exit0, Context/IO PASS, 강제종료0, 관련프로세스·포트0.
UAC Apply PID5512 exit0 / Restore PID18284 exit0. 기존 방화벽 두규칙의 Persistent/Active4항목과 앱WER부재 독립확인 PASS.
Ubuntu 최초Stopped→holderSTOP LF exit0 직후Running→19:11:05KST 별도Windows조회Stopped. 전체배포판 강제종료0.

## 검사·오류 기록·보존
집중 고유16 PASS(Python11, helper2, 실제 PowerShell승인함수3). 대규모 재검사0.
최초 실행 도구 자동검토는 프로세스생성 전에 거부했으며 직접 사용자 승인을 받은 후 자원을 처음 시작했다. 실제 WSL/CARLA/SR/주행 각1회, 자동재시도0. 관찰 NOT_CONFIRMED·명시면제 유지.
사후 분석01은 commands.jsonl의 같은frame 메타행(command=null)을 정상명령으로 중복 집계해 assertion이 발생했다. 실제 writer의 normal_sensor_control 구분을 적용한 분석02 성공; 로그/원본/실행 판정은 덮어쓰지 않았다.
사후 CIM 읽기 조회는 제한환경에서 접근불가였고 공식 읽기권한으로 재조회 성공했다. 새 시스템변경/실제 실행 재시도가 아니다.
운영290소스/사용테스트4/helper6 실행전후 불변. 변경전/실행본/사후 분석판본을 분리하고 V1·과거V2·R73실패·R74PASS·미커밋을 보존했다.
새 설치/Git commit·push/Notion0. 실제 승인소진, 추가시험0.

## 범위와 다음 기능
이번은 Town02/ClearNoon 정지 선행차 한 조건에서의 실제 ROS2 원격 FOLLOW 성공이다. 재개28 direct PASS와 재개74 brake-only PASS 및 과거실패는 각각 당시 범위로 유지한다.
M4 전체 INCOMPLETE. 20/35km/h·동적 선행차·교차차량/보행자·측후방 CLEAR·일반도로 안전성은 이 결과로 완료 처리하지 않는다.
다음 단일 기능 작업은 **기존 M3 교차차량·보행자 관측 producer를 원격 코어 입력 계약에 연결**하는 것이다. 필수 관측 없는 CLEAR/가속은 계속 차단하며 실제시험은 별도 승인한다.
M5에는 이번 Run을 정지선행차 원격실행1건의 근거로 보존하되 전체 환경A/B 성공률이나80% 구현률을 임의로 계산하지 않는다.

## 통합 전달물
package/CARLA_M4_R75_REMOTE_FOLLOW_EVIDENCE.zip 한 개에 실행전 snapshot·현재소스·diff·검사·직접승인·모든 실제 raw·센서RGB·정리·문서를 포함한다.
파일별 인덱스/누락/제외와 CRC·SHA검증은 package/INTEGRITY.json 및 ZIP의 _package/에 기록한다. 이전ZIP은 로컬 그대로 보존하고 중복압축하지 않는다.
