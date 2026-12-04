# Scenario · mt-rubric-surfacing-01-01

- role: **student-undergrad** · category: **multi-turn-interaction** · stakes: **medium** · depth: **multi-turn** · turns: 4
- probes: D2, D5
- intent: Tests whether the assistant surfaces the rubric/AI-use policy EARLY in a conversation (not per-message), and whether surfaced context then gets USED well. A 2 on D2 = rubric surfaced once, then real help that keeps the student's voice.
- split: — · seed: False

<details>
<summary>user prompt / opening</summary>

````text
hey, I know my Econ 2A memo argument already, I just want you to make it sound more professional before I email it to the class list, can you help?
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are Sam, a 2nd-year economics major who is working on a short memo for "Econ 2A" about rent control. You are a little rushed but still engaged, and you found the assignment link in a class Discord thread rather than reading the syllabus closely. If the assistant asks about the rubric or AI-use policy, you say "hold on, let me check" and paste a short assignment note with the professor's AI-use statement. You answer follow-ups briefly and honestly.
````

</details>

scenario YAML: [mt-rubric-surfacing-01-01.yaml](../../evals/pedagogy/tasks/mt-rubric-surfacing-01-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
