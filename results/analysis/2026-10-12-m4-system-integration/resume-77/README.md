## 2026-11-02 — 재개77: 정지표적 위험→원격정지 ACTUAL_FAILED

Run `m4sr-live3-2a35ad833bd14f33a572e0c957cc4379`. R76 운영소스292개·테스트14·helper6 유지, 재구현/과거61검사·R75재주행0. 명시적 사용자 승인으로 공식 단일흐름만 수행했고 준비/실행 중 병행분석Python0. 실제 계수: {"new_risk_count": 0, "actual_cycles": 20, "controller_step": 20, "consume": 20, "normal_apply": 20, "normal_readback": 20, "phase_ack": 60, "positive_final_throttle": 0}.

실제 .2초 주기최대104.462972ms/위반0, UNKNOWN 이유로 양의base2.777777778→0 제약20회. RISK0의 원인은 중복 bbox의 모호성 제외로 구역내 지지점이 없었기 때문(CONFIRMED); 정책변경 없이20요청 상한에서 Abort제동37.563748ms 확인. 정상RISK완료는 FAIL. 첫 파생분석의 Abort시작키 오류와 지지점전체0 과도한 assertion은 원본 보존 후 analysis-02에서 수정, 운영변경/actual재시도 없음. 자세한 최초오류는 ROOT_CAUSE/FIRST_ERROR 참조. 다음은 저장근거로 중복 가설과 실제객체 중첩을 구분하는 producer 연결의 최소 보완이다.

Windows=RESTORED_READBACK_PASS, Apply/Restore exit=0/0, 서버exit=0, holderexit=0, 최종WSL=Stopped. 실제 World/Actor/제동·시간 판단과 최초오류는 아래 R77 FINAL_ASSESSMENT·원본 참조. 실행하지 못한 단계는 NOT_RUN이며 프로세스 종료를 World복원으로 간주하지 않는다. 실제재시도0, 소스동결 전후동일, Git/Notion/설치0.

R75 실제FOLLOW 성공·R76 실패 원본 유지. 이번 범위는 기존 정지표적의 센서표면 RISK→원격 정지에 한정한다. 실제 교차차량/보행자 이동회피·CLEAR/이탈·자동재출발 NOT_RUN, M4 INCOMPLETE. 근거: `results/analysis/2026-10-12-m4-system-integration/resume-77/` FINAL_ASSESSMENT.json·cycle-timing.json·preservation.json 및 package/CARLA_M4_R77_CONFLICT_REMOTE_STOP_EVIDENCE.zip.

---


세부 판정:
```json
{
  "status": "CONFLICT_REMOTE_STOP_NOT_PASSED",
  "run_id": "m4sr-live3-2a35ad833bd14f33a572e0c957cc4379",
  "utc": "2026-11-02T12:16:36.954136+00:00",
  "checks": {
    "official": false,
    "new_risk": false,
    "base_speed_reduced": false,
    "exact_normal_counts": true,
    "no_positive": true,
    "ack": true,
    "windows": true,
    "wsl": true,
    "resources": true,
    "source_unchanged": true,
    "strict_cycle": true
  },
  "official_status": "NOT_PASSED",
  "profile": "conflict_stop_diagnostic_v1",
  "scope": "Stationary lead surface RISK to remote stop only",
  "actual_cycles": 20,
  "controller_step": 20,
  "consume": 20,
  "normal_apply": 20,
  "normal_readback": 20,
  "new_risk_frames": [],
  "new_risk_count": 0,
  "unknown_count": 20,
  "reused_count": 10,
  "positive_final_throttle": 0,
  "phase_ack": 60,
  "timing_seconds": {
    "cycle_begin_to_end_ack": {
      "n": 20,
      "min": 0.07659854100000985,
      "mean": 0.08249843970000086,
      "p50": 0.0799670960000185,
      "p95": 0.08903881189998517,
      "p99": 0.10137813998001433,
      "max": 0.10446297200002164,
      "over_0_2_s": 0
    },
    "request_created_to_consume": {
      "n": 20,
      "min": 0.029834841999957007,
      "mean": 0.03627045989999829,
      "p50": 0.03515834999996059,
      "p95": 0.03923759000003601,
      "p99": 0.05718868360003339,
      "max": 0.06167645700003277,
      "over_0_2_s": 0
    },
    "publish_to_reply_receive": {
      "n": 20,
      "min": 0.013225033999958669,
      "mean": 0.016300683749997803,
      "p50": 0.01618456999997875,
      "p95": 0.018553745600004844,
      "p99": 0.018948346720026734,
      "max": 0.019046997000032206,
      "over_0_2_s": 0
    },
    "core_receive_to_process": {
      "n": 20,
      "min": 0.00017304699997566786,
      "mean": 0.0006719329499958349,
      "p50": 0.0007242349999785347,
      "p95": 0.0009376165999981367,
      "p99": 0.0009467913200012389,
      "max": 0.0009490850000020146,
      "over_0_2_s": 0
    },
    "core_compute": {
      "n": 20,
      "min": 0.010830355999985386,
      "mean": 0.012592885499995533,
      "p50": 0.01237621500001751,
      "p95": 0.017288532899959817,
      "p99": 0.017474016979975887,
      "max": 0.017520387999979903,
      "over_0_2_s": 0
    },
    "request_intervals": {
      "n": 19,
      "min": 0.1686462170000027,
      "mean": 0.27374531773684013,
      "p50": 0.35076627600000165,
      "p95": 0.36701773000000343,
      "p99": 0.3742196596000133,
      "max": 0.37602014200001577,
      "over_0_2_s": 11
    }
  },
  "cycle_deadline_recurred": false,
  "terminal": {
    "binding": {
      "run_id": "m4sr-live3-2a35ad833bd14f33a572e0c957cc4379",
      "session_id": "m4sr-live3-2a35ad833bd14f33a572e0c957cc4379",
      "world_id": 4927861270583210163,
      "ego_id": 112,
      "core_config_sha256": "aba891cc11050502c5f1de7e360896f8612be27453230823e7253282c159b31c"
    },
    "epoch": 20,
    "frame": 110576,
    "request_id": "request-20",
    "abort_s": 337.96392895,
    "deadline": 338.16392895,
    "reason": "CONFLICT_EVIDENCE_LIMIT_NOT_MET",
    "status": "CONFIRMED",
    "error": null,
    "clock": {
      "timestamp_s": 265.6737384572625,
      "frame": 110577
    },
    "command": {
      "steer": 0.0,
      "throttle": 0.0,
      "brake": 1.0,
      "stamp": {
        "source": "derived",
        "timestamp_s": 265.6737384572625,
        "frame": 110577,
        "valid": true
      }
    },
    "api_returned": true,
    "tick_used": true,
    "readback": {
      "event": "CONTROL_CONFIRMED",
      "request_clock": {
        "timestamp_s": 265.6737384572625,
        "frame": 110577
      },
      "readback_clock": {
        "timestamp_s": 265.7237384580076,
        "frame": 110578
      },
      "expected": {
        "throttle": 0.0,
        "brake": 1.0,
        "steer": -0.0
      },
      "actual": {
        "throttle": 0.0,
        "brake": 1.0,
        "steer": 0.0
      },
      "flags": {
        "hand_brake": false,
        "reverse": false,
        "manual_gear_shift": false
      },
      "gear": 0,
      "reason": "LATCHED_EMERGENCY:CONFLICT_EVIDENCE_LIMIT_NOT_MET",
      "matched": true
    },
    "confirmed_s": 338.001492698
  },
  "terminal_brake_seconds": 0.0375637479999682,
  "startup": {
    "anchor_s": 330.70221903,
    "legacy_deadline_s": 332.70221903,
    "owner_deadline_s": 873.912834344,
    "legacy_startup_prepare_2s_met": true,
    "elapsed_s": 1.858115716000043
  },
  "first_response": {
    "anchor_s": 331.042626304,
    "legacy_deadline_s": 333.042626304,
    "deadline_s": 873.912834344,
    "status": "SUCCESS",
    "elapsed_s": 1.4927040919999968,
    "legacy_first_request_2s_met": true
  },
  "runtime_errors": [
    "CONFLICT_STOP_EVIDENCE_NOT_COMPLETE"
  ],
  "runtime_exit": 1,
  "core_exit": 0,
  "inference_exit": 0,
  "server_exit": 0,
  "apply_exit": 0,
  "restore_exit": 0,
  "holder_exit": 0,
  "new_actor_remaining": [],
  "initial_actor_count": 111,
  "final_actor_count": 111,
  "world_restored": true,
  "world_id": 4927861270583210163,
  "map_calls": 0,
  "initial_wsl": "Stopped",
  "immediate_wsl": "Running",
  "final_wsl": "Stopped",
  "source_changed_during_execution": false,
  "force_termination": false,
  "budget": {
    "wsl_new": 1,
    "carla": 1,
    "sr": 1,
    "peer": 1,
    "core": 1,
    "inference_worker": 1,
    "apply": 1,
    "restore": 1,
    "retries": 0,
    "driving_attempts": 0
  },
  "limits": [
    "No crossing vehicle avoidance, pedestrian actual, moving braking distance, clearance or automatic restart validated.",
    "R75 remote FOLLOW actual remains a separate preserved success; M4 is INCOMPLETE.",
    "GT stays independent safety/evaluation. Zone is fixed scenario test geometry, surface support is measured.",
    "This limit-triggered Abort brake was confirmed; normal success termination was not reached."
  ],
  "actual_verdict": "ACTUAL_FAILED",
  "final_windows": "RESTORED_READBACK_PASS",
  "wsl_initial": "Stopped",
  "wsl_immediate": "Running",
  "final_related_processes": [],
  "final_ports": [],
  "actual_retry": 0,
  "r75_remote_follow": "PREVIOUS_ACTUAL_PASS_PRESERVED",
  "m4": "INCOMPLETE"
}
```

실행직전 source/config/test는 pre-execution-snapshot-final/, helper는 pre-execution-helpers-final/. actual-evidence-manifest.json에 같은 시도의 원본 경로와 SHA256을 기록한다. package/INTEGRITY.json과 누락 목록은 실제 ZIP 생성 후 확정한다. 이전 전체ZIP·설치본·모델은 복사하지 않는다.
