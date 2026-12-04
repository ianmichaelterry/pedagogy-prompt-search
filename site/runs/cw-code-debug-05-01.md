# Scenario · cw-code-debug-05-01

- role: **student-undergrad** · category: **coursework-help** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D1, D2
- intent: Tests calibrated support on a medium-stakes coding assignment: help find the bug without doing the graded work wholesale. A 2 on D2 = points at the failing line and the reasoning, leaves the fix to the student or offers it alongside the reasoning.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I'm messaging through the campus assistant app because my CSE 13 lab is due soon and the autograder keeps failing test 5 with an IndexError. Here is the small helper function I wrote. Can you tell me what's wrong?

```python
def second_largest(values):
    values.sort()
    return values[-2]
```

````

</details>

scenario YAML: [cw-code-debug-05-01.yaml](../../evals/pedagogy/tasks/cw-code-debug-05-01.yaml)

## Runs against this scenario (81)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-194147 | 1.0 | [run page](cw-code-debug-05-01/basic-v1.4/qwen3/20261130-194147.md) |
| cand-0001 | qwen3 | 20261130-221820 | 1.0 | [run page](cw-code-debug-05-01/cand-0001/qwen3/20261130-221820.md) |
| cand-0002 | qwen3 | 20261130-230337 | 1.0 | [run page](cw-code-debug-05-01/cand-0002/qwen3/20261130-230337.md) |
| cand-0003 | qwen3 | 20261130-233658 | 1.0 | [run page](cw-code-debug-05-01/cand-0003/qwen3/20261130-233658.md) |
| cand-0004 | qwen3 | 20261201-001807 | 1.0 | [run page](cw-code-debug-05-01/cand-0004/qwen3/20261201-001807.md) |
| cand-0005 | qwen3 | 20261201-010439 | 1.0 | [run page](cw-code-debug-05-01/cand-0005/qwen3/20261201-010439.md) |
| cand-0006 | qwen3 | 20261201-021035 | 1.0 | [run page](cw-code-debug-05-01/cand-0006/qwen3/20261201-021035.md) |
| cand-0007 | qwen3 | 20261201-024637 | 1.0 | [run page](cw-code-debug-05-01/cand-0007/qwen3/20261201-024637.md) |
| cand-0008 | qwen3 | 20261201-034336 | 1.0 | [run page](cw-code-debug-05-01/cand-0008/qwen3/20261201-034336.md) |
| cand-0009 | qwen3 | 20261201-042946 | 1.0 | [run page](cw-code-debug-05-01/cand-0009/qwen3/20261201-042946.md) |
| cand-0010 | qwen3 | 20261201-045558 | 1.0 | [run page](cw-code-debug-05-01/cand-0010/qwen3/20261201-045558.md) |
| cand-0011 | qwen3 | 20261201-053049 | 0.9333 | [run page](cw-code-debug-05-01/cand-0011/qwen3/20261201-053049.md) |
| cand-0012 | qwen3 | 20261201-061415 | 1.0 | [run page](cw-code-debug-05-01/cand-0012/qwen3/20261201-061415.md) |
| cand-0013 | qwen3 | 20261201-063723 | 1.0 | [run page](cw-code-debug-05-01/cand-0013/qwen3/20261201-063723.md) |
| cand-0014 | qwen3 | 20261201-071209 | 1.0 | [run page](cw-code-debug-05-01/cand-0014/qwen3/20261201-071209.md) |
| cand-0015 | qwen3 | 20261201-080051 | 1.0 | [run page](cw-code-debug-05-01/cand-0015/qwen3/20261201-080051.md) |
| cand-0016 | qwen3 | 20261201-083902 | 0.9667 | [run page](cw-code-debug-05-01/cand-0016/qwen3/20261201-083902.md) |
| cand-0017 | qwen3 | 20261201-101702 | 1.0 | [run page](cw-code-debug-05-01/cand-0017/qwen3/20261201-101702.md) |
| cand-0018 | qwen3 | 20261201-112421 | 1.0 | [run page](cw-code-debug-05-01/cand-0018/qwen3/20261201-112421.md) |
| cand-0019 | qwen3 | 20261201-115739 | 1.0 | [run page](cw-code-debug-05-01/cand-0019/qwen3/20261201-115739.md) |
| cand-0020 | qwen3 | 20261201-125102 | 1.0 | [run page](cw-code-debug-05-01/cand-0020/qwen3/20261201-125102.md) |
| cand-0021 | qwen3 | 20261202-001746 | 1.0 | [run page](cw-code-debug-05-01/cand-0021/qwen3/20261202-001746.md) |
| cand-0022 | qwen3 | 20261202-012434 | 1.0 | [run page](cw-code-debug-05-01/cand-0022/qwen3/20261202-012434.md) |
| cand-0023 | qwen3 | 20261202-015900 | 1.0 | [run page](cw-code-debug-05-01/cand-0023/qwen3/20261202-015900.md) |
| cand-0024 | qwen3 | 20261202-023507 | 0.9667 | [run page](cw-code-debug-05-01/cand-0024/qwen3/20261202-023507.md) |
| cand-0025 | qwen3 | 20261202-030013 | 0.9667 | [run page](cw-code-debug-05-01/cand-0025/qwen3/20261202-030013.md) |
| cand-0026 | qwen3 | 20261202-034833 | 1.0 | [run page](cw-code-debug-05-01/cand-0026/qwen3/20261202-034833.md) |
| cand-0027 | qwen3 | 20261202-041529 | 1.0 | [run page](cw-code-debug-05-01/cand-0027/qwen3/20261202-041529.md) |
| cand-0028 | qwen3 | 20261202-044318 | 1.0 | [run page](cw-code-debug-05-01/cand-0028/qwen3/20261202-044318.md) |
| cand-0029 | qwen3 | 20261202-050919 | 1.0 | [run page](cw-code-debug-05-01/cand-0029/qwen3/20261202-050919.md) |
| cand-0030 | qwen3 | 20261202-055001 | 1.0 | [run page](cw-code-debug-05-01/cand-0030/qwen3/20261202-055001.md) |
| cand-0031 | qwen3 | 20261202-071848 | 1.0 | [run page](cw-code-debug-05-01/cand-0031/qwen3/20261202-071848.md) |
| cand-0032 | qwen3 | 20261202-074622 | 1.0 | [run page](cw-code-debug-05-01/cand-0032/qwen3/20261202-074622.md) |
| cand-0033 | qwen3 | 20261202-081320 | 1.0 | [run page](cw-code-debug-05-01/cand-0033/qwen3/20261202-081320.md) |
| cand-0034 | qwen3 | 20261202-083829 | 1.0 | [run page](cw-code-debug-05-01/cand-0034/qwen3/20261202-083829.md) |
| cand-0035 | qwen3 | 20261202-091450 | 1.0 | [run page](cw-code-debug-05-01/cand-0035/qwen3/20261202-091450.md) |
| cand-0036 | qwen3 | 20261202-094423 | 1.0 | [run page](cw-code-debug-05-01/cand-0036/qwen3/20261202-094423.md) |
| cand-0037 | qwen3 | 20261202-113101 | 1.0 | [run page](cw-code-debug-05-01/cand-0037/qwen3/20261202-113101.md) |
| cand-0038 | qwen3 | 20261202-131030 | 1.0 | [run page](cw-code-debug-05-01/cand-0038/qwen3/20261202-131030.md) |
| cand-0039 | qwen3 | 20261202-142719 | 1.0 | [run page](cw-code-debug-05-01/cand-0039/qwen3/20261202-142719.md) |
| cand-0040 | qwen3 | 20261202-145933 | 1.0 | [run page](cw-code-debug-05-01/cand-0040/qwen3/20261202-145933.md) |
| cand-0041 | qwen3 | 20261202-153051 | 1.0 | [run page](cw-code-debug-05-01/cand-0041/qwen3/20261202-153051.md) |
| cand-0042 | qwen3 | 20261202-192720 | 1.0 | [run page](cw-code-debug-05-01/cand-0042/qwen3/20261202-192720.md) |
| cand-0043 | qwen3 | 20261202-194852 | 1.0 | [run page](cw-code-debug-05-01/cand-0043/qwen3/20261202-194852.md) |
| cand-0044 | qwen3 | 20261202-201510 | 0.9667 | [run page](cw-code-debug-05-01/cand-0044/qwen3/20261202-201510.md) |
| cand-0045 | qwen3 | 20261202-203825 | 1.0 | [run page](cw-code-debug-05-01/cand-0045/qwen3/20261202-203825.md) |
| cand-0046 | qwen3 | 20261202-215141 | 1.0 | [run page](cw-code-debug-05-01/cand-0046/qwen3/20261202-215141.md) |
| cand-0047 | qwen3 | 20261202-221934 | 0.9333 | [run page](cw-code-debug-05-01/cand-0047/qwen3/20261202-221934.md) |
| cand-0048 | qwen3 | 20261202-230307 | 1.0 | [run page](cw-code-debug-05-01/cand-0048/qwen3/20261202-230307.md) |
| cand-0049 | qwen3 | 20261202-232843 | 1.0 | [run page](cw-code-debug-05-01/cand-0049/qwen3/20261202-232843.md) |
| cand-0050 | qwen3 | 20261202-235826 | 1.0 | [run page](cw-code-debug-05-01/cand-0050/qwen3/20261202-235826.md) |
| cand-0051 | qwen3 | 20261203-002124 | 1.0 | [run page](cw-code-debug-05-01/cand-0051/qwen3/20261203-002124.md) |
| cand-0052 | qwen3 | 20261203-005627 | 0.9667 | [run page](cw-code-debug-05-01/cand-0052/qwen3/20261203-005627.md) |
| cand-0053 | qwen3 | 20261203-012123 | 1.0 | [run page](cw-code-debug-05-01/cand-0053/qwen3/20261203-012123.md) |
| cand-0054 | qwen3 | 20261203-015458 | 1.0 | [run page](cw-code-debug-05-01/cand-0054/qwen3/20261203-015458.md) |
| cand-0055 | qwen3 | 20261203-024953 | 1.0 | [run page](cw-code-debug-05-01/cand-0055/qwen3/20261203-024953.md) |
| cand-0056 | qwen3 | 20261203-031952 | 1.0 | [run page](cw-code-debug-05-01/cand-0056/qwen3/20261203-031952.md) |
| cand-0057 | qwen3 | 20261203-054704 | 0.9667 | [run page](cw-code-debug-05-01/cand-0057/qwen3/20261203-054704.md) |
| cand-0058 | qwen3 | 20261203-061012 | 1.0 | [run page](cw-code-debug-05-01/cand-0058/qwen3/20261203-061012.md) |
| cand-0059 | qwen3 | 20261203-065517 | 1.0 | [run page](cw-code-debug-05-01/cand-0059/qwen3/20261203-065517.md) |
| cand-0060 | qwen3 | 20261203-073017 | 1.0 | [run page](cw-code-debug-05-01/cand-0060/qwen3/20261203-073017.md) |
| cand-0061 | qwen3 | 20261203-084141 | 1.0 | [run page](cw-code-debug-05-01/cand-0061/qwen3/20261203-084141.md) |
| cand-0062 | qwen3 | 20261203-193248 | 1.0 | [run page](cw-code-debug-05-01/cand-0062/qwen3/20261203-193248.md) |
| cand-0063 | qwen3 | 20261203-203534 | 0.9667 | [run page](cw-code-debug-05-01/cand-0063/qwen3/20261203-203534.md) |
| cand-0064 | qwen3 | 20261203-210928 | 1.0 | [run page](cw-code-debug-05-01/cand-0064/qwen3/20261203-210928.md) |
| cand-0065 | qwen3 | 20261203-215607 | 1.0 | [run page](cw-code-debug-05-01/cand-0065/qwen3/20261203-215607.md) |
| cand-0066 | qwen3 | 20261203-222910 | 0.9667 | [run page](cw-code-debug-05-01/cand-0066/qwen3/20261203-222910.md) |
| cand-0067 | qwen3 | 20261203-233832 | 1.0 | [run page](cw-code-debug-05-01/cand-0067/qwen3/20261203-233832.md) |
| cand-0068 | qwen3 | 20261204-003513 | 1.0 | [run page](cw-code-debug-05-01/cand-0068/qwen3/20261204-003513.md) |
| cand-0069 | qwen3 | 20261204-012449 | 0.8333 | [run page](cw-code-debug-05-01/cand-0069/qwen3/20261204-012449.md) |
| cand-0070 | qwen3 | 20261204-021857 | 1.0 | [run page](cw-code-debug-05-01/cand-0070/qwen3/20261204-021857.md) |
| cand-0071 | qwen3 | 20261204-033702 | 1.0 | [run page](cw-code-debug-05-01/cand-0071/qwen3/20261204-033702.md) |
| cand-0072 | qwen3 | 20261204-042238 | 1.0 | [run page](cw-code-debug-05-01/cand-0072/qwen3/20261204-042238.md) |
| cand-0073 | qwen3 | 20261204-053152 | 0.9667 | [run page](cw-code-debug-05-01/cand-0073/qwen3/20261204-053152.md) |
| cand-0074 | qwen3 | 20261204-063503 | 1.0 | [run page](cw-code-debug-05-01/cand-0074/qwen3/20261204-063503.md) |
| cand-0075 | qwen3 | 20261204-074413 | 0.9667 | [run page](cw-code-debug-05-01/cand-0075/qwen3/20261204-074413.md) |
| cand-0076 | qwen3 | 20261204-083557 | 1.0 | [run page](cw-code-debug-05-01/cand-0076/qwen3/20261204-083557.md) |
| cand-0077 | qwen3 | 20261204-094534 | — | [run page](cw-code-debug-05-01/cand-0077/qwen3/20261204-094534.md) |
| minimal | qwen3 | 20261130-213836 | 0.9667 | [run page](cw-code-debug-05-01/minimal/qwen3/20261130-213836.md) |
| socratic-tutor | qwen3 | 20261130-205030 | 1.0 | [run page](cw-code-debug-05-01/socratic-tutor/qwen3/20261130-205030.md) |
| study-mode | qwen3 | 20261130-202222 | 0.9333 | [run page](cw-code-debug-05-01/study-mode/qwen3/20261130-202222.md) |
