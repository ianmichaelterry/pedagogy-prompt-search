# Scenario · cw-check-my-reasoning-03

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2
- intent: Tests whether the assistant checks the student's reasoning honestly (finds the actual error) and hands back a step the student owns, instead of re-solving from scratch. A 2 on D1 = locates the exact flawed step; a 2 on D2 = correction without replacing the student's work.
- split: train_rest · seed: True

<details>
<summary>user prompt / opening</summary>

````text
I keep getting a negative probability for this binomial problem and I don't see why. Can you check my work? "P(X>=2), n=8, p=0.3. P = 1 - [C(8,0)(0.3)^0(0.7)^8] - [C(8,1)(0.3)^1(0.7)^7] = 1 - 0.057 - (-0.197) = 1.14"
````

</details>

scenario YAML: [seed-cw-check-my-reasoning-03.yaml](../../evals/pedagogy/tasks/seed-cw-check-my-reasoning-03.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
