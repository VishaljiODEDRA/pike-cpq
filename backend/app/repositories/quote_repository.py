from uuid import uuid4

from app.serialisation import serialise
from sqlalchemy.orm import Session

from app.models import Quote


def save_quote(
    db: Session,
    request,
    result: dict
) -> Quote:

    quote = Quote(
        id=str(uuid4()),
        customer_name=request.customer_name,
        status=result["status"],
        request_snapshot=serialise(request),
        result_snapshot=serialise(result)
    )

    try:
        db.add(quote)
        db.commit()
        db.refresh(quote)
    except Exception:
        db.rollback()
        raise

    return quote


def get_quote(
    db: Session,
    quote_id: str
):
    return db.get(Quote, quote_id)