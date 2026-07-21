"""Tests for ConfigManager."""

import os
from pathlib import Path

import pytest

from src.config.config_manager import AppConfig, ConfigManager, Environment
from src.config.environment import Environment as EnvEnum


class TestEnvironment:
    """Test Environment enum."""

    def test_from_string_valid(self):
        """Test conversion from valid string."""
        assert Environment.from_string("development") == Environment.DEVELOPMENT
        assert Environment.from_string("PRODUCTION") == Environment.PRODUCTION
        assert Environment.from_string("testing") == Environment.TESTING

    def test_from_string_invalid(self):
        """Test conversion from invalid string."""
        with pytest.raises(ValueError):
            Environment.from_string("invalid")

    def test_is_production(self):
        """Test is_production method."""
        assert Environment.PRODUCTION.is_production()
        assert not Environment.DEVELOPMENT.is_production()

    def test_is_development(self):
        """Test is_development method."""
        assert Environment.DEVELOPMENT.is_development()
        assert not Environment.PRODUCTION.is_development()


class TestConfigManager:
    """Test ConfigManager."""

    def test_singleton_pattern(self, reset_singletons):
        """Test that ConfigManager follows singleton pattern."""
        config1 = ConfigManager()
        config2 = ConfigManager()
        assert config1 is config2

    def test_config_initialization(self, reset_singletons):
        """Test config initialization."""
        manager = ConfigManager()
        config = manager.config
        assert config is not None
        assert isinstance(config, AppConfig)

    def test_get_with_valid_key(self, reset_singletons):
        """Test getting config with valid key."""
        manager = ConfigManager()
        log_level = manager.get("log_config.level")
        assert log_level is not None

    def test_get_with_invalid_key(self, reset_singletons):
        """Test getting config with invalid key."""
        manager = ConfigManager()
        value = manager.get("nonexistent.key", "default")
        assert value == "default"

    def test_is_production(self, reset_singletons, monkeypatch):
        """Test is_production check."""
        monkeypatch.setenv("APP_ENV", "production")
        ConfigManager._instance = None
        ConfigManager._config = None
        manager = ConfigManager()
        assert manager.is_production()

    def test_is_development(self, reset_singletons):
        """Test is_development check."""
        manager = ConfigManager()
        assert manager.is_development()

    def test_metadata_operations(self, reset_singletons):
        """Test metadata get/set operations."""
        manager = ConfigManager()
        manager.set_metadata("test_key", "test_value")
        value = manager.get_metadata("test_key")
        assert value == "test_value"

    def test_paths_created(self, reset_singletons):
        """Test that required paths are created."""
        manager = ConfigManager()
        config = manager.config
        assert config.data_path.exists()
        assert config.cache_path.exists()
