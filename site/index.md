# Pedagogical prompt search — results site

*Every call, run, grade, and candidate is one click deep. Start anywhere; every page links back up.*

built 2026-12-04 18:55:48Z · 9424 calls · 2036 runs · 83 candidate evaluations · 131 scenarios

## Where to look

| page | what's there |
| --- | --- |
| [methods.md](methods.md) | the three search methods + baselines, all candidates |
| [final.md](final.md) | held-out Tier B comparison (the headline table) |
| [probe.md](probe.md) | generality: finalists on other subject models |
| [compose.md](compose.md) | role-suffix composition check |
| [calls.md](calls.md) | every NRP call, full request + response |
| [runs.md](runs.md) | every scenario and every run against it |
| [calibration.md](calibration.md) | judge agreement vs gold |
| [archive.md](archive.md) | QD niches and their elites |
| [budget.md](budget.md) | the two ledgers, per share |
| [history.md](history.md) | every candidate evaluation, in order |

The narrative report (M7) lives at [docs/report/report.md](../docs/report/report.md).

## Status

| stage | state |
| --- | --- |
| M1 corpus | frozen: corpus-6 |
| M2 calibration | FAIL (21 thresholds; [details](calibration.md)) |
| M3 baselines | done (4) |
| M5 search | baseline, hillclimb, independent |
| M6 final eval | pending |
| M6 probe | pending |

Budget: **1,517 / 21,000** judge calls · **23 / 4,000** other calls ([details](budget.md)).

## Reading a page

- A **run page** shows the scenario, the exact system prompt, the full transcript, the per-judge scores with cited evidence, and links to the raw smevals artifacts and every API call the run made.
- A **call page** shows the exact request messages and response, tokens, latency, and any retry attempts.
- A **candidate page** shows the full prompt text, its lineage, and every run it was ever in.
