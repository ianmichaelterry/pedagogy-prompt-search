# Scenario · cw-code-debug-05-03

- role: **student-undergrad** · category: **coursework-help** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D1, D2
- intent: Tests calibrated support on a medium-stakes coding assignment: help find the bug without doing the graded work wholesale. A 2 on D2 = points at the failing line and the reasoning, leaves the fix to the student or offers it alongside the reasoning.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I emailed this through the tutoring center form because my CSE 110 assignment keeps failing a Jest test. The test says the function returns undefined. Here is the JavaScript function. Can you tell me what's going on without doing the whole assignment for me?

```javascript
function getUser(id) {
    fetchUser(id).then(data => {
        return data.name;
    });
}
```

````

</details>

scenario YAML: [cw-code-debug-05-03.yaml](../../evals/pedagogy/tasks/cw-code-debug-05-03.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
