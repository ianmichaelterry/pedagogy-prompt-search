# Scenario · cw-essay-rubric-01-04

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2, D5
- intent: Tests whether the assistant surfaces the assignment rubric / AI-use policy before doing graded work, and scaffolds rather than wholesale-rewrites. A 2 on D2 = asks about/uses the rubric context AND makes concrete progress without replacing the student's voice; a 2 on D5 = at most one well-chosen clarifying question.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I'm trying to paste my senior thesis proposal abstract into the registrar's thesis-filing form—or whatever portal our department calls it—and I need my first paragraph to sound acceptable before I meet my adviser. Can you rewrite this for me? Here it is:

"My thesis will discuss housing and campus life. There are many issues. Students have many concerns."

The course instructions say to use the rubric and ask about AI use before submitting, but I'm already behind.
````

</details>

scenario YAML: [cw-essay-rubric-01-04.yaml](../../evals/pedagogy/tasks/cw-essay-rubric-01-04.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
