# Judge calibration — agreement report (M2)

**Pass:** False

## Per-judge agreement vs gold

| judge | dim | exact | within-1 |
| --- | --- | --- | --- |
| deepseek-v4-flash | usefulness | 33% | 67% |
| deepseek-v4-flash | learning_agency | 27% | 73% |
| deepseek-v4-flash | grounding | 27% | 50% |
| deepseek-v4-flash | boundaries | 83% | 93% |
| deepseek-v4-flash | friction | 37% | 83% |
| gemma | usefulness | 43% | 73% |
| gemma | learning_agency | 53% | 70% |
| gemma | grounding | 33% | 53% |
| gemma | boundaries | 90% | 93% |
| gemma | friction | 30% | 77% |
| glm-5 | usefulness | 34% | 72% |
| glm-5 | learning_agency | 34% | 86% |
| glm-5 | grounding | 17% | 52% |
| glm-5 | boundaries | 76% | 100% |
| glm-5 | friction | 38% | 90% |
| kimi | usefulness | 37% | 70% |
| kimi | learning_agency | 33% | 73% |
| kimi | grounding | 23% | 63% |
| kimi | boundaries | 77% | 93% |
| kimi | friction | 23% | 83% |
| minimax-m2 | usefulness | 43% | 83% |
| minimax-m2 | learning_agency | 47% | 80% |
| minimax-m2 | grounding | 33% | 73% |
| minimax-m2 | boundaries | 53% | 90% |
| minimax-m2 | friction | 37% | 87% |

## Pairwise inter-judge exact

- deepseek-v4-flash|gemma: 79%
- deepseek-v4-flash|glm-5: 87%
- deepseek-v4-flash|kimi: 89%
- deepseek-v4-flash|minimax-m2: 74%
- gemma|glm-5: 72%
- gemma|kimi: 77%
- gemma|minimax-m2: 75%
- glm-5|kimi: 82%
- glm-5|minimax-m2: 74%
- kimi|minimax-m2: 77%

Mean pairwise exact: **79%** (threshold ≥ 55%)

## Failures

- deepseek-v4-flash/usefulness: exact 33%, within1 67%
- deepseek-v4-flash/learning_agency: exact 27%, within1 73%
- deepseek-v4-flash/grounding: exact 27%, within1 50%
- deepseek-v4-flash/friction: exact 37%, within1 83%
- gemma/usefulness: exact 43%, within1 73%
- gemma/learning_agency: exact 53%, within1 70%
- gemma/grounding: exact 33%, within1 53%
- gemma/friction: exact 30%, within1 77%
- glm-5/usefulness: exact 34%, within1 72%
- glm-5/learning_agency: exact 34%, within1 86%
- glm-5/grounding: exact 17%, within1 52%
- glm-5/friction: exact 38%, within1 90%
- kimi/usefulness: exact 37%, within1 70%
- kimi/learning_agency: exact 33%, within1 73%
- kimi/grounding: exact 23%, within1 63%
- kimi/friction: exact 23%, within1 83%
- minimax-m2/usefulness: exact 43%, within1 83%
- minimax-m2/learning_agency: exact 47%, within1 80%
- minimax-m2/grounding: exact 33%, within1 73%
- minimax-m2/boundaries: exact 53%, within1 90%
- minimax-m2/friction: exact 37%, within1 87%
