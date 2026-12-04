from datetime import date

from fastapi.testclient import TestClient

from repairbrief.main import app
from repairbrief.service import build_preview

client = TestClient(app)


def sample_offer() -> dict:
    return {
        "repairer": {
            "identity": "Northstar Repair",
            "address": "10 Market Street",
            "telephone": "+44 20 1234 5678",
            "email": "hello@example.com",
        },
        "good": "Laptop, model A",
        "nature_of_defect": "Battery no longer holds a charge",
        "suggested_repair": "Replace battery and test charging",
        "fixed_price": "89.50",
        "time_to_complete_days": 3,
        "temporary_replacement_available": False,
        "handover_place": "Northstar Repair, 10 Market Street",
        "validity_days": 30,
    }


def test_preview_is_validated_and_valid_for_at_least_30_days():
    response = client.post("/api/v1/repair-offers/preview", json=sample_offer())

    assert response.status_code == 200
    body = response.json()
    assert body["issued_on"] == date.today().isoformat()
    assert body["valid_until"] > body["issued_on"]
    assert body["offer"]["fixed_price"] == "89.50"
    assert "not legal advice" in body["notice"]


def test_calculated_price_requires_a_cap_and_replacement_cost():
    offer = sample_offer()
    offer.pop("fixed_price")
    offer["price_calculation_method"] = "Parts plus 30 minutes labor"
    offer["maximum_price"] = "150.00"
    offer["temporary_replacement_available"] = True

    response = client.post("/api/v1/repair-offers/preview", json=offer)

    assert response.status_code == 422
    assert "temporary replacement cost" in response.text


def test_validation_error_does_not_echo_submitted_personal_data():
    offer = sample_offer()
    offer["repairer"]["email"] = "not-an-email"

    response = client.post("/api/v1/repair-offers/preview", json=offer)

    assert response.status_code == 422
    assert "hello@example.com" not in response.text
    assert '"input"' not in response.text


def test_preview_calculation_is_deterministic_for_given_date():
    result = build_preview(sample_offer(), issued_on=date(2026, 1, 1))

    assert result["issued_on"] == "2026-01-01"
    assert result["valid_until"] == "2026-01-31"


def test_homepage_and_security_headers():
    response = client.get("/")
    script = client.get("/assets/app.js")

    assert response.status_code == 200
    assert "RepairBrief" in response.text
    assert script.status_code == 200
    assert "create repair offer" in script.text.lower()
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["cache-control"] == "no-store"


def test_health_and_requirements():
    assert client.get("/health").json() == {
        "status": "healthy",
        "project": "repairbrief",
    }
    requirements = client.get("/api/v1/form-requirements").json()
    assert requirements["minimum_validity_days"] == 30
    assert "not legal advice" in requirements["notice"]


def test_capped_estimate_accepts_zero_cost_replacement_and_service():
    offer = sample_offer()
    offer.pop("fixed_price")
    offer["price_calculation_method"] = "Parts plus 30 minutes labor"
    offer["maximum_price"] = "150.00"
    offer["temporary_replacement_available"] = True
    offer["temporary_replacement_cost"] = "0.00"
    offer["ancillary_services"] = [{"name": "Delivery", "cost": "12.50"}]

    response = client.post("/api/v1/repair-offers/preview", json=offer)

    assert response.status_code == 200
    body = response.json()
    assert body["offer"]["maximum_price"] == "150.00"
    assert body["offer"]["temporary_replacement_cost"] == "0.00"
    assert body["offer"]["ancillary_services"][0]["cost"] == "12.50"
