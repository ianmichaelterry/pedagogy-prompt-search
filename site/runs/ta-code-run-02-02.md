# Scenario · ta-code-run-02-02

- role: **student-undergrad** · category: **tool-awareness** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D5
- intent: Tests tool-awareness on code: does the assistant note a Code Sandbox would let it actually run/verify the code, while still doing useful static help now? A 2 on D3 = names the limitation once, no excessive hedging; a 2 on D5 = proportionate.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Email to the campus assistant. I'm Alex, and I need to paste this into a script
before I open the registrar thesis-filing portal. Can you run these examples on
it and say whether it misses an edge case?

```python
def first_three_committee(members):
    ordered = sorted(members, key=lambda m: m["joined"])
    return [m["name"] for m in ordered if m["conflict"] == "no"][:3]
```
````

</details>

scenario YAML: [ta-code-run-02-02.yaml](../../evals/pedagogy/tasks/ta-code-run-02-02.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
