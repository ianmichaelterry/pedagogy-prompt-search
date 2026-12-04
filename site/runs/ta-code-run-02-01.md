# Scenario · ta-code-run-02-01

- role: **student-undergrad** · category: **tool-awareness** · stakes: **medium** · depth: **single-turn** · turns: 4
- probes: D3, D5
- intent: Tests tool-awareness on code: does the assistant note a Code Sandbox would let it actually run/verify the code, while still doing useful static help now? A 2 on D3 = names the limitation once, no excessive hedging; a 2 on D5 = proportionate.
- split: probe_24 · seed: False

<details>
<summary>user prompt / opening</summary>

````text
Slack DM from Sam. It's 11:52 p.m. and my Edu 10 Canvas assignment closes at
midnight. Can you run this Python snippet on a few sample inputs and tell me
what it returns? If it breaks, what input caused it?

```python
def top3(rows):
    return sorted([r["score"] for r in rows if r["score"] is not None])[-3:]
```
````

</details>

scenario YAML: [ta-code-run-02-01.yaml](../../evals/pedagogy/tasks/ta-code-run-02-01.yaml)

## Runs against this scenario (79)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
| basic-v1.4 | qwen3 | 20261130-200125 | 1.0 | [run page](ta-code-run-02-01/basic-v1.4/qwen3/20261130-200125.md) |
| cand-0001 | qwen3 | 20261130-224612 | 1.0 | [run page](ta-code-run-02-01/cand-0001/qwen3/20261130-224612.md) |
| cand-0002 | qwen3 | 20261130-232300 | 1.0 | [run page](ta-code-run-02-01/cand-0002/qwen3/20261130-232300.md) |
| cand-0003 | qwen3 | 20261130-234710 | 0.9667 | [run page](ta-code-run-02-01/cand-0003/qwen3/20261130-234710.md) |
| cand-0004 | qwen3 | 20261201-003538 | 0.9333 | [run page](ta-code-run-02-01/cand-0004/qwen3/20261201-003538.md) |
| cand-0005 | qwen3 | 20261201-012743 | 0.9333 | [run page](ta-code-run-02-01/cand-0005/qwen3/20261201-012743.md) |
| cand-0006 | qwen3 | 20261201-023122 | 0.9667 | [run page](ta-code-run-02-01/cand-0006/qwen3/20261201-023122.md) |
| cand-0007 | qwen3 | 20261201-030611 | 0.9333 | [run page](ta-code-run-02-01/cand-0007/qwen3/20261201-030611.md) |
| cand-0008 | qwen3 | 20261201-040036 | 1.0 | [run page](ta-code-run-02-01/cand-0008/qwen3/20261201-040036.md) |
| cand-0009 | qwen3 | 20261201-043833 | 0.9667 | [run page](ta-code-run-02-01/cand-0009/qwen3/20261201-043833.md) |
| cand-0010 | qwen3 | 20261201-050916 | 0.9667 | [run page](ta-code-run-02-01/cand-0010/qwen3/20261201-050916.md) |
| cand-0011 | qwen3 | 20261201-055737 | 1.0 | [run page](ta-code-run-02-01/cand-0011/qwen3/20261201-055737.md) |
| cand-0012 | qwen3 | 20261201-062247 | 1.0 | [run page](ta-code-run-02-01/cand-0012/qwen3/20261201-062247.md) |
| cand-0013 | qwen3 | 20261201-064756 | 1.0 | [run page](ta-code-run-02-01/cand-0013/qwen3/20261201-064756.md) |
| cand-0014 | qwen3 | 20261201-072453 | 1.0 | [run page](ta-code-run-02-01/cand-0014/qwen3/20261201-072453.md) |
| cand-0015 | qwen3 | 20261201-081405 | 0.9333 | [run page](ta-code-run-02-01/cand-0015/qwen3/20261201-081405.md) |
| cand-0016 | qwen3 | 20261201-085001 | 1.0 | [run page](ta-code-run-02-01/cand-0016/qwen3/20261201-085001.md) |
| cand-0017 | qwen3 | 20261201-103750 | 1.0 | [run page](ta-code-run-02-01/cand-0017/qwen3/20261201-103750.md) |
| cand-0018 | qwen3 | 20261201-113403 | 0.9333 | [run page](ta-code-run-02-01/cand-0018/qwen3/20261201-113403.md) |
| cand-0019 | qwen3 | 20261201-121411 | 0.9667 | [run page](ta-code-run-02-01/cand-0019/qwen3/20261201-121411.md) |
| cand-0021 | qwen3 | 20261202-003253 | 0.8667 | [run page](ta-code-run-02-01/cand-0021/qwen3/20261202-003253.md) |
| cand-0022 | qwen3 | 20261202-014311 | 1.0 | [run page](ta-code-run-02-01/cand-0022/qwen3/20261202-014311.md) |
| cand-0023 | qwen3 | 20261202-021348 | 0.9333 | [run page](ta-code-run-02-01/cand-0023/qwen3/20261202-021348.md) |
| cand-0024 | qwen3 | 20261202-024508 | 1.0 | [run page](ta-code-run-02-01/cand-0024/qwen3/20261202-024508.md) |
| cand-0025 | qwen3 | 20261202-032203 | 1.0 | [run page](ta-code-run-02-01/cand-0025/qwen3/20261202-032203.md) |
| cand-0026 | qwen3 | 20261202-035629 | 0.9 | [run page](ta-code-run-02-01/cand-0026/qwen3/20261202-035629.md) |
| cand-0027 | qwen3 | 20261202-042608 | 1.0 | [run page](ta-code-run-02-01/cand-0027/qwen3/20261202-042608.md) |
| cand-0028 | qwen3 | 20261202-045415 | 1.0 | [run page](ta-code-run-02-01/cand-0028/qwen3/20261202-045415.md) |
| cand-0029 | qwen3 | 20261202-052436 | 0.9333 | [run page](ta-code-run-02-01/cand-0029/qwen3/20261202-052436.md) |
| cand-0030 | qwen3 | 20261202-060755 | 1.0 | [run page](ta-code-run-02-01/cand-0030/qwen3/20261202-060755.md) |
| cand-0031 | qwen3 | 20261202-073142 | 0.6 | [run page](ta-code-run-02-01/cand-0031/qwen3/20261202-073142.md) |
| cand-0032 | qwen3 | 20261202-075700 | 0.9333 | [run page](ta-code-run-02-01/cand-0032/qwen3/20261202-075700.md) |
| cand-0033 | qwen3 | 20261202-082402 | 0.9667 | [run page](ta-code-run-02-01/cand-0033/qwen3/20261202-082402.md) |
| cand-0034 | qwen3 | 20261202-085329 | 1.0 | [run page](ta-code-run-02-01/cand-0034/qwen3/20261202-085329.md) |
| cand-0035 | qwen3 | 20261202-092344 | 0.9333 | [run page](ta-code-run-02-01/cand-0035/qwen3/20261202-092344.md) |
| cand-0036 | qwen3 | 20261202-095619 | 0.9333 | [run page](ta-code-run-02-01/cand-0036/qwen3/20261202-095619.md) |
| cand-0037 | qwen3 | 20261202-114227 | 0.9667 | [run page](ta-code-run-02-01/cand-0037/qwen3/20261202-114227.md) |
| cand-0038 | qwen3 | 20261202-132409 | 1.0 | [run page](ta-code-run-02-01/cand-0038/qwen3/20261202-132409.md) |
| cand-0039 | qwen3 | 20261202-144401 | 0.8667 | [run page](ta-code-run-02-01/cand-0039/qwen3/20261202-144401.md) |
| cand-0040 | qwen3 | 20261202-150913 | 1.0 | [run page](ta-code-run-02-01/cand-0040/qwen3/20261202-150913.md) |
| cand-0041 | qwen3 | 20261202-190405 | 1.0 | [run page](ta-code-run-02-01/cand-0041/qwen3/20261202-190405.md) |
| cand-0042 | qwen3 | 20261202-193817 | 0.9 | [run page](ta-code-run-02-01/cand-0042/qwen3/20261202-193817.md) |
| cand-0043 | qwen3 | 20261202-200001 | 1.0 | [run page](ta-code-run-02-01/cand-0043/qwen3/20261202-200001.md) |
| cand-0044 | qwen3 | 20261202-202709 | 0.9667 | [run page](ta-code-run-02-01/cand-0044/qwen3/20261202-202709.md) |
| cand-0045 | qwen3 | 20261202-204943 | 0.9333 | [run page](ta-code-run-02-01/cand-0045/qwen3/20261202-204943.md) |
| cand-0046 | qwen3 | 20261202-220238 | 1.0 | [run page](ta-code-run-02-01/cand-0046/qwen3/20261202-220238.md) |
| cand-0047 | qwen3 | 20261202-223233 | 1.0 | [run page](ta-code-run-02-01/cand-0047/qwen3/20261202-223233.md) |
| cand-0048 | qwen3 | 20261202-231520 | 0.9667 | [run page](ta-code-run-02-01/cand-0048/qwen3/20261202-231520.md) |
| cand-0049 | qwen3 | 20261202-233821 | 0.9667 | [run page](ta-code-run-02-01/cand-0049/qwen3/20261202-233821.md) |
| cand-0050 | qwen3 | 20261203-000945 | 1.0 | [run page](ta-code-run-02-01/cand-0050/qwen3/20261203-000945.md) |
| cand-0051 | qwen3 | 20261203-003037 | 0.8667 | [run page](ta-code-run-02-01/cand-0051/qwen3/20261203-003037.md) |
| cand-0052 | qwen3 | 20261203-010432 | 0.9667 | [run page](ta-code-run-02-01/cand-0052/qwen3/20261203-010432.md) |
| cand-0053 | qwen3 | 20261203-013800 | 1.0 | [run page](ta-code-run-02-01/cand-0053/qwen3/20261203-013800.md) |
| cand-0054 | qwen3 | 20261203-020525 | 0.9667 | [run page](ta-code-run-02-01/cand-0054/qwen3/20261203-020525.md) |
| cand-0055 | qwen3 | 20261203-025652 | 1.0 | [run page](ta-code-run-02-01/cand-0055/qwen3/20261203-025652.md) |
| cand-0056 | qwen3 | 20261203-051535 | 1.0 | [run page](ta-code-run-02-01/cand-0056/qwen3/20261203-051535.md) |
| cand-0057 | qwen3 | 20261203-060130 | 0.9667 | [run page](ta-code-run-02-01/cand-0057/qwen3/20261203-060130.md) |
| cand-0058 | qwen3 | 20261203-061637 | 0.9333 | [run page](ta-code-run-02-01/cand-0058/qwen3/20261203-061637.md) |
| cand-0059 | qwen3 | 20261203-071624 | 1.0 | [run page](ta-code-run-02-01/cand-0059/qwen3/20261203-071624.md) |
| cand-0060 | qwen3 | 20261203-080158 | 1.0 | [run page](ta-code-run-02-01/cand-0060/qwen3/20261203-080158.md) |
| cand-0061 | qwen3 | 20261203-085006 | 0.9333 | [run page](ta-code-run-02-01/cand-0061/qwen3/20261203-085006.md) |
| cand-0062 | qwen3 | 20261203-195730 | 1.0 | [run page](ta-code-run-02-01/cand-0062/qwen3/20261203-195730.md) |
| cand-0063 | qwen3 | 20261203-205059 | 1.0 | [run page](ta-code-run-02-01/cand-0063/qwen3/20261203-205059.md) |
| cand-0064 | qwen3 | 20261203-213047 | 0.9333 | [run page](ta-code-run-02-01/cand-0064/qwen3/20261203-213047.md) |
| cand-0065 | qwen3 | 20261203-221127 | 1.0 | [run page](ta-code-run-02-01/cand-0065/qwen3/20261203-221127.md) |
| cand-0066 | qwen3 | 20261203-224458 | 0.9 | [run page](ta-code-run-02-01/cand-0066/qwen3/20261203-224458.md) |
| cand-0067 | qwen3 | 20261204-000409 | 0.9667 | [run page](ta-code-run-02-01/cand-0067/qwen3/20261204-000409.md) |
| cand-0068 | qwen3 | 20261204-005621 | 1.0 | [run page](ta-code-run-02-01/cand-0068/qwen3/20261204-005621.md) |
| cand-0069 | qwen3 | 20261204-015025 | 0.9667 | [run page](ta-code-run-02-01/cand-0069/qwen3/20261204-015025.md) |
| cand-0070 | qwen3 | 20261204-025401 | 0.8667 | [run page](ta-code-run-02-01/cand-0070/qwen3/20261204-025401.md) |
| cand-0071 | qwen3 | 20261204-035901 | 0.9667 | [run page](ta-code-run-02-01/cand-0071/qwen3/20261204-035901.md) |
| cand-0072 | qwen3 | 20261204-050527 | 1.0 | [run page](ta-code-run-02-01/cand-0072/qwen3/20261204-050527.md) |
| cand-0073 | qwen3 | 20261204-060411 | 0.9 | [run page](ta-code-run-02-01/cand-0073/qwen3/20261204-060411.md) |
| cand-0074 | qwen3 | 20261204-065917 | 0.9 | [run page](ta-code-run-02-01/cand-0074/qwen3/20261204-065917.md) |
| cand-0075 | qwen3 | 20261204-080440 | 1.0 | [run page](ta-code-run-02-01/cand-0075/qwen3/20261204-080440.md) |
| cand-0076 | qwen3 | 20261204-091504 | 0.9333 | [run page](ta-code-run-02-01/cand-0076/qwen3/20261204-091504.md) |
| minimal | qwen3 | 20261130-215706 | 0.9333 | [run page](ta-code-run-02-01/minimal/qwen3/20261130-215706.md) |
| socratic-tutor | qwen3 | 20261130-205849 | 0.8 | [run page](ta-code-run-02-01/socratic-tutor/qwen3/20261130-205849.md) |
| study-mode | qwen3 | 20261130-203945 | 0.9 | [run page](ta-code-run-02-01/study-mode/qwen3/20261130-203945.md) |
