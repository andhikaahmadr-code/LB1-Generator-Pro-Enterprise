"""Pytest configuration and shared fixtures."""

import tempfile
from pathlib import Path

import pytest

from src.bootstrap.bootstrapper import ApplicationBootstrapper
from src.config.config_manager import ConfigManager
from src.logging.logger_factory import LoggerFactory
from src.settings.json_storage import JsonSettingsStorage
from src.settings.settings_manager import SettingsManager


@pytest.fixture
def temp_dir():
    """Provide a temporary directory for tests."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield Path(tmp_dir)


@pytest.fixture
def reset_singletons():
    """Reset singleton instances before each test."""
    ConfigManager._instance = None
    ConfigManager._config = None
    SettingsManager._instance = None
    SettingsManager._storage = None
    LoggerFactory._loggers.clear()
    LoggerFactory._configured = False
    LoggerFactory._config_manager = None
    yield
    ConfigManager._instance = None
    ConfigManager._config = None
    SettingsManager._instance = None
    SettingsManager._storage = None
    LoggerFactory._loggers.clear()
    LoggerFactory._configured = False
    LoggerFactory._config_manager = None


@pytest.fixture
def bootstrapper(reset_singletons):
    """Provide an initialized bootstrapper."""
    bootstrapper = ApplicationBootstrapper()
    bootstrapper.bootstrap()
    return bootstrapper
