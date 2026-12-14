class AHashError(Exception):
    """Base class for all AHash errors."""


class AHashInputError(AHashError):
    """Raised when input data or an argument type is not supported."""


class AHashFileError(AHashError):
    """Raised when a file cannot be opened or read."""


class AHashConfigurationError(AHashError):
    """Raised when a configuration value is invalid."""
