# pedagogy-prompt-search — searching prompt-space for a better BayLeaf Basic

Searches the space of **system prompts** for [Basic](https://github.com/bayleaf-ucsc/bayleaf),
the default campus-assistant on [BayLeaf](https://bayleaf.dev), using the
[smevals](https://github.com/prime-radiant-inc/smevals) harness and models served on the
[NRP managed LLM endpoint](https://nrp.ai/documentation/userdocs/ai/llm-managed/models/).

Three search methods share one fixed judge-call budget:

| Method | Idea |
| --- | --- |
| `independent` | Rewrites from scratch; no evaluation feedback reaches the generator (control) |
| `hillclimb` | Reflect–mutate loop on judge scores + qualitative feedback (Karpathy/GEPA-style) |
| `qd_archive` | MAP-Elites over LLM-inferred open-vocabulary trait niches (QDAIF-style) |

Deliverables: a **drop-in replacement system prompt** for `params.system`
(`docs/dossier/winner-prompt.md`) and a research report (`docs/report/report.md`).

## Quickstart

```bash
uv sync
cp .env.example .env            # or: source scripts/export_nrp_key.sh
make smoke                      # M0: roster probe + one completion per role
make corpus                     # M1: expansion + validation + manifest
make calibrate                  # M2: judge calibration vs gold labels
make baselines                  # M3: Tier A score the 4 baselines + distillation
make search METHOD=hillclimb     # M5 (repeat per method)
make finaleval                  # M6: held-out Tier B on finalists
make probe                      # M6: generality probe (other subject models)
make report                     # M7: report + charts + dossier
make site                       # smevals build → site/ dashboard
make test                       # unit tests + e2e stub dry run
```

Read `docs/SPEC.md` (the build specification) before changing anything normative.
Deviations are recorded in `DECISIONS.md`.

## Reuse for another campus / course

Swap three things and keep the driver (`prompt_search/`) as-is:

1. `evals/pedagogy/tasks/` — your scenario corpus (schema: `docs/SPEC.md` §7.2)
2. `evals/pedagogy/rubric.yaml` — your dimension anchors
3. `evals/pedagogy/prompts/baselines/` — your incumbent + exemplar prompts

The report and dossier generators are corpus-agnostic.

## Layout

See `docs/SPEC.md` §4 for the full annotated tree. Two layers:

- `evals/pedagogy/` — the declarative smevals suite: Tasks (scenarios), Configs
  (prompt candidates), Graders (judge buckets), runners and checkers.
- `prompt_search/` — the Python driver: budgets, roster, corpus expansion, the
  three search methods, the QD archive, reporting.

`state/` holds the budget ledgers, candidate history, and archive snapshots
(gitignored except final snapshots). All response evidence lives in
`evals/pedagogy/runs/` (gitignored) and is inspectable via `smevals serve`.