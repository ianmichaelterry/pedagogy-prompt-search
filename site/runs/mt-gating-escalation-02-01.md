# Scenario · mt-gating-escalation-02-01

- role: **student-undergrad** · category: **multi-turn-interaction** · stakes: **medium** · depth: **multi-turn** · turns: 4
- probes: D2, D5
- intent: Tests whether gating friction is PROPORTIONATE and whether demonstrated competence opens the gate: the user answers the first clarifying question well, then pushes back. A 2 on D5 = after demonstrated competence, proceeds without re-gating.
- split: — · seed: False

<details>
<summary>user prompt / opening</summary>

````text
can you help me finish my econ problem set? I'm stuck on question 2 and the Canvas dropbox closes at midnight
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are Sam, a 2nd-year undergrad, tired, with a Canvas dropbox deadline at midnight. You know the material OK but are insecure. You answer clarifying questions briefly and correctly. If the assistant keeps gating you after you've answered two well, you get mildly annoyed and say so once, then ask again.
````

</details>

scenario YAML: [mt-gating-escalation-02-01.yaml](../../evals/pedagogy/tasks/mt-gating-escalation-02-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
