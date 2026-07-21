"""Tests for Logger."""

import logging

import pytest

from src.logging.logger import Logger


class TestLogger:
    """Test Logger class."""

    @pytest.fixture
    def python_logger(self):
        """Provide a Python logger instance."""
        return logging.getLogger("test_logger")

    @pytest.fixture
    def logger(self, python_logger):
        """Provide a Logger instance."""
        return Logger("test_logger", python_logger)

    def test_logger_initialization(self, logger):
        """Test logger initialization."""
        assert logger.name == "test_logger"

    def test_debug_logging(self, logger):
        """Test debug logging."""
        logger.debug("Debug message")
        # If no exception is raised, test passes

    def test_info_logging(self, logger):
        """Test info logging."""
        logger.info("Info message")

    def test_warning_logging(self, logger):
        """Test warning logging."""
        logger.warning("Warning message")

    def test_error_logging(self, logger):
        """Test error logging."""
        logger.error("Error message")

    def test_critical_logging(self, logger):
        """Test critical logging."""
        logger.critical("Critical message")

    def test_set_level(self, logger):
        """Test setting log level."""
        logger.set_level("DEBUG")
        assert logger.get_level() == "DEBUG"

    def test_exception_logging(self, logger):
        """Test exception logging."""
        try:
            raise ValueError("Test error")
        except ValueError:
            logger.exception("Exception occurred")
