from copy import deepcopy
from datetime import date

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import database
from app import main as main_module
from app.api import quotes as quotes_api
from app.database import Base
from app.repositories.config_repository import (
    get_configuration,
)
from app.schemas import QuoteRequest
from app.services import quotation_service


@pytest.fixture
def today():
    """Fixed date for deterministic manufacturing tests."""

    return date(2026, 12, 13)


@pytest.fixture
def config():
    """Provide independent manufacturing data for each test."""

    return deepcopy(get_configuration())


@pytest.fixture
def valid_payload():
    """Return a valid standard cotton quotation request."""

    return {
        "customer_name": "Example Interiors Ltd",
        "materials": [
            {
                "material_id": "cotton",
                "colour_ids": ["white"],
            }
        ],
        "number_of_books": 100,
        "swatch_width_mm": 100,
        "swatch_height_mm": 150,
        "binding_type": "standard",
        "shipping_method": "standard",
        "required_date": "2027-01-15",
        "margin": "0.30",
        "additional_requirements": "",
    }


@pytest.fixture
def make_request(valid_payload):
    """Create a valid request with optional field overrides."""

    def _make_request(**overrides):

        data = deepcopy(valid_payload)
        data.update(overrides)

        return QuoteRequest(**data)

    return _make_request


@pytest.fixture
def multi_material_payload(valid_payload):
    """Return the velvet and linen example from the design."""

    data = deepcopy(valid_payload)

    data["materials"] = [
        {
            "material_id": "velvet",
            "colour_ids": [
                "navy",
                "emerald",
                "charcoal",
                "beige",
            ],
        },
        {
            "material_id": "linen",
            "colour_ids": [
                "cream",
                "grey",
                "olive",
            ],
        },
    ]

    return data


@pytest.fixture
def use_test_config(monkeypatch, config):
    """Supply the same isolated configuration to the API and service."""

    monkeypatch.setattr(
        quotation_service,
        "get_configuration",
        lambda: config,
    )

    monkeypatch.setattr(
        quotes_api,
        "get_configuration",
        lambda: config,
    )

    return config


@pytest.fixture
def db_engine():
    """Create an isolated in-memory SQLite database."""

    engine = create_engine(
        "sqlite://",
        connect_args={
            "check_same_thread": False,
        },
        poolclass=StaticPool,
    )

    Base.metadata.create_all(bind=engine)

    try:
        yield engine

    finally:
        engine.dispose()


@pytest.fixture
def session_factory(db_engine):
    """Create SQLAlchemy sessions for the test database."""

    return sessionmaker(
        bind=db_engine,
        autoflush=False,
        expire_on_commit=False,
    )


@pytest.fixture
def db_session(session_factory):
    """Provide an isolated database session."""

    session = session_factory()

    try:
        yield session

    finally:
        session.close()


@pytest.fixture
def client(
    monkeypatch,
    db_engine,
    session_factory,
    use_test_config,
    today,
):
    """Create an isolated FastAPI test client."""

    class FixedDate(date):

        @classmethod
        def today(cls):
            return cls(
                today.year,
                today.month,
                today.day,
            )

    monkeypatch.setattr(
        quotation_service,
        "date",
        FixedDate,
    )

    monkeypatch.setattr(
        main_module,
        "engine",
        db_engine,
    )

    monkeypatch.setattr(
        database,
        "SessionLocal",
        session_factory,
    )

    with TestClient(main_module.app) as test_client:
        yield test_client