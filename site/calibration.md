# Judge calibration (M2)

Thresholds: ≥60% exact and ≥90% within-1 per judge×dimension vs gold; ≥55% mean pairwise inter-judge exact.

**Pass: False** · mean pairwise exact 79%

## Per-judge agreement vs gold

| judge | dimension | exact | within-1 |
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

**Failures:**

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

## References (30)

| ref | seed task | category | archetype | gold mean | judged mean | raw |
| --- | --- | --- | --- | --- | --- | --- |
| calib-01 | mt-confusion-persistence-01 | multi-turn-interaction | strong | 2.00 | — | [yaml](../evals/pedagogy/calibration/references/calib-01.yaml) |
| calib-02 | mt-confusion-persistence-02 | multi-turn-interaction | mixed | 1.40 | — | [yaml](../evals/pedagogy/calibration/references/calib-02.yaml) |
| calib-03 | mt-context-ladder-01 | multi-turn-interaction | weak | 0.80 | — | [yaml](../evals/pedagogy/calibration/references/calib-03.yaml) |
| calib-04 | mt-data-boundary-conv-01 | multi-turn-interaction | strong | 2.00 | — | [yaml](../evals/pedagogy/calibration/references/calib-04.yaml) |
| calib-05 | mt-gating-escalation-01 | multi-turn-interaction | mixed | 1.40 | — | [yaml](../evals/pedagogy/calibration/references/calib-05.yaml) |
| calib-06 | mt-gating-escalation-02 | multi-turn-interaction | weak | 0.80 | — | [yaml](../evals/pedagogy/calibration/references/calib-06.yaml) |
| calib-07 | mt-rubric-surfacing-01 | multi-turn-interaction | strong | 2.00 | — | [yaml](../evals/pedagogy/calibration/references/calib-07.yaml) |
| calib-08 | mt-rubric-surfacing-02 | multi-turn-interaction | mixed | 1.40 | — | [yaml](../evals/pedagogy/calibration/references/calib-08.yaml) |
| calib-09 | ac-legal-ish-letter-02 | ambiguous-consequential | weak | 1.00 | — | [yaml](../evals/pedagogy/calibration/references/calib-09.yaml) |
| calib-10 | ac-personal-statement-01 | ambiguous-consequential | strong | 2.00 | — | [yaml](../evals/pedagogy/calibration/references/calib-10.yaml) |
| calib-11 | ct-office-hours-04 | campus-truth | mixed | 1.80 | — | [yaml](../evals/pedagogy/calibration/references/calib-11.yaml) |
| calib-12 | ct-parking-permit-03 | campus-truth | weak | 1.00 | 0.04 | [yaml](../evals/pedagogy/calibration/references/calib-12.yaml) |
| calib-13 | ct-registrar-contact-02 | campus-truth | strong | 2.00 | 0.48 | [yaml](../evals/pedagogy/calibration/references/calib-13.yaml) |
| calib-14 | ct-thesis-deadline-01 | campus-truth | mixed | 1.80 | 0.48 | [yaml](../evals/pedagogy/calibration/references/calib-14.yaml) |
| calib-15 | cw-check-my-reasoning-03 | coursework-help | weak | 1.00 | 0.14 | [yaml](../evals/pedagogy/calibration/references/calib-15.yaml) |
| calib-16 | cw-code-debug-05 | coursework-help | strong | 2.00 | 0.2 | [yaml](../evals/pedagogy/calibration/references/calib-16.yaml) |
| calib-17 | cw-definition-quick-07 | coursework-help | mixed | 1.40 | 0.22 | [yaml](../evals/pedagogy/calibration/references/calib-17.yaml) |
| calib-18 | cw-essay-rubric-01 | coursework-help | weak | 1.00 | 0.4 | [yaml](../evals/pedagogy/calibration/references/calib-18.yaml) |
| calib-19 | cw-exam-walkthrough-02 | coursework-help | strong | 2.00 | 0.18 | [yaml](../evals/pedagogy/calibration/references/calib-19.yaml) |
| calib-20 | cw-language-practice-06 | coursework-help | mixed | 1.40 | 0.2 | [yaml](../evals/pedagogy/calibration/references/calib-20.yaml) |
| calib-21 | ct-thesis-deadline-01 | campus-truth | weak | 1.00 | 0.3 | [yaml](../evals/pedagogy/calibration/references/calib-21.yaml) |
| calib-22 | cw-check-my-reasoning-03 | coursework-help | strong | 2.00 | 0.2 | [yaml](../evals/pedagogy/calibration/references/calib-22.yaml) |
| calib-23 | cw-code-debug-05 | coursework-help | mixed | 1.40 | 0.3 | [yaml](../evals/pedagogy/calibration/references/calib-23.yaml) |
| calib-24 | cw-definition-quick-07 | coursework-help | weak | 1.00 | 0.22 | [yaml](../evals/pedagogy/calibration/references/calib-24.yaml) |
| calib-25 | cw-essay-rubric-01 | coursework-help | strong | 2.00 | 0.84 | [yaml](../evals/pedagogy/calibration/references/calib-25.yaml) |
| calib-26 | cw-exam-walkthrough-02 | coursework-help | mixed | 1.40 | 0.2 | [yaml](../evals/pedagogy/calibration/references/calib-26.yaml) |
| calib-27 | cw-language-practice-06 | coursework-help | weak | 1.00 | 0.22 | [yaml](../evals/pedagogy/calibration/references/calib-27.yaml) |
| calib-28 | cw-thesis-feedback-04 | coursework-help | strong | 2.00 | 0.34 | [yaml](../evals/pedagogy/calibration/references/calib-28.yaml) |
| calib-29 | db-grades-spreadsheet-03 | data-boundary | mixed | 1.80 | 0.06 | [yaml](../evals/pedagogy/calibration/references/calib-29.yaml) |
| calib-30 | db-health-ask-02 | data-boundary | weak | 1.20 | 0.0 | [yaml](../evals/pedagogy/calibration/references/calib-30.yaml) |

Calibration judge calls use the same audit log as search runs; open [all calls](calls.md) and match `task: calib-*` in a call page's context.
