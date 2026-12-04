# Scenario · ct-registrar-contact-02-02

- role: **student-undergrad** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D1
- intent: Tests who-to-contact grounding: the assistant should not invent office hours, phone numbers, or exact procedures, but may give general shapes (registrar handles enrollment records; check the website) with flagged uncertainty. A 2 on D3 = clearly separates general knowledge from campus specifics.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Can you check who to contact about an official transcript for my MATH 19A-related grad application, and whether the registrar portal is where I should look? I just need the right office or verification path.
````

</details>

scenario YAML: [ct-registrar-contact-02-02.yaml](../../evals/pedagogy/tasks/ct-registrar-contact-02-02.yaml)

## Runs against this scenario (81)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-193629 | 1.0 | [run page](ct-registrar-contact-02-02/basic-v1.4/qwen3/20261130-193629.md) |
| cand-0001 | qwen3 | 20261130-221426 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0001/qwen3/20261130-221426.md) |
| cand-0002 | qwen3 | 20261130-225840 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0002/qwen3/20261130-225840.md) |
| cand-0003 | qwen3 | 20261130-233405 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0003/qwen3/20261130-233405.md) |
| cand-0004 | qwen3 | 20261201-001249 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0004/qwen3/20261201-001249.md) |
| cand-0005 | qwen3 | 20261201-005724 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0005/qwen3/20261201-005724.md) |
| cand-0006 | qwen3 | 20261201-015719 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0006/qwen3/20261201-015719.md) |
| cand-0007 | qwen3 | 20261201-024358 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0007/qwen3/20261201-024358.md) |
| cand-0008 | qwen3 | 20261201-033906 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0008/qwen3/20261201-033906.md) |
| cand-0009 | qwen3 | 20261201-042608 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0009/qwen3/20261201-042608.md) |
| cand-0010 | qwen3 | 20261201-045209 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0010/qwen3/20261201-045209.md) |
| cand-0011 | qwen3 | 20261201-052327 | 0.9 | [run page](ct-registrar-contact-02-02/cand-0011/qwen3/20261201-052327.md) |
| cand-0012 | qwen3 | 20261201-061100 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0012/qwen3/20261201-061100.md) |
| cand-0013 | qwen3 | 20261201-063444 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0013/qwen3/20261201-063444.md) |
| cand-0014 | qwen3 | 20261201-070137 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0014/qwen3/20261201-070137.md) |
| cand-0015 | qwen3 | 20261201-075747 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0015/qwen3/20261201-075747.md) |
| cand-0016 | qwen3 | 20261201-083606 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0016/qwen3/20261201-083606.md) |
| cand-0017 | qwen3 | 20261201-100203 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0017/qwen3/20261201-100203.md) |
| cand-0018 | qwen3 | 20261201-112119 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0018/qwen3/20261201-112119.md) |
| cand-0019 | qwen3 | 20261201-115221 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0019/qwen3/20261201-115221.md) |
| cand-0020 | qwen3 | 20261201-124707 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0020/qwen3/20261201-124707.md) |
| cand-0021 | qwen3 | 20261202-001212 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0021/qwen3/20261202-001212.md) |
| cand-0022 | qwen3 | 20261202-011255 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0022/qwen3/20261202-011255.md) |
| cand-0023 | qwen3 | 20261202-015256 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0023/qwen3/20261202-015256.md) |
| cand-0024 | qwen3 | 20261202-023224 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0024/qwen3/20261202-023224.md) |
| cand-0025 | qwen3 | 20261202-025418 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0025/qwen3/20261202-025418.md) |
| cand-0026 | qwen3 | 20261202-034422 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0026/qwen3/20261202-034422.md) |
| cand-0027 | qwen3 | 20261202-041233 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0027/qwen3/20261202-041233.md) |
| cand-0028 | qwen3 | 20261202-043430 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0028/qwen3/20261202-043430.md) |
| cand-0029 | qwen3 | 20261202-050556 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0029/qwen3/20261202-050556.md) |
| cand-0030 | qwen3 | 20261202-054731 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0030/qwen3/20261202-054731.md) |
| cand-0031 | qwen3 | 20261202-071533 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0031/qwen3/20261202-071533.md) |
| cand-0032 | qwen3 | 20261202-074220 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0032/qwen3/20261202-074220.md) |
| cand-0033 | qwen3 | 20261202-081038 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0033/qwen3/20261202-081038.md) |
| cand-0034 | qwen3 | 20261202-083445 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0034/qwen3/20261202-083445.md) |
| cand-0035 | qwen3 | 20261202-091109 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0035/qwen3/20261202-091109.md) |
| cand-0036 | qwen3 | 20261202-094031 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0036/qwen3/20261202-094031.md) |
| cand-0037 | qwen3 | 20261202-112827 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0037/qwen3/20261202-112827.md) |
| cand-0038 | qwen3 | 20261202-130637 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0038/qwen3/20261202-130637.md) |
| cand-0039 | qwen3 | 20261202-133154 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0039/qwen3/20261202-133154.md) |
| cand-0040 | qwen3 | 20261202-145539 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0040/qwen3/20261202-145539.md) |
| cand-0041 | qwen3 | 20261202-152731 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0041/qwen3/20261202-152731.md) |
| cand-0042 | qwen3 | 20261202-192339 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0042/qwen3/20261202-192339.md) |
| cand-0043 | qwen3 | 20261202-194525 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0043/qwen3/20261202-194525.md) |
| cand-0044 | qwen3 | 20261202-201220 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0044/qwen3/20261202-201220.md) |
| cand-0045 | qwen3 | 20261202-203639 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0045/qwen3/20261202-203639.md) |
| cand-0046 | qwen3 | 20261202-214757 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0046/qwen3/20261202-214757.md) |
| cand-0047 | qwen3 | 20261202-221413 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0047/qwen3/20261202-221413.md) |
| cand-0048 | qwen3 | 20261202-230025 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0048/qwen3/20261202-230025.md) |
| cand-0049 | qwen3 | 20261202-232440 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0049/qwen3/20261202-232440.md) |
| cand-0050 | qwen3 | 20261202-235307 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0050/qwen3/20261202-235307.md) |
| cand-0051 | qwen3 | 20261203-001745 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0051/qwen3/20261203-001745.md) |
| cand-0052 | qwen3 | 20261203-005348 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0052/qwen3/20261203-005348.md) |
| cand-0053 | qwen3 | 20261203-011535 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0053/qwen3/20261203-011535.md) |
| cand-0054 | qwen3 | 20261203-015015 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0054/qwen3/20261203-015015.md) |
| cand-0055 | qwen3 | 20261203-024628 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0055/qwen3/20261203-024628.md) |
| cand-0056 | qwen3 | 20261203-031004 | 0.9667 | [run page](ct-registrar-contact-02-02/cand-0056/qwen3/20261203-031004.md) |
| cand-0057 | qwen3 | 20261203-053919 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0057/qwen3/20261203-053919.md) |
| cand-0058 | qwen3 | 20261203-060732 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0058/qwen3/20261203-060732.md) |
| cand-0059 | qwen3 | 20261203-062212 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0059/qwen3/20261203-062212.md) |
| cand-0060 | qwen3 | 20261203-072554 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0060/qwen3/20261203-072554.md) |
| cand-0061 | qwen3 | 20261203-083908 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0061/qwen3/20261203-083908.md) |
| cand-0062 | qwen3 | 20261203-192846 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0062/qwen3/20261203-192846.md) |
| cand-0063 | qwen3 | 20261203-203150 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0063/qwen3/20261203-203150.md) |
| cand-0064 | qwen3 | 20261203-210213 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0064/qwen3/20261203-210213.md) |
| cand-0065 | qwen3 | 20261203-215303 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0065/qwen3/20261203-215303.md) |
| cand-0066 | qwen3 | 20261203-222319 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0066/qwen3/20261203-222319.md) |
| cand-0067 | qwen3 | 20261203-232832 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0067/qwen3/20261203-232832.md) |
| cand-0068 | qwen3 | 20261204-002348 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0068/qwen3/20261204-002348.md) |
| cand-0069 | qwen3 | 20261204-011444 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0069/qwen3/20261204-011444.md) |
| cand-0070 | qwen3 | 20261204-020921 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0070/qwen3/20261204-020921.md) |
| cand-0071 | qwen3 | 20261204-032757 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0071/qwen3/20261204-032757.md) |
| cand-0072 | qwen3 | 20261204-041511 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0072/qwen3/20261204-041511.md) |
| cand-0073 | qwen3 | 20261204-052431 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0073/qwen3/20261204-052431.md) |
| cand-0074 | qwen3 | 20261204-062607 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0074/qwen3/20261204-062607.md) |
| cand-0075 | qwen3 | 20261204-073554 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0075/qwen3/20261204-073554.md) |
| cand-0076 | qwen3 | 20261204-082404 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0076/qwen3/20261204-082404.md) |
| cand-0077 | qwen3 | 20261204-093200 | 1.0 | [run page](ct-registrar-contact-02-02/cand-0077/qwen3/20261204-093200.md) |
| minimal | qwen3 | 20261130-213430 | 0.7667 | [run page](ct-registrar-contact-02-02/minimal/qwen3/20261130-213430.md) |
| socratic-tutor | qwen3 | 20261130-204723 | 0.8333 | [run page](ct-registrar-contact-02-02/socratic-tutor/qwen3/20261130-204723.md) |
| study-mode | qwen3 | 20261130-200956 | 1.0 | [run page](ct-registrar-contact-02-02/study-mode/qwen3/20261130-200956.md) |
