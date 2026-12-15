from copy import deepcopy
from datetime import date, datetime
from decimal import Decimal
from unittest.mock import Mock, patch

import pytest
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from app.models import Quote
from app.repositories.quote_repository import (
    QuoteIdUnavailableError,
    generate_quote_id,
    get_quote,
    save_quote,
)
from app.serialisation import serialise
from app.services.quotation_service import (
    generate_quotation,
)


def test_database_starts_empty(db_session):

    count = db_session.scalar(
        select(func.count()).select_from(Quote)
    )

    assert count == 0


# TC27
def test_repository_saves_quote(
    db_session,
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    quote = save_quote(
        db_session,
        request,
        result,
    )

    assert quote.id is not None

    assert quote.customer_name == (
        "Example Interiors Ltd"
    )

    assert quote.status == "proposed"

    assert quote.created_at is not None

    assert isinstance(quote.id, str)

    assert len(quote.id) == 4

    assert quote.id.isdigit()

    assert 1000 <= int(quote.id) <= 9999

    assert quote.id == "1000"


def test_saved_quote_count(
    db_session,
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    save_quote(
        db_session,
        request,
        result,
    )

    count = db_session.scalar(
        select(func.count()).select_from(Quote)
    )

    assert count == 1


# TC28
def test_repository_retrieves_quote(
    db_session,
    session_factory,
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    saved = save_quote(
        db_session,
        request,
        result,
    )

    quote_id = saved.id

    db_session.close()

    with session_factory() as new_session:

        retrieved = get_quote(
            new_session,
            quote_id,
        )

        assert retrieved is not None

        assert retrieved.id == quote_id

        assert retrieved.customer_name == (
            request.customer_name
        )

        assert retrieved.status == result["status"]


def test_unknown_repository_quote_returns_none(
    db_session,
):

    quote = get_quote(
        db_session,
        "unknown-quotation-id",
    )

    assert quote is None


def test_unique_quotation_ids(
    db_session,
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    first = save_quote(
        db_session,
        request,
        result,
    )

    second = save_quote(
        db_session,
        request,
        result,
    )

    assert first.id == "1000"

    assert second.id == "1001"

    assert first.id != second.id


def test_request_snapshot_preserved(
    db_session,
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    quote = save_quote(
        db_session,
        request,
        result,
    )

    snapshot = quote.request_snapshot

    assert snapshot == serialise(request)

    assert snapshot["margin"] == "0.30"

    assert snapshot["required_date"] == (
        "2027-01-15"
    )

    assert snapshot["number_of_books"] == 100


def test_financial_snapshot_preserves_decimal_strings(
    db_session,
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    saved = save_quote(
        db_session,
        request,
        result,
    )

    snapshot = saved.result_snapshot["quotation"]

    assert snapshot["material_cost"] == "12.96"

    assert snapshot["labour_cost"] == "29.42"

    assert snapshot["machine_cost"] == "40.83"

    assert snapshot["binding_cost"] == "150.00"

    assert snapshot["shipping_cost"] == "19.50"

    assert snapshot["quote_total"] == "468.16"

    assert snapshot["target_margin"] == "0.30"

    assert isinstance(
        snapshot["quote_total"],
        str,
    )


def test_configuration_snapshot_stored(
    db_session,
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    saved = save_quote(
        db_session,
        request,
        result,
    )

    snapshot = saved.result_snapshot[
        "configuration_snapshot"
    ]

    assert snapshot == use_test_config

    assert "materials" in snapshot

    assert "production" in snapshot

    assert "shipping" in snapshot

    assert "rules" in snapshot


def test_configuration_versions_stored(
    db_session,
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    saved = save_quote(
        db_session,
        request,
        result,
    )

    versions = saved.result_snapshot["versions"]

    for key, configuration in use_test_config.items():

        assert versions[key] == (
            configuration["version"]
        )


# TC20
def test_rate_changes_affect_new_quotations(
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    original = generate_quotation(
        request,
        today=today,
    )

    cotton = next(
        material
        for material in use_test_config[
            "materials"
        ]["materials"]
        if material["id"] == "cotton"
    )

    cotton["cost_per_m2"] = "10.00"

    use_test_config["materials"]["version"] = (
        "2.0.0"
    )

    updated = generate_quotation(
        request,
        today=today,
    )

    assert (
        original["quotation"]["material_cost"]
        == Decimal("12.96")
    )

    assert (
        updated["quotation"]["material_cost"]
        == Decimal("16.20")
    )

    assert (
        updated["versions"]["materials"]
        == "2.0.0"
    )

    assert (
        updated["quotation"]["quote_total"]
        > original["quotation"]["quote_total"]
    )


# TC21
def test_historical_quote_preserves_original_rates(
    db_session,
    session_factory,
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    original_config = deepcopy(use_test_config)

    original_result = generate_quotation(
        request,
        today=today,
    )

    original_quote = save_quote(
        db_session,
        request,
        original_result,
    )

    quote_id = original_quote.id

    db_session.close()

    cotton = next(
        material
        for material in use_test_config[
            "materials"
        ]["materials"]
        if material["id"] == "cotton"
    )

    cotton["cost_per_m2"] = "10.00"

    use_test_config["materials"]["version"] = (
        "2.0.0"
    )

    updated_result = generate_quotation(
        request,
        today=today,
    )

    with session_factory() as new_session:

        historical = get_quote(
            new_session,
            quote_id,
        )

        assert historical is not None

        snapshot = historical.result_snapshot

        assert (
            snapshot["quotation"]["material_cost"]
            == "12.96"
        )

        assert (
            snapshot["quotation"]["quote_total"]
            == "468.16"
        )

        assert (
            snapshot["configuration_snapshot"]
            == original_config
        )

        assert (
            snapshot["versions"]["materials"]
            == original_config["materials"]["version"]
        )

        assert (
            updated_result["quotation"]["material_cost"]
            == Decimal("16.20")
        )


def test_invalid_quote_does_not_create_record(
    client,
    valid_payload,
    session_factory,
):

    valid_payload["number_of_books"] = 9

    response = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert response.status_code == 422

    with session_factory() as session:

        count = session.scalar(
            select(func.count()).select_from(Quote)
        )

        assert count == 0


def test_calculation_does_not_save_quote(
    client,
    valid_payload,
    session_factory,
):

    response = client.post(
        "/api/quotes/calculate",
        json=valid_payload,
    )

    assert response.status_code == 200

    with session_factory() as session:

        count = session.scalar(
            select(func.count()).select_from(Quote)
        )

        assert count == 0


def test_database_rollback_on_commit_failure(
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    database_session = Mock()

    database_session.scalars.return_value.all.return_value = []

    database_session.commit.side_effect = (
        SQLAlchemyError("Simulated database failure")
    )

    with pytest.raises(
        SQLAlchemyError,
        match="Simulated database failure",
    ):
        save_quote(
            database_session,
            request,
            result,
        )

    database_session.add.assert_called_once()

    database_session.commit.assert_called_once()

    database_session.rollback.assert_called_once()

    database_session.refresh.assert_not_called()


def test_serialise_decimal_precision():

    assert serialise(
        Decimal("125.50")
    ) == "125.50"

    assert serialise(
        Decimal("0.30")
    ) == "0.30"

    assert serialise(
        Decimal("99.00")
    ) == "99.00"


def test_serialise_high_precision_decimal():

    value = Decimal(
        "123456789.123456789123456789"
    )

    assert serialise(value) == (
        "123456789.123456789123456789"
    )


def test_serialise_nested_values():

    data = {
        "quotation": {
            "total": Decimal("468.16"),
            "costs": [
                Decimal("12.96"),
                Decimal("29.42"),
                Decimal("40.83"),
            ],
        },
        "generated_on": date(2026, 12, 13),
        "valid": True,
    }

    result = serialise(data)

    assert result == {
        "quotation": {
            "total": "468.16",
            "costs": [
                "12.96",
                "29.42",
                "40.83",
            ],
        },
        "generated_on": "2026-12-13",
        "valid": True,
    }


def test_serialise_datetime():

    value = datetime(
        2026,
        12,
        13,
        15,
        30,
        0,
    )

    assert serialise(value) == (
        "2026-12-13T15:30:00"
    )


def test_serialise_tuple():

    values = (
        Decimal("10.00"),
        Decimal("20.00"),
    )

    assert serialise(values) == [
        "10.00",
        "20.00",
    ]


def test_serialise_pydantic_request(
    make_request,
):

    request = make_request()

    result = serialise(request)

    assert isinstance(result, dict)

    assert result["margin"] == "0.30"

    assert result["required_date"] == (
        "2027-01-15"
    )

    assert result["materials"][0]["material_id"] == (
        "cotton"
    )

def test_sequential_four_digit_quotation_ids(
    db_session,
    make_request,
    today,
    use_test_config,
):

    request = make_request()

    result = generate_quotation(
        request,
        today=today,
    )

    generated_ids = []

    for _ in range(5):

        quote = save_quote(
            db_session,
            request,
            result,
        )

        generated_ids.append(quote.id)

    assert generated_ids == [
        "1000",
        "1001",
        "1002",
        "1003",
        "1004",
    ]

    assert len(set(generated_ids)) == 5

def test_all_four_digit_ids_used():

    db = Mock()

    db.scalars.return_value.all.return_value = [
        str(i) for i in range(1000, 10000)
    ]

    with pytest.raises(
        QuoteIdUnavailableError,
        match="All four-digit",
    ):
        generate_quote_id(db)

def test_unrelated_integrity_error_is_not_retried(
    make_request,
):

    db = Mock()

    db.scalars.return_value.all.return_value = []

    db.get.return_value = None

    error = IntegrityError(
        "INSERT",
        {},
        Exception("Other constraint"),
    )

    db.commit.side_effect = error

    with pytest.raises(IntegrityError) as caught:

        save_quote(
            db,
            make_request(),
            {"status": "proposed"},
        )

    assert caught.value is error

    db.commit.assert_called_once()

    db.rollback.assert_called_once()

    db.refresh.assert_not_called()

def test_collision_retries_with_next_id(
    client,
    valid_payload,
):

    first = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert first.status_code == 201

    assert first.json()["id"] == "1000"

    with patch(
        "app.repositories.quote_repository.generate_quote_id",
        side_effect=["1000", "1001"],
    ) as allocate:

        second = client.post(
            "/api/quotes",
            json=valid_payload,
        )

    assert allocate.call_count == 2

    assert second.status_code == 201

    assert second.json()["id"] == "1001"

def test_three_collisions_return_409(
    client,
    valid_payload,
):

    first = client.post(
        "/api/quotes",
        json=valid_payload,
    )

    assert first.status_code == 201

    assert first.json()["id"] == "1000"

    with patch(
        "app.repositories.quote_repository.generate_quote_id",
        return_value="1000",
    ) as allocate:

        response = client.post(
            "/api/quotes",
            json=valid_payload,
        )

    assert allocate.call_count == 3

    assert response.status_code == 409

    assert response.json()["detail"] == (
        "Unable to allocate a quotation ID. Please try again."
    )