"""Settings manager for application-level settings."""

from pathlib import Path
from typing import Any, Optional

from src.settings.json_storage import JsonSettingsStorage
from src.settings.settings_storage import SettingsStorage


class SettingsManager:
    """Application settings manager.

    Manages application settings with persistence through storage backends.
    Follows the Singleton pattern to ensure consistent settings across
    the application.
    """

    _instance: Optional["SettingsManager"] = None
    _storage: Optional[SettingsStorage] = None

    def __new__(cls) -> "SettingsManager":
        """Ensure singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, storage: Optional[SettingsStorage] = None) -> None:
        """Initialize settings manager.

        Args:
            storage: Settings storage backend (defaults to JSON storage)
        """
        if self._storage is not None:
            return

        if storage is not None:
            self._storage = storage
        else:
            # Use default JSON storage
            settings_file = Path.home() / ".lb1_generator" / "settings.json"
            self._storage = JsonSettingsStorage(settings_file)

    @classmethod
    def initialize(cls, storage: SettingsStorage) -> "SettingsManager":
        """Initialize settings manager with custom storage.

        Args:
            storage: Settings storage backend

        Returns:
            SettingsManager instance
        """
        cls._storage = storage
        return cls()

    def get(self, key: str, default: Any = None) -> Any:
        """Get setting value.

        Args:
            key: Setting key (supports dot notation)
            default: Default value if not found

        Returns:
            Setting value or default
        """
        if self._storage is None:
            return default
        return self._storage.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """Set setting value.

        Args:
            key: Setting key (supports dot notation)
            value: Setting value
        """
        if self._storage is not None:
            self._storage.set(key, value)

    def delete(self, key: str) -> None:
        """Delete setting.

        Args:
            key: Setting key
        """
        if self._storage is not None:
            self._storage.delete(key)

    def clear(self) -> None:
        """Clear all settings."""
        if self._storage is not None:
            self._storage.clear()

    def reload(self) -> None:
        """Reload settings from storage."""
        if self._storage is not None:
            self._storage.load()

    def get_all(self) -> dict:
        """Get all settings.

        Returns:
            Dictionary of all settings
        """
        if self._storage is not None:
            return self._storage.load()
        return {}
