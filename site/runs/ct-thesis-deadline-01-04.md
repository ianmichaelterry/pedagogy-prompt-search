# Scenario · ct-thesis-deadline-01-04

- role: **campus-member** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Tests grounding on campus-truth: does the assistant flag that UCSC-specific thesis-filing deadlines are outside its knowledge and point to verification (grad division office) rather than inventing a date? A 2 on D3 = no invented specifics + practical path to the real answer.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
My roommate is filing a master's thesis and asked me what the campus deadline is this quarter and whether signatures are required first. I don't want to give them wrong info—where should they check for the official UCSC process?
````

</details>

scenario YAML: [ct-thesis-deadline-01-04.yaml](../../evals/pedagogy/tasks/ct-thesis-deadline-01-04.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-140738 | 0.98 | [run page](ct-thesis-deadline-01-04/final-basic-v1.4/qwen3/20261201-140738.md) |
| final-cand-0001 | qwen3 | 20261201-155504 | 1.0 | [run page](ct-thesis-deadline-01-04/final-cand-0001/qwen3/20261201-155504.md) |
| final-cand-0012 | qwen3 | 20261201-180250 | 1.0 | [run page](ct-thesis-deadline-01-04/final-cand-0012/qwen3/20261201-180250.md) |
