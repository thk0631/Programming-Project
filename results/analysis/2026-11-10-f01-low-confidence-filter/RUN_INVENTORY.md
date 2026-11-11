# F01 과거 Run 전수 목록

원본 센서의 정상 제어 요청 전부 재처리했다. 준비 차단·센서 입력 없음은 PASS로 대체하지 않는다.

| Run ID | 원본 상태 | 센서 행 / Depth 행 | 재처리 구분 |
|---|---|---:|---|
| `m4sr-live3-29c992c79f63409db8841aee9bcfebfa` | FAILED_OR_INCOMPLETE | 18 / 0 | EARLY_RGB_RADAR_ONLY_NO_4S_DEPTH_CONTRACT |
| `m4sr-live3-4e95b6f8bbf14540a2753572652e1789` | RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP | 1173 / 0 | EARLY_RGB_RADAR_ONLY_NO_4S_DEPTH_CONTRACT |
| `m4sr-live3-8229d92fe8b64a79acbc2538b41bf023` | FAILED_OR_INCOMPLETE | 0 / 0 | NO_SENSOR_INPUT |
| `m4sr-live3-5cf38f461dac4398b312085fe799a319` | FAILED_OR_INCOMPLETE | 0 / 0 | NO_SENSOR_INPUT |
| `m4sr-live3-df27149f99d94c99b6aa18e53b1a1766` | NO_RUNTIME_RESULT | 0 / 0 | NO_SENSOR_INPUT |
| `m4sr-live3-3db62883c45648fe85a06abddd62f009` | NO_RUNTIME_RESULT | 0 / 0 | NO_SENSOR_INPUT |
| `m4sr-live3-97d74f453bc44d30b6d0b000b1060309` | NO_RUNTIME_RESULT | 0 / 0 | NO_SENSOR_INPUT |
| `m4sr-live3-b72c88deedc7499380155eba410cb7c2` | RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP | 565 / 565 | RGB_DEPTH_CORE_AVAILABLE |
| `m4sr-live3-6075b106a94e44338b65035ed2f03dae` | RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP | 585 / 585 | RGB_DEPTH_CORE_AVAILABLE |
| `m4sr-live3-8a7b66a86d6840f3a3cdcbf98d222361` | RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP | 549 / 549 | RGB_DEPTH_CORE_AVAILABLE |
| `m4sr-live3-460fdb05aeaf43e4bbfa1d0c265073cf` | NO_RUNTIME_RESULT | 0 / 0 | NO_SENSOR_INPUT |
| `m4sr-live3-12dcf6ae6f864246b0584a21c967a485` | NO_RUNTIME_RESULT | 0 / 0 | NO_SENSOR_INPUT |
| `m4sr-live3-48f735d6ef4d429886d67ec2b09cca9e` | RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP | 556 / 556 | RGB_DEPTH_CORE_AVAILABLE |
| `m4sr-live3-0bbb32806c3544c499a38521fc2d43ed` | NO_RUNTIME_RESULT | 0 / 0 | NO_SENSOR_INPUT |
| `m4sr-live3-69adc78ee1a344d9901827464ec681fa` | RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP | 1175 / 1175 | RGB_DEPTH_CORE_AVAILABLE |
| `m4sr-live3-bd241b726c0c4ea7b9cfba59d4356809` | RUNTIME_COMPLETED_PENDING_EXTERNAL_CLEANUP | 466 / 466 | RGB_DEPTH_CORE_AVAILABLE |
| `m4sr-live3-2fe1b6429fde46b5ada14a7852fe4ff5` | PERMISSION_BLOCKED_NO_RUNTIME_RESULT | 0 / 0 | NO_SENSOR_INPUT |

## 별도 정적 관찰 실패

- `f01-env-77a31757f56a42098fc8c9ca10d12ff0`: CLEANUP_NOT_VERIFIED, 완료 station 0; 주행 입력으로 사용하지 않음.
- `f01-env-0f01c7e876b44fee93fbe0653f73798e`: CLEANUP_NOT_VERIFIED, 완료 station 0; 주행 입력으로 사용하지 않음.

## 저장 검사·합성 결과 목록

아래는 발견한 검사 목록이며 모두 재실행했다는 뜻이 아니다. 직접 영향 31개 최종 PASS와 실제 입력 5,070프레임 재처리는 README의 별도 근거를 따른다.

- `tests\check_f01_admin_handoff.ps1`: 0 Python 사례
- `tests\check_f01_admin_recovery.ps1`: 0 Python 사례
- `tests\check_f01_admin_streams.ps1`: 0 Python 사례
- `tests\check_f01_live_entry.ps1`: 0 Python 사례
- `tests\check_f01_observation.ps1`: 0 Python 사례
- `tests\check_f01_resume20.ps1`: 0 Python 사례
- `tests\check_f01_resume20_handoff.ps1`: 0 Python 사례
- `tests\check_f01_road19_entry.ps1`: 0 Python 사례
- `tests\test_f01_geometry_preparation.py`: 6 Python 사례
- `tests\test_f01_last_valid_4s.py`: 9 Python 사례
- `tests\test_f01_live_entry.py`: 6 Python 사례
- `tests\test_f01_lost_candidate.py`: 7 Python 사례
- `tests\test_f01_low_confidence_filter.py`: 11 Python 사례
- `tests\test_f01_observation.py`: 8 Python 사례
- `tests\test_f01_observation_recovery.py`: 8 Python 사례
- `tests\test_f01_official_flow.py`: 6 Python 사례
- `tests\test_f01_p1e_combined.py`: 7 Python 사례
- `tests\test_f01_path_risk.py`: 6 Python 사례
- `tests\test_f01_reachable_memory.py`: 7 Python 사례
- `tests\test_f01_recovery.py`: 7 Python 사례
- `tests\test_f01_resume20.py`: 10 Python 사례
- `tests\test_f01_road19.py`: 6 Python 사례
- `tests\test_f01_route_space.py`: 3 Python 사례
- `tests\test_p1c_p1e_f01_flow.py`: 5 Python 사례

원본 관련 분석 폴더와 결과별 해시는 f01-inventory.json의 analyses/saved_cases에 있다. 초기 센서 수집 17행은 대응 제어 요청이 없어 새로운 제어 결과를 만들지 않았다.
