"""Application bootstrapper for initialization and dependency injection setup."""

from typing import Any, Dict, Optional

from src.config.config_manager import ConfigManager
from src.logging.logger import Logger
from src.logging.logger_factory import LoggerFactory
from src.settings.settings_manager import SettingsManager


class ApplicationBootstrapper:
    """Application bootstrapper.

    Handles initialization of all application systems in correct order:
    1. Configuration loading
    2. Logger setup
    3. Settings initialization
    4. Dependency injection container setup

    Follows the Builder pattern for flexible initialization and clean
    dependency management.
    """

    def __init__(self) -> None:
        """Initialize bootstrapper."""
        self._config_manager: Optional[ConfigManager] = None
        self._logger_factory: Optional[LoggerFactory] = None
        self._settings_manager: Optional[SettingsManager] = None
        self._services: Dict[str, Any] = {}
        self._initialized = False
        self._logger: Optional[Logger] = None

    def bootstrap(self) -> "ApplicationBootstrapper":
        """Execute bootstrap sequence.

        Returns:
            Self for method chaining
        """
        if self._initialized:
            return self

        self._initialize_config()
        self._initialize_logging()
        self._initialize_settings()
        self._register_core_services()
        self._initialized = True

        if self._logger:
            self._logger.info(
                "Application bootstrapped successfully",
                environment=self._config_manager.config.environment.name,
                debug=self._config_manager.config.debug,
            )

        return self

    def _initialize_config(self) -> None:
        """Initialize configuration system."""
        self._config_manager = ConfigManager()

    def _initialize_logging(self) -> None:
        """Initialize logging system."""
        LoggerFactory.configure(self._config_manager)
        self._logger = LoggerFactory.get_logger(__name__)

    def _initialize_settings(self) -> None:
        """Initialize settings system."""
        self._settings_manager = SettingsManager()

    def _register_core_services(self) -> None:
        """Register core services in the container."""
        self.register("config", self._config_manager)
        self.register("settings", self._settings_manager)
        self.register("logger_factory", LoggerFactory)

    def register(self, key: str, service: Any) -> "ApplicationBootstrapper":
        """Register a service in the dependency container.

        Args:
            key: Service key
            service: Service instance

        Returns:
            Self for method chaining
        """
        self._services[key] = service
        return self

    def get(self, key: str) -> Any:
        """Get registered service.

        Args:
            key: Service key

        Returns:
            Service instance

        Raises:
            KeyError: If service not registered
        """
        if key not in self._services:
            raise KeyError(f"Service '{key}' not registered")
        return self._services[key]

    def get_config(self) -> ConfigManager:
        """Get configuration manager.

        Returns:
            ConfigManager instance
        """
        if self._config_manager is None:
            raise RuntimeError("Configuration not initialized")
        return self._config_manager

    def get_settings(self) -> SettingsManager:
        """Get settings manager.

        Returns:
            SettingsManager instance
        """
        if self._settings_manager is None:
            raise RuntimeError("Settings not initialized")
        return self._settings_manager

    def get_logger(self, name: str) -> Logger:
        """Get logger instance.

        Args:
            name: Logger name

        Returns:
            Logger instance
        """
        return LoggerFactory.get_logger(name)

    def is_initialized(self) -> bool:
        """Check if bootstrapper has completed initialization.

        Returns:
            True if initialized
        """
        return self._initialized
