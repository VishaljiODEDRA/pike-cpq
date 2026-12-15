from decimal import Decimal

import pytest

from app.engines.complexity_engine import (
    calculate_complexity,
)


def complexity(request, config):
    """Calculate complexity using isolated configuration."""

    return calculate_complexity(
        request,
        config["materials"]["materials"],
        config["rules"],
    )


def test_standard_cotton_complexity(
    make_request,
    config,
):

    request = make_request()

    result = complexity(
        request,
        config,
    )

    assert result["score"] == 0

    assert result["level"] == "Standard"

    assert result["multiplier"] == Decimal("1.00")

    assert result["reasons"] == []


def test_multiple_materials_score(
    make_request,
    config,
):

    request = make_request(
        materials=[
            {
                "material_id": "cotton",
                "colour_ids": ["white"],
            },
            {
                "material_id": "linen",
                "colour_ids": ["cream"],
            },
        ]
    )

    result = complexity(
        request,
        config,
    )

    assert result["score"] == 2

    assert result["level"] == "Standard"

    assert (
        "Multiple textile materials"
        in result["reasons"]
    )


def test_specialist_material_complexity(
    make_request,
    config,
):

    request = make_request(
        materials=[
            {
                "material_id": "velvet",
                "colour_ids": ["navy"],
            }
        ]
    )

    result = complexity(
        request,
        config,
    )

    assert result["score"] == 3

    assert result["level"] == "Moderate"

    assert result["multiplier"] == Decimal("1.15")

    assert (
        "Specialist material handling"
        in result["reasons"]
    )


def test_premium_binding_complexity(
    make_request,
    config,
):

    request = make_request(
        binding_type="premium"
    )

    result = complexity(
        request,
        config,
    )

    assert result["score"] == 2

    assert (
        "Premium binding"
        in result["reasons"]
    )


def test_non_standard_dimensions_complexity(
    make_request,
    config,
):

    request = make_request(
        swatch_width_mm=120,
        swatch_height_mm=180,
    )

    result = complexity(
        request,
        config,
    )

    assert result["score"] == 2

    assert (
        "Non-standard swatch dimensions"
        in result["reasons"]
    )


# TC14
def test_velvet_and_linen_complexity(
    make_request,
    config,
    multi_material_payload,
):

    request = make_request(
        **multi_material_payload
    )

    result = complexity(
        request,
        config,
    )

    assert result["score"] == 5

    assert result["level"] == "Moderate"

    assert result["multiplier"] == Decimal("1.15")

    assert len(result["reasons"]) == 2

    assert (
        "Multiple textile materials"
        in result["reasons"]
    )

    assert (
        "Specialist material handling"
        in result["reasons"]
    )


def test_complex_order(
    make_request,
    config,
    multi_material_payload,
):

    multi_material_payload["binding_type"] = (
        "premium"
    )

    request = make_request(
        **multi_material_payload
    )

    result = complexity(
        request,
        config,
    )

    assert result["score"] == 7

    assert result["level"] == "Complex"

    assert result["multiplier"] == Decimal("1.35")


def test_bespoke_order(
    make_request,
    config,
    multi_material_payload,
):

    multi_material_payload.update(
        {
            "binding_type": "premium",
            "swatch_width_mm": 120,
            "swatch_height_mm": 180,
        }
    )

    request = make_request(
        **multi_material_payload
    )

    result = complexity(
        request,
        config,
    )

    assert result["score"] == 9

    assert result["level"] == "Bespoke"

    assert result["multiplier"] == Decimal("1.60")


@pytest.mark.parametrize(
    "colour_count, expected_score",
    [
        (20, 0),
        (21, 2),
    ],
)
def test_high_swatch_count_threshold(
    make_request,
    config,
    colour_count,
    expected_score,
):

    colour_ids = [
        f"colour_{index}"
        for index in range(colour_count)
    ]

    cotton = next(
        material
        for material in config["materials"]["materials"]
        if material["id"] == "cotton"
    )

    cotton["colours"] = [
        {
            "id": colour_id,
            "name": colour_id,
            "hex": "#FFFFFF",
        }
        for colour_id in colour_ids
    ]

    request = make_request(
        materials=[
            {
                "material_id": "cotton",
                "colour_ids": colour_ids,
            }
        ]
    )

    result = complexity(
        request,
        config,
    )

    assert result["score"] == expected_score

    if colour_count > 20:
        assert (
            "High distinct swatch count"
            in result["reasons"]
        )


def test_complexity_multiplier_is_decimal(
    make_request,
    config,
):

    request = make_request()

    result = complexity(
        request,
        config,
    )

    assert isinstance(
        result["multiplier"],
        Decimal,
    )


def test_incomplete_complexity_configuration(
    make_request,
    config,
):

    config["rules"]["complexity"]["levels"] = []

    request = make_request()

    with pytest.raises(
        ValueError,
        match="Complexity configuration is incomplete",
    ):
        complexity(
            request,
            config,
        )

@pytest.mark.parametrize(
    "swatch_count, expected_score, expected_level",
    [
        (20, 2, "Standard"),
        (21, 4, "Moderate"),
        (32, 4, "Moderate"),
    ],
)
def test_actual_catalogue_complexity_threshold(
    make_request,
    config,
    swatch_count,
    expected_score,
    expected_level,
):

    materials = config["materials"]["materials"]

    cotton = next(
        material
        for material in materials
        if material["id"] == "cotton"
    )

    linen = next(
        material
        for material in materials
        if material["id"] == "linen"
    )

    cotton_colours = [
        colour["id"]
        for colour in cotton["colours"]
    ]

    linen_colours = [
        colour["id"]
        for colour in linen["colours"]
    ]

    remaining = swatch_count - len(cotton_colours)

    request = make_request(
        materials=[
            {
                "material_id": "cotton",
                "colour_ids": cotton_colours,
            },
            {
                "material_id": "linen",
                "colour_ids": linen_colours[:remaining],
            },
        ]
    )

    result = calculate_complexity(
        request,
        materials,
        config["rules"],
    )

    assert result["score"] == expected_score

    assert result["level"] == expected_level

    if swatch_count > 20:

        assert (
            "High distinct swatch count"
            in result["reasons"]
        )

    else:

        assert (
            "High distinct swatch count"
            not in result["reasons"]
        )