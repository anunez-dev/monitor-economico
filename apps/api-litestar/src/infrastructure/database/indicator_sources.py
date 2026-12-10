
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    DateTime,
    ForeignKey,
    Identity,
    Integer,
    String,
    UniqueConstraint,
    func,
    true,
)
from sqlalchemy.orm import Mapped, mapped_column

from infrastructure.database.base import Base


class IndicatorSource(Base):
    __tablename__ = "indicator_sources"

    __table_args__ = (
        UniqueConstraint(
            "indicator_id",
            "provider_id",
            name="uq_indicator_sources_indicator_provider",
        ),
        UniqueConstraint(
            "provider_id",
            "provider_code",
            name="uq_indicator_sources_provider_code",
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(),
        primary_key=True,
    )
    indicator_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("indicators.id", ondelete="RESTRICT"),
        nullable=False,
    )
    provider_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("providers.id", ondelete="RESTRICT"),
        nullable=False,
    )
    provider_code: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    priority: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    enabled: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=true(),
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
