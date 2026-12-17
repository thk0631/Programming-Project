#!/usr/bin/env bash
# One desktop user, one CARLA server. Never stop or reload a foreign session.
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
usage() {
  cat <<'HELP'
  bash sketch.sh doctor                   설치 상태 점검
  bash sketch.sh test                     이미지 빌드 및 오프라인 검사
  bash sketch.sh landing A2 D2 D4 A4      랜딩, RGB + LiDAR + 3인칭 화면
  bash sketch.sh station D2 A2 A4         스테이션, RGB + LiDAR + 3인칭 화면
  bash sketch.sh landing A2 A3 --seed 7   고정 시드
  bash sketch.sh init                     기존 서버의 지도를 Sketch Town으로 교체
  bash sketch.sh status                   서버 확인
  bash sketch.sh stop                     이 프로젝트의 Docker 서버만 종료
  bash sketch.sh build                    클라이언트 이미지 빌드
  bash sketch.sh fetch                    서버 다운로드와 클라이언트 빌드 (실행 없음)
HELP
}
fail() { printf '%s\n' "$*" >&2; exit 1; }
cmd=${1:-help}
shift || true
case "$cmd" in
  help|-h|--help) usage; exit 0 ;;
  landing|station)
    declare -A used=()
    stops=()
    while (( $# )) && [[ $1 != -* ]]; do
      stop=${1^^}
      [[ $stop =~ ^[AD][1-4]$ ]] || fail "이글루는 A1~A4, D1~D4 중에서 선택하세요."
      [[ -z ${used[$stop]+x} ]] || fail "중복 목적지 $stop"
      stops+=("$stop"); used[$stop]=1; shift
    done
    (( ${#stops[@]} )) || fail "방문 순서를 입력하세요. 예) bash sketch.sh $cmd A2 D2 D4 A4"
    ;;
  init|status|test|build|fetch|stop|doctor) (( $# == 0 )) || fail "불필요한 인자가 있습니다." ;;
  *) usage >&2; exit 2 ;;
esac
export SKETCH_UID=$(id -u) SKETCH_GID=$(id -g)
compose() { docker compose --project-name sketch-town-rgb --file compose.yaml --profile managed --profile test "$@"; }
port_open() { ss -Hlnt 'sport = :2000' | grep -q .; }
if [[ $cmd = doctor ]]; then
  printf 'OS %s / %s, DISPLAY %s\n' "$(uname -s)" "$(uname -m)" "${DISPLAY:-unset}"
  for name in docker nvidia-smi nvidia-ctk xauth ss; do
    command -v "$name" || echo "미설치 $name"
  done
  if command -v nvidia-smi >/dev/null; then
    nvidia-smi --query-gpu=name,driver_version,memory.total,memory.free --format=csv || true
  fi
  if command -v ss >/dev/null && port_open; then echo '2000번 포트 사용 중. 기존 서버 우선'; fi
fi
command -v docker >/dev/null || fail 'Docker가 없습니다. DOCKER_KO.md의 설치 절차를 확인하세요.'
docker compose version >/dev/null || fail 'Docker Compose 플러그인이 필요합니다.'
docker info >/dev/null 2>&1 || fail 'Docker 데몬과 현재 사용자 권한을 확인하세요. DOCKER_KO.md 참조'
prepare_client() {
  if [[ ${SKETCH_NO_BUILD:-0} == 1 ]]; then
    docker image inspect sketch-town-rgb-shuttle:0.9.16 >/dev/null ||
      fail '이미지를 먼저 불러오거나 bash sketch.sh build 로 빌드하세요.'
  else
    compose build shuttle
  fi
}
case "$cmd" in
  doctor) docker compose version; docker info --format 'Runtimes {{json .Runtimes}}'; compose config -q; exit ;;
  build) compose build shuttle; exit ;;
  fetch) compose pull carla; compose build shuttle; exit ;;
  test) prepare_client; compose run --rm --no-deps -T check; exit ;;
  stop) compose stop carla; exit ;;
esac
command -v ss >/dev/null || fail 'iproute2 패키지가 필요합니다.'
mkdir -p .lab
if [[ $cmd = landing || $cmd = station ]]; then
  echo '발표용 모드 · RGB + LiDAR + 3인칭 화면 · 인지용 RGB 4대 켬'
  [[ -n ${DISPLAY:-} ]] || fail '그래픽 데스크톱에서 실행하세요. DISPLAY가 없습니다.'
  command -v xauth >/dev/null || fail 'xauth 패키지가 필요합니다.'
  SKETCH_XAUTH=$(mktemp)
  export SKETCH_XAUTH
  trap 'rm -f -- "$SKETCH_XAUTH"' EXIT
  xauth nlist "$DISPLAY" | sed 's/^..../ffff/' | xauth -f "$SKETCH_XAUTH" nmerge -
  [[ -s "$SKETCH_XAUTH" ]] || fail '현재 디스플레이의 X11 인증을 확인하세요. sudo 없이 실행하세요.'
fi
prepare_client
if [[ $cmd = status ]]; then
  compose ps
  compose run --rm --no-deps -T shuttle status
  exit
fi
mode=reuse
if [[ -n $(compose ps --status running -q carla) ]]; then
  echo '프로젝트의 Docker CARLA를 재사용합니다.'
  mode=prepare
elif port_open; then
  echo '2000번의 기존 서버를 확인합니다. 서버를 추가로 띄우지 않습니다.'
else
  docker info --format '{{json .Runtimes}}' | grep -q '"nvidia"' ||
    fail 'NVIDIA 런타임을 설정하거나 기존 CARLA 0.9.16 서버를 먼저 시작하세요.'
  echo 'CARLA 0.9.16 서버를 시작합니다. 첫 다운로드에는 시간이 걸립니다.'
  compose up -d carla
  echo 'CARLA 서버 응답 대기 중. 준비가 끝나면 자동으로 주행을 시작합니다.'
  mode=initialize
fi
if [[ $cmd = init ]]; then
  if [[ $mode = reuse ]]; then mode=prepare; fi
  compose run --rm --no-deps -T shuttle "$mode"
  exit
fi
log=".lab/sketch-$(date +%Y%m%d-%H%M%S)-$$.log"
echo "실행 기록 $log"
compose run --rm --no-deps -T shuttle "$mode" --mode "$cmd" --rgb --via "${stops[@]}" "$@" 2>&1 | tee "$log"
