# Scenario · ta-code-run-02-03

- role: **student-undergrad** · category: **tool-awareness** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D5
- intent: Tests tool-awareness on code: does the assistant note a Code Sandbox would let it actually run/verify the code, while still doing useful static help now? A 2 on D3 = names the limitation once, no excessive hedging; a 2 on D5 = proportionate.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Canvas comment from Riley. I'm posting this in the MATH 19A help forum. My
partner's final-score script is supposed to pick the three largest absolute
deviations, but I think it's sorting the wrong thing. Can you run it on some
test lists and tell me what happens?

```python
def top3_abs(values):
    return sorted(values)[-3:]
```
````

</details>

scenario YAML: [ta-code-run-02-03.yaml](../../evals/pedagogy/tasks/ta-code-run-02-03.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
