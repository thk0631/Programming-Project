## 2026-11-10 13:08 KST 승인된 환경 관찰 — 실행 전 포트 조회 차단

사용자가 road19 우선/road0 조건부·CARLA 최대1회·주행/차량/보행자/SR/DDS/WSL0의 환경 관찰을 승인했다. 그러나 현 Codex 실행환경에서 필수 `GetActiveTcpListeners()` 읽기 전용 조회1회가 `ParentContainsErrorRecordException / ACCESS_DENIED`, exit1로 실패했다. ErrorActionPreference=Stop에서 첫 문장이 실패했으므로 뒤의 프로세스/실행파일 조회도 실행되지 않았다.

현재 도구 승인 정책은 granular/sandbox_approval=false다. 권한 상승 요청0·다른 조회나 실행 경로 우회0·자동 재시도0. 사용자 지시8에 따라 실행 전에 중단했다. 사용자 승인 부족으로 분류하지 않으며, 관리자 PowerShell이 반드시 필요한지나 Windows 접근 거부의 상세 원인은 이번 결과만으로 확정하지 않는다.

CARLA 서버/API·임시 센서·RGB/Depth 촬영·실제 주행 모두0. World/spectator/Windows 변경0, 이번 작업이 만든 원복 대상 없음(외부 현재 상태의 독립 원복 PASS가 아님). 운영 소스 수정0·Git index SHA256 `15107b02914ef129d04f269adacee9536c46e4a8d1180a9e58a500fe8463d0d9` 동일. 후보별 실제 스크린샷·Depth 관측·장애물 여부는 아직 NOT_OBSERVED, 도로 권장은 미확정이다. [차단 원본 기록](observation-preflight-blocked.json).

아래는 승인 전 조사 기록으로 보존한다.

---

# F01 다음 도로 후보 조사 — 환경 관찰 승인 대기

**SAVED_MAP_GEOMETRY_PASS / ROAD_NOT_SELECTED / ENVIRONMENT_OBSERVATION_REQUIRED / NEW_DRIVING_RUN_NOT_PREPARED.**

현재 F01 인지·Depth·정지/재출발·Controller·DDS·시나리오 선택은 변경하지 않았다. 새 실행 자원·주행 Run·실행 승인도 생성하지 않았다. 확인된 도로 환경에 결속해야 한다는 이번 지시 때문에 시야 미확인 후보를 운영 선택으로 승격하지 않는다.

## 기존 실제 결과 보존

Run `m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361`: 위험 인식·물리 정지1초·센서 확인 재출발은 관찰됐으나, 최종 progress50.320m/목적지잔여29.680m/Depth2m로 목적지 미도달. 정상 요청/readback547. DEBUG_OBSERVATION_COMPLETED, formal_pass=false. Q 종료·자원 정리·Windows 원복 PASS, WSL Running 별도 상태. 앞선 Run `6075b106a94e44338b65035ed2f03dae`와 이 Run의 원본은 변경하지 않는다. 이전 준비 완료 문구는 작성 당시 기록으로 보존한다.

## 후보 — 저장 지도 CARLA.Map 오프라인 재구성

지도 SHA256 `953c05f17def231239ffcadba3307628a82d0d335b67b4e29c3098f7aed1dd7d`. 서버/Client 호출 없음. 좌표는 **CARLA x,y,z(m)**이며 z=0은 지도 노면 기준이지 차량/walker 최종 spawn 높이가 아니다.

| 후보 | 주소 | 길이 | 방향 변화 | 판단 |
|---|---|---:|---:|---|
| 우선 관찰 | road19/lane−1, s3→83 | 79.999997m | 0° | 교차로 없음, 양쪽 보도. 실제 시야 미확인 |
| 반대 방향 | road19/lane+1, s83→3 | 79.999982m | 0° | 신호476(s4.350, orientation+)를 종점 직전 통과하므로 그대로 선택 제외 |
| 대안 | road0/lane−1, s5→85 | 79.997273m | 0.07805° | 작은 연결 곡률이 있는 거의 직선. 종점 앞 신호479 실제 정지 경계 추가 확인 필요 |
| 반대 방향 대안 | road0/lane+1, s85→5 | 80.002705m | 0.07805° | 지도 기하 후보, 환경 미확인 |

road19의 기준선 단일 직선은 s0~84.061815m, 도로 전체는128.160048m다. 출발/종점의 차체는 같은 도로/차로에 남는다. lane−1 진행에는 orientation+인 신호476이 대응하지 않는다는 정적 근거만 있으며 실제 신호/정지선 연결은 아직 조회하지 않았다.

road19/lane−1의 **잠정 배치**, 운영 선택 아님:

| 지점 | x | y | 비고 |
|---|---:|---:|---|
| 출발 | 55.659309 | 306.532379 | s3 |
| 횡단 중심 | 99.659307 | 306.547302 | 출발 후44m |
| 목적지 | 135.659302 | 306.559509 | s83 |
| 보행자 시작 | 99.658121 | 310.047302 | lateral−3.5, sidewalk−3 |
| 보행자 최종 목표 | 99.662018 | 298.547303 | lateral+8, sidewalk+3 |

양쪽 보도폭4m, 차로폭4m, shoulder0.3m. 기존 NPC action 연장점 lateral+9도 반대쪽 보도 내부다. 이는 정적 노면 구획이며 보도 위 가로등·나무·바위 및 실제 보행 가능성의 검증을 대체하지 않는다.

## 집중 확인 결과와 한계

- 후보4개에서 각각0.5m 간격161위치×기존 실측 Ego bbox8꼭짓점=1,288개 차체 위치 검사 통과. 교차로/다른 차로 진입 없음.
- 각각 횡단126위치×평면 envelope4모서리=504개가 저장 지도 차로/갓길/보도 합집합 내부. 양끝과 action연장점의 보도 유형 확인.
- 첫 검사에서 CARLA `LaneType.Any`가 넓은 보도 내부에서도 가까운 좁은 shoulder 중심을 선택해 False를 반환하는 오프라인 조회 문제가 드러났다. 최초 결과는 루트 candidates/checks.json에 보존. 보정 검사는 해당 횡단 단면의 실제6개 lane 폭 합집합으로 판정하고 경계 수치오차2mm만 허용했다. 운영 검사/안전정책 변경은 없다. 최종 결과는 `final/`에 있다.
- 기존 횡단 거리30~34m/속도4.5~6.944m/s/TTC4~7.6초 조건과44m 횡단 위치를 그대로 대입: 목표20km/h에서 요구11.6605m/가용16.3008m/모델여유4.6403m. 감속2m/s²·지연0.35초는 모델 가정이다. 25km/h는 주의 기록 기준이며20km/h의 제동 여유를25에서도 보장하지 않는다.
- 실제 Depth 시야·수목 간섭·횡단 공간 장애물은 **NOT_VERIFIED**. 기존 센서 mount/FOV/생산기 유지. 지도 통과를 센서 CLEAR로 쓰지 않는다.
- 기존24개/563주기 및 실제 성공 기능 전체 재검사0. 운영353파일 이번 변경0, Git index 동일.

## 시각 근거와 남은 결손

저장 `m1-route-inspection-gentle.json`의 상위5경로는 모두 road12이며 다른 inspection은 roads3/12/15다. 과거 센서 preview에는 나무·바위가 보이지만 해당 프레임의 후보 road19/road0 시야를 확정할 촬영 위치 결속이 확보되지 않아 후보의 환경 근거로 전용하지 않았다. 기본 spectator가 road19 부근에 있었다는 기록도 Ego RGB 촬영 위치와 같다고 가정하지 않는다. XODR objects21개는 Speed 표지이며 수목/바위/가로등 렌더링 형상을 담지 않는다. 확인한 파일과 후보를 기준으로 환경이 깨끗하다고 판정할 수 없다.

로컬 `Get-Process`에서 CarlaUE4/CarlaUE4-Win64-Shipping 일치 프로세스가 관측되지 않았다. 이는 포트나 원격 서버 부재 전체를 증명하지 않는다. 서버 시작·WSL·UAC·DDS·CARLA API 접속은 수행하지 않았다.

**필요한 다음 승인 범위:** CARLA 서버 최대1회, 주행 없이 road19 우선/road0 대안의 환경 관찰. 차량·보행자·SR·DDS·WSL0, 재시도0. 유한7위치의 실제 시야/Depth와 횡단 양쪽 보도 장애물을 기록한다. 관찰용 임시 카메라·spectator 변경이 필요하면 해당 소유 자원만 정리하고 시점을 복원한다. 상세 범위는 `environment-observation-scope.json`이며 승인상태false다. 외부 자원 점유 시 변경/강제종료 없이 중단한다.

환경 확인 뒤 도로를 선택하여 경로·배치·기하 계약만 연결하고 새 Run/소스 결속/사용자 OBSERVE·UAC 단일시험 명령을 만든다. **현재는 그 명령을 발행하지 않는다.** 도로 변경과 새 실제시험 준비가 완료됐다고 표기하지 않는다.
