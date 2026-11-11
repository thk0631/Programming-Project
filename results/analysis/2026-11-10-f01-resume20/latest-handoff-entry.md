## 2026-11-10 F01 목표20 · 단일 Ego · 센서 확인 재출발/목적지 — 새 수동 실행 준비

**F01_RESUME20_OFFLINE_CONNECTED / MANUAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE.** 새 선택 `remote_pedestrian_resume20_v1`/`pedestrian_observed_resume_v1`/`autonomy.scenario.pedestrian_resume.v1`. Town02 road12/lane-1, 저장 s47~127 약80m: CARLA 출발(134.501373,105.448074), 횡단(90.501383,105.418144), 목적지(54.501392,105.393661). Ego1/walker1, monitor/배경 교통 없음. 기존 Launcher/SR/단일 World tick/원격 core/Controller/최종 적용 권한을 유지한다.

목표20km/h·25km/h 주의 기록, 횡단거리30~34m/속도4.5~6.944m/s/TTC4~7.6초에서 SR NPC가 lateral -3.5→+8.0m로 한 번 건넌다. RGB/Radar 위험 정지 후 센서 속도 정지1초, RGB 전체 box+Depth 몸체 범위의 반대편 이탈 및 현재 전방 공간을 .5초 연속 확인해야 재출발한다. 기존 packed Depth 생산 경로를 최소 재사용하며 GT/NPC 종료/관측 소실로 재출발을 허가하지 않는다. .2초 정상/.2초 Abort/.05초 guard·기존 Controller·옛 영구정지 F01은 보존한다. 다른 정지원인은 남고 재진입은 다시 정지한다. 같은 route progress로 목적지 정지까지 연결했다.

고유 **Python15+PowerShell9=24 최종 PASS**. 공식 factory/callback/관측→strict 독립 peer/core→단일 Controller→SR apply/readback/END ACK→위험 정지/이탈 확인/재출발/목적지→Q 종료/정리 **각563·ACK1689**. 합성 위험 속도20.064km/h, 최고20.844km/h, 진행79.780m/종점앞.220m·1초 정지, walker11.400m. 외부 World/센서 renderer/검출 backend/운동/Bus/시계는 대역이므로 실제 고속 인식·물리·DDS PASS가 아니다. 소실/모호/가림/Depth 무효/재진입/혼합·stale·중복/용량/DDS 오류/readback/상태 소유자 차단 및 옛 F01 27/ACK81·P1A/P1E 첫 요청·초기 준비·코어 종료 영향 회귀 PASS. 최종 콘솔 대조에서18m에 고정되는 투영 결함을 수정하고3개 직접 영향 검사를 재확인했다. 원본/초기 실패와 미게시 초안을 보존했다.

새 Run **`m4sr-live3-3db62883c45648fe85a06abddd62f009`**, source352/helper6, OBSERVE 미게시/claim/실행0. 사용자 실행 명령: `results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-02/POWERSHELL_COMMAND.txt`. 기존 일반 PowerShell→OBSERVE→필수 gate/UAC Apply→최대1회 실행→Q(콘솔 포커스)/60sim초→제동·정리/UAC Restore/독립 readback·평가기. Ego 뒤 추적 spectator5Hz, 인지 센서와 분리. 60sim초/1201요청·기존22GiB reserve. 무효 제어는 제동, 성능 위반은 기록/관찰 지속. 실제 외부 점유는 차량 생성 전 검사하며 무관 Actor/배포판을 제거하지 않는다. 실제센서/제동/기한/재출발/원복은 ACTUAL_NOT_VERIFIED다.

기존 운영21+기존 검사1 수정, 신규 운영/config5+검사3. 기준584개 중562개 동일, Git index/기존 미커밋/과거 원본 보존. 실제 CARLA/WSL/DDS/UAC 실행·Git 변경0. 미게시 준비 `f01-resume20-live-01`은 투영 보완 전 초안으로 SUPERSEDED이며 실행하지 않는다. [상세 범위·정확한 변경 목록·검사 원본·모델 한계·실행 인계](results/analysis/2026-11-10-f01-resume20/README.md). 전체 M4/실제20 F01 미완료, 이번 준비에서 종료한다.

### 이전 F01 실제 관찰 결과 추가 — 과거 준비 문구와 구분

Run `m4sr-live3-4e95b6f8bbf14540a2753572652e1789`의 저장 실제 결과는 **DEBUG_OBSERVATION_COMPLETED / F01_FUNCTIONAL_OBSERVED**, 정식 PASS 아님. Ego 약3.672m·walker 약6.086m, 신규 위험→물리 감속/1초 정지→소실 후 유지, 정상/Controller/apply/readback1171·ACK3513. 자동 재출발·완전 단방향 횡단·20km/h 성공 근거는 아니다. 소유 리소스/World/Windows 원복과 배포판 전체 상태는 기존 원본에서 별도 판정한다. 아래 준비 당시 ACTUAL_NOT_RUN 기록은 소급 변경하지 않는다. P1A20의 정속 유지 미달 및 기존 실패/보류 원본도 그대로 유지한다.

---

