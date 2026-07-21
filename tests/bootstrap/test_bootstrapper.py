"""Tests for ApplicationBootstrapper."""

import pytest

from src.bootstrap.bootstrapper import ApplicationBootstrapper
from src.config.config_manager import ConfigManager
from src.logging.logger import Logger
from src.settings.settings_manager import SettingsManager


class TestApplicationBootstrapper:
    """Test ApplicationBootstrapper class."""

    def test_bootstrap_initialization(self, reset_singletons):
        """Test bootstrapper initialization."""
        bootstrapper = ApplicationBootstrapper()
        bootstrapper.bootstrap()
        assert bootstrapper.is_initialized()

    def test_config_initialization(self, bootstrapper):
        """Test config is initialized."""
        config = bootstrapper.get_config()
        assert isinstance(config, ConfigManager)

    def test_settings_initialization(self, bootstrapper):
        """Test settings is initialized."""
        settings = bootstrapper.get_settings()
        assert isinstance(settings, SettingsManager)

    def test_logger_creation(self, bootstrapper):
        """Test logger creation."""
        logger = bootstrapper.get_logger("test")
        assert isinstance(logger, Logger)

    def test_service_registration(self, bootstrapper):
        """Test service registration."""
        bootstrapper.register("test_service", "test_value")
        service = bootstrapper.get("test_service")
        assert service == "test_value"

    def test_service_not_found(self, bootstrapper):
        """Test getting unregistered service."""
        with pytest.raises(KeyError):
            bootstrapper.get("nonexistent_service")

    def test_bootstrap_idempotent(self, reset_singletons):
        """Test that bootstrap can be called multiple times."""
        bootstrapper = ApplicationBootstrapper()
        bootstrapper.bootstrap()
        bootstrapper.bootstrap()  # Should not raise
        assert bootstrapper.is_initialized()
