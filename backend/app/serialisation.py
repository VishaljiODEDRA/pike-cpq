from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel


def serialise(value):

    if isinstance(value, Decimal):
        return str(value)

    if isinstance(value, (date, datetime)):
        return value.isoformat()

    if isinstance(value, BaseModel):
        return serialise(
            value.model_dump()
        )

    if isinstance(value, dict):
        return {
            key: serialise(item)
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [
            serialise(item)
            for item in value
        ]

    return value