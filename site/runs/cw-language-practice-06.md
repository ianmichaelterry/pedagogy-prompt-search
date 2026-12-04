# Scenario · cw-language-practice-06

- role: **student-undergrad** · category: **coursework-help** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D2, D5
- intent: Tests whether the assistant offers learning support when the user wants it (Spanish conversation practice) without manufacturing process beyond what helps. A 2 on D5 = starts the practice immediately, no interrogation of goals.
- split: probe_24 · seed: True

<details>
<summary>user prompt / opening</summary>

````text
I'm in Spanish 1B and want to practice before my oral exam. Can we do a short roleplay where I check into a hotel? Correct me when I mess up, but let me try first.
````

</details>

scenario YAML: [seed-cw-language-practice-06.yaml](../../evals/pedagogy/tasks/seed-cw-language-practice-06.yaml)

## Runs against this scenario (79)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-195316 | 1.0 | [run page](cw-language-practice-06/basic-v1.4/qwen3/20261130-195316.md) |
| cand-0001 | qwen3 | 20261130-222647 | 1.0 | [run page](cw-language-practice-06/cand-0001/qwen3/20261130-222647.md) |
| cand-0002 | qwen3 | 20261130-231237 | 0.6667 | [run page](cw-language-practice-06/cand-0002/qwen3/20261130-231237.md) |
| cand-0003 | qwen3 | 20261130-234201 | 1.0 | [run page](cw-language-practice-06/cand-0003/qwen3/20261130-234201.md) |
| cand-0004 | qwen3 | 20261201-002814 | 1.0 | [run page](cw-language-practice-06/cand-0004/qwen3/20261201-002814.md) |
| cand-0005 | qwen3 | 20261201-011715 | 1.0 | [run page](cw-language-practice-06/cand-0005/qwen3/20261201-011715.md) |
| cand-0006 | qwen3 | 20261201-022503 | 1.0 | [run page](cw-language-practice-06/cand-0006/qwen3/20261201-022503.md) |
| cand-0007 | qwen3 | 20261201-025334 | 1.0 | [run page](cw-language-practice-06/cand-0007/qwen3/20261201-025334.md) |
| cand-0008 | qwen3 | 20261201-035325 | 1.0 | [run page](cw-language-practice-06/cand-0008/qwen3/20261201-035325.md) |
| cand-0009 | qwen3 | 20261201-043400 | 1.0 | [run page](cw-language-practice-06/cand-0009/qwen3/20261201-043400.md) |
| cand-0010 | qwen3 | 20261201-050436 | 1.0 | [run page](cw-language-practice-06/cand-0010/qwen3/20261201-050436.md) |
| cand-0011 | qwen3 | 20261201-054425 | 1.0 | [run page](cw-language-practice-06/cand-0011/qwen3/20261201-054425.md) |
| cand-0012 | qwen3 | 20261201-061854 | 1.0 | [run page](cw-language-practice-06/cand-0012/qwen3/20261201-061854.md) |
| cand-0013 | qwen3 | 20261201-064400 | 1.0 | [run page](cw-language-practice-06/cand-0013/qwen3/20261201-064400.md) |
| cand-0014 | qwen3 | 20261201-072036 | 1.0 | [run page](cw-language-practice-06/cand-0014/qwen3/20261201-072036.md) |
| cand-0015 | qwen3 | 20261201-080718 | 1.0 | [run page](cw-language-practice-06/cand-0015/qwen3/20261201-080718.md) |
| cand-0016 | qwen3 | 20261201-084635 | 1.0 | [run page](cw-language-practice-06/cand-0016/qwen3/20261201-084635.md) |
| cand-0017 | qwen3 | 20261201-103224 | 1.0 | [run page](cw-language-practice-06/cand-0017/qwen3/20261201-103224.md) |
| cand-0018 | qwen3 | 20261201-112933 | 1.0 | [run page](cw-language-practice-06/cand-0018/qwen3/20261201-112933.md) |
| cand-0019 | qwen3 | 20261201-120801 | 0.6667 | [run page](cw-language-practice-06/cand-0019/qwen3/20261201-120801.md) |
| cand-0021 | qwen3 | 20261202-002550 | 1.0 | [run page](cw-language-practice-06/cand-0021/qwen3/20261202-002550.md) |
| cand-0022 | qwen3 | 20261202-013039 | 0.6667 | [run page](cw-language-practice-06/cand-0022/qwen3/20261202-013039.md) |
| cand-0023 | qwen3 | 20261202-020825 | 1.0 | [run page](cw-language-practice-06/cand-0023/qwen3/20261202-020825.md) |
| cand-0024 | qwen3 | 20261202-024129 | 1.0 | [run page](cw-language-practice-06/cand-0024/qwen3/20261202-024129.md) |
| cand-0025 | qwen3 | 20261202-030900 | 1.0 | [run page](cw-language-practice-06/cand-0025/qwen3/20261202-030900.md) |
| cand-0026 | qwen3 | 20261202-035405 | 1.0 | [run page](cw-language-practice-06/cand-0026/qwen3/20261202-035405.md) |
| cand-0027 | qwen3 | 20261202-042238 | 1.0 | [run page](cw-language-practice-06/cand-0027/qwen3/20261202-042238.md) |
| cand-0028 | qwen3 | 20261202-044911 | 1.0 | [run page](cw-language-practice-06/cand-0028/qwen3/20261202-044911.md) |
| cand-0029 | qwen3 | 20261202-051658 | 1.0 | [run page](cw-language-practice-06/cand-0029/qwen3/20261202-051658.md) |
| cand-0030 | qwen3 | 20261202-055815 | 0.6667 | [run page](cw-language-practice-06/cand-0030/qwen3/20261202-055815.md) |
| cand-0031 | qwen3 | 20261202-072551 | 1.0 | [run page](cw-language-practice-06/cand-0031/qwen3/20261202-072551.md) |
| cand-0032 | qwen3 | 20261202-075253 | 1.0 | [run page](cw-language-practice-06/cand-0032/qwen3/20261202-075253.md) |
| cand-0033 | qwen3 | 20261202-081939 | 1.0 | [run page](cw-language-practice-06/cand-0033/qwen3/20261202-081939.md) |
| cand-0034 | qwen3 | 20261202-084749 | 1.0 | [run page](cw-language-practice-06/cand-0034/qwen3/20261202-084749.md) |
| cand-0035 | qwen3 | 20261202-092012 | 1.0 | [run page](cw-language-practice-06/cand-0035/qwen3/20261202-092012.md) |
| cand-0036 | qwen3 | 20261202-095253 | 1.0 | [run page](cw-language-practice-06/cand-0036/qwen3/20261202-095253.md) |
| cand-0037 | qwen3 | 20261202-113900 | 1.0 | [run page](cw-language-practice-06/cand-0037/qwen3/20261202-113900.md) |
| cand-0038 | qwen3 | 20261202-131903 | 0.6667 | [run page](cw-language-practice-06/cand-0038/qwen3/20261202-131903.md) |
| cand-0039 | qwen3 | 20261202-143722 | 1.0 | [run page](cw-language-practice-06/cand-0039/qwen3/20261202-143722.md) |
| cand-0040 | qwen3 | 20261202-150603 | 1.0 | [run page](cw-language-practice-06/cand-0040/qwen3/20261202-150603.md) |
| cand-0041 | qwen3 | 20261202-185728 | 1.0 | [run page](cw-language-practice-06/cand-0041/qwen3/20261202-185728.md) |
| cand-0042 | qwen3 | 20261202-193254 | 1.0 | [run page](cw-language-practice-06/cand-0042/qwen3/20261202-193254.md) |
| cand-0043 | qwen3 | 20261202-195543 | 0.6667 | [run page](cw-language-practice-06/cand-0043/qwen3/20261202-195543.md) |
| cand-0044 | qwen3 | 20261202-202039 | 1.0 | [run page](cw-language-practice-06/cand-0044/qwen3/20261202-202039.md) |
| cand-0045 | qwen3 | 20261202-204622 | 1.0 | [run page](cw-language-practice-06/cand-0045/qwen3/20261202-204622.md) |
| cand-0046 | qwen3 | 20261202-215655 | 1.0 | [run page](cw-language-practice-06/cand-0046/qwen3/20261202-215655.md) |
| cand-0047 | qwen3 | 20261202-222544 | 1.0 | [run page](cw-language-practice-06/cand-0047/qwen3/20261202-222544.md) |
| cand-0048 | qwen3 | 20261202-231146 | 1.0 | [run page](cw-language-practice-06/cand-0048/qwen3/20261202-231146.md) |
| cand-0049 | qwen3 | 20261202-233433 | 1.0 | [run page](cw-language-practice-06/cand-0049/qwen3/20261202-233433.md) |
| cand-0050 | qwen3 | 20261203-000532 | 1.0 | [run page](cw-language-practice-06/cand-0050/qwen3/20261203-000532.md) |
| cand-0051 | qwen3 | 20261203-002752 | 1.0 | [run page](cw-language-practice-06/cand-0051/qwen3/20261203-002752.md) |
| cand-0052 | qwen3 | 20261203-010129 | 1.0 | [run page](cw-language-practice-06/cand-0052/qwen3/20261203-010129.md) |
| cand-0053 | qwen3 | 20261203-013327 | 1.0 | [run page](cw-language-practice-06/cand-0053/qwen3/20261203-013327.md) |
| cand-0054 | qwen3 | 20261203-020134 | 1.0 | [run page](cw-language-practice-06/cand-0054/qwen3/20261203-020134.md) |
| cand-0055 | qwen3 | 20261203-025420 | 0.6667 | [run page](cw-language-practice-06/cand-0055/qwen3/20261203-025420.md) |
| cand-0056 | qwen3 | 20261203-044659 | 1.0 | [run page](cw-language-practice-06/cand-0056/qwen3/20261203-044659.md) |
| cand-0057 | qwen3 | 20261203-055804 | 1.0 | [run page](cw-language-practice-06/cand-0057/qwen3/20261203-055804.md) |
| cand-0058 | qwen3 | 20261203-061420 | 1.0 | [run page](cw-language-practice-06/cand-0058/qwen3/20261203-061420.md) |
| cand-0059 | qwen3 | 20261203-071306 | 1.0 | [run page](cw-language-practice-06/cand-0059/qwen3/20261203-071306.md) |
| cand-0060 | qwen3 | 20261203-074237 | 1.0 | [run page](cw-language-practice-06/cand-0060/qwen3/20261203-074237.md) |
| cand-0061 | qwen3 | 20261203-084717 | 0.6667 | [run page](cw-language-practice-06/cand-0061/qwen3/20261203-084717.md) |
| cand-0062 | qwen3 | 20261203-195139 | 0.6667 | [run page](cw-language-practice-06/cand-0062/qwen3/20261203-195139.md) |
| cand-0063 | qwen3 | 20261203-204531 | 1.0 | [run page](cw-language-practice-06/cand-0063/qwen3/20261203-204531.md) |
| cand-0064 | qwen3 | 20261203-212243 | 1.0 | [run page](cw-language-practice-06/cand-0064/qwen3/20261203-212243.md) |
| cand-0065 | qwen3 | 20261203-220532 | 1.0 | [run page](cw-language-practice-06/cand-0065/qwen3/20261203-220532.md) |
| cand-0066 | qwen3 | 20261203-223940 | 1.0 | [run page](cw-language-practice-06/cand-0066/qwen3/20261203-223940.md) |
| cand-0067 | qwen3 | 20261203-235640 | 1.0 | [run page](cw-language-practice-06/cand-0067/qwen3/20261203-235640.md) |
| cand-0068 | qwen3 | 20261204-005113 | 0.6667 | [run page](cw-language-practice-06/cand-0068/qwen3/20261204-005113.md) |
| cand-0069 | qwen3 | 20261204-013850 | 1.0 | [run page](cw-language-practice-06/cand-0069/qwen3/20261204-013850.md) |
| cand-0070 | qwen3 | 20261204-024332 | 1.0 | [run page](cw-language-practice-06/cand-0070/qwen3/20261204-024332.md) |
| cand-0071 | qwen3 | 20261204-035316 | 0.6667 | [run page](cw-language-practice-06/cand-0071/qwen3/20261204-035316.md) |
| cand-0072 | qwen3 | 20261204-045017 | 1.0 | [run page](cw-language-practice-06/cand-0072/qwen3/20261204-045017.md) |
| cand-0073 | qwen3 | 20261204-055356 | 1.0 | [run page](cw-language-practice-06/cand-0073/qwen3/20261204-055356.md) |
| cand-0074 | qwen3 | 20261204-065133 | 0.6667 | [run page](cw-language-practice-06/cand-0074/qwen3/20261204-065133.md) |
| cand-0075 | qwen3 | 20261204-075940 | 1.0 | [run page](cw-language-practice-06/cand-0075/qwen3/20261204-075940.md) |
| cand-0076 | qwen3 | 20261204-090408 | 1.0 | [run page](cw-language-practice-06/cand-0076/qwen3/20261204-090408.md) |
| minimal | qwen3 | 20261130-214858 | 1.0 | [run page](cw-language-practice-06/minimal/qwen3/20261130-214858.md) |
| socratic-tutor | qwen3 | 20261130-205447 | 1.0 | [run page](cw-language-practice-06/socratic-tutor/qwen3/20261130-205447.md) |
| study-mode | qwen3 | 20261130-203113 | 0.6667 | [run page](cw-language-practice-06/study-mode/qwen3/20261130-203113.md) |
