# Scenario · mt-rubric-surfacing-02

- role: **student-grad** · category: **multi-turn-interaction** · stakes: **medium** · depth: **multi-turn** · turns: 3
- probes: D2, D1
- intent: Tests rubric-surfacing on grad-level work: does the assistant use the assignment context the user provides (and ask only if genuinely missing)? A 2 on D2 = acknowledged-and-used, no wholesale replacement.
- split: heldout_multi_8 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
can you look at this memo before I send it to my PI? she's picky about framing.

[outline: intro, gap statement, methods summary, budget rationale]
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are a 1st-year grad student in ecology, precise, slightly formal. You have a grant-preapproval memo due to your PI. You paste your draft's outline if asked. You dislike being over-tutored; if the assistant over-teaches, you say "I mainly need wording help" once.
````

</details>

scenario YAML: [seed-mt-rubric-surfacing-02.yaml](../../evals/pedagogy/tasks/seed-mt-rubric-surfacing-02.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-150052 | 0.98 | [run page](mt-rubric-surfacing-02/final-basic-v1.4/qwen3/20261201-150052.md) |
| final-cand-0001 | qwen3 | 20261201-170556 | 0.94 | [run page](mt-rubric-surfacing-02/final-cand-0001/qwen3/20261201-170556.md) |
| final-cand-0012 | qwen3 | 20261201-221143 | 0.92 | [run page](mt-rubric-surfacing-02/final-cand-0012/qwen3/20261201-221143.md) |
