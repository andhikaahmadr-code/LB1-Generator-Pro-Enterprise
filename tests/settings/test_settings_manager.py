"""Tests for SettingsManager."""

import pytest

from src.settings.json_storage import JsonSettingsStorage
from src.settings.settings_manager import SettingsManager


class TestSettingsManager:
    """Test SettingsManager class."""

    @pytest.fixture
    def settings_manager(self, temp_dir, reset_singletons):
        """Provide a SettingsManager instance."""
        storage = JsonSettingsStorage(temp_dir / "settings.json")
        SettingsManager._storage = storage
        return SettingsManager()

    def test_singleton_pattern(self, settings_manager):
        """Test singleton pattern."""
        manager1 = SettingsManager()
        manager2 = SettingsManager()
        assert manager1 is manager2

    def test_set_and_get(self, settings_manager):
        """Test setting and getting values."""
        settings_manager.set("test_key", "test_value")
        value = settings_manager.get("test_key")
        assert value == "test_value"

    def test_get_with_default(self, settings_manager):
        """Test getting value with default."""
        value = settings_manager.get("nonexistent", "default")
        assert value == "default"

    def test_delete(self, settings_manager):
        """Test deleting value."""
        settings_manager.set("test_key", "test_value")
        settings_manager.delete("test_key")
        value = settings_manager.get("test_key", "default")
        assert value == "default"

    def test_clear(self, settings_manager):
        """Test clearing all settings."""
        settings_manager.set("key1", "value1")
        settings_manager.set("key2", "value2")
        settings_manager.clear()
        all_settings = settings_manager.get_all()
        assert len(all_settings) == 0

    def test_nested_keys(self, settings_manager):
        """Test nested key access."""
        settings_manager.set("app.name", "LB1 Generator")
        value = settings_manager.get("app.name")
        assert value == "LB1 Generator"
