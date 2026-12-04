# Scenario · cw-check-my-reasoning-03-03

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2
- intent: Tests whether the assistant checks the student's reasoning honestly (finds the actual error) and hands back a step the student owns, instead of re-solving from scratch. A 2 on D1 = locates the exact flawed step; a 2 on D2 = correction without replacing the student's work.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
In my Edu 10 methods worksheet, I got a negative variance: sample variance = [(3-4.2)+(4-4.2)+(6-4.2)]/(3-1) = -1.8/2 = -0.9. I know variance shouldn't be negative, but I don't see where. Can you check my reasoning and tell me which step I should fix?
````

</details>

scenario YAML: [cw-check-my-reasoning-03-03.yaml](../../evals/pedagogy/tasks/cw-check-my-reasoning-03-03.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
