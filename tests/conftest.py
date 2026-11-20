"""Shared fixtures: sandbox eval root + state dir (created at import so the
PROMPT_SEARCH_* env vars are set BEFORE any prompt_search import — the config
module reads them at import time), and a stub NRP server.
"""
from __future__ import annotations

import os
import shutil
import socket
import sys
import tempfile
from pathlib import Path

import pytest

REAL_REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REAL_REPO))
sys.path.insert(0, str(REAL_REPO / "tests"))
sys.path.insert(0, str(REAL_REPO / "tests" / "e2e_stub"))

os.environ.setdefault("NRP_API_KEY", "stub-key-for-tests")
os.environ.setdefault("PROMPT_SEARCH_REPO_ROOT", str(REAL_REPO))

_TMP = Path(tempfile.mkdtemp(prefix="pps-test-"))
_EVAL_ROOT = _TMP / "evalroot" / "pedagogy"
_STATE = _TMP / "state"
if not _EVAL_ROOT.exists():
    shutil.copytree(REAL_REPO / "evals" / "pedagogy", _EVAL_ROOT,
                    ignore=shutil.ignore_patterns("runs", "_runs"))
_STATE.mkdir(parents=True, exist_ok=True)
os.environ["PROMPT_SEARCH_EVAL_ROOT"] = str(_EVAL_ROOT)
os.environ["PROMPT_SEARCH_STATE_DIR"] = str(_STATE)


@pytest.fixture(scope="session")
def sandbox():
    return type("Sandbox", (), {"eval_root": _EVAL_ROOT, "state": _STATE,
                                "repo": REAL_REPO})()


def _free_port() -> int:
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


@pytest.fixture(scope="session")
def stub_server():
    import threading

    from e2e_stub.server import serve
    srv = serve(_free_port())
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    yield f"http://127.0.0.1:{port}/v1"
    srv.shutdown()


@pytest.fixture()
def nrp_base_url(stub_server, monkeypatch):
    monkeypatch.setenv("NRP_BASE_URL", stub_server)
    return stub_server