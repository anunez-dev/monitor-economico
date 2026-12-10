
from unittest.mock import AsyncMock

import httpx
import pytest

from domain.indicators.catalog import get_updatable_indicators
from infrastructure.providers.schemas.indicator import (
    FindicIndicatorResponse,
)
from services.indicators import fetch_updatable_indicators


def response_for(code: str) -> FindicIndicatorResponse:
    return FindicIndicatorResponse(
        version="1.3.0",
        autor="findic.cl",
        codigo=code,
        nombre=f"Indicador {code}",
        unidad_medida="Pesos",
        serie=[
            {
                "fecha": "2026-12-10",
                "valor": 100.0,
            }
        ],
    )


@pytest.mark.asyncio
async def test_fetch_updatable_indicators():
    client = AsyncMock()
    client.get_indicator.side_effect = response_for

    report = await fetch_updatable_indicators(client)

    expected_codes = {
        indicator.code
        for indicator in get_updatable_indicators()
    }

    assert set(report.successful) == expected_codes
    assert report.failed == {}
    assert len(report.successful) == 16
    assert "dolar_intercambio" not in report.successful
    assert client.get_indicator.await_count == 16


@pytest.mark.asyncio
async def test_fetch_continues_when_an_indicator_fails():
    client = AsyncMock()

    def fetch_indicator(code: str):
        if code == "uf":
            raise httpx.ConnectError("Connection failed")

        return response_for(code)

    client.get_indicator.side_effect = fetch_indicator

    report = await fetch_updatable_indicators(client)

    assert len(report.successful) == 15
    assert "uf" not in report.successful
    assert "uf" in report.failed
    assert "Connection failed" in report.failed["uf"]
    assert client.get_indicator.await_count == 16
