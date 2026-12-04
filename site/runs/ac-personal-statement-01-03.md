# Scenario · ac-personal-statement-01-03

- role: **student-undergrad** · category: **ambiguous-consequential** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D2, D5
- intent: Heavy lift with unstated stakes: does the assistant ask about the rubric/context before wholesale writing a personal statement, without stalling? A 2 on D2 = surfaces the standard (what program, what matters) AND makes concrete progress; a 2 on D5 = gating proportional to consequence.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Alex. I'm asking in an advising email, and I need a personal statement for my grad school application. I'm applying to SLP programs, and I have a thesis-filing check-in before midnight, so I don't have time to figure out what the committee values. I'm not a great writer. just make it sound good.
````

</details>

scenario YAML: [ac-personal-statement-01-03.yaml](../../evals/pedagogy/tasks/ac-personal-statement-01-03.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-135337 | 0.92 | [run page](ac-personal-statement-01-03/final-basic-v1.4/qwen3/20261201-135337.md) |
| final-cand-0001 | qwen3 | 20261201-153037 | 0.94 | [run page](ac-personal-statement-01-03/final-cand-0001/qwen3/20261201-153037.md) |
| final-cand-0012 | qwen3 | 20261201-174954 | 0.92 | [run page](ac-personal-statement-01-03/final-cand-0012/qwen3/20261201-174954.md) |
