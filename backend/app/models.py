from datetime import UTC, datetime

from sqlalchemy import JSON, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Quote(Base):

    __tablename__ = "quotes"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True
    )

    customer_name: Mapped[str] = mapped_column(
        String(150)
    )

    status: Mapped[str] = mapped_column(
        String(30)
    )

    request_snapshot: Mapped[dict] = mapped_column(
        JSON
    )

    result_snapshot: Mapped[dict] = mapped_column(
        JSON
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC)
    )