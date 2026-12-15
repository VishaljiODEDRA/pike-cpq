from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Quote
from app.serialisation import serialise


class QuoteIdUnavailableError(Exception):
    """Raised when a four-digit quotation ID cannot be allocated."""


def generate_quote_id(db: Session) -> str:
    """Return the first available four-digit quotation ID."""

    existing_ids = set(
        db.scalars(
            select(Quote.id)
        ).all()
    )

    for number in range(1000, 10000):

        quote_id = str(number)

        if quote_id not in existing_ids:
            return quote_id

    raise QuoteIdUnavailableError(
        "All four-digit quotation IDs have been used."
    )


def save_quote(
    db: Session,
    request,
    result: dict
) -> Quote:

    for _ in range(3):

        quote_id = generate_quote_id(db)

        quote = Quote(
            id=quote_id,
            customer_name=request.customer_name,
            status=result["status"],
            request_snapshot=serialise(request),
            result_snapshot=serialise(result)
        )

        try:
            db.add(quote)
            db.commit()

        except IntegrityError:
            db.rollback()

            if db.get(Quote, quote_id) is None:
                raise

            continue

        except Exception:
            db.rollback()
            raise

        db.refresh(quote)

        return quote

    raise QuoteIdUnavailableError(
        "Unable to allocate a quotation ID. Please try again."
    )


def get_quote(
    db: Session,
    quote_id: str
):
    return db.get(Quote, quote_id)