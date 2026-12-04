from datetime import date, timedelta
from typing import Any

from repairbrief.models import RepairOffer


def build_preview(
    offer: RepairOffer | dict[str, Any], issued_on: date | None = None
) -> dict[str, Any]:
    validated = (
        offer if isinstance(offer, RepairOffer) else RepairOffer.model_validate(offer)
    )
    issue_date = issued_on or date.today()
    return {
        "form_name": "European Repair Information Form",
        "issued_on": issue_date.isoformat(),
        "valid_until": (issue_date + timedelta(days=validated.validity_days)).isoformat(),
        "offer": validated.model_dump(mode="json"),
        "notice": (
            "Template only; not legal advice or a compliance certification. "
            "Check applicable national rules before use."
        ),
    }
