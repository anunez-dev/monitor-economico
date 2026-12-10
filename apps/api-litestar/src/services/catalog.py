
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from domain.indicators.catalog import INDICATORS
from infrastructure.database.providers import Provider
from infrastructure.database.indicators import Indicator
from infrastructure.database.indicator_sources import IndicatorSource


async def synchronize_indicator_catalog(
    session: AsyncSession,
) -> dict[str, int]:
    """Sincroniza proveedores, indicadores y sus fuentes."""

    result = {
        "providers_created": 0,
        "indicators_created": 0,
        "indicators_updated": 0,
        "sources_created": 0,
        "sources_updated": 0,
    }

    async with session.begin():
        provider = await session.scalar(
            select(Provider).where(Provider.code == "findic")
        )

        if provider is None:
            provider = Provider(
                code="findic",
                name="Findic",
                enabled=True,
            )
            session.add(provider)
            await session.flush()
            result["providers_created"] += 1

        else:
            provider.name = "Findic"
            provider.enabled = True

        for definition in INDICATORS:
            indicator = await session.scalar(
                select(Indicator).where(
                    Indicator.code == definition.code
                )
            )

            if indicator is None:
                indicator = Indicator(
                    code=definition.code,
                    name=definition.name,
                    unit=definition.unit,
                    frequency=definition.frequency,
                    enabled=definition.enabled,
                )
                session.add(indicator)
                await session.flush()
                result["indicators_created"] += 1

            else:
                changed = (
                    indicator.name != definition.name
                    or indicator.unit != definition.unit
                    or indicator.frequency != definition.frequency
                    or indicator.enabled != definition.enabled
                )

                indicator.name = definition.name
                indicator.unit = definition.unit
                indicator.frequency = definition.frequency
                indicator.enabled = definition.enabled

                if changed:
                    result["indicators_updated"] += 1

            source = await session.scalar(
                select(IndicatorSource).where(
                    IndicatorSource.indicator_id == indicator.id,
                    IndicatorSource.provider_id == provider.id,
                )
            )

            if source is None:
                source = IndicatorSource(
                    indicator_id=indicator.id,
                    provider_id=provider.id,
                    provider_code=definition.provider_code,
                    priority=1,
                    enabled=definition.enabled,
                )
                session.add(source)
                result["sources_created"] += 1

            else:
                changed = (
                    source.provider_code != definition.provider_code
                    or source.priority != 1
                    or source.enabled != definition.enabled
                )

                source.provider_code = definition.provider_code
                source.priority = 1
                source.enabled = definition.enabled

                if changed:
                    result["sources_updated"] += 1

    return result
