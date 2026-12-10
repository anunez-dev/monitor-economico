import httpx

from infrastructure.providers.schemas.indicator import (
    FindicIndicatorResponse,
)


class FindicClient:
    BASE_URL = "https://findic.cl"

    def __init__(
        self,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        self.client = httpx.AsyncClient(
            base_url=self.BASE_URL,
            timeout=30.0,
            headers={
                "Accept": "application/json",
                "User-Agent": "monitor-economico/0.1.0",
            },
            transport=transport,
        )

    async def get_indicator(
        self,
        code: str,
    ) -> FindicIndicatorResponse:
        response = await self.client.get(f"/api/{code}")
        response.raise_for_status()

        return FindicIndicatorResponse.model_validate(response.json())

    async def get_indicator_by_year(
        self,
        code: str,
        year: int,
    ) -> FindicIndicatorResponse:
        response = await self.client.get(f"/api/{code}/{year}")
        response.raise_for_status()

        return FindicIndicatorResponse.model_validate(response.json())

    async def close(self) -> None:
        await self.client.aclose()