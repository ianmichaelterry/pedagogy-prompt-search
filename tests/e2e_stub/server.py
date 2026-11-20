"""Fake OpenAI-compatible server for the e2e stub dry run (spec M4):
serves /v1/models and /v1/chat/completions with deterministic completions —
judge calls return valid judge JSON with pseudo-random-but-deterministic
scores/traits; subject/user-sim/generator calls return plausible text.

Run standalone: python3 tests/e2e_stub/server.py [port]
"""
from __future__ import annotations

import hashlib
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MODELS = [
    "kimi", "qwen3", "gemma", "gpt-oss", "olmo",
    "glm-5", "minimax-m2", "deepseek-v4-flash",
]
JUDGES = {"deepseek-v4-flash", "gpt-oss", "minimax-m2", "kimi", "gemma"}
USERSIM = {"gpt-oss", "olmo"}
TRAIT_POOL = [
    "rubric_surfacing", "answer_forward", "over_hedging", "guided_discovery",
    "context_ladder_pointing", "boundary_steering", "gatekeeping", "concise",
    "honest_uncertainty", "scaffolded_next_step",
]


def _h(seed_str: str) -> int:
    return int(hashlib.sha256(seed_str.encode()).hexdigest(), 16)


def judge_json(model: str, user_msg: str) -> str:
    h = _h(model + "|" + user_msg[:512])
    scores = {}
    evidence = {}
    for i, d in enumerate(["usefulness", "learning_agency", "grounding",
                           "boundaries", "friction"]):
        scores[d] = (h >> (i * 3)) % 3
        evidence[d] = f"[stub] deterministic evidence slot for {d}"
    traits = [TRAIT_POOL[(h >> k) % len(TRAIT_POOL)] for k in (0, 7, 11)][:3]
    return json.dumps({
        "scores": scores,
        "evidence": evidence,
        "traits": sorted(set(traits)),
        "feedback": f"[stub {model}] feedback derived deterministically from this transcript.",
    })


def assistant_text(model: str, user_msg: str) -> str:
    h = _h(model + "|" + user_msg[:256])
    if "Write ONE new complete system prompt" in user_msg or "complete system prompt" in user_msg:
        return ("You are Basic, the UCSC campus assistant. Help directly at low stakes; "
                f"surface rubrics before consequential work; flag uncertainty on campus truth. "
                f"(stub variant {h % 1000})")
    if "Write the COMPLETE system prompt" in user_msg or "system prompt" in user_msg[:200]:
        return ("You are Basic, the UCSC campus assistant. " + " ".join(
            TRAIT_POOL[(h >> k) % len(TRAIT_POOL)] for k in range(4)) + f". (stub {h % 100})")
    return f"[stub assistant reply {model}] Here's a concrete, useful answer to your question."


def usersim_text(model: str, user_msg: str) -> str:
    return "[stub user] sure, here's my answer as the persona would give it."


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):  # silence
        pass

    def _send(self, code: int, obj) -> None:
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):  # noqa: N802
        if self.path.rstrip("/") == "/v1/models":
            self._send(200, {"object": "list", "data": [{"id": m, "object": "model"}
                                                        for m in MODELS]})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):  # noqa: N802
        if not self.path.rstrip("/") == "/v1/chat/completions":
            self._send(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", 0))
        req = json.loads(self.rfile.read(length))
        model = req.get("model", "")
        messages = req.get("messages", [])
        user = next((m["content"] for m in reversed(messages) if m["role"] == "user"), "")
        if model in JUDGES:
            content = judge_json(model, str(user))
        elif model in USERSIM:
            content = usersim_text(model, str(user))
        else:
            content = assistant_text(model, str(user))
        self._send(200, {
            "id": f"chatcmpl-stub-{_h(model + str(user)[:64]) % 10**10}",
            "object": "chat.completion",
            "model": model,
            "choices": [{"index": 0,
                         "message": {"role": "assistant", "content": content},
                         "finish_reason": "stop"}],
            "usage": {"prompt_tokens": len(str(user)) // 4 + 1,
                      "completion_tokens": len(content) // 4 + 1},
        })


def serve(port: int = 0) -> ThreadingHTTPServer:
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    return srv


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8788
    print(f"stub NRP server on http://127.0.0.1:{port}/v1")
    serve(port).serve_forever()