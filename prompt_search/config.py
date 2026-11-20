# Configuration loading (spec §5): search.yaml + roster.yaml → dataclasses.
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(os.environ.get("PROMPT_SEARCH_REPO_ROOT",
                                Path(__file__).resolve().parent.parent))
EVAL_ROOT = Path(os.environ.get("PROMPT_SEARCH_EVAL_ROOT",
                                 REPO_ROOT / "evals" / "pedagogy"))
STATE_DIR = Path(os.environ.get("PROMPT_SEARCH_STATE_DIR",
                                 REPO_ROOT / "state"))


@dataclass
class MethodsCfg:
    candidates_target: int = 60
    mutations_per_iteration: int = 2
    plateau_patience: int = 5
    restart_mutations: int = 1
    batch_size: int = 8
    niche_target_prob: float = 0.3
    max_traits_per_candidate: int = 2


@dataclass
class SearchCfg:
    endpoint: str = "https://ellm.nrp-nautilus.io/v1"
    subject_model: str = "qwen3"
    eval_budget_total: int = 21000
    eval_budget_calibration: int = 300
    eval_budget_baselines: int = 300
    eval_budget_per_method: int = 5500
    eval_budget_final: int = 1900
    eval_budget_qd_elites: int = 950
    eval_budget_probe: int = 1520
    gen_budget_total: int = 4000
    probe_task_count: int = 24
    final_single_count: int = 30
    final_multi_count: int = 8
    judge_buckets: list = field(default_factory=lambda: ["judge-a", "judge-b", "judge-c"])
    final_grader: str = "judge-full"
    methods: MethodsCfg = field(default_factory=MethodsCfg)
    sampling: dict = field(
        default_factory=lambda: {
            "subject_temperature": 0.3,
            "subject_max_tokens": 2048,
            "judge_temperature": 0.1,
            "judge_max_tokens": 1400,
            "generator_temperature": 1.0,
            "usersim_temperature": 0.7,
            "seed": 42,
        }
    )
    expansion: dict = field(
        default_factory=lambda: {
            "variants_per_seed": 4,
            "variants_per_multi_seed": 1,
            "validator_model": "deepseek-v4-flash",
        }
    )
    concurrency: int = 4
    retries: int = 3
    fixture_date: str = "2026-11-18"
    fixture_weekday: str = "Wednesday"


@dataclass
class RosterCfg:
    subject: str = "qwen3"
    user_sim: str = "gpt-oss"
    user_sim_fallback: str = "olmo"
    generator: str = "qwen3"
    validator: str = "deepseek-v4-flash"
    judges: list = field(default_factory=list)          # [{id, family}]
    families: dict = field(default_factory=dict)
    buckets: dict = field(default_factory=dict)
    probe_subjects: list = field(default_factory=lambda: ["gemma", "gpt-oss"])
    priority_list: list = field(default_factory=list)
    judge_substitutes: list = field(default_factory=lambda: ["gpt-oss", "olmo"])

    def family(self, model_id: str) -> str:
        if model_id in self.families:
            return self.families[model_id]
        for j in self.judges:
            if j["id"] == model_id:
                return j["family"]
        return model_id.split("-")[0]

    def judge_ids(self) -> list[str]:
        return [j["id"] for j in self.judges]


def load_search(path: str | Path | None = None) -> SearchCfg:
    p = Path(path) if path else REPO_ROOT / "search.yaml"
    d: dict[str, Any] = {}
    if p.exists():
        d = yaml.safe_load(p.read_text()) or {}
    methods = {**MethodsCfg().__dict__}
    for _name, sub in d.pop("methods", {}).items():
        methods.update({k: v for k, v in sub.items() if k in MethodsCfg.__dataclass_fields__})
    cfg = SearchCfg(**{k: v for k, v in d.items() if k in SearchCfg.__dataclass_fields__})
    cfg.methods = MethodsCfg(**methods)
    # env override for tests / stub endpoint
    if os.environ.get("NRP_BASE_URL"):
        cfg.endpoint = os.environ["NRP_BASE_URL"]
    return cfg


def load_roster(path: str | Path | None = None) -> RosterCfg:
    p = Path(path) if path else REPO_ROOT / "roster.yaml"
    d: dict[str, Any] = {}
    if p.exists():
        d = yaml.safe_load(p.read_text()) or {}
    fields = set(RosterCfg.__dataclass_fields__) - {"family", "judge_ids"}
    cfg = RosterCfg(**{k: v for k, v in d.items() if k in fields})
    return cfg