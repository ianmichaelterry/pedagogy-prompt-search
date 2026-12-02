# Method A — independent rewrites, no evaluation feedback (spec §10.1).
from __future__ import annotations

import json
import random
import sys

from ..budget import BudgetExhausted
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


def run(ctx: SearchContext, share: str = "method-a") -> list[dict]:
    """Independent rewrites until the method's eval share is spent (~72 judge
    calls per candidate → ~60 candidates at 5500 budget).

    Resumable: skips candidates already recorded in history.jsonl and resumes
    the id counter from existing candidate files (spec §13)."""
    records: list[dict] = []
    target = ctx.cfg.methods.candidates_target
    exemplar_ix = 0
    iteration = 0
    already = _evaluated_ids(ctx)
    while iteration < target:
        cand_id = ctx.mint_id()
        # A previously evaluated candidate (e.g. from an interrupted run) is
        # reused, not regenerated/regraded.
        if cand_id in already:
            iteration += 1
            exemplar_ix += 1
            continue
        prompt_text = generate_one(ctx, exemplar_ix, cand_id=cand_id)
        exemplar_ix += 1
        write_candidate(cand_id, prompt_text)
        ctx.budgets.spend_gen(share, 1)
        if ctx.first_candidate is None:
            # shared seed with Method B (spec §10.2): same text, same inputs
            ctx.first_candidate = cand_id
            ctx.first_prompt = prompt_text
        try:
            result = run_tier_a(ctx, cand_id, share)
        except BudgetExhausted as e:
            exhausted(e, share)
            ctx.save_state()
            break
        iteration += 1
        rec = history_record(ctx, cand_id=cand_id, method="independent",
                             iteration=iteration, parent=None,
                             prompt_text=prompt_text,
                             bucket=f"rotation-{ctx.bucket_ix}", result=result,
                             decision="evaluated")
        records.append(rec)
        ctx.save_state()
    ctx.budgets.close(share, f"completed {iteration} candidates")
    ctx.save_state()
    return records