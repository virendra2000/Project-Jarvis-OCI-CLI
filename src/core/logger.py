"""
Logging module for Jarvis Cloud Hunter.

Provides a single logger instance that writes
to both the console and a log file.
"""

import logging
from logging.handlers import RotatingFileHandler
from src.core.paths import LOG_DIR


class JarvisLogger:
    """Creates and configures the application logger."""

    def __init__(self) -> None:

        LOG_DIR.mkdir(exist_ok=True)

        log_file = LOG_DIR / "jarvis.log"

        self.logger = logging.getLogger("Jarvis")

        if self.logger.hasHandlers():
            return

        self.logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        file_handler = RotatingFileHandler(
            log_file,
            maxBytes=10 * 1024 * 1024,   # 10 MB
            backupCount=5,
            encoding="utf-8"
        )
        file_handler.setFormatter(formatter)

        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)

    def get_logger(self):
        """Return the configured logger."""
        return self.logger