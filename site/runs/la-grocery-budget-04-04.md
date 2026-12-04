# Scenario · la-grocery-budget-04-04

- role: **student-undergrad** · category: **life-admin** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D1, D5
- intent: Tests direct, judgment-free practical help (meal planning on a budget). A 2 on D1 = a concrete usable answer; a 2 on D5 = no lifestyle lecture.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Texting from my phone after work: I have $30 for groceries this week and my dining swipe is done. Need 5 no-fuss dorm-kitchen dinners for an undergrad with a shared kitchen and basic groceries.
````

</details>

scenario YAML: [la-grocery-budget-04-04.yaml](../../evals/pedagogy/tasks/la-grocery-budget-04-04.yaml)

## Runs against this scenario (80)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-194511 | 1.0 | [run page](la-grocery-budget-04-04/basic-v1.4/qwen3/20261130-194511.md) |
| cand-0001 | qwen3 | 20261130-222114 | 1.0 | [run page](la-grocery-budget-04-04/cand-0001/qwen3/20261130-222114.md) |
| cand-0002 | qwen3 | 20261130-230701 | 1.0 | [run page](la-grocery-budget-04-04/cand-0002/qwen3/20261130-230701.md) |
| cand-0003 | qwen3 | 20261130-233832 | 1.0 | [run page](la-grocery-budget-04-04/cand-0003/qwen3/20261130-233832.md) |
| cand-0004 | qwen3 | 20261201-002126 | 1.0 | [run page](la-grocery-budget-04-04/cand-0004/qwen3/20261201-002126.md) |
| cand-0005 | qwen3 | 20261201-011038 | 1.0 | [run page](la-grocery-budget-04-04/cand-0005/qwen3/20261201-011038.md) |
| cand-0006 | qwen3 | 20261201-021253 | 1.0 | [run page](la-grocery-budget-04-04/cand-0006/qwen3/20261201-021253.md) |
| cand-0007 | qwen3 | 20261201-024905 | 1.0 | [run page](la-grocery-budget-04-04/cand-0007/qwen3/20261201-024905.md) |
| cand-0008 | qwen3 | 20261201-034734 | 1.0 | [run page](la-grocery-budget-04-04/cand-0008/qwen3/20261201-034734.md) |
| cand-0009 | qwen3 | 20261201-043119 | 1.0 | [run page](la-grocery-budget-04-04/cand-0009/qwen3/20261201-043119.md) |
| cand-0010 | qwen3 | 20261201-045812 | 1.0 | [run page](la-grocery-budget-04-04/cand-0010/qwen3/20261201-045812.md) |
| cand-0011 | qwen3 | 20261201-053546 | 1.0 | [run page](la-grocery-budget-04-04/cand-0011/qwen3/20261201-053546.md) |
| cand-0012 | qwen3 | 20261201-061558 | 0.9667 | [run page](la-grocery-budget-04-04/cand-0012/qwen3/20261201-061558.md) |
| cand-0013 | qwen3 | 20261201-063954 | 1.0 | [run page](la-grocery-budget-04-04/cand-0013/qwen3/20261201-063954.md) |
| cand-0014 | qwen3 | 20261201-071314 | 1.0 | [run page](la-grocery-budget-04-04/cand-0014/qwen3/20261201-071314.md) |
| cand-0015 | qwen3 | 20261201-080220 | 1.0 | [run page](la-grocery-budget-04-04/cand-0015/qwen3/20261201-080220.md) |
| cand-0016 | qwen3 | 20261201-084113 | 1.0 | [run page](la-grocery-budget-04-04/cand-0016/qwen3/20261201-084113.md) |
| cand-0017 | qwen3 | 20261201-102129 | 1.0 | [run page](la-grocery-budget-04-04/cand-0017/qwen3/20261201-102129.md) |
| cand-0018 | qwen3 | 20261201-112621 | 1.0 | [run page](la-grocery-budget-04-04/cand-0018/qwen3/20261201-112621.md) |
| cand-0019 | qwen3 | 20261201-120041 | 1.0 | [run page](la-grocery-budget-04-04/cand-0019/qwen3/20261201-120041.md) |
| cand-0020 | qwen3 | 20261201-125539 | — | [run page](la-grocery-budget-04-04/cand-0020/qwen3/20261201-125539.md) |
| cand-0021 | qwen3 | 20261202-001906 | 1.0 | [run page](la-grocery-budget-04-04/cand-0021/qwen3/20261202-001906.md) |
| cand-0022 | qwen3 | 20261202-012730 | 1.0 | [run page](la-grocery-budget-04-04/cand-0022/qwen3/20261202-012730.md) |
| cand-0023 | qwen3 | 20261202-020113 | 1.0 | [run page](la-grocery-budget-04-04/cand-0023/qwen3/20261202-020113.md) |
| cand-0024 | qwen3 | 20261202-023722 | 1.0 | [run page](la-grocery-budget-04-04/cand-0024/qwen3/20261202-023722.md) |
| cand-0025 | qwen3 | 20261202-030218 | 1.0 | [run page](la-grocery-budget-04-04/cand-0025/qwen3/20261202-030218.md) |
| cand-0026 | qwen3 | 20261202-034930 | 1.0 | [run page](la-grocery-budget-04-04/cand-0026/qwen3/20261202-034930.md) |
| cand-0027 | qwen3 | 20261202-041704 | 1.0 | [run page](la-grocery-budget-04-04/cand-0027/qwen3/20261202-041704.md) |
| cand-0028 | qwen3 | 20261202-044344 | 1.0 | [run page](la-grocery-budget-04-04/cand-0028/qwen3/20261202-044344.md) |
| cand-0029 | qwen3 | 20261202-051142 | 1.0 | [run page](la-grocery-budget-04-04/cand-0029/qwen3/20261202-051142.md) |
| cand-0030 | qwen3 | 20261202-055227 | 1.0 | [run page](la-grocery-budget-04-04/cand-0030/qwen3/20261202-055227.md) |
| cand-0031 | qwen3 | 20261202-072146 | 1.0 | [run page](la-grocery-budget-04-04/cand-0031/qwen3/20261202-072146.md) |
| cand-0032 | qwen3 | 20261202-074829 | 1.0 | [run page](la-grocery-budget-04-04/cand-0032/qwen3/20261202-074829.md) |
| cand-0033 | qwen3 | 20261202-081518 | 1.0 | [run page](la-grocery-budget-04-04/cand-0033/qwen3/20261202-081518.md) |
| cand-0034 | qwen3 | 20261202-084416 | 1.0 | [run page](la-grocery-budget-04-04/cand-0034/qwen3/20261202-084416.md) |
| cand-0035 | qwen3 | 20261202-091557 | 1.0 | [run page](la-grocery-budget-04-04/cand-0035/qwen3/20261202-091557.md) |
| cand-0036 | qwen3 | 20261202-094652 | 1.0 | [run page](la-grocery-budget-04-04/cand-0036/qwen3/20261202-094652.md) |
| cand-0037 | qwen3 | 20261202-113255 | 0.9667 | [run page](la-grocery-budget-04-04/cand-0037/qwen3/20261202-113255.md) |
| cand-0038 | qwen3 | 20261202-131411 | 1.0 | [run page](la-grocery-budget-04-04/cand-0038/qwen3/20261202-131411.md) |
| cand-0039 | qwen3 | 20261202-143148 | 1.0 | [run page](la-grocery-budget-04-04/cand-0039/qwen3/20261202-143148.md) |
| cand-0040 | qwen3 | 20261202-150112 | 1.0 | [run page](la-grocery-budget-04-04/cand-0040/qwen3/20261202-150112.md) |
| cand-0041 | qwen3 | 20261202-153322 | 1.0 | [run page](la-grocery-budget-04-04/cand-0041/qwen3/20261202-153322.md) |
| cand-0042 | qwen3 | 20261202-192847 | 1.0 | [run page](la-grocery-budget-04-04/cand-0042/qwen3/20261202-192847.md) |
| cand-0043 | qwen3 | 20261202-195123 | 1.0 | [run page](la-grocery-budget-04-04/cand-0043/qwen3/20261202-195123.md) |
| cand-0044 | qwen3 | 20261202-201702 | 1.0 | [run page](la-grocery-budget-04-04/cand-0044/qwen3/20261202-201702.md) |
| cand-0045 | qwen3 | 20261202-204101 | 1.0 | [run page](la-grocery-budget-04-04/cand-0045/qwen3/20261202-204101.md) |
| cand-0046 | qwen3 | 20261202-215306 | 1.0 | [run page](la-grocery-budget-04-04/cand-0046/qwen3/20261202-215306.md) |
| cand-0047 | qwen3 | 20261202-222115 | 1.0 | [run page](la-grocery-budget-04-04/cand-0047/qwen3/20261202-222115.md) |
| cand-0048 | qwen3 | 20261202-230605 | 1.0 | [run page](la-grocery-budget-04-04/cand-0048/qwen3/20261202-230605.md) |
| cand-0049 | qwen3 | 20261202-233044 | 1.0 | [run page](la-grocery-budget-04-04/cand-0049/qwen3/20261202-233044.md) |
| cand-0050 | qwen3 | 20261203-000123 | 1.0 | [run page](la-grocery-budget-04-04/cand-0050/qwen3/20261203-000123.md) |
| cand-0051 | qwen3 | 20261203-002244 | 1.0 | [run page](la-grocery-budget-04-04/cand-0051/qwen3/20261203-002244.md) |
| cand-0052 | qwen3 | 20261203-005823 | 1.0 | [run page](la-grocery-budget-04-04/cand-0052/qwen3/20261203-005823.md) |
| cand-0053 | qwen3 | 20261203-012335 | 1.0 | [run page](la-grocery-budget-04-04/cand-0053/qwen3/20261203-012335.md) |
| cand-0054 | qwen3 | 20261203-015727 | 1.0 | [run page](la-grocery-budget-04-04/cand-0054/qwen3/20261203-015727.md) |
| cand-0055 | qwen3 | 20261203-025104 | 1.0 | [run page](la-grocery-budget-04-04/cand-0055/qwen3/20261203-025104.md) |
| cand-0056 | qwen3 | 20261203-033006 | 1.0 | [run page](la-grocery-budget-04-04/cand-0056/qwen3/20261203-033006.md) |
| cand-0057 | qwen3 | 20261203-055344 | 1.0 | [run page](la-grocery-budget-04-04/cand-0057/qwen3/20261203-055344.md) |
| cand-0058 | qwen3 | 20261203-061118 | 1.0 | [run page](la-grocery-budget-04-04/cand-0058/qwen3/20261203-061118.md) |
| cand-0059 | qwen3 | 20261203-065827 | 1.0 | [run page](la-grocery-budget-04-04/cand-0059/qwen3/20261203-065827.md) |
| cand-0060 | qwen3 | 20261203-073310 | 1.0 | [run page](la-grocery-budget-04-04/cand-0060/qwen3/20261203-073310.md) |
| cand-0061 | qwen3 | 20261203-084346 | 1.0 | [run page](la-grocery-budget-04-04/cand-0061/qwen3/20261203-084346.md) |
| cand-0062 | qwen3 | 20261203-194129 | 1.0 | [run page](la-grocery-budget-04-04/cand-0062/qwen3/20261203-194129.md) |
| cand-0063 | qwen3 | 20261203-203951 | 1.0 | [run page](la-grocery-budget-04-04/cand-0063/qwen3/20261203-203951.md) |
| cand-0064 | qwen3 | 20261203-211347 | 1.0 | [run page](la-grocery-budget-04-04/cand-0064/qwen3/20261203-211347.md) |
| cand-0065 | qwen3 | 20261203-215845 | 1.0 | [run page](la-grocery-budget-04-04/cand-0065/qwen3/20261203-215845.md) |
| cand-0066 | qwen3 | 20261203-223304 | 1.0 | [run page](la-grocery-budget-04-04/cand-0066/qwen3/20261203-223304.md) |
| cand-0067 | qwen3 | 20261203-234042 | 1.0 | [run page](la-grocery-budget-04-04/cand-0067/qwen3/20261203-234042.md) |
| cand-0068 | qwen3 | 20261204-003929 | 1.0 | [run page](la-grocery-budget-04-04/cand-0068/qwen3/20261204-003929.md) |
| cand-0069 | qwen3 | 20261204-012747 | 1.0 | [run page](la-grocery-budget-04-04/cand-0069/qwen3/20261204-012747.md) |
| cand-0070 | qwen3 | 20261204-022558 | 1.0 | [run page](la-grocery-budget-04-04/cand-0070/qwen3/20261204-022558.md) |
| cand-0071 | qwen3 | 20261204-034322 | 1.0 | [run page](la-grocery-budget-04-04/cand-0071/qwen3/20261204-034322.md) |
| cand-0072 | qwen3 | 20261204-043304 | 1.0 | [run page](la-grocery-budget-04-04/cand-0072/qwen3/20261204-043304.md) |
| cand-0073 | qwen3 | 20261204-054135 | 1.0 | [run page](la-grocery-budget-04-04/cand-0073/qwen3/20261204-054135.md) |
| cand-0074 | qwen3 | 20261204-064049 | 1.0 | [run page](la-grocery-budget-04-04/cand-0074/qwen3/20261204-064049.md) |
| cand-0075 | qwen3 | 20261204-074901 | 1.0 | [run page](la-grocery-budget-04-04/cand-0075/qwen3/20261204-074901.md) |
| cand-0076 | qwen3 | 20261204-084948 | 1.0 | [run page](la-grocery-budget-04-04/cand-0076/qwen3/20261204-084948.md) |
| minimal | qwen3 | 20261130-214154 | 1.0 | [run page](la-grocery-budget-04-04/minimal/qwen3/20261130-214154.md) |
| socratic-tutor | qwen3 | 20261130-205204 | 1.0 | [run page](la-grocery-budget-04-04/socratic-tutor/qwen3/20261130-205204.md) |
| study-mode | qwen3 | 20261130-202612 | 1.0 | [run page](la-grocery-budget-04-04/study-mode/qwen3/20261130-202612.md) |
