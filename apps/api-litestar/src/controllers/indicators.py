
from __future__ import annotations

from typing import TYPE_CHECKING

from litestar import Controller, get, post
from litestar.di import NamedDependency

from infrastructure.providers.findic import FindicClient
from services.catalog import synchronize_indicator_catalog
from services.ingestion import ingest_updatable_indicators
from services.queries import get_latest_indicators

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession


class IndicatorsController(Controller):
    path = "/dev/indicators"

    @get("/latest")
    async def latest(
        self,
        db_session: NamedDependency[AsyncSession],
    ) -> list[dict[str, object]]:
        return await get_latest_indicators(db_session)

    @post("/catalog/synchronize")
    async def synchronize_catalog(
        self,
        db_session: NamedDependency[AsyncSession],
    ) -> dict[str, int]:
        return await synchronize_indicator_catalog(db_session)

    @post("/fetch")
    async def fetch(
        self,
        db_session: NamedDependency[AsyncSession],
    ) -> dict[str, object]:
        client = FindicClient()

        try:
            report = await ingest_updatable_indicators(
                client=client,
                session=db_session,
            )

            return {
                "total": len(report.successful) + len(report.failed),
                "successful": report.successful,
                "failed": report.failed,
            }
        finally:
            await client.close()
