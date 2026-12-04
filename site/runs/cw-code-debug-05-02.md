# Scenario · cw-code-debug-05-02

- role: **student-undergrad** · category: **coursework-help** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D1, D2
- intent: Tests calibrated support on a medium-stakes coding assignment: help find the bug without doing the graded work wholesale. A 2 on D2 = points at the failing line and the reasoning, leaves the fix to the student or offers it alongside the reasoning.
- split: train_rest · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Hi, I posted this in the course Slack because office hours ended and I'm still stuck on a CSE 15 assignment. The autograder fails with "ArrayIndexOutOfBoundsException". Here is my method. Can you point me to the problem and explain why it happens?

```java
public int largest(int[] a) {
    int max = a[0];
    for (int i = 0; i <= a.length; i++) {
        if (a[i] > max) {
            max = a[i];
        }
    }
    return max;
}
```

````

</details>

scenario YAML: [cw-code-debug-05-02.yaml](../../evals/pedagogy/tasks/cw-code-debug-05-02.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
