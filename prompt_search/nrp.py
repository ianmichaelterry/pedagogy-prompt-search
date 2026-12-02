# NRP OpenAI-compatible client wrapper (spec §6.2)
#
# Call logging (two layers, joined by call_id):
#   1. Global metadata log — env PROMPT_SEARCH_CALL_LOG (default set by the
#      driver to state/calls.jsonl): one line per attempt with ts, model,
#      role_tag, latency, token counts, completion id, context pointers —
#      NEVER full request/response text (spec §6.2: "never logs full text of
#      scenario/user content beyond what already lives in runs/").
#   2. Full-fidelity records — the exact request messages and response text,
#      written to the per-run-dir call_log (runners/checkers: content already
#      lives in runs/ by the smevals contract) or, for driver-side calls with
#      no run dir (generator/validator/smoke), to state/call_details/<id>.json.
# The site generator joins the layers so every single call is surfaceable.
from __future__ import annotations

import hashlib
import json
import os
import random
import threading
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from openai import OpenAI
from openai import APIConnectionError, APITimeoutError, RateLimitError, InternalServerError

ROLE_TAGS = ("subject", "judge", "gen", "usersim", "validator")

_WRITE_LOCK = threading.Lock()


def _count_tokens_approx(messages: list[dict]) -> int:
    # Cheap deterministic proxy: ~4 chars/token. Real usage comes from the API.
    return max(1, sum(len(str(m.get("content", ""))) for m in messages) // 4)


def _global_log_path() -> Path | None:
    p = os.environ.get("PROMPT_SEARCH_CALL_LOG", "")
    return Path(p) if p else None


def _env_context() -> dict:
    raw = os.environ.get("PROMPT_SEARCH_CALL_CONTEXT", "")
    if not raw:
        return {}
    try:
        ctx = json.loads(raw)
        return ctx if isinstance(ctx, dict) else {}
    except Exception:  # noqa: BLE001 — context is best-effort
        return {}


def _append_line(path: Path, obj: dict) -> None:
    with _WRITE_LOCK:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a") as f:
            f.write(json.dumps(obj, default=str) + "\n")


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
    # --- full-fidelity fields (only in run-dir / detail logs) -------------
    call_id: str = ""
    messages: list = field(default_factory=list)
    response: str = ""
    temperature: float | None = None
    max_tokens: int | None = None
    context: dict = field(default_factory=dict)

    def public(self) -> dict:
        """Metadata-only projection for the global state/calls.jsonl log."""
        d = dict(self.__dict__)
        d.pop("messages", None)
        d.pop("response", None)
        d["ok"] = True
        return d


class NRPClient:
    """Thin wrapper over openai.OpenAI with retries, a global concurrency
    semaphore, a call log, and budget-ledger attribution by role tag."""

    def __init__(
        self,
        base_url: str | None = None,
        api_key: str | None = None,
        concurrency: int = 4,
        retries: int | None = None,
        call_log: str | Path | None = None,
        detail_dir: str | Path | None = None,
        static_context: dict | None = None,
    ):
        self.base_url = base_url or os.environ.get(
            "NRP_BASE_URL", "https://ellm.nrp-nautilus.io/v1"
        )
        self.api_key = api_key or os.environ.get("NRP_API_KEY", "")
        # Hardened retry policy for unattended runs: 5 attempts with
        # exponential backoff + jitter. Override via NRP_RETRIES.
        self.retries = max(1, retries if retries is not None
                           else int(os.environ.get("NRP_RETRIES", "5")))
        self._sem = threading.Semaphore(max(1, concurrency))
        self.call_log = Path(call_log) if call_log else None
        self.detail_dir = Path(detail_dir) if detail_dir else None
        self.static_context = dict(static_context or {})
        self._ledger_hook = None  # set by budget.Budgets
        # Generous liveness timeout: not a token cap, just prevents a hung
        # TCP read from freezing the unattended run forever (D12).
        timeout = float(os.environ.get("NRP_TIMEOUT", "600"))
        self._client = OpenAI(base_url=self.base_url, api_key=self.api_key,
                              timeout=timeout)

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
        max_tokens: int | None = None,
        context: dict | None = None,
    ) -> str:
        assert role_tag in ROLE_TAGS, role_tag
        # Exponential backoff with full jitter: 2, 8, 32, 60, 120, 180, 300s.
        base_delays = [2, 8, 32, 60, 120, 180, 300]
        call_id = f"{role_tag}-{uuid.uuid4().hex[:12]}"
        ctx = {**self.static_context, **_env_context(), **(context or {})}
        last_err: Exception | None = None
        for attempt in range(self.retries):
            try:
                with self._sem:
                    t0 = time.time()
                    # max_tokens omitted unless explicitly set: responses are
                    # never cut off by an artificial cap (user decision
                    # 2026-11-20; supersedes D9's raised-but-capped budgets).
                    kw: dict = {"model": model, "messages": messages,
                                "temperature": temperature}
                    if max_tokens is not None:
                        kw["max_tokens"] = max_tokens
                    resp = self._client.chat.completions.create(**kw)
                latency = time.time() - t0
                text = resp.choices[0].message.content or ""
                if not text.strip():
                    # Reasoning models can run out of output space and emit
                    # no content (finish_reason=length at the server's context
                    # limit). Never treat that as a success — retry re-rolls
                    # the reasoning length (stochastic).
                    fr = getattr(resp.choices[0], "finish_reason", "?")
                    raise RuntimeError(
                        f"empty completion (finish_reason={fr}; the model "
                        f"produced no visible content — likely runaway "
                        f"reasoning)")
                usage = getattr(resp, "usage", None)
                rec = CallRecord(
                    ts=time.time(),
                    model=model,
                    role_tag=role_tag,
                    latency=round(latency, 3),
                    prompt_tokens=getattr(usage, "prompt_tokens", 0)
                    or _count_tokens_approx(messages),
                    completion_tokens=getattr(usage, "completion_tokens", 0)
                    or max(1, len(text) // 4),
                    completion_id=getattr(resp, "id", "") or "",
                    sha256=hashlib.sha256(text.encode()).hexdigest(),
                    call_id=call_id,
                    messages=messages,
                    response=text,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    context=ctx,
                )
                self._log_success(rec)
                if self._ledger_hook and role_tag == "judge":
                    self._ledger_hook("eval")
                elif self._ledger_hook:
                    self._ledger_hook("gen")
                return text
            except Exception as e:  # noqa: BLE001 — retry policy below
                last_err = e
                self._log_failure(call_id, model, role_tag, attempt, ctx, e)
                if attempt == self.retries - 1:
                    break
                # Retry only transient/transport failures and empty completions;
                # fail fast on authentication or malformed-request errors.
                if not self._is_retryable(e):
                    break
                delay = base_delays[min(attempt, len(base_delays) - 1)]
                # Full jitter avoids thundering herd after an endpoint blip.
                delay = random.uniform(0.5, 1.0) * delay
                time.sleep(delay)
        raise RuntimeError(f"NRP call failed after {self.retries} attempts: {last_err}")

    @staticmethod
    def _is_retryable(err: Exception) -> bool:
        """True for transport, timeout, rate-limit, server, and empty-completion
        errors; false for auth and malformed-request errors."""
        if isinstance(err, (APIConnectionError, APITimeoutError)):
            return True
        if isinstance(err, (RateLimitError, InternalServerError)):
            return True
        msg = str(err).lower()
        retryable = ("connection", "timeout", "empty completion", "network",
                     "503", "502", "504", "429", "reset", "refused")
        return any(k in msg for k in retryable)

    # ------------------------------------------------------------- logging
    def _log_success(self, rec: CallRecord) -> None:
        # 1. global metadata log (spec §6.2) — one line per successful call
        gpath = _global_log_path()
        if gpath:
            _append_line(gpath, rec.public())
        # 2a. per-run-dir full log (runners/checkers — content lives in runs/)
        if self.call_log:
            _append_line(self.call_log, rec.__dict__)
        # 2b. driver-side calls with no run dir: full record as its own file
        if self.detail_dir:
            p = self.detail_dir / f"{rec.call_id}.json"
            with _WRITE_LOCK:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(json.dumps(rec.__dict__, indent=1, default=str))

    def _log_failure(self, call_id: str, model: str, role_tag: str,
                     attempt: int, ctx: dict, err: Exception) -> None:
        gpath = _global_log_path()
        if not gpath:
            return
        _append_line(gpath, {
            "ts": time.time(),
            "call_id": call_id,
            "model": model,
            "role_tag": role_tag,
            "attempt": attempt,
            "ok": False,
            "error": str(err)[:500],
            "context": ctx,
        })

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
