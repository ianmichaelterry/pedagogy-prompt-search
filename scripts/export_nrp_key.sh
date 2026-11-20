#!/bin/sh
# Export the NRP API key from the opencode auth store as NRP_API_KEY.
# NEVER prints the key; NEVER writes it into the repo. (spec §6.1)
set -eu

AUTH="${HOME}/.local/share/opencode/auth.json"
if [ ! -f "$AUTH" ]; then
  echo "error: opencode auth store not found at $AUTH" >&2
  exit 1
fi

KEY="$(jq -r '.nautilus.key // .nautilus.api_key // empty' "$AUTH" 2>/dev/null || true)"
if [ -z "$KEY" ] || [ "$KEY" = "null" ]; then
  echo "error: no 'nautilus' key in $AUTH" >&2
  exit 1
fi

NRP_API_KEY="$KEY"
export NRP_API_KEY
echo "NRP_API_KEY exported (value not printed)."

# If a .env exists, refresh it without echoing the key either.
if [ -f .env ] && grep -q '^NRP_API_KEY=' .env; then
  printf 'NRP_API_KEY=%s\n' "$KEY" > .env.tmp
  grep -v '^NRP_API_KEY=' .env >> .env.tmp
  mv .env.tmp .env
  echo "Updated .env"
fi