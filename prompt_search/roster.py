# Roster resolution (spec §3.2, §6.3): constraint checks against family
# disjointness, live /v1/models probing, and the substitution policy.
from __future__ import annotations

from dataclasses import dataclass

from .config import RosterCfg
from .nrp import NRPClient


class RosterError(RuntimeError):
    pass


@dataclass
class ResolvedRoster:
    subject: str
    user_sim: str
    generator: str
    validator: str
    judges: list[str]
    buckets: dict[str, list[str]]
    substitutions: list[dict]  # [{role, original, substitute, reason}]
    missing: list[str]


def check_constraints(r: RosterCfg, judges: list[str]) -> None:
    """MUST hold in every run configuration (spec §3.2)."""
    subj_family = r.family(r.subject)
    if r.user_sim and r.family(r.user_sim) == subj_family:
        raise RosterError(f"user-sim {r.user_sim} shares family with subject {r.subject}")
    if len(judges) < 3:
        raise RosterError(f"judge panel size {len(judges)} < 3")
    for j in judges:
        if r.family(j) == subj_family:
            raise RosterError(f"judge {j} shares family with subject {r.subject}")
    if r.generator in judges:
        raise RosterError(f"generator {r.generator} is also a scoring judge")


def resolve(r: RosterCfg, client: NRPClient) -> ResolvedRoster:
    """Probe /v1/models, substitute missing judges (family-disjointness
    preserved), abort on missing subject/user-sim (spec §6.3)."""
    available = set(client.list_models())
    missing: list[str] = []
    substitutions: list[dict] = []

    # Subject / user-sim: abort, never silently switch (spec §6.3).
    if r.subject not in available:
        raise RosterError(
            f"subject model {r.subject!r} missing from /v1/models; aborting "
            "(never switch the subject mid-experiment)"
        )
    user_sim = r.user_sim
    if user_sim not in available:
        user_sim = r.user_sim_fallback
        if user_sim not in available:
            raise RosterError(f"no user-sim available ({r.user_sim}, {r.user_sim_fallback})")
        if r.family(user_sim) == r.family(r.subject):
            raise RosterError(f"fallback user-sim {user_sim} shares subject family")
        substitutions.append(
            {"role": "user_sim", "original": r.user_sim, "substitute": user_sim,
             "reason": "missing from /v1/models"}
        )

    # Judges: substitute from priority substitutes, preserving disjointness.
    judges: list[str] = []
    for j in r.judge_ids():
        if j in available:
            judges.append(j)
            continue
        missing.append(j)
        sub = next(
            (c for c in r.judge_substitutes
             if c in available
             and c not in judges
             and r.family(c) != r.family(r.subject)
             and r.family(c) not in {r.family(x) for x in judges}),
            None,
        )
        if sub is None:
            continue  # panel shrinks; check_constraints will enforce ≥3
        substitutions.append(
            {"role": "judge", "original": j, "substitute": sub, "reason": "missing from /v1/models"}
        )
        judges.append(sub)

    check_constraints(r, judges)

    # Rebuild buckets with substituted panel, keeping each judge's bucket slot.
    buckets: dict[str, list[str]] = {}
    panel_order = judges  # substitution order preserves bucket positions
    for bname, members in r.buckets.items():
        # members reference original ids; map each to the panel in order,
        # skipping missing judges that could not be substituted.
        avail_subs = [j for j in panel_order if j not in members and j not in buckets.get(bname, [])]
        it = iter(avail_subs)
        buckets[bname] = []
        for m in members:
            if m in judges:
                buckets[bname].append(m)
            else:
                nxt = next(it, None)
                if nxt:
                    buckets[bname].append(nxt)
        seen = set()
        buckets[bname] = [x for x in buckets[bname] if not (x in seen or seen.add(x))]

    return ResolvedRoster(
        subject=r.subject,
        user_sim=user_sim,
        generator=r.generator if r.generator in available else judges[0],
        validator=r.validator if r.validator in available else judges[0],
        judges=judges,
        buckets=buckets,
        substitutions=substitutions,
        missing=missing,
    )