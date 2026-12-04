# RepairBrief

**ArtClass 99 · project 02**
Working name; trademark and domain clearance have not been performed.

RepairBrief turns repair details into a clear, printable repair offer. It is
designed for independent repairers who want a focused alternative to adopting a
full shop-management platform just to prepare an offer.

The form follows the information categories in Annex I of Directive (EU)
2024/1799. The directive says repairers *may* provide the form; it is not a
general mandate to use this software. This project is not legal advice and does
not certify compliance with EU or national law.

## What works

- Responsive form and print-to-PDF preview.
- Stateless FastAPI validation and preview endpoint.
- Real stdio MCP server with tools to build a preview and read form requirements.
- No accounts, database, analytics, cookies, or server-side offer storage.
- Validation for fixed prices or capped estimates, replacement goods, service
  costs, and the minimum 30-day offer validity.

## Run locally

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test]'
uvicorn repairbrief.main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). Offers are submitted to the
local API for validation and returned to the browser; they are not saved.
Use the browser's print dialog to save the generated offer as a PDF.

### API

`POST /api/v1/repair-offers/preview` accepts a JSON offer and returns a
validated preview with issue and expiry dates. `GET /api/v1/form-requirements`
returns the field checklist and source reference. Invalid requests return
field-level errors without echoing submitted values.

### MCP

After installation, run `repairbrief-mcp` over stdio. Available tools:

- `build_repair_offer_preview` — validate an offer and return a dated preview.
- `get_repair_form_requirements` — return the form field checklist and source.

For example, an MCP client can launch the server with:

```json
{
  "mcpServers": {
    "repairbrief": {
      "command": "repairbrief-mcp"
    }
  }
}
```

## Validate the opportunity

The product hypothesis is that small repairers want a fast, private, printable
offer without a broad business platform. Existing repair suites already offer
estimates and custom forms, so this is not evidence of low competition or
willingness to pay. The next validation step is interviews with independent
repairers in EU markets and testing whether they would use or pay for this
standalone workflow. See [the research log](docs/RESEARCH.md).

## Commercial use

Commercial acquisition or licensing: [Instagram @amormagics](https://www.instagram.com/amormagics/).

This repository is publicly viewable and all rights are reserved under the
included license. Public visibility cannot prevent others from viewing or
copying code; do not put trade secrets or credentials here. No trademark,
patent, or freedom-to-operate review has been completed.

## Development

```bash
pytest -q
python scripts/smoke-test.sh
```
