
from decimal import Decimal

import httpx
import pytest
from pydantic import ValidationError

from infrastructure.providers.findic import FindicClient


@pytest.mark.asyncio
async def test_get_indicator_returns_json():
    expected_data = {
        "version": "1.3.0",
        "autor": "findic.cl",
        "codigo": "uf",
        "nombre": "Unidad de fomento (UF)",
        "unidad_medida": "Pesos",
        "serie": [
            {
                "fecha": "2026-12-10",
                "valor": 41509.95,
            }
        ],
    }

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url.path == "/api/uf"

        return httpx.Response(200, json=expected_data)

    client = FindicClient(transport=httpx.MockTransport(handler))

    try:
        result = await client.get_indicator("uf")

        assert result.codigo == "uf"
        assert result.nombre == "Unidad de fomento (UF)"
        assert len(result.serie) == 1
        assert result.serie[0].fecha.isoformat() == "2026-12-10"
        assert result.serie[0].valor == Decimal("41509.95")
    finally:
        await client.close()


@pytest.mark.asyncio
async def test_get_indicator_by_year_returns_json():
    expected_data = {
        "version": "1.3.0",
        "autor": "findic.cl",
        "codigo": "uf",
        "nombre": "Unidad de fomento (UF)",
        "unidad_medida": "Pesos",
        "serie": [
            {
                "fecha": "2021-12-31",
                "valor": 30000.0,
            }
        ],
    }

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url.path == "/api/uf/2021"

        return httpx.Response(200, json=expected_data)

    client = FindicClient(transport=httpx.MockTransport(handler))

    try:
        result = await client.get_indicator_by_year("uf", 2021)

        assert result.codigo == "uf"
        assert result.serie[0].fecha.isoformat() == "2021-12-31"
        assert result.serie[0].valor == 30000.0
    finally:
        await client.close()


@pytest.mark.asyncio
async def test_get_indicator_raises_http_error():
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            status_code=404,
            json={"detail": "Not Found"},
        )

    client = FindicClient(transport=httpx.MockTransport(handler))

    try:
        with pytest.raises(httpx.HTTPStatusError) as exc_info:
            await client.get_indicator("indicador-inexistente")

        assert exc_info.value.response.status_code == 404
    finally:
        await client.close()


@pytest.mark.asyncio
async def test_get_indicator_raises_validation_error():
    invalid_data = {
        "version": "1.3.0",
        "autor": "findic.cl",
        "nombre": "Unidad de fomento (UF)",
        "unidad_medida": "Pesos",
        "serie": [],
    }

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            status_code=200,
            json=invalid_data,
        )

    client = FindicClient(transport=httpx.MockTransport(handler))

    try:
        with pytest.raises(ValidationError):
            await client.get_indicator("uf")
    finally:
        await client.close()
