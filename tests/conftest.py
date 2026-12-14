"""Shared test fixtures."""

from __future__ import annotations

import asyncio
import socket
import subprocess
import sys
from pathlib import Path

import pytest
import pytest_socket

pytest_plugins = "pytest_homeassistant_custom_component"

# PHACC blocks sockets before fixtures are set up. On Windows the asyncio
# event loop is built on an AF_INET socketpair, so loop creation fails while
# blocked. Disable the block; tests only talk to 127.0.0.1 mock servers.
pytest_socket.disable_socket = lambda *args, **kwargs: None

# HA forces aiodns, which requires a selector loop on Windows. PHACC pins a
# proactor-based policy, so swap the loop factory it will use.
if sys.platform == "win32":
    asyncio.get_event_loop_policy()._loop_factory = asyncio.SelectorEventLoop  # noqa: SLF001

ROOT = Path(__file__).resolve().parents[1]
MOCK = ROOT / "tools" / "mock_board.py"


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Load custom_components during every test."""

    yield


def _free_port() -> int:
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    return port


@pytest.fixture
def mock_server(request):
    """Run the mock board as a subprocess."""

    params = getattr(request, "param", {})
    port = _free_port()
    args = [
        sys.executable,
        str(MOCK),
        "--host",
        "127.0.0.1",
        "--port",
        str(port),
    ]
    for key in ("model", "busy", "fail-write"):
        if key in params:
            value = params[key]
            if isinstance(value, bool):
                if value:
                    args.append(f"--{key}")
            else:
                args.extend([f"--{key}", str(value)])
    proc = subprocess.Popen(
        args,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    assert proc.stdout is not None
    line = proc.stdout.readline()
    if "READY" not in line:
        proc.terminate()
        err = proc.stderr.read() if proc.stderr is not None else ""
        raise RuntimeError(f"mock failed to start: {line!r} {err!r}")
    try:
        yield {"host": "127.0.0.1", "port": port}
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
