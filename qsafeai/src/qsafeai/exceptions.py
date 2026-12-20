class QSafeAIError(Exception):
    """Base exception for qsafeai."""


class ConfigurationError(QSafeAIError):
    """Raised when configuration is missing or invalid."""


class ValidationError(QSafeAIError):
    """Raised when a value fails validation."""


qsafeaiError = QSafeAIError
