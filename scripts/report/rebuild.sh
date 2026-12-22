#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

if [[ -n "${PYTHON:-}" ]]; then
  :
elif python3 -c "import pandas" >/dev/null 2>&1; then
  PYTHON=python3
elif [[ -x "$ROOT/.venv/bin/python" ]] && "$ROOT/.venv/bin/python" -c "import pandas" >/dev/null 2>&1; then
  PYTHON="$ROOT/.venv/bin/python"
else
  echo "Need a Python interpreter with pandas. Set PYTHON=/path/to/python." >&2
  exit 1
fi

"$PYTHON" scripts/report/export_report_data.py
"$PYTHON" scripts/report/finalize_report.py
"$PYTHON" scripts/report/editorial_pass.py
"$PYTHON" scripts/report/build_report.py
