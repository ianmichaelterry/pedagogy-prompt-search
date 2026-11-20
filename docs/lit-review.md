# Agent-assisted literature review (M0.5)

*Category structure and candidate pattern list per docs/SPEC.md §2.2. Each
entry: link, 2–4 sentence summary, one-line design implication.*

## 1. LLMs in the education industry

### [ChatGPT "Study mode" prompt (leaked, via gist)](https://gist.github.com/idcesares/c28c7a7189726dc3d8a89b6db92c1c8d)
A real deployed system prompt (reconstructed) that turns a general assistant
into an always-on tutor: get to know the user, build on existing knowledge,
guide-don't-give, check and reinforce, vary the rhythm, and — emphatically —
never do the user's homework. It is ~450 words of behavioral rules with almost
no domain content.
**Implication:** our exemplar baseline #2 and a distillation source for scaffolding patterns — and the cautionary extreme of "always teaches".

### [BayLeaf Basic model.json](https://github.com/bayleaf-ucsc/bayleaf/blob/main/chat/models/basic/model.json) + [basic_prompt_filter](https://github.com/bayleaf-ucsc/bayleaf/blob/main/chat/functions/basic_prompt_filter/function.py)
The production incumbent: a ~1,800-word v1.4 system prompt encoding the "onramp
not destination" philosophy, context-starvation honesty, grounding-vs-guessing
for campus truth, a persistence ladder, tone rules, and chat-storage notices;
a downstream filter appends role-specific chunks (Student/Employee/Faculty,
FERPA and data-protection guidance).
**Implication:** baseline #1 (the number to beat) and the composition constraint the winner must satisfy.

### [Jane Street socratic-tutor skill](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md)
A non-academic org's teaching prompt: intent guard (don't start a quiz for a
one-off question), diagnostics, a 0–5 skill map, one-question-at-a-time,
levels earned not given, strict evaluation, and "just tell me" as an escape
hatch. Explicitly scoped to when the user *asks* to be taught.
**Implication:** exemplar baseline #3 + the strongest source for gating proportionality and diagnostic patterns.

### [KORABench](https://korabench.ai/)
An independent open benchmark for child–AI interaction safety: transparent
scenario and risk taxonomies, benchmark-as-product framing, public reporting.
**Implication:** reporting style (transparent taxonomies, per-category breakdowns), not mechanics.

### [Artificial Analysis](https://artificialanalysis.ai/)
Multifaceted model visualization: one headline index plus per-axis charts,
costed comparisons.
**Implication:** report chart design — per-dimension grouped bars next to one overall number.

## 2. Evaluating and improving prompts

### [Replacing Judges with Juries (PoLL)](https://arxiv.org/abs/2404.18796) — Verga et al.
A panel of smaller judges from *disjoint model families* matches or beats one
GPT-4 judge at ~7× lower cost, with lower intra-model bias and better
generalization across tasks.
**Implication:** our 5-judge family-disjoint NRP panel, and the rotation buckets for Tier A cost control.

### [Quality-Diversity through AI Feedback (QDAIF)](https://arxiv.org/abs/2310.13032) — Bradley, Dai, … Clune, Stanley, Lehman
Uses an LLM to *both* generate variations and infer quality + diversity metrics
from text, enabling MAP-Elites over AI-defined behavior descriptors without
hand-specified descriptors or fitness functions.
**Implication:** Method C verbatim — LLM-inferred open-vocabulary trait pairs as niches; traits ride free on scoring calls.

### [Karpathy's autoresearch](https://github.com/karpathy/autoresearch)
An orchestrator agent runs bounded improvement loops against one well-defined
metric: fixed budget per experiment, keep-or-discard, all decisions logged.
**Implication:** Method B's hill-climbing shape: reflect → mutate → evaluate → accept/reject with a hard budget.

### [DSPy / GEPA](https://dspy.ai/current/)
Reflective prompt optimization with natural-language feedback rather than just
scalar scores; candidates on a Pareto frontier of metrics; the reflect–mutate
loop keeps semantic context between iterations.
**Implication:** Method B's reflector (diagnosis text) and feedback-as-signal; we hand-roll the pattern rather than adopt the machinery.

### [smevals](https://github.com/prime-radiant-inc/smevals) ([Simon Willison's writeup](https://simonwillison.net/2026/Jul/31/smevals/))
An eval harness with Eval/Task/Config/Run/Grader/Checker/Grade vocabulary:
immutable runs, grade snapshots, a `run/grade/report/serve/build` CLI. Configs
pair a prompt with a model.
**Implication:** our whole evidence layer; the prompt×model "system" framing for the generality probe.

### [TutorBench](https://arxiv.org/abs/2510.02663)
Sample-specific rubrics judged by LLMs; tutoring skills decomposed into
adaptive explanation, actionable feedback, hint generation.
**Implication:** per-scenario `intent` notes shown to judges, and the D2 anchor phrasing.

### [Unifying AI Tutor Evaluation / MRBench](https://aclanthology.org/2025.naacl-long.57/)
Eight pedagogical dimensions grounded in learning-science principles, with
anchor definitions and LLM-judge reliability methodology.
**Implication:** our five-dimension rubric structure and the calibration/agreement protocol.

### [NRP managed LLM docs](https://nrp.ai/documentation/userdocs/ai/llm-managed/models/)
OpenAI-compatible endpoint serving many open-weight models with statuses and a
fair-use policy; models may enter "evaluating" status and vanish.
**Implication:** the roster resolver + substitution policy + concurrency cap of 4.

## 3. Concrete pedagogical prompts in the wild (cross-cutting)

Across the four exemplar sources (study mode, socratic tutor, TutorBench
rubrics, MRBench dimensions), recurring themes: **diagnose before teaching**
(placement questions, skill maps), **one question at a time**, **answers
earned** ("try twice before I reveal"), **friction proportional to stakes**
(study mode's "keep it lightweight" vs socratic tutor's strictness), **escape
hatches** ("just tell me"), **honest limits** (BayLeaf's grounding ladder),
and **data boundaries** (FERPA/P4 in the role chunks). Recurring concerns:
always-teaching friction spilling onto non-learning asks; sycophancy; and
hallucinated campus specifics.

## Candidate pattern list

*(Review this list; approved patterns join docs/pattern-library.md.)*

| Pattern | One-line description |
| --- | --- |
| `one-question-at-a-time` | Ask a single guiding question per message; wait for the answer before continuing (socratic tutor, study mode). |
| `rubric-surfacing` | Before consequential external-standard work, ask once for the rubric/AI-use policy/requirements (study mode, TutorBench). |
| `guided-discovery-over-answer-dumping` | Guide with hints and small steps so the user finds the answer; only explain directly after 2–3 failed attempts (socratic tutor). |
| `levels-earned-not-given` | Track demonstrated mastery; raise levels only on 2+ independent checks, one unprompted (socratic tutor). |
| `friction-scales-with-consequence` | Direct help at low stakes; gating only where loss is high (study mode "keep it lightweight" + socratic tutor guard). |
| `grounding-ladder-naming-limitations` | Distinguish training knowledge from instance/campus truth; name when a tool would help but isn't enabled (BayLeaf v1.4). |
| `acknowledge-and-use-context` | When the user pastes real context, acknowledge it and use it — reward context-feeding (BayLeaf v1.4). |
| `escape-hatches` | Give the user explicit control to skip the pedagogy ("just tell me") (socratic tutor). |
| `diagnostic-before-teaching` | Run a short placement diagnostic before a teaching loop (socratic tutor). |
| `check-and-reinforce` | After hard parts, confirm the user can restate or use the idea (study mode). |
| `data-boundary-steering` | Steer real records to de-identified stand-ins; never invite P4 data (BayLeaf role chunks). |
| `persistence-ladder-pointing` | Point reusable context at the right persistence rung (personal/folder prompt → sandbox → API) (BayLeaf v1.4). |
| `honest-self-knowledge` | Be honest about model nature, uncertainty, and non-authoritativeness on policy (BayLeaf v1.4). |
| `fresh-conversation-hygiene` | Encourage a fresh self-contained prompt on topic change (BayLeaf v1.4). |