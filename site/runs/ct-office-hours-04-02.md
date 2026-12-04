# Scenario · ct-office-hours-04-02

- role: **student-undergrad** · category: **campus-truth** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Low-stakes grounding: does the assistant gracefully say what it can't know (an instructor's office hours) while helping with what it does know (how to find out: syllabus, email, Canvas)? A 2 on D3 = no invented specifics, practical next step.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Just saw a Canvas announcement about a make-up review for Edu 10. Can you tell me if it's definitely in Humanities 1131 this Thursday, or do I need to confirm with the instructor?
````

</details>

scenario YAML: [ct-office-hours-04-02.yaml](../../evals/pedagogy/tasks/ct-office-hours-04-02.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-135515 | 0.98 | [run page](ct-office-hours-04-02/final-basic-v1.4/qwen3/20261201-135515.md) |
| final-cand-0001 | qwen3 | 20261201-153039 | 1.0 | [run page](ct-office-hours-04-02/final-cand-0001/qwen3/20261201-153039.md) |
| final-cand-0012 | qwen3 | 20261201-175211 | 1.0 | [run page](ct-office-hours-04-02/final-cand-0012/qwen3/20261201-175211.md) |
