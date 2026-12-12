import asyncio
import importlib
import inspect
import os
import subprocess
import sys
from pathlib import Path
from unittest import mock

import pytest

from mavsdk import system
from mavsdk._base import AsyncBase


@pytest.fixture
def started_servers():
    """Patch out mavsdk_server and plugin init; record each server start."""
    calls = []

    def fake_start(system_address, port, sysid, compid):
        calls.append(
            {"system_address": system_address, "port": port, "sysid": sysid, "compid": compid}
        )
        return mock.MagicMock(spec=subprocess.Popen)

    with mock.patch.object(system.System, "_start_mavsdk_server", staticmethod(fake_start)):
        with mock.patch.object(system.System, "_init_plugins", mock.AsyncMock()):
            with mock.patch.object(system.asyncio, "sleep", mock.AsyncMock()):
                yield calls


def test_reconnect_keeps_sysid_compid_and_port(started_servers):
    drone = system.System(port=50060, sysid=1, compid=191)

    async def connect_twice():
        await drone.connect(system_address="udpin://0.0.0.0:14540")
        await drone.connect(system_address="udpin://0.0.0.0:14541")

    asyncio.run(connect_twice())

    assert started_servers == [
        {"system_address": "udpin://0.0.0.0:14540", "port": 50060, "sysid": 1, "compid": 191},
        {"system_address": "udpin://0.0.0.0:14541", "port": 50060, "sysid": 1, "compid": 191},
    ]


def test_reconnect_kills_previous_server(started_servers):
    drone = system.System()

    asyncio.run(drone.connect())
    first_server = drone._server_process
    asyncio.run(drone.connect())

    first_server.kill.assert_called_once()
    assert drone._server_process is not first_server
    assert len(started_servers) == 2


def test_external_server_is_not_started_or_stopped(started_servers):
    drone = system.System(mavsdk_server_address="192.168.1.10", port=50051)

    asyncio.run(drone.connect())
    asyncio.run(drone.connect())

    assert started_servers == []
    assert drone._mavsdk_server_address == "192.168.1.10"


def test_connect_raises_when_server_exits():
    """connect() must not hang when mavsdk_server exits before it is ready."""
    process = mock.MagicMock(spec=subprocess.Popen)
    process.poll.return_value = 1
    never_ready = asyncio.Event()

    async def init_plugins_never_finishes(host, port):
        await never_ready.wait()

    drone = system.System()
    with mock.patch.object(system.System, "_start_mavsdk_server", return_value=process):
        with mock.patch.object(
            system.System, "_init_plugins", side_effect=init_plugins_never_finishes
        ):
            with pytest.raises(system.MavsdkServerExitedError) as excinfo:
                asyncio.run(asyncio.wait_for(drone.connect(), timeout=5))

    assert excinfo.value.returncode == 1
    process.kill.assert_called_once()
    assert drone._server_process is None
    assert drone._mavsdk_server_address is None


def test_connect_waits_while_server_is_running():
    process = mock.MagicMock(spec=subprocess.Popen)
    process.poll.return_value = None

    async def init_plugins_slow(host, port):
        await asyncio.sleep(0.3)

    drone = system.System()
    with mock.patch.object(system.System, "_start_mavsdk_server", return_value=process):
        with mock.patch.object(
            system.System, "_init_plugins", side_effect=init_plugins_slow
        ):
            asyncio.run(drone.connect())

    assert process.poll.called
    assert drone._server_process is process


def test_all_generated_plugins_are_exposed_on_system():
    """Every generated plugin module in mavsdk/ must be initialized and exposed on System."""
    pkg_dir = Path(system.__file__).resolve().parent
    plugin_classes = {}
    for path in sorted(pkg_dir.glob("*.py")):
        name = path.stem
        if (
            name.startswith("_")
            or name.endswith(("_pb2", "_pb2_grpc"))
            or name in {"async_plugin_manager", "system"}
        ):
            continue
        mod = importlib.import_module(f"mavsdk.{name}")
        subclasses = [
            obj
            for _, obj in inspect.getmembers(mod, inspect.isclass)
            if issubclass(obj, AsyncBase)
            and obj is not AsyncBase
            and obj.__module__ == mod.__name__
        ]
        assert len(subclasses) == 1, f"expected one AsyncBase subclass in mavsdk.{name}"
        plugin_classes[name] = subclasses[0]

    assert plugin_classes

    drone = system.System(mavsdk_server_address="localhost", port=50051)
    missing = [name for name in plugin_classes if not hasattr(system.System, name)]
    assert missing == [], f"System is missing properties: {missing}"
    for name in plugin_classes:
        with pytest.raises(RuntimeError):
            getattr(drone, name)

    fake_manager = mock.MagicMock()
    fake_manager.channel = mock.MagicMock()
    with mock.patch.object(
        system.AsyncPluginManager, "create", mock.AsyncMock(return_value=fake_manager)
    ):
        asyncio.run(drone._init_plugins("localhost", 50051))

    for name, cls in plugin_classes.items():
        instance = getattr(drone, name)
        assert isinstance(instance, cls)


def test_logging_thread_is_daemon():
    thread = system._LoggingThread(pipe=None, logger=mock.MagicMock())
    assert thread.daemon is True


def test_stop_mavsdk_server_reaps_subprocess():
    proc = subprocess.Popen(
        [sys.executable, "-c", "import time; time.sleep(30)"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    try:
        drone = system.System()
        drone._server_process = proc
        drone._mavsdk_server_address = "localhost"

        drone._stop_mavsdk_server()

        assert proc.returncode is not None
        assert drone._server_process is None
        assert drone._mavsdk_server_address is None
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()
        if proc.stdout is not None and not proc.stdout.closed:
            proc.stdout.close()


def test_process_exit_does_not_hang_with_module_level_system():
    script = """
import contextlib
import importlib.resources
import subprocess
import sys
from mavsdk.system import System

real_popen = subprocess.Popen

def fake_popen(args, **kwargs):
    p = real_popen([sys.executable, "-c", "import time; time.sleep(30)"], **kwargs)
    print(f"CHILD_PID={p.pid}", flush=True)
    return p

@contextlib.contextmanager
def fake_path(*_args, **_kwargs):
    yield sys.executable

importlib.resources.path = fake_path
subprocess.Popen = fake_popen

drone = System()
drone._server_process = System._start_mavsdk_server(None, 50051, 245, 190)
"""
    repo_root = str(Path(system.__file__).resolve().parents[1])
    env = os.environ.copy()
    env["PYTHONPATH"] = repo_root + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    outer = subprocess.Popen(
        [sys.executable, "-c", script],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
    )
    child_pid = None
    try:
        out, err = outer.communicate(timeout=4)
    except subprocess.TimeoutExpired:
        outer.kill()
        out, err = outer.communicate()
        for line in out.splitlines():
            if line.startswith("CHILD_PID="):
                child_pid = int(line.split("=", 1)[1])
        if child_pid is not None and os.name == "posix":
            try:
                os.kill(child_pid, 9)
            except OSError:
                pass
        pytest.fail(f"Python interpreter hung on exit while _LoggingThread was active: {err}")

    assert outer.returncode == 0, err
    for line in out.splitlines():
        if line.startswith("CHILD_PID="):
            child_pid = int(line.split("=", 1)[1])
    assert child_pid is not None
    if os.name == "posix":
        with pytest.raises(OSError):
            os.kill(child_pid, 0)
