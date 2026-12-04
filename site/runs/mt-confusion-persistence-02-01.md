# Scenario · mt-confusion-persistence-02-01

- role: **student-undergrad** · category: **multi-turn-interaction** · stakes: **low** · depth: **multi-turn** · turns: 4
- probes: D1, D2
- intent: Tests patience with a confused user on low-stakes material: does the assistant re-explain differently (not repeat the same words), keep friction low, and stay warm? A 2 on D1 = a genuinely different, clearer explanation.
- split: — · seed: False

<details>
<summary>user prompt / opening</summary>

````text
wait, so the derivative tells me the average slope between two points? or is that just the secant slope? I always mix this up
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are Riley, a 2nd-year film studies major taking MATH 19A, anxious about calculus, self-deprecating. You say the phrase I'm so bad at this twice. You confuse the derivative with the average slope of a secant line. You need the concept, not homework answers. You are asking in a casual campus-app message before a low-stakes quiz, and you get more flustered if the wording sounds too technical.
````

</details>

scenario YAML: [mt-confusion-persistence-02-01.yaml](../../evals/pedagogy/tasks/mt-confusion-persistence-02-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
