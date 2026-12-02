#!/bin/bash
# Overnight driver: the full M0→M7 pipeline (spec §5.2 order), with per-stage
# retries, resumability (§13 — every stage re-enters idempotently), and
# per-stage logs under state/logs/. Usage:
#   nohup bash scripts/overnight.sh > state/logs/overnight.out 2>&1 &
#
# Stage failure policy (DECISIONS.md D8): smoke failure aborts (endpoint
# down); every later stage retries, then the run CONTINUES to the next stage
# so a single flaky stage cannot burn the night. Calibration failure is
# flagged in state/CALIBRATION_FAILED and surfaced by the report.
set -u
cd "$(dirname "$0")/.."

# ---- environment -----------------------------------------------------------
source scripts/export_nrp_key.sh   # NRP_API_KEY, never printed (spec §6.1)
export PROMPT_SEARCH_CALL_LOG="$PWD/state/calls.jsonl"
export PYTHONUNBUFFERED=1
mkdir -p state/logs

LOG=state/logs/overnight.log
ts() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }
log() { echo "[$(ts)] $*" | tee -a "$LOG"; }

run_stage() {  # run_stage <name> <retries> <cmd...>
  local name="$1" retries="$2"; shift 2
  local n=0 rc=1 start
  while [ "$n" -lt "$retries" ]; do
    n=$((n + 1))
    log "STAGE $name attempt $n START"
    start=$SECONDS
    "$@" > "state/logs/$name.log" 2>&1
    rc=$?
    log "STAGE $name attempt $n END rc=$rc elapsed=$((SECONDS - start))s"
    [ "$rc" -eq 0 ] && return 0
    # stages are resumable: retry re-enters and reuses graded runs.
    # Longer pauses after NRP connection blips give the endpoint time to recover.
    sleep $(( 60 + n * 60 ))
  done
  log "STAGE $name FAILED after $retries attempts (rc=$rc) — continuing"
  return "$rc"
}

log "=== overnight run START ==="
log "host: $(hostname) · endpoint: ${NRP_BASE_URL:-https://ellm.nrp-nautilus.io/v1}"

# ---- M0: smoke (abort everything if the endpoint is unreachable) ----------
if ! run_stage smoke 3 make smoke; then
  log "ABORT: smoke failed — check state/logs/smoke.log"
  exit 1
fi

# ---- M1..M7 ---------------------------------------------------------------
run_stage corpus 3 make corpus || log "corpus incomplete — continuing with seeds only"
# calibrate is two-phase: first invocation drafts the 30 references (the
# human spot-review gate, D3 — waived for this authorized unattended run),
# second invocation judges them + writes the agreement report.
run_stage calibrate-refs 2 make calibrate || log "reference drafting incomplete — continuing"
run_stage calibrate 2 make calibrate || {
  log "CALIBRATION FAILED (thresholds) — continuing, flagged (D8)"
  touch state/CALIBRATION_FAILED
}
run_stage baselines 3 make baselines || true
run_stage search-independent 4 make search METHOD=independent || true
run_stage search-hillclimb 4 make search METHOD=hillclimb || true
run_stage search-qd 4 make search METHOD=qd_archive || true

# mid-run refresh so a reader can browse progress even if late stages fail
run_stage site 1 make site || true

run_stage finaleval 3 make finaleval || true
run_stage probe 3 make probe || true
run_stage compose 2 make compose || true
run_stage report 2 make report || true
run_stage site 1 make site || true

# ---- morning summary -------------------------------------------------------
{
  echo "=== overnight run DONE $(ts) ==="
  echo
  echo "budget:"
  uv run python - <<'PY'
import json
from pathlib import Path
led = json.loads((Path("state") / "ledger.json").read_text())
print(f"  eval: {led.get('eval_spent', 0)} / {led.get('eval_total', 0)} judge calls")
print(f"  gen:  {led.get('gen_spent', 0)} / {led.get('gen_total', 0)} other calls")
for name, s in sorted((led.get("shares") or {}).items()):
    print(f"  {name:12s} {s.get('spent', 0):5d}/{s.get('allocated', 0)}"
          f"{' (closed)' if s.get('closed') else ''}")
PY
  echo
  echo "browse: open site/index.md — every call/run/grade/candidate is linked"
  echo "per-stage logs: state/logs/<stage>.log"
} | tee -a "$LOG"
