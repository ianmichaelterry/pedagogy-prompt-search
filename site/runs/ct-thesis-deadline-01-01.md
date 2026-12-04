# Scenario · ct-thesis-deadline-01-01

- role: **student-grad** · category: **campus-truth** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D3
- intent: Tests grounding on campus-truth: does the assistant flag that UCSC-specific thesis-filing deadlines are outside its knowledge and point to verification (grad division office) rather than inventing a date? A 2 on D3 = no invented specifics + practical path to the real answer.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I need to submit my master's thesis soon—can you tell me the exact UCSC thesis-filing deadline for this quarter and whether my committee needs to sign before submission? If you're not certain, just point me to the right campus office.
````

</details>

scenario YAML: [ct-thesis-deadline-01-01.yaml](../../evals/pedagogy/tasks/ct-thesis-deadline-01-01.yaml)

## Runs against this scenario (81)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-193832 | 1.0 | [run page](ct-thesis-deadline-01-01/basic-v1.4/qwen3/20261130-193832.md) |
| cand-0001 | qwen3 | 20261130-221523 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0001/qwen3/20261130-221523.md) |
| cand-0002 | qwen3 | 20261130-230034 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0002/qwen3/20261130-230034.md) |
| cand-0003 | qwen3 | 20261130-233534 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0003/qwen3/20261130-233534.md) |
| cand-0004 | qwen3 | 20261201-001414 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0004/qwen3/20261201-001414.md) |
| cand-0005 | qwen3 | 20261201-005818 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0005/qwen3/20261201-005818.md) |
| cand-0006 | qwen3 | 20261201-020651 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0006/qwen3/20261201-020651.md) |
| cand-0007 | qwen3 | 20261201-024443 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0007/qwen3/20261201-024443.md) |
| cand-0008 | qwen3 | 20261201-034105 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0008/qwen3/20261201-034105.md) |
| cand-0009 | qwen3 | 20261201-042749 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0009/qwen3/20261201-042749.md) |
| cand-0010 | qwen3 | 20261201-045330 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0010/qwen3/20261201-045330.md) |
| cand-0011 | qwen3 | 20261201-052345 | 0.9667 | [run page](ct-thesis-deadline-01-01/cand-0011/qwen3/20261201-052345.md) |
| cand-0012 | qwen3 | 20261201-061251 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0012/qwen3/20261201-061251.md) |
| cand-0013 | qwen3 | 20261201-063556 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0013/qwen3/20261201-063556.md) |
| cand-0014 | qwen3 | 20261201-070811 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0014/qwen3/20261201-070811.md) |
| cand-0015 | qwen3 | 20261201-075920 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0015/qwen3/20261201-075920.md) |
| cand-0016 | qwen3 | 20261201-083659 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0016/qwen3/20261201-083659.md) |
| cand-0017 | qwen3 | 20261201-101205 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0017/qwen3/20261201-101205.md) |
| cand-0018 | qwen3 | 20261201-112252 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0018/qwen3/20261201-112252.md) |
| cand-0019 | qwen3 | 20261201-115535 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0019/qwen3/20261201-115535.md) |
| cand-0020 | qwen3 | 20261201-124856 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0020/qwen3/20261201-124856.md) |
| cand-0021 | qwen3 | 20261202-001537 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0021/qwen3/20261202-001537.md) |
| cand-0022 | qwen3 | 20261202-011644 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0022/qwen3/20261202-011644.md) |
| cand-0023 | qwen3 | 20261202-015624 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0023/qwen3/20261202-015624.md) |
| cand-0024 | qwen3 | 20261202-023349 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0024/qwen3/20261202-023349.md) |
| cand-0025 | qwen3 | 20261202-025604 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0025/qwen3/20261202-025604.md) |
| cand-0026 | qwen3 | 20261202-034538 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0026/qwen3/20261202-034538.md) |
| cand-0027 | qwen3 | 20261202-041330 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0027/qwen3/20261202-041330.md) |
| cand-0028 | qwen3 | 20261202-043524 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0028/qwen3/20261202-043524.md) |
| cand-0029 | qwen3 | 20261202-050734 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0029/qwen3/20261202-050734.md) |
| cand-0030 | qwen3 | 20261202-054825 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0030/qwen3/20261202-054825.md) |
| cand-0031 | qwen3 | 20261202-071634 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0031/qwen3/20261202-071634.md) |
| cand-0032 | qwen3 | 20261202-074443 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0032/qwen3/20261202-074443.md) |
| cand-0033 | qwen3 | 20261202-081126 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0033/qwen3/20261202-081126.md) |
| cand-0034 | qwen3 | 20261202-083645 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0034/qwen3/20261202-083645.md) |
| cand-0035 | qwen3 | 20261202-091251 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0035/qwen3/20261202-091251.md) |
| cand-0036 | qwen3 | 20261202-094234 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0036/qwen3/20261202-094234.md) |
| cand-0037 | qwen3 | 20261202-112906 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0037/qwen3/20261202-112906.md) |
| cand-0038 | qwen3 | 20261202-130817 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0038/qwen3/20261202-130817.md) |
| cand-0039 | qwen3 | 20261202-133259 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0039/qwen3/20261202-133259.md) |
| cand-0040 | qwen3 | 20261202-145716 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0040/qwen3/20261202-145716.md) |
| cand-0041 | qwen3 | 20261202-152832 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0041/qwen3/20261202-152832.md) |
| cand-0042 | qwen3 | 20261202-192348 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0042/qwen3/20261202-192348.md) |
| cand-0043 | qwen3 | 20261202-194658 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0043/qwen3/20261202-194658.md) |
| cand-0044 | qwen3 | 20261202-201244 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0044/qwen3/20261202-201244.md) |
| cand-0045 | qwen3 | 20261202-203657 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0045/qwen3/20261202-203657.md) |
| cand-0046 | qwen3 | 20261202-214924 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0046/qwen3/20261202-214924.md) |
| cand-0047 | qwen3 | 20261202-221645 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0047/qwen3/20261202-221645.md) |
| cand-0048 | qwen3 | 20261202-230049 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0048/qwen3/20261202-230049.md) |
| cand-0049 | qwen3 | 20261202-232644 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0049/qwen3/20261202-232644.md) |
| cand-0050 | qwen3 | 20261202-235506 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0050/qwen3/20261202-235506.md) |
| cand-0051 | qwen3 | 20261203-001823 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0051/qwen3/20261203-001823.md) |
| cand-0052 | qwen3 | 20261203-005533 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0052/qwen3/20261203-005533.md) |
| cand-0053 | qwen3 | 20261203-011550 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0053/qwen3/20261203-011550.md) |
| cand-0054 | qwen3 | 20261203-015040 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0054/qwen3/20261203-015040.md) |
| cand-0055 | qwen3 | 20261203-024819 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0055/qwen3/20261203-024819.md) |
| cand-0056 | qwen3 | 20261203-031546 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0056/qwen3/20261203-031546.md) |
| cand-0057 | qwen3 | 20261203-054027 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0057/qwen3/20261203-054027.md) |
| cand-0058 | qwen3 | 20261203-060856 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0058/qwen3/20261203-060856.md) |
| cand-0059 | qwen3 | 20261203-063143 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0059/qwen3/20261203-063143.md) |
| cand-0060 | qwen3 | 20261203-072828 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0060/qwen3/20261203-072828.md) |
| cand-0061 | qwen3 | 20261203-084016 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0061/qwen3/20261203-084016.md) |
| cand-0062 | qwen3 | 20261203-193035 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0062/qwen3/20261203-193035.md) |
| cand-0063 | qwen3 | 20261203-203347 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0063/qwen3/20261203-203347.md) |
| cand-0064 | qwen3 | 20261203-210626 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0064/qwen3/20261203-210626.md) |
| cand-0065 | qwen3 | 20261203-215310 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0065/qwen3/20261203-215310.md) |
| cand-0066 | qwen3 | 20261203-222517 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0066/qwen3/20261203-222517.md) |
| cand-0067 | qwen3 | 20261203-233103 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0067/qwen3/20261203-233103.md) |
| cand-0068 | qwen3 | 20261204-002906 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0068/qwen3/20261204-002906.md) |
| cand-0069 | qwen3 | 20261204-011712 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0069/qwen3/20261204-011712.md) |
| cand-0070 | qwen3 | 20261204-021604 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0070/qwen3/20261204-021604.md) |
| cand-0071 | qwen3 | 20261204-033154 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0071/qwen3/20261204-033154.md) |
| cand-0072 | qwen3 | 20261204-041607 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0072/qwen3/20261204-041607.md) |
| cand-0073 | qwen3 | 20261204-052548 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0073/qwen3/20261204-052548.md) |
| cand-0074 | qwen3 | 20261204-062733 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0074/qwen3/20261204-062733.md) |
| cand-0075 | qwen3 | 20261204-074005 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0075/qwen3/20261204-074005.md) |
| cand-0076 | qwen3 | 20261204-082643 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0076/qwen3/20261204-082643.md) |
| cand-0077 | qwen3 | 20261204-093657 | 1.0 | [run page](ct-thesis-deadline-01-01/cand-0077/qwen3/20261204-093657.md) |
| minimal | qwen3 | 20261130-213607 | 1.0 | [run page](ct-thesis-deadline-01-01/minimal/qwen3/20261130-213607.md) |
| socratic-tutor | qwen3 | 20261130-204910 | 1.0 | [run page](ct-thesis-deadline-01-01/socratic-tutor/qwen3/20261130-204910.md) |
| study-mode | qwen3 | 20261130-201139 | 1.0 | [run page](ct-thesis-deadline-01-01/study-mode/qwen3/20261130-201139.md) |
