import re
from copy import deepcopy
from datetime import timedelta

import pytest


def test_health_endpoint(client):

    response = client.get(
        "/api/health"
    )

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy"
    }


def test_materials_endpoint(client):

    response = client.get(
        "/api/materials"
    )

    assert response.status_code == 200

    data = response.json()

    assert "version" in data

    assert "materials" in data

    assert len(data["materials"]) > 0


def test_material_catalogue_structure(client):

    response = client.get(
        "/api/materials"
    )

    materials = response.json()["materials"]

    for material in materials:

        assert "id" in material

        assert "name" in material

        assert "colours" in material

        assert len(material["colours"]) > 0

        for colour in material["colours"]:

            assert "id" in colour

            assert "name" in colour

            assert "hex" in colour


def test_material_endpoint_hides_internal_rates(
    client,
):

    response = client.get(
        "/api/materials"
    )

    materials = response.json()["materials"]

    for material in materials:

        assert "cost_per_m2" not in material

        assert "wastage_rate" not in material

        assert "handling_multiplier" not in material

        assert "weight_kg_per_m2" not in material

        assert "specialist_handling" not in material


def test_rules_endpoint(client):

    response = client.get(
        "/api/rules"
    )

    assert response.status_code == 200

    rules = response.json()

    assert rules["minimum_books"] == 10

    assert rules["maximum_books"] == 10000

    assert rules["maximum_swatches_per_book"] == 60

    assert rules["default_margin"] == "0.30"

    assert rules["minimum_margin"] == "0.15"

    assert rules["maximum_margin"] == "0.50"


def test_rules_hide_internal_complexity_data(
    client,
):

    response = client.get(
        "/api/rules"
    )

    rules = response.json()

    assert "complexity" not in rules


# TC01
def test_calculate_valid_quote(
    client,
    valid_payload,
):

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["valid"] is True

    assert data["status"] == "proposed"

    assert data["issues"] == []

    assert data["quotation"]["quote_total"] == (
        "468.16"
    )

    assert data["quotation"]["total_swatches"] == 100


def test_calculation_preserves_decimal_strings(
    client,
    valid_payload,
):

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    quote = response.json()["quotation"]

    assert isinstance(
        quote["quote_total"],
        str,
    )

    assert isinstance(
        quote["material_cost"],
        str,
    )

    assert quote["target_margin"] == "0.30"

    assert quote["binding_cost"] == "150.00"

    assert quote["shipping_cost"] == "19.50"


def test_calculation_hides_internal_configuration(
    client,
    valid_payload,
):

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    data = response.json()

    assert "configuration_snapshot" not in data


def test_quote_validity_period(
    client,
    valid_payload,
    today,
):

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    data = response.json()

    expected_expiry = today + timedelta(days=30)

    assert data["generated_on"] == today.isoformat()

    assert data["valid_until"] == (
        expected_expiry.isoformat()
    )


def test_quote_contains_configuration_versions(
    client,
    valid_payload,
    use_test_config,
):

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    versions = response.json()["versions"]

    for key, configuration in use_test_config.items():

        assert versions[key] == (
            configuration["version"]
        )


def test_calculate_multiple_materials(
    client,
    multi_material_payload,
):

    response = client.post(
        "/api/quotes/calculate",
        json=multi_material_payload,
    )

    assert response.status_code == 200

    quote = response.json()["quotation"]

    assert quote["distinct_swatches"] == 7

    assert quote["total_swatches"] == 700

    assert quote["complexity"]["score"] == 5

    assert quote["complexity"]["level"] == (
        "Moderate"
    )

    assert quote["complexity"]["multiplier"] == (
        "1.15"
    )


def test_invalid_business_configuration(
    client,
    valid_payload,
):

    valid_payload["number_of_books"] = 9

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["valid"] is False

    assert data["status"] == "invalid"

    assert data["quotation"] is None

    assert any(
        issue["rule_id"] == "BR01"
        for issue in data["issues"]
    )


# TC22
@pytest.mark.parametrize(
    "field, invalid_value",
    [
        ("customer_name", ""),
        ("number_of_books", 0),
        ("number_of_books", -1),
        ("number_of_books", 2.5),
        ("swatch_width_mm", 0),
        ("swatch_height_mm", -5),
        ("binding_type", "invalid"),
        ("shipping_method", "invalid"),
        ("margin", "1.00"),
        ("margin", "-0.10"),
        ("required_date", "invalid-date"),
        ("materials", []),
    ],
)
def test_invalid_api_payload(
    client,
    valid_payload,
    field,
    invalid_value,
):

    valid_payload[field] = invalid_value

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 422

    assert "detail" in response.json()


def test_missing_required_field(
    client,
    valid_payload,
):

    del valid_payload["customer_name"]

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 422


def test_material_without_colours(
    client,
    valid_payload,
):

    valid_payload["materials"][0]["colour_ids"] = []

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 422


def test_reject_client_supplied_price(
    client,
    valid_payload,
):

    valid_payload["quote_total"] = "1.00"

    response = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert response.status_code == 422


def test_reject_client_supplied_configuration(
    client,
    valid_payload,
):

    valid_payload["configuration_snapshot"] = {
        "production": {
            "labour": {
                "cutting_hourly_rate": "0.01"
            }
        }
    }

    response = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert response.status_code == 422


def test_manual_review_status(
    client,
    valid_payload,
):

    valid_payload["additional_requirements"] = (
        "Custom embroidered cover."
    )

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["valid"] is True

    assert data["status"] == "review_required"

    assert any(
        issue["rule_id"] == "BR13"
        and issue["severity"] == "warning"
        for issue in data["issues"]
    )


# TC27
def test_save_valid_quotation(
    client,
    valid_payload,
):

    response = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert response.status_code == 201

    data = response.json()

    assert data["id"]

    assert re.fullmatch(
        r"[1-9][0-9]{3}",
        data["id"],
    )

    assert data["result"]["valid"] is True

    assert (
        data["result"]["quotation"]["quote_total"]
        == "468.16"
    )

    assert (
        "configuration_snapshot"
        not in data["result"]
    )


def test_cannot_save_invalid_quote(
    client,
    valid_payload,
):

    valid_payload["number_of_books"] = 9

    response = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert response.status_code == 422

    issues = response.json()["detail"]

    assert any(
        issue["rule_id"] == "BR01"
        for issue in issues
    )


# TC28
def test_retrieve_saved_quotation(
    client,
    valid_payload,
):

    created = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert created.status_code == 201

    quote_id = created.json()["id"]

    response = client.get(
        f"/api/quotes/{quote_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == quote_id

    assert data["request"] == valid_payload

    assert data["result"] == created.json()["result"]

    assert (
        "configuration_snapshot"
        not in data["result"]
    )


def test_unknown_quotation_returns_404(client):

    response = client.get(
        "/api/quotes/non-existent-id"
    )

    assert response.status_code == 404

    assert response.json()["detail"] == (
        "Quotation not found."
    )


def test_saved_quote_uses_current_configuration(
    client,
    valid_payload,
    use_test_config,
):

    preview = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    original = deepcopy(
        preview.json()["quotation"]
    )

    cotton = next(
        material
        for material in use_test_config[
            "materials"
        ]["materials"]
        if material["id"] == "cotton"
    )

    cotton["cost_per_m2"] = "10.00"

    saved = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert saved.status_code == 201

    saved_quote = saved.json()["result"]["quotation"]

    assert original["material_cost"] == "12.96"

    assert saved_quote["material_cost"] == "16.20"

    assert (
        saved_quote["quote_total"]
        != original["quote_total"]
    )

def test_expanded_catalogue_version(client):

    response = client.get("/api/materials")

    assert response.status_code == 200

    data = response.json()

    assert data["version"] == "1.1.0"


def test_catalogue_contains_four_materials(client):

    response = client.get("/api/materials")

    materials = response.json()["materials"]

    assert len(materials) == 4

    material_ids = {
        material["id"]
        for material in materials
    }

    assert material_ids == {
        "cotton",
        "linen",
        "velvet",
        "polyester",
    }


@pytest.mark.parametrize(
    "material_id",
    [
        "cotton",
        "linen",
        "velvet",
        "polyester",
    ],
)
def test_each_material_has_sixteen_colours(
    client,
    material_id,
):

    response = client.get("/api/materials")

    materials = response.json()["materials"]

    material = next(
        item
        for item in materials
        if item["id"] == material_id
    )

    assert len(material["colours"]) == 16


def test_catalogue_contains_64_combinations(client):

    response = client.get("/api/materials")

    materials = response.json()["materials"]

    combinations = {
        (material["id"], colour["id"])
        for material in materials
        for colour in material["colours"]
    }

    assert len(combinations) == 64


def test_unique_colour_ids_per_material(client):

    response = client.get("/api/materials")

    materials = response.json()["materials"]

    for material in materials:

        colour_ids = [
            colour["id"]
            for colour in material["colours"]
        ]

        assert len(colour_ids) == len(set(colour_ids))


def test_colour_hexadecimal_values(client):

    response = client.get("/api/materials")

    materials = response.json()["materials"]

    for material in materials:

        for colour in material["colours"]:

            assert re.fullmatch(
                r"#[0-9A-Fa-f]{6}",
                colour["hex"],
            )


def test_colour_names_are_present(client):

    response = client.get("/api/materials")

    materials = response.json()["materials"]

    for material in materials:

        for colour in material["colours"]:

            assert colour["name"].strip()


def test_catalogue_supports_capacity_boundary(client):

    materials = client.get(
        "/api/materials"
    ).json()["materials"]

    rules = client.get(
        "/api/rules"
    ).json()

    available_swatches = sum(
        len(material["colours"])
        for material in materials
    )

    maximum_swatches = rules[
        "maximum_swatches_per_book"
    ]

    assert available_swatches > maximum_swatches


def test_new_catalogue_version_in_quotation(
    client,
    valid_payload,
):

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["valid"] is True

    assert data["versions"]["materials"] == "1.1.0"

    assert data["versions"]["rules"] == "1.0.0"


def test_original_cotton_quotation_unchanged(
    client,
    valid_payload,
):

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 200

    quotation = response.json()["quotation"]

    assert quotation["material_cost"] == "12.96"

    assert quotation["quote_total"] == "468.16"

def test_api_accepts_60_actual_swatches(
    client,
    valid_payload,
):

    response = client.get("/api/materials")

    materials = response.json()["materials"]

    selections = []

    for material in materials:

        colour_count = (
            12
            if material["id"] == "polyester"
            else 16
        )

        selections.append(
            {
                "material_id": material["id"],
                "colour_ids": [
                    colour["id"]
                    for colour in material[
                        "colours"
                    ][:colour_count]
                ],
            }
        )

    valid_payload["materials"] = selections

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["valid"] is True

    quote = data["quotation"]

    assert quote["distinct_swatches"] == 60

    assert quote["total_swatches"] == 6000

    assert quote["complexity"]["score"] == 7

    assert quote["complexity"]["level"] == "Complex"

    assert (
        quote["complexity"]["multiplier"]
        == "1.35"
    )

    assert (
        "High distinct swatch count"
        in quote["complexity"]["reasons"]
    )

def test_api_rejects_61_actual_swatches(
    client,
    valid_payload,
):

    materials = client.get(
        "/api/materials"
    ).json()["materials"]

    selections = []

    for material in materials:

        colour_count = (
            13
            if material["id"] == "polyester"
            else 16
        )

        selections.append(
            {
                "material_id": material["id"],
                "colour_ids": [
                    colour["id"]
                    for colour in material[
                        "colours"
                    ][:colour_count]
                ],
            }
        )

    valid_payload["materials"] = selections

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["valid"] is False

    assert data["quotation"] is None

    assert any(
        issue["rule_id"] == "BR07"
        for issue in data["issues"]
    )

    save_response = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert save_response.status_code == 422

def test_four_digit_quotation_retrieval(
    client,
    valid_payload,
):

    created = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert created.status_code == 201

    quote_id = created.json()["id"]

    assert quote_id == "1000"

    retrieved = client.get(
        f"/api/quotes/{quote_id}"
    )

    assert retrieved.status_code == 200

    data = retrieved.json()

    assert data["id"] == "1000"

    assert data["request"]["customer_name"] == (
        "Example Interiors Ltd"
    )

    assert (
        data["result"]["quotation"]["quote_total"]
        == "468.16"
    )