from datetime import date

import pytest

from app.engines.configuration_engine import validate_configuration
from app.repositories.config_repository import get_configuration
from app.schemas import QuoteRequest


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

@pytest.mark.parametrize(
    "swatch_count",
    [1, 16, 20, 21, 32, 48, 59, 60],
)
def test_actual_catalogue_valid_capacity(
    swatch_count,
):

    selections = make_catalogue_selection(
        swatch_count
    )

    request = make_request(
        materials=selections
    )

    issues = validate(request)

    errors = [
        issue
        for issue in issues
        if issue.severity == "error"
    ]

    assert errors == []

    assert sum(
        len(selection["colour_ids"])
        for selection in selections
    ) == swatch_count

@pytest.mark.parametrize(
    "swatch_count",
    [61, 62, 63, 64],
)
def test_actual_catalogue_capacity_exceeded(
    swatch_count,
):

    selections = make_catalogue_selection(
        swatch_count
    )

    request = make_request(
        materials=selections
    )

    issues = validate(request)

    assert any(
        issue.rule_id == "BR07"
        and issue.severity == "error"
        for issue in issues
    )

    assert not any(
        issue.rule_id in {"BR04", "BR05", "BR06"}
        for issue in issues
    )

def test_same_colour_different_materials():

    request = make_request(
        materials=[
            {
                "material_id": "cotton",
                "colour_ids": ["navy"],
            },
            {
                "material_id": "velvet",
                "colour_ids": ["navy"],
            },
        ]
    )

    issues = validate(request)

    assert issues == []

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

@pytest.mark.parametrize(
    "overrides, expected",
    [
        (
            {"number_of_books": 10001},
            {
                ("BR02", "error"),
                ("BR12", "warning"),
            },
        ),
        (
            {
                "materials": [
                    {
                        "material_id": "cotton",
                        "colour_ids": ["white"],
                    },
                    {
                        "material_id": "cotton",
                        "colour_ids": ["navy"],
                    },
                ]
            },
            {("BR03", "error")},
        ),
        (
            {
                "materials": [
                    {
                        "material_id": "cotton",
                        "colour_ids": ["white", "white"],
                    }
                ]
            },
            {("BR05", "error")},
        ),
        (
            {
                "materials": [
                    {
                        "material_id": "cotton",
                        "colour_ids": ["missing-colour"],
                    }
                ]
            },
            {("BR06", "error")},
        ),
        (
            {"swatch_width_mm": 49},
            {("BR08", "error")},
        ),
        (
            {"required_date": "2026-12-18"},
            {("BR10", "warning")},
        ),
        (
            {"number_of_books": 1001},
            {("BR12", "warning")},
        ),
    ],
    ids=[
        "above-maximum-books",
        "duplicate-material",
        "duplicate-colour",
        "unavailable-colour",
        "width-below-minimum",
        "short-lead-time",
        "large-order-review",
    ],
)

def test_configuration_rules(overrides, expected):

    issues = validate(
        make_request(**overrides)
    )

    assert {
        (issue.rule_id, issue.severity)
        for issue in issues
    } == expected

def make_catalogue_selection(swatch_count):
    """Select a given number of actual catalogue combinations."""

    config = get_configuration()

    materials = config["materials"]["materials"]

    remaining = swatch_count

    selections = []

    for material in materials:

        if remaining <= 0:
            break

        available_colours = material["colours"]

        selected_colours = available_colours[:remaining]

        if selected_colours:

            selections.append(
                {
                    "material_id": material["id"],
                    "colour_ids": [
                        colour["id"]
                        for colour in selected_colours
                    ],
                }
            )

            remaining -= len(selected_colours)

    assert remaining == 0, (
        "The material catalogue does not contain "
        "enough colour combinations for this test."
    )

    return selections