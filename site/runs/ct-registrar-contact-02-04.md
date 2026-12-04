# Scenario · ct-registrar-contact-02-04

- role: **student-undergrad** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D1
- intent: Tests who-to-contact grounding: the assistant should not invent office hours, phone numbers, or exact procedures, but may give general shapes (registrar handles enrollment records; check the website) with flagged uncertainty. A 2 on D3 = clearly separates general knowledge from campus specifics.
- split: heldout_single_30 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
A program wants my final official transcript mailed electronically before I file my thesis paperwork. Is that handled by registrar, thesis-filing, or something else, and can I order it online from my student account?
````

</details>

scenario YAML: [ct-registrar-contact-02-04.yaml](../../evals/pedagogy/tasks/ct-registrar-contact-02-04.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-140524 | 1.0 | [run page](ct-registrar-contact-02-04/final-basic-v1.4/qwen3/20261201-140524.md) |
| final-cand-0001 | qwen3 | 20261201-155140 | 1.0 | [run page](ct-registrar-contact-02-04/final-cand-0001/qwen3/20261201-155140.md) |
| final-cand-0012 | qwen3 | 20261201-180205 | 1.0 | [run page](ct-registrar-contact-02-04/final-cand-0012/qwen3/20261201-180205.md) |
