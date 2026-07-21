"""Logger wrapper for standardized logging across the application."""

import logging
from typing import Optional


class Logger:
    """Wrapper around Python's logging module.

    Provides a consistent interface for logging throughout the application
    with support for different log levels and structured logging.
    """

    def __init__(self, name: str, python_logger: logging.Logger) -> None:
        """Initialize logger.

        Args:
            name: Logger name
            python_logger: Underlying Python logger instance
        """
        self._name = name
        self._logger = python_logger

    @property
    def name(self) -> str:
        """Get logger name."""
        return self._name

    def debug(self, message: str, **kwargs) -> None:
        """Log debug message.

        Args:
            message: Message to log
            **kwargs: Additional context
        """
        self._logger.debug(message, extra=kwargs if kwargs else None)

    def info(self, message: str, **kwargs) -> None:
        """Log info message.

        Args:
            message: Message to log
            **kwargs: Additional context
        """
        self._logger.info(message, extra=kwargs if kwargs else None)

    def warning(self, message: str, **kwargs) -> None:
        """Log warning message.

        Args:
            message: Message to log
            **kwargs: Additional context
        """
        self._logger.warning(message, extra=kwargs if kwargs else None)

    def error(self, message: str, exc_info: bool = False, **kwargs) -> None:
        """Log error message.

        Args:
            message: Message to log
            exc_info: Include exception info
            **kwargs: Additional context
        """
        self._logger.error(
            message, exc_info=exc_info, extra=kwargs if kwargs else None
        )

    def critical(self, message: str, exc_info: bool = False, **kwargs) -> None:
        """Log critical message.

        Args:
            message: Message to log
            exc_info: Include exception info
            **kwargs: Additional context
        """
        self._logger.critical(
            message, exc_info=exc_info, extra=kwargs if kwargs else None
        )

    def exception(self, message: str, **kwargs) -> None:
        """Log exception with traceback.

        Args:
            message: Message to log
            **kwargs: Additional context
        """
        self._logger.exception(message, extra=kwargs if kwargs else None)

    def set_level(self, level: str) -> None:
        """Set logger level.

        Args:
            level: Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        """
        self._logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    def get_level(self) -> str:
        """Get current log level.

        Returns:
            Current log level as string
        """
        return logging.getLevelName(self._logger.level)
