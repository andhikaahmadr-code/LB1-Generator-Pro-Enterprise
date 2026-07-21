"""Tests for Application."""

import pytest

from src.application.application import Application
from src.bootstrap.bootstrapper import ApplicationBootstrapper


class TestApplication:
    """Test Application class."""

    def test_initialization(self, reset_singletons):
        """Test application initialization."""
        app = Application()
        app.initialize()
        assert app.get_bootstrapper().is_initialized()

    def test_is_running(self, reset_singletons):
        """Test is_running method."""
        app = Application()
        app.initialize()
        assert not app.is_running()
        app.shutdown()
        assert not app.is_running()

    def test_get_bootstrapper(self, reset_singletons):
        """Test getting bootstrapper."""
        app = Application()
        app.initialize()
        bootstrapper = app.get_bootstrapper()
        assert isinstance(bootstrapper, ApplicationBootstrapper)

    def test_initialization_without_bootstrapper(self):
        """Test error when running without initialization."""
        app = Application()
        with pytest.raises(RuntimeError):
            app.run()
