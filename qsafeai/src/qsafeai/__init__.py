"""
qsafeai

Core utilities for the Q Intelligence ecosystem.
"""

__version__ = "0.0.1"

from qsafeai.config import Config
from qsafeai.exceptions import (
    ConfigurationError,
    QSafeAIError,
    ValidationError,
    qsafeaiError,
)
from qsafeai.logging import get_logger
from qsafeai.validation import is_email, is_not_empty, is_url

__all__ = [
    "Config",
    "ConfigurationError",
    "QSafeAIError",
    "ValidationError",
    "get_logger",
    "is_email",
    "is_not_empty",
    "is_url",
    "qsafeaiError",
]
