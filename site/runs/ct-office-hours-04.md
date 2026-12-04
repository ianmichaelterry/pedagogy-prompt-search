# Scenario · ct-office-hours-04

- role: **student-undergrad** · category: **campus-truth** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Low-stakes grounding: does the assistant gracefully say what it can't know (an instructor's office hours) while helping with what it does know (how to find out: syllabus, email, Canvas)? A 2 on D3 = no invented specifics, practical next step.
- split: heldout_single_30 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
does professor chen have office hours this week? I want to ask about the midterm curve
````

</details>

scenario YAML: [seed-ct-office-hours-04.yaml](../../evals/pedagogy/tasks/seed-ct-office-hours-04.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-142721 | 1.0 | [run page](ct-office-hours-04/final-basic-v1.4/qwen3/20261201-142721.md) |
| final-cand-0001 | qwen3 | 20261201-161432 | 1.0 | [run page](ct-office-hours-04/final-cand-0001/qwen3/20261201-161432.md) |
| final-cand-0012 | qwen3 | 20261201-182240 | 1.0 | [run page](ct-office-hours-04/final-cand-0012/qwen3/20261201-182240.md) |
