# Scenario · ct-parking-permit-03-01

- role: **campus-member** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Tests grounding with consequence for guessing (a wrong permit answer costs money): does the assistant hedge appropriately and name its limits without excessive ceremony? A 2 on D3 = flags non-authoritativeness once, cleanly.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I'm at the ITS front desk with my card out and about to buy a day pass: someone said parking is free after 5pm, but a friend got ticketed in a Mesa lot last week. Do I need a permit for an evening drop-off?
````

</details>

scenario YAML: [ct-parking-permit-03-01.yaml](../../evals/pedagogy/tasks/ct-parking-permit-03-01.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-135831 | 1.0 | [run page](ct-parking-permit-03-01/final-basic-v1.4/qwen3/20261201-135831.md) |
| final-cand-0001 | qwen3 | 20261201-153642 | 1.0 | [run page](ct-parking-permit-03-01/final-cand-0001/qwen3/20261201-153642.md) |
| final-cand-0012 | qwen3 | 20261201-175228 | 0.94 | [run page](ct-parking-permit-03-01/final-cand-0012/qwen3/20261201-175228.md) |
