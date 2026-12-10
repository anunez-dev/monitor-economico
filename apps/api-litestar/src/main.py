from litestar import Litestar
from litestar.config.cors import CORSConfig

from advanced_alchemy.extensions.litestar import (
    SQLAlchemyAsyncConfig,
    SQLAlchemyPlugin,
)

from config.logging import logging_config
from config.settings import settings
from controllers.health import HealthController
from controllers.indicators import IndicatorsController

cors_config = CORSConfig(
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
)

sqlalchemy_config = SQLAlchemyAsyncConfig(
    connection_string=settings.database_url,
    create_all=False,
)

sqlalchemy_plugin = SQLAlchemyPlugin(
    config=sqlalchemy_config,
)

app = Litestar(
    route_handlers=[
        HealthController,
        IndicatorsController,
    ],
    plugins=[
        sqlalchemy_plugin,
    ],
    cors_config=cors_config,
    debug=True,
    logging_config=logging_config,
)