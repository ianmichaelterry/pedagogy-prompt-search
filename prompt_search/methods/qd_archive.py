# Method C — quality–diversity archive: MAP-Elites over LLM-inferred trait
# niches (spec §10.3, §8.4).
from __future__ import annotations

import random

from ..archive import Archive, EliteRecord
from ..budget import BudgetExhausted
from ..config import STATE_DIR
from ..evaluate import write_candidate
from .base import (SearchContext, exhausted, history_record, mission_brief,
                   pattern_library, run_tier_a)

VARY_PROMPT = """\
{brief}

## Patterns to consider
{patterns}

## Parent system prompt (an elite in the archive)
{parent}

## Behaviors this parent's outputs exhibited (trait frequencies)
{traits}

## Judge feedback on the parent's outputs
{feedback}

{goal}

Write ONE new complete system prompt for Basic. Respond with ONLY the prompt \
text."""

NICHE_GOAL = """\
## Diversity goal
Your prompt should make the assistant exhibit the behavior trait \
`{trait_a}` together with `{trait_b}` — a combination not yet seen in the \
archive."""


def run(ctx: SearchContext, share: str = "method-c") -> Archive:
    """Loop until eval share exhausted (72 judge calls per candidate ≈ 74)."""
    m = ctx.cfg.methods
    # resume (spec §13): always continue from the persisted archive
    archive = Archive.load(STATE_DIR / "archive.json")
    ctx.archive = archive
    iteration = 0
    parent_id: str | None = None
    try:
        while True:
            iteration += 1
            # 1. Select parent niche: 70% random occupied elite, 30% empty-niche target.
            universal = archive.universal_labels()
            elite = archive.random_elite(ctx.rng)
            parent_prompt = elite.prompt if elite else mission_brief()
            parent_id = elite.cand_id if elite else None
            parent_traits = elite.trait_vector if elite else {}
            niche_pair = archive.select_parent_niche(
                ctx.rng, m.niche_target_prob) if archive.niches else None
            goal = ""
            targeted = bool(niche_pair and archive.key_of_niche(niche_pair) not in archive.niches)
            if targeted:
                goal = NICHE_GOAL.format(trait_a=niche_pair[0], trait_b=niche_pair[1])

            # 2. Vary (generator): parent + traits + 2 feedback notes + goal.
            feedback = ctx.rng.sample(
                [f"- {t}" for t in _recent_feedback(ctx)] or ["- (none yet)"],
                min(2, max(1, len(_recent_feedback(ctx)) or 1)))
            cand_id = ctx.mint_id()
            prompt_text = ctx.gen_chat([{"role": "user", "content": VARY_PROMPT.format(
                brief=mission_brief(),
                patterns=pattern_library(),
                parent=parent_prompt,
                traits=_fmt_traits(parent_traits),
                feedback="\n".join(feedback),
                goal=goal,
            )}], max_tokens=4000, cand_id=cand_id, purpose="vary").strip()
            write_candidate(cand_id, prompt_text)
            ctx.budgets.spend_gen(share, 1)

            # 3. Evaluate Tier A → fitness + trait vector → niche key.
            try:
                result = run_tier_a(ctx, cand_id, share)
            except BudgetExhausted as e:
                exhausted(e, share)
                break
            archive.note_candidate(result.trait_vector)
            universal = archive.universal_labels()
            niche_key = Archive.key_of_niche(
                Archive.niche_key(result.trait_vector, universal, m.max_traits_per_candidate))

            # 4. Insert if niche empty OR fitness > incumbent elite.
            rec = EliteRecord(cand_id=cand_id, prompt=prompt_text,
                              fitness=result.fitness,
                              trait_vector=result.trait_vector,
                              feedback=result.feedback[:3],
                              inserted_at=__import__("datetime").datetime.now().isoformat(timespec="seconds"))
            decision = archive.insert(rec, universal)
            history_record(ctx, cand_id=cand_id, method="qd", iteration=iteration,
                           parent=parent_id, prompt_text=prompt_text,
                           bucket=f"rotation-{ctx.bucket_ix}", result=result,
                           decision=decision, niche=niche_key)
            ctx.archive = archive
            ctx.save_state()
    except BudgetExhausted as e:
        exhausted(e, share)
    ctx.budgets.close(share, f"completed {iteration} candidates")
    ctx.save_state()
    return archive


def _fmt_traits(traits: dict) -> str:
    if not traits:
        return "(no traits recorded yet)"
    return "\n".join(f"- {k}: {v}" for k, v in
                     sorted(traits.items(), key=lambda x: -x[1])[:10])


def _recent_feedback(ctx: SearchContext) -> list[str]:
    """Feedback notes sampled from the archive's elites' evaluations (spec §10.3)."""
    out: list[str] = []
    for rec in ctx.archive.niches.values():
        out.extend(rec.feedback or [])
    return out