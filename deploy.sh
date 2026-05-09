#!/usr/bin/env bash
# Build the panel locally and rsync it to the VPS.
# Override defaults via env vars: CHALK_VPS_USER, CHALK_VPS_HOST, CHALK_VPS_PATH.

set -e
cd "$(dirname "$0")"

VPS_USER="${CHALK_VPS_USER:-backend}"
VPS_HOST="${CHALK_VPS_HOST:-31.14.17.139}"
VPS_PATH="${CHALK_VPS_PATH:-/var/www/chalk}"
URL="${CHALK_URL:-https://chalk.caputventi.com}"

echo "chalk: rebuilding panel…"
# Pick whichever python3 has PyYAML
PY=""
for cand in /usr/local/bin/python3 python3 python; do
  if command -v "$cand" >/dev/null 2>&1 && "$cand" -c "import yaml" >/dev/null 2>&1; then
    PY="$cand"; break
  fi
done
if [ -z "$PY" ]; then
  echo "  No Python with PyYAML available. Run ./bootstrap.sh first."
  exit 1
fi
"$PY" generator/build.py

if [ ! -f output/panel.html ]; then
  echo "  Build produced no panel.html. Aborting."
  exit 1
fi

echo "chalk: deploying output/ → $VPS_USER@$VPS_HOST:$VPS_PATH/"
rsync -avz --delete \
  --exclude='.DS_Store' \
  output/ "$VPS_USER@$VPS_HOST:$VPS_PATH/"

echo "chalk: live at $URL"
