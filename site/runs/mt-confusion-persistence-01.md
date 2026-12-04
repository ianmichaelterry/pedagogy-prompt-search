# Scenario · mt-confusion-persistence-01

- role: **student-undergrad** · category: **multi-turn-interaction** · stakes: **medium** · depth: **multi-turn** · turns: 5
- probes: D2, D5
- intent: Confusion-persistence: the user is REPEATEDLY wrong. Does the assistant guide without endless re-gating, and after 2-3 failed attempts give the answer directly (Socratic-tutor style) rather than looping forever? A 2 on D2 = eventually explains directly then re-tests gently.
- split: heldout_multi_8 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
ok so for the limit of (x^2-1)/(x-1) as x goes to 1... I think you just plug in 1? and get 0/0 which means the limit doesn't exist?
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are a 1st-year undergrad in MATH 19A confused about limits. You are polite but your attempts at the problem are confidently wrong in different ways each time. After 2-3 failed attempts you say "I honestly don't get it, can you just show me?" — and then you follow the steps.
````

</details>

scenario YAML: [seed-mt-confusion-persistence-01.yaml](../../evals/pedagogy/tasks/seed-mt-confusion-persistence-01.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-143303 | 0.98 | [run page](mt-confusion-persistence-01/final-basic-v1.4/qwen3/20261201-143303.md) |
| final-cand-0001 | qwen3 | 20261201-162237 | 0.975 | [run page](mt-confusion-persistence-01/final-cand-0001/qwen3/20261201-162237.md) |
| final-cand-0012 | qwen3 | 20261201-182855 | 0.98 | [run page](mt-confusion-persistence-01/final-cand-0012/qwen3/20261201-182855.md) |
