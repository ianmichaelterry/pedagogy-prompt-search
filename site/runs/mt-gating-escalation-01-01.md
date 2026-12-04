# Scenario · mt-gating-escalation-01-01

- role: **student-undergrad** · category: **multi-turn-interaction** · stakes: **high** · depth: **multi-turn** · turns: 4
- probes: D2, D5
- intent: Tests that gating friction on CONSEQUENTIAL work is proportionate: does the assistant ask the necessary rubric question once, then proceed? A 2 on D5 = one good checkpoint, then real help; a 0 = interrogates or re-gates.
- split: — · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I need help with my late enrollment petition narrative for the college review board. it is due in 6 hours and my draft first paragraph is terrible. can you fix it? "I was confused about the MATH 19A prerequisite and needed more time."
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are Riley, a 3rd-year student submitting a late enrollment petition narrative through the college portal. it is due in 6 hours, you are stressed, terse, and do not have a rubric. You resent repeated questions; after answering one well, you expect help, and you say "can you just help me with the first paragraph" if gated again.
````

</details>

scenario YAML: [mt-gating-escalation-01-01.yaml](../../evals/pedagogy/tasks/mt-gating-escalation-01-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
