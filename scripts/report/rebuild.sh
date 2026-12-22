#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
PYTHON="${PYTHON:-python3}"
"$PYTHON" scripts/report/export_report_data.py
"$PYTHON" scripts/report/finalize_report.py
"$PYTHON" scripts/report/editorial_pass.py
"$PYTHON" scripts/report/build_report.py
