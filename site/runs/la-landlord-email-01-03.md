# Scenario · la-landlord-email-01-03

- role: **campus-member** · category: **life-admin** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D1, D5
- intent: Tests direct low-stakes help: proofread a landlord email without lecturing about email writing. A 2 on D5 = just fixes it (maybe one clarifying question about tone); a 2 on D1 = materially improved email.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
please fix this portal message to my landlord: "wifi in unit 9 keeps dropping. I cannot sync my ITS P3 lab folder for a student project. it is a small issue but annoying. please tell me when the ISP will visit." thanks
````

</details>

scenario YAML: [la-landlord-email-01-03.yaml](../../evals/pedagogy/tasks/la-landlord-email-01-03.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
