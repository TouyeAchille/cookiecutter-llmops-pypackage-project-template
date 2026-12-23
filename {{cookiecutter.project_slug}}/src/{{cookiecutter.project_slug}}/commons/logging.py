"""Application logging configuration using Loguru."""

from __future__ import annotations

import os
import sys
from pathlib import Path

from loguru import logger

_LOG_LEVELS = {"TRACE", "DEBUG", "INFO", "SUCCESS", "WARNING", "ERROR", "CRITICAL"}
_TEXT_FORMAT = (
    "{time:YYYY-MM-DDTHH:mm:ss.SSS!UTC}Z | "
    "{level: <8} | {name}:{function}:{line} | {message}"
)


def configure_logging(
    level: str | None = None,
    *,
    json_logs: bool | None = None,
    log_file: str | Path | None = None,
    rotation: str | int = "10 MB",
    retention: str | int = "14 days",
) -> None:
    """Configure application logs for local debugging or production collection.

    Logs are sent to stderr by default so container platforms can collect them.
    JSON output is enabled with ``LOG_JSON=true`` or ``json_logs=True``. An
    optional file sink supports rotation and retention for local debugging.
    Call this explicitly from the application entry point; importing this
    module does not alter Loguru's global handlers.

    Args:
        level: Loguru level name. Defaults to the ``LOG_LEVEL`` environment
            variable or ``INFO``.
        json_logs: Whether to emit structured JSON. Defaults to ``LOG_JSON``.
        log_file: Optional path for a rotating, compressed log file.
        rotation: File size or time interval at which to rotate logs.
        retention: Maximum age or number of rotated log files to keep.

    Raises:
        ValueError: If the configured log level or ``LOG_JSON`` value is invalid.
        OSError: If the optional log file directory cannot be created.
    """
    level_setting = level if level is not None else os.getenv("LOG_LEVEL", "INFO")
    selected_level = level_setting.upper()
    if selected_level not in _LOG_LEVELS:
        raise ValueError(
            f"Unsupported log level {selected_level!r}. "
            f"Choose one of: {', '.join(sorted(_LOG_LEVELS))}."
        )

    if json_logs is None:
        json_setting = os.getenv("LOG_JSON", "false").strip().lower()
        if json_setting not in {"true", "false"}:
            raise ValueError("LOG_JSON must be either 'true' or 'false'.")
        json_logs = json_setting == "true"

    file_path = Path(log_file) if log_file is not None else None
    if file_path is not None:
        file_path.parent.mkdir(parents=True, exist_ok=True)

    logger.remove()
    logger.add(
        sys.stderr,
        level=selected_level,
        format=_TEXT_FORMAT,
        serialize=json_logs,
        backtrace=selected_level == "DEBUG",
        diagnose=False,
        colorize=not json_logs and sys.stderr.isatty(),
        enqueue=True,
    )
    if file_path is not None:
        logger.add(
            file_path,
            level=selected_level,
            format=_TEXT_FORMAT,
            serialize=json_logs,
            rotation=rotation,
            retention=retention,
            compression="gz",
            backtrace=selected_level == "DEBUG",
            diagnose=False,
            enqueue=True,
        )

    logger.bind(log_level=selected_level, json_logs=json_logs).log(
        selected_level,
        "Logging configured",
    )
