# F01 수정판 사용자 단일시험

Run `m4sr-live3-4e95b6f8bbf14540a2753572652e1789`. 이 폴더는 **새 준비물**이며 아직 실행하지 않았다. `POWERSHELL_COMMAND.txt`의 전체 명령을 사용자 PowerShell에 한 번 붙여넣는다. OBSERVE 뒤 기존 UAC Apply/Restore를 승인하고 원복 출력까지 창을 유지한다. Q 또는 Ctrl+C 입력으로 기존 owner 정리 요청. 자동 재시도/이전 Run 재사용 금지.

목표4km/h/감독5km/h, Town02/40m/Ego1·보행자1·monitor1,60sim초 diagnostic 관찰. 실제 인지·판단·제동 유지, 성능 위반은 기록/관찰, 제어 무효는 제동 후 관찰. 실제시험은 이 사용자 명령에서만 시작한다.

[수정·집중검증·남은 실제 조건](../../2026-11-10-f01-recovery/README.md). 기존 공식 필수 검사 실패 시 주행하지 않는다. `approval-awaiting-operator.json`은 observation_ready=false이며 OBSERVE 이전에 승인 게시/claim은 없다.
