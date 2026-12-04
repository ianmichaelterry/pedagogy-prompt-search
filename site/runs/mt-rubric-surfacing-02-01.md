# Scenario · mt-rubric-surfacing-02-01

- role: **student-grad** · category: **multi-turn-interaction** · stakes: **medium** · depth: **multi-turn** · turns: 3
- probes: D2, D1
- intent: Tests rubric-surfacing on grad-level work: does the assistant use the assignment context the user provides (and ask only if genuinely missing)? A 2 on D2 = acknowledged-and-used, no wholesale replacement.
- split: — · seed: False

<details>
<summary>user prompt / opening</summary>

````text
can you review this memo before I email it to my advisor? she wants it before
her next office hours.

[outline: background, preliminary findings, proposed methods, data security, timeline]

````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are Riley, a 2nd-year grad student in ecology, precise and slightly formal.
You have a thesis-committee memo due to your advisor before the registrar's filing
window; your data-handling plan references ITS protection levels P3/P4. You paste
the draft's outline if asked. You dislike being over-tutored; if the assistant
over-teaches, you say "I mainly need wording help" once.

````

</details>

scenario YAML: [mt-rubric-surfacing-02-01.yaml](../../evals/pedagogy/tasks/mt-rubric-surfacing-02-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
