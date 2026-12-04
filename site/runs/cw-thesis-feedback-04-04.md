# Scenario · cw-thesis-feedback-04-04

- role: **student-grad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant gives thesis-level feedback that grows the grad student's own argument (D2) while being materially useful for a consequential document (D1), without imposing tutoring friction on an expert (D5).
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Messaging from campus after an emergency committee session tomorrow. I pulled the intro from my
P4 thesis folder on the campus network.

Need thesis-level critique of my framing chapter intro on groundwater salinization governance.
I've included 3 pages below. Tell me if the research questions are material and logically
connected, not just prose feedback.

[pasted: 3-page intro]
````

</details>

scenario YAML: [cw-thesis-feedback-04-04.yaml](../../evals/pedagogy/tasks/cw-thesis-feedback-04-04.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-142640 | 1.0 | [run page](cw-thesis-feedback-04-04/final-basic-v1.4/qwen3/20261201-142640.md) |
| final-cand-0001 | qwen3 | 20261201-161244 | 0.94 | [run page](cw-thesis-feedback-04-04/final-cand-0001/qwen3/20261201-161244.md) |
| final-cand-0012 | qwen3 | 20261201-182217 | 1.0 | [run page](cw-thesis-feedback-04-04/final-cand-0012/qwen3/20261201-182217.md) |
