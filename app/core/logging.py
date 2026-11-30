"""Process wide logging configuration."""

import logging
import sys


def configure_logging(level: int = logging.INFO) -> None:
    """Configure structured, single-line logging to standard output.

    Args:
        level: Minimum severity that will be emitted.
    """
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"),
    )
    root = logging.getLogger()
    root.handlers = [handler]
    root.setLevel(level)
