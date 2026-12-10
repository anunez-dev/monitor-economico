from litestar import Litestar
from litestar.config.cors import CORSConfig

from controllers.health import HealthController

cors_config = CORSConfig(
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
)

app = Litestar(
    route_handlers=[
        HealthController,
    ],
    cors_config=cors_config,
    debug=True,
)