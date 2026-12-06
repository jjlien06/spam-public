#!/bin/sh
# One-command setup for a fresh checkout. Idempotent. Does not contact an employer.
# Usage: ./scripts/bootstrap.sh
set -eu

root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
cd "$root"

python=""
for candidate in python3.13 python3.12 python3.11 python3; do
  if command -v "$candidate" >/dev/null 2>&1; then
    version=$("$candidate" -c 'import sys; print("%d.%d" % sys.version_info[:2])')
    major=${version%%.*}
    minor=${version#*.}
    if [ "$major" -eq 3 ] && [ "$minor" -ge 11 ]; then
      python=$candidate
      break
    fi
  fi
done
if [ -z "$python" ]; then
  echo "SPAM needs Python 3.11 or newer." >&2
  echo "macOS: brew install python@3.11" >&2
  exit 1
fi

if [ ! -x .venv/bin/python ]; then
  echo "Creating .venv with $python"
  "$python" -m venv .venv
fi

echo "Installing SPAM (editable, with tests)"
.venv/bin/python -m pip install --upgrade pip >/dev/null
.venv/bin/python -m pip install -e '.[test]'

if [ "${SPAM_SKIP_BROWSER:-}" != 1 ]; then
  echo "Installing Playwright Chromium (skipped when SPAM_SKIP_BROWSER=1)"
  .venv/bin/python -m playwright install chromium
fi

echo "Creating a private me/ if you do not already have one"
.venv/bin/job-agent setup --no-page

cat <<'EOF'

Ready.

  .venv/bin/job-agent demo     # offline fixture walkthrough; no employer is contacted
  .venv/bin/job-agent setup    # confirm your own facts in the local setup page
  .venv/bin/python -m pytest -q tests/test_demo_walk.py

Nothing here signs you into a hiring site or submits an application.
EOF
