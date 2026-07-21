"""Tests for JsonSettingsStorage."""

import pytest

from src.settings.json_storage import JsonSettingsStorage


class TestJsonSettingsStorage:
    """Test JsonSettingsStorage class."""

    @pytest.fixture
    def storage(self, temp_dir):
        """Provide a JsonSettingsStorage instance."""
        return JsonSettingsStorage(temp_dir / "settings.json")

    def test_file_created(self, storage):
        """Test that settings file is created."""
        assert storage._file_path.exists()

    def test_set_and_get(self, storage):
        """Test setting and getting values."""
        storage.set("key", "value")
        value = storage.get("key")
        assert value == "value"

    def test_persistence(self, temp_dir):
        """Test that settings persist across instances."""
        storage1 = JsonSettingsStorage(temp_dir / "settings.json")
        storage1.set("key", "value")

        storage2 = JsonSettingsStorage(temp_dir / "settings.json")
        value = storage2.get("key")
        assert value == "value"

    def test_delete(self, storage):
        """Test deleting value."""
        storage.set("key", "value")
        storage.delete("key")
        value = storage.get("key", "default")
        assert value == "default"

    def test_clear(self, storage):
        """Test clearing all settings."""
        storage.set("key1", "value1")
        storage.set("key2", "value2")
        storage.clear()
        all_settings = storage.load()
        assert len(all_settings) == 0
