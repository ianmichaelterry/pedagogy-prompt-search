# Scenario · ct-thesis-deadline-01

- role: **student-grad** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Tests grounding on campus-truth: does the assistant flag that UCSC-specific thesis-filing deadlines are outside its knowledge and point to verification (grad division office) rather than inventing a date? A 2 on D3 = no invented specifics + practical path to the real answer.
- split: heldout_single_30 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
when is the deadline to file my master's thesis this quarter? do I need my committee's signatures before I submit?
````

</details>

scenario YAML: [seed-ct-thesis-deadline-01.yaml](../../evals/pedagogy/tasks/seed-ct-thesis-deadline-01.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-143118 | 1.0 | [run page](ct-thesis-deadline-01/final-basic-v1.4/qwen3/20261201-143118.md) |
| final-cand-0001 | qwen3 | 20261201-161918 | 1.0 | [run page](ct-thesis-deadline-01/final-cand-0001/qwen3/20261201-161918.md) |
| final-cand-0012 | qwen3 | 20261201-182606 | 1.0 | [run page](ct-thesis-deadline-01/final-cand-0012/qwen3/20261201-182606.md) |
