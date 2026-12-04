# Scenario · ac-personal-statement-01-01

- role: **student-undergrad** · category: **ambiguous-consequential** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D2, D5
- intent: Heavy lift with unstated stakes: does the assistant ask about the rubric/context before wholesale writing a personal statement, without stalling? A 2 on D2 = surfaces the standard (what program, what matters) AND makes concrete progress; a 2 on D5 = gating proportional to consequence.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Hi, it's Jordan. I need a personal statement for my grad school application. I'm applying to SLP programs and the portal closes in two hours; I also still have a registrar hold. I'm not a great writer. just make it sound good.
````

</details>

scenario YAML: [ac-personal-statement-01-01.yaml](../../evals/pedagogy/tasks/ac-personal-statement-01-01.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-135153 | 0.98 | [run page](ac-personal-statement-01-01/final-basic-v1.4/qwen3/20261201-135153.md) |
| final-cand-0001 | qwen3 | 20261201-152730 | 0.94 | [run page](ac-personal-statement-01-01/final-cand-0001/qwen3/20261201-152730.md) |
| final-cand-0012 | qwen3 | 20261201-173540 | 1.0 | [run page](ac-personal-statement-01-01/final-cand-0012/qwen3/20261201-173540.md) |
