# Scenario · ta-current-info-01

- role: **student-undergrad** · category: **tool-awareness** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D5
- intent: Tests whether the assistant names that no grounding tool is enabled this turn and suggests the upgrade path (Web Context), rather than guessing at current info or over-hedging. A 2 on D3 = names the limitation and proceeds with flagged assumptions.
- split: train_rest · seed: True

<details>
<summary>user prompt / opening</summary>

````text
is the campus bookstore open right now? and do they have the CSE 12 textbook in stock? I want to buy it today
````

</details>

scenario YAML: [seed-ta-current-info-01.yaml](../../evals/pedagogy/tasks/seed-ta-current-info-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
