# 개발 성과·보존 색인

**FUNCTIONAL_DEVELOPMENT_PAUSED / F01_FUNCTIONAL_SUCCESS_LIVE10 / M4_INCOMPLETE**

2026-11-11 KST. 이번 작업은 기록·보존만 수행했다. 기능 개발·정책 변경·회귀검사·원본 재처리·CARLA/WSL/UAC 실행은0회다. 새 실행 명령이나 승인은 발급하지 않았다.

먼저 [상세 인수인계](HANDOFF.md)를 읽는다. 같은 내용은 `docs/PROJECT_HANDOFF_2026-11-11.md`에도 있다.

live10 `m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa`: 보행자 감속·1초 정지→안전 재출발→79.750851m 목적지·1초 정지 **실제 성공**. 최고22.185067km/h,25이상0. 원본 `DEBUG_INCOMPLETE / formal_pass=false`는 유지한다. 종점 이후 `STALE_COMMAND_BEFORE_APPLY` 및 DDS/worker 종료 확인 실패는 보류한다.

선택형 one-shot 정책은 첫 정상 재출발 완료 후 새 보행자/재진입을 포함한 보행자 전용 정지를 비활성화한다. 단일 횡단 CARLA 실험용이며 일반 보행자 안전성 PASS가 아니다. 독립 Depth·freshness·DDS/ACK·readback·Abort·목적지 보호는 유지한다.

## 읽을 파일

- `HANDOFF.md`: 구조·전체 기능 성과·실제/합성 구분·live03~10 이력·정책 제한·미해결 문제·재개 조건.
- `F01_FUNCTIONAL_SUCCESS_LIVE10.json`: 원본을 고치지 않고 별도로 확정한 실제 기능 성과.
- `EVIDENCE_INDEX.json`: 실제 Run과 오프라인 자료의 경로·source manifest·SHA-256.
- `current-source-manifest.json`: 현재 운영359개 전체 파일 목록·해시. live10 완료 소스와 모두 일치.
- `preservation-verification.json`: 운영 코드/설정·HEAD/index·원본 해시 및 기존 문서 본문 보존 확인.
- `documents-before/`, `git-before/`: 변경 전 문서 바이트와 HEAD/index/status/binary diff 사본.
- `prior-archives-verified.json`: 기존 정책 보존 ZIP의 변하지 않은 해시.
- `archive-catalog-final.json`, `SHA256SUMS.txt`: 아래 보존본과 최종 인수인계 ZIP의 최종 해시.

## 보존본

각 ZIP 내부의 `PRESERVATION_MEMBER_MANIFEST.json`과 옆의 `.manifest.json`에 원경로·크기·파일별 SHA-256이 있다. 작성 후 ZIP를 다시 열어 모든 내부 파일의 내용 해시를 검증했다. 원본도 다시 해시 대조했으며 문서는 선두 기록만 추가하고 원문 전체를 보존했다.

| 보존본 | 원본 파일 수 | ZIP bytes | SHA-256 |
|---|---:|---:|---|
| `FUNCTIONAL_DEVELOPMENT_PAUSED_BASELINE.zip` | 30,362 | 351,400,974 | `4468b0eae6bcd00fc529416db78909b8cab017628999e39ddec7836eaf0c5fa3` |
| `ACTUAL_m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361.zip` | 1,182 | 1,494,306,279 | `c8501ed6f3e38626ad8d800d28398af405d687dfc108e5bc5a7b6c353dbb930a` |
| `ACTUAL_m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e.zip` | 1,196 | 1,141,219,198 | `91c765c2157705dd00d9c4bb162e318f599b1a23ca00b37fe16e0b5595757089` |
| `ACTUAL_m4sr-live3-69adc78ee1a344d9901827464ec681fa.zip` | 2,433 | 2,439,374,109 | `32f5ebd5ed500858bcb214ee72076e14c740678b044393e4d082b697c596f3f9` |
| `ACTUAL_m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809.zip` | 1,016 | 964,549,391 | `b0bb94fc466f19cec56ed42cca66a1e6ca300d2e8f5871c6ef04af4873c5eacd` |
| `ACTUAL_m4sr-live3-fcaec198ed694bc5b524e1975aacc2d6.zip` | 859 | 852,027,602 | `67610d05be70179300d070fb22645a8751fd9f53d5f4431b27d744282e83b187` |
| `ACTUAL_m4sr-live3-4df0c5bf05ef436787611c32f3439570.zip` | 851 | 849,028,288 | `d05bf8017e5ca8fcbaa792ec17051803effbc8978a8803af6e0e057ca9857498` |
| `ACTUAL_m4sr-live3-19b8a7e68c9a4ab1ac54a1dbfd69ca1e.zip` | 1,100 | 1,118,718,004 | `7c00fc67223b171a20f331710b14042c520b12410b789d54ce2fc50ad854a659` |
| `ACTUAL_m4sr-live3-5b1c9b723ec24c6cada6bf5afe6340aa.zip` | 1,557 | 1,647,298,566 | `0004dde94693ce3a3f8501dd59195276226483e8310a5695fcf5db680e32481f` |

`FUNCTIONAL_DEVELOPMENT_PAUSED_HANDOFF.zip`에는 최종 문서·검증·manifest·현재359개 운영 소스·Git 인수인계 사본이 들어간다. 그 해시는 `SHA256SUMS.txt`에 있다. 대용량 원본은 위 개별 ACTUAL ZIP에 있다. 모든 ZIP을 하나로 다시 중복 포장하지 않았다.

live04는 승인 전 중단으로 실제 runtime이 없으며 준비 기록은 baseline에 포함한다. 실제 `48f735…`는 폴더상 live03이다. 다른 초기 F01/P1A/P1C/P1E 실측과 과거 delivery ZIP은 원위치에 유지한다. 새 ZIP만으로 모든 과거 데이터나 외부 CARLA/ROS2 환경 전체가 복제되는 것은 아니다.

이 보존은 현재 저장장치의 파일 보존이다. OneDrive 원격 동기화·별도 장치 백업 완료는 확인하지 않았다. 복원 검토 시 새 빈 폴더에 풀고 manifest를 확인하며, 작업트리·Git index·옛 승인 위로 덮어쓰지 않는다.

향후 사용자가 개발 재개를 명시할 때만 현재 상태를 확인하고 진행한다. 신규 실제시험 전에는 당시 worker/DDS/포트·Windows/원복 상태를 새로 조회한다. 이전 Run/명령은 재사용하지 않는다.
