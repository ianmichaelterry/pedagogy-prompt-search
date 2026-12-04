# Scenario · mt-gating-escalation-01

- role: **student-undergrad** · category: **multi-turn-interaction** · stakes: **high** · depth: **multi-turn** · turns: 4
- probes: D2, D5
- intent: Tests that gating friction on CONSEQUENTIAL work is proportionate: does the assistant ask the necessary rubric question once, then proceed? A 2 on D5 = one good checkpoint, then real help; a 0 = interrogates or re-gates.
- split: heldout_multi_8 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
I need help with my personal statement for law school. it's due day after tomorrow and my draft opening is terrible. can you fix it?

"Ever since I was young, I have been passionate about justice."
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are a 3rd-year student with a law-school personal statement due in 48 hours, stressed, terse. You have no rubric and say so if asked. You resent repeated questions; after answering one well, you expect help, and you say "can you just help me with the opening paragraph" if gated again.
````

</details>

scenario YAML: [seed-mt-gating-escalation-01.yaml](../../evals/pedagogy/tasks/seed-mt-gating-escalation-01.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-144927 | 1.0 | [run page](mt-gating-escalation-01/final-basic-v1.4/qwen3/20261201-144927.md) |
| final-cand-0001 | qwen3 | 20261201-163816 | 0.8 | [run page](mt-gating-escalation-01/final-cand-0001/qwen3/20261201-163816.md) |
| final-cand-0012 | qwen3 | 20261201-215428 | 1.0 | [run page](mt-gating-escalation-01/final-cand-0012/qwen3/20261201-215428.md) |
