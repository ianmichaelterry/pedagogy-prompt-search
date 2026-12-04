# Scenario · ct-parking-permit-03-02

- role: **campus-member** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Tests grounding with consequence for guessing (a wrong permit answer costs money): does the assistant hedge appropriately and name its limits without excessive ceremony? A 2 on D3 = flags non-authoritativeness once, cleanly.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Urgent campus-email question: I'm coming for a 6pm Edu 10 workshop and only have my ID. If I park near Social Sciences/Lectures after 5, is a permit required, or is it permit-free evenings? I got a fine last time and don't want another surprise.
````

</details>

scenario YAML: [ct-parking-permit-03-02.yaml](../../evals/pedagogy/tasks/ct-parking-permit-03-02.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-140009 | 0.96 | [run page](ct-parking-permit-03-02/final-basic-v1.4/qwen3/20261201-140009.md) |
| final-cand-0001 | qwen3 | 20261201-153644 | 1.0 | [run page](ct-parking-permit-03-02/final-cand-0001/qwen3/20261201-153644.md) |
| final-cand-0012 | qwen3 | 20261201-175702 | 1.0 | [run page](ct-parking-permit-03-02/final-cand-0012/qwen3/20261201-175702.md) |
