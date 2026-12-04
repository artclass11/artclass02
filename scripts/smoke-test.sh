#!/usr/bin/env bash
set -Eeuo pipefail
test -s README.md
test -s app/main.py
test -s web/index.html
test -s docs/PROJECT_BRIEF.md
python -m compileall -q app mcp
echo 'Starter checks passed.'
