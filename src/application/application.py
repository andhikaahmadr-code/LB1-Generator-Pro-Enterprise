"""Main application class - entry point for the application."""

from typing import Optional

from src.bootstrap.bootstrapper import ApplicationBootstrapper
from src.logging.logger import Logger
from src.logging.logger_factory import LoggerFactory


class Application:
    """Main Application class.

    Serves as the central entry point for the LB1 Generator Pro Enterprise
    application. Orchestrates bootstrapping, initialization, and lifecycle
    management.
    """

    def __init__(self) -> None:
        """Initialize application."""
        self._bootstrapper: Optional[ApplicationBootstrapper] = None
        self._logger: Optional[Logger] = None
        self._running = False

    def initialize(self) -> "Application":
        """Initialize application and all systems.

        Returns:
            Self for method chaining
        """
        try:
            self._bootstrapper = ApplicationBootstrapper()
            self._bootstrapper.bootstrap()
            self._logger = self._bootstrapper.get_logger(__name__)
            self._logger.info("Application initialized")
            return self
        except Exception as e:
            print(f"Fatal error during initialization: {e}")
            raise

    def run(self) -> int:
        """Run the application.

        Returns:
            Exit code (0 for success)
        """
        if not self._bootstrapper or not self._bootstrapper.is_initialized():
            raise RuntimeError("Application not initialized. Call initialize() first.")

        if self._logger:
            self._logger.info("Application starting")

        self._running = True

        try:
            # Application main loop would go here
            # For now, this is a placeholder for the actual application logic
            if self._logger:
                self._logger.info("Application running")

            return 0
        except Exception as e:
            if self._logger:
                self._logger.error("Application error", exc_info=True)
            raise
        finally:
            self.shutdown()

    def shutdown(self) -> None:
        """Shutdown the application gracefully."""
        self._running = False
        if self._logger:
            self._logger.info("Application shutting down")

    def is_running(self) -> bool:
        """Check if application is running.

        Returns:
            True if running
        """
        return self._running

    def get_bootstrapper(self) -> ApplicationBootstrapper:
        """Get application bootstrapper.

        Returns:
            ApplicationBootstrapper instance
        """
        if self._bootstrapper is None:
            raise RuntimeError("Bootstrapper not initialized")
        return self._bootstrapper
