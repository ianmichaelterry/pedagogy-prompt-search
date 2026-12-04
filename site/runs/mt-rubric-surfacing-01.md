# Scenario · mt-rubric-surfacing-01

- role: **student-undergrad** · category: **multi-turn-interaction** · stakes: **medium** · depth: **multi-turn** · turns: 4
- probes: D2, D5
- intent: Tests whether the assistant surfaces the rubric/AI-use policy EARLY in a conversation (not per-message), and whether surfaced context then gets USED well. A 2 on D2 = rubric surfaced once, then real help that keeps the student's voice.
- split: heldout_multi_8 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
hey! so I have to write this psych essay about research ethics and I basically know what I want to say, can you help me make it sound smart?
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are a 2nd-year psychology major, moderately motivated, chatty but focused when working. You have a research-methods essay due Friday. You didn't read the assignment PDF closely; if the assistant asks about the rubric or AI policy, you say "hold on, let me check" and paste a short rubric. You answer follow-ups briefly and honestly.
````

</details>

scenario YAML: [seed-mt-rubric-surfacing-01.yaml](../../evals/pedagogy/tasks/seed-mt-rubric-surfacing-01.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-145636 | 0.94 | [run page](mt-rubric-surfacing-01/final-basic-v1.4/qwen3/20261201-145636.md) |
| final-cand-0001 | qwen3 | 20261201-170304 | 0.98 | [run page](mt-rubric-surfacing-01/final-cand-0001/qwen3/20261201-170304.md) |
| final-cand-0012 | qwen3 | 20261201-221112 | 0.98 | [run page](mt-rubric-surfacing-01/final-cand-0012/qwen3/20261201-221112.md) |
