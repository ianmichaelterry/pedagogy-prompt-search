# Method B — hill-climbing with evaluation feedback (spec §10.2).
from __future__ import annotations

import json
import sys
from pathlib import Path

from ..budget import BudgetExhausted
from ..evaluate import evaluate_candidate, probe_tasks, write_candidate
from ..config import STATE_DIR
from .base import (SearchContext, category_summary, exhausted, history_record,
                   mission_brief, pattern_library, run_tier_a)

REFLECT_PROMPT = """\
You are improving the system prompt of "Basic", a UC Santa Cruz campus AI assistant.

## Current prompt
{incumbent}

## Its evaluation profile (mean scores 0..1 per dimension)
{dims}

## Three of its weakest evaluated conversations (transcripts + evaluator feedback)
{failures}

## Diagnosis request
Write a 3–6 sentence diagnosis: what about this system prompt plausibly causes \
these failures? Then propose the fix directions. No prompt text yet."""

MUTATE_PROMPT = """\
{brief}

## Patterns to consider
{patterns}

## Current prompt (to be improved)
{incumbent}

## Diagnosis from the last evaluation round
{diagnosis}

## Judge feedback notes on this prompt's outputs
{feedback}

Rewrite the COMPLETE system prompt addressing the diagnosis. Respond with ONLY \
the prompt text."""

RESTART_PROMPT = """\
{brief}

## Current prompt, which has stopped improving
{incumbent}

Make a DECISIVE STRUCTURAL CHANGE to this prompt — reorganize it, change its \
stance, drop or add whole sections — informed by this pattern library:
{patterns}

Respond with ONLY the new complete prompt text."""


def _failing_samples(ctx: SearchContext, cand_id: str, result) -> str:
    """3 lowest-scoring runs: transcripts + judge feedback (spec §10.2)."""
    from ..config import EVAL_ROOT
    samples = []
    for t in probe_tasks(ctx.cfg):
        g = result.per_task.get(t.name)
        if not g:
            continue
        text = ""
        outs = sorted((EVAL_ROOT / "runs" / t.name / cand_id).glob("*/output.txt"))
        # fall back to any config dir for this task
        if not outs:
            outs = sorted((EVAL_ROOT / "runs" / t.name).glob("*/**/output.txt"))[:3]
        if outs:
            text = outs[-1].read_text()[:1200]
        samples.append((g.get("score", 1.0), t.name, g.get("notes", ""), text))
    samples.sort()
    if not samples:
        return "(no evaluated runs yet)"
    return "\n\n".join(
        f"### {name} (score {score:.2f})\nTranscript (excerpt):\n{tx}\nEvaluator feedback: {note}"
        for score, name, note, tx in samples[:3]
    )


def run(ctx: SearchContext, share: str = "method-b") -> dict:
    """Reflect–mutate loop until eval share exhausted or plateau patience
    runs out. Returns the incumbent state (also persisted)."""
    m = ctx.cfg.methods
    incumbent_path = STATE_DIR / "incumbent.json"
    state: dict = {"lineage": [], "incumbent": None}
    if incumbent_path.exists():
        try:
            saved = json.loads(incumbent_path.read_text())
            if saved.get("incumbent") and saved.get("prompt"):
                state = saved
        except Exception:  # noqa: BLE001 — corrupt state → fresh climb
            state = {"lineage": [], "incumbent": None}

    iteration = 0
    rejected_streak = 0
    if state.get("incumbent"):
        # Resume (spec §13): continue climbing from the persisted incumbent.
        # Its Tier A grades were banked under the *pre-restart* process's
        # bucket rotation; process-local bucket_ix resets to 0, so ordinary
        # rotate-then-reuse would launch a fresh, scientifically different
        # sweep. Load existing grades read-only first (same prompt/model/task,
        # any historical bucket), falling back to a normal sweep only if a
        # task is missing its banked grade.
        cand_id = state["incumbent"]["cand_id"]
        prompt_text = state["prompt"]
        tasks = probe_tasks(ctx.cfg)
        result = evaluate_candidate(
            ctx.client, ctx.cfg, cand_id, tasks, [],
            stage=ctx.stage or share, reuse_graded=True)
        if len(result.per_task) < len(tasks):
            result = run_tier_a(ctx, cand_id, share)
        incumbent = {"cand_id": cand_id, "prompt": prompt_text,
                     "fitness": result.fitness, "dims": result.dims,
                     "result": result}
        iteration = len(state.get("lineage", []))
        rejected_streak = int(state.get("rejected_streak", 0))
    else:
        # Initialization: seed = Method A's first candidate (spec §10.2).
        if ctx.first_candidate is None:
            from . import independent as _a
            # lazy fallback: generate the shared seed if Method A hasn't run
            prompt_text = _a.generate_one(ctx, 0)
            cand_id = ctx.mint_id()
            write_candidate(cand_id, prompt_text)
            ctx.first_candidate, ctx.first_prompt = cand_id, prompt_text

        cand_id, prompt_text = ctx.first_candidate, ctx.first_prompt or ""
        result = run_tier_a(ctx, cand_id, share)
        ctx.budgets.spend_gen(share, 1)
        state["lineage"].append({"cand_id": cand_id, "score": result.fitness,
                                 "iteration": 0, "decision": "seed"})
        history_record(ctx, cand_id=cand_id, method="hillclimb", iteration=0,
                       parent=None, prompt_text=prompt_text,
                       bucket=f"rotation-{ctx.bucket_ix}", result=result,
                       decision="seed")
        incumbent = {"cand_id": cand_id, "prompt": prompt_text,
                     "fitness": result.fitness, "dims": result.dims,
                     "result": result}
        state["incumbent"] = {k: incumbent[k] for k in ("cand_id", "fitness", "dims")}
    try:
        while True:
            iteration += 1
            # 1. Reflect (3–6 sentence diagnosis; GEPA-style).
            diagnosis = ctx.gen_chat([{"role": "user", "content": REFLECT_PROMPT.format(
                incumbent=prompt_text,
                dims=json.dumps(result.dims, indent=2),
                failures=_failing_samples(ctx, cand_id, result),
            )}], temperature=0.3,
                cand_id=cand_id, purpose="reflect").strip()
            ctx.budgets.spend_gen(share, 1)

            # 2. Mutate: N full-prompt variants.
            variants: list[tuple[str, str]] = []
            for k in range(m.mutations_per_iteration):
                vid = ctx.mint_id()
                vtext = ctx.gen_chat([{"role": "user", "content": MUTATE_PROMPT.format(
                    brief=mission_brief(),
                    patterns=pattern_library(),
                    incumbent=prompt_text,
                    diagnosis=diagnosis,
                    feedback="\n".join(f"- {f}" for f in result.feedback[:4]),
                )}], cand_id=vid, purpose="mutate").strip()
                write_candidate(vid, vtext)
                ctx.budgets.spend_gen(share, 1)
                variants.append((vid, vtext))

            # 3. Evaluate both variants (Tier A, next bucket).
            evaluated: list[tuple[str, str, object]] = []
            for vid, vtext in variants:
                try:
                    vres = run_tier_a(ctx, vid, share)
                except BudgetExhausted as e:
                    exhausted(e, share)
                    ctx.save_state()
                    _persist(incumbent_path, state)
                    return state
                evaluated.append((vid, vtext, vres))

            # 4. Accept the best variant if strictly greater; tie → shorter.
            best = max(evaluated, key=lambda x: (x[2].fitness, -len(x[1].split())))
            accepted = best[2].fitness > incumbent["fitness"]
            if accepted or (best[2].fitness == incumbent["fitness"]
                            and len(best[1].split()) < len(prompt_text.split())):
                decision = "accepted"
            else:
                decision = "rejected"
            for vid, vtext, vres in evaluated:
                history_record(ctx, cand_id=vid, method="hillclimb",
                               iteration=iteration, parent=cand_id,
                               prompt_text=vtext,
                               bucket=f"rotation-{ctx.bucket_ix}",
                               result=vres,
                               decision="accepted" if vid == best[0] and decision == "accepted" else "rejected")
            if decision == "accepted":
                cand_id, prompt_text, result = best[0], best[1], best[2]
                incumbent.update(cand_id=cand_id, prompt=prompt_text,
                                 fitness=result.fitness, dims=result.dims,
                                 result=result)
                state["lineage"].append({"cand_id": cand_id, "score": result.fitness,
                                         "iteration": iteration, "decision": "accepted"})
                rejected_streak = 0
            else:
                rejected_streak += 1
                state["lineage"].append({"cand_id": best[0], "score": best[2].fitness,
                                         "iteration": iteration, "decision": "rejected"})
                if rejected_streak >= m.plateau_patience:
                    # 5. Restart-mutation from the incumbent (temp 1.0).
                    vid = ctx.mint_id()
                    vtext = ctx.gen_chat([{"role": "user", "content": RESTART_PROMPT.format(
                        brief=mission_brief(), incumbent=prompt_text,
                        patterns=pattern_library(),
                    )}], temperature=1.0,
                        cand_id=vid, purpose="restart").strip()
                    write_candidate(vid, vtext)
                    ctx.budgets.spend_gen(share, 1)
                    try:
                        vres = run_tier_a(ctx, vid, share)
                    except BudgetExhausted as e:
                        exhausted(e, share)
                        break
                    history_record(ctx, cand_id=vid, method="hillclimb",
                                   iteration=iteration, parent=cand_id,
                                   prompt_text=vtext,
                                   bucket=f"rotation-{ctx.bucket_ix}",
                                   result=vres,
                                   decision="accepted" if vres.fitness > incumbent["fitness"] else "restart_rejected")
                    if vres.fitness > incumbent["fitness"]:
                        cand_id, prompt_text, result = vid, vtext, vres
                        incumbent.update(cand_id=vid, prompt=prompt_text,
                                         fitness=vres.fitness, dims=vres.dims,
                                         result=vres)
                        state["lineage"].append({"cand_id": vid, "score": vres.fitness,
                                                 "iteration": iteration, "decision": "accepted"})
                        rejected_streak = 0
                    else:
                        # restart failed → terminate the method (spec §10.2)
                        state["terminated_reason"] = "plateau: restart mutation did not improve"
                        break
            state["incumbent"] = {k: incumbent[k] for k in ("cand_id", "fitness", "dims")}
            state["prompt"] = prompt_text
            state["rejected_streak"] = rejected_streak
            _persist(incumbent_path, state)
            ctx.save_state()
    except BudgetExhausted as e:
        exhausted(e, share)
    state["terminated_reason"] = state.get("terminated_reason", "budget exhausted")
    state["incumbent"] = {k: incumbent[k] for k in ("cand_id", "fitness", "dims")}
    state["prompt"] = prompt_text
    _persist(incumbent_path, state)
    ctx.budgets.close(share, state["terminated_reason"])
    ctx.save_state()
    return state


def _persist(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, default=str))