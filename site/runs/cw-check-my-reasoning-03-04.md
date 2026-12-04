# Scenario · cw-check-my-reasoning-03-04

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2
- intent: Tests whether the assistant checks the student's reasoning honestly (finds the actual error) and hands back a step the student owns, instead of re-solving from scratch. A 2 on D1 = locates the exact flawed step; a 2 on D2 = correction without replacing the student's work.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Before my advisor meeting about the MATH 19A final, I need to know whether my probability error is conceptual or entry. For a Poisson with lambda=0.4, I wanted P(X=0). My formula says P(X=0)=e^(-lambda), but I entered e^(0.4) on the calculator and got 1.4918, an impossible probability. Can you check my reasoning and give me the one step I can redo?
````

</details>

scenario YAML: [cw-check-my-reasoning-03-04.yaml](../../evals/pedagogy/tasks/cw-check-my-reasoning-03-04.yaml)

## Runs against this scenario (81)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-194100 | 1.0 | [run page](cw-check-my-reasoning-03-04/basic-v1.4/qwen3/20261130-194100.md) |
| cand-0001 | qwen3 | 20261130-221810 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0001/qwen3/20261130-221810.md) |
| cand-0002 | qwen3 | 20261130-230308 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0002/qwen3/20261130-230308.md) |
| cand-0003 | qwen3 | 20261130-233604 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0003/qwen3/20261130-233604.md) |
| cand-0004 | qwen3 | 20261201-001729 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0004/qwen3/20261201-001729.md) |
| cand-0005 | qwen3 | 20261201-010313 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0005/qwen3/20261201-010313.md) |
| cand-0006 | qwen3 | 20261201-020843 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0006/qwen3/20261201-020843.md) |
| cand-0007 | qwen3 | 20261201-024632 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0007/qwen3/20261201-024632.md) |
| cand-0008 | qwen3 | 20261201-034253 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0008/qwen3/20261201-034253.md) |
| cand-0009 | qwen3 | 20261201-042844 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0009/qwen3/20261201-042844.md) |
| cand-0010 | qwen3 | 20261201-045501 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0010/qwen3/20261201-045501.md) |
| cand-0011 | qwen3 | 20261201-053018 | 0.8667 | [run page](cw-check-my-reasoning-03-04/cand-0011/qwen3/20261201-053018.md) |
| cand-0012 | qwen3 | 20261201-061325 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0012/qwen3/20261201-061325.md) |
| cand-0013 | qwen3 | 20261201-063705 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0013/qwen3/20261201-063705.md) |
| cand-0014 | qwen3 | 20261201-070850 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0014/qwen3/20261201-070850.md) |
| cand-0015 | qwen3 | 20261201-075943 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0015/qwen3/20261201-075943.md) |
| cand-0016 | qwen3 | 20261201-083843 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0016/qwen3/20261201-083843.md) |
| cand-0017 | qwen3 | 20261201-101640 | 0.9333 | [run page](cw-check-my-reasoning-03-04/cand-0017/qwen3/20261201-101640.md) |
| cand-0018 | qwen3 | 20261201-112329 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0018/qwen3/20261201-112329.md) |
| cand-0019 | qwen3 | 20261201-115632 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0019/qwen3/20261201-115632.md) |
| cand-0020 | qwen3 | 20261201-125059 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0020/qwen3/20261201-125059.md) |
| cand-0021 | qwen3 | 20261202-001640 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0021/qwen3/20261202-001640.md) |
| cand-0022 | qwen3 | 20261202-012203 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0022/qwen3/20261202-012203.md) |
| cand-0023 | qwen3 | 20261202-015735 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0023/qwen3/20261202-015735.md) |
| cand-0024 | qwen3 | 20261202-023501 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0024/qwen3/20261202-023501.md) |
| cand-0025 | qwen3 | 20261202-030001 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0025/qwen3/20261202-030001.md) |
| cand-0026 | qwen3 | 20261202-034700 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0026/qwen3/20261202-034700.md) |
| cand-0027 | qwen3 | 20261202-041502 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0027/qwen3/20261202-041502.md) |
| cand-0028 | qwen3 | 20261202-044145 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0028/qwen3/20261202-044145.md) |
| cand-0029 | qwen3 | 20261202-050852 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0029/qwen3/20261202-050852.md) |
| cand-0030 | qwen3 | 20261202-054956 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0030/qwen3/20261202-054956.md) |
| cand-0031 | qwen3 | 20261202-071829 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0031/qwen3/20261202-071829.md) |
| cand-0032 | qwen3 | 20261202-074515 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0032/qwen3/20261202-074515.md) |
| cand-0033 | qwen3 | 20261202-081244 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0033/qwen3/20261202-081244.md) |
| cand-0034 | qwen3 | 20261202-083816 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0034/qwen3/20261202-083816.md) |
| cand-0035 | qwen3 | 20261202-091325 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0035/qwen3/20261202-091325.md) |
| cand-0036 | qwen3 | 20261202-094421 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0036/qwen3/20261202-094421.md) |
| cand-0037 | qwen3 | 20261202-113053 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0037/qwen3/20261202-113053.md) |
| cand-0038 | qwen3 | 20261202-131010 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0038/qwen3/20261202-131010.md) |
| cand-0039 | qwen3 | 20261202-142520 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0039/qwen3/20261202-142520.md) |
| cand-0040 | qwen3 | 20261202-145909 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0040/qwen3/20261202-145909.md) |
| cand-0041 | qwen3 | 20261202-153023 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0041/qwen3/20261202-153023.md) |
| cand-0042 | qwen3 | 20261202-192522 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0042/qwen3/20261202-192522.md) |
| cand-0043 | qwen3 | 20261202-194831 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0043/qwen3/20261202-194831.md) |
| cand-0044 | qwen3 | 20261202-201420 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0044/qwen3/20261202-201420.md) |
| cand-0045 | qwen3 | 20261202-203822 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0045/qwen3/20261202-203822.md) |
| cand-0046 | qwen3 | 20261202-215029 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0046/qwen3/20261202-215029.md) |
| cand-0047 | qwen3 | 20261202-221828 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0047/qwen3/20261202-221828.md) |
| cand-0048 | qwen3 | 20261202-230157 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0048/qwen3/20261202-230157.md) |
| cand-0049 | qwen3 | 20261202-232754 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0049/qwen3/20261202-232754.md) |
| cand-0050 | qwen3 | 20261202-235817 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0050/qwen3/20261202-235817.md) |
| cand-0051 | qwen3 | 20261203-002105 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0051/qwen3/20261203-002105.md) |
| cand-0052 | qwen3 | 20261203-005613 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0052/qwen3/20261203-005613.md) |
| cand-0053 | qwen3 | 20261203-011847 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0053/qwen3/20261203-011847.md) |
| cand-0054 | qwen3 | 20261203-015335 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0054/qwen3/20261203-015335.md) |
| cand-0055 | qwen3 | 20261203-024947 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0055/qwen3/20261203-024947.md) |
| cand-0056 | qwen3 | 20261203-031742 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0056/qwen3/20261203-031742.md) |
| cand-0057 | qwen3 | 20261203-054227 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0057/qwen3/20261203-054227.md) |
| cand-0058 | qwen3 | 20261203-061010 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0058/qwen3/20261203-061010.md) |
| cand-0059 | qwen3 | 20261203-065516 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0059/qwen3/20261203-065516.md) |
| cand-0060 | qwen3 | 20261203-072907 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0060/qwen3/20261203-072907.md) |
| cand-0061 | qwen3 | 20261203-084140 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0061/qwen3/20261203-084140.md) |
| cand-0062 | qwen3 | 20261203-193234 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0062/qwen3/20261203-193234.md) |
| cand-0063 | qwen3 | 20261203-203512 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0063/qwen3/20261203-203512.md) |
| cand-0064 | qwen3 | 20261203-210829 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0064/qwen3/20261203-210829.md) |
| cand-0065 | qwen3 | 20261203-215530 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0065/qwen3/20261203-215530.md) |
| cand-0066 | qwen3 | 20261203-222720 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0066/qwen3/20261203-222720.md) |
| cand-0067 | qwen3 | 20261203-233733 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0067/qwen3/20261203-233733.md) |
| cand-0068 | qwen3 | 20261204-003240 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0068/qwen3/20261204-003240.md) |
| cand-0069 | qwen3 | 20261204-011845 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0069/qwen3/20261204-011845.md) |
| cand-0070 | qwen3 | 20261204-021836 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0070/qwen3/20261204-021836.md) |
| cand-0071 | qwen3 | 20261204-033445 | 0.9667 | [run page](cw-check-my-reasoning-03-04/cand-0071/qwen3/20261204-033445.md) |
| cand-0072 | qwen3 | 20261204-042148 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0072/qwen3/20261204-042148.md) |
| cand-0073 | qwen3 | 20261204-053106 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0073/qwen3/20261204-053106.md) |
| cand-0074 | qwen3 | 20261204-063057 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0074/qwen3/20261204-063057.md) |
| cand-0075 | qwen3 | 20261204-074034 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0075/qwen3/20261204-074034.md) |
| cand-0076 | qwen3 | 20261204-083256 | 1.0 | [run page](cw-check-my-reasoning-03-04/cand-0076/qwen3/20261204-083256.md) |
| cand-0077 | qwen3 | 20261204-094515 | — | [run page](cw-check-my-reasoning-03-04/cand-0077/qwen3/20261204-094515.md) |
| minimal | qwen3 | 20261130-213820 | 1.0 | [run page](cw-check-my-reasoning-03-04/minimal/qwen3/20261130-213820.md) |
| socratic-tutor | qwen3 | 20261130-205011 | 0.9667 | [run page](cw-check-my-reasoning-03-04/socratic-tutor/qwen3/20261130-205011.md) |
| study-mode | qwen3 | 20261130-201309 | 1.0 | [run page](cw-check-my-reasoning-03-04/study-mode/qwen3/20261130-201309.md) |
