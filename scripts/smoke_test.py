#!/usr/bin/env python3
"""M0 smoke test: probe /v1/models, resolve the roster, run one completion
per role model, and initialize state/ledger.json (spec §14 M0)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from prompt_search.cli import cli  # noqa: E402

if __name__ == "__main__":
    sys.exit(cli(["smoke"]))