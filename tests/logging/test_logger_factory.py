"""Tests for LoggerFactory."""

import pytest

from src.logging.logger import Logger
from src.logging.logger_factory import LoggerFactory


class TestLoggerFactory:
    """Test LoggerFactory class."""

    def test_get_logger(self, reset_singletons):
        """Test getting a logger."""
        LoggerFactory.configure()
        logger = LoggerFactory.get_logger("test")
        assert isinstance(logger, Logger)
        assert logger.name == "test"

    def test_logger_caching(self, reset_singletons):
        """Test that loggers are cached."""
        LoggerFactory.configure()
        logger1 = LoggerFactory.get_logger("test")
        logger2 = LoggerFactory.get_logger("test")
        assert logger1 is logger2

    def test_multiple_loggers(self, reset_singletons):
        """Test creating multiple loggers."""
        LoggerFactory.configure()
        logger1 = LoggerFactory.get_logger("test1")
        logger2 = LoggerFactory.get_logger("test2")
        assert logger1.name == "test1"
        assert logger2.name == "test2"
        assert logger1 is not logger2

    def test_reset(self, reset_singletons):
        """Test factory reset."""
        LoggerFactory.configure()
        logger1 = LoggerFactory.get_logger("test")
        LoggerFactory.reset()
        logger2 = LoggerFactory.get_logger("test")
        assert logger1 is not logger2
