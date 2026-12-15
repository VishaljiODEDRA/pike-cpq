from decimal import Decimal

import pytest

from app.engines.costing_engine import money
from app.services.quotation_service import (
    generate_quotation,
)
from app.services.shipping_service import (
    calculate_shipping,
)

D = Decimal


@pytest.fixture
def standard_result(
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    return generate_quotation(
        request,
        today=today,
    )


@pytest.fixture
def standard_quote(standard_result):

    assert standard_result["valid"] is True

    return standard_result["quotation"]


def test_valid_quotation_generated(
    standard_result,
):

    assert standard_result["valid"] is True

    assert standard_result["status"] == "proposed"

    assert standard_result["issues"] == []

    assert standard_result["quotation"] is not None


def test_total_swatch_quantity(
    standard_quote,
):

    assert standard_quote["distinct_swatches"] == 1

    assert standard_quote["total_swatches"] == 100


# TC13
def test_multiple_material_costs(
    make_request,
    multi_material_payload,
    today,
    use_test_config,
):

    request = make_request(
        **multi_material_payload
    )

    result = generate_quotation(
        request,
        today=today,
    )

    assert result["valid"] is True

    quote = result["quotation"]

    assert quote["distinct_swatches"] == 7

    assert quote["total_swatches"] == 700

    breakdown = {
        item["material_id"]: item
        for item in quote["material_breakdown"]
    }

    assert len(breakdown) == 2

    assert (
        breakdown["velvet"]["swatch_quantity"]
        == 400
    )

    assert (
        breakdown["linen"]["swatch_quantity"]
        == 300
    )

    assert (
        breakdown["velvet"]["cost"]
        == D("120.96")
    )

    assert (
        breakdown["linen"]["cost"]
        == D("59.40")
    )

    assert quote["material_cost"] == D("180.36")


# TC15
def test_cotton_material_consumption(
    standard_quote,
):

    material = standard_quote[
        "material_breakdown"
    ][0]

    assert material["net_area_m2"] == D("1.50")

    assert material["gross_area_m2"] == D("1.62")

    assert (
        standard_quote["material_area_m2"]
        == D("1.62")
    )


def test_cotton_material_cost(
    standard_quote,
):

    assert (
        standard_quote["material_cost"]
        == D("12.96")
    )


# TC16
def test_labour_cost(
    standard_quote,
):

    assert (
        standard_quote["labour_cost"]
        == D("29.42")
    )


def test_labour_hours(
    standard_quote,
):

    assert (
        standard_quote["labour_hours"]
        == D("1.75")
    )


# TC17
def test_machine_cost(
    standard_quote,
):

    assert (
        standard_quote["machine_cost"]
        == D("40.83")
    )


def test_machine_hours(
    standard_quote,
):

    hours = standard_quote["machine_hours"]

    assert hours.quantize(
        D("0.0001")
    ) == D("1.8833")


def test_standard_binding_cost(
    standard_quote,
):

    assert (
        standard_quote["binding_cost"]
        == D("150.00")
    )


def test_premium_binding_cost(
    make_request,
    today,
    use_test_config,
):

    request = make_request(
        binding_type="premium"
    )

    result = generate_quotation(
        request,
        today=today,
    )

    quote = result["quotation"]

    assert quote["binding_cost"] == D("350.00")


def test_packaging_cost(
    standard_quote,
):

    assert (
        standard_quote["packaging_cost"]
        == D("75.00")
    )


def test_production_cost(
    standard_quote,
):

    assert (
        standard_quote["production_cost"]
        == D("308.21")
    )


def test_shipping_weight(
    standard_quote,
):

    assert (
        standard_quote["shipping_weight_kg"]
        == D("14.375")
    )


def test_standard_shipping_cost(
    standard_quote,
):

    assert (
        standard_quote["shipping_cost"]
        == D("19.50")
    )


def test_express_shipping_cost(
    make_request,
    today,
    use_test_config,
):

    request = make_request(
        shipping_method="express"
    )

    result = generate_quotation(
        request,
        today=today,
    )

    quote = result["quotation"]

    assert (
        quote["shipping_cost"]
        == D("36.56")
    )


@pytest.mark.parametrize(
    "method, weight, expected",
    [
        ("standard", "0", "8.00"),
        ("standard", "10", "16.00"),
        ("express", "0", "15.00"),
        ("express", "10", "30.00"),
    ],
)
def test_shipping_service(
    config,
    method,
    weight,
    expected,
):

    result = calculate_shipping(
        D(weight),
        method,
        config["shipping"],
    )

    assert result == D(expected)


def test_total_manufacturing_cost(
    standard_quote,
):

    assert (
        standard_quote["total_cost"]
        == D("327.71")
    )


# TC18
def test_gross_margin_selling_price(
    standard_quote,
):

    assert (
        standard_quote["target_margin"]
        == D("0.30")
    )

    assert (
        standard_quote["quote_total"]
        == D("468.16")
    )

    assert (
        standard_quote["profit"]
        == D("140.45")
    )


def test_effective_gross_margin(
    standard_quote,
):

    effective_margin = standard_quote[
        "effective_margin"
    ]

    assert abs(
        effective_margin - D("0.30")
    ) < D("0.0001")


def test_price_per_book(
    standard_quote,
):

    assert (
        standard_quote["price_per_book"]
        == D("4.68")
    )


@pytest.mark.parametrize(
    "margin, expected_total",
    [
        ("0.15", "385.54"),
        ("0.30", "468.16"),
        ("0.50", "655.42"),
    ],
)
def test_margin_boundaries(
    make_request,
    today,
    use_test_config,
    margin,
    expected_total,
):

    request = make_request(
        margin=margin
    )

    result = generate_quotation(
        request,
        today=today,
    )

    quote = result["quotation"]

    assert (
        quote["quote_total"]
        == D(expected_total)
    )


# TC19
def test_shipping_margin_disabled(
    make_request,
    today,
    use_test_config,
):

    use_test_config["shipping"][
        "apply_margin_to_shipping"
    ] = False

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    quote = result["quotation"]

    assert quote["shipping_cost"] == D("19.50")

    assert quote["quote_total"] == D("459.80")


def test_currency_and_vat(
    standard_quote,
):

    assert standard_quote["currency"] == "GBP"

    assert standard_quote["vat_included"] is False


@pytest.mark.parametrize(
    "value, expected",
    [
        ("12.344", "12.34"),
        ("12.345", "12.35"),
        ("12.346", "12.35"),
        ("0.005", "0.01"),
        ("100", "100.00"),
    ],
)
def test_monetary_rounding(
    value,
    expected,
):

    result = money(D(value))

    assert result == D(expected)

    assert result.as_tuple().exponent == -2


def test_financial_values_use_decimal(
    standard_quote,
):

    monetary_fields = [
        "material_cost",
        "labour_cost",
        "machine_cost",
        "binding_cost",
        "packaging_cost",
        "shipping_cost",
        "production_cost",
        "total_cost",
        "profit",
        "quote_total",
        "price_per_book",
    ]

    for field in monetary_fields:

        value = standard_quote[field]

        assert isinstance(value, Decimal)

        assert value.as_tuple().exponent == -2


def test_invalid_configuration_has_no_price(
    make_request,
    today,
    use_test_config,
):

    request = make_request(
        number_of_books=9
    )

    result = generate_quotation(
        request,
        today=today,
    )

    assert result["valid"] is False

    assert result["status"] == "invalid"

    assert result["quotation"] is None


def test_complexity_increases_production_time(
    make_request,
    today,
    use_test_config,
):

    standard = generate_quotation(
        make_request(),
        today=today,
    )["quotation"]

    complex_order = generate_quotation(
        make_request(
            binding_type="premium",
            swatch_width_mm=120,
        ),
        today=today,
    )["quotation"]

    assert (
        complex_order["complexity"]["multiplier"]
        > standard["complexity"]["multiplier"]
    )

    assert (
        complex_order["labour_hours"]
        > standard["labour_hours"]
    )

    assert (
        complex_order["machine_hours"]
        > standard["machine_hours"]
    )