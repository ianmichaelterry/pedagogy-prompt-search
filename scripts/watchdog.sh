#!/bin/bash
# Unattended-run watchdog: kill stale eval worker subprocesses, then publish
# the completed linked-markdown site. The overnight driver owns stage order
# and retries; this only handles wedged checker/runner children and the final
# git publication.
set -u
cd "$(dirname "$0")/.."


DRIVER_PID="${1:-}"
if [ -z "$DRIVER_PID" ]; then
  DRIVER_PID=$(pgrep -f '^bash scripts/overnight.sh$' | head -1)
fi
if [ -z "$DRIVER_PID" ]; then
  echo "no overnight driver found" >&2
  exit 1
fi

LOG=state/logs/watchdog.log
STALE_FILE="state/logs/.watchdog-stale.$$"
mkdir -p state/logs
trap 'rm -f "$STALE_FILE"' EXIT
log() { echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] $*" | tee -a "$LOG"; }

log "watchdog started for driver pid $DRIVER_PID"
last_stage=""
while kill -0 "$DRIVER_PID" 2>/dev/null; do
  stage=$(grep 'STAGE .* START' state/logs/overnight.log 2>/dev/null | tail -1)
  if [ "$stage" != "$last_stage" ]; then
    log "driver stage: ${stage:-unknown}"
    last_stage="$stage"
  fi

  ps -eo pid=,etime=,command= | awk '
    function secs(s,   a,n,d,h,m,sec) {
      d = 0
      if (index(s, "-")) { split(s, a, "-"); d = a[1]; s = a[2] }
      n = split(s, a, ":")
      if (n == 3) { h = a[1]; m = a[2]; sec = a[3] }
      else { h = 0; m = a[1]; sec = a[2] }
      return d*86400 + h*3600 + m*60 + sec
    }
    secs($2) >= 10800 && (index($0, "/evals/pedagogy/checkers/llm-judge") ||
                          index($0, "/evals/pedagogy/runners/run-llm")) {print $1}
  ' > "$STALE_FILE"
  stale=$(cat "$STALE_FILE")
  for pid in $stale; do
    log "killing stale eval worker pid=$pid (elapsed >= 3h)"
    kill -TERM "$pid" 2>/dev/null || true
  done
  if [ -n "$stale" ]; then
    sleep 10
    for pid in $stale; do
      kill -KILL "$pid" 2>/dev/null || true
    done
  fi
  sleep 900
done

log "overnight driver exited; rebuilding final site"
uv run prompt-search site > state/logs/watchdog-site.log 2>&1
site_rc=$?
log "final site build rc=$site_rc"
if [ -f site/_build.json ]; then
  uv run python - <<'PY' | tee -a "$LOG"
import json
from pathlib import Path
p = Path('site/_build.json')
if p.exists():
    d = json.loads(p.read_text())
    print('site stats:', {k: d.get(k) for k in ('pages', 'calls', 'runs', 'broken_links', 'warning_count')})
PY
fi

if [ -n "$(git status --porcelain)" ]; then
  git add -A
  git commit -m "Publish completed M0-M7 results site" >> "$LOG" 2>&1 || true
  git push >> "$LOG" 2>&1 || true
  log "publication commit/push attempted"
else
  log "no git changes to publish"
fi
log "watchdog done"