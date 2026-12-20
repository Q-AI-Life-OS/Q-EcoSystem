import re

from qcore.patterns import (
    JAILBREAK_PATTERNS,
    PROMPT_INJECTION_PATTERNS,
    SECRET_PATTERNS,
)


def detect_prompt_injection(text: str) -> bool:
    text = _validate_text(text).casefold()
    return any(pattern in text for pattern in PROMPT_INJECTION_PATTERNS)


def detect_jailbreak(text: str) -> bool:
    text = _validate_text(text).casefold()
    return any(pattern in text for pattern in JAILBREAK_PATTERNS)


def detect_secret(text: str) -> bool:
    text = _validate_text(text)
    return any(re.search(pattern, text) for pattern in SECRET_PATTERNS)


def _validate_text(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return text
