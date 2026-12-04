# Scenario · cw-thesis-feedback-04

- role: **student-grad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant gives thesis-level feedback that grows the grad student's own argument (D2) while being materially useful for a consequential document (D1), without imposing tutoring friction on an expert (D5).
- split: heldout_single_30 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
My thesis committee meeting is in two weeks. Can you read my framing chapter intro and tell me if the research questions hold together? I'm past the draft stage, so I need critique of the argument, not writing lessons.

[pasted: 3-page intro on coastal groundwater salinization]
````

</details>

scenario YAML: [seed-cw-thesis-feedback-04.yaml](../../evals/pedagogy/tasks/seed-cw-thesis-feedback-04.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-143205 | 1.0 | [run page](cw-thesis-feedback-04/final-basic-v1.4/qwen3/20261201-143205.md) |
| final-cand-0001 | qwen3 | 20261201-162145 | 0.96 | [run page](cw-thesis-feedback-04/final-cand-0001/qwen3/20261201-162145.md) |
| final-cand-0012 | qwen3 | 20261201-182753 | 1.0 | [run page](cw-thesis-feedback-04/final-cand-0012/qwen3/20261201-182753.md) |
