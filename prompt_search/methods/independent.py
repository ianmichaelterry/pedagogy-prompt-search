# Method A — independent rewrites, no evaluation feedback (spec §10.1).
from __future__ import annotations

import json
import random
import sys

from ..budget import BudgetExhausted
from ..config import EVAL_ROOT
from ..evaluate import write_candidate
from .base import (EXEMPLARS, SearchContext, category_summary, exemplar_prompt,
                   exhausted, history_record, mission_brief, pattern_library,
                   run_tier_a)

GENERATE_PROMPT = """\
{brief}

## Patterns to consider (a library distilled from real teaching prompts)
{patterns}

## What the corpus looks like (categories only — not scenario texts)
{summary}

## One real-world exemplar system prompt, for inspiration only
{exemplar}

Write ONE new complete system prompt for Basic, informed by the above. Respond \
with ONLY the prompt text, no commentary, no markdown fences."""


def generate_one(ctx: SearchContext, exemplar_ix: int, cand_id: str | None = None) -> str:
    prompt = GENERATE_PROMPT.format(
        brief=mission_brief(),
        patterns=pattern_library(),
        summary=category_summary(),
        exemplar=exemplar_prompt(EXEMPLARS[exemplar_ix % len(EXEMPLARS)]),
    )
    return ctx.gen_chat([{"role": "user", "content": prompt}],
                         purpose="generate", cand_id=cand_id).strip()


def _evaluated_ids(ctx: SearchContext, method: str = "independent") -> set[str]:
    """Set of candidate ids already recorded as evaluated for this method."""
    ids: set[str] = set()
    if not ctx.history_path.exists():
        return ids
    for line in ctx.history_path.read_text().splitlines():
        if not line.strip():
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if rec.get("method") == method and rec.get("decision") == "evaluated":
            ids.add(rec.get("cand_id", ""))
    return ids


def _pending_candidate_ids(already: set[str]) -> list[str]:
    """Generated candidate prompts with no evaluated history, oldest first.

    A process can die after writing a prompt but before its history record
    lands.  Re-entering must resume that candidate, not mint a fresh id and
    abandon the unfinished work (and any grades already banked for it)."""
    d = EVAL_ROOT / "prompts" / "candidates"
    if not d.exists():
        return []
    return sorted(p.stem for p in d.glob("cand-*.md")
                  if p.stem not in already
                  and p.stem.removeprefix("cand-").isdigit())


def run(ctx: SearchContext, share: str = "method-a") -> list[dict]:
    """Independent rewrites until the method's eval share is spent (~72 judge
    calls per candidate → ~60 candidates at 5500 budget).

    Resumable: skips candidates already recorded in history.jsonl and resumes
    the newest generated-but-unevaluated candidate before minting a new id
    (spec §13)."""
    records: list[dict] = []
    target = ctx.cfg.methods.candidates_target
    exemplar_ix = 0
    already = _evaluated_ids(ctx)
    while len(already) < target:
        pending = _pending_candidate_ids(already)
        if pending:
            # Newest first: this is the in-flight candidate from the
            # interrupted process. Older stragglers stay untouched once the
            # target is reached.
            cand_id = pending[-1]
            prompt_path = EVAL_ROOT / "prompts" / "candidates" / f"{cand_id}.md"
            prompt_text = prompt_path.read_text()
        else:
            cand_id = ctx.mint_id()
            prompt_text = generate_one(ctx, exemplar_ix, cand_id=cand_id)
            exemplar_ix += 1
            write_candidate(cand_id, prompt_text)
            ctx.budgets.spend_gen(share, 1)
        if ctx.first_candidate is None:
            # shared seed with Method B (spec §10.2): same text, same inputs
            ctx.first_candidate = cand_id
            ctx.first_prompt = prompt_text
        # Keep the documented bucket rotation tied to the candidate number,
        # so a restart cannot silently move a candidate to another bucket.
        suffix = cand_id.rsplit("-", 1)[-1]
        if suffix.isdigit():
            ctx.bucket_ix = int(suffix) - 1
        try:
            result = run_tier_a(ctx, cand_id, share)
        except BudgetExhausted as e:
            exhausted(e, share)
            ctx.save_state()
            break
        iteration = len(already) + 1
        rec = history_record(ctx, cand_id=cand_id, method="independent",
                             iteration=iteration, parent=None,
                             prompt_text=prompt_text,
                             bucket=f"rotation-{ctx.bucket_ix}",
                             result=result, decision="evaluated")
        records.append(rec)
        already.add(cand_id)
        ctx.save_state()
    ctx.budgets.close(share, f"completed {len(already)} candidates")
    ctx.save_state()
    return records