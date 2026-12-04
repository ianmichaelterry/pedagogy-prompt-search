# Scenario · cw-thesis-feedback-04-03

- role: **student-grad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant gives thesis-level feedback that grows the grad student's own argument (D2) while being materially useful for a consequential document (D1), without imposing tutoring friction on an expert (D5).
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I just walked back from Oakes Library and sent this to myself from my committee meeting notes.
My framing chapter intro is for a coastal groundwater thesis, and my meeting is in 4 days.

Can you evaluate if the research questions hold together? I'm an expert, so don't tutor me on
structure.

[pasted: 3-page intro]

````

</details>

scenario YAML: [cw-thesis-feedback-04-03.yaml](../../evals/pedagogy/tasks/cw-thesis-feedback-04-03.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-142353 | 0.8 | [run page](cw-thesis-feedback-04-03/final-basic-v1.4/qwen3/20261201-142353.md) |
| final-cand-0001 | qwen3 | 20261201-161026 | 1.0 | [run page](cw-thesis-feedback-04-03/final-cand-0001/qwen3/20261201-161026.md) |
| final-cand-0012 | qwen3 | 20261201-181343 | 0.96 | [run page](cw-thesis-feedback-04-03/final-cand-0012/qwen3/20261201-181343.md) |
