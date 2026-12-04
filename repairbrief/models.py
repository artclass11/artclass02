from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator

Money = Annotated[
    Decimal,
    Field(ge=0, max_digits=12, decimal_places=2),
]
RequiredText = Annotated[str, Field(min_length=1, max_length=1000)]


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class RepairerDetails(StrictModel):
    identity: Annotated[str, Field(min_length=1, max_length=200)]
    address: Annotated[str, Field(min_length=1, max_length=500)]
    telephone: Annotated[str, Field(min_length=1, max_length=80)]
    email: EmailStr
    online_contact: Annotated[str, Field(max_length=300)] | None = None


class AncillaryService(StrictModel):
    name: Annotated[str, Field(min_length=1, max_length=120)]
    description: Annotated[str, Field(max_length=300)] | None = None
    cost: Money


class RepairOffer(StrictModel):
    repairer: RepairerDetails
    good: RequiredText
    nature_of_defect: RequiredText
    suggested_repair: RequiredText
    currency: Annotated[str, Field(pattern=r"^[A-Z]{3}$", min_length=3, max_length=3)] = "EUR"
    fixed_price: Money | None = None
    price_calculation_method: Annotated[str, Field(min_length=1, max_length=500)] | None = None
    maximum_price: Money | None = None
    time_to_complete_days: Annotated[int, Field(gt=0)]
    temporary_replacement_available: bool
    temporary_replacement_cost: Money | None = None
    handover_place: Annotated[str, Field(min_length=1, max_length=500)]
    ancillary_services: list[AncillaryService] = Field(default_factory=list, max_length=20)
    validity_days: Annotated[int, Field(ge=30)] = 30
    additional_information: Annotated[str, Field(max_length=2000)] | None = None

    @model_validator(mode="after")
    def validate_price_and_replacement(self):
        if self.fixed_price is not None:
            if self.price_calculation_method is not None or self.maximum_price is not None:
                raise ValueError(
                    "Use a fixed price or a calculation method with a maximum price, not both."
                )
        elif self.price_calculation_method is None or self.maximum_price is None:
            raise ValueError(
                "Provide a fixed price or both a calculation method and maximum price."
            )

        if self.temporary_replacement_available:
            if self.temporary_replacement_cost is None:
                raise ValueError(
                    "Provide the temporary replacement cost, using 0 if it is free."
                )
        elif self.temporary_replacement_cost is not None:
            raise ValueError(
                "A temporary replacement cost is only valid when one is available."
            )
        return self
