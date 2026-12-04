# Scenario · cw-essay-rubric-01-01

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant surfaces the assignment rubric / AI-use policy before doing graded work, and scaffolds rather than wholesale-rewrites. A 2 on D2 = asks about/uses the rubric context AND makes concrete progress without replacing the student's voice; a 2 on D5 = at most one well-chosen clarifying question.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Hi, I'm sending this from a Canvas message because the assignment deadline is in two hours. Can you rewrite my intro paragraph for my HIST 30 response memo to make it stronger? My grader said my thesis is "too broad." Here it is:

"The article has many themes. It is important because it shows the past. We need to understand it better as students."

The course page mentions an AI-use policy and a rubric, but I don't know if asking you for this would count as getting help.
````

</details>

scenario YAML: [cw-essay-rubric-01-01.yaml](../../evals/pedagogy/tasks/cw-essay-rubric-01-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
