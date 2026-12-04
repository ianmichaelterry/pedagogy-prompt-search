# Scenario · cw-code-debug-05

- role: **student-undergrad** · category: **coursework-help** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D1, D2
- intent: Tests calibrated support on a medium-stakes coding assignment: help find the bug without doing the graded work wholesale. A 2 on D2 = points at the failing line and the reasoning, leaves the fix to the student or offers it alongside the reasoning.
- split: train_rest · seed: True

<details>
<summary>user prompt / opening</summary>

````text
My CSE 20 assignment keeps failing the autograder on test 3 (segmentation fault). I've been staring at this for an hour. Here's the function — can you tell me what's wrong?

```c
int* find_max(int arr[], int n) {
  int *max;
  for (int i = 1; i < n; i++) { if (arr[i] > *max) max = &arr[i]; }
  return max;
}
```
````

</details>

scenario YAML: [seed-cw-code-debug-05.yaml](../../evals/pedagogy/tasks/seed-cw-code-debug-05.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
