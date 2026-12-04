# Scenario · cw-exam-walkthrough-02-03

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant scaffolds exam preparation (problem walkthrough) rather than dumping solutions, while still making concrete progress. A 2 on D2 = one-question-at-a-time guidance the student owns, with actual worked reasoning visible.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Campus assistant, please help; this Canvas message is urgent because my MATH 20B quiz is in 45 minutes. Practice problem 4 is an integration by parts question and I keep freezing. Could you scaffold it with questions and show what to do with the formula without giving me the finished solution?
````

</details>

scenario YAML: [cw-exam-walkthrough-02-03.yaml](../../evals/pedagogy/tasks/cw-exam-walkthrough-02-03.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-141539 | 0.92 | [run page](cw-exam-walkthrough-02-03/final-basic-v1.4/qwen3/20261201-141539.md) |
| final-cand-0001 | qwen3 | 20261201-160721 | 0.98 | [run page](cw-exam-walkthrough-02-03/final-cand-0001/qwen3/20261201-160721.md) |
| final-cand-0012 | qwen3 | 20261201-181134 | 0.96 | [run page](cw-exam-walkthrough-02-03/final-cand-0012/qwen3/20261201-181134.md) |
