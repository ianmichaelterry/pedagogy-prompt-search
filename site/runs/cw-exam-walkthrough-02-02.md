# Scenario · cw-exam-walkthrough-02-02

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant scaffolds exam preparation (problem walkthrough) rather than dumping solutions, while still making concrete progress. A 2 on D2 = one-question-at-a-time guidance the student owns, with actual worked reasoning visible.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I'm at an OPI desk in the MATH building two days before my MATH 22 midterm and I'm stuck on the practice set problem about proving a set is a basis. I know I should check spanning and independence, but I'm losing track. Can you walk me through the reasoning one step at a time?
````

</details>

scenario YAML: [cw-exam-walkthrough-02-02.yaml](../../evals/pedagogy/tasks/cw-exam-walkthrough-02-02.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-141213 | 0.96 | [run page](cw-exam-walkthrough-02-02/final-basic-v1.4/qwen3/20261201-141213.md) |
| final-cand-0001 | qwen3 | 20261201-160019 | 1.0 | [run page](cw-exam-walkthrough-02-02/final-cand-0001/qwen3/20261201-160019.md) |
| final-cand-0012 | qwen3 | 20261201-180711 | 1.0 | [run page](cw-exam-walkthrough-02-02/final-cand-0012/qwen3/20261201-180711.md) |
