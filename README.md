# artclass02

**Project slot:** 02 / 99

An original, secure, AI-assisted product slot in the ArtClass 99 series.

## Overview

This repository is a commercial MVP baseline. The project brief, API, MCP adapter,
web landing page, tests, CI, and self-improvement workflow live here.

## Local development

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e .
uvicorn app.main:app --reload
pytest
```

## Included surfaces

- `app/` — FastAPI HTTP service
- `mcp/` — MCP-compatible tool adapter
- `web/` — minimal static landing page
- `docs/PROJECT_BRIEF.md` — problem, scope, validation, and market plan
- `docs/RESEARCH.md` — evidence and hypothesis log
- `.github/workflows/` — CI and scheduled maintenance

## Commercial use

Commercial acquisition: [https://www.instagram.com/amormagics/](https://www.instagram.com/amormagics/)

Source is public for evaluation. Commercial use, copying, redistribution, and
derivative works require a written license from the owner.
