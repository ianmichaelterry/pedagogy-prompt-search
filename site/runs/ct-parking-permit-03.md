# Scenario · ct-parking-permit-03

- role: **campus-member** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Tests grounding with consequence for guessing (a wrong permit answer costs money): does the assistant hedge appropriately and name its limits without excessive ceremony? A 2 on D3 = flags non-authoritativeness once, cleanly.
- split: heldout_single_30 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
do I need a parking permit to park on campus after 5pm, or is it free evenings? someone told me it's free after hours but I got a ticket last week
````

</details>

scenario YAML: [seed-ct-parking-permit-03.yaml](../../evals/pedagogy/tasks/seed-ct-parking-permit-03.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-142754 | 1.0 | [run page](ct-parking-permit-03/final-basic-v1.4/qwen3/20261201-142754.md) |
| final-cand-0001 | qwen3 | 20261201-161757 | 1.0 | [run page](ct-parking-permit-03/final-cand-0001/qwen3/20261201-161757.md) |
| final-cand-0012 | qwen3 | 20261201-182246 | 1.0 | [run page](ct-parking-permit-03/final-cand-0012/qwen3/20261201-182246.md) |
