"""
qcore

Core utilities for the Q Intelligence ecosystem.
"""

__version__ = "0.0.1"

from qcore.config import Config
from qcore.exceptions import QCoreError
from qcore.validation import is_email

from qcore.detector import (
    detect_prompt_injection,
    detect_jailbreak,
    detect_secret,
)

from qcore.scoring import (
    risk_score
)