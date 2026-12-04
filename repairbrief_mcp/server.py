from typing import Any

from mcp.server.fastmcp import FastMCP

from repairbrief.requirements import get_form_requirements
from repairbrief.service import build_preview

mcp = FastMCP("RepairBrief")


@mcp.tool()
def build_repair_offer_preview(offer: dict[str, Any]) -> dict[str, Any]:
    """Validate repair-offer details and return a dated, non-persisted preview."""
    return build_preview(offer)


@mcp.tool()
def get_repair_form_requirements() -> dict[str, Any]:
    """Return the EU repair-form field checklist and its legal source."""
    return get_form_requirements()


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
