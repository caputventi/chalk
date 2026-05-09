#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

echo "chalk: bootstrapping…"

# 1. Python deps for the dashboard generator.
# Try a few install strategies — modern macOS / Debian Pythons are PEP 668 managed.

install_yaml_via() {
  "$1" -c "import yaml" >/dev/null 2>&1 && return 0
  "$1" -m pip install --user PyYAML >/dev/null 2>&1 && return 0
  "$1" -m pip install --user --break-system-packages PyYAML >/dev/null 2>&1 && return 0
  return 1
}

PY=""
for cand in /usr/local/bin/python3 python3 python; do
  if command -v "$cand" >/dev/null 2>&1 && install_yaml_via "$cand"; then
    PY="$cand"
    break
  fi
done

if [ -z "$PY" ]; then
  cat <<'EOF'

  Couldn't install PyYAML automatically. The dashboard generator needs it.

  Try a virtualenv:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

EOF
else
  echo "  PyYAML available via: $PY"
fi

# 2. Plugin install only works from inside Claude Code.
cat <<'EOF'

chalk: bootstrap done.

In Claude Code:

  /plugin marketplace add .
  /plugin install chalk@.

Then:

  > show panel

Optional safety net (blocks accidental commits of *.local.*, local/, private/, .env):

  git config core.hooksPath .githooks

EOF
