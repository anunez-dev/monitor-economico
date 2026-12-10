
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from infrastructure.database.indicators import Indicator
from infrastructure.database.indicator_sources import IndicatorSource
from infrastructure.database.observations import Observation
from infrastructure.database.providers import Provider


async def get_latest_indicators(
    session: AsyncSession,
) -> list[dict[str, object]]:
    latest_dates = (
        select(
            Observation.indicator_source_id.label("source_id"),
            func.max(Observation.observed_at).label("latest_date"),
        )
        .group_by(Observation.indicator_source_id)
        .subquery()
    )

    statement = (
        select(
            Indicator.code,
            Indicator.name,
            Indicator.unit,
            Indicator.frequency,
            Observation.observed_at,
            Observation.normalized_value,
            Provider.code.label("provider_code"),
            Provider.name.label("provider_name"),
        )
        .join(
            IndicatorSource,
            IndicatorSource.indicator_id == Indicator.id,
        )
        .join(
            latest_dates,
            latest_dates.c.source_id == IndicatorSource.id,
        )
        .join(
            Observation,
            (Observation.indicator_source_id == IndicatorSource.id)
            & (Observation.observed_at == latest_dates.c.latest_date),
        )
        .join(
            Provider,
            Provider.id == IndicatorSource.provider_id,
        )
        .where(
            Indicator.enabled.is_(True),
            IndicatorSource.enabled.is_(True),
            Provider.enabled.is_(True),
        )
        .order_by(Indicator.name)
    )

    result = await session.execute(statement)

    return [
        {
            "code": row.code,
            "name": row.name,
            "unit": row.unit,
            "frequency": row.frequency.value,
            "date": row.observed_at.isoformat(),
            "value": str(row.normalized_value),
            "provider": {
                "code": row.provider_code,
                "name": row.provider_name,
            },
        }
        for row in result
    ]
