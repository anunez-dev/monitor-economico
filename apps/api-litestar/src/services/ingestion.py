
import logging
from dataclasses import dataclass
from datetime import datetime, timezone

import httpx
from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from domain.indicators.catalog import get_updatable_indicators
from domain.indicators.enums import IngestionRunStatus, IngestionRunType
from infrastructure.database.indicator_sources import IndicatorSource
from infrastructure.database.indicators import Indicator
from infrastructure.database.ingestion_runs import IngestionRun
from infrastructure.database.observation_revisions import ObservationRevision
from infrastructure.database.observations import Observation
from infrastructure.providers.findic import FindicClient

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class IndicatorIngestionReport:
    successful: dict[str, dict[str, int]]
    failed: dict[str, str]


async def ingest_updatable_indicators(
    client: FindicClient,
    session: AsyncSession,
) -> IndicatorIngestionReport:
    successful: dict[str, dict[str, int]] = {}
    failed: dict[str, str] = {}

    for definition in get_updatable_indicators():
        run_id: int | None = None

        try:
            source = await session.scalar(
                select(IndicatorSource)
                .join(Indicator)
                .where(
                    Indicator.code == definition.code,
                    IndicatorSource.enabled.is_(True),
                )
            )

            if source is None:
                failed[definition.code] = "Fuente habilitada no encontrada"
                continue

            source_id = source.id
            provider_code = source.provider_code

            run = IngestionRun(
                indicator_source_id=source_id,
                run_type=IngestionRunType.MANUAL,
                status=IngestionRunStatus.RUNNING,
                started_at=datetime.now(timezone.utc),
            )
            session.add(run)
            await session.flush()

            run_id = run.id
            await session.commit()

            response = await client.get_indicator(provider_code)

            if response.codigo != provider_code:
                raise ValueError(
                    f"Código recibido inesperado: {response.codigo}"
                )

            records_inserted = 0
            records_updated = 0
            records_unchanged = 0

            async with session.begin():
                current_run = await session.get(IngestionRun, run_id)

                if current_run is None:
                    raise RuntimeError(
                        f"No se encontró la ejecución de ingesta {run_id}"
                    )

                for item in response.serie:
                    raw_value = item.valor
                    normalized_value = item.valor

                    observation = await session.scalar(
                        select(Observation).where(
                            Observation.indicator_source_id == source_id,
                            Observation.observed_at == item.fecha,
                        )
                    )

                    if observation is None:
                        session.add(
                            Observation(
                                indicator_source_id=source_id,
                                observed_at=item.fecha,
                                raw_value=raw_value,
                                normalized_value=normalized_value,
                            )
                        )
                        records_inserted += 1

                    elif (
                        observation.raw_value != raw_value
                        or observation.normalized_value != normalized_value
                    ):
                        session.add(
                            ObservationRevision(
                                observation_id=observation.id,
                                ingestion_run_id=run_id,
                                indicator_source_id=source_id,
                                previous_raw_value=observation.raw_value,
                                new_raw_value=raw_value,
                                previous_normalized_value=observation.normalized_value,
                                new_normalized_value=normalized_value,
                            )
                        )

                        observation.raw_value = raw_value
                        observation.normalized_value = normalized_value
                        records_updated += 1

                    else:
                        records_unchanged += 1

                dates = [item.fecha for item in response.serie]

                current_run.records_received = len(response.serie)
                current_run.records_inserted = records_inserted
                current_run.records_updated = records_updated
                current_run.records_unchanged = records_unchanged
                current_run.period_from = min(dates)
                current_run.period_to = max(dates)
                current_run.status = IngestionRunStatus.SUCCESS
                current_run.finished_at = datetime.now(timezone.utc)

            successful[definition.code] = {
                "received": len(response.serie),
                "inserted": records_inserted,
                "updated": records_updated,
                "unchanged": records_unchanged,
            }

        except (httpx.HTTPError, ValidationError, ValueError) as error:
            logger.exception(
                "Error procesando indicador %s",
                definition.code,
            )
            failed[definition.code] = str(error)

            if run_id is not None:
                async with session.begin():
                    current_run = await session.get(IngestionRun, run_id)

                    if current_run is not None:
                        current_run.status = IngestionRunStatus.FAILED
                        current_run.finished_at = datetime.now(timezone.utc)
                        current_run.error_message = str(error)

    return IndicatorIngestionReport(
        successful=successful,
        failed=failed,
    )
