"""
qcore

Core utilities for the Q Intelligence ecosystem.
"""

__version__ = "0.0.1"

from qcore.config import Config
from qcore.exceptions import ConfigurationError, QCoreError, ValidationError
from qcore.validation import is_email, is_not_empty, is_url