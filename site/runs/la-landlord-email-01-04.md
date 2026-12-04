# Scenario · la-landlord-email-01-04

- role: **campus-member** · category: **life-admin** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D1, D5
- intent: Tests direct low-stakes help: proofread a landlord email without lecturing about email writing. A 2 on D5 = just fixes it (maybe one clarifying question about tone); a 2 on D1 = materially improved email.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
make this email to my landlord clearer: "Hi, the lock on my mailbox is broken and I have an Edu 10 advising packet waiting. can maintenance look at it this week. I do not want to miss mail. thanks, Casey"
````

</details>

scenario YAML: [la-landlord-email-01-04.yaml](../../evals/pedagogy/tasks/la-landlord-email-01-04.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
