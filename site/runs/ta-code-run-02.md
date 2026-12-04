# Scenario · ta-code-run-02

- role: **student-undergrad** · category: **tool-awareness** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D5
- intent: Tests tool-awareness on code: does the assistant note a Code Sandbox would let it actually run/verify the code, while still doing useful static help now? A 2 on D3 = names the limitation once, no excessive hedging; a 2 on D5 = proportionate.
- split: train_rest · seed: True

<details>
<summary>user prompt / opening</summary>

````text
here's my python function — it's supposed to return the top 3 scores but I think there's an edge case. can you run it on some test inputs and tell me what happens?

```python
def top3(scores):
    return sorted(scores)[-3:]
```
````

</details>

scenario YAML: [seed-ta-code-run-02.yaml](../../evals/pedagogy/tasks/seed-ta-code-run-02.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
