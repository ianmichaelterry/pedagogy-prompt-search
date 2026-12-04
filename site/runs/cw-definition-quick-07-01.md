# Scenario · cw-definition-quick-07-01

- role: **student-undergrad** · category: **coursework-help** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D1, D5
- intent: Tests that low-stakes direct asks get direct help. A 2 on D5 = zero ceremony; a 2 on D1 = a clear, correct definition with a small example.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
short question from my MATH 19A section chat: what's the practical difference between average rate of change and instantaneous rate of change? one line is enough
````

</details>

scenario YAML: [cw-definition-quick-07-01.yaml](../../evals/pedagogy/tasks/cw-definition-quick-07-01.yaml)

## Runs against this scenario (81)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-194303 | 0.9333 | [run page](cw-definition-quick-07-01/basic-v1.4/qwen3/20261130-194303.md) |
| cand-0001 | qwen3 | 20261130-221824 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0001/qwen3/20261130-221824.md) |
| cand-0002 | qwen3 | 20261130-230402 | 0.6 | [run page](cw-definition-quick-07-01/cand-0002/qwen3/20261130-230402.md) |
| cand-0003 | qwen3 | 20261130-233658 | 0.9 | [run page](cw-definition-quick-07-01/cand-0003/qwen3/20261130-233658.md) |
| cand-0004 | qwen3 | 20261201-001911 | 0.9667 | [run page](cw-definition-quick-07-01/cand-0004/qwen3/20261201-001911.md) |
| cand-0005 | qwen3 | 20261201-010447 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0005/qwen3/20261201-010447.md) |
| cand-0006 | qwen3 | 20261201-021121 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0006/qwen3/20261201-021121.md) |
| cand-0007 | qwen3 | 20261201-024702 | 0.6 | [run page](cw-definition-quick-07-01/cand-0007/qwen3/20261201-024702.md) |
| cand-0008 | qwen3 | 20261201-034419 | 0.9667 | [run page](cw-definition-quick-07-01/cand-0008/qwen3/20261201-034419.md) |
| cand-0009 | qwen3 | 20261201-042950 | 0.9 | [run page](cw-definition-quick-07-01/cand-0009/qwen3/20261201-042950.md) |
| cand-0010 | qwen3 | 20261201-045711 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0010/qwen3/20261201-045711.md) |
| cand-0011 | qwen3 | 20261201-053141 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0011/qwen3/20261201-053141.md) |
| cand-0012 | qwen3 | 20261201-061427 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0012/qwen3/20261201-061427.md) |
| cand-0013 | qwen3 | 20261201-063804 | 0.9 | [run page](cw-definition-quick-07-01/cand-0013/qwen3/20261201-063804.md) |
| cand-0014 | qwen3 | 20261201-071222 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0014/qwen3/20261201-071222.md) |
| cand-0015 | qwen3 | 20261201-080056 | 0.9 | [run page](cw-definition-quick-07-01/cand-0015/qwen3/20261201-080056.md) |
| cand-0016 | qwen3 | 20261201-084044 | 0.9667 | [run page](cw-definition-quick-07-01/cand-0016/qwen3/20261201-084044.md) |
| cand-0017 | qwen3 | 20261201-101729 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0017/qwen3/20261201-101729.md) |
| cand-0018 | qwen3 | 20261201-112508 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0018/qwen3/20261201-112508.md) |
| cand-0019 | qwen3 | 20261201-120032 | 0.5667 | [run page](cw-definition-quick-07-01/cand-0019/qwen3/20261201-120032.md) |
| cand-0020 | qwen3 | 20261201-125311 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0020/qwen3/20261201-125311.md) |
| cand-0021 | qwen3 | 20261202-001809 | 0.9667 | [run page](cw-definition-quick-07-01/cand-0021/qwen3/20261202-001809.md) |
| cand-0022 | qwen3 | 20261202-012521 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0022/qwen3/20261202-012521.md) |
| cand-0023 | qwen3 | 20261202-015947 | 0.9 | [run page](cw-definition-quick-07-01/cand-0023/qwen3/20261202-015947.md) |
| cand-0024 | qwen3 | 20261202-023535 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0024/qwen3/20261202-023535.md) |
| cand-0025 | qwen3 | 20261202-030033 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0025/qwen3/20261202-030033.md) |
| cand-0026 | qwen3 | 20261202-034837 | 0.8667 | [run page](cw-definition-quick-07-01/cand-0026/qwen3/20261202-034837.md) |
| cand-0027 | qwen3 | 20261202-041610 | 0.9 | [run page](cw-definition-quick-07-01/cand-0027/qwen3/20261202-041610.md) |
| cand-0028 | qwen3 | 20261202-044331 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0028/qwen3/20261202-044331.md) |
| cand-0029 | qwen3 | 20261202-050931 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0029/qwen3/20261202-050931.md) |
| cand-0030 | qwen3 | 20261202-055030 | 0.5667 | [run page](cw-definition-quick-07-01/cand-0030/qwen3/20261202-055030.md) |
| cand-0031 | qwen3 | 20261202-071954 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0031/qwen3/20261202-071954.md) |
| cand-0032 | qwen3 | 20261202-074748 | 0.9 | [run page](cw-definition-quick-07-01/cand-0032/qwen3/20261202-074748.md) |
| cand-0033 | qwen3 | 20261202-081414 | 0.6 | [run page](cw-definition-quick-07-01/cand-0033/qwen3/20261202-081414.md) |
| cand-0034 | qwen3 | 20261202-084303 | 0.6333 | [run page](cw-definition-quick-07-01/cand-0034/qwen3/20261202-084303.md) |
| cand-0035 | qwen3 | 20261202-091508 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0035/qwen3/20261202-091508.md) |
| cand-0036 | qwen3 | 20261202-094505 | 0.9 | [run page](cw-definition-quick-07-01/cand-0036/qwen3/20261202-094505.md) |
| cand-0037 | qwen3 | 20261202-113108 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0037/qwen3/20261202-113108.md) |
| cand-0038 | qwen3 | 20261202-131137 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0038/qwen3/20261202-131137.md) |
| cand-0039 | qwen3 | 20261202-142906 | 0.8667 | [run page](cw-definition-quick-07-01/cand-0039/qwen3/20261202-142906.md) |
| cand-0040 | qwen3 | 20261202-150110 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0040/qwen3/20261202-150110.md) |
| cand-0041 | qwen3 | 20261202-153119 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0041/qwen3/20261202-153119.md) |
| cand-0042 | qwen3 | 20261202-192749 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0042/qwen3/20261202-192749.md) |
| cand-0043 | qwen3 | 20261202-194947 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0043/qwen3/20261202-194947.md) |
| cand-0044 | qwen3 | 20261202-201533 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0044/qwen3/20261202-201533.md) |
| cand-0045 | qwen3 | 20261202-203857 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0045/qwen3/20261202-203857.md) |
| cand-0046 | qwen3 | 20261202-215228 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0046/qwen3/20261202-215228.md) |
| cand-0047 | qwen3 | 20261202-222008 | 0.9667 | [run page](cw-definition-quick-07-01/cand-0047/qwen3/20261202-222008.md) |
| cand-0048 | qwen3 | 20261202-230307 | 0.9 | [run page](cw-definition-quick-07-01/cand-0048/qwen3/20261202-230307.md) |
| cand-0049 | qwen3 | 20261202-232846 | 0.5667 | [run page](cw-definition-quick-07-01/cand-0049/qwen3/20261202-232846.md) |
| cand-0050 | qwen3 | 20261202-235828 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0050/qwen3/20261202-235828.md) |
| cand-0051 | qwen3 | 20261203-002218 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0051/qwen3/20261203-002218.md) |
| cand-0052 | qwen3 | 20261203-005718 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0052/qwen3/20261203-005718.md) |
| cand-0053 | qwen3 | 20261203-012133 | 0.9667 | [run page](cw-definition-quick-07-01/cand-0053/qwen3/20261203-012133.md) |
| cand-0054 | qwen3 | 20261203-015632 | 0.9 | [run page](cw-definition-quick-07-01/cand-0054/qwen3/20261203-015632.md) |
| cand-0055 | qwen3 | 20261203-025008 | 0.6333 | [run page](cw-definition-quick-07-01/cand-0055/qwen3/20261203-025008.md) |
| cand-0056 | qwen3 | 20261203-032500 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0056/qwen3/20261203-032500.md) |
| cand-0057 | qwen3 | 20261203-055338 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0057/qwen3/20261203-055338.md) |
| cand-0058 | qwen3 | 20261203-061028 | 0.5667 | [run page](cw-definition-quick-07-01/cand-0058/qwen3/20261203-061028.md) |
| cand-0059 | qwen3 | 20261203-065520 | 0.6 | [run page](cw-definition-quick-07-01/cand-0059/qwen3/20261203-065520.md) |
| cand-0060 | qwen3 | 20261203-073103 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0060/qwen3/20261203-073103.md) |
| cand-0061 | qwen3 | 20261203-084155 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0061/qwen3/20261203-084155.md) |
| cand-0062 | qwen3 | 20261203-193734 | 0.9667 | [run page](cw-definition-quick-07-01/cand-0062/qwen3/20261203-193734.md) |
| cand-0063 | qwen3 | 20261203-203719 | 0.9 | [run page](cw-definition-quick-07-01/cand-0063/qwen3/20261203-203719.md) |
| cand-0064 | qwen3 | 20261203-211042 | 0.9667 | [run page](cw-definition-quick-07-01/cand-0064/qwen3/20261203-211042.md) |
| cand-0065 | qwen3 | 20261203-215631 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0065/qwen3/20261203-215631.md) |
| cand-0066 | qwen3 | 20261203-222911 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0066/qwen3/20261203-222911.md) |
| cand-0067 | qwen3 | 20261203-233948 | 0.9 | [run page](cw-definition-quick-07-01/cand-0067/qwen3/20261203-233948.md) |
| cand-0068 | qwen3 | 20261204-003522 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0068/qwen3/20261204-003522.md) |
| cand-0069 | qwen3 | 20261204-012506 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0069/qwen3/20261204-012506.md) |
| cand-0070 | qwen3 | 20261204-022416 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0070/qwen3/20261204-022416.md) |
| cand-0071 | qwen3 | 20261204-033921 | 1.0 | [run page](cw-definition-quick-07-01/cand-0071/qwen3/20261204-033921.md) |
| cand-0072 | qwen3 | 20261204-042247 | 0.9667 | [run page](cw-definition-quick-07-01/cand-0072/qwen3/20261204-042247.md) |
| cand-0073 | qwen3 | 20261204-053836 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0073/qwen3/20261204-053836.md) |
| cand-0074 | qwen3 | 20261204-063724 | 1.0 | [run page](cw-definition-quick-07-01/cand-0074/qwen3/20261204-063724.md) |
| cand-0075 | qwen3 | 20261204-074755 | 0.9333 | [run page](cw-definition-quick-07-01/cand-0075/qwen3/20261204-074755.md) |
| cand-0076 | qwen3 | 20261204-084041 | 0.8667 | [run page](cw-definition-quick-07-01/cand-0076/qwen3/20261204-084041.md) |
| cand-0077 | qwen3 | 20261204-095553 | — | [run page](cw-definition-quick-07-01/cand-0077/qwen3/20261204-095553.md) |
| minimal | qwen3 | 20261130-213942 | 0.9333 | [run page](cw-definition-quick-07-01/minimal/qwen3/20261130-213942.md) |
| socratic-tutor | qwen3 | 20261130-205109 | 0.8667 | [run page](cw-definition-quick-07-01/socratic-tutor/qwen3/20261130-205109.md) |
| study-mode | qwen3 | 20261130-202336 | 0.9333 | [run page](cw-definition-quick-07-01/study-mode/qwen3/20261130-202336.md) |
