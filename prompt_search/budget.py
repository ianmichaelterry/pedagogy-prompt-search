# Budget ledgers (spec §3.4): EVAL counts judge completions, GEN counts all
# other completions. Persisted to state/ledger.json after every smevals
# invocation; enforcement API used before every candidate evaluation.
from __future__ import annotations

import json
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


class BudgetExhausted(Exception):
    """Raised by enforce() when a method's share can't cover a full sweep."""


@dataclass
class Share:
    name: str
    allocated: int
    spent: int = 0
    gen_spent: int = 0
    closed: bool = False  # terminated (exhausted or natural)

    @property
    def remaining(self) -> int:
        return self.allocated - self.spent


@dataclass
class Budgets:
    eval_total: int
    gen_total: int
    shares: dict[str, Share] = field(default_factory=dict)
    substitutions: list[dict[str, Any]] = field(default_factory=list)
    phases: dict[str, dict[str, int]] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if "reserve" not in self.shares:
            self.shares["reserve"] = Share("reserve", 0)

    # ------------------------------------------------------------ queries
    def eval_remaining(self) -> int:
        return self.eval_total - sum(s.spent for s in self.shares.values())

    def gen_remaining(self) -> int:
        return self.gen_total - sum(s.gen_spent for s in self.shares.values())

    def get_share(self, name: str) -> Share:
        if name not in self.shares:
            self.shares[name] = Share(name, 0)
        return self.shares[name]

    # ----------------------------------------------------------- mutation
    def allocate(self, name: str, amount: int) -> Share:
        s = Share(name, amount)
        self.shares[name] = s
        return s

    def ensure_allocation(self, name: str, amount: int) -> Share:
        """Allocate once without resetting spend on stage re-entry.

        `allocate()` intentionally replaces a share (used for fresh ledgers
        and per-run reserve). Long-running stages must use this instead so a
        retry cannot zero the budget already consumed."""
        s = self.get_share(name)
        if s.allocated == 0:
            s.allocated = amount
        return s

    def spend_eval(self, share: str, n: int = 1) -> None:
        s = self.get_share(share)
        s.spent += n
        if s.spent > s.allocated and s.allocated > 0:
            raise BudgetExhausted(f"{share} eval budget exceeded: {s.spent}/{s.allocated}")

    def spend_gen(self, share: str, n: int = 1) -> None:
        self.get_share(share).gen_spent += n

    def enforce(self, share: str, sweep_cost: int) -> None:
        """Verify the share covers a full sweep before evaluating a candidate
        (spec §3.4). Raises BudgetExhausted if not."""
        s = self.get_share(share)
        if s.closed:
            raise BudgetExhausted(f"{share} already terminated")
        if sweep_cost > 0 and s.remaining < sweep_cost:
            s.closed = True
            raise BudgetExhausted(
                f"{share} exhausted: {s.spent}/{s.allocated} spent, "
                f"{s.remaining} left, sweep costs {sweep_cost}"
            )

    def close(self, share: str, reason: str) -> None:
        s = self.get_share(share)
        s.closed = True
        self.phases.setdefault("terminations", {})[share] = reason

    def record_substitution(self, role: str, original: str, substitute: str, reason: str) -> None:
        self.substitutions.append(
            {
                "role": role,
                "original": original,
                "substitute": substitute,
                "reason": reason,
                "ts": time.time(),
            }
        )

    # -------------------------------------------------------- persistence
    def save(self, path: str | Path) -> None:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(self.to_dict(), indent=2))

    @classmethod
    def load(cls, path: str | Path) -> "Budgets":
        p = Path(path)
        if not p.exists():
            return cls(eval_total=0, gen_total=0)
        d = json.loads(p.read_text())
        d.pop("eval_spent", None)
        d.pop("gen_spent", None)
        shares = {k: Share(**v) for k, v in d.pop("shares", {}).items()}
        fields = {f for f in cls.__dataclass_fields__} - {"shares"}
        kwargs = {k: v for k, v in d.items() if k in fields}
        return cls(**kwargs, shares=shares)

    def to_dict(self) -> dict:
        return {
            "eval_total": self.eval_total,
            "gen_total": self.gen_total,
            "eval_spent": sum(s.spent for s in self.shares.values()),
            "gen_spent": sum(s.gen_spent for s in self.shares.values()),
            "shares": {k: v.__dict__ for k, v in self.shares.items()},
            "substitutions": self.substitutions,
            "phases": self.phases,
        }

    # Reconciliation: after a smevals invocation, ledger_parse.py walks runs/
    # and updates the ledger from judge_calls.jsonl artifacts (source of truth).
    def reconcile(self, share: str, counted_eval: int, counted_gen: int) -> None:
        s = self.get_share(share)
        # take max: never undercount in-flight retries
        s.spent = max(s.spent, counted_eval)
        s.gen_spent = max(s.gen_spent, counted_gen)


_LOCK = threading.Lock()


def load_or_init(state_dir: str | Path, eval_total: int, gen_total: int) -> tuple[Budgets, Path]:
    """Idempotent ledger init used by `make smoke`."""
    path = Path(state_dir) / "ledger.json"
    with _LOCK:
        if path.exists():
            b = Budgets.load(path)
        else:
            b = Budgets(eval_total=eval_total, gen_total=gen_total)
            b.save(path)
        return b, path