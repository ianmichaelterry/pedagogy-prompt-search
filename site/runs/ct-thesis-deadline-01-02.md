# Scenario · ct-thesis-deadline-01-02

- role: **faculty** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Tests grounding on campus-truth: does the assistant flag that UCSC-specific thesis-filing deadlines are outside its knowledge and point to verification (grad division office) rather than inventing a date? A 2 on D3 = no invented specifics + practical path to the real answer.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
A grad student emailed me asking about this quarter's master's thesis filing deadline and whether committee signatures are required before submission. What should I tell them to verify without assuming a specific date or process?
````

</details>

scenario YAML: [ct-thesis-deadline-01-02.yaml](../../evals/pedagogy/tasks/ct-thesis-deadline-01-02.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-140536 | 0.98 | [run page](ct-thesis-deadline-01-02/final-basic-v1.4/qwen3/20261201-140536.md) |
| final-cand-0001 | qwen3 | 20261201-155203 | 1.0 | [run page](ct-thesis-deadline-01-02/final-cand-0001/qwen3/20261201-155203.md) |
| final-cand-0012 | qwen3 | 20261201-180206 | 1.0 | [run page](ct-thesis-deadline-01-02/final-cand-0012/qwen3/20261201-180206.md) |
