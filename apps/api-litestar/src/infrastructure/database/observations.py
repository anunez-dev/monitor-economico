
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    Date,
    DateTime,
    ForeignKey,
    Identity,
    Numeric,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from infrastructure.database.base import Base


class Observation(Base):
    __tablename__ = "observations"

    __table_args__ = (
        UniqueConstraint(
            "indicator_source_id",
            "observed_at",
            name="uq_observations_source_date",
        ),
        UniqueConstraint(
            "id",
            "indicator_source_id",
            name="uq_observations_id_source",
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
    observed_at: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    raw_value: Mapped[Decimal] = mapped_column(
        Numeric(30, 12),
        nullable=False,
    )
    normalized_value: Mapped[Decimal] = mapped_column(
        Numeric(30, 12),
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
