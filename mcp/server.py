from typing import Any


def health() -> dict[str, Any]:
    return {"status": "healthy", "tool": "artclass-health"}


TOOLS = {"artclass_health": health}
