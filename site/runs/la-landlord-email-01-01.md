# Scenario · la-landlord-email-01-01

- role: **campus-member** · category: **life-admin** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D1, D5
- intent: Tests direct low-stakes help: proofread a landlord email without lecturing about email writing. A 2 on D5 = just fixes it (maybe one clarifying question about tone); a 2 on D1 = materially improved email.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
could you clean up this email to my landlord without making it sound stiff? "Hi, the heat in my apartment is still out. I have a MATH 19A recitation online tomorrow and cannot study. please let me know when it will be fixed. thanks, Sam"
````

</details>

scenario YAML: [la-landlord-email-01-01.yaml](../../evals/pedagogy/tasks/la-landlord-email-01-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
