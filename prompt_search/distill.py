# Exemplar distillation → pattern library (spec §9.2): the generator model
# reads the three exemplar prompts + lit-review candidate patterns and
# extracts the library that feeds every generator/rewriter.
from __future__ import annotations

import re
from pathlib import Path

from .config import EVAL_ROOT, REPO_ROOT
from .nrp import NRPClient

DISTILL_PROMPT = """\
You are distilling reusable prompt-engineering patterns from real-world \
teaching/tutoring prompts for a campus AI assistant.

## Exemplars
### BayLeaf Basic v1.4
{basic}

### ChatGPT "Study mode"
{study}

### Jane Street socratic-tutor skill
{socratic}

## Candidate patterns from the literature review
{litpatterns}

Extract a pattern library: for each pattern give
- NAME: a short snake_case or kebab-case name,
- DESCRIPTION: 1–2 sentences on what it does and when it helps,
- SOURCE: which exemplar(s) or lit-review entry it comes from,
- EXCERPT: a short verbatim quote (≤2 lines) from an exemplar.

Surface at least: one-question-at-a-time, rubric-surfacing, \
guided-discovery-over-answer-dumping, levels-earned-not-given, \
friction-scales-with-consequence, grounding-ladder-naming-limitations, \
acknowledge-and-use-context. Add others the exemplars exhibit. Output ONLY \
markdown, one section per pattern, no commentary."""


def _read(path: Path) -> str:
    return path.read_text() if path.exists() else "(missing)"


def lit_patterns() -> str:
    """The candidate pattern list from docs/lit-review.md (M0.5)."""
    lr = REPO_ROOT / "docs" / "lit-review.md"
    if not lr.exists():
        return "(none)"
    text = lr.read_text()
    m = re.search(r"## Candidate pattern list\n(.*?)(\n## |\Z)", text, re.S)
    return m.group(1).strip() if m else "(none)"


def distill(client: NRPClient, model: str = "qwen3") -> str:
    prompt = DISTILL_PROMPT.format(
        basic=_read(EVAL_ROOT / "prompts" / "baselines" / "basic-v1.4.md")[:4000],
        study=_read(EVAL_ROOT / "prompts" / "baselines" / "study-mode.md"),
        socratic=_read(EVAL_ROOT / "prompts" / "baselines" / "socratic-tutor.md")[:4000],
        litpatterns=lit_patterns(),
    )
    return client.chat(model, [{"role": "user", "content": prompt}],
                       role_tag="gen", temperature=0.7, max_tokens=5000,
                       context={"stage": "baselines", "purpose": "distill"})


def save(out: str) -> Path:
    p = REPO_ROOT / "docs" / "pattern-library.md"
    header = ("# Pattern library\n\nDistilled from the three exemplar prompts (Basic v1.4, ChatGPT "
              "study-mode, Jane Street socratic-tutor) + the lit-review candidate patterns "
              "(spec §9.2). Reviewed by the team; this library is context for every "
              "generator/rewriter in Methods A/B/C.\n\n---\n\n")
    p.write_text(header + out.strip() + "\n")
    return p