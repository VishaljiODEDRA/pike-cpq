from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class MaterialSelection(BaseModel):
    model_config = ConfigDict(extra="forbid")

    material_id: str = Field(min_length=1)
    colour_ids: list[str] = Field(
        min_length=1,
        max_length=100
    )


class QuoteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    customer_name: str = Field(
        min_length=1,
        max_length=150
    )

    materials: list[MaterialSelection] = Field(
        min_length=1,
        max_length=20
    )

    number_of_books: int = Field(
        gt=0,
        le=100000,
        strict=True
    )

    swatch_width_mm: int = Field(
        gt=0,
        le=1000,
        strict=True
    )

    swatch_height_mm: int = Field(
        gt=0,
        le=1000,
        strict=True
    )

    binding_type: Literal["standard", "premium"]

    shipping_method: Literal["standard", "express"]

    required_date: date

    margin: Decimal = Field(
        ge=Decimal("0"),
        lt=Decimal("1")
    )

    additional_requirements: str = Field(
        default="",
        max_length=2000
    )


class ValidationIssue(BaseModel):
    rule_id: str
    field: str
    message: str
    severity: Literal["error", "warning"]