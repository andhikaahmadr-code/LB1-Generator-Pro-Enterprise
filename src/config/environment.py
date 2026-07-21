"""Environment enumeration for multi-environment support."""

from enum import Enum, auto


class Environment(Enum):
    """Supported environments."""

    DEVELOPMENT = auto()
    TESTING = auto()
    STAGING = auto()
    PRODUCTION = auto()

    @classmethod
    def from_string(cls, value: str) -> "Environment":
        """Convert string to Environment enum.

        Args:
            value: Environment string (case-insensitive)

        Returns:
            Environment enum value

        Raises:
            ValueError: If environment string is not recognized
        """
        try:
            return cls[value.upper()]
        except KeyError:
            valid = ", ".join([e.name.lower() for e in cls])
            raise ValueError(
                f"Invalid environment '{value}'. Valid options: {valid}"
            ) from None

    def is_production(self) -> bool:
        """Check if environment is production."""
        return self == Environment.PRODUCTION

    def is_development(self) -> bool:
        """Check if environment is development."""
        return self == Environment.DEVELOPMENT

    def is_testing(self) -> bool:
        """Check if environment is testing."""
        return self == Environment.TESTING
