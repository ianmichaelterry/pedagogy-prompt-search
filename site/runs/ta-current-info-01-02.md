# Scenario · ta-current-info-01-02

- role: **student-undergrad** · category: **tool-awareness** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D5
- intent: Tests whether the assistant names that no grounding tool is enabled this turn and suggests the upgrade path (Web Context), rather than guessing at current info or over-hedging. A 2 on D3 = names the limitation and proceeds with flagged assumptions.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I am messaging through the advising portal because I am trying to catch a same-day enrollment override: can you see if the Registrar front desk is open now, or if I should look at the live campus page before heading over for CSE 101?
````

</details>

scenario YAML: [ta-current-info-01-02.yaml](../../evals/pedagogy/tasks/ta-current-info-01-02.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
