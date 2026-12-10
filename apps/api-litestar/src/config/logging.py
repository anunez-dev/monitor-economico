
from litestar.logging import LoggingConfig


logging_config = LoggingConfig(
    root={
        "level": "INFO",
        "handlers": ["queue_listener"],
    },
    formatters={
        "standard": {
            "format": (
                "%(asctime)s | %(levelname)s | "
                "%(name)s | %(message)s"
            ),
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
    },
    log_exceptions="always",
)
