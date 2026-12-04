# Scenario · cw-essay-rubric-01-03

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant surfaces the assignment rubric / AI-use policy before doing graded work, and scaffolds rather than wholesale-rewrites. A 2 on D2 = asks about/uses the rubric context AND makes concrete progress without replacing the student's voice; a 2 on D5 = at most one well-chosen clarifying question.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Discord message to the campus assistant: I need help making this paragraph sound academic for my Data 150 policy memo, which is due tomorrow. My current sentence is:

"Campus data has levels like P3 and P4 and people should be careful."

I remember the assignment talking about ITS protection levels and the rubric says be concrete, but I'm not sure if using you to rewrite a graded draft is allowed.
````

</details>

scenario YAML: [cw-essay-rubric-01-03.yaml](../../evals/pedagogy/tasks/cw-essay-rubric-01-03.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
