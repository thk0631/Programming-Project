# 원본·대용량 자료 보존 및 제외 인덱스

전체 원본 경로·크기는 `inventory/*.csv`, 보존ZIP/영상 목록은 `large-archives.csv`, 게시사본의 원본·정제 SHA는 `../development-history/publication-source-map.csv`에 있다. 저장소 루트 기준 상대경로로 추적하며 로컬 원본은 그대로 보존한다.

모든 remote_status=NOT_UPLOADED는 **이번 동기화 시도의 신규 업로드가 없음**을 뜻한다. 과거커밋에서 동일 파일이 존재했을 가능성을 부정하지 않는다. R80 로컬 ignored 목록에 있던 경로도 원격에 올라간 것으로 계산하지 않는다. 수정시각만으로 개발일을 확정하지 않았다.

HASHED_DURING_PUBLICATION은 이번 사본작성시 읽은원본 SHA다. RECORDED_NOT_REHASHED는 기존manifest의기록으로 현재원본재해시확인이 아니며 UNKNOWN_NOT_REHASHED는 해시근거미확보다. 전체85.6GB를 다시 해싱하지 않았다. 같은 해시 참조는 확인 가능한 동일내용만 연결한다.

현재원격권한·공개범위·Release/LFS용량을확인할수없어 대용량ZIP/원시RGB/Depth/영상/dump의게시없음. 작은성공·실패로그/설정/README/manifest와발표용미디어사본을준비했지만원시전체보존업로드를대체하지않는다. 341개 archive/video 목록은 중복파일을포함하며고유실험횟수가아니다.

복원하려면 해당 source-manifest와보존ZIP의내부목록을대조하여별도폴더에푼다. 없는 소스를 manifest만으로 복원가능하다고주장하지않는다. 원본은민감정보/사용승인/외부코드가포함될수있으므로Release전에개별공개정제가필요하다. 예산/권한이확인되기전에유료저장소를활성화하지않는다.

source·문서commit이완료돼도 이미게시원본이남아있으므로 EVIDENCE_ARCHIVE_STATUS는완료가아니다.
