"""Settings storage backend abstraction."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class SettingsStorage(ABC):
    """Abstract base class for settings storage."""

    @abstractmethod
    def load(self) -> Dict[str, Any]:
        """Load settings from storage.

        Returns:
            Dictionary of settings
        """
        pass

    @abstractmethod
    def save(self, settings: Dict[str, Any]) -> None:
        """Save settings to storage.

        Args:
            settings: Dictionary of settings to save
        """
        pass

    @abstractmethod
    def get(self, key: str, default: Any = None) -> Any:
        """Get a single setting value.

        Args:
            key: Setting key
            default: Default value if not found

        Returns:
            Setting value or default
        """
        pass

    @abstractmethod
    def set(self, key: str, value: Any) -> None:
        """Set a single setting value.

        Args:
            key: Setting key
            value: Setting value
        """
        pass

    @abstractmethod
    def delete(self, key: str) -> None:
        """Delete a setting.

        Args:
            key: Setting key
        """
        pass

    @abstractmethod
    def clear(self) -> None:
        """Clear all settings."""
        pass
