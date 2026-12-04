#!/usr/bin/env bash
set -Eeuo pipefail
test -s README.md
test -s repairbrief/main.py
test -s web/index.html
test -s docs/PROJECT_BRIEF.md
python -m compileall -q repairbrief repairbrief_mcp
pytest -q
echo 'RepairBrief checks passed.'
