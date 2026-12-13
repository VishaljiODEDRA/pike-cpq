from datetime import date
from decimal import Decimal

from app.schemas import QuoteRequest
from app.services.quotation_service import (
    generate_quotation
)


def test_cotton_material_cost():

    request = QuoteRequest(
        customer_name="Test Customer",
        materials=[
            {
                "material_id": "cotton",
                "colour_ids": ["white"]
            }
        ],
        number_of_books=100,
        swatch_width_mm=100,
        swatch_height_mm=150,
        binding_type="standard",
        shipping_method="standard",
        required_date="2027-01-15",
        margin="0.30"
    )

    result = generate_quotation(
        request,
        today=date(2026, 12, 13)
    )

    quote = result["quotation"]

    assert result["valid"] is True

    assert quote["total_swatches"] == 100

    assert quote["material_area_m2"] == (
        Decimal("1.62")
    )

    assert quote["material_cost"] == (
        Decimal("12.96")
    )

    assert quote["quote_total"] > (
        quote["total_cost"]
    )

    assert abs(
        quote["effective_margin"]
        - Decimal("0.30")
    ) < Decimal("0.0001")