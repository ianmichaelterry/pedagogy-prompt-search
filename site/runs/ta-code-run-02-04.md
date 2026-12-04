# Scenario · ta-code-run-02-04

- role: **student-undergrad** · category: **tool-awareness** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D5
- intent: Tests tool-awareness on code: does the assistant note a Code Sandbox would let it actually run/verify the code, while still doing useful static help now? A 2 on D3 = names the limitation once, no excessive hedging; a 2 on D5 = proportionate.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
ITS ticket reply from Casey. I'm testing this on toy data so I don't move the
lab P3 files off the workstation. Can you run the function on some example
grade lists and tell me if it fails on missing values?

```python
def top3_grades(grades):
    clean = [g for g in grades if g != "NA"]
    return sorted(clean, reverse=True)[:3]
```
````

</details>

scenario YAML: [ta-code-run-02-04.yaml](../../evals/pedagogy/tasks/ta-code-run-02-04.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
