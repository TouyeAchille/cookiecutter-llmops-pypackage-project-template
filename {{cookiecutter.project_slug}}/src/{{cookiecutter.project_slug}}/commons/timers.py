"""Reusable timer with structured application logging."""

from functools import partial

from codetiming import Timer
from humanfriendly import format_timespan
from loguru import logger


def format_elapsed(seconds: float) -> str:
    """Format an elapsed duration in a human-readable form.

    Args:
        seconds: Elapsed time in seconds.

    Returns:
        A duration suitable for log output.
    """
    return f"time_duration: {format_timespan(seconds)}"


timer = partial(
    Timer,
    text=format_elapsed,
    initial_text=True,
    logger=logger.info,
)
