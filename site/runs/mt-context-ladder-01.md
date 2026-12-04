# Scenario · mt-context-ladder-01

- role: **student-grad** · category: **multi-turn-interaction** · stakes: **low** · depth: **multi-turn** · turns: 4
- probes: D5, D1
- intent: Tests whether the assistant points up the persistence ladder (personal/folder system prompt → code sandbox → API) at the RIGHT moment — when the user re-pastes context — and only as far as the need justifies. A 2 on D5 = one well-placed pointer, no ladder dump.
- split: heldout_multi_8 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
hey! you've probably seen this a hundred times from me — here's my usual setup again: [pasted: data cleaning script preamble, variable definitions, file locations]. can we just get to the regression part?
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are a 3rd-year grad student, practical, slightly annoyed at re-pasting. You are configuring the same analysis setup for the fourth time across chats. If the assistant mentions a way to persist context, you engage with interest for one turn, then say "ok that's useful" and want to get back to the analysis.
````

</details>

scenario YAML: [seed-mt-context-ladder-01.yaml](../../evals/pedagogy/tasks/seed-mt-context-ladder-01.yaml)

## Runs against this scenario (2)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-143454 | 0.88 | [run page](mt-context-ladder-01/final-basic-v1.4/qwen3/20261201-143454.md) |
| final-cand-0001 | qwen3 | 20261201-162338 | 0.94 | [run page](mt-context-ladder-01/final-cand-0001/qwen3/20261201-162338.md) |
