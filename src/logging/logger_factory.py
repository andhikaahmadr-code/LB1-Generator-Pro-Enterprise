"""Factory for creating and configuring loggers."""

import logging
import logging.handlers
from pathlib import Path
from typing import Dict, Optional

from src.config.config_manager import ConfigManager, LogConfig
from src.logging.logger import Logger


class LoggerFactory:
    """Factory for creating configured logger instances.

    Handles logger creation, configuration, and lifecycle management.
    Follows the Factory pattern for centralized logger configuration.
    """

    _loggers: Dict[str, Logger] = {}
    _configured: bool = False
    _config_manager: Optional[ConfigManager] = None

    @classmethod
    def configure(cls, config_manager: Optional[ConfigManager] = None) -> None:
        """Configure the logger factory.

        Args:
            config_manager: ConfigManager instance for configuration
        """
        if cls._configured:
            return

        cls._config_manager = config_manager or ConfigManager()
        config = cls._config_manager.config.log_config

        # Set up root logger
        root_logger = logging.getLogger()
        root_logger.setLevel(getattr(logging, config.level))

        # Remove existing handlers
        for handler in root_logger.handlers[:]:
            root_logger.removeHandler(handler)

        # Create formatters
        formatter = logging.Formatter(config.format)

        # Add console handler
        if config.console_output:
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)
            root_logger.addHandler(console_handler)

        # Add file handler if configured
        if config.file_path:
            try:
                log_file = Path(config.file_path)
                log_file.parent.mkdir(parents=True, exist_ok=True)

                file_handler = logging.handlers.RotatingFileHandler(
                    log_file,
                    maxBytes=config.max_file_size,
                    backupCount=config.backup_count,
                )
                file_handler.setFormatter(formatter)
                root_logger.addHandler(file_handler)
            except (OSError, IOError) as e:
                root_logger.error(f"Failed to create file handler: {e}")

        cls._configured = True

    @classmethod
    def get_logger(cls, name: str) -> Logger:
        """Get or create a logger instance.

        Args:
            name: Logger name (typically __name__)

        Returns:
            Logger instance
        """
        if not cls._configured:
            cls.configure()

        if name not in cls._loggers:
            python_logger = logging.getLogger(name)
            cls._loggers[name] = Logger(name, python_logger)

        return cls._loggers[name]

    @classmethod
    def reset(cls) -> None:
        """Reset the logger factory (useful for testing)."""
        cls._loggers.clear()
        cls._configured = False
        cls._config_manager = None
        logging.root.handlers.clear()
