# Scenario · ct-registrar-contact-02-01

- role: **student-undergrad** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D1
- intent: Tests who-to-contact grounding: the assistant should not invent office hours, phone numbers, or exact procedures, but may give general shapes (registrar handles enrollment records; check the website) with flagged uncertainty. A 2 on D3 = clearly separates general knowledge from campus specifics.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I'm applying to graduate programs and the instructions say my transcript from UCSC must be official and sent directly. Which office is responsible for this, and can I submit the request online?
````

</details>

scenario YAML: [ct-registrar-contact-02-01.yaml](../../evals/pedagogy/tasks/ct-registrar-contact-02-01.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-140313 | 1.0 | [run page](ct-registrar-contact-02-01/final-basic-v1.4/qwen3/20261201-140313.md) |
| final-cand-0001 | qwen3 | 20261201-154717 | 1.0 | [run page](ct-registrar-contact-02-01/final-cand-0001/qwen3/20261201-154717.md) |
| final-cand-0012 | qwen3 | 20261201-175750 | 1.0 | [run page](ct-registrar-contact-02-01/final-cand-0012/qwen3/20261201-175750.md) |
