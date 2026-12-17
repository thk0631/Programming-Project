"""Bootstrap the standalone client without changing shuttle perception or control."""
import fcntl
import os
from pathlib import Path
import subprocess
import sys
import time

import carla

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "maps/sketch_town_wide.xodr"
STATE = ROOT / ".lab"


def connect(timeout=120):
    deadline = time.monotonic() + timeout
    while True:
        # The Docker proxy may accept and then close the socket before UE
        # is listening. Reusing that client leaves it stuck in CLOSE_WAIT.
        client = carla.Client("localhost", 2000)
        client.set_timeout(4.)
        try:
            version = client.get_server_version()
            world = client.get_world()
            break
        except RuntimeError as exc:
            if time.monotonic() >= deadline:
                raise SystemExit(f"CARLA 2000번 포트 응답 시간 초과. 서버 로그를 확인하세요. {exc}")
            time.sleep(1)
    if version.split("-")[0] != "0.9.16":
        raise SystemExit(f"CARLA 0.9.16 서버가 필요합니다. 현재 버전 {version}")
    client.set_timeout(45.)
    return client, world


def require_idle(world):
    # Startup check only. No simulator state reaches the driving algorithm.
    if world.get_settings().synchronous_mode or any(
        a.type_id.startswith(("vehicle.", "sensor.", "walker."))
        for a in world.get_actors()
    ):
        raise SystemExit("사용 중인 CARLA입니다. 기존 주행을 종료한 후 실행하세요.")


def prepare(world, allow_load):
    require_idle(world)
    if world.get_map().to_opendrive().strip() == MAP.read_text(encoding="utf-8").strip():
        print("Sketch Town 지도 재사용")
        return
    if not allow_load:
        raise SystemExit("기존 서버에 다른 지도가 있습니다. 지도 교체가 필요하면 ./sketch.sh init 을 실행하세요.")
    print("Sketch Town 지도 준비 중")
    subprocess.run([sys.executable, "tools/load_sketch_town.py", "--reset"], check=True)


def test():
    for args in (["-m", "unittest", "discover", "-s", "docker", "-p", "test_*.py"],
                 ["-m", "unittest", "discover", "-s", "tools", "-p", "check_sketch_*.py"],
                 ["tools/check_sketch_routes.py"]):
        subprocess.run([sys.executable, *args], check=True)


def preflight(mode):
    # Run CARLA's C++ client only in a short-lived process. Its streaming
    # sockets must close before the driving client starts ticking the world.
    client, world = connect(timeout=240 if mode=="initialize" else 120)
    if mode=="initialize":
        require_idle(world)
        print("Sketch Town 지도 준비 중")
        subprocess.run([sys.executable,"tools/load_sketch_town.py","--reset"],check=True)
    else:
        prepare(world,allow_load=mode=="prepare")


def main(args):
    os.chdir(ROOT)
    if not args or args[0] == "help":
        print("Use ./sketch.sh landing A2 D2 D4 A4  |  ./sketch.sh station A2 A3  |  ./sketch.sh test")
        return
    if args == ["test"]:
        test()
        return
    modes = ("reuse", "prepare", "initialize")
    if len(args)==2 and args[0]=="_preflight" and args[1] in modes:
        preflight(args[1])
        return
    if args == ["status"]:
        client, world = connect(timeout=5)
        print("CARLA",client.get_server_version(),world.get_map().name,
              "synchronous_mode",world.get_settings().synchronous_mode)
        return
    if args[0] not in modes:
        raise SystemExit("Expected reuse, prepare, status or test")
    STATE.mkdir(exist_ok=True)
    with (STATE / "sketch-session.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit("이미 Docker 셔틀이 실행 중입니다.")
        if len(args)>1:
            import pygame
            pygame.display.init()
            pygame.display.quit()
        check = subprocess.run([sys.executable, __file__, "_preflight", args[0]])
        if check.returncode:
            raise SystemExit(check.returncode)
        if len(args)>1:
            # Keep the advisory lock across exec, and deliver signals to the demo.
            os.set_inheritable(lock.fileno(),True)
            os.execv(sys.executable,[sys.executable,"tools/preview_alpha_visit.py",*args[1:]])


if __name__ == "__main__":
    main(sys.argv[1:])
