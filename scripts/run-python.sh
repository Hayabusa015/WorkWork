#!/usr/bin/env bash
# Run a Python 3 script with whichever Python command this computer really has.
#
# Hooks used to call `python3` directly. On Windows a python.org install gives `python` and the
# `py` launcher but no `python3`, and Windows answers `python3` with its Microsoft Store stand-in,
# which prints "Python was not found; run without arguments to install from the Microsoft Store"
# and fails. So every SessionStart hook in a Content Factory job on Matt's PC failed (2026-12-12).
#
# Tries python3, python, then `py -3`, and uses the first that actually runs Python 3 (the Store
# stand-in fails the test, so it is skipped). With none, it says so on stdout and exits 127, so a
# caller decides whether that matters. Usage: bash scripts/run-python.sh SCRIPT [ARGS...]
set -uo pipefail
for cmd in "python3" "python" "py -3"; do
  # shellcheck disable=SC2086  # "py -3" is a command and its argument
  if $cmd -c 'import sys; sys.exit(0 if sys.version_info[0] == 3 else 1)' >/dev/null 2>&1; then
    exec $cmd "$@"
  fi
done
echo "[shull-os] Python 3 wasn't found (tried python3, python, py -3); skipped: $*"
exit 127
