from datetime import datetime, timezone

from sqlalchemy import Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, Session
from app.database.database import Base


class Run(Base):

    __tablename__ = "runs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    domain: Mapped[str] = mapped_column(String(50))

    tool: Mapped[str] = mapped_column(String(100))

    input_data: Mapped[str] = mapped_column(String)

    output_data: Mapped[str | None] = mapped_column(
        String,
        nullable=True
    )

    status: Mapped[str] = mapped_column(String(30))

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


class RunRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, domain, tool, input_data):

        run = Run(
            domain=domain,
            tool=tool,
            input_data=input_data,
            status="pending"
        )