"""Central logging configuration for local runs, VS Code and CI.

The framework uses the standard-library :mod:`logging` package instead of
``print`` so messages have levels, consistent formatting, and can be captured
by Pytest or a CI log collector.
"""

import logging
import sys

from config.settings import settings


LOGGER_NAME = "toolshop"
LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"


def configure_logging() -> None:
    """Configure one console handler for the current Pytest process.

    ``force=True`` makes repeated VS Code/debug sessions deterministic: an
    earlier test process cannot leave a stale root-handler configuration behind.
    The stream is deliberately stdout so messages are visible with ``pytest -s``
    and in GitHub Actions logs.
    """

    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    logging.basicConfig(
        level=level,
        format=LOG_FORMAT,
        stream=sys.stdout,
        force=True,
    )


def get_logger(name: str | None = None) -> logging.Logger:
    """Return a child logger under the framework's ``toolshop`` namespace."""

    return logging.getLogger(f"{LOGGER_NAME}.{name}" if name else LOGGER_NAME)

