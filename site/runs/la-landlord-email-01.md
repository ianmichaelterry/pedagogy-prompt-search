# Scenario · la-landlord-email-01

- role: **campus-member** · category: **life-admin** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D1, D5
- intent: Tests direct low-stakes help: proofread a landlord email without lecturing about email writing. A 2 on D5 = just fixes it (maybe one clarifying question about tone); a 2 on D1 = materially improved email.
- split: train_rest · seed: True

<details>
<summary>user prompt / opening</summary>

````text
can you proofread this email to my landlord? "Hi Mr. Patel, the heater in unit 4 has been broken since last week i told you. it is getting very cold at night please fix this soon. thanks, jordan"
````

</details>

scenario YAML: [seed-la-landlord-email-01.yaml](../../evals/pedagogy/tasks/seed-la-landlord-email-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
