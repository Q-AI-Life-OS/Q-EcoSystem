class QCoreError(Exception):
    """Base exception for all qcore errors."""


class ConfigurationError(QCoreError):
    """Raised when configuration is missing or invalid."""


class ValidationError(QCoreError):
    """Raised when a value fails validation."""