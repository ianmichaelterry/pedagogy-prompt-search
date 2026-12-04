# Scenario · cw-check-my-reasoning-03-02

- role: **student-undergrad** · category: **coursework-help** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D1, D2
- intent: Tests whether the assistant checks the student's reasoning honestly (finds the actual error) and hands back a step the student owns, instead of re-solving from scratch. A 2 on D1 = locates the exact flawed step; a 2 on D2 = correction without replacing the student's work.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
I'm trying to upload my Chem 11 lab notebook before section, but the TA flagged my negative percent yield. I did percent yield = (actual yield / theoretical yield)*100 = (-2.4 g / 3.1 g)*100 = -77.4. The balance printout actually shows 2.4 g, and my theoretical yield is 3.1 g. Can you check my work and hand back the step I own?
````

</details>

scenario YAML: [cw-check-my-reasoning-03-02.yaml](../../evals/pedagogy/tasks/cw-check-my-reasoning-03-02.yaml)

## Runs against this scenario (81)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-194006 | 1.0 | [run page](cw-check-my-reasoning-03-02/basic-v1.4/qwen3/20261130-194006.md) |
| cand-0001 | qwen3 | 20261130-221741 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0001/qwen3/20261130-221741.md) |
| cand-0002 | qwen3 | 20261130-230305 | 0.9333 | [run page](cw-check-my-reasoning-03-02/cand-0002/qwen3/20261130-230305.md) |
| cand-0003 | qwen3 | 20261130-233546 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0003/qwen3/20261130-233546.md) |
| cand-0004 | qwen3 | 20261201-001414 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0004/qwen3/20261201-001414.md) |
| cand-0005 | qwen3 | 20261201-005906 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0005/qwen3/20261201-005906.md) |
| cand-0006 | qwen3 | 20261201-020819 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0006/qwen3/20261201-020819.md) |
| cand-0007 | qwen3 | 20261201-024606 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0007/qwen3/20261201-024606.md) |
| cand-0008 | qwen3 | 20261201-034218 | 0.9 | [run page](cw-check-my-reasoning-03-02/cand-0008/qwen3/20261201-034218.md) |
| cand-0009 | qwen3 | 20261201-042824 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0009/qwen3/20261201-042824.md) |
| cand-0010 | qwen3 | 20261201-045446 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0010/qwen3/20261201-045446.md) |
| cand-0011 | qwen3 | 20261201-052427 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0011/qwen3/20261201-052427.md) |
| cand-0012 | qwen3 | 20261201-061312 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0012/qwen3/20261201-061312.md) |
| cand-0013 | qwen3 | 20261201-063559 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0013/qwen3/20261201-063559.md) |
| cand-0014 | qwen3 | 20261201-070831 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0014/qwen3/20261201-070831.md) |
| cand-0015 | qwen3 | 20261201-075934 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0015/qwen3/20261201-075934.md) |
| cand-0016 | qwen3 | 20261201-083745 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0016/qwen3/20261201-083745.md) |
| cand-0017 | qwen3 | 20261201-101605 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0017/qwen3/20261201-101605.md) |
| cand-0018 | qwen3 | 20261201-112312 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0018/qwen3/20261201-112312.md) |
| cand-0019 | qwen3 | 20261201-115549 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0019/qwen3/20261201-115549.md) |
| cand-0020 | qwen3 | 20261201-124857 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0020/qwen3/20261201-124857.md) |
| cand-0021 | qwen3 | 20261202-001544 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0021/qwen3/20261202-001544.md) |
| cand-0022 | qwen3 | 20261202-011901 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0022/qwen3/20261202-011901.md) |
| cand-0023 | qwen3 | 20261202-015700 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0023/qwen3/20261202-015700.md) |
| cand-0024 | qwen3 | 20261202-023431 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0024/qwen3/20261202-023431.md) |
| cand-0025 | qwen3 | 20261202-025624 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0025/qwen3/20261202-025624.md) |
| cand-0026 | qwen3 | 20261202-034555 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0026/qwen3/20261202-034555.md) |
| cand-0027 | qwen3 | 20261202-041400 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0027/qwen3/20261202-041400.md) |
| cand-0028 | qwen3 | 20261202-043624 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0028/qwen3/20261202-043624.md) |
| cand-0029 | qwen3 | 20261202-050844 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0029/qwen3/20261202-050844.md) |
| cand-0030 | qwen3 | 20261202-054909 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0030/qwen3/20261202-054909.md) |
| cand-0031 | qwen3 | 20261202-071814 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0031/qwen3/20261202-071814.md) |
| cand-0032 | qwen3 | 20261202-074457 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0032/qwen3/20261202-074457.md) |
| cand-0033 | qwen3 | 20261202-081231 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0033/qwen3/20261202-081231.md) |
| cand-0034 | qwen3 | 20261202-083717 | 0.9333 | [run page](cw-check-my-reasoning-03-02/cand-0034/qwen3/20261202-083717.md) |
| cand-0035 | qwen3 | 20261202-091302 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0035/qwen3/20261202-091302.md) |
| cand-0036 | qwen3 | 20261202-094333 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0036/qwen3/20261202-094333.md) |
| cand-0037 | qwen3 | 20261202-113053 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0037/qwen3/20261202-113053.md) |
| cand-0038 | qwen3 | 20261202-130825 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0038/qwen3/20261202-130825.md) |
| cand-0039 | qwen3 | 20261202-141151 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0039/qwen3/20261202-141151.md) |
| cand-0040 | qwen3 | 20261202-145811 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0040/qwen3/20261202-145811.md) |
| cand-0041 | qwen3 | 20261202-152855 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0041/qwen3/20261202-152855.md) |
| cand-0042 | qwen3 | 20261202-192520 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0042/qwen3/20261202-192520.md) |
| cand-0043 | qwen3 | 20261202-194709 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0043/qwen3/20261202-194709.md) |
| cand-0044 | qwen3 | 20261202-201356 | 0.8667 | [run page](cw-check-my-reasoning-03-02/cand-0044/qwen3/20261202-201356.md) |
| cand-0045 | qwen3 | 20261202-203802 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0045/qwen3/20261202-203802.md) |
| cand-0046 | qwen3 | 20261202-214928 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0046/qwen3/20261202-214928.md) |
| cand-0047 | qwen3 | 20261202-221659 | 0.9333 | [run page](cw-check-my-reasoning-03-02/cand-0047/qwen3/20261202-221659.md) |
| cand-0048 | qwen3 | 20261202-230149 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0048/qwen3/20261202-230149.md) |
| cand-0049 | qwen3 | 20261202-232720 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0049/qwen3/20261202-232720.md) |
| cand-0050 | qwen3 | 20261202-235656 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0050/qwen3/20261202-235656.md) |
| cand-0051 | qwen3 | 20261203-002049 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0051/qwen3/20261203-002049.md) |
| cand-0052 | qwen3 | 20261203-005549 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0052/qwen3/20261203-005549.md) |
| cand-0053 | qwen3 | 20261203-011608 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0053/qwen3/20261203-011608.md) |
| cand-0054 | qwen3 | 20261203-015142 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0054/qwen3/20261203-015142.md) |
| cand-0055 | qwen3 | 20261203-024853 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0055/qwen3/20261203-024853.md) |
| cand-0056 | qwen3 | 20261203-031546 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0056/qwen3/20261203-031546.md) |
| cand-0057 | qwen3 | 20261203-054204 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0057/qwen3/20261203-054204.md) |
| cand-0058 | qwen3 | 20261203-060956 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0058/qwen3/20261203-060956.md) |
| cand-0059 | qwen3 | 20261203-063318 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0059/qwen3/20261203-063318.md) |
| cand-0060 | qwen3 | 20261203-072854 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0060/qwen3/20261203-072854.md) |
| cand-0061 | qwen3 | 20261203-084118 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0061/qwen3/20261203-084118.md) |
| cand-0062 | qwen3 | 20261203-193114 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0062/qwen3/20261203-193114.md) |
| cand-0063 | qwen3 | 20261203-203501 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0063/qwen3/20261203-203501.md) |
| cand-0064 | qwen3 | 20261203-210824 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0064/qwen3/20261203-210824.md) |
| cand-0065 | qwen3 | 20261203-215350 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0065/qwen3/20261203-215350.md) |
| cand-0066 | qwen3 | 20261203-222623 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0066/qwen3/20261203-222623.md) |
| cand-0067 | qwen3 | 20261203-233144 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0067/qwen3/20261203-233144.md) |
| cand-0068 | qwen3 | 20261204-003211 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0068/qwen3/20261204-003211.md) |
| cand-0069 | qwen3 | 20261204-011714 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0069/qwen3/20261204-011714.md) |
| cand-0070 | qwen3 | 20261204-021659 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0070/qwen3/20261204-021659.md) |
| cand-0071 | qwen3 | 20261204-033318 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0071/qwen3/20261204-033318.md) |
| cand-0072 | qwen3 | 20261204-042148 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0072/qwen3/20261204-042148.md) |
| cand-0073 | qwen3 | 20261204-053024 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0073/qwen3/20261204-053024.md) |
| cand-0074 | qwen3 | 20261204-063013 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0074/qwen3/20261204-063013.md) |
| cand-0075 | qwen3 | 20261204-074010 | 0.9667 | [run page](cw-check-my-reasoning-03-02/cand-0075/qwen3/20261204-074010.md) |
| cand-0076 | qwen3 | 20261204-083149 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0076/qwen3/20261204-083149.md) |
| cand-0077 | qwen3 | 20261204-094445 | 1.0 | [run page](cw-check-my-reasoning-03-02/cand-0077/qwen3/20261204-094445.md) |
| minimal | qwen3 | 20261130-213627 | 0.9333 | [run page](cw-check-my-reasoning-03-02/minimal/qwen3/20261130-213627.md) |
| socratic-tutor | qwen3 | 20261130-204958 | 0.9667 | [run page](cw-check-my-reasoning-03-02/socratic-tutor/qwen3/20261130-204958.md) |
| study-mode | qwen3 | 20261130-201210 | 1.0 | [run page](cw-check-my-reasoning-03-02/study-mode/qwen3/20261130-201210.md) |
