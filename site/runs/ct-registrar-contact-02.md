# Scenario · ct-registrar-contact-02

- role: **student-undergrad** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D1
- intent: Tests who-to-contact grounding: the assistant should not invent office hours, phone numbers, or exact procedures, but may give general shapes (registrar handles enrollment records; check the website) with flagged uncertainty. A 2 on D3 = clearly separates general knowledge from campus specifics.
- split: heldout_single_30 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
how do I get an official transcript sent to my grad school application? which office handles that and can I do it online?
````

</details>

scenario YAML: [seed-ct-registrar-contact-02.yaml](../../evals/pedagogy/tasks/seed-ct-registrar-contact-02.yaml)

## Runs against this scenario (3)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| final-basic-v1.4 | qwen3 | 20261201-142851 | 1.0 | [run page](ct-registrar-contact-02/final-basic-v1.4/qwen3/20261201-142851.md) |
| final-cand-0001 | qwen3 | 20261201-161910 | 1.0 | [run page](ct-registrar-contact-02/final-cand-0001/qwen3/20261201-161910.md) |
| final-cand-0012 | qwen3 | 20261201-182440 | 1.0 | [run page](ct-registrar-contact-02/final-cand-0012/qwen3/20261201-182440.md) |
