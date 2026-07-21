"""Application entry point."""

import sys

from src.application.application import Application


def main() -> int:
    """Main entry point for the application.

    Returns:
        Exit code
    """
    try:
        app = Application()
        app.initialize()
        return app.run()
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
        return 1
    except Exception as e:
        print(f"Fatal error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
