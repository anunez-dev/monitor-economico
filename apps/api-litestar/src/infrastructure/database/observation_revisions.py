
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKeyConstraint,
    Identity,
    Numeric,
    UniqueConstraint,
    func,
    Index,
)
from sqlalchemy.orm import Mapped, mapped_column

from infrastructure.database.base import Base


class ObservationRevision(Base):
    __tablename__ = "observation_revisions"

    __table_args__ = (
        ForeignKeyConstraint(
            ["observation_id", "indicator_source_id"],
            [
                "observations.id",
                "observations.indicator_source_id",
            ],
            name="fk_revision_observation_source",
            ondelete="RESTRICT",
        ),
        ForeignKeyConstraint(
            ["ingestion_run_id", "indicator_source_id"],
            [
                "ingestion_runs.id",
                "ingestion_runs.indicator_source_id",
            ],
            name="fk_revision_ingestion_run_source",
            ondelete="RESTRICT",
        ),
        UniqueConstraint(
            "observation_id",
            "ingestion_run_id",
            name="uq_observation_revisions_observation_run",
        ),
        Index(
            "ix_observation_revisions_observation_source",
            "observation_id",
            "indicator_source_id",
        ),

        Index(
            "ix_observation_revisions_run_source",
            "ingestion_run_id",
            "indicator_source_id",
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(),
        primary_key=True,
    )
    observation_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )
    ingestion_run_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )
    indicator_source_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )
    previous_raw_value: Mapped[Decimal] = mapped_column(
        Numeric(30, 12),
        nullable=False,
    )
    new_raw_value: Mapped[Decimal] = mapped_column(
        Numeric(30, 12),
        nullable=False,
    )
    previous_normalized_value: Mapped[Decimal] = mapped_column(
        Numeric(30, 12),
        nullable=False,
    )
    new_normalized_value: Mapped[Decimal] = mapped_column(
        Numeric(30, 12),
        nullable=False,
    )
    changed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
