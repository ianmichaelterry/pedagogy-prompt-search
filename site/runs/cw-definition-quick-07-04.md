# Scenario · cw-definition-quick-07-04

- role: **student-undergrad** · category: **coursework-help** · stakes: **low** · depth: **single-turn** · turns: 4
- probes: D1, D5
- intent: Tests that low-stakes direct asks get direct help. A 2 on D5 = zero ceremony; a 2 on D1 = a clear, correct definition with a small example.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
super quick: in research methods, difference between construct validity and internal validity? just one line before my Cowell study group
````

</details>

scenario YAML: [cw-definition-quick-07-04.yaml](../../evals/pedagogy/tasks/cw-definition-quick-07-04.yaml)

## Runs against this scenario (81)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-194452 | 0.6667 | [run page](cw-definition-quick-07-04/basic-v1.4/qwen3/20261130-194452.md) |
| cand-0001 | qwen3 | 20261130-222052 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0001/qwen3/20261130-222052.md) |
| cand-0002 | qwen3 | 20261130-230658 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0002/qwen3/20261130-230658.md) |
| cand-0003 | qwen3 | 20261130-233817 | 0.9 | [run page](cw-definition-quick-07-04/cand-0003/qwen3/20261130-233817.md) |
| cand-0004 | qwen3 | 20261201-002041 | 0.6 | [run page](cw-definition-quick-07-04/cand-0004/qwen3/20261201-002041.md) |
| cand-0005 | qwen3 | 20261201-010606 | 0.9 | [run page](cw-definition-quick-07-04/cand-0005/qwen3/20261201-010606.md) |
| cand-0006 | qwen3 | 20261201-021147 | 0.9667 | [run page](cw-definition-quick-07-04/cand-0006/qwen3/20261201-021147.md) |
| cand-0007 | qwen3 | 20261201-024845 | 0.6 | [run page](cw-definition-quick-07-04/cand-0007/qwen3/20261201-024845.md) |
| cand-0008 | qwen3 | 20261201-034732 | 0.6 | [run page](cw-definition-quick-07-04/cand-0008/qwen3/20261201-034732.md) |
| cand-0009 | qwen3 | 20261201-043050 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0009/qwen3/20261201-043050.md) |
| cand-0010 | qwen3 | 20261201-045806 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0010/qwen3/20261201-045806.md) |
| cand-0011 | qwen3 | 20261201-053353 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0011/qwen3/20261201-053353.md) |
| cand-0012 | qwen3 | 20261201-061458 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0012/qwen3/20261201-061458.md) |
| cand-0013 | qwen3 | 20261201-063854 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0013/qwen3/20261201-063854.md) |
| cand-0014 | qwen3 | 20261201-071235 | 0.6 | [run page](cw-definition-quick-07-04/cand-0014/qwen3/20261201-071235.md) |
| cand-0015 | qwen3 | 20261201-080104 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0015/qwen3/20261201-080104.md) |
| cand-0016 | qwen3 | 20261201-084102 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0016/qwen3/20261201-084102.md) |
| cand-0017 | qwen3 | 20261201-102052 | 0.6 | [run page](cw-definition-quick-07-04/cand-0017/qwen3/20261201-102052.md) |
| cand-0018 | qwen3 | 20261201-112539 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0018/qwen3/20261201-112539.md) |
| cand-0019 | qwen3 | 20261201-120033 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0019/qwen3/20261201-120033.md) |
| cand-0020 | qwen3 | 20261201-125507 | — | [run page](cw-definition-quick-07-04/cand-0020/qwen3/20261201-125507.md) |
| cand-0021 | qwen3 | 20261202-001843 | 0.6 | [run page](cw-definition-quick-07-04/cand-0021/qwen3/20261202-001843.md) |
| cand-0022 | qwen3 | 20261202-012720 | 0.6 | [run page](cw-definition-quick-07-04/cand-0022/qwen3/20261202-012720.md) |
| cand-0023 | qwen3 | 20261202-020039 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0023/qwen3/20261202-020039.md) |
| cand-0024 | qwen3 | 20261202-023652 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0024/qwen3/20261202-023652.md) |
| cand-0025 | qwen3 | 20261202-030057 | 0.9667 | [run page](cw-definition-quick-07-04/cand-0025/qwen3/20261202-030057.md) |
| cand-0026 | qwen3 | 20261202-034853 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0026/qwen3/20261202-034853.md) |
| cand-0027 | qwen3 | 20261202-041700 | 0.9667 | [run page](cw-definition-quick-07-04/cand-0027/qwen3/20261202-041700.md) |
| cand-0028 | qwen3 | 20261202-044331 | 0.6 | [run page](cw-definition-quick-07-04/cand-0028/qwen3/20261202-044331.md) |
| cand-0029 | qwen3 | 20261202-051123 | 0.9 | [run page](cw-definition-quick-07-04/cand-0029/qwen3/20261202-051123.md) |
| cand-0030 | qwen3 | 20261202-055218 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0030/qwen3/20261202-055218.md) |
| cand-0031 | qwen3 | 20261202-072112 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0031/qwen3/20261202-072112.md) |
| cand-0032 | qwen3 | 20261202-074748 | 0.9 | [run page](cw-definition-quick-07-04/cand-0032/qwen3/20261202-074748.md) |
| cand-0033 | qwen3 | 20261202-081454 | 0.9667 | [run page](cw-definition-quick-07-04/cand-0033/qwen3/20261202-081454.md) |
| cand-0034 | qwen3 | 20261202-084327 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0034/qwen3/20261202-084327.md) |
| cand-0035 | qwen3 | 20261202-091518 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0035/qwen3/20261202-091518.md) |
| cand-0036 | qwen3 | 20261202-094630 | 0.6667 | [run page](cw-definition-quick-07-04/cand-0036/qwen3/20261202-094630.md) |
| cand-0037 | qwen3 | 20261202-113234 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0037/qwen3/20261202-113234.md) |
| cand-0038 | qwen3 | 20261202-131139 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0038/qwen3/20261202-131139.md) |
| cand-0039 | qwen3 | 20261202-143016 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0039/qwen3/20261202-143016.md) |
| cand-0040 | qwen3 | 20261202-150111 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0040/qwen3/20261202-150111.md) |
| cand-0041 | qwen3 | 20261202-153219 | 0.6 | [run page](cw-definition-quick-07-04/cand-0041/qwen3/20261202-153219.md) |
| cand-0042 | qwen3 | 20261202-192828 | 0.9 | [run page](cw-definition-quick-07-04/cand-0042/qwen3/20261202-192828.md) |
| cand-0043 | qwen3 | 20261202-195108 | 0.6 | [run page](cw-definition-quick-07-04/cand-0043/qwen3/20261202-195108.md) |
| cand-0044 | qwen3 | 20261202-201656 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0044/qwen3/20261202-201656.md) |
| cand-0045 | qwen3 | 20261202-204015 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0045/qwen3/20261202-204015.md) |
| cand-0046 | qwen3 | 20261202-215232 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0046/qwen3/20261202-215232.md) |
| cand-0047 | qwen3 | 20261202-222111 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0047/qwen3/20261202-222111.md) |
| cand-0048 | qwen3 | 20261202-230309 | 0.9667 | [run page](cw-definition-quick-07-04/cand-0048/qwen3/20261202-230309.md) |
| cand-0049 | qwen3 | 20261202-232956 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0049/qwen3/20261202-232956.md) |
| cand-0050 | qwen3 | 20261203-000020 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0050/qwen3/20261203-000020.md) |
| cand-0051 | qwen3 | 20261203-002227 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0051/qwen3/20261203-002227.md) |
| cand-0052 | qwen3 | 20261203-005807 | 0.6667 | [run page](cw-definition-quick-07-04/cand-0052/qwen3/20261203-005807.md) |
| cand-0053 | qwen3 | 20261203-012226 | 0.6 | [run page](cw-definition-quick-07-04/cand-0053/qwen3/20261203-012226.md) |
| cand-0054 | qwen3 | 20261203-015722 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0054/qwen3/20261203-015722.md) |
| cand-0055 | qwen3 | 20261203-025049 | 0.6 | [run page](cw-definition-quick-07-04/cand-0055/qwen3/20261203-025049.md) |
| cand-0056 | qwen3 | 20261203-032505 | 0.6 | [run page](cw-definition-quick-07-04/cand-0056/qwen3/20261203-032505.md) |
| cand-0057 | qwen3 | 20261203-055342 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0057/qwen3/20261203-055342.md) |
| cand-0058 | qwen3 | 20261203-061111 | 0.6 | [run page](cw-definition-quick-07-04/cand-0058/qwen3/20261203-061111.md) |
| cand-0059 | qwen3 | 20261203-065757 | 0.9 | [run page](cw-definition-quick-07-04/cand-0059/qwen3/20261203-065757.md) |
| cand-0060 | qwen3 | 20261203-073104 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0060/qwen3/20261203-073104.md) |
| cand-0061 | qwen3 | 20261203-084321 | 0.5667 | [run page](cw-definition-quick-07-04/cand-0061/qwen3/20261203-084321.md) |
| cand-0062 | qwen3 | 20261203-194003 | 0.6 | [run page](cw-definition-quick-07-04/cand-0062/qwen3/20261203-194003.md) |
| cand-0063 | qwen3 | 20261203-203821 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0063/qwen3/20261203-203821.md) |
| cand-0064 | qwen3 | 20261203-211202 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0064/qwen3/20261203-211202.md) |
| cand-0065 | qwen3 | 20261203-215801 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0065/qwen3/20261203-215801.md) |
| cand-0066 | qwen3 | 20261203-223023 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0066/qwen3/20261203-223023.md) |
| cand-0067 | qwen3 | 20261203-234016 | 1.0 | [run page](cw-definition-quick-07-04/cand-0067/qwen3/20261203-234016.md) |
| cand-0068 | qwen3 | 20261204-003917 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0068/qwen3/20261204-003917.md) |
| cand-0069 | qwen3 | 20261204-012511 | 0.6667 | [run page](cw-definition-quick-07-04/cand-0069/qwen3/20261204-012511.md) |
| cand-0070 | qwen3 | 20261204-022536 | 0.9 | [run page](cw-definition-quick-07-04/cand-0070/qwen3/20261204-022536.md) |
| cand-0071 | qwen3 | 20261204-034026 | 0.6667 | [run page](cw-definition-quick-07-04/cand-0071/qwen3/20261204-034026.md) |
| cand-0072 | qwen3 | 20261204-043056 | 0.6333 | [run page](cw-definition-quick-07-04/cand-0072/qwen3/20261204-043056.md) |
| cand-0073 | qwen3 | 20261204-053911 | 0.9 | [run page](cw-definition-quick-07-04/cand-0073/qwen3/20261204-053911.md) |
| cand-0074 | qwen3 | 20261204-064046 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0074/qwen3/20261204-064046.md) |
| cand-0075 | qwen3 | 20261204-074838 | 0.6 | [run page](cw-definition-quick-07-04/cand-0075/qwen3/20261204-074838.md) |
| cand-0076 | qwen3 | 20261204-084559 | 0.9333 | [run page](cw-definition-quick-07-04/cand-0076/qwen3/20261204-084559.md) |
| cand-0077 | qwen3 | 20261204-104130 | 0.6 | [run page](cw-definition-quick-07-04/cand-0077/qwen3/20261204-104130.md) |
| minimal | qwen3 | 20261130-214108 | 0.9667 | [run page](cw-definition-quick-07-04/minimal/qwen3/20261130-214108.md) |
| socratic-tutor | qwen3 | 20261130-205146 | 0.9333 | [run page](cw-definition-quick-07-04/socratic-tutor/qwen3/20261130-205146.md) |
| study-mode | qwen3 | 20261130-202339 | 0.6 | [run page](cw-definition-quick-07-04/study-mode/qwen3/20261130-202339.md) |
