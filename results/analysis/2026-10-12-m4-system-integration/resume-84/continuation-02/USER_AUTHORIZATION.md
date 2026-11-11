# Current user direct approval — R84 continuation02
첨부한 R84 후속 지시문대로 기능 개발을 계속하세요.
R84 전용 CARLA 기본 depth 카메라 1대 추가와 필요한 센서 생산기·RGB 신호·새 DDS 계약·원격 판단·적용 프로필의 구현 및 집중 검증을 직접 승인합니다. 기존 RGB/Radar와 R83 성공 경로는 유지하세요.
조건 충족 시 새 Run/Session의 실제시험 1회와 필요한 준비·설정 적용·종료·원복을 직접 승인합니다. 정차·제동 상태의 depth 취득·보정 확인과 자연 녹색 대기를 같은 Run에 포함하세요.
Town02/ClearNoon,junction188,Ego1/NPC1,기존센서+depth1. Ego최고3km/h,접근<=.6m/s,재출발<=.3m/s,target.5m,실제.5~2m,정지선/교차로진입금지. NPC최고10km/h,횡단40sim초.1600요청/80sim초,전체600wall초/정리20초,먼저도달상한. 정상/Abort.2초,guard.05초. WSL/CARLA/SR1,peer/core/worker각1,UACApply/Restore각1,독립원복.자동재시도0. 전역UNKNOWN유지,지역이동권한분리,현재RISK정지우선,정상양보상태만1회해제,Abort/fault해제금지. 필수UAC/도구권한외관찰준비질문금지. 신호강제녹색/주기변경/설치/Git/Notion금지.종료후범주ZIP.
