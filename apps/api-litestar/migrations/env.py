
import asyncio
import sys
from logging.config import fileConfig
from pathlib import Path

from alembic import context
from sqlalchemy import pool
from sqlalchemy.ext.asyncio import async_engine_from_config

# Incorporar src al path de Python.
SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from config.settings import settings
from infrastructure.database.base import Base

# Registrar todos los modelos.
from infrastructure.database.providers import Provider
from infrastructure.database.indicators import Indicator
from infrastructure.database.indicator_sources import IndicatorSource
from infrastructure.database.observations import Observation
from infrastructure.database.ingestion_runs import IngestionRun
from infrastructure.database.observation_revisions import ObservationRevision

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Metadata utilizada por autogenerate.
target_metadata = Base.metadata

# Utilizar la misma configuración que Litestar.
config.set_main_option(
    "sqlalchemy.url",
    settings.database_url.replace("%", "%%"),
)


def run_migrations_offline() -> None:
    context.configure(
        url=settings.database_url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection) -> None:
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
