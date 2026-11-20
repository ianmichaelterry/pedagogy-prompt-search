# MAP-Elites archive over LLM-inferred trait niches (spec §8.4, §10.3).
from __future__ import annotations

import json
import random
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class EliteRecord:
    cand_id: str
    prompt: str
    fitness: float
    trait_vector: dict[str, int]  # label -> count across judge calls
    inserted_at: str = ""
    feedback: list = None  # sampled judge feedback notes (spec §10.3)

    def __post_init__(self) -> None:
        if self.feedback is None:
            self.feedback = []


@dataclass
class Archive:
    niches: dict[str, EliteRecord] = field(default_factory=dict)  # "trait_a|trait_b" -> elite
    observed_traits: Counter = field(default_factory=Counter)  # trait -> #candidates exhibiting
    universal_label_counts: dict[str, int] = field(default_factory=dict)
    _universal_cache: dict = field(default_factory=dict)

    # ------------------------------------------------------------ niches
    def universal_labels(self, threshold: float = 0.8) -> set[str]:
        """Labels appearing in >80% of ALL candidates' vectors so far —
        no diversity signal (spec §8.4). Cached per candidate-count."""
        n = self.observed_traits.get("__candidates__", 0)
        if not n or (n, threshold) in self._universal_cache:
            cache_key = (n, threshold)
            return self._universal_cache.get(cache_key, set())
        out = {
            label
            for label, cnt in self.universal_label_counts.items()
            if cnt > threshold * n
        }
        self._universal_cache[(n, threshold)] = out
        return out

    def note_candidate(self, trait_vector: dict[str, int]) -> None:
        self.observed_traits["__candidates__"] += 1
        for label in trait_vector:
            self.universal_label_counts[label] = self.universal_label_counts.get(label, 0) + 1
        for label in trait_vector:
            self.observed_traits[label] += 1

    @staticmethod
    def niche_key(trait_vector: dict[str, int], universal: set[str], max_traits: int = 2) -> tuple[str, ...]:
        """Top-N most frequent labels, excluding universal labels; ties →
        lexicographic (spec §8.4)."""
        ranked = sorted(
            ((label, count) for label, count in trait_vector.items() if label not in universal),
            key=lambda x: (-x[1], x[0]),
        )
        return tuple(label for label, _ in ranked[:max_traits])

    def empty_niche_candidates(self) -> list[tuple[str, str]]:
        """Pairs of traits seen singly (in some candidates) but never together
        in an occupied niche — the observed-trait adjacency list (spec §10.3)."""
        traits = [t for t, c in self.observed_traits.items() if t != "__candidates__"]
        occupied = {self.niche_of_key(k) for k in self.niches}
        pairs = []
        for i, a in enumerate(traits):
            for b in traits[i + 1:]:
                if {a, b} not in occupied:
                    pairs.append((a, b))
        return pairs

    @staticmethod
    def niche_of_key(key: str) -> frozenset:
        return frozenset(key.split("|"))

    @staticmethod
    def key_of_niche(pair: tuple[str, ...]) -> str:
        return "|".join(sorted(pair))

    # ------------------------------------------------------------- insert
    def insert(self, rec: EliteRecord, universal: set[str]) -> str:
        """Insert if niche empty OR fitness > incumbent elite. Returns
        'inserted' | 'elite_replaced' | 'rejected' (spec §10.3 step 4)."""
        key = self.key_of_niche(Archive.niche_key(rec.trait_vector, universal))
        incumbent = self.niches.get(key)
        if incumbent is None:
            self.niches[key] = rec
            return "inserted"
        if rec.fitness > incumbent.fitness:
            self.niches[key] = rec
            return "elite_replaced"
        return "rejected"

    def select_parent_niche(self, rng: random.Random, niche_target_prob: float) -> tuple[str, ...] | None:
        """70% uniform over occupied niches' elites; else an empty niche pair
        to target (spec §10.3 step 1). Returns None → random elite."""
        if not self.niches:
            return None
        if rng.random() < (1 - niche_target_prob) or not self.empty_niche_candidates():
            return tuple(sorted(rng.choice(list(self.niches.keys())).split("|"), key=str))
        pairs = self.empty_niche_candidates()
        return pairs[rng.randrange(len(pairs))]

    def random_elite(self, rng: random.Random) -> EliteRecord | None:
        if not self.niches:
            return None
        return list(self.niches.values())[rng.randrange(len(self.niches))]

    def top(self, n: int = 5) -> list[EliteRecord]:
        return sorted(self.niches.values(), key=lambda r: -r.fitness)[:n]

    def occupancy_map(self) -> list[list[EliteRecord | None]]:
        labels = sorted({t for k in self.niches for t in k.split("|")})
        grid: list[list[EliteRecord | None]] = [[None] * len(labels) for _ in labels]
        for i, a in enumerate(labels):
            for j, b in enumerate(labels):
                if i >= j:
                    continue
                grid[i][j] = self.niches.get(self.key_of_niche((a, b)))
        return grid

    def occupancy_labels(self) -> list[str]:
        return sorted({t for k in self.niches for t in k.split("|")})

    def trait_frequencies(self) -> dict[str, int]:
        return {k: v for k, v in self.observed_traits.items() if k != "__candidates__"}

    # -------------------------------------------------------- persistence
    def save(self, path: str | Path) -> None:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({
            "niches": {k: rec.__dict__ for k, rec in self.niches.items()},
            "observed_traits": dict(self.observed_traits),
            "universal_label_counts": self.universal_label_counts,
        }, indent=2))

    @classmethod
    def load(cls, path: str | Path) -> "Archive":
        p = Path(path)
        if not p.exists():
            return cls()
        d = json.loads(p.read_text())
        a = cls(
            observed_traits=Counter(d.get("observed_traits", {})),
            universal_label_counts=d.get("universal_label_counts", {}),
        )
        for k, rec in d.get("niches", {}).items():
            a.niches[k] = EliteRecord(**rec)
        return a

    @staticmethod
    def aggregate_traits(judge_calls: list[dict]) -> dict[str, int]:
        """Candidate trait vector = label frequencies across ALL of the
        candidate's judge calls (spec §8.4)."""
        c: Counter = Counter()
        for call in judge_calls:
            for label in call.get("traits", []):
                c[label] += 1
        return dict(c)

    @staticmethod
    def majority_traits(judge_calls: list[dict], min_judges: int = 2) -> list[str]:
        """Grade tags = labels emitted by ≥2 judges in one run (spec §8.2)."""
        per_judge: dict[str, set[str]] = {}
        for call in judge_calls:
            per_judge.setdefault(call.get("model", ""), set()).update(call.get("traits", []))
        counts: Counter = Counter()
        for labels in per_judge.values():
            for label in labels:
                counts[label] += 1
        return sorted(label for label, n in counts.items() if n >= min_judges)