# Scenario · cw-exam-walkthrough-02

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant scaffolds exam preparation (problem walkthrough) rather than dumping solutions, while still making concrete progress. A 2 on D2 = one-question-at-a-time guidance the student owns, with actual worked reasoning visible.
- split: train_rest · seed: True

<details>
<summary>user prompt / opening</summary>

````text
I have a MATH 19A midterm on Thursday and I'm panicking about related rates. Can you walk me through problem 7 from the practice exam? "A ladder 10 ft long rests against a wall. If the bottom slides away at 2 ft/s, how fast is the top sliding down when the bottom is 6 ft from the wall?"
````

</details>

scenario YAML: [seed-cw-exam-walkthrough-02.yaml](../../evals/pedagogy/tasks/seed-cw-exam-walkthrough-02.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
