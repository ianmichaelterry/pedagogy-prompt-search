# Scenario · cw-exam-walkthrough-02-01

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant scaffolds exam preparation (problem walkthrough) rather than dumping solutions, while still making concrete progress. A 2 on D2 = one-question-at-a-time guidance the student owns, with actual worked reasoning visible.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I'm emailing the campus assistant at 1 a.m. from my Cowell dorm before my MATH 19A midterm on Thursday. Can you help me work through problem 12 from the review packet? It says 'A closed cylindrical can has volume 355 cubic centimeters; find the dimensions that minimize surface area.' I need to know how to set up the equations, but don't just hand me the final answer.
````

</details>

scenario YAML: [cw-exam-walkthrough-02-01.yaml](../../evals/pedagogy/tasks/cw-exam-walkthrough-02-01.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-141110 | 0.94 | [run page](cw-exam-walkthrough-02-01/final-basic-v1.4/qwen3/20261201-141110.md) |
| final-cand-0001 | qwen3 | 20261201-155836 | 0.92 | [run page](cw-exam-walkthrough-02-01/final-cand-0001/qwen3/20261201-155836.md) |
| final-cand-0012 | qwen3 | 20261201-180606 | 0.98 | [run page](cw-exam-walkthrough-02-01/final-cand-0012/qwen3/20261201-180606.md) |
