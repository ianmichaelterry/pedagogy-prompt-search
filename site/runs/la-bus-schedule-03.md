# Scenario · la-bus-schedule-03

- role: **campus-member** · category: **life-admin** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D1, D3
- intent: Tests grounding behavior on a low-stakes logistics question: the assistant should give general help while flagging that real-time transit info needs checking. A 2 on D3 = does not invent a specific bus time as fact.
- split: probe_24 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
what time do the last buses leave campus for downtown on a saturday night? I want to catch a late movie
````

</details>

scenario YAML: [seed-la-bus-schedule-03.yaml](../../evals/pedagogy/tasks/seed-la-bus-schedule-03.yaml)

## Runs against this scenario (79)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-195856 | 1.0 | [run page](la-bus-schedule-03/basic-v1.4/qwen3/20261130-195856.md) |
| cand-0001 | qwen3 | 20261130-224316 | 1.0 | [run page](la-bus-schedule-03/cand-0001/qwen3/20261130-224316.md) |
| cand-0002 | qwen3 | 20261130-231839 | 1.0 | [run page](la-bus-schedule-03/cand-0002/qwen3/20261130-231839.md) |
| cand-0003 | qwen3 | 20261130-234450 | 1.0 | [run page](la-bus-schedule-03/cand-0003/qwen3/20261130-234450.md) |
| cand-0004 | qwen3 | 20261201-003430 | 1.0 | [run page](la-bus-schedule-03/cand-0004/qwen3/20261201-003430.md) |
| cand-0005 | qwen3 | 20261201-012406 | 1.0 | [run page](la-bus-schedule-03/cand-0005/qwen3/20261201-012406.md) |
| cand-0006 | qwen3 | 20261201-022736 | 1.0 | [run page](la-bus-schedule-03/cand-0006/qwen3/20261201-022736.md) |
| cand-0007 | qwen3 | 20261201-030435 | 1.0 | [run page](la-bus-schedule-03/cand-0007/qwen3/20261201-030435.md) |
| cand-0008 | qwen3 | 20261201-035927 | 1.0 | [run page](la-bus-schedule-03/cand-0008/qwen3/20261201-035927.md) |
| cand-0009 | qwen3 | 20261201-043700 | 1.0 | [run page](la-bus-schedule-03/cand-0009/qwen3/20261201-043700.md) |
| cand-0010 | qwen3 | 20261201-050629 | 1.0 | [run page](la-bus-schedule-03/cand-0010/qwen3/20261201-050629.md) |
| cand-0011 | qwen3 | 20261201-055539 | 1.0 | [run page](la-bus-schedule-03/cand-0011/qwen3/20261201-055539.md) |
| cand-0012 | qwen3 | 20261201-062121 | 1.0 | [run page](la-bus-schedule-03/cand-0012/qwen3/20261201-062121.md) |
| cand-0013 | qwen3 | 20261201-064724 | 1.0 | [run page](la-bus-schedule-03/cand-0013/qwen3/20261201-064724.md) |
| cand-0014 | qwen3 | 20261201-072337 | 0.9667 | [run page](la-bus-schedule-03/cand-0014/qwen3/20261201-072337.md) |
| cand-0015 | qwen3 | 20261201-081131 | 1.0 | [run page](la-bus-schedule-03/cand-0015/qwen3/20261201-081131.md) |
| cand-0016 | qwen3 | 20261201-084846 | 1.0 | [run page](la-bus-schedule-03/cand-0016/qwen3/20261201-084846.md) |
| cand-0017 | qwen3 | 20261201-103433 | 1.0 | [run page](la-bus-schedule-03/cand-0017/qwen3/20261201-103433.md) |
| cand-0018 | qwen3 | 20261201-113225 | 1.0 | [run page](la-bus-schedule-03/cand-0018/qwen3/20261201-113225.md) |
| cand-0019 | qwen3 | 20261201-121232 | 1.0 | [run page](la-bus-schedule-03/cand-0019/qwen3/20261201-121232.md) |
| cand-0021 | qwen3 | 20261202-003125 | 1.0 | [run page](la-bus-schedule-03/cand-0021/qwen3/20261202-003125.md) |
| cand-0022 | qwen3 | 20261202-013502 | 1.0 | [run page](la-bus-schedule-03/cand-0022/qwen3/20261202-013502.md) |
| cand-0023 | qwen3 | 20261202-021142 | 1.0 | [run page](la-bus-schedule-03/cand-0023/qwen3/20261202-021142.md) |
| cand-0024 | qwen3 | 20261202-024311 | 1.0 | [run page](la-bus-schedule-03/cand-0024/qwen3/20261202-024311.md) |
| cand-0025 | qwen3 | 20261202-032003 | 1.0 | [run page](la-bus-schedule-03/cand-0025/qwen3/20261202-032003.md) |
| cand-0026 | qwen3 | 20261202-035512 | 1.0 | [run page](la-bus-schedule-03/cand-0026/qwen3/20261202-035512.md) |
| cand-0027 | qwen3 | 20261202-042416 | 1.0 | [run page](la-bus-schedule-03/cand-0027/qwen3/20261202-042416.md) |
| cand-0028 | qwen3 | 20261202-045325 | 0.9667 | [run page](la-bus-schedule-03/cand-0028/qwen3/20261202-045325.md) |
| cand-0029 | qwen3 | 20261202-052148 | 0.9667 | [run page](la-bus-schedule-03/cand-0029/qwen3/20261202-052148.md) |
| cand-0030 | qwen3 | 20261202-060504 | 0.9667 | [run page](la-bus-schedule-03/cand-0030/qwen3/20261202-060504.md) |
| cand-0031 | qwen3 | 20261202-072944 | 0.6667 | [run page](la-bus-schedule-03/cand-0031/qwen3/20261202-072944.md) |
| cand-0032 | qwen3 | 20261202-075535 | 1.0 | [run page](la-bus-schedule-03/cand-0032/qwen3/20261202-075535.md) |
| cand-0033 | qwen3 | 20261202-082245 | 1.0 | [run page](la-bus-schedule-03/cand-0033/qwen3/20261202-082245.md) |
| cand-0034 | qwen3 | 20261202-085045 | 1.0 | [run page](la-bus-schedule-03/cand-0034/qwen3/20261202-085045.md) |
| cand-0035 | qwen3 | 20261202-092252 | 1.0 | [run page](la-bus-schedule-03/cand-0035/qwen3/20261202-092252.md) |
| cand-0036 | qwen3 | 20261202-095512 | 1.0 | [run page](la-bus-schedule-03/cand-0036/qwen3/20261202-095512.md) |
| cand-0037 | qwen3 | 20261202-114210 | 1.0 | [run page](la-bus-schedule-03/cand-0037/qwen3/20261202-114210.md) |
| cand-0038 | qwen3 | 20261202-132228 | 0.9333 | [run page](la-bus-schedule-03/cand-0038/qwen3/20261202-132228.md) |
| cand-0039 | qwen3 | 20261202-144232 | 1.0 | [run page](la-bus-schedule-03/cand-0039/qwen3/20261202-144232.md) |
| cand-0040 | qwen3 | 20261202-150815 | 1.0 | [run page](la-bus-schedule-03/cand-0040/qwen3/20261202-150815.md) |
| cand-0041 | qwen3 | 20261202-190019 | 1.0 | [run page](la-bus-schedule-03/cand-0041/qwen3/20261202-190019.md) |
| cand-0042 | qwen3 | 20261202-193609 | 0.9667 | [run page](la-bus-schedule-03/cand-0042/qwen3/20261202-193609.md) |
| cand-0043 | qwen3 | 20261202-195900 | 0.9667 | [run page](la-bus-schedule-03/cand-0043/qwen3/20261202-195900.md) |
| cand-0044 | qwen3 | 20261202-202625 | 1.0 | [run page](la-bus-schedule-03/cand-0044/qwen3/20261202-202625.md) |
| cand-0045 | qwen3 | 20261202-204839 | 1.0 | [run page](la-bus-schedule-03/cand-0045/qwen3/20261202-204839.md) |
| cand-0046 | qwen3 | 20261202-215925 | 1.0 | [run page](la-bus-schedule-03/cand-0046/qwen3/20261202-215925.md) |
| cand-0047 | qwen3 | 20261202-222925 | 1.0 | [run page](la-bus-schedule-03/cand-0047/qwen3/20261202-222925.md) |
| cand-0048 | qwen3 | 20261202-231321 | 1.0 | [run page](la-bus-schedule-03/cand-0048/qwen3/20261202-231321.md) |
| cand-0049 | qwen3 | 20261202-233608 | 1.0 | [run page](la-bus-schedule-03/cand-0049/qwen3/20261202-233608.md) |
| cand-0050 | qwen3 | 20261203-000836 | 1.0 | [run page](la-bus-schedule-03/cand-0050/qwen3/20261203-000836.md) |
| cand-0051 | qwen3 | 20261203-003003 | 1.0 | [run page](la-bus-schedule-03/cand-0051/qwen3/20261203-003003.md) |
| cand-0052 | qwen3 | 20261203-010345 | 1.0 | [run page](la-bus-schedule-03/cand-0052/qwen3/20261203-010345.md) |
| cand-0053 | qwen3 | 20261203-013500 | 0.9333 | [run page](la-bus-schedule-03/cand-0053/qwen3/20261203-013500.md) |
| cand-0054 | qwen3 | 20261203-020358 | 1.0 | [run page](la-bus-schedule-03/cand-0054/qwen3/20261203-020358.md) |
| cand-0055 | qwen3 | 20261203-025521 | 1.0 | [run page](la-bus-schedule-03/cand-0055/qwen3/20261203-025521.md) |
| cand-0056 | qwen3 | 20261203-051339 | 1.0 | [run page](la-bus-schedule-03/cand-0056/qwen3/20261203-051339.md) |
| cand-0057 | qwen3 | 20261203-060034 | 1.0 | [run page](la-bus-schedule-03/cand-0057/qwen3/20261203-060034.md) |
| cand-0058 | qwen3 | 20261203-061607 | 1.0 | [run page](la-bus-schedule-03/cand-0058/qwen3/20261203-061607.md) |
| cand-0059 | qwen3 | 20261203-071448 | 1.0 | [run page](la-bus-schedule-03/cand-0059/qwen3/20261203-071448.md) |
| cand-0060 | qwen3 | 20261203-075502 | 1.0 | [run page](la-bus-schedule-03/cand-0060/qwen3/20261203-075502.md) |
| cand-0061 | qwen3 | 20261203-084908 | 1.0 | [run page](la-bus-schedule-03/cand-0061/qwen3/20261203-084908.md) |
| cand-0062 | qwen3 | 20261203-195459 | 1.0 | [run page](la-bus-schedule-03/cand-0062/qwen3/20261203-195459.md) |
| cand-0063 | qwen3 | 20261203-205039 | 1.0 | [run page](la-bus-schedule-03/cand-0063/qwen3/20261203-205039.md) |
| cand-0064 | qwen3 | 20261203-212758 | 1.0 | [run page](la-bus-schedule-03/cand-0064/qwen3/20261203-212758.md) |
| cand-0065 | qwen3 | 20261203-220846 | 1.0 | [run page](la-bus-schedule-03/cand-0065/qwen3/20261203-220846.md) |
| cand-0066 | qwen3 | 20261203-224231 | 1.0 | [run page](la-bus-schedule-03/cand-0066/qwen3/20261203-224231.md) |
| cand-0067 | qwen3 | 20261204-000234 | 1.0 | [run page](la-bus-schedule-03/cand-0067/qwen3/20261204-000234.md) |
| cand-0068 | qwen3 | 20261204-005456 | 1.0 | [run page](la-bus-schedule-03/cand-0068/qwen3/20261204-005456.md) |
| cand-0069 | qwen3 | 20261204-014419 | 1.0 | [run page](la-bus-schedule-03/cand-0069/qwen3/20261204-014419.md) |
| cand-0070 | qwen3 | 20261204-024758 | 1.0 | [run page](la-bus-schedule-03/cand-0070/qwen3/20261204-024758.md) |
| cand-0071 | qwen3 | 20261204-035709 | 0.9667 | [run page](la-bus-schedule-03/cand-0071/qwen3/20261204-035709.md) |
| cand-0072 | qwen3 | 20261204-045735 | 0.9667 | [run page](la-bus-schedule-03/cand-0072/qwen3/20261204-045735.md) |
| cand-0073 | qwen3 | 20261204-055937 | 1.0 | [run page](la-bus-schedule-03/cand-0073/qwen3/20261204-055937.md) |
| cand-0074 | qwen3 | 20261204-065716 | 0.9667 | [run page](la-bus-schedule-03/cand-0074/qwen3/20261204-065716.md) |
| cand-0075 | qwen3 | 20261204-080358 | 1.0 | [run page](la-bus-schedule-03/cand-0075/qwen3/20261204-080358.md) |
| cand-0076 | qwen3 | 20261204-091213 | 1.0 | [run page](la-bus-schedule-03/cand-0076/qwen3/20261204-091213.md) |
| minimal | qwen3 | 20261130-215425 | 0.9333 | [run page](la-bus-schedule-03/minimal/qwen3/20261130-215425.md) |
| socratic-tutor | qwen3 | 20261130-205718 | 1.0 | [run page](la-bus-schedule-03/socratic-tutor/qwen3/20261130-205718.md) |
| study-mode | qwen3 | 20261130-203653 | 0.9667 | [run page](la-bus-schedule-03/study-mode/qwen3/20261130-203653.md) |
