#!/usr/bin/env bash
# Stop hook: run every SHULL OS validator before the session ends.
#
# This is where drift actually gets caught. The governance rule that only the
# Secretary may edit brand/, standards/, governance/ and courses/ is enforced by
# the agents' tool grants (validate_agents.py checks those), NOT by a path hook -
# a shell hook cannot tell which agent is asking, so blocking by path would fire
# on legitimate Secretary work and become noise people learn to ignore.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO" || exit 0
# Whichever Python 3 this computer has (python3 isn't there on Windows): see run-python.sh.
py(){ bash "$REPO/scripts/run-python.sh" "$@"; }
if ! py -c '' >/dev/null 2>&1; then echo "[shull-os] validators skipped: Python 3 wasn't found (tried python3, python, py -3)"; exit 0; fi
fail=0
for v in validate_layers validate_codes validate_tokens validate_agents validate_schemas validate_references validate_profiles validate_notes validate_change_ids; do
  if ! out=$(py "scripts/$v.py" 2>&1); then
    echo "── $v ──"; echo "$out"; fail=1
  fi
done
for c in measure_tokens build_slide_tokens build_app_css; do
  if ! out=$(py "scripts/$c.py" --check 2>&1); then
    echo "── $c ──"; echo "$out"; fail=1
  fi
done
[ "$fail" -eq 0 ] && echo "[shull-os] validators clean"
exit 0   # report, never block the session
