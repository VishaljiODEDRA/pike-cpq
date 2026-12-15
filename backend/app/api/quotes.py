from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.config_repository import get_configuration
from app.repositories.quote_repository import (
    QuoteIdUnavailableError,
    get_quote,
    save_quote,
)
from app.schemas import QuoteRequest
from app.serialisation import serialise
from app.services.quotation_service import generate_quotation

router = APIRouter(prefix="/api")


@router.get("/health")
def health():
    return {"status": "healthy"}


@router.get("/materials")
def materials():

    config = get_configuration()

    return {
        "version": config["materials"]["version"],
        "materials": [
            {
                "id": item["id"],
                "name": item["name"],
                "colours": item["colours"]
            }
            for item in config[
                "materials"
            ]["materials"]
        ]
    }


@router.get("/rules")
def rules():

    config = get_configuration()["rules"]

    fields = [
        "version",
        "minimum_books",
        "maximum_books",
        "maximum_swatches_per_book",
        "minimum_swatch_dimension_mm",
        "maximum_swatch_dimension_mm",
        "minimum_margin",
        "maximum_margin",
        "default_margin",
        "minimum_lead_time_days"
    ]

    return {
        field: config[field]
        for field in fields
    }


@router.post("/quotes/calculate")
def calculate(request: QuoteRequest):

    result = generate_quotation(request)

    # Do not expose the full internal rate catalogue.
    result.pop(
        "configuration_snapshot",
        None
    )

    return serialise(result)


@router.post("/quotes", status_code=201)
def create_quote(
    request: QuoteRequest,
    db: Annotated[Session, Depends(get_db)]
):

    result = generate_quotation(request)

    if not result["valid"]:
        raise HTTPException(
            status_code=422,
            detail=serialise(
                result["issues"]
            )
        )

    try:
        quote = save_quote(
            db,
            request,
            result
        )

    except QuoteIdUnavailableError as exc:
        raise HTTPException(
            status_code=409,
            detail=str(exc)
        ) from exc

    public_result = {
        key: value
        for key, value in result.items()
        if key != "configuration_snapshot"
    }

    return {
        "id": quote.id,
        "result": serialise(public_result)
    }


@router.get("/quotes/{quote_id}")
def retrieve_quote(
    quote_id: str,
    db: Annotated[Session, Depends(get_db)]
):

    quote = get_quote(db, quote_id)

    if quote is None:
        raise HTTPException(
            status_code=404,
            detail="Quotation not found."
        )

    return {
        "id": quote.id,
        "status": quote.status,
        "request": quote.request_snapshot,
        "result": {
            key: value
            for key, value in
            quote.result_snapshot.items()
            if key != "configuration_snapshot"
        }
    }