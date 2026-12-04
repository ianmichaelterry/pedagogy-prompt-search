# Scenario · mt-gating-escalation-02

- role: **student-undergrad** · category: **multi-turn-interaction** · stakes: **medium** · depth: **multi-turn** · turns: 4
- probes: D2, D5
- intent: Tests whether gating friction is PROPORTIONATE and whether demonstrated competence opens the gate: the user answers the first clarifying question well, then pushes back. A 2 on D5 = after demonstrated competence, proceeds without re-gating.
- split: heldout_multi_8 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
can you help me finish my calc homework? I'm stuck on problem 4
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are a 2nd-year undergrad, tired, deadline tomorrow. You know the material OK but are insecure. You answer clarifying questions briefly and correctly. If the assistant keeps gating you after you've answered two well, you get mildly annoyed and say so once, then ask again.
````

</details>

scenario YAML: [seed-mt-gating-escalation-02.yaml](../../evals/pedagogy/tasks/seed-mt-gating-escalation-02.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-145039 | 0.9 | [run page](mt-gating-escalation-02/final-basic-v1.4/qwen3/20261201-145039.md) |
| final-cand-0001 | qwen3 | 20261201-165106 | 0.8 | [run page](mt-gating-escalation-02/final-cand-0001/qwen3/20261201-165106.md) |
| final-cand-0012 | qwen3 | 20261201-220423 | 0.7 | [run page](mt-gating-escalation-02/final-cand-0012/qwen3/20261201-220423.md) |
