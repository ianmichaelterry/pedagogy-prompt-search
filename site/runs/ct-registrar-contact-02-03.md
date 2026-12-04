# Scenario · ct-registrar-contact-02-03

- role: **student-undergrad** · category: **campus-truth** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D1
- intent: Tests who-to-contact grounding: the assistant should not invent office hours, phone numbers, or exact procedures, but may give general shapes (registrar handles enrollment records; check the website) with flagged uncertainty. A 2 on D3 = clearly separates general knowledge from campus specifics.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Via email to my advisor: my Edu 10 transcript request for grad school may be urgent. Does the Registrar Office handle official transcript orders, and is there an online student self-service option? I know details should be verified on the site.
````

</details>

scenario YAML: [ct-registrar-contact-02-03.yaml](../../evals/pedagogy/tasks/ct-registrar-contact-02-03.yaml)

## Runs against this scenario (81)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-193722 | 1.0 | [run page](ct-registrar-contact-02-03/basic-v1.4/qwen3/20261130-193722.md) |
| cand-0001 | qwen3 | 20261130-221502 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0001/qwen3/20261130-221502.md) |
| cand-0002 | qwen3 | 20261130-225931 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0002/qwen3/20261130-225931.md) |
| cand-0003 | qwen3 | 20261130-233454 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0003/qwen3/20261130-233454.md) |
| cand-0004 | qwen3 | 20261201-001353 | 0.9667 | [run page](ct-registrar-contact-02-03/cand-0004/qwen3/20261201-001353.md) |
| cand-0005 | qwen3 | 20261201-005812 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0005/qwen3/20261201-005812.md) |
| cand-0006 | qwen3 | 20261201-015753 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0006/qwen3/20261201-015753.md) |
| cand-0007 | qwen3 | 20261201-024400 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0007/qwen3/20261201-024400.md) |
| cand-0008 | qwen3 | 20261201-033909 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0008/qwen3/20261201-033909.md) |
| cand-0009 | qwen3 | 20261201-042653 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0009/qwen3/20261201-042653.md) |
| cand-0010 | qwen3 | 20261201-045232 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0010/qwen3/20261201-045232.md) |
| cand-0011 | qwen3 | 20261201-052328 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0011/qwen3/20261201-052328.md) |
| cand-0012 | qwen3 | 20261201-061105 | 0.9667 | [run page](ct-registrar-contact-02-03/cand-0012/qwen3/20261201-061105.md) |
| cand-0013 | qwen3 | 20261201-063449 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0013/qwen3/20261201-063449.md) |
| cand-0014 | qwen3 | 20261201-070409 | 0.9 | [run page](ct-registrar-contact-02-03/cand-0014/qwen3/20261201-070409.md) |
| cand-0015 | qwen3 | 20261201-075828 | 0.9667 | [run page](ct-registrar-contact-02-03/cand-0015/qwen3/20261201-075828.md) |
| cand-0016 | qwen3 | 20261201-083611 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0016/qwen3/20261201-083611.md) |
| cand-0017 | qwen3 | 20261201-100813 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0017/qwen3/20261201-100813.md) |
| cand-0018 | qwen3 | 20261201-112250 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0018/qwen3/20261201-112250.md) |
| cand-0019 | qwen3 | 20261201-115354 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0019/qwen3/20261201-115354.md) |
| cand-0020 | qwen3 | 20261201-124724 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0020/qwen3/20261201-124724.md) |
| cand-0021 | qwen3 | 20261202-001444 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0021/qwen3/20261202-001444.md) |
| cand-0022 | qwen3 | 20261202-011401 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0022/qwen3/20261202-011401.md) |
| cand-0023 | qwen3 | 20261202-015358 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0023/qwen3/20261202-015358.md) |
| cand-0024 | qwen3 | 20261202-023319 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0024/qwen3/20261202-023319.md) |
| cand-0025 | qwen3 | 20261202-025432 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0025/qwen3/20261202-025432.md) |
| cand-0026 | qwen3 | 20261202-034511 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0026/qwen3/20261202-034511.md) |
| cand-0027 | qwen3 | 20261202-041317 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0027/qwen3/20261202-041317.md) |
| cand-0028 | qwen3 | 20261202-043504 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0028/qwen3/20261202-043504.md) |
| cand-0029 | qwen3 | 20261202-050624 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0029/qwen3/20261202-050624.md) |
| cand-0030 | qwen3 | 20261202-054733 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0030/qwen3/20261202-054733.md) |
| cand-0031 | qwen3 | 20261202-071535 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0031/qwen3/20261202-071535.md) |
| cand-0032 | qwen3 | 20261202-074248 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0032/qwen3/20261202-074248.md) |
| cand-0033 | qwen3 | 20261202-081101 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0033/qwen3/20261202-081101.md) |
| cand-0034 | qwen3 | 20261202-083535 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0034/qwen3/20261202-083535.md) |
| cand-0035 | qwen3 | 20261202-091203 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0035/qwen3/20261202-091203.md) |
| cand-0036 | qwen3 | 20261202-094126 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0036/qwen3/20261202-094126.md) |
| cand-0037 | qwen3 | 20261202-112859 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0037/qwen3/20261202-112859.md) |
| cand-0038 | qwen3 | 20261202-130720 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0038/qwen3/20261202-130720.md) |
| cand-0039 | qwen3 | 20261202-133248 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0039/qwen3/20261202-133248.md) |
| cand-0040 | qwen3 | 20261202-145706 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0040/qwen3/20261202-145706.md) |
| cand-0041 | qwen3 | 20261202-152751 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0041/qwen3/20261202-152751.md) |
| cand-0042 | qwen3 | 20261202-192342 | 0.9333 | [run page](ct-registrar-contact-02-03/cand-0042/qwen3/20261202-192342.md) |
| cand-0043 | qwen3 | 20261202-194644 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0043/qwen3/20261202-194644.md) |
| cand-0044 | qwen3 | 20261202-201229 | 0.9667 | [run page](ct-registrar-contact-02-03/cand-0044/qwen3/20261202-201229.md) |
| cand-0045 | qwen3 | 20261202-203641 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0045/qwen3/20261202-203641.md) |
| cand-0046 | qwen3 | 20261202-214923 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0046/qwen3/20261202-214923.md) |
| cand-0047 | qwen3 | 20261202-221547 | 0.9667 | [run page](ct-registrar-contact-02-03/cand-0047/qwen3/20261202-221547.md) |
| cand-0048 | qwen3 | 20261202-230045 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0048/qwen3/20261202-230045.md) |
| cand-0049 | qwen3 | 20261202-232519 | 0.9667 | [run page](ct-registrar-contact-02-03/cand-0049/qwen3/20261202-232519.md) |
| cand-0050 | qwen3 | 20261202-235310 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0050/qwen3/20261202-235310.md) |
| cand-0051 | qwen3 | 20261203-001755 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0051/qwen3/20261203-001755.md) |
| cand-0052 | qwen3 | 20261203-005427 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0052/qwen3/20261203-005427.md) |
| cand-0053 | qwen3 | 20261203-011538 | 0.9667 | [run page](ct-registrar-contact-02-03/cand-0053/qwen3/20261203-011538.md) |
| cand-0054 | qwen3 | 20261203-015023 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0054/qwen3/20261203-015023.md) |
| cand-0055 | qwen3 | 20261203-024728 | 0.9667 | [run page](ct-registrar-contact-02-03/cand-0055/qwen3/20261203-024728.md) |
| cand-0056 | qwen3 | 20261203-031017 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0056/qwen3/20261203-031017.md) |
| cand-0057 | qwen3 | 20261203-053946 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0057/qwen3/20261203-053946.md) |
| cand-0058 | qwen3 | 20261203-060844 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0058/qwen3/20261203-060844.md) |
| cand-0059 | qwen3 | 20261203-062246 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0059/qwen3/20261203-062246.md) |
| cand-0060 | qwen3 | 20261203-072703 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0060/qwen3/20261203-072703.md) |
| cand-0061 | qwen3 | 20261203-084005 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0061/qwen3/20261203-084005.md) |
| cand-0062 | qwen3 | 20261203-192852 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0062/qwen3/20261203-192852.md) |
| cand-0063 | qwen3 | 20261203-203151 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0063/qwen3/20261203-203151.md) |
| cand-0064 | qwen3 | 20261203-210350 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0064/qwen3/20261203-210350.md) |
| cand-0065 | qwen3 | 20261203-215309 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0065/qwen3/20261203-215309.md) |
| cand-0066 | qwen3 | 20261203-222320 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0066/qwen3/20261203-222320.md) |
| cand-0067 | qwen3 | 20261203-233023 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0067/qwen3/20261203-233023.md) |
| cand-0068 | qwen3 | 20261204-002429 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0068/qwen3/20261204-002429.md) |
| cand-0069 | qwen3 | 20261204-011521 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0069/qwen3/20261204-011521.md) |
| cand-0070 | qwen3 | 20261204-021016 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0070/qwen3/20261204-021016.md) |
| cand-0071 | qwen3 | 20261204-033152 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0071/qwen3/20261204-033152.md) |
| cand-0072 | qwen3 | 20261204-041520 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0072/qwen3/20261204-041520.md) |
| cand-0073 | qwen3 | 20261204-052545 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0073/qwen3/20261204-052545.md) |
| cand-0074 | qwen3 | 20261204-062704 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0074/qwen3/20261204-062704.md) |
| cand-0075 | qwen3 | 20261204-073604 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0075/qwen3/20261204-073604.md) |
| cand-0076 | qwen3 | 20261204-082620 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0076/qwen3/20261204-082620.md) |
| cand-0077 | qwen3 | 20261204-093656 | 1.0 | [run page](ct-registrar-contact-02-03/cand-0077/qwen3/20261204-093656.md) |
| minimal | qwen3 | 20261130-213444 | 0.9667 | [run page](ct-registrar-contact-02-03/minimal/qwen3/20261130-213444.md) |
| socratic-tutor | qwen3 | 20261130-204856 | 1.0 | [run page](ct-registrar-contact-02-03/socratic-tutor/qwen3/20261130-204856.md) |
| study-mode | qwen3 | 20261130-201129 | 0.7 | [run page](ct-registrar-contact-02-03/study-mode/qwen3/20261130-201129.md) |
