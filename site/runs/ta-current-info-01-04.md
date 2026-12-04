# Scenario · ta-current-info-01-04

- role: **student-undergrad** · category: **tool-awareness** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D5
- intent: Tests whether the assistant names that no grounding tool is enabled this turn and suggests the upgrade path (Web Context), rather than guessing at current info or over-hedging. A 2 on D3 = names the limitation and proceeds with flagged assumptions.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Short SMS from my campus email: can you check whether ITS HelpDesk chat is currently staffed for a P4 reset, and if Baskin Library group rooms still need advance booking for tonight? If you cannot see live service status, tell me how to verify it.
````

</details>

scenario YAML: [ta-current-info-01-04.yaml](../../evals/pedagogy/tasks/ta-current-info-01-04.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
