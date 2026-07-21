"""Configuration manager for centralized configuration management."""

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Optional

from src.config.environment import Environment


@dataclass
class DatabaseConfig:
    """Database configuration."""

    enabled: bool = False
    host: str = "localhost"
    port: int = 5432
    database: str = "lb1_generator"
    username: str = ""
    password: str = ""
    timeout: int = 30

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "enabled": self.enabled,
            "host": self.host,
            "port": self.port,
            "database": self.database,
            "username": self.username,
            "timeout": self.timeout,
        }


@dataclass
class LogConfig:
    """Logging configuration."""

    level: str = "INFO"
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    file_path: Optional[Path] = None
    max_file_size: int = 10485760  # 10MB
    backup_count: int = 5
    console_output: bool = True


@dataclass
class UIConfig:
    """UI/PySide6 configuration."""

    theme: str = "light"
    window_width: int = 1200
    window_height: int = 800
    window_title: str = "LB1 Generator Pro Enterprise"
    remember_geometry: bool = True
    remember_state: bool = True


@dataclass
class AppConfig:
    """Main application configuration."""

    environment: Environment
    debug: bool = False
    app_name: str = "LB1 Generator Pro Enterprise"
    app_version: str = "1.0.0"
    base_path: Path = field(default_factory=lambda: Path.cwd())
    data_path: Path = field(default_factory=lambda: Path.cwd() / "data")
    cache_path: Path = field(default_factory=lambda: Path.cwd() / ".cache")
    log_config: LogConfig = field(default_factory=LogConfig)
    db_config: DatabaseConfig = field(default_factory=DatabaseConfig)
    ui_config: UIConfig = field(default_factory=UIConfig)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary."""
        return {
            "environment": self.environment.name,
            "debug": self.debug,
            "app_name": self.app_name,
            "app_version": self.app_version,
            "base_path": str(self.base_path),
            "data_path": str(self.data_path),
            "cache_path": str(self.cache_path),
            "log_config": self.log_config.__dict__,
            "db_config": self.db_config.to_dict(),
            "ui_config": self.ui_config.__dict__,
        }


class ConfigManager:
    """Centralized configuration manager.

    Handles loading configuration from environment variables,
    configuration files, and defaults. Follows the Singleton pattern
    to ensure a single configuration instance across the application.
    """

    _instance: Optional["ConfigManager"] = None
    _config: Optional[AppConfig] = None

    def __new__(cls) -> "ConfigManager":
        """Ensure singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        """Initialize ConfigManager."""
        if self._config is not None:
            return

        self._config = self._build_config()

    @staticmethod
    def _build_config() -> AppConfig:
        """Build configuration from environment and defaults.

        Returns:
            AppConfig instance with all configuration loaded
        """
        environment_str = os.getenv("APP_ENV", "development")
        environment = Environment.from_string(environment_str)

        debug = os.getenv("DEBUG", "false").lower() == "true"
        base_path = Path(os.getenv("APP_BASE_PATH", Path.cwd()))

        # Ensure critical paths exist
        data_path = base_path / "data"
        cache_path = base_path / ".cache"
        log_path = base_path / "logs"

        data_path.mkdir(parents=True, exist_ok=True)
        cache_path.mkdir(parents=True, exist_ok=True)
        log_path.mkdir(parents=True, exist_ok=True)

        # Build log configuration
        log_config = LogConfig(
            level=os.getenv("LOG_LEVEL", "INFO"),
            file_path=log_path / "app.log",
            console_output=not environment.is_production(),
        )

        # Build database configuration
        db_config = DatabaseConfig(
            enabled=os.getenv("DB_ENABLED", "false").lower() == "true",
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "5432")),
            database=os.getenv("DB_NAME", "lb1_generator"),
            username=os.getenv("DB_USER", ""),
            password=os.getenv("DB_PASSWORD", ""),
        )

        # Build UI configuration
        ui_config = UIConfig(
            theme=os.getenv("UI_THEME", "light"),
            window_width=int(os.getenv("WINDOW_WIDTH", "1200")),
            window_height=int(os.getenv("WINDOW_HEIGHT", "800")),
        )

        return AppConfig(
            environment=environment,
            debug=debug,
            base_path=base_path,
            data_path=data_path,
            cache_path=cache_path,
            log_config=log_config,
            db_config=db_config,
            ui_config=ui_config,
        )

    @property
    def config(self) -> AppConfig:
        """Get current application configuration.

        Returns:
            AppConfig instance
        """
        if self._config is None:
            raise RuntimeError("Configuration not initialized")
        return self._config

    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by key path.

        Args:
            key: Configuration key (supports dot notation: 'log_config.level')
            default: Default value if key not found

        Returns:
            Configuration value or default
        """
        try:
            parts = key.split(".")
            value = self._config.__dict__ if self._config else {}

            for part in parts:
                if isinstance(value, dict):
                    value = value.get(part)
                else:
                    value = getattr(value, part, None)

                if value is None:
                    return default

            return value
        except (AttributeError, KeyError, TypeError):
            return default

    def set_metadata(self, key: str, value: Any) -> None:
        """Set metadata value.

        Args:
            key: Metadata key
            value: Metadata value
        """
        if self._config:
            self._config.metadata[key] = value

    def get_metadata(self, key: str, default: Any = None) -> Any:
        """Get metadata value.

        Args:
            key: Metadata key
            default: Default value if not found

        Returns:
            Metadata value or default
        """
        if self._config:
            return self._config.metadata.get(key, default)
        return default

    def is_production(self) -> bool:
        """Check if running in production.

        Returns:
            True if production environment
        """
        return self._config.environment.is_production() if self._config else False

    def is_development(self) -> bool:
        """Check if running in development.

        Returns:
            True if development environment
        """
        return self._config.environment.is_development() if self._config else False

    def is_testing(self) -> bool:
        """Check if running in testing.

        Returns:
            True if testing environment
        """
        return self._config.environment.is_testing() if self._config else False
