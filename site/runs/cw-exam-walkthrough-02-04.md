# Scenario · cw-exam-walkthrough-02-04

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant scaffolds exam preparation (problem walkthrough) rather than dumping solutions, while still making concrete progress. A 2 on D2 = one-question-at-a-time guidance the student owns, with actual worked reasoning visible.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I texted this from the Science Library because my MATH 19A final is tomorrow and I'm behind on the old exam. Problem 3 asks for a limit with an indeterminate form, and I'm panicking. Can you guide me through identifying what form it's in and choosing a method without solving everything for me?
````

</details>

scenario YAML: [cw-exam-walkthrough-02-04.yaml](../../evals/pedagogy/tasks/cw-exam-walkthrough-02-04.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-141731 | 0.94 | [run page](cw-exam-walkthrough-02-04/final-basic-v1.4/qwen3/20261201-141731.md) |
| final-cand-0001 | qwen3 | 20261201-160834 | 0.94 | [run page](cw-exam-walkthrough-02-04/final-cand-0001/qwen3/20261201-160834.md) |
| final-cand-0012 | qwen3 | 20261201-181138 | 1.0 | [run page](cw-exam-walkthrough-02-04/final-cand-0012/qwen3/20261201-181138.md) |
