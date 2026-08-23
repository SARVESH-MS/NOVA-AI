"""Structured console and file logging for NOVA services."""

from __future__ import annotations

import logging
from logging.config import dictConfig

from app.core.settings import PROJECT_ROOT, Settings


def configure_logging(settings: Settings) -> None:
    """Configure predictable, UTF-8 logging once during application startup."""
    log_directory = PROJECT_ROOT / "data" / "logs"
    log_directory.mkdir(parents=True, exist_ok=True)
    dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "standard": {
                    "format": "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
                }
            },
            "handlers": {
                "console": {"class": "logging.StreamHandler", "formatter": "standard"},
                "file": {
                    "class": "logging.handlers.RotatingFileHandler",
                    "formatter": "standard",
                    "filename": str(log_directory / "nova.log"),
                    "maxBytes": 1_048_576,
                    "backupCount": 5,
                    "encoding": "utf-8",
                },
            },
            "root": {"handlers": ["console", "file"], "level": settings.log_level.upper()},
        }
    )
    logging.getLogger(__name__).info("Logging configured for %s", settings.app_env)
