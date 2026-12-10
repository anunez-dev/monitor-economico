
import logging
from dataclasses import dataclass

import httpx
from pydantic import ValidationError

from domain.indicators.catalog import get_updatable_indicators
from infrastructure.providers.findic import FindicClient
from infrastructure.providers.schemas.indicator import (
    FindicIndicatorResponse,
)


logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class IndicatorFetchReport:
    successful: dict[str, FindicIndicatorResponse]
    failed: dict[str, str]


async def fetch_updatable_indicators(
    client: FindicClient,
) -> IndicatorFetchReport:
    successful: dict[str, FindicIndicatorResponse] = {}
    failed: dict[str, str] = {}

    indicators = get_updatable_indicators()

    logger.info(
        "Iniciando consulta de %s indicadores",
        len(indicators),
    )

    for indicator in indicators:
        logger.info(
            "Consultando indicador: %s",
            indicator.code,
        )

        try:
            response = await client.get_indicator(
                indicator.provider_code
            )

            successful[indicator.code] = response

            logger.info(
                "Indicador obtenido correctamente: %s",
                indicator.code,
            )

        except (httpx.HTTPError, ValidationError) as error:
            failed[indicator.code] = str(error)

            logger.exception(
                "Error consultando indicador: %s",
                indicator.code,
            )

    logger.info(
        "Consulta finalizada. Exitosos: %s | Fallidos: %s",
        len(successful),
        len(failed),
    )

    return IndicatorFetchReport(
        successful=successful,
        failed=failed,
    )
