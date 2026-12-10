
from datetime import date, datetime

from sqlalchemy import (
    BigInteger,
    Date,
    DateTime,
    Enum,
    ForeignKey,
    Identity,
    Index,
    Integer,
    Text,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column

from domain.indicators.enums import (
    IngestionRunStatus,
    IngestionRunType,
)
from infrastructure.database.base import Base


class IngestionRun(Base):
    __tablename__ = "ingestion_runs"

    __table_args__ = (
        UniqueConstraint(
            "id",
            "indicator_source_id",
            name="uq_ingestion_runs_id_source",
        ),
        Index(
            "ix_ingestion_runs_source_started",
            "indicator_source_id",
            "started_at",
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(),
        primary_key=True,
    )
    indicator_source_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "indicator_sources.id",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )
    run_type: Mapped[IngestionRunType] = mapped_column(
        Enum(
            IngestionRunType,
            name="ingestion_run_type",
            native_enum=False,
            create_constraint=True,
            values_callable=lambda enum: [
                item.value for item in enum
            ],
        ),
        nullable=False,
    )
    status: Mapped[IngestionRunStatus] = mapped_column(
        Enum(
            IngestionRunStatus,
            name="ingestion_run_status",
            native_enum=False,
            create_constraint=True,
            values_callable=lambda enum: [
                item.value for item in enum
            ],
        ),
        nullable=False,
    )
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )
    finished_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    period_from: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )
    period_to: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )
    records_received: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default=text("0"),
        nullable=False,
    )
    records_inserted: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default=text("0"),
        nullable=False,
    )
    records_updated: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default=text("0"),
        nullable=False,
    )
    records_unchanged: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default=text("0"),
        nullable=False,
    )
    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
