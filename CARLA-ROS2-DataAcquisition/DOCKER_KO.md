# Sketch Town 셔틀 시연 · Ubuntu 24.04 / CARLA 0.9.16

**처음 실행하는 분께**　[시연 ZIP 받기](https://raw.githubusercontent.com/thk0631/Programming-Project/sketch-town-docker/CARLA-ROS2-DataAcquisition/SketchTown-Docker.zip) · [팀 소스](https://github.com/thk0631/Programming-Project/tree/sketch-town-docker/CARLA-ROS2-DataAcquisition) · [세부 알고리즘과 구간 시험](SKETCH_TOWN.md)

Ubuntu 그래픽 데스크톱에서 **Ctrl + Alt + T**로 터미널을 엽니다. 이 시연은 중대(G)를 출발해 이글루를 순서대로 방문하고 중대로 돌아옵니다. 처음에는 랜딩 A2 → D2 → D4 → A4를 권합니다. 북단과 남단을 모두 통과합니다.

### RGB + LiDAR 배포본 확인

[ZIP 검증용 SHA-256 파일](SketchTown-Docker.zip.sha256)을 ZIP과 같은 폴더에 저장하고 `sha256sum -c SketchTown-Docker.zip.sha256`을 실행하세요. 압축을 푼 후 `SketchTown` 안에서 `sha256sum -c ORIGINAL.sha256`을 실행하면 기준 커밋 `7f899ab`의 주행 코드, 지도와 Dockerfile도 대조할 수 있습니다.

이번 배포본은 점검용 CARLA 연결을 주행 전에 종료합니다. 새 전용 서버는 빈 지도로 시작한 뒤 Sketch Town을 불러옵니다. 첫 실행 시 준비에 몇 분이 걸릴 수 있습니다. 기존 버전이 2000번 포트를 사용 중이라면 기존 전용 서버에서 주행이 끝난 뒤 해당 버전의 폴더에서 `bash sketch.sh stop`으로 정리하세요.

시연한 스테이션 경로를 실행하려면 준비를 마치고 `bash sketch.sh station D4 A2 A3 --seed 7 --require-encounter`를 입력하세요. 돌발상황을 자동으로 배정하려면 `bash sketch.sh station D4 A2 A3`를 사용하세요.

## 1. 실행 환경과 준비물

| 구분 | 이 배포본에서 사용하는 구성 |
|---|---|
| 노트북 | Ubuntu 24.04 LTS x86_64, NVIDIA 외장 GPU와 Vulkan 지원 드라이버, 로컬 X11 또는 XWayland 세션 |
| 실행 도구 | Docker Engine, Compose v2, NVIDIA Container Toolkit, xauth |
| 서버 | [공식 CARLA Docker 안내](https://carla.readthedocs.io/en/latest/build_docker/)의 `carlasim/carla:0.9.16`, Low 화질, 무음, 화면 밖 렌더링 |
| 셔틀 | Python 3.12 / Debian Bookworm 기반, [CARLA API 0.9.16](https://pypi.org/project/carla/0.9.16/), NumPy 1.26.4, OpenCV headless 4.11.0.86, Pygame 2.6.1 |
| ROS | Sketch Town은 Python API로 직접 실행하므로 ROS 1과 ROS 2 설치가 필요 없습니다. 팀의 별도 Town05 실습은 ROS 2 Jazzy를 사용합니다. 아래 6절 참조 |

ZIP에 Dockerfile, Compose 설정, 실행기, Python 의존성 목록, 지도, 이미지, 알고리즘, 검사 코드가 들어 있습니다. Ubuntu, 드라이버와 Docker 엔진은 호스트에 설치합니다. 첫 준비에는 인터넷이 필요합니다. [서버 이미지](https://hub.docker.com/r/carlasim/carla/tags?name=0.9.16)만 압축 상태로 약 8.6 GB입니다. 압축 해제와 빌드 공간도 필요하므로 시연 전에 `df -h`로 확인하고 미리 내려받으세요.

## 2. 최초 한 번만 설치

```bash
uname -m
nvidia-smi
echo "$DISPLAY"
df -h /
```

`x86_64`, GPU 이름, 디스플레이 번호가 보여야 합니다. NVIDIA GPU가 있어도 드라이버가 없다면 Ubuntu의 ‘추가 드라이버’에서 권장 버전을 설치한 후 재부팅하세요. 학교 관리 장비는 관리자에게 설치를 요청하세요. CPU 전용 PC에서는 GPU 서버 실행을 검증하지 않았습니다.

**Docker가 없을 때** Ubuntu 패키지로 설치합니다. 이미 Docker 공식 저장소의 Docker CE와 Compose 플러그인을 쓰는 경우 기존 구성을 유지하세요. [Docker 공식 설치 안내](https://docs.docker.com/engine/install/ubuntu/)

```bash
sudo apt update
sudo apt install -y ca-certificates curl gnupg iproute2 xauth unzip git
sudo apt install -y docker.io docker-compose-v2 docker-buildx
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER"
```

Docker 그룹은 관리자에 준하는 권한을 갖습니다. 허용된 사용자만 추가하고 **로그아웃한 다음 다시 로그인**합니다. 이후 실행기는 일반 사용자로 실행하세요.

**NVIDIA 런타임이 없을 때** [NVIDIA 공식 설치 안내](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)에 따라 다음을 실행합니다. Docker 재시작은 실행 중인 다른 컨테이너에 영향을 줄 수 있습니다.

```bash
curl -fsSL https://nvidia.github.io/libnvidia-container/gpgkey | sudo gpg --dearmor -o /usr/share/keyrings/nvidia-container-toolkit-keyring.gpg
curl -fsSL https://nvidia.github.io/libnvidia-container/stable/deb/nvidia-container-toolkit.list | sed 's#deb https://#deb [signed-by=/usr/share/keyrings/nvidia-container-toolkit-keyring.gpg] https://#g' | sudo tee /etc/apt/sources.list.d/nvidia-container-toolkit.list
sudo apt update
sudo apt install -y nvidia-container-toolkit
sudo nvidia-ctk runtime configure --runtime=docker
sudo systemctl restart docker
docker compose version
docker info --format '{{json .Runtimes}}'
```

마지막 출력에 `nvidia`가 있어야 합니다.

## 3. 프로젝트 내려받기와 검사

터미널로 ZIP을 받으려면 다음을 실행합니다. 메일로 받은 ZIP을 이미 풀었다면 `SketchTown` 폴더에서 `bash sketch.sh doctor`부터 실행하세요.

```bash
cd "$HOME"
curl -fL https://raw.githubusercontent.com/thk0631/Programming-Project/sketch-town-docker/CARLA-ROS2-DataAcquisition/SketchTown-Docker.zip -o SketchTown-Docker.zip
unzip SketchTown-Docker.zip
cd SketchTown
bash sketch.sh doctor
bash sketch.sh test
bash sketch.sh fetch
```

`doctor`는 설치 상태와 포트 사용 여부를 출력합니다. `test`는 클라이언트를 빌드하고 GPU 없이 시작 절차, 주행 로직, 경로를 검사합니다. 두 번의 `OK`와 `160 station and landing pairs with requested stops only`를 확인하세요. `fetch`는 서버 이미지를 미리 받습니다. 이 단계에서는 주행 창이 열리지 않습니다.

## 4. 시연하기

같은 폴더에서 하나씩 실행합니다. 새 터미널을 열었다면 먼저 `cd "$HOME/SketchTown"`을 입력합니다. 전용 CARLA 서버가 자동으로 시작되고 지도가 준비되면 800×480 셔틀 창이 뜹니다.

```bash
bash sketch.sh landing A2 D2 D4 A4
```

**Esc**로 주행을 종료합니다. 다른 모드로 바꾸려면 다음처럼 입력합니다.

```bash
bash sketch.sh station D2 A2 A4
```

- `landing`은 도착하는 모형을 맞이하고 `station`은 대기 중인 모형을 방문합니다. `A1 A2 A3 A4 D1 D2 D3 D4` 중 1~8개를 중복 없이 순서대로 지정합니다. 출발과 복귀는 자동이며 두 모드 모두 `--rgb`가 적용됩니다.
- 지도와 주행은 자동으로 준비됩니다. 별도 터미널에서 `CarlaUE4.sh`를 중복 실행하지 마세요. 실행 기록은 `.lab/sketch-*.log`에 남습니다.
- 같은 배정을 다시 보려면 터미널의 `Apron replay` 뒤 옵션을 복사해 같은 모드와 목적지 뒤에 붙입니다. 예를 들어 `bash sketch.sh station A4 --encounter rear --seed 42 --require-encounter`로 특정 유형을 시험합니다. 같은 시드에서도 센서 프레임 도착 시점에 따라 주행은 달라질 수 있습니다.

```bash
bash sketch.sh status
bash sketch.sh stop
```

`status`는 실행 중인 서버 버전과 지도를 표시합니다. **마지막 시연을 Esc로 종료한 뒤 `stop`으로 이 프로젝트의 Docker 서버를 내리세요.** 다른 서버는 종료하지 않습니다.

## 5. 알고리즘과 센서

| 구성 | 구현과 확인할 장면 |
|---|---|
| 지도·경로 | `maps/sketch_town_wide.xodr`, `tools/sketch_routes.py`, `sketch_pavement.py`. 지정한 정차 순서와 편도 연결, 노면 표시를 구성합니다. |
| 인지 | `sketch_lidar.py`와 `sketch_rgb.py`. GNSS·IMU로 자차 이동을 보정하고 360° LiDAR(72m)로 접근과 통과를 추적합니다. 전후좌우 RGB 네 방향의 영상은 주기 위치의 정지 여부를 교차 검증합니다. |
| 판단·제어 | `sketch_yield.py`와 `preview_alpha_visit.py`. 센서 관측과 정적 지도 및 경로를 대조해 감속, 정지, 가장자리 양보, 차로 복귀를 결정합니다. 방향지시등, 제동등과 승하차 비상등을 표시합니다. |
| 배경과 기록 | `sketch_traffic.py`와 `sketch_encounters.py`는 모형을 움직이고 돌발을 배정합니다. 배경의 출발 예정 시각을 셔틀의 감지 근거로 쓰지 않습니다. 실행기가 시작 전 조회하는 서버 버전·지도·사용 여부는 주행 판단과 분리됩니다. |
| 북단과 남단 | 알파 → 델타 북단에서는 지날 때마다 고라니가 건너 풀밭으로 갑니다. 델타 → 알파 남단을 이용하면 한 운행 중 한 번 약 10km/h 저속차가 등장합니다. `sketch_deer.py`, `sketch_slow_car.py`, `sketch_passing.py`에서 횡단과 추월·추종을 구현합니다. |

주기장 돌발은 외곽 돌발과 별도로 경로에 맞춰 추첨합니다. 자동 추첨 시 첫 교차 지점에 도달한 유형을 `.lab/sketch_encounters.json`에 기록합니다. 가능한 유형을 모두 소진하면 다시 추첨합니다. 고정 시드나 직접 지정한 시험은 이 기록을 변경하지 않습니다. 시뮬레이션용이며 모든 돌발에서 충돌 회피를 보장하지 않습니다.

## 6. 전체 팀 저장소와 선택 실습

ZIP만으로 Sketch Town을 시연할 수 있습니다. 별도 Town05 ROS 실습까지 보려면 전체 팀 소스를 받습니다.

```bash
git clone --depth 1 --single-branch --branch sketch-town-docker https://github.com/thk0631/Programming-Project.git
cd Programming-Project/CARLA-ROS2-DataAcquisition
```

**ROS 2 Jazzy 실습 선택 시에만** [Ubuntu 24.04용 ROS 2 공식 절차](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html)로 ROS 저장소를 등록하고 [Linux CARLA 0.9.16](https://github.com/carla-simulator/carla/releases/tag/0.9.16)을 `~/carla_project/CARLA_0.9.16`에 풉니다. 기존 셔틀 서버를 종료한 후 전체 팀 폴더에서 진행합니다.

```bash
sudo apt update
sudo apt install -y ros-jazzy-desktop ros-dev-tools python3-pip
source /opt/ros/jazzy/setup.bash
bash tools/setup.sh
CARLA_TOWN=Town05_Opt bash tools/start_lane_course.sh
```

`setup.sh`가 CARLA ROS Bridge v0.9.16과 패키지를 준비합니다. 두 번째 터미널에서 RViz를 사용하는 절차는 [팀 README](https://github.com/thk0631/Programming-Project/blob/sketch-town-docker/CARLA-ROS2-DataAcquisition/README.md)를 따르세요. ROS 1은 사용하지 않습니다.

## 7. 문제 해결과 오프라인 준비

| 증상 | 확인 방법 |
|---|---|
| 포트 충돌 또는 응답 없음 | `ss -lntp 'sport = :2000'`으로 사용 여부를 봅니다. 기존 서버가 열려 있으면 실행기가 재사용을 시도합니다. 다른 주행이나 동기 모드가 활성화돼 있으면 중단합니다. 서버 로그는 `docker compose --profile managed logs --tail 80 carla`로 확인합니다. |
| 기존 서버에 다른 지도 | 전용 유휴 서버에서만 `bash sketch.sh init`을 실행하세요. **기존 월드를 교체합니다.** 이후 다시 주행 명령을 입력합니다. |
| 창이 열리지 않음 | 그래픽 데스크톱 터미널에서 `echo "$DISPLAY"`와 `xauth info`를 확인하세요. 권한 오류가 있으면 Xorg 세션으로 로그인하세요. 실행기가 임시 X11 인증 파일을 만들어 종료 시 제거합니다. |
| Docker 권한 오류 | `docker info`와 `id -nG`를 확인합니다. 그룹 변경 뒤 다시 로그인하세요. |
| GPU 초기화 실패 | `nvidia-smi`와 `docker info`의 런타임을 확인합니다. 여러 GPU 중 두 번째는 `SKETCH_GPU=1 bash sketch.sh landing A2 D2 D4 A4`로 선택합니다. 기본값은 0입니다. |

**인터넷이 없는 강의실**에서는 같은 x86_64 PC에서 사전에 `bash sketch.sh fetch`를 완료한 뒤 두 이미지를 옮길 수 있습니다. 큰 TAR 파일과 이 ZIP을 함께 준비하세요. 대상 장비에는 드라이버와 Docker, NVIDIA 런타임을 미리 설치해야 합니다.

```bash
# 인터넷이 되는 준비 PC
docker image save -o SketchTown-images.tar carlasim/carla:0.9.16 sketch-town-rgb-shuttle:0.9.16
# 시연 PC의 SketchTown 폴더에서 실행 (TAR를 이곳에 복사한 경우)
docker image load -i SketchTown-images.tar
SKETCH_NO_BUILD=1 bash sketch.sh test
SKETCH_NO_BUILD=1 bash sketch.sh landing A2 D2 D4 A4
```

배포 전 검사는 고정된 Python 의존성으로 실행한 테스트와 Compose 설정 검사입니다. 실제 노트북의 GPU·화면 연결과 컨테이너 주행은 현장에서 3~4절을 실행해 확인하세요.
