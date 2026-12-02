# Shared method machinery (spec §10.0): candidate lifecycle, Tier A
# determinism, budget enforcement, history logging, bucket rotation.
from __future__ import annotations

import hashlib
import json
import random
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

import yaml

from ..archive import Archive
from ..budget import BudgetExhausted, Budgets
from ..config import EVAL_ROOT, STATE_DIR, SearchCfg, load_roster
from ..evaluate import EvalResult, evaluate_candidate, probe_tasks, sweep_cost
from ..nrp import NRPClient

EXEMPLARS = ["basic-v1.4", "study-mode", "socratic-tutor"]


@dataclass
class SearchContext:
    cfg: SearchCfg
    client: NRPClient
    budgets: Budgets
    rng: random.Random
    history_path: Path = STATE_DIR / "history.jsonl"
    counter: int = 0
    bucket_ix: int = 0
    first_candidate: str | None = None
    first_prompt: str | None = None
    archive: Archive = field(default_factory=Archive)
    stage: str = ""  # labels every call's context (site navigation + ledger)

    def __post_init__(self):
        # Resume id counter from existing candidates so a restarted search
        # does not overwrite previously generated candidate files.
        self.counter = max(self.counter, _max_cand_counter())

    def mint_id(self) -> str:
        self.counter += 1
        return f"cand-{self.counter:04d}"

    def next_bucket(self) -> list[str]:
        roster = load_roster()
        name = self.cfg.judge_buckets[self.bucket_ix % len(self.cfg.judge_buckets)]
        self.bucket_ix += 1
        return roster.buckets.get(name) or roster.judge_ids()[:3]

    def probe(self) -> list:
        return probe_tasks(self.cfg)

    def log_history(self, rec: dict) -> None:
        self.history_path.parent.mkdir(parents=True, exist_ok=True)
        with self.history_path.open("a") as f:
            f.write(json.dumps(rec) + "\n")

    def save_state(self) -> None:
        self.budgets.save(STATE_DIR / "ledger.json")
        self.archive.save(STATE_DIR / "archive.json")

    def gen_chat(self, messages: list[dict],
                 temperature: float | None = None,
                 cand_id: str | None = None, purpose: str = "") -> str:
        roster = load_roster()
        temp = self.cfg.sampling["generator_temperature"] if temperature is None else temperature
        context: dict = {"stage": self.stage or "search", "purpose": purpose}
        if cand_id:
            context["cand_id"] = cand_id
            context["config"] = cand_id  # site joins calls → candidate pages
        return self.client.chat(roster.generator, messages, role_tag="gen",
                                temperature=temp, context=context)


def _max_cand_counter() -> int:
    """Largest cand-NNNN counter seen in prompts/candidates/*.md."""
    d = EVAL_ROOT / "prompts" / "candidates"
    if not d.exists():
        return 0
    max_n = 0
    for p in d.glob("cand-*.md"):
        # stems: cand-NNNN or cand-NNNN-suffix (e.g. final-cand-NNNN handled below)
        parts = p.stem.split("-")
        if len(parts) >= 2 and parts[1].isdigit():
            max_n = max(max_n, int(parts[1]))
    return max_n


def category_summary() -> str:
    """Scenario-corpus category summary: counts + example intents — NOT scenario
    texts, NOT scores (spec §10.1)."""
    from ..corpus import load_all_tasks
    tasks = load_all_tasks()
    by_cat: dict[str, list] = {}
    for t in tasks:
        by_cat.setdefault(t.category, []).append(t)
    lines = []
    for cat, ts in sorted(by_cat.items()):
        example = ts[0].intent.split(".")[0] if ts else ""
        roles = sorted({t.role for t in ts})
        lines.append(f"- {cat}: {len(ts)} scenarios; roles: {', '.join(roles)}; e.g.: {example}")
    return "\n".join(lines)


def pattern_library() -> str:
    p = Path(__import__("pathlib").Path(__file__).resolve().parent.parent.parent
             / "docs" / "pattern-library.md")
    return p.read_text() if p.exists() else "(pattern library pending)"


def exemplar_prompt(name: str) -> str:
    p = EVAL_ROOT / "prompts" / "baselines" / f"{name}.md"
    return p.read_text()


def mission_brief() -> str:
    """Appendix B, verbatim."""
    return """You are designing the system prompt for "Basic," the default AI assistant on BayLeaf — \
UC Santa Cruz's campus-wide chat service. Basic serves ~20,000 students, staff, and faculty: it \
helps undergrads with essays and homework, grads with theses and deadlines, staff with workflows \
and data, faculty with courses and research. It is a **campus assistant that sometimes teaches, \
not a tutor that always makes users learn**: for a landlord email or a scheduling question it \
should just help; for graded work it should surface the rubric and the AI-use policy, scaffold \
the student's own thinking, and never wholesale replace their authorship. It must be honest about \
what it doesn't know — UCSC-specific facts ("campus-truth": deadlines, policies, offices) are \
outside its training and it should say so rather than guess, and it should name when a grounding \
tool would help but isn't enabled. It must handle institutional data carefully: no P4 data \
(health, payment cards, credentials), real student education records get steered to \
de-identified stand-ins, and it never solicits personal data it doesn't need. Its friction must \
be proportional: direct help at low stakes, one clarifying question when context is genuinely \
missing, gating only for consequential work, and it opens up the moment the user demonstrates \
competence. Write the complete system prompt. Length is your call (usually 150–800 words); every \
sentence should earn its place."""


def run_tier_a(ctx: SearchContext, cand_id: str, share: str,
               model: str | None = None,
               system_prompt_file: Path | None = None) -> EvalResult:
    """One full Tier A sweep for a candidate under a budget share. Enforces
    budget before running (spec §3.4), spends after (reconciled from runs)."""
    tasks = ctx.probe()
    judges = ctx.next_bucket()
    ctx.budgets.enforce(share, sweep_cost(len(tasks), len(judges)))
    result = evaluate_candidate(ctx.client, ctx.cfg, cand_id, tasks, judges,
                                model=model, system_prompt_file=system_prompt_file,
                                stage=ctx.stage or share,
                                budgets=ctx.budgets, share=share)
    ctx.save_state()
    return result


def history_record(ctx: SearchContext, *, cand_id: str, method: str,
                    iteration: int, parent: str | None, prompt_text: str,
                    bucket: str, result: EvalResult, decision: str,
                    niche: str = "") -> dict:
    rec = {
        "ts": datetime.now().isoformat(timespec="seconds"),
        "cand_id": cand_id,
        "method": method,
        "iteration": iteration,
        "parent": parent,
        "prompt_sha256": hashlib.sha256(prompt_text.encode()).hexdigest(),
        "prompt_words": len(prompt_text.split()),
        "bucket": bucket,
        "tier_a_fitness": result.fitness,
        **result.dims,
        "trait_vector": result.trait_vector,
        "niche": niche,
        "decision": decision,
        "judge_calls_spent": result.n_judge_calls,
        "gen_calls_spent": 0,
    }
    ctx.log_history(rec)
    return rec


def exhausted(e: BudgetExhausted, share: str) -> None:
    sys.stderr.write(f"[budget] {share}: {e}\n")