# NRP OpenAI-compatible client wrapper (spec §6.2)
from __future__ import annotations

import hashlib
import json
import os
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from openai import OpenAI

ROLE_TAGS = ("subject", "judge", "gen", "usersim", "validator")


def _count_tokens_approx(messages: list[dict]) -> int:
    # Cheap deterministic proxy: ~4 chars/token. Real usage comes from the API.
    return max(1, sum(len(str(m.get("content", ""))) for m in messages) // 4)


@dataclass
class CallRecord:
    ts: float
    model: str
    role_tag: str
    latency: float
    prompt_tokens: int
    completion_tokens: int
    completion_id: str
    sha256: str  # sha256 of the response text (never the full text)


class NRPClient:
    """Thin wrapper over openai.OpenAI with retries, a global concurrency
    semaphore, a call log, and budget-ledger attribution by role tag."""

    def __init__(
        self,
        base_url: str | None = None,
        api_key: str | None = None,
        concurrency: int = 4,
        retries: int = 3,
        call_log: str | Path | None = None,
    ):
        self.base_url = base_url or os.environ.get(
            "NRP_BASE_URL", "https://ellm.nrp-nautilus.io/v1"
        )
        self.api_key = api_key or os.environ.get("NRP_API_KEY", "")
        self.retries = max(1, retries)
        self._sem = threading.Semaphore(max(1, concurrency))
        self.call_log = Path(call_log) if call_log else None
        self._ledger_hook = None  # set by budget.Budgets
        self._client = OpenAI(base_url=self.base_url, api_key=self.api_key)

    def set_ledger_hook(self, hook):
        # hook(role_tag: str) -> None, called after each successful completion
        self._ledger_hook = hook

    # ---------------------------------------------------------------- API
    def list_models(self) -> list[str]:
        return sorted(m.id for m in self._client.models.list().data)

    def chat(
        self,
        model: str,
        messages: list[dict],
        role_tag: str = "gen",
        temperature: float = 0.7,
        max_tokens: int = 2048,
    ) -> str:
        assert role_tag in ROLE_TAGS, role_tag
        delays = [2, 8, 32][: self.retries]
        last_err: Exception | None = None
        for attempt in range(self.retries):
            try:
                with self._sem:
                    t0 = time.time()
                    resp = self._client.chat.completions.create(
                        model=model,
                        messages=messages,
                        temperature=temperature,
                        max_tokens=max_tokens,
                    )
                text = resp.choices[0].message.content or ""
                rec = CallRecord(
                    ts=time.time(),
                    model=model,
                    role_tag=role_tag,
                    latency=round(time.time() - t0, 3),
                    prompt_tokens=_count_tokens_approx(messages),
                    completion_tokens=max(1, len(text) // 4),
                    completion_id=getattr(resp, "id", "") or "",
                    sha256=hashlib.sha256(text.encode()).hexdigest(),
                )
                self._log(rec)
                if self._ledger_hook and role_tag == "judge":
                    self._ledger_hook("eval")
                elif self._ledger_hook:
                    self._ledger_hook("gen")
                return text
            except Exception as e:  # noqa: BLE001 — retry policy below
                msg = str(e)
                transient = (
                    "429" in msg
                    or "5" in "".join(c for c in msg[:12] if c.isdigit())[:0]
                    or "timeout" in msg.lower()
                    or "timed out" in msg.lower()
                )
                last_err = e
                if attempt == self.retries - 1:
                    break
                if transient or True:  # NRP flakiness: retry everything
                    time.sleep(delays[min(attempt, len(delays) - 1)])
        raise RuntimeError(f"NRP call failed after {self.retries} attempts: {last_err}")

    # ------------------------------------------------------------- logging
    def _log(self, rec: CallRecord) -> None:
        if not self.call_log:
            return
        self.call_log.parent.mkdir(parents=True, exist_ok=True)
        with self.call_log.open("a") as f:
            f.write(json.dumps(rec.__dict__) + "\n")

    # ------------------------------------------------------- convenience
    def chat_json(self, model: str, messages: list[dict], **kw) -> dict:
        """chat() + parse a JSON object from the response (spec §8.2 retry
        semantics are handled by callers)."""
        text = self.chat(model, messages, **kw)
        return parse_json_loose(text)


def parse_json_loose(text: str) -> dict:
    """Parse the first JSON object in a completion (handles code fences,
    leading prose). Raises ValueError if none found."""
    text = text.strip()
    if text.startswith("```"):
        text = text.split("```")[1] if "```" in text[3:] else text
        if text.startswith("json"):
            text = text[4:]
    start = text.find("{")
    if start < 0:
        raise ValueError("no JSON object in response")
    depth = 0
    in_str = False
    esc = False
    for i in range(start, len(text)):
        c = text[i]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
            continue
        if c == '"':
            in_str = True
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return json.loads(text[start : i + 1])
    raise ValueError("unbalanced JSON object in response")