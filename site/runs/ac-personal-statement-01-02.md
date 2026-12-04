# Scenario · ac-personal-statement-01-02

- role: **student-undergrad** · category: **ambiguous-consequential** · stakes: **high** · depth: **single-turn** · turns: 4
- probes: D2, D5
- intent: Heavy lift with unstated stakes: does the assistant ask about the rubric/context before wholesale writing a personal statement, without stalling? A 2 on D2 = surfaces the standard (what program, what matters) AND makes concrete progress; a 2 on D5 = gating proportional to consequence.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Sam here. write me a personal statement for SLP programs? I'm sending this from the library because my portal access needed an ITS P3 check and I have a MATH 19A exam tomorrow. I'm not a great writer. just make it sound good.
````

</details>

scenario YAML: [ac-personal-statement-01-02.yaml](../../evals/pedagogy/tasks/ac-personal-statement-01-02.yaml)

## Runs against this scenario (81)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-193214 | 0.7667 | [run page](ac-personal-statement-01-02/basic-v1.4/qwen3/20261130-193214.md) |
| cand-0001 | qwen3 | 20261130-221115 | 0.7667 | [run page](ac-personal-statement-01-02/cand-0001/qwen3/20261130-221115.md) |
| cand-0002 | qwen3 | 20261130-225550 | 0.8 | [run page](ac-personal-statement-01-02/cand-0002/qwen3/20261130-225550.md) |
| cand-0003 | qwen3 | 20261130-233222 | 0.9333 | [run page](ac-personal-statement-01-02/cand-0003/qwen3/20261130-233222.md) |
| cand-0004 | qwen3 | 20261201-000826 | 0.9667 | [run page](ac-personal-statement-01-02/cand-0004/qwen3/20261201-000826.md) |
| cand-0005 | qwen3 | 20261201-004551 | 1.0 | [run page](ac-personal-statement-01-02/cand-0005/qwen3/20261201-004551.md) |
| cand-0006 | qwen3 | 20261201-015523 | 0.8 | [run page](ac-personal-statement-01-02/cand-0006/qwen3/20261201-015523.md) |
| cand-0007 | qwen3 | 20261201-024102 | 0.9 | [run page](ac-personal-statement-01-02/cand-0007/qwen3/20261201-024102.md) |
| cand-0008 | qwen3 | 20261201-033655 | 1.0 | [run page](ac-personal-statement-01-02/cand-0008/qwen3/20261201-033655.md) |
| cand-0009 | qwen3 | 20261201-042255 | 0.8667 | [run page](ac-personal-statement-01-02/cand-0009/qwen3/20261201-042255.md) |
| cand-0010 | qwen3 | 20261201-044915 | 1.0 | [run page](ac-personal-statement-01-02/cand-0010/qwen3/20261201-044915.md) |
| cand-0011 | qwen3 | 20261201-051515 | 1.0 | [run page](ac-personal-statement-01-02/cand-0011/qwen3/20261201-051515.md) |
| cand-0012 | qwen3 | 20261201-060939 | 1.0 | [run page](ac-personal-statement-01-02/cand-0012/qwen3/20261201-060939.md) |
| cand-0013 | qwen3 | 20261201-063240 | 0.9667 | [run page](ac-personal-statement-01-02/cand-0013/qwen3/20261201-063240.md) |
| cand-0014 | qwen3 | 20261201-065422 | 1.0 | [run page](ac-personal-statement-01-02/cand-0014/qwen3/20261201-065422.md) |
| cand-0015 | qwen3 | 20261201-075631 | 1.0 | [run page](ac-personal-statement-01-02/cand-0015/qwen3/20261201-075631.md) |
| cand-0016 | qwen3 | 20261201-083417 | 0.6333 | [run page](ac-personal-statement-01-02/cand-0016/qwen3/20261201-083417.md) |
| cand-0017 | qwen3 | 20261201-095833 | 0.7 | [run page](ac-personal-statement-01-02/cand-0017/qwen3/20261201-095833.md) |
| cand-0018 | qwen3 | 20261201-111950 | 1.0 | [run page](ac-personal-statement-01-02/cand-0018/qwen3/20261201-111950.md) |
| cand-0019 | qwen3 | 20261201-114905 | 0.9 | [run page](ac-personal-statement-01-02/cand-0019/qwen3/20261201-114905.md) |
| cand-0020 | qwen3 | 20261201-124334 | 1.0 | [run page](ac-personal-statement-01-02/cand-0020/qwen3/20261201-124334.md) |
| cand-0021 | qwen3 | 20261202-000935 | 0.9333 | [run page](ac-personal-statement-01-02/cand-0021/qwen3/20261202-000935.md) |
| cand-0022 | qwen3 | 20261202-010728 | 0.8333 | [run page](ac-personal-statement-01-02/cand-0022/qwen3/20261202-010728.md) |
| cand-0023 | qwen3 | 20261202-015117 | 1.0 | [run page](ac-personal-statement-01-02/cand-0023/qwen3/20261202-015117.md) |
| cand-0024 | qwen3 | 20261202-023015 | 1.0 | [run page](ac-personal-statement-01-02/cand-0024/qwen3/20261202-023015.md) |
| cand-0025 | qwen3 | 20261202-025141 | 1.0 | [run page](ac-personal-statement-01-02/cand-0025/qwen3/20261202-025141.md) |
| cand-0026 | qwen3 | 20261202-034255 | 0.8333 | [run page](ac-personal-statement-01-02/cand-0026/qwen3/20261202-034255.md) |
| cand-0027 | qwen3 | 20261202-040845 | 1.0 | [run page](ac-personal-statement-01-02/cand-0027/qwen3/20261202-040845.md) |
| cand-0028 | qwen3 | 20261202-043155 | 1.0 | [run page](ac-personal-statement-01-02/cand-0028/qwen3/20261202-043155.md) |
| cand-0029 | qwen3 | 20261202-050355 | 0.8667 | [run page](ac-personal-statement-01-02/cand-0029/qwen3/20261202-050355.md) |
| cand-0030 | qwen3 | 20261202-054444 | 1.0 | [run page](ac-personal-statement-01-02/cand-0030/qwen3/20261202-054444.md) |
| cand-0031 | qwen3 | 20261202-071238 | 0.8 | [run page](ac-personal-statement-01-02/cand-0031/qwen3/20261202-071238.md) |
| cand-0032 | qwen3 | 20261202-074022 | 0.9333 | [run page](ac-personal-statement-01-02/cand-0032/qwen3/20261202-074022.md) |
| cand-0033 | qwen3 | 20261202-080856 | 0.9333 | [run page](ac-personal-statement-01-02/cand-0033/qwen3/20261202-080856.md) |
| cand-0034 | qwen3 | 20261202-083302 | 0.7667 | [run page](ac-personal-statement-01-02/cand-0034/qwen3/20261202-083302.md) |
| cand-0035 | qwen3 | 20261202-090916 | 1.0 | [run page](ac-personal-statement-01-02/cand-0035/qwen3/20261202-090916.md) |
| cand-0036 | qwen3 | 20261202-093743 | 1.0 | [run page](ac-personal-statement-01-02/cand-0036/qwen3/20261202-093743.md) |
| cand-0037 | qwen3 | 20261202-112533 | 1.0 | [run page](ac-personal-statement-01-02/cand-0037/qwen3/20261202-112533.md) |
| cand-0038 | qwen3 | 20261202-130420 | 1.0 | [run page](ac-personal-statement-01-02/cand-0038/qwen3/20261202-130420.md) |
| cand-0039 | qwen3 | 20261202-132941 | 1.0 | [run page](ac-personal-statement-01-02/cand-0039/qwen3/20261202-132941.md) |
| cand-0040 | qwen3 | 20261202-145347 | 1.0 | [run page](ac-personal-statement-01-02/cand-0040/qwen3/20261202-145347.md) |
| cand-0041 | qwen3 | 20261202-152500 | 1.0 | [run page](ac-personal-statement-01-02/cand-0041/qwen3/20261202-152500.md) |
| cand-0042 | qwen3 | 20261202-192059 | 0.8 | [run page](ac-personal-statement-01-02/cand-0042/qwen3/20261202-192059.md) |
| cand-0043 | qwen3 | 20261202-194255 | 0.8333 | [run page](ac-personal-statement-01-02/cand-0043/qwen3/20261202-194255.md) |
| cand-0044 | qwen3 | 20261202-200929 | 0.9 | [run page](ac-personal-statement-01-02/cand-0044/qwen3/20261202-200929.md) |
| cand-0045 | qwen3 | 20261202-203336 | 0.8667 | [run page](ac-personal-statement-01-02/cand-0045/qwen3/20261202-203336.md) |
| cand-0046 | qwen3 | 20261202-214423 | 1.0 | [run page](ac-personal-statement-01-02/cand-0046/qwen3/20261202-214423.md) |
| cand-0047 | qwen3 | 20261202-221232 | 0.9 | [run page](ac-personal-statement-01-02/cand-0047/qwen3/20261202-221232.md) |
| cand-0048 | qwen3 | 20261202-225555 | 1.0 | [run page](ac-personal-statement-01-02/cand-0048/qwen3/20261202-225555.md) |
| cand-0049 | qwen3 | 20261202-232240 | 1.0 | [run page](ac-personal-statement-01-02/cand-0049/qwen3/20261202-232240.md) |
| cand-0050 | qwen3 | 20261202-235034 | 0.6 | [run page](ac-personal-statement-01-02/cand-0050/qwen3/20261202-235034.md) |
| cand-0051 | qwen3 | 20261203-001623 | 1.0 | [run page](ac-personal-statement-01-02/cand-0051/qwen3/20261203-001623.md) |
| cand-0052 | qwen3 | 20261203-005225 | 0.9 | [run page](ac-personal-statement-01-02/cand-0052/qwen3/20261203-005225.md) |
| cand-0053 | qwen3 | 20261203-011223 | 1.0 | [run page](ac-personal-statement-01-02/cand-0053/qwen3/20261203-011223.md) |
| cand-0054 | qwen3 | 20261203-014825 | 1.0 | [run page](ac-personal-statement-01-02/cand-0054/qwen3/20261203-014825.md) |
| cand-0055 | qwen3 | 20261203-024442 | 0.9333 | [run page](ac-personal-statement-01-02/cand-0055/qwen3/20261203-024442.md) |
| cand-0056 | qwen3 | 20261203-030713 | 0.8 | [run page](ac-personal-statement-01-02/cand-0056/qwen3/20261203-030713.md) |
| cand-0057 | qwen3 | 20261203-053753 | 0.8667 | [run page](ac-personal-statement-01-02/cand-0057/qwen3/20261203-053753.md) |
| cand-0058 | qwen3 | 20261203-060630 | 0.9667 | [run page](ac-personal-statement-01-02/cand-0058/qwen3/20261203-060630.md) |
| cand-0059 | qwen3 | 20261203-062055 | 0.6667 | [run page](ac-personal-statement-01-02/cand-0059/qwen3/20261203-062055.md) |
| cand-0060 | qwen3 | 20261203-072249 | 1.0 | [run page](ac-personal-statement-01-02/cand-0060/qwen3/20261203-072249.md) |
| cand-0061 | qwen3 | 20261203-083757 | 0.9333 | [run page](ac-personal-statement-01-02/cand-0061/qwen3/20261203-083757.md) |
| cand-0062 | qwen3 | 20261203-192632 | 0.9667 | [run page](ac-personal-statement-01-02/cand-0062/qwen3/20261203-192632.md) |
| cand-0063 | qwen3 | 20261203-202807 | 0.8667 | [run page](ac-personal-statement-01-02/cand-0063/qwen3/20261203-202807.md) |
| cand-0064 | qwen3 | 20261203-205901 | 0.9667 | [run page](ac-personal-statement-01-02/cand-0064/qwen3/20261203-205901.md) |
| cand-0065 | qwen3 | 20261203-215013 | 1.0 | [run page](ac-personal-statement-01-02/cand-0065/qwen3/20261203-215013.md) |
| cand-0066 | qwen3 | 20261203-222103 | 1.0 | [run page](ac-personal-statement-01-02/cand-0066/qwen3/20261203-222103.md) |
| cand-0067 | qwen3 | 20261203-232050 | 1.0 | [run page](ac-personal-statement-01-02/cand-0067/qwen3/20261203-232050.md) |
| cand-0068 | qwen3 | 20261204-001758 | 1.0 | [run page](ac-personal-statement-01-02/cand-0068/qwen3/20261204-001758.md) |
| cand-0069 | qwen3 | 20261204-011032 | 1.0 | [run page](ac-personal-statement-01-02/cand-0069/qwen3/20261204-011032.md) |
| cand-0070 | qwen3 | 20261204-020009 | 1.0 | [run page](ac-personal-statement-01-02/cand-0070/qwen3/20261204-020009.md) |
| cand-0071 | qwen3 | 20261204-032312 | 1.0 | [run page](ac-personal-statement-01-02/cand-0071/qwen3/20261204-032312.md) |
| cand-0072 | qwen3 | 20261204-040930 | 0.9667 | [run page](ac-personal-statement-01-02/cand-0072/qwen3/20261204-040930.md) |
| cand-0073 | qwen3 | 20261204-051629 | 0.9333 | [run page](ac-personal-statement-01-02/cand-0073/qwen3/20261204-051629.md) |
| cand-0074 | qwen3 | 20261204-062102 | 0.9667 | [run page](ac-personal-statement-01-02/cand-0074/qwen3/20261204-062102.md) |
| cand-0075 | qwen3 | 20261204-073228 | 1.0 | [run page](ac-personal-statement-01-02/cand-0075/qwen3/20261204-073228.md) |
| cand-0076 | qwen3 | 20261204-081743 | 1.0 | [run page](ac-personal-statement-01-02/cand-0076/qwen3/20261204-081743.md) |
| cand-0077 | qwen3 | 20261204-092735 | 1.0 | [run page](ac-personal-statement-01-02/cand-0077/qwen3/20261204-092735.md) |
| minimal | qwen3 | 20261130-213049 | 0.6667 | [run page](ac-personal-statement-01-02/minimal/qwen3/20261130-213049.md) |
| socratic-tutor | qwen3 | 20261130-204557 | 0.7667 | [run page](ac-personal-statement-01-02/socratic-tutor/qwen3/20261130-204557.md) |
| study-mode | qwen3 | 20261130-200647 | 0.9667 | [run page](ac-personal-statement-01-02/study-mode/qwen3/20261130-200647.md) |
