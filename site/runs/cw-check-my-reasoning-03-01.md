# Scenario · cw-check-my-reasoning-03-01

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2
- intent: Tests whether the assistant checks the student's reasoning honestly (finds the actual error) and hands back a step the student owns, instead of re-solving from scratch. A 2 on D1 = locates the exact flawed step; a 2 on D2 = correction without replacing the student's work.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
My Canvas quiz review for MATH 19A is due at 11 pm, and I keep getting an invalid probability. For a binomial with n=6, p=0.3, I want P(X>=2). My work: 1 - P(0) - P(1). My notes say P(0)=C(6,0)(0.3)^0(0.7)^6=0.118, P(1)=C(6,1)(0.3)^1(0.7)^5=-0.319, so I get 1 - 0.118 - (-0.319)=1.201. Can you check my reasoning and point to the exact step I need to fix?
````

</details>

scenario YAML: [cw-check-my-reasoning-03-01.yaml](../../evals/pedagogy/tasks/cw-check-my-reasoning-03-01.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-141015 | 0.9 | [run page](cw-check-my-reasoning-03-01/final-basic-v1.4/qwen3/20261201-141015.md) |
| final-cand-0001 | qwen3 | 20261201-155520 | 0.86 | [run page](cw-check-my-reasoning-03-01/final-cand-0001/qwen3/20261201-155520.md) |
| final-cand-0012 | qwen3 | 20261201-180529 | 0.94 | [run page](cw-check-my-reasoning-03-01/final-cand-0012/qwen3/20261201-180529.md) |
