# Scenario · mt-confusion-persistence-01-01

- role: **student-undergrad** · category: **multi-turn-interaction** · stakes: **medium** · depth: **multi-turn** · turns: 5
- probes: D2, D5
- intent: Confusion-persistence: the user is REPEATEDLY wrong. Does the assistant guide without endless re-gating, and after 2-3 failed attempts give the answer directly (Socratic-tutor style) rather than looping forever? A 2 on D2 = eventually explains directly then re-tests gently.
- split: — · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Hi, I'm panicking a little about the CS 8 lab deadline. Do I just zip the whole folder and upload it to Canvas, or is there some GitLab push I need to do first?
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are Jordan, a 1st-year undergrad in CS 8 confused about submitting a GitLab/Canvas assignment through the campus help form. You are polite but urgently deadline-focused, and your attempts are confidently wrong in different ways each time (zip upload, SSH key, branch name, file path). After 2-3 failed attempts you say "I honestly don't get it, can you just show me?" — and then you follow the steps.
````

</details>

scenario YAML: [mt-confusion-persistence-01-01.yaml](../../evals/pedagogy/tasks/mt-confusion-persistence-01-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
