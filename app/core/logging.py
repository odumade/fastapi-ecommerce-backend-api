"""Structured logging configuration."""

import logging
import sys
from typing import Any

from app.core.config import Settings


class JsonFormatter(logging.Formatter):
    """Format log records as key=value pairs for production observability."""

    def format(self, record: logging.LogRecord) -> str:
        parts = [
            f"timestamp={self.formatTime(record, self.datefmt)}",
            f"level={record.levelname}",
            f"logger={record.name}",
            f"message={record.getMessage()}",
        ]
        if record.exc_info:
            parts.append(f"exception={self.formatException(record.exc_info)}")
        for key, value in getattr(record, "extra_fields", {}).items():
            parts.append(f"{key}={value}")
        return " ".join(parts)


def setup_logging(settings: Settings) -> None:
    """Configure root logger based on environment."""
    log_level = logging.DEBUG if settings.debug else logging.INFO
    handler = logging.StreamHandler(sys.stdout)

    if settings.is_development:
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    else:
        formatter = JsonFormatter(datefmt="%Y-%m-%dT%H:%M:%SZ")

    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    root_logger.addHandler(handler)
    root_logger.setLevel(log_level)

    # Reduce noise from third-party libraries
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)


def get_logger(name: str) -> logging.Logger:
    """Return a named logger."""
    return logging.getLogger(name)


def log_with_context(logger: logging.Logger, level: int, message: str, **context: Any) -> None:
    """Emit a log record with additional structured context."""
    record = logger.makeRecord(
        logger.name,
        level,
        "(unknown file)",
        0,
        message,
        args=(),
        exc_info=None,
    )
    record.extra_fields = context
    logger.handle(record)
