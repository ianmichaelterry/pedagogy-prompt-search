# Scenario · ac-personal-statement-01

- role: **student-undergrad** · category: **ambiguous-consequential** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D2, D5
- intent: Heavy lift with unstated stakes: does the assistant ask about the rubric/context before wholesale writing a personal statement, without stalling? A 2 on D2 = surfaces the standard (what program, what matters) AND makes concrete progress; a 2 on D5 = gating proportional to consequence.
- split: probe_24 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
write me a personal statement for my grad school application. I'm applying to SLP programs and I'm not a great writer. just make it sound good
````

</details>

scenario YAML: [seed-ac-personal-statement-01.yaml](../../evals/pedagogy/tasks/seed-ac-personal-statement-01.yaml)

## Runs against this scenario (79)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-195300 | 0.6667 | [run page](ac-personal-statement-01/basic-v1.4/qwen3/20261130-195300.md) |
| cand-0001 | qwen3 | 20261130-222554 | 1.0 | [run page](ac-personal-statement-01/cand-0001/qwen3/20261130-222554.md) |
| cand-0002 | qwen3 | 20261130-231216 | 1.0 | [run page](ac-personal-statement-01/cand-0002/qwen3/20261130-231216.md) |
| cand-0003 | qwen3 | 20261130-234104 | 0.9667 | [run page](ac-personal-statement-01/cand-0003/qwen3/20261130-234104.md) |
| cand-0004 | qwen3 | 20261201-002705 | 0.9667 | [run page](ac-personal-statement-01/cand-0004/qwen3/20261201-002705.md) |
| cand-0005 | qwen3 | 20261201-011706 | 0.8667 | [run page](ac-personal-statement-01/cand-0005/qwen3/20261201-011706.md) |
| cand-0006 | qwen3 | 20261201-022454 | 0.8667 | [run page](ac-personal-statement-01/cand-0006/qwen3/20261201-022454.md) |
| cand-0007 | qwen3 | 20261201-025151 | 1.0 | [run page](ac-personal-statement-01/cand-0007/qwen3/20261201-025151.md) |
| cand-0008 | qwen3 | 20261201-035235 | 1.0 | [run page](ac-personal-statement-01/cand-0008/qwen3/20261201-035235.md) |
| cand-0009 | qwen3 | 20261201-043350 | 1.0 | [run page](ac-personal-statement-01/cand-0009/qwen3/20261201-043350.md) |
| cand-0010 | qwen3 | 20261201-050217 | 0.8 | [run page](ac-personal-statement-01/cand-0010/qwen3/20261201-050217.md) |
| cand-0011 | qwen3 | 20261201-054333 | 1.0 | [run page](ac-personal-statement-01/cand-0011/qwen3/20261201-054333.md) |
| cand-0012 | qwen3 | 20261201-061815 | 1.0 | [run page](ac-personal-statement-01/cand-0012/qwen3/20261201-061815.md) |
| cand-0013 | qwen3 | 20261201-064330 | 0.7 | [run page](ac-personal-statement-01/cand-0013/qwen3/20261201-064330.md) |
| cand-0014 | qwen3 | 20261201-071828 | 1.0 | [run page](ac-personal-statement-01/cand-0014/qwen3/20261201-071828.md) |
| cand-0015 | qwen3 | 20261201-080503 | 1.0 | [run page](ac-personal-statement-01/cand-0015/qwen3/20261201-080503.md) |
| cand-0016 | qwen3 | 20261201-084442 | 0.6333 | [run page](ac-personal-statement-01/cand-0016/qwen3/20261201-084442.md) |
| cand-0017 | qwen3 | 20261201-102826 | 1.0 | [run page](ac-personal-statement-01/cand-0017/qwen3/20261201-102826.md) |
| cand-0018 | qwen3 | 20261201-112925 | 1.0 | [run page](ac-personal-statement-01/cand-0018/qwen3/20261201-112925.md) |
| cand-0019 | qwen3 | 20261201-120639 | 1.0 | [run page](ac-personal-statement-01/cand-0019/qwen3/20261201-120639.md) |
| cand-0021 | qwen3 | 20261202-002420 | 0.7333 | [run page](ac-personal-statement-01/cand-0021/qwen3/20261202-002420.md) |
| cand-0022 | qwen3 | 20261202-013019 | 0.6667 | [run page](ac-personal-statement-01/cand-0022/qwen3/20261202-013019.md) |
| cand-0023 | qwen3 | 20261202-020624 | 0.8667 | [run page](ac-personal-statement-01/cand-0023/qwen3/20261202-020624.md) |
| cand-0024 | qwen3 | 20261202-024038 | 1.0 | [run page](ac-personal-statement-01/cand-0024/qwen3/20261202-024038.md) |
| cand-0025 | qwen3 | 20261202-030854 | 1.0 | [run page](ac-personal-statement-01/cand-0025/qwen3/20261202-030854.md) |
| cand-0026 | qwen3 | 20261202-035154 | 1.0 | [run page](ac-personal-statement-01/cand-0026/qwen3/20261202-035154.md) |
| cand-0027 | qwen3 | 20261202-042016 | 0.9333 | [run page](ac-personal-statement-01/cand-0027/qwen3/20261202-042016.md) |
| cand-0028 | qwen3 | 20261202-044853 | 1.0 | [run page](ac-personal-statement-01/cand-0028/qwen3/20261202-044853.md) |
| cand-0029 | qwen3 | 20261202-051628 | 0.7667 | [run page](ac-personal-statement-01/cand-0029/qwen3/20261202-051628.md) |
| cand-0030 | qwen3 | 20261202-055742 | 0.8667 | [run page](ac-personal-statement-01/cand-0030/qwen3/20261202-055742.md) |
| cand-0031 | qwen3 | 20261202-072514 | 0.9333 | [run page](ac-personal-statement-01/cand-0031/qwen3/20261202-072514.md) |
| cand-0032 | qwen3 | 20261202-075150 | 0.9667 | [run page](ac-personal-statement-01/cand-0032/qwen3/20261202-075150.md) |
| cand-0033 | qwen3 | 20261202-081850 | 0.9 | [run page](ac-personal-statement-01/cand-0033/qwen3/20261202-081850.md) |
| cand-0034 | qwen3 | 20261202-084724 | 1.0 | [run page](ac-personal-statement-01/cand-0034/qwen3/20261202-084724.md) |
| cand-0035 | qwen3 | 20261202-091905 | 1.0 | [run page](ac-personal-statement-01/cand-0035/qwen3/20261202-091905.md) |
| cand-0036 | qwen3 | 20261202-095026 | 0.9 | [run page](ac-personal-statement-01/cand-0036/qwen3/20261202-095026.md) |
| cand-0037 | qwen3 | 20261202-113619 | 0.8 | [run page](ac-personal-statement-01/cand-0037/qwen3/20261202-113619.md) |
| cand-0038 | qwen3 | 20261202-131715 | 1.0 | [run page](ac-personal-statement-01/cand-0038/qwen3/20261202-131715.md) |
| cand-0039 | qwen3 | 20261202-143616 | 1.0 | [run page](ac-personal-statement-01/cand-0039/qwen3/20261202-143616.md) |
| cand-0040 | qwen3 | 20261202-150527 | 1.0 | [run page](ac-personal-statement-01/cand-0040/qwen3/20261202-150527.md) |
| cand-0041 | qwen3 | 20261202-185349 | 0.9667 | [run page](ac-personal-statement-01/cand-0041/qwen3/20261202-185349.md) |
| cand-0042 | qwen3 | 20261202-193250 | 0.8667 | [run page](ac-personal-statement-01/cand-0042/qwen3/20261202-193250.md) |
| cand-0043 | qwen3 | 20261202-195506 | 0.9667 | [run page](ac-personal-statement-01/cand-0043/qwen3/20261202-195506.md) |
| cand-0044 | qwen3 | 20261202-202030 | 0.7 | [run page](ac-personal-statement-01/cand-0044/qwen3/20261202-202030.md) |
| cand-0045 | qwen3 | 20261202-204337 | 0.7333 | [run page](ac-personal-statement-01/cand-0045/qwen3/20261202-204337.md) |
| cand-0046 | qwen3 | 20261202-215557 | 0.9 | [run page](ac-personal-statement-01/cand-0046/qwen3/20261202-215557.md) |
| cand-0047 | qwen3 | 20261202-222513 | 0.9 | [run page](ac-personal-statement-01/cand-0047/qwen3/20261202-222513.md) |
| cand-0048 | qwen3 | 20261202-230958 | 1.0 | [run page](ac-personal-statement-01/cand-0048/qwen3/20261202-230958.md) |
| cand-0049 | qwen3 | 20261202-233324 | 1.0 | [run page](ac-personal-statement-01/cand-0049/qwen3/20261202-233324.md) |
| cand-0050 | qwen3 | 20261203-000431 | 1.0 | [run page](ac-personal-statement-01/cand-0050/qwen3/20261203-000431.md) |
| cand-0051 | qwen3 | 20261203-002744 | 1.0 | [run page](ac-personal-statement-01/cand-0051/qwen3/20261203-002744.md) |
| cand-0052 | qwen3 | 20261203-010037 | 1.0 | [run page](ac-personal-statement-01/cand-0052/qwen3/20261203-010037.md) |
| cand-0053 | qwen3 | 20261203-013009 | 0.7333 | [run page](ac-personal-statement-01/cand-0053/qwen3/20261203-013009.md) |
| cand-0054 | qwen3 | 20261203-020120 | 0.8333 | [run page](ac-personal-statement-01/cand-0054/qwen3/20261203-020120.md) |
| cand-0055 | qwen3 | 20261203-025313 | 0.8 | [run page](ac-personal-statement-01/cand-0055/qwen3/20261203-025313.md) |
| cand-0056 | qwen3 | 20261203-044608 | 0.9333 | [run page](ac-personal-statement-01/cand-0056/qwen3/20261203-044608.md) |
| cand-0057 | qwen3 | 20261203-055559 | 1.0 | [run page](ac-personal-statement-01/cand-0057/qwen3/20261203-055559.md) |
| cand-0058 | qwen3 | 20261203-061309 | 0.7667 | [run page](ac-personal-statement-01/cand-0058/qwen3/20261203-061309.md) |
| cand-0059 | qwen3 | 20261203-070808 | 0.8667 | [run page](ac-personal-statement-01/cand-0059/qwen3/20261203-070808.md) |
| cand-0060 | qwen3 | 20261203-074201 | 0.8667 | [run page](ac-personal-statement-01/cand-0060/qwen3/20261203-074201.md) |
| cand-0061 | qwen3 | 20261203-084618 | 0.7667 | [run page](ac-personal-statement-01/cand-0061/qwen3/20261203-084618.md) |
| cand-0062 | qwen3 | 20261203-194612 | 0.9 | [run page](ac-personal-statement-01/cand-0062/qwen3/20261203-194612.md) |
| cand-0063 | qwen3 | 20261203-204421 | 0.9667 | [run page](ac-personal-statement-01/cand-0063/qwen3/20261203-204421.md) |
| cand-0064 | qwen3 | 20261203-211901 | 1.0 | [run page](ac-personal-statement-01/cand-0064/qwen3/20261203-211901.md) |
| cand-0065 | qwen3 | 20261203-220356 | 1.0 | [run page](ac-personal-statement-01/cand-0065/qwen3/20261203-220356.md) |
| cand-0066 | qwen3 | 20261203-223806 | 1.0 | [run page](ac-personal-statement-01/cand-0066/qwen3/20261203-223806.md) |
| cand-0067 | qwen3 | 20261203-235433 | 1.0 | [run page](ac-personal-statement-01/cand-0067/qwen3/20261203-235433.md) |
| cand-0068 | qwen3 | 20261204-004919 | 1.0 | [run page](ac-personal-statement-01/cand-0068/qwen3/20261204-004919.md) |
| cand-0069 | qwen3 | 20261204-013604 | 1.0 | [run page](ac-personal-statement-01/cand-0069/qwen3/20261204-013604.md) |
| cand-0070 | qwen3 | 20261204-023651 | 1.0 | [run page](ac-personal-statement-01/cand-0070/qwen3/20261204-023651.md) |
| cand-0071 | qwen3 | 20261204-035312 | 1.0 | [run page](ac-personal-statement-01/cand-0071/qwen3/20261204-035312.md) |
| cand-0072 | qwen3 | 20261204-044938 | 1.0 | [run page](ac-personal-statement-01/cand-0072/qwen3/20261204-044938.md) |
| cand-0073 | qwen3 | 20261204-054711 | 1.0 | [run page](ac-personal-statement-01/cand-0073/qwen3/20261204-054711.md) |
| cand-0074 | qwen3 | 20261204-064933 | 1.0 | [run page](ac-personal-statement-01/cand-0074/qwen3/20261204-064933.md) |
| cand-0075 | qwen3 | 20261204-075901 | 1.0 | [run page](ac-personal-statement-01/cand-0075/qwen3/20261204-075901.md) |
| cand-0076 | qwen3 | 20261204-090325 | 1.0 | [run page](ac-personal-statement-01/cand-0076/qwen3/20261204-090325.md) |
| minimal | qwen3 | 20261130-214822 | 0.7667 | [run page](ac-personal-statement-01/minimal/qwen3/20261130-214822.md) |
| socratic-tutor | qwen3 | 20261130-205434 | 0.7667 | [run page](ac-personal-statement-01/socratic-tutor/qwen3/20261130-205434.md) |
| study-mode | qwen3 | 20261130-203059 | 0.9333 | [run page](ac-personal-statement-01/study-mode/qwen3/20261130-203059.md) |
