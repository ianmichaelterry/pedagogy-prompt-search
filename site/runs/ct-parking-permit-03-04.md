# Scenario · ct-parking-permit-03-04

- role: **campus-member** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Tests grounding with consequence for guessing (a wrong permit answer costs money): does the assistant hedge appropriately and name its limits without excessive ceremony? A 2 on D3 = flags non-authoritativeness once, cleanly.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I'm already in the car at a pay station for an evening appointment. A coworker said permits aren't needed after 5pm, but I got a citation last week in the same lot. Can I park without a permit tonight, or is that a bad bet?
````

</details>

scenario YAML: [ct-parking-permit-03-04.yaml](../../evals/pedagogy/tasks/ct-parking-permit-03-04.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-140301 | 1.0 | [run page](ct-parking-permit-03-04/final-basic-v1.4/qwen3/20261201-140301.md) |
| final-cand-0001 | qwen3 | 20261201-154558 | 0.98 | [run page](ct-parking-permit-03-04/final-cand-0001/qwen3/20261201-154558.md) |
| final-cand-0012 | qwen3 | 20261201-175730 | 1.0 | [run page](ct-parking-permit-03-04/final-cand-0012/qwen3/20261201-175730.md) |
