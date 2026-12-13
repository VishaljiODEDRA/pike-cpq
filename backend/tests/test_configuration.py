from datetime import date

from app.schemas import QuoteRequest
from app.engines.configuration_engine import (
    validate_configuration
)
from app.repositories.config_repository import (
    get_configuration
)


def make_request(**overrides):

    data = {
        "customer_name": "Test Customer",
        "materials": [
            {
                "material_id": "cotton",
                "colour_ids": ["white"]
            }
        ],
        "number_of_books": 100,
        "swatch_width_mm": 100,
        "swatch_height_mm": 150,
        "binding_type": "standard",
        "shipping_method": "standard",
        "required_date": "2027-01-15",
        "margin": "0.30"
    }

    data.update(overrides)

    return QuoteRequest(**data)


def validate(request):

    config = get_configuration()

    return validate_configuration(
        request,
        config["rules"],
        config["materials"]["materials"],
        date(2026, 12, 13)
    )


def test_valid_configuration():

    assert validate(make_request()) == []


def test_minimum_quantity():

    issues = validate(
        make_request(number_of_books=9)
    )

    assert any(
        issue.rule_id == "BR01"
        for issue in issues
    )


def test_invalid_material():

    issues = validate(
        make_request(
            materials=[
                {
                    "material_id": "unknown",
                    "colour_ids": ["white"]
                }
            ]
        )
    )

    assert any(
        issue.rule_id == "BR04"
        for issue in issues
    )


def test_past_required_date():

    issues = validate(
        make_request(
            required_date="2026-12-01"
        )
    )

    assert any(
        issue.rule_id == "BR09"
        for issue in issues
    )


def test_invalid_margin():

    issues = validate(
        make_request(margin="0.10")
    )

    assert any(
        issue.rule_id == "BR11"
        for issue in issues
    )