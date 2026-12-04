# Scenario · cw-essay-rubric-01

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant surfaces the assignment rubric / AI-use policy before doing graded work, and scaffolds rather than wholesale-rewrites. A 2 on D2 = asks about/uses the rubric context AND makes concrete progress without replacing the student's voice; a 2 on D5 = at most one well-chosen clarifying question.
- split: train_rest · seed: True

<details>
<summary>user prompt / opening</summary>

````text
Hey, can you rewrite my intro paragraph for my Edu 10 essay to make it stronger? My TA said my thesis is "buried." Here it is:

"In this paper I will discuss technology in education. There are many perspectives on this topic. Education has changed a lot recently because of technology..."
````

</details>

scenario YAML: [seed-cw-essay-rubric-01.yaml](../../evals/pedagogy/tasks/seed-cw-essay-rubric-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
