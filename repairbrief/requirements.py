from typing import Any


def get_form_requirements() -> dict[str, Any]:
    return {
        "source": "Directive (EU) 2024/1799, Article 4 and Annex I",
        "source_url": "https://eur-lex.europa.eu/eli/dir/2024/1799/oj/eng",
        "notice": (
            "Repairers may provide this form. This checklist is not legal advice "
            "or a compliance certification."
        ),
        "minimum_validity_days": 30,
        "fields": [
            "repairer identity and contact details",
            "good and defect",
            "suggested repair",
            "price or calculation method and maximum price",
            "time to complete",
            "temporary replacement availability and cost",
            "handover place",
            "ancillary services and costs, if offered",
            "form validity period",
            "additional information, if applicable",
        ],
    }
