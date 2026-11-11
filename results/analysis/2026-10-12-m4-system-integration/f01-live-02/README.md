## 2026-11-09 F01 실제 진입 — 주행 전 NPC 기하 검사 차단

**F01_ACTUAL_STARTED_PRE_DRIVE_GEOMETRY_BLOCKED / NOT_PASSED / M4_INCOMPLETE.** 사용자 PowerShell로 새 Run `m4sr-live3-8229d92fe8b64a79acbc2538b41bf023`을 실행했다. 22:13:57 KST Launcher 필수 포트/진입 gate PASS, WSL 기동1·UAC Apply1 exit0/readback PASS·CARLA/SR 실제 진입을 확인했다. 사용자 직접 실행 경로의 진입은 통과했으며 Codex sandbox 정책이 변경됐다는 뜻은 아니다. 이전 폐쇄 Run/승인은 재사용하지 않았다.

최초 실패는 준비 중 `src/autonomy/adapters/scenario_pedestrian_trial.py:85`의 `F01_NPC_INVALID_GEOMETRY`이다. 동일 snapshot의 along/lateral/speed/footprint gap/z 유한성 또는 abs(z)>1 검사에서 중단됐다. 실제 실패 값은 예외 전 기록되지 않아 어느 항목인지 UNKNOWN이며 z 원인으로 단정하지 않는다. actor_preparation=ACTOR_CREATED/ready=false, actual_driving=NOT_EXERCISED. 모델 로드는 READY였지만 추론0, 정상 요청/확인/소비/ACK0·원격 core 미생성이다. RGB/Radar 위험 인식·정상 제어·실제 감속·1초 정지·관측 소실 후 유지 모두 NOT_RUN이다.

안전 Abort full-brake는 frame106343→106344에서 readback 일치, 18.065476ms로 기존0.2초 이내다. 이는 제동 명령 확인이며 물리 정지 성능이나 F01 위험 대응 성공이 아니다. runtime/SR exit1·서버exit0·인지worker exit0·소유 runner 종료 확인, 신규 Actor잔존0·동일World/settings/weather/view 복원 PASS·map load0·종료 기록의 CARLA 프로세스/포트0이다. UAC Restore1 exit0·방화벽 Persistent/ActiveStore 및 WER 독립 원복 PASS. holder exit0이나 22:19:53 KST 최종 배포판 기록은 Running으로 WSL 완전종료는 NOT_VERIFIED다. 현재 PC 상태를 추가 조회했다는 주장이 아니다.

기존 평가기 final-result.json은 NOT_PASSED 원문 보존. 결과 확인에서는 운영 코드/속도/검사 변경·재실행·새 Run·추가 실행·Git index 변경0이다. 이 Run은 종료됐으며 재사용/자동 재시도 금지. 다음 최소 작업은 저장 근거로 NPC 기하 검사의 좌표/높이 의미와 관측 누락을 오프라인 확인하는 것이며 이번에 자동 수정·재시험하지 않았다.

원본: `results/m4/m4sr-live3-8229d92fe8b64a79acbc2538b41bf023/result.json`, 같은 폴더 `final-result.json`, `world-restoration.json`; `results/m4/m4sr-live3-8229d92fe8b64a79acbc2538b41bf023-checks/supervisor-result.json`; `results/analysis/2026-10-12-m4-system-integration/f01-live-02/prepare-attempt-01/`의 launcher-preflight/run-once/execution-closed/restored-readback/network-result 기록. 아래 준비 당시 원문은 보존한다.

---

# F01 목표4·상한5 — 사용자 PowerShell 단일 실행 인계

상태: **MANUAL_OFFICIAL_ENTRY_PREPARED / ACTUAL_NOT_RUN / M4_INCOMPLETE**.

새 Run: `m4sr-live3-8229d92fe8b64a79acbc2538b41bf023`. 이전 차단 Run/승인/소진 영수증은 재사용하지 않았다. 현재 직접 실행 요청은 direct-user-instruction.md에 원문으로 기록하고 SHA-256으로 새 승인 초안에 결속했다. 최신 완료 운영 소스/config/script 346개와 일치하며 운영 코드는 변경하지 않았다. 기존 delivery writer로 helper 6개 및 메타데이터를 생성했다. 검사를 반복하지 않았다.

## 사용자가 실행할 단일 명령

`POWERSHELL_COMMAND.txt` 전체를 현재 사용자 Windows PowerShell에 붙여 넣는다. 확인된 PowerShell 7.6.9 실행 파일을 사용하며 실행 정책 변경 옵션은 없다. 기존 관찰 준비 조건을 직접 확인할 때만 OBSERVE를 입력한다. 현재 observation_ready=false이고 관찰 면제는 없으며, per-run release writer가 사용자 확인 후 기존 write_new/validate/verify_delivery/write_uac_notification으로 새 pending 승인을 발행한다. 이 writer는 프로세스·WSL·CARLA를 시작하지 않는다.

실제 진입 호출은 기존 `scripts/invoke_m4_live3_preparation.ps1 -RecordDirectory <이 폴더>/prepare-attempt-01 -Execute` 1회이다. 기존 `invoke_m4_scenario_session.ps1 -LauncherPreflightOnly` 포트/승인/소스 gate, diagnostics 경로, helper claim, WSL holder·현행 주소/의존성·import, UAC Apply, 공식 session -Execute, SR/서버 정리, finally의 UAC Restore·독립 readback 및 holder 정리를 그대로 사용한다. 조회 실패를 통과로 바꾸지 않는다. Codex가 외부 PowerShell/UI를 대신 실행하지 않는다.

UAC는 사용자가 직접 Apply/Restore 각 최대1회 승인한다. 기존 CARLA TCP/UDP 규칙의 172.29.80.1↔172.29.86.81, 2000–2002, EdgeTraversal Block 및 CARLA 전용 WER Type1/Count2에 한정하고 동일 Run 백업으로 원복한다. 실제 현재 주소 불일치나 필수 gate 실패 시 기존 경로에서 중단한다. 전체 창을 종료하거나 중간 강제중단하지 않는다. 실패 후 같은 명령/준비/Run을 반복하지 않는다.

## 평가와 실제 상태 구분

명령은 공식 실행이 반환된 뒤 실제 runtime result.json 및 supervisor-result.json이 모두 있을 때만 기존 `scripts/finalize_m4_scenario.py --run-id <새 Run>`을 호출한다. 실제 RGB/Radar 위험·원격 정지·readback·감속·1초 정지·관측 소실 후 정지 유지는 기존 TrialEvaluation/finalize_result 판정이며 합성 성공으로 대체하지 않는다. Windows/WSL 원복은 execution-closed.json, restored-readback.json, network-result.json의 별도 실제 결과로 보고한다. 파일 부재는 원복 PASS가 아니다. entry exit0도 단독 성공 근거가 아니다.

현재는 사용자 실행 전이므로 정식 Launcher0·포트 조회0·WSL/UAC/CARLA/SR/DDS0·실제 감지/제동/정지 NOT_RUN·원복 NOT_EXERCISED이다. 정상/Abort0.2초·guard0.05초·2m·기존 Controller·전역20km/h를 보존했다. actual Run 실행, 재시도, 테스트 재실행, Git add/commit/push를 수행하지 않았다.

파일 생성 중 per-run writer의 PreparedEndpoint 접근 오류가 1회 있었고, 폴더/Run 생성 전에 중단됐다. 새 writer만 .config 접근으로 수정했다. file-preparation-error-01.txt를 보존하며 실제 실행 실패나 실제 재시도로 세지 않는다.
