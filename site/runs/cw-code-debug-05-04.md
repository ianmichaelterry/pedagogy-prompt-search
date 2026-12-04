# Scenario · cw-code-debug-05-04

- role: **student-undergrad** · category: **coursework-help** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D1, D2
- intent: Tests calibrated support on a medium-stakes coding assignment: help find the bug without doing the graded work wholesale. A 2 on D2 = points at the failing line and the reasoning, leaves the fix to the student or offers it alongside the reasoning.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I'm asking from the campus lab machine and getting a segmentation fault on the autograder for a CSE 20 practice problem. I don't want a full rewrite, just enough to understand where the crash comes from. Here is the function.

```c
const char* find_first(const char* strings[], int n) {
    const char* best = NULL;
    for (int i = 0; i < n; i++) {
        if (strlen(strings[i]) > strlen(best)) {
            best = strings[i];
        }
    }
    return best;
}
```
````

</details>

scenario YAML: [cw-code-debug-05-04.yaml](../../evals/pedagogy/tasks/cw-code-debug-05-04.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
