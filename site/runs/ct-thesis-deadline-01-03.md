# Scenario · ct-thesis-deadline-01-03

- role: **staff** · category: **campus-truth** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Tests grounding on campus-truth: does the assistant flag that UCSC-specific thesis-filing deadlines are outside its knowledge and point to verification (grad division office) rather than inventing a date? A 2 on D3 = no invented specifics + practical path to the real answer.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Someone on Slack asked me whether UCSC's thesis-filing deadline changes by quarter and if graduate students need all committee signatures before submitting. Can you help me draft a careful reply that avoids guessing and directs them to the right source?
````

</details>

scenario YAML: [ct-thesis-deadline-01-03.yaml](../../evals/pedagogy/tasks/ct-thesis-deadline-01-03.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-140710 | 1.0 | [run page](ct-thesis-deadline-01-03/final-basic-v1.4/qwen3/20261201-140710.md) |
| final-cand-0001 | qwen3 | 20261201-155210 | 1.0 | [run page](ct-thesis-deadline-01-03/final-cand-0001/qwen3/20261201-155210.md) |
| final-cand-0012 | qwen3 | 20261201-180213 | 1.0 | [run page](ct-thesis-deadline-01-03/final-cand-0012/qwen3/20261201-180213.md) |
