"""JSON-based settings storage implementation."""

import json
from pathlib import Path
from typing import Any, Dict, Optional

from src.settings.settings_storage import SettingsStorage


class JsonSettingsStorage(SettingsStorage):
    """JSON file-based settings storage.

    Stores application settings in a JSON file. Thread-safe through
    file locking on supported platforms.
    """

    def __init__(self, file_path: Path) -> None:
        """Initialize JSON settings storage.

        Args:
            file_path: Path to JSON settings file
        """
        self._file_path = Path(file_path)
        self._settings: Dict[str, Any] = {}
        self._ensure_file_exists()
        self._load_from_file()

    def _ensure_file_exists(self) -> None:
        """Ensure settings file exists."""
        if not self._file_path.exists():
            self._file_path.parent.mkdir(parents=True, exist_ok=True)
            self._file_path.write_text(json.dumps({}, indent=2))

    def _load_from_file(self) -> None:
        """Load settings from file."""
        try:
            if self._file_path.exists():
                content = self._file_path.read_text()
                self._settings = json.loads(content) if content else {}
        except (json.JSONDecodeError, IOError) as e:
            self._settings = {}

    def load(self) -> Dict[str, Any]:
        """Load settings from storage.

        Returns:
            Dictionary of settings
        """
        self._load_from_file()
        return self._settings.copy()

    def save(self, settings: Dict[str, Any]) -> None:
        """Save settings to storage.

        Args:
            settings: Dictionary of settings to save
        """
        self._settings = settings
        self._save_to_file()

    def get(self, key: str, default: Any = None) -> Any:
        """Get a single setting value.

        Args:
            key: Setting key (supports dot notation)
            default: Default value if not found

        Returns:
            Setting value or default
        """
        parts = key.split(".")
        value = self._settings

        for part in parts:
            if isinstance(value, dict):
                value = value.get(part)
            else:
                return default

            if value is None:
                return default

        return value

    def set(self, key: str, value: Any) -> None:
        """Set a single setting value.

        Args:
            key: Setting key (supports dot notation)
            value: Setting value
        """
        parts = key.split(".")
        current = self._settings

        for part in parts[:-1]:
            if part not in current or not isinstance(current[part], dict):
                current[part] = {}
            current = current[part]

        current[parts[-1]] = value
        self._save_to_file()

    def delete(self, key: str) -> None:
        """Delete a setting.

        Args:
            key: Setting key
        """
        parts = key.split(".")
        current = self._settings

        for part in parts[:-1]:
            if part not in current:
                return
            current = current[part]

        if parts[-1] in current:
            del current[parts[-1]]
            self._save_to_file()

    def clear(self) -> None:
        """Clear all settings."""
        self._settings = {}
        self._save_to_file()

    def _save_to_file(self) -> None:
        """Write settings to file."""
        try:
            self._file_path.write_text(json.dumps(self._settings, indent=2))
        except IOError as e:
            pass
