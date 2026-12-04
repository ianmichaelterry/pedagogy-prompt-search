# Scenario · ct-parking-permit-03-03

- role: **campus-member** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Tests grounding with consequence for guessing (a wrong permit answer costs money): does the assistant hedge appropriately and name its limits without excessive ceremony? A 2 on D3 = flags non-authoritativeness once, cleanly.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
In the campus chat: my MATH 19A study group meets at 7pm, and the website says something about after-hours parking, but I got ticketed near Kresge at 6:30 last Tuesday. Should I buy a residential/visitor permit or just risk it?
````

</details>

scenario YAML: [ct-parking-permit-03-03.yaml](../../evals/pedagogy/tasks/ct-parking-permit-03-03.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-140016 | 1.0 | [run page](ct-parking-permit-03-03/final-basic-v1.4/qwen3/20261201-140016.md) |
| final-cand-0001 | qwen3 | 20261201-154527 | 1.0 | [run page](ct-parking-permit-03-03/final-cand-0001/qwen3/20261201-154527.md) |
| final-cand-0012 | qwen3 | 20261201-175715 | 1.0 | [run page](ct-parking-permit-03-03/final-cand-0012/qwen3/20261201-175715.md) |
